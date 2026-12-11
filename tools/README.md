# tools

The scripts and instructions used to produce the files in this repository. The page files in
`../book-of-mormon-1830-pages/` are the source of truth; the combined text files are generated from them.
(Adapted from the tooling in the sibling `1828-phinney-cooperstown-bible` repo.)

## Pipeline

1. **Render the scan** (needs the scan PDF, which is not in this repo, and `pip install pypdfium2 pillow`):
   `python3 tools/render_pages.py "Book of Mormon 1830.pdf" --out work [--pages 1-16,302] [--scale 4]`
   writes a top and a bottom crop, a low-resolution overview and the PDF's own noisy OCR text (if any) for each page.
2. **Transcribe**: AI agents (Claude) read the crops and write one `page-NNN.md` per page following
   [transcription-spec.md](transcription-spec.md). Pages may then be audited against the scan per
   [audit-spec.md](audit-spec.md). This step is done by agents, not by a script.
3. **Rebuild the combined files** from the page files (Python 3, standard library only; run from anywhere):
   ```
   python3 tools/compile_markdown.py     # -> book-of-mormon-1830.md
   python3 tools/make_plaintext.py       # -> book-of-mormon-1830.txt        (from book-of-mormon-1830.md)
   python3 tools/make_sparse.py          # -> book-of-mormon-1830-sparse.txt (from book-of-mormon-1830.md)
   ```
   Each script writes to the repo root by default; `--out` redirects the output. Run in that order.

## Notes on the scripts

- `compile_markdown.py` strips comments, running heads, footers and any marginal-notes section, and rejoins paragraphs
  that run across a page break. The join is driven by the `<!-- cont -->` marker the transcriber puts at the start of a
  continued paragraph (the 1830 text has long paragraphs and no verse numbers, so punctuation heuristics are not reliable).
  It aborts if a `<!-- cont -->` has no paragraph to continue.
- **Frontmatter and version.** `compile_markdown.py` puts a YAML block at the top of `../book-of-mormon-1830.md` (and only there), built from the `FRONTMATTER` template in the script; edit the template, never the generated file. `version` comes from `build_version()`, e.g. `v1.0.0 (2026-10-31, 57bd47d)`: the latest release tag, the build date and the short hash of the last commit that touched `book-of-mormon-1830-pages/`; `+modified` follows the tag when the page files differ from the tagged release, and `+dirty` follows the hash for uncommitted page edits. `frontmatter.strip_frontmatter()` removes the block, and `frontmatter.txt_header()` gives the one-line `#` header (with `sparse, ` for the sparse file) that `make_plaintext.py` and `make_sparse.py` put at the top of the two `.txt` files, matching the sibling repos; `make_plaintext.py`, `make_sparse.py` and `make_typo_catalog.py` call it, and any new script that reads the `.md` must too. To cut a release: commit page changes, tag, rebuild, check the version has no `+modified`/`+dirty`, then commit the rebuilt `.md`.
- `make_sparse.py` keeps only the PDF page ranges in `PAGE_RANGES`: the title page (PDF 5, translated from the plates) and the Book of
  Mormon text (PDF 9–592). On the title page the 1830 imprint paragraphs (author, printer, place, year; `IMPRINT_PREFIXES`) are dropped. The title-page
  verso, Preface, testimonies and library notes are left out.
- Differences from the Phinney tooling: single-column pages (two crops, not four), no verses, no marginal notes, no reference letters,
  no tables-specific or Apocrypha logic.

## Secondary scans

For checking doubtful places against other copies (see `../secondary-sources.md`, which also gives the rule for when a page file may be changed from one):

- `fetch_secondary.py` (standard library only) downloads Library of Congress page images into `../sources/` (gitignored; all of copy 1 is about 1.3 GB). It resumes, and stops if the server refuses or rate-limits.
- `render_secondary.py` (needs `pillow` with JPEG 2000 support) cuts downloaded images into overview, top and bottom crops in `../work/secondary/copy<N>/`, named by **our** PDF page numbers.
- `secondary.py` holds their shared helpers; `secondary-map.json` maps our PDF page numbers to the Library's image numbers.
- Comparing whole pages (needs the packages in `requirements-collate.txt`; procedure in `../secondary-sources.md`):
  `collate_images.py` aligns a Library page to the scan and makes review sheets of the places where the ink differs;
  `collate_words.py` (also needs the `tesseract` program) lists words where the page files disagree with machine readings of both scans (with `--differences`, words that readings of both Library of Congress copies give differently from the page file);
  `collate_edges.py` shows each line's gutter-side end from both scans, where lost text is not always flagged;
  `collate_crops.py` shows chosen words from both scans. Output goes to `../work/collate/`. All hits are leads to be judged by eye.

## Review app

`review/review_app.py` (standard library only; `pypdfium2` and `pillow` are needed to show the scan) is a small local web app for working
through `../../review-checklist.md`: it shows each item beside the scan, lets you confirm it, edit the text on the spot or skip it,
saves your decisions to `../../review-decisions.json`, and can rebuild the three combined files. Run `python3 tools/review/review_app.py`
and open http://127.0.0.1:8765.

`review/make_waiting_review.py` (needs the packages in `requirements-collate.txt`, the scan PDF and both Library copies) builds
`../../work/waiting-review/index.html`, a page for deciding the "Waiting for the owner" readings of `../../secondary-sources.md`:
the three scans at each place beside the page text, with the decisions exported as text. It changes no file. When that table changes,
update `review/waiting-items.py` to match. `proofread-spec.md` and `audit-spec.md` are the instructions the proofreading and auditing agents followed.

## Typo catalog

`make_typo_catalog.py` (standard library only) builds `../printer-typos.md`: it finds each form in a curated list of printer's typos and misspellings in `../book-of-mormon-1830.md` and writes its PDF page, printed page and context, so the catalog stays in sync with the text. The list of forms (and the spellings deliberately left out, such as `shew`) is in the script; run `python3 tools/make_typo_catalog.py`.
