#!/usr/bin/env python3
"""Compare page images of the main (Pitt) scan with a Library of Congress copy and show where the ink differs.

Each secondary image is aligned to the Pitt page (feature homography, then a smoothed optical-flow correction for
page curl). Short stretches of each printed line are then matched, and stretches with ink in one scan but not the
other are flagged. The flagged places are laid out on review sheets, Pitt above and the other copy below, to be
judged BY EYE: most are wear, specks or stains. A very faint or tiny difference can fall below the threshold, so
this is not a substitute for reading. It cannot find a transcription error on which both scans agree
(see collate_words.py for that).

Output, in <out>/ (default work/collate/, gitignored):
  warped/pNNNN.jpg   secondary image aligned to the Pitt render at --SCALE (about 1 MB a page)
  cands.json         flagged stretches of the last run
  sheetNN.jpg        review sheets of the last run, 32 places each, numbered

Requires: pypdfium2, pillow (with JPEG 2000), numpy, opencv-python-headless. Secondary images must be downloaded
(fetch_secondary.py), and the scan PDF must be in the repository root.

Usage:
  python3 tools/collate_images.py --pages 34-58
  python3 tools/collate_images.py --pages 212 --out work/collate-test
"""
import argparse
import json

import cv2
import numpy as np
import pypdfium2 as pdfium
from PIL import Image, ImageDraw

from secondary import COPIES, ROOT, image_number, image_path, parse_spec

SCALE = 5          # Pitt render scale; also the frame the secondary image is warped into
COPY_REDUCE = 0.6  # secondary image reduction before alignment
WINDOW = 110       # width of a compared stretch, pixels at SCALE


def ink(gray):
    return cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY_INV, 51, 22)


def lines_of(page):
    """(centre y, left x, right x) of each printed line, from the PDF's text layer."""
    tp = page.get_textpage()
    height = page.get_size()[1]
    text = tp.get_text_range()
    boxes = []
    for i in range(tp.count_chars()):
        if i < len(text) and text[i].strip():
            left, bottom, right, top = tp.get_charbox(i)
            if right > left:
                boxes.append((left * SCALE, (height - top) * SCALE, right * SCALE, (height - bottom) * SCALE))
    boxes.sort(key=lambda b: (b[1] + b[3]) / 2)
    lines = []
    for b in boxes:
        centre = (b[1] + b[3]) / 2
        if lines and centre - lines[-1][0] < 22:
            lines[-1][1].append(b)
            lines[-1][0] = np.median([(x[1] + x[3]) / 2 for x in lines[-1][1]])
        else:
            lines.append([centre, [b]])
    return [(c, min(b[0] for b in bs), max(b[2] for b in bs)) for c, bs in lines if len(bs) > 2]


def align(pitt, colour):
    """Warp the secondary colour image onto the Pitt grey image."""
    other = cv2.cvtColor(colour, cv2.COLOR_RGB2GRAY)
    sift = cv2.SIFT_create(8000)
    ka, da = sift.detectAndCompute(pitt, None)
    kb, db = sift.detectAndCompute(other, None)
    root = lambda d: np.sqrt(d / (np.abs(d).sum(1, keepdims=True) + 1e-7)).astype(np.float32)
    matches = cv2.BFMatcher().knnMatch(root(db), root(da), k=2)
    good = [x for x, y in matches if x.distance < 0.85 * y.distance]
    src = np.float32([kb[m.queryIdx].pt for m in good])
    dst = np.float32([ka[m.trainIdx].pt for m in good])
    homography, mask = cv2.findHomography(src, dst, cv2.USAC_MAGSAC, 5, maxIters=50000, confidence=0.9999)
    warped = cv2.warpPerspective(colour, homography, (pitt.shape[1], pitt.shape[0]), flags=cv2.INTER_CUBIC,
                                 borderValue=(255, 255, 255))
    ia = ink(pitt)
    ib = ink(cv2.cvtColor(warped, cv2.COLOR_RGB2GRAY))
    gy, gx = np.mgrid[0:pitt.shape[0], 0:pitt.shape[1]].astype(np.float32)
    for blur, smooth in ((3, 25), (1.5, 18)):
        dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
        dis.setFinestScale(1)
        dis.setVariationalRefinementIterations(5)
        flow = dis.calc(cv2.GaussianBlur(ia, (0, 0), blur), cv2.GaussianBlur(ib, (0, 0), blur), None)
        weight = cv2.GaussianBlur((cv2.GaussianBlur(ia, (0, 0), blur) > 20).astype(np.float32), (0, 0), smooth) + 1e-4
        on_ink = cv2.GaussianBlur(ia, (0, 0), blur) > 20
        for c in (0, 1):
            flow[..., c] = cv2.GaussianBlur(flow[..., c] * on_ink, (0, 0), smooth) / weight
        warped = cv2.remap(warped, gx + flow[..., 0], gy + flow[..., 1], cv2.INTER_CUBIC, borderValue=(255, 255, 255))
        ib = ink(cv2.cvtColor(warped, cv2.COLOR_RGB2GRAY))
    return warped, ia, ib, int(mask.sum())


def flag(page_number, lines, ia, ib):
    found = []
    kernel = np.ones((5, 5), np.uint8)
    reach = 14
    for index, (cy, left, right) in enumerate(lines):
        y0, y1 = int(cy - 24), int(cy + 26)
        if y0 < 0 or y1 > ia.shape[0]:
            continue
        x, end = int(left - 14), int(right + 30)
        while x < end:
            xa, xb = max(0, x), min(ia.shape[1], x + WINDOW)
            x += WINDOW - 20
            if xb - xa < 30 or y0 < reach or xa < reach or y1 + reach > ia.shape[0] or xb + reach > ia.shape[1]:
                continue
            a = ia[y0:y1, xa:xb]
            if a.sum() == 0:
                continue
            area = ib[y0 - reach:y1 + reach, xa - reach:xb + reach]
            _, score, _, loc = cv2.minMaxLoc(cv2.matchTemplate(area.astype(np.float32), a.astype(np.float32),
                                                               cv2.TM_CCOEFF_NORMED))
            b = area[loc[1]:loc[1] + a.shape[0], loc[0]:loc[0] + a.shape[1]]
            worst = 0
            for p, q in ((a, b), (b, a)):
                diff = cv2.bitwise_and(p, cv2.bitwise_not(cv2.dilate(q, kernel)))[8:-8, 8:-8]
                diff = cv2.morphologyEx(diff, cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))
                count, _, stats, _ = cv2.connectedComponentsWithStats(diff)
                if count > 1:
                    worst = max(worst, int(stats[1:, cv2.CC_STAT_AREA].max()))
            if worst >= 14 or score < 0.6:
                found.append(dict(page=page_number, line=index, x=xa, y=y0, w=xb - xa, h=y1 - y0,
                                  score=float(score), worst=worst))
    return found


def merge(candidates):
    merged = []
    for d in sorted(candidates, key=lambda d: (d["page"], d["line"], d["x"])):
        last = merged[-1] if merged else None
        if (last and last["page"] == d["page"] and last["line"] == d["line"]
                and d["x"] <= last["x"] + last["w"] and d["x"] + d["w"] - last["x"] <= 300):
            last["w"] = d["x"] + d["w"] - last["x"]
        else:
            merged.append(dict(d))
    return merged


def sheets(doc, out, merged):
    for old in out.glob("sheet*.jpg"):
        old.unlink()
    cache = {}
    cells = []
    for i, d in enumerate(merged):
        if d["page"] not in cache:
            cache.clear()
            cache[d["page"]] = (doc[d["page"] - 1].render(scale=SCALE).to_pil().convert("RGB"),
                                Image.open(out / "warped" / f"p{d['page']:04d}.jpg").convert("RGB"))
        pitt, other = cache[d["page"]]
        middle, half = d["x"] + d["w"] / 2, max(120, d["w"] / 2 + 55)
        box = (int(middle - half), d["y"] - 4, int(middle + half), d["y"] + d["h"] + 4)
        a, b = pitt.crop(box), other.crop(box)
        k = min(1.8, 470 / a.width)
        a = a.resize((int(a.width * k), int(a.height * k)), Image.LANCZOS)
        b = b.resize(a.size, Image.LANCZOS)
        cell = Image.new("RGB", (470, 206), (30, 30, 160))
        draw = ImageDraw.Draw(cell)
        draw.rectangle((0, 0, 470, 13), fill=(255, 255, 0))
        draw.text((3, 1), f"{i}  p{d['page']} L{d['line']}", fill="black")
        cell.paste(a, (0, 14))
        cell.paste(b, (0, 17 + a.height))
        for edge in (d["x"], d["x"] + d["w"]):
            xx = int((edge - box[0]) * k)
            draw.line((xx, 14, xx, 19), fill=(255, 0, 0), width=2)
        cells.append(cell)
    for s in range(0, len(cells), 32):
        sheet = Image.new("RGB", (4 * 478, 8 * 212), "white")
        for j, cell in enumerate(cells[s:s + 32]):
            sheet.paste(cell, ((j % 4) * 478, (j // 4) * 212))
        sheet.save(out / f"sheet{s // 32:02d}.jpg", quality=88)
    return len(cells), (len(cells) + 31) // 32


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--pages", required=True, help="our PDF page numbers, e.g. 34-58")
    ap.add_argument("--copy", type=int, choices=sorted(COPIES), default=1)
    ap.add_argument("--pdf", default=str(ROOT / "Book-of-Mormon-1830.pdf"))
    ap.add_argument("--out", default=str(ROOT / "work" / "collate"))
    args = ap.parse_args()
    out = ROOT / args.out
    (out / "warped").mkdir(parents=True, exist_ok=True)
    doc = pdfium.PdfDocument(args.pdf)
    candidates = []
    for p in parse_spec(args.pages):
        n = image_number(args.copy, p)
        if n is None or not image_path(args.copy, n).exists():
            print(f"PDF page {p}: no downloaded image in copy {args.copy}")
            continue
        page = doc[p - 1]
        pitt = np.array(page.render(scale=SCALE).to_pil().convert("L"))
        colour = Image.open(image_path(args.copy, n)).convert("RGB")
        colour = colour.resize((int(colour.width * COPY_REDUCE), int(colour.height * COPY_REDUCE)), Image.LANCZOS)
        warped, ia, ib, inliers = align(pitt, np.array(colour))
        Image.fromarray(warped).save(out / "warped" / f"p{p:04d}.jpg", quality=92)
        lines = lines_of(page)
        found = flag(p, lines, ia, ib)
        candidates += found
        # Few inliers, or many flags, means the alignment probably failed: look before trusting the page.
        note = "  CHECK ALIGNMENT" if inliers < 50 or len(found) > 80 else ""
        print(f"{p}: inliers {inliers}, lines {len(lines)}, flagged {len(found)}{note}", flush=True)
    (out / "cands.json").write_text(json.dumps(candidates))
    places, count = sheets(doc, out, merge(candidates))
    print(f"{places} places on {count} sheets in {out}")


if __name__ == "__main__":
    main()
