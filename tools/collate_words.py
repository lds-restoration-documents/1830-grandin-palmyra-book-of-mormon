#!/usr/bin/env python3
"""List words where our page files disagree with what two independent scans appear to read.

For each page the page file's words are aligned with (a) the OCR text layer of the Pitt PDF and (b) tesseract
readings of a Library of Congress copy, with and without its dictionary. A word is reported when the Pitt layer and
at least one reading of the other copy give the SAME different word. Every hit is only a lead: judge it BY EYE
(collate_crops.py) and change a page file only if the scan clearly prints something else.

Limits: punctuation and capitalisation differences are not reported; a word that both OCR engines misread the same
way is a false hit; an error that either engine "corrects" the same way we did is missed.

With --differences the question is turned round, to find places where the COPIES differ from Pitt: a word is reported
when readings of both Library of Congress copies give the same word and it is not the page file's. Both copies must be
downloaded for the pages. This catches differences the image comparison can miss (letters of like shape, such as n/u).

Requires: pypdfium2, pillow (with JPEG 2000), and the tesseract program. The scan PDF must be in the repository root
and the secondary images downloaded (fetch_secondary.py).

Usage:
  python3 tools/collate_words.py --pages 34-58
  python3 tools/collate_words.py --pages 34-58 --differences
"""
import argparse
import difflib
import re
import subprocess
import tempfile
from pathlib import Path

import pypdfium2 as pdfium
from PIL import Image

from secondary import COPIES, ROOT, image_number, image_path, parse_spec


def words(text):
    text = re.sub("[-\u2014~\u00ac\ufffe\x02]\\s*\r?\n\\s*", "", text)
    return re.findall(r"[A-Za-z]+", text.replace("\ufffe", ""))


def page_words(p):
    md = (ROOT / "book-of-mormon-1830-pages" / f"page-{p:03d}.md").read_text()
    md = re.sub(r"<!--.*?-->", "", md, flags=re.S).split("\n---")[0]
    return words(re.sub(r"^\*\*Header:.*$", "", md, flags=re.M))


def readings(doc, copy, p, tmp):
    image = Image.open(image_path(copy, image_number(copy, p))).convert("L")
    w, h = image.size
    # Trim the binding and page edges (positions suit copy 1: even printed pages are on the left).
    x0, x1 = (0.2, 0.94) if (p - 4) % 2 == 0 else (0.03, 0.82)
    png = Path(tmp) / f"{p}.png"
    image.crop((int(w * x0), int(h * 0.04), int(w * x1), int(h * 0.96))).resize(
        (int(w * (x1 - x0) * 0.75), int(h * 0.92 * 0.75)), Image.LANCZOS).save(png)

    def ocr(*extra):
        command = ["tesseract", str(png), "-", "--psm", "3", "-l", "eng", *extra]
        return subprocess.run(command, capture_output=True, text=True, check=True).stdout

    return {"pitt": doc[p - 1].get_textpage().get_text_range(),
            "copy": ocr(),
            "copy-nodict": ocr("-c", "load_system_dawg=0", "-c", "load_freq_dawg=0")}


def differences(ours, first, second):
    """Words where some reading of each copy agrees on something other than the page file's word."""
    a, b = (disagreements(ours, r) for r in (first, second))
    for key in sorted(set(a) & set(b)):
        # A word that any reading of either copy gives as we do is not listed in that reading.
        same = set(a[key].values()) & set(b[key].values())
        if same:
            yield show(ours, key, sorted(same)[0])


def show(ours, key, other):
    i, ours_text = key
    after = i + len(ours_text.split())
    return f"{' '.join(ours[max(0, i - 3):i])} [{ours_text} -> {other}] {' '.join(ours[after:after + 2])}"


def disagreements(ours, sources):
    found = {}
    for name, raw in sources.items():
        theirs = words(raw)
        matcher = difflib.SequenceMatcher(None, ours, theirs, autojunk=False)
        for tag, i1, i2, j1, j2 in matcher.get_opcodes():
            if tag == "equal" or i1 == 0 or i2 >= len(ours):
                continue
            a, b = ours[i1:i2], theirs[j1:j2]
            if "".join(a).lower() == "".join(b).lower():
                continue
            if len(a) == len(b):
                for k, (x, y) in enumerate(zip(a, b)):
                    if x.lower() != y.lower():
                        found.setdefault((i1 + k, x), {})[name] = y.lower()
            elif not (len(b) > len(a) and all(len(x) <= 2 for x in b)):
                found.setdefault((i1, " ".join(a)), {})[name] = " ".join(b).lower()
    return found


def compare(ours, sources):
    for key, seen in sorted(disagreements(ours, sources).items()):
        if "pitt" in seen and seen["pitt"] in [v for k, v in seen.items() if k != "pitt"]:
            yield show(ours, key, seen["pitt"])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--pages", required=True, help="our PDF page numbers, e.g. 34-58")
    ap.add_argument("--copy", type=int, choices=sorted(COPIES), default=1)
    ap.add_argument("--differences", action="store_true", help="report where both copies differ from the page file")
    ap.add_argument("--pdf", default=str(ROOT / "Book-of-Mormon-1830.pdf"))
    args = ap.parse_args()
    doc = pdfium.PdfDocument(args.pdf)
    with tempfile.TemporaryDirectory() as tmp:
        for p in parse_spec(args.pages):
            wanted = sorted(COPIES) if args.differences else [args.copy]
            missing = [c for c in wanted
                       if image_number(c, p) is None or not image_path(c, image_number(c, p)).exists()]
            if missing:
                print(f"p{p}: no downloaded image in copy {missing[0]}")
                continue
            ours = page_words(p)
            if args.differences:
                both = [{k: v for k, v in readings(doc, c, p, tmp).items() if k != "pitt"} for c in wanted]
                lines = differences(ours, *both)
            else:
                lines = compare(ours, readings(doc, args.copy, p, tmp))
            for line in lines:
                print(f"p{p}: {line}", flush=True)


if __name__ == "__main__":
    main()
