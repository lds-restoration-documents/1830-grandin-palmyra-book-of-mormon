#!/usr/bin/env python3
"""Compile book-of-mormon-1830-pages/page-*.md into one Markdown file (main text only).

Removes: HTML comments, any Marginal notes section, Footer: lines, **Header:**
running heads and printer's signature marks. Rejoins paragraphs that run across a
page break: a page whose first paragraph begins with the marker
`<!-- cont -->` continues the last paragraph of the previous page (the page
comment <!-- page NNN --> is left at the join). A <!-- page NNN --> comment is
put at the start of each page's text.

Usage:  python3 tools/compile_markdown.py [--pages-dir DIR] [--out FILE]
"""
import argparse
import datetime
import glob
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# Whole words the printer left a hyphen after at a page end (stray hyphens, not word breaks): never joined.
KEEP_HYPHEN = {'sat', 'the'}

FRONTMATTER = """---
title: The Book of Mormon (Palmyra, 1830)
translator: Joseph Smith Jr.
publisher: E. B. Grandin
place: Palmyra, N.Y.
publication_year: 1830
source_scan: https://archive.org/details/book-of-mormon-1830 (copy owned by the University of Pittsburgh, Darlington Memorial Library), checked against two Library of Congress copies of the same edition
transcription_method: AI-assisted transcription from page images (Claude Sonnet 5.5); one audit and one blind AI proofread of every page; owner review of 76 close calls; doubtful places compared with two Library of Congress copies and decided by the owner; no full human proofread
repository: https://github.com/lds-restoration-documents/1830-grandin-palmyra-book-of-mormon
version: "{version}"
---

"""


def build_version(pages_dir):
    """Latest release tag, build date and the short hash of the last commit that touched the page files,
    e.g. 'v1.0.0 (2026-10-31, 88a940d)'. '+modified' follows the tag when the page files differ from the
    tagged release (later commits or uncommitted edits); '+dirty' is added to the hash for uncommitted page edits.
    Without any tag: '2026-10-31+88a940d'."""
    def git(*a):
        return subprocess.run(['git', '-C', str(ROOT), *a], capture_output=True, text=True, check=True).stdout.strip()
    today = datetime.date.today().isoformat()
    try:
        h = git('log', '-1', '--format=%h', '--', str(pages_dir)) or 'uncommitted'
        dirty = bool(git('status', '--porcelain', '--', str(pages_dir)))
        if dirty:
            h += '+dirty'
        try:
            tag = git('describe', '--tags', '--abbrev=0')
        except subprocess.CalledProcessError:
            return f'{today}+{h}'
        if dirty or git('diff', '--name-only', tag, '--', str(pages_dir)):
            tag += '+modified'
        return f'{tag} ({today}, {h})'
    except (OSError, subprocess.CalledProcessError):
        return f'{today}+unknown'


def clean_page(t):
    t = re.sub(r'<!--\s*PDF page \d+\s*-->\n?', '', t)
    t = re.sub(r'<!--\s*cont\s*-->', '\x00', t)  # protect the marker through comment stripping
    t = re.sub(r'<!--.*?-->', '', t, flags=re.S)
    t = re.split(r'\n---\s*\n+### Marginal notes', t)[0]
    t = t.split('### Marginal notes')[0]
    t = re.sub(r'(?m)^\*\*Header:\*\*.*\n?', '', t)
    t = re.sub(r'(?m)^(- )?Footer:.*\n?', '', t)
    t = re.sub(r'(?m)^---+[ \t]*\n?', '', t)  # the rule above a Footer: line (it would otherwise be taken for the last paragraph)
    t = t.replace('\\*', '*')
    t = re.sub(r'(?<=\S)[ \t]{2,}(?=\S)', ' ', t)
    t = re.sub(r'[ \t]+$', '', t, flags=re.M)
    t = re.sub(r'\n{3,}', '\n\n', t).strip('\n')
    return t


# PDF pages added to this one copy after 1830 (library bookplate, Internet Archive notice, conservation
# record): transcribed in the page files, left out of the combined text.
SKIP_PAGES = {2, 4, 597}


def compile_pages(files):
    out = []
    joined = 0
    for f in files:
        n = int(f[-6:-3])
        if n in SKIP_PAGES:
            continue
        raw = open(f, encoding='utf-8').read()
        t = clean_page(raw)
        if not t.strip():
            continue
        paras = t.split('\n\n')
        first = paras[0]
        if first.startswith('\x00'):
            first = first.lstrip('\x00').lstrip()
            prev = out[-1].rstrip() if out else ''
            if not prev or prev.startswith(('#', '<!--')):
                raise SystemExit(f'page {n:03d}: <!-- cont --> but no paragraph to continue')
            if (prev.endswith('-') and first[:1].islower() and not prev.endswith(' -')
                    and prev[:-1].split(' ')[-1].lower() not in KEEP_HYPHEN):
                word, _, rest = first.partition(' ')
                out[-1] = prev[:-1] + word + f' <!-- page {n:03d} --> ' + rest
            else:
                out[-1] = prev + f' <!-- page {n:03d} --> ' + first
            joined += 1
            out.extend(p.replace('\x00', '') for p in paras[1:])
            continue
        out.append(f'<!-- page {n:03d} -->')
        out.extend(p.replace('\x00', '') for p in paras)

    text = '\n\n'.join(out) + '\n'
    return re.sub(r'\n{3,}', '\n\n', text), joined


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--pages-dir', default=str(ROOT / 'book-of-mormon-1830-pages'))
    ap.add_argument('--out', default=str(ROOT / 'book-of-mormon-1830.md'))
    args = ap.parse_args()

    files = sorted(glob.glob(str(Path(args.pages_dir) / 'page-*.md')))
    text, joined = compile_pages(files)
    text = FRONTMATTER.format(version=build_version(args.pages_dir)) + text
    Path(args.out).write_text(text, encoding='utf-8')
    print(f'{len(files)} pages, {joined} joins, {len(text.split())} words -> {args.out}')


if __name__ == '__main__':
    main()
