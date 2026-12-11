"""Shared helpers for the secondary (Library of Congress) scans. Standard library only."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAP_FILE = Path(__file__).resolve().parent / "secondary-map.json"
COPIES = {1: {"images": 608}, 2: {"images": 596}}


def image_path(copy, n):
    return ROOT / "sources" / f"loc-copy{copy}" / f"{n:04d}.jp2"


def parse_spec(spec):
    """'1-16,302' -> [1, ..., 16, 302]"""
    numbers = []
    for part in spec.split(","):
        a, _, b = part.strip().partition("-")
        numbers.extend(range(int(a), int(b or a) + 1))
    return numbers


def image_number(copy, pdf_page):
    """LOC image number showing our PDF page, or None if that copy has no image of it."""
    ranges = json.loads(MAP_FILE.read_text())["copies"][str(copy)]["ranges"]
    for first, last, image in ranges:
        if first <= pdf_page <= last:
            return image + (pdf_page - first)
    return None
