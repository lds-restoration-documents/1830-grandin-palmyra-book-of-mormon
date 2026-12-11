#!/usr/bin/env python3
"""Build a page for reviewing the "Waiting for the owner" questions of secondary-sources.md.

Writes work/waiting-review/index.html (open it in a browser; no server is needed) with, for each question, the Pitt
scan and both Library of Congress copies at the questioned place, beside the page text. Decisions are kept in the
browser and exported as text to paste back; the page changes no file. The items are located in waiting-items.py.

Requires the packages in tools/requirements-collate.txt, the scan PDF, and both copies' images (fetch_secondary.py).

Usage:
    python3 tools/review/make_waiting_review.py
"""
import argparse
import difflib
import json
import re
import runpy
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))

import cv2  # noqa: E402
import numpy as np  # noqa: E402
import pypdfium2 as pdfium  # noqa: E402
from PIL import Image, ImageDraw  # noqa: E402

from collate_images import COPY_REDUCE, SCALE, ink, lines_of  # noqa: E402
from secondary import ROOT, image_number, image_path  # noqa: E402

OUT = ROOT / "work" / "waiting-review"  # --out replaces it
ZOOM = 4          # zoomed crops are drawn at this multiple of the alignment frame
NAMES = ("pitt", "copy1", "copy2")


def questions():
    text = (ROOT / "secondary-sources.md").read_text(encoding="utf-8")
    block = text.split("**Waiting for the owner**", 1)[1].split("**Repository state:**", 1)[0]
    return [(int(p), q.strip()) for p, q in re.findall(r"^\| (\d+) \| (.*) \|\s*$", block, flags=re.M)]


def align_map(pitt, colour, features=8000, tolerance=5):
    """As collate_images.align, but return where in `colour` each pixel of the Pitt frame comes from, so that crops
    can be cut from the secondary image at its own resolution."""
    other = cv2.cvtColor(colour, cv2.COLOR_RGB2GRAY)
    sift = cv2.SIFT_create(features)
    ka, da = sift.detectAndCompute(pitt, None)
    kb, db = sift.detectAndCompute(other, None)
    root = lambda d: np.sqrt(d / (np.abs(d).sum(1, keepdims=True) + 1e-7)).astype(np.float32)
    matches = cv2.BFMatcher().knnMatch(root(db), root(da), k=2)
    good = [x for x, y in matches if x.distance < 0.85 * y.distance]
    src = np.float32([kb[m.queryIdx].pt for m in good])
    dst = np.float32([ka[m.trainIdx].pt for m in good])
    homography, _ = cv2.findHomography(src, dst, cv2.USAC_MAGSAC, tolerance, maxIters=100000, confidence=0.9999)
    gy, gx = np.mgrid[0:pitt.shape[0], 0:pitt.shape[1]].astype(np.float32)
    grid = np.dstack([gx, gy])
    where = cv2.perspectiveTransform(grid.reshape(-1, 1, 2), np.linalg.inv(homography)).reshape(grid.shape)
    where = where.astype(np.float32)
    sample = lambda: cv2.remap(colour, where, None, cv2.INTER_CUBIC, borderValue=(255, 255, 255))
    ia = ink(pitt)
    for blur, smooth in ((3, 25), (1.5, 18)):
        ib = ink(cv2.cvtColor(sample(), cv2.COLOR_RGB2GRAY))
        dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
        dis.setFinestScale(1)
        dis.setVariationalRefinementIterations(5)
        flow = dis.calc(cv2.GaussianBlur(ia, (0, 0), blur), cv2.GaussianBlur(ib, (0, 0), blur), None)
        on_ink = cv2.GaussianBlur(ia, (0, 0), blur) > 20
        weight = cv2.GaussianBlur(on_ink.astype(np.float32), (0, 0), smooth) + 1e-4
        for c in (0, 1):
            flow[..., c] = cv2.GaussianBlur(flow[..., c] * on_ink, (0, 0), smooth) / weight
        before, found = where, ink_found(pitt, sample())
        where = cv2.remap(where, gx + flow[..., 0], gy + flow[..., 1], cv2.INTER_LINEAR,
                          borderMode=cv2.BORDER_REPLICATE)
        if ink_found(pitt, sample()) < found:  # the correction can run wild on a strongly curled page
            where = before
    return where, sample()


def ink_found(grey, warped):
    """The share of the Pitt ink that has ink close by in the aligned secondary image."""
    a = ink(grey) > 0
    b = cv2.dilate(ink(cv2.cvtColor(warped, cv2.COLOR_RGB2GRAY)), np.ones((5, 5), np.uint8)) > 0
    return (a & b).sum() / a.sum()


def cut(colour, where, box, zoom):
    """The region `box` of the Pitt frame, taken from the secondary image through the map, `zoom` times larger."""
    x0, y0, x1, y1 = box
    w, h = int((x1 - x0) * zoom), int((y1 - y0) * zoom)
    xs = (x0 + (np.arange(w, dtype=np.float32) + 0.5) / zoom - 0.5).astype(np.float32)
    ys = (y0 + (np.arange(h, dtype=np.float32) + 0.5) / zoom - 0.5).astype(np.float32)
    mx, my = np.meshgrid(xs, ys)
    local = cv2.remap(where, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    return Image.fromarray(cv2.remap(colour, local, None, cv2.INTER_CUBIC, borderValue=(255, 255, 255)))


def page_body(page):
    """The page file as shown beside the images, with comments removed."""
    text = (ROOT / "book-of-mormon-1830-pages" / f"page-{page:03d}.md").read_text(encoding="utf-8")
    return re.sub(r"<!--.*?-->[ \t]*", "", text, flags=re.S).lstrip()


def split_context(context):
    before, rest = context.split("[[")
    target, after = rest.split("]]")
    return before, target, after


def locate(body, page, context):
    before, target, after = split_context(context)
    whole = before + target + after
    if body.count(whole) != 1:
        raise SystemExit(f"p{page}: {context!r} occurs {body.count(whole)} times")
    start = body.index(whole) + len(before)
    return start, start + len(target)


def printed_box(doc_page, body, start, end):
    """Where the questioned text is printed: (x0, x1, line centre) in the alignment frame, from the PDF text layer."""
    tp = doc_page.get_textpage()
    height = doc_page.get_size()[1]
    raw = tp.get_text_range()
    layer = [(raw[i].lower(), i) for i in range(min(tp.count_chars(), len(raw))) if raw[i].isalpha()]
    ours = [(c.lower(), i) for i, c in enumerate(body) if c.isalpha()]
    matcher = difflib.SequenceMatcher(None, [c for c, _ in ours], [c for c, _ in layer], autojunk=False)
    mapping = {}
    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        if tag == "equal" or (tag == "replace" and i2 - i1 == j2 - j1):
            for k in range(i2 - i1):
                mapping[ours[i1 + k][1]] = layer[j1 + k][1]

    def box(i):
        left, bottom, right, top = tp.get_charbox(mapping[i])
        return left * SCALE, (height - top) * SCALE, right * SCALE, (height - bottom) * SCALE

    inside = [i for i in range(start, end) if i in mapping]
    if inside:
        boxes = [box(i) for i in inside]
    else:  # a mark: take the letter before it
        boxes = [box(max(i for i in mapping if i < start))]
    lines = lines_of(doc_page)
    middle = (boxes[0][1] + boxes[0][3]) / 2
    centre = min((c for c, _, _ in lines), key=lambda c: abs(c - middle))
    boxes = [b for b in boxes if abs((b[1] + b[3]) / 2 - centre) < 22]
    x0, x1 = min(b[0] for b in boxes), max(b[2] for b in boxes)
    if not inside:
        x0 = x1 = x1 + 8
    left = min(l for _, l, _ in lines)
    right = max(r for _, _, r in lines)
    return x0, x1, centre, left, right


def save(image, name):
    image.save(OUT / "img" / name, quality=90)
    return f"img/{name}"


def main():
    global OUT
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--items", default=str(HERE / "waiting-items.py"),
                    help="items file; if it defines QUESTIONS (one text per item) those are shown, otherwise the "
                         "waiting table of secondary-sources.md is")
    ap.add_argument("--out", default=str(OUT))
    args = ap.parse_args()
    OUT = Path(args.out)
    defined = runpy.run_path(args.items)
    located = defined["ITEMS"]
    asked = list(zip([p for p, *_ in located], defined["QUESTIONS"])) if "QUESTIONS" in defined else questions()
    if [p for p, _ in asked] != [p for p, *_ in located]:
        raise SystemExit(f"{args.items} no longer matches the questions")
    (OUT / "img").mkdir(parents=True, exist_ok=True)
    doc = pdfium.PdfDocument(str(ROOT / "Book-of-Mormon-1830.pdf"))
    items, cache, seen = [], {}, {}
    for (page, question), (_, context, alternatives) in zip(asked, located):
        if page not in cache:
            cache.clear()
            pitt = doc[page - 1].render(scale=SCALE).to_pil().convert("RGB")
            grey = np.array(pitt.convert("L"))
            copies = []
            for c in (1, 2):
                colour = Image.open(image_path(c, image_number(c, page))).convert("RGB")
                reduced = colour.resize((int(colour.width * COPY_REDUCE), int(colour.height * COPY_REDUCE)),
                                        Image.LANCZOS)
                where, warped = align_map(grey, np.array(reduced))
                agreement = ink_found(grey, np.array(warped))
                if agreement < 0.8:  # try again with more features and a looser fit
                    where, warped = align_map(grey, np.array(reduced), features=20000, tolerance=8)
                    agreement = ink_found(grey, np.array(warped))
                if agreement < 0.8:
                    print(f"p{page}: copy {c} is poorly aligned ({agreement:.2f}): check its images", flush=True)
                # Rescale the map to the unreduced image, for sharp crops.
                full = (where / COPY_REDUCE).astype(np.float32)
                copies.append((np.array(colour), full, Image.fromarray(warped)))
            sharp = doc[page - 1].render(scale=SCALE * ZOOM).to_pil().convert("RGB")
            whole = save(pitt.resize((pitt.width * 1100 // pitt.width, pitt.height * 1100 // pitt.width),
                                     Image.LANCZOS), f"page-{page:03d}.jpg")
            cache[page] = pitt, sharp, copies, whole
        pitt, sharp, copies, whole = cache[page]
        n = seen[page] = seen.get(page, 0) + 1
        key = f"p{page:03d}" + (f"-{n}" if n > 1 else "")
        body = page_body(page)
        start, end = locate(body, page, context)
        x0, x1, cy, left, right = printed_box(doc[page - 1], body, start, end)
        half = max(100, (x1 - x0) / 2 + 55)
        middle = min(max((x0 + x1) / 2, half), pitt.width - half)
        zbox = (int(middle - half), int(cy - 36), int(middle + half), int(cy + 36))
        cbox = (max(0, int(left - 25)), int(cy - 85), min(pitt.width, int(right + 40)), int(cy + 85))
        zooms = [sharp.crop(tuple(v * ZOOM for v in zbox))]
        zooms += [cut(colour, full, zbox, ZOOM) for colour, full, _ in copies]
        strips = []
        for name, image in zip(NAMES, [pitt] + [w for *_, w in copies]):
            crop = image.crop(cbox)
            strip = Image.new("RGB", (crop.width, crop.height + 36), (255, 255, 255))
            strip.paste(crop, (0, 18))
            draw = ImageDraw.Draw(strip)
            for y in (2, strip.height - 17):  # ticks above and below the place
                draw.rectangle((middle - cbox[0] - 4, y, middle - cbox[0] + 4, y + 14), fill=(220, 30, 30))
            strips.append(save(strip, f"{key}-line-{name}.jpg"))
        current = body[start:end]
        items.append(dict(key=key, page=page, question=question, current=current, options=[current] + alternatives,
                          context=context.replace("\n", ""), before=body[:start], after=body[end:],
                          zoom=[save(z, f"{key}-zoom-{name}.jpg") for name, z in zip(NAMES, zooms)],
                          strips=strips, whole=whole))
        print(key, flush=True)
    template = (HERE / "waiting_review.html").read_text(encoding="utf-8")
    data = json.dumps(items, ensure_ascii=False).replace("</", "<\\/")
    (OUT / "index.html").write_text(template.replace("/*ITEMS*/[]", data), encoding="utf-8")
    print(f"{len(items)} items: {OUT / 'index.html'}")


if __name__ == "__main__":
    main()
