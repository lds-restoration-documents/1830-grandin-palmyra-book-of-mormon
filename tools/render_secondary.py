#!/usr/bin/env python3
"""Cut secondary-scan images into the same crops as render_pages.py, named by OUR PDF page number.

For each PDF page N that the chosen Library of Congress copy has, this writes under <out>/copy<C>/:
  pNNNN_0_overview.jpg   whole photograph, low resolution
  pNNNN_1_top.jpg        top half of the page (overlaps the bottom half slightly)
  pNNNN_2_bottom.jpg     bottom half

The photographs include the binding, the page edges and sometimes a strip of the facing page, so they are
not trimmed. Images must already be downloaded (fetch_secondary.py).

Requires: Pillow with JPEG 2000 support.

Usage:
  python3 tools/render_secondary.py --pages 142,145
  python3 tools/render_secondary.py --copy 2 --pages 7 --scale 1     # full resolution
"""
import argparse
import sys
from pathlib import Path

from PIL import Image

from secondary import COPIES, ROOT, image_number, image_path, parse_spec


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--copy", type=int, choices=sorted(COPIES), default=1)
    ap.add_argument("--pages", required=True, help="our PDF page numbers, e.g. 142,145,300-302")
    ap.add_argument("--scale", type=float, default=0.5, help="fraction of full resolution (default: 0.5)")
    ap.add_argument("--out", default=str(ROOT / "work" / "secondary"), help="output directory")
    args = ap.parse_args()

    out = Path(args.out) / f"copy{args.copy}"
    out.mkdir(parents=True, exist_ok=True)
    missing = 0
    for page in parse_spec(args.pages):
        n = image_number(args.copy, page)
        if n is None:
            print(f"PDF page {page}: no image in copy {args.copy}")
            missing += 1
            continue
        source = image_path(args.copy, n)
        if not source.exists():
            print(f"PDF page {page}: image {n} not downloaded "
                  f"(python3 tools/fetch_secondary.py --copy {args.copy} --images {n})")
            missing += 1
            continue
        im = Image.open(source).convert("RGB")
        if args.scale != 1:
            im = im.resize((round(im.width * args.scale), round(im.height * args.scale)), Image.LANCZOS)
        w, h = im.size
        my, pad = h // 2, h // 20
        im.crop((0, 0, w, my + pad)).save(out / f"p{page:04d}_1_top.jpg", quality=88)
        im.crop((0, my - pad, w, h)).save(out / f"p{page:04d}_2_bottom.jpg", quality=88)
        im.resize((w // 3, h // 3)).save(out / f"p{page:04d}_0_overview.jpg", quality=70)
        print(f"PDF page {page}: copy {args.copy} image {n}")
    if missing:
        sys.exit(1)


if __name__ == "__main__":
    main()
