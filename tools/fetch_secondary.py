#!/usr/bin/env python3
"""Download page images of the Library of Congress copies of the 1830 Book of Mormon.

Files go to sources/loc-copy<N>/NNNN.jp2 (gitignored), numbered by the Library's *image* number,
which is not our PDF page number (see secondary-map.json). Files already present are skipped, so an
interrupted run can resume. Requests are sequential with a pause between them, and the run stops at
once if the server refuses (403) or rate-limits (429).

Standard library only.

Usage:
  python3 tools/fetch_secondary.py                       # all of copy 1 (about 1.3 GB)
  python3 tools/fetch_secondary.py --copy 2 --images 6-7 # selected images of copy 2
  python3 tools/fetch_secondary.py --copy 2 --pages 297  # by our PDF page number, via the map
"""
import argparse
import http.client
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

from secondary import COPIES, ROOT, image_number, image_path, parse_spec

URL = "https://tile.loc.gov/storage-services/public/rbc/2015gen34953c{copy}/{n:04d}.jp2"
JP2_SIGNATURE = b"\x00\x00\x00\x0cjP  \r\n\x87\n"
USER_AGENT = "text-corpus-fetch/1.0"


def download(copy, n, dest, retries=3):
    url = URL.format(copy=copy, n=n)
    for attempt in range(1, retries + 1):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
            with urllib.request.urlopen(req, timeout=120) as resp:
                length = resp.headers.get("Content-Length")
                data = resp.read()
            if not data.startswith(JP2_SIGNATURE):
                raise ValueError("not a JP2 file")
            if length and len(data) != int(length):
                raise ValueError(f"short read: {len(data)} of {length} bytes")
            part = dest.with_suffix(".part")
            part.write_bytes(data)
            part.replace(dest)
            return len(data)
        except urllib.error.HTTPError as e:
            if e.code in (403, 429):
                sys.exit(f"stopped: HTTP {e.code} for {url}")
            error = e
        except (OSError, ValueError, http.client.HTTPException) as e:
            error = e
        if attempt < retries:
            time.sleep(10 * attempt)
    raise RuntimeError(f"{url}: {error}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--copy", type=int, choices=sorted(COPIES), default=1)
    group = ap.add_mutually_exclusive_group()
    group.add_argument("--images", help="LOC image numbers, e.g. 1-20,302 (default: all)")
    group.add_argument("--pages", help="our PDF page numbers, mapped through secondary-map.json")
    ap.add_argument("--delay", type=float, default=1.0, help="seconds between requests (default: 1)")
    args = ap.parse_args()

    total = COPIES[args.copy]["images"]
    if args.pages:
        numbers = []
        for page in parse_spec(args.pages):
            n = image_number(args.copy, page)
            if n is None:
                print(f"PDF page {page}: no image in copy {args.copy}")
            else:
                numbers.append(n)
    else:
        numbers = parse_spec(args.images) if args.images else range(1, total + 1)

    failed = []
    fetched = 0
    for n in numbers:
        dest = image_path(args.copy, n)
        if dest.exists():
            continue
        dest.parent.mkdir(parents=True, exist_ok=True)
        try:
            size = download(args.copy, n, dest)
        except RuntimeError as e:
            print(f"FAILED {e}", flush=True)
            failed.append(n)
        else:
            fetched += 1
            print(f"{dest.relative_to(ROOT)} {size}", flush=True)
        time.sleep(args.delay)
    print(f"fetched {fetched}, failed {len(failed)} {failed if failed else ''}")
    if failed:
        sys.exit(1)


if __name__ == "__main__":
    main()
