#!/usr/bin/env python3
"""Show chosen words of a page in both scans, the Pitt render above and the aligned secondary copy below.

The words are located through the Pitt PDF's text layer (approximate match; the score is printed in the label).
collate_images.py must already have been run for the page (it writes the aligned image).

Requires: pypdfium2, pillow.

Usage:
  python3 tools/collate_crops.py "31:Thou remembereth the twelve" "29:condescention of God"
  -> work/collate/crops.jpg
"""
import argparse
import re
from difflib import SequenceMatcher

import pypdfium2 as pdfium
from PIL import Image, ImageDraw

from secondary import ROOT

SCALE = 5  # must match collate_images.py


def locate(page, phrase):
    tp = page.get_textpage()
    text = tp.get_text_range()
    index = [i for i, c in enumerate(text) if c.isalnum()]
    hay = "".join(text[i] for i in index).lower()
    needle = re.sub(r"\W", "", phrase).lower()

    def ratio(i):
        return SequenceMatcher(None, hay[i:i + len(needle)], needle, autojunk=False).ratio()

    best = max(range(max(1, len(hay) - len(needle) + 1)), key=ratio)
    boxes = [tp.get_charbox(index[i]) for i in range(best, min(len(index), best + len(needle)))]
    height = page.get_size()[1]
    groups = []  # one per printed line
    for left, bottom, right, top in boxes:
        x, y, end = left * SCALE, (height - (bottom + top) / 2) * SCALE, right * SCALE
        if groups and x > groups[-1][-1][0] - 200:
            groups[-1].append((x, y, end))
        else:
            groups.append([(x, y, end)])
    return groups, ratio(best)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("spots", nargs="+", help='"PDFPAGE:words as printed"')
    ap.add_argument("--pdf", default=str(ROOT / "Book-of-Mormon-1830.pdf"))
    ap.add_argument("--out", default=str(ROOT / "work" / "collate"))
    args = ap.parse_args()
    out = ROOT / args.out
    doc = pdfium.PdfDocument(args.pdf)
    cells = []
    for spot in args.spots:
        number, phrase = spot.split(":", 1)
        p = int(number)
        page = doc[p - 1]
        pitt = page.render(scale=SCALE).to_pil().convert("RGB")
        other = Image.open(out / "warped" / f"p{p:04d}.jpg").convert("RGB")
        groups, score = locate(page, phrase)
        for group in groups:
            x0 = min(v[0] for v in group) - 60
            x1 = max(v[2] for v in group) + 110
            y = sorted(v[1] for v in group)[len(group) // 2]
            if x1 - x0 < 260:
                x0, x1 = x0 - 100, x1 + 60
            box = (int(x0), int(y - 30), int(x1), int(y + 34))
            a, b = pitt.crop(box), other.crop(box)
            k = min(3, 1000 / a.width)
            a = a.resize((int(a.width * k), int(a.height * k)), Image.LANCZOS)
            b = b.resize(a.size, Image.LANCZOS)
            cell = Image.new("RGB", (1000, 2 * a.height + 20), (30, 30, 160))
            draw = ImageDraw.Draw(cell)
            draw.rectangle((0, 0, 1000, 13), fill=(255, 255, 0))
            draw.text((3, 1), f"p{p} {phrase} (match {score:.2f})", fill="black")
            cell.paste(a, (0, 14))
            cell.paste(b, (0, 17 + a.height))
            cells.append(cell)
    sheet = Image.new("RGB", (1000, sum(c.height + 8 for c in cells)), "white")
    y = 0
    for cell in cells:
        sheet.paste(cell, (0, y))
        y += cell.height + 8
    sheet.save(out / "crops.jpg", quality=90)
    print(out / "crops.jpg")


if __name__ == "__main__":
    main()
