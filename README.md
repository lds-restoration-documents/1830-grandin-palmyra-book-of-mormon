# 1830 Grandin Palmyra Book of Mormon
[Markdown](#what-is-markdown) &amp; Plain Text extractions of the content of the 1830 edition of the Book of Mormon published by E.B. Grandin, Palmyra, New York, based on the manuscript copy provided by Oliver Cowdery, which he copied from the original manuscript dictated by Joseph Smith &amp; transcribed by Cowdery &amp; others April 1829 through June 1829. Extracted using AI.

## Files
* [book-of-mormon-1830.md](book-of-mormon-1830.md): the whole text in a single [Markdown](#what-is-markdown) file (about 273,000 words): title page, Preface, the Book of Mormon, and the testimonies of the Three and Eight Witnesses. A `<!-- page NNN -->` comment marks where each PDF page begins. The file begins with a YAML header (title, publisher, source scan, transcription method, repository, version).
* [book-of-mormon-1830.txt](book-of-mormon-1830.txt): the same text as plain text, with no [Markdown](#what-is-markdown), under a one-line `#` header (title, "AI draft, no full human proofread", repository URL).
* [book-of-mormon-1830-sparse.txt](book-of-mormon-1830-sparse.txt): plain text (with the same one-line header) of the Book of Mormon proper only: the title page (PDF page 5), which was translated from the plates, followed by the text (PDF pages 9–592, from the First Book of Nephi to "THE END."). It leaves out the 1830 imprint at the foot of the title page (author, printer, place and year), the title-page verso, the Preface, the testimonies and the library notes.
* [book-of-mormon-1830-pages/](book-of-mormon-1830-pages/): one [Markdown](#what-is-markdown) file per page of the scan (`page-001.md` to `page-598.md`), with running heads, headings and signature marks. File numbers are PDF page numbers (printed page number = PDF page − 4 in the main text). These are the source of truth; the three files above are generated from them.
* [printer-typos.md](printer-typos.md): a catalog of the likely printer's typos and misspellings in the 1830 text (about 160 occurrences, each with its page and context), leaving out spellings that were normal or intentional for the period, such as "shew".

## What is in the 1830 edition
The 1830 printing is unlike later editions, and the transcription keeps it that way:
* There are **no verse numbers**, no double columns, no footnotes, and no cross-references. The text is set in long paragraphs on a single wide column.
* Punctuation is sparse and very different from modern editions. Spelling, capitalization and grammar are kept exactly as printed, **printer's errors included**; nothing has been corrected from later editions.
* Chapters are numbered within each book. The first chapter of a book (and some others) has an italic summary.
* The books are named as printed: the First and Second Book of Nephi, the Book of Jacob, Enos, Jarom, Omni, the Words of Mormon, Mosiah, Alma, Helaman, then two successive books both headed "The Book of Nephi", then a book headed "Book of Mormon", then Ether and Moroni. The later divisions into numbered books (3 Nephi, 4 Nephi, Mormon) and into verses do not exist in this edition.

## Source
Extracted from the [PDF Scan](https://archive.org/download/book-of-mormon-1830/Book%20of%20Mormon%201830.pdf) of the physical book owned by the University of Pittsburgh's Darlington Memorial Library, hosted by [Archive.org](https://archive.org/details/book-of-mormon-1830). The aim is the text of the 1830 *edition*, not only of this one copy (see [Secondary sources](#secondary-sources)). The scan has 598 pages: covers and endpapers, the library bookplate and an Internet Archive notice (PDF pages 1–4), the title page and its verso (5–6), the Preface (7–8), the text (9–592), the two testimonies (593–594), blank pages, and a library conservation record and back endpaper (595–598). The PDF itself is not included in this repository.

## Secondary sources
The goal is the text as printed in the 1830 edition, not only as it appears in the Pittsburgh copy. Scans of two other copies, held by the Library of Congress, are listed in [secondary-sources.md](secondary-sources.md) for checking faded, damaged or clipped places. Where the Pittsburgh scan is worn, damaged or unclear and the Library of Congress copies are clearer, the text follows them; where the copies were genuinely printed differently (corrections made during the print run), the Pittsburgh reading is kept and the difference is recorded there. The words and marks cut off at the edge of the main scan on four pages have been completed from one of them (see [transcription-notes.md](transcription-notes.md) §6e); a set of other doubtful readings has also been compared (§6f), without changing the text. The whole text, PDF pages 9–592, has also been compared page by page with one of them (§6g, §6h, §6k–§6m, §6o–§6z, §6aa–§6ai), which led to twelve transcription errors being found and fixed and two punctuation marks cut off on PDF page 126 being restored, and showed a few words on PDF pages 73, 83, 119 and 148 that are spelled differently in one or both of the Library of Congress copies (the text here follows the Pittsburgh copy), as well as three commas on PDF page 208 that differ between the copies, four misprints on PDF page 209 and one on 212 that the Library of Congress copies do not have, a full stop missing on PDF page 227, and small differences in wording, spelling or punctuation on PDF pages 279, 282, 283, 290, 291, 310, 346, 347, 355, 482, 487, 494, 496, 501, 511, 536, 539, 550 and 579, with a few more on PDF pages 517–530 and 546 where only one of the two copies differs. An automated comparison of the words alone over PDF pages 9–592 (§6i, §6j) led to fourteen more being fixed; the comparison looked at the places an image program flagged and was not a line-by-line reading. Thirty-six doubtful readings it left open were then reviewed by the owner and changed (§6aj); fifteen were kept. Of the differences between the copies that were recorded, all but a few were found to be real printing differences (kept as Pittsburgh prints them), and three that could not be sorted were decided by the owner (§6ak).

## Changes in v1.1.0
* The whole text (PDF pages 9–592) was compared page by page with a Library of Congress copy (flagged places, not a line-by-line reading): 26 transcription errors were found and fixed, and clipped marks on PDF 126 restored.
* 37 doubtful readings, mostly punctuation on worn type, were decided by the owner and changed; the text now follows the clearer Library of Congress copies where the Pittsburgh scan is worn, and keeps genuine printing differences as Pittsburgh prints them.
* The front and back matter (PDF 1–8, 593–598) has not had this comparison.

## What is Markdown?
Markdown is a simple way of writing formatted text using plain characters, such as `#` for headings and `*asterisks*` for *italics*. A Markdown file is still readable as ordinary text, and can also be displayed with formatting.
* Learn more at [markdown.org](https://markdown.org/).
* Tools for displaying, editing, or converting Markdown files: [https://markdown.org/tools/](https://markdown.org/tools/)

## Artificial Intelligence
Extracted with Claude Code from Anthropic using the Sonnet 5.5 model.

Each page was transcribed from images of the scan (the PDF's own OCR was only a helper). Every page was then checked a second time against the scan by a separate AI agent, and a third time by another agent working blind from fresh high-resolution renders. The text is meant to show what the page shows, so the printer's spellings and errors, punctuation, hyphenation and paragraphing are kept as they appear. Where a mark was too worn to tell a comma from a period, the gap after it and whether the next word starts with a capital letter were used to decide (more space and a capital: a period; less space and a lowercase word: a comma). A few things are deliberately **not** reproduced: the thin space the type puts before `;`, `:`, `?` and `!`, and ink specks and stains that are not letters or punctuation.

**This is an AI transcription. Only its doubtful places have been checked by a person.** The check passes found and fixed a small number of dropped words and silently "corrected" printer's errors, so the text should be very close to the scan, but the book as a whole has not been proofread by a person. The 76 readings that the AI passes marked as close calls (worn type, punctuation marks that look like either a comma or a period, letters clipped at the scan edge, a few folios) were reviewed by a person against the scan: 45 were confirmed as they were and 31 were changed. The 54 doubtful readings left by the comparison with the Library of Congress copies were reviewed in the same way: 37 were changed and 17 kept as they were (§6aj, §6ak). Marks of punctuation on worn type are still the most likely places for a remaining error, and no passage is marked unreadable. For anything that matters, check the scan.

See [transcription-notes.md](transcription-notes.md) for how the text was extracted, the conventions used, what the audits found, and the borderline readings that remain.

The files [review-checklist.md](review-checklist.md) and [review-decisions.json](review-decisions.json) detail the 76 close calls that were reviewed by a person against the scan, and the decision on each (45 confirmed, 31 changed).

## Rebuilding the combined files
The page files are the source of truth. After editing any of them, regenerate the three combined files (Python 3, standard library only; run from the repository root):
```
python3 tools/compile_markdown.py   # book-of-mormon-1830.md
python3 tools/make_plaintext.py     # book-of-mormon-1830.txt
python3 tools/make_sparse.py        # book-of-mormon-1830-sparse.txt
```
See [tools/README.md](tools/README.md) for the full pipeline (rendering the scan, transcribing, auditing).
