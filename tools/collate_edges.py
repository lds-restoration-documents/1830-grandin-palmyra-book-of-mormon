#!/usr/bin/env python3
"""Show every line's gutter-side end of the main (Pitt) scan beside the aligned secondary copy.

The Pitt scan can lose letters or punctuation at the gutter without collate_images.py flagging the place. Gutter
side: the right edge of even PDF pages, the left edge of odd ones. Judge the sheets BY EYE.

Run collate_images.py on the same pages first (it writes the warped images used here).
Output: work/collate/edgeNN.jpg, six pages a sheet; each run replaces them.

Usage:
  work/venv/bin/python tools/collate_edges.py --pages 109-133
"""
import argparse

import numpy as np
import pypdfium2 as pdfium
from PIL import Image, ImageDraw

from collate_images import SCALE, lines_of
from secondary import ROOT, parse_spec


def column(doc, out, number):
    """One page: a row per printed line, Pitt end at left, the other copy at right."""
    pitt = doc[number - 1].render(scale=SCALE).to_pil().convert("RGB")
    other = Image.open(out / "warped" / f"p{number:04d}.jpg").convert("RGB")
    lines = lines_of(doc[number - 1])
    right_side = number % 2 == 0
    margin = np.percentile([l[2] for l in lines], 80) if right_side else np.percentile([l[1] for l in lines], 20)
    image = Image.new("RGB", (372, 16 + 70 * len(lines)), "red")
    draw = ImageDraw.Draw(image)
    draw.text((3, 2), f"p{number} {'right' if right_side else 'left'}: Pitt | copy", fill="white")
    for i, (y, left, right) in enumerate(lines):
        end = right if right_side else left
        if abs(end - margin) >= 45:  # short or indented line: still show the margin
            end = margin
        x0, x1 = (end - 105, end + 45) if right_side else (end - 45, end + 105)
        for k, source in enumerate((pitt, other)):
            crop = source.crop((int(x0), int(y - 28), int(x1), int(y + 30)))
            image.paste(crop.resize((182, 68), Image.BICUBIC), (k * 190, 16 + i * 70))
        draw.text((2, 16 + i * 70), str(i), fill="blue")
    return image


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--pages", required=True, help="our PDF page numbers, e.g. 109-133")
    ap.add_argument("--pdf", default=str(ROOT / "Book-of-Mormon-1830.pdf"))
    args = ap.parse_args()
    out = ROOT / "work" / "collate"
    doc = pdfium.PdfDocument(args.pdf)
    pages = [p for p in parse_spec(args.pages) if (out / "warped" / f"p{p:04d}.jpg").exists()]
    for old in out.glob("edge*.jpg"):
        old.unlink()
    count = 0
    for parity in (0, 1):
        group = [p for p in pages if p % 2 == parity]
        for s in range(0, len(group), 6):
            columns = [column(doc, out, p) for p in group[s:s + 6]]
            sheet = Image.new("RGB", (382 * len(columns), max(c.height for c in columns)), "red")
            for j, c in enumerate(columns):
                sheet.paste(c, (382 * j, 0))
            sheet.save(out / f"edge{count:02d}.jpg", quality=90)
            count += 1
    print(f"{len(pages)} pages, {count} sheets in {out}")


if __name__ == "__main__":
    main()
