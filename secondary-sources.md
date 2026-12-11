# Secondary scan sources

The transcription is of **one copy**: the University of Pittsburgh's Darlington Memorial Library copy. This file records scans of other copies that can help read places that are faded, damaged or clipped there. The text pages have been compared with copy 1 by flagged places, not by a line-by-line collation. The clipped places on PDF 6, 126, 142, 145 and 558 have been completed from copy 1 (577 was checked and needed no change; see `transcription-notes.md` §6e), and the other close calls of `review-checklist.md` have been compared without editing (§6f). PDF 9–592 have been compared page by page (§6g, §6h, §6k, §6l, §6m, §6o, §6p, §6q, §6r, §6s, §6t, §6u, §6v, §6w, §6x, §6y, §6z, §6aa, §6ab, §6ac, §6ad, §6ae, §6af, §6ag), and the word comparison alone has been run over PDF 9–592 (§6i), with a further pass on the Pitt readings alone (§6j).

## Summary of results

(Moved from `README.md`. Section numbers refer to `transcription-notes.md`.)

The goal is the text as printed in the 1830 edition, not only as it appears in the Pittsburgh copy. Scans of two other copies, held by the Library of Congress, are listed below for checking faded, damaged or clipped places. Where the Pittsburgh scan is worn, damaged or unclear and the Library of Congress copies are clearer, the text follows them; where the copies were genuinely printed differently (corrections made during the print run), the Pittsburgh reading is kept and the difference is recorded here. The words and marks cut off at the edge of the main scan on four pages have been completed from one of them (see [transcription-notes.md](transcription-notes.md) §6e); a set of other doubtful readings has also been compared (§6f), without changing the text. The whole text, PDF pages 9–592, has also been compared page by page with one of them (§6g, §6h, §6k–§6m, §6o–§6z, §6aa–§6ai), which led to twelve transcription errors being found and fixed and two punctuation marks cut off on PDF page 126 being restored, and showed a few words on PDF pages 73, 83, 119 and 148 that are spelled differently in one or both of the Library of Congress copies (the text here follows the Pittsburgh copy), as well as three commas on PDF page 208 that differ between the copies, four misprints on PDF page 209 and one on 212 that the Library of Congress copies do not have, a full stop missing on PDF page 227, and small differences in wording, spelling or punctuation on PDF pages 279, 282, 283, 290, 291, 310, 346, 347, 355, 482, 487, 494, 496, 501, 511, 536, 539, 550 and 579, with a few more on PDF pages 517–530 and 546 where only one of the two copies differs. An automated comparison of the words alone over PDF pages 9–592 (§6i, §6j) led to fourteen more being fixed; the comparison looked at the places an image program flagged and was not a line-by-line reading. Thirty-six doubtful readings it left open were then reviewed by the owner and changed (§6aj); fifteen were kept. Of the differences between the copies that were recorded, all but a few were found to be real printing differences (kept as Pittsburgh prints them), and three that could not be sorted were decided by the owner (§6ak).

## The sources in use

Both are in the Rare Book and Special Collections Division of the Library of Congress (catalogue record: `https://www.loc.gov/item/49034953/`). The Library's record says it is not aware of any U.S. copyright or other restrictions; credit line: "Library of Congress, Rare Book and Special Collections Division".

| | **Copy 1 (primary secondary)** | **Copy 2 (third witness)** |
|---|---|---|
| Item | `rbc.2015gen34953c1` | `rbc.2015gen34953c2` |
| Item page | https://www.loc.gov/resource/rbc.2015gen34953c1/ | https://www.loc.gov/resource/rbc.2015gen34953c2/ |
| Images | 608, color JPEG 2000, text pages about 3000 × 4500 px | 596, same kind |
| Downloaded | all (about 1.3 GB) | only selected images, fetched as needed |
| Preface (PDF 7–8) | **no image of it**: the title-page verso is followed by printed p. 5 | present |
| Condition for reading | lies fairly flat; both page edges are normally whole. Foxing, stains and patches of faint inking | tighter binding: text often runs into the gutter, especially line ends on even-numbered pages |
| Marks of the copy | handwriting on a front leaf and the title page (signed Chas. S. Albertson); "Martin Harris" handwritten on a rear leaf (image 605) | Library of Congress bookplate and a pasted bookseller's description |
| Page map | every image checked by its running head or page opening | spot checks only (about 35 pages) |

For comparison, the Pitt PDF's page images are far smaller (about 370 × 660 pt pages, roughly 760 × 1370 px as embedded).

Image files are at `https://tile.loc.gov/storage-services/public/rbc/2015gen34953c<copy>/NNNN.jp2`. The HTML item page refused automated fetching; the JSON record (`https://www.loc.gov/item/49034953/?fo=json`) and the image files did not.

## Using them

```
python3 tools/fetch_secondary.py                          # all of copy 1, into sources/ (gitignored)
python3 tools/fetch_secondary.py --copy 2 --pages 7-8     # some pages of copy 2, by our PDF page number
python3 tools/render_secondary.py --pages 142,145         # crops of copy 1 into work/secondary/copy1/
python3 tools/render_secondary.py --copy 2 --pages 7
```

LOC image numbers are **not** our PDF page numbers. `tools/secondary-map.json` holds the correspondence; the scripts' `--pages` option uses it.

| | Our PDF pages | LOC image |
|---|---|---|
| Copy 1 | 5–6 | PDF + 1 |
| Copy 1 | 9–235 | PDF − 1 |
| Copy 1 | 236–594 | PDF + 7 |
| Copy 2 | 5–594 | PDF − 1 |

Copy 1 images 235–242 are extra photographs of PDF pages 230–235; the map skips them, but they can be viewed if the mapped image of one of those pages is poor. Covers, endpapers and the colour chart are not mapped.

## Rule for using a secondary copy

Set by the owner (revised 2026-12-10). The aim is the text **as printed in the 1830 edition**, not the text of one physical copy, so the Pitt scan is one witness among three. Copies can also **genuinely differ**, because corrections were made during the print run (stop-press changes), and such a difference is part of the edition, not damage.

- **Wear, damage and image quality:** where Pitt differs from the Library of Congress copies only because of wear, a broken or filled letter, a stain, a speck, a clipped edge or a poor image, and the Library of Congress copies are clearer, the page file follows them. Where the copies agree with each other against Pitt, and Pitt's mark is a flaw rather than type, that is the usual sign. Log each change in `transcription-notes.md`, naming the copy and the reason.
- **Real printing differences** (a different word, letter, spelling or mark that is clearly in the type of one copy, such as a stop-press correction) are not damage: keep the Pitt reading and record the difference here. If the copies disagree with each other, the Pitt reading stays unless it is plainly flawed.
- A secondary copy is never a reason to "correct" a printer's error that all the copies share.
- When it is unclear whether a difference is wear or press variation, keep Pitt and list it for the owner.

Earlier rule (until 2026-12-10): change a page only where Pitt was truly unreadable or clipped, and report every other difference without applying it. The differences listed below were recorded under that rule and have not yet been re-sorted under the new one.

## Differences sorted under the revised rule (2026-12-10)

Every difference recorded as "copies 1 and 2 against Pitt" was viewed again in all three copies at high magnification (PDF 73, 83, 208, 209, 212, 227, 487, 494, 496, 501, 511, 536, 539, 550, 579). In nearly all the type itself differs (a different letter, word or mark clearly printed), so they are **real printing differences, not wear**, and the page files keep the Pitt reading: 73 "deliteth", 83 "resurection" (three), 208 (the three commas), 209 "tbat", "nnto", "Lananites", "verry", 212 "confered", 487 "to morrow", 494 "break" and "behold", 496 "flesh, and", 501 "hoops", 511 "in my name", 536 "Friends I have none", 550 "ro", 579 "elder priest". Where only copy 1 differs (119, 148, 279, 282, 283, 290, 291, 310, 346, 347, 355, 482, 517–530, 546), copy 2 agrees with Pitt, so Pitt stays. Three could not be sorted and went to the owner, who kept PDF 227 (no full stop after "death") and 539 ("spotless,") as Pitt and changed PDF 496 "wben" to "when" as wear.

## Observations so far

- **PDF 73 and 83: genuine differences between copies** (§6j, §6k). Pitt prints "deliteth" (the second of two on PDF 73) and, three times on PDF 83, "resurection"; copies 1 and 2 print "delighteth" and "resurrection". Page files follow Pitt.
- **PDF 119** (§6m): Pitt and copy 2 print "fo" where copy 1 prints "for" (weak r). Page file follows Pitt.
- **PDF 126** (§6m): line ends near the foot are cut off in Pitt; a comma and a colon were taken from copy 1.
- **PDF 148** (§6o): Pitt and copy 2 print "obout" where copy 1 prints "about". Page file follows Pitt.
- **PDF 208** (§6q): three punctuation differences. Pitt lacks the commas that copies 1 and 2 print in "a city, which" and "yea, in the city", and prints one in "daughters, of" that they lack. Page file follows Pitt.
- **PDF 209** (§6r): Pitt prints "tbat", "nnto", "Lananites" and "verry" where copies 1 and 2 print the correct words. With PDF 208 and 212 ("confered") this points to a less corrected state in Pitt of the outer forme of signature 13 (PDF 197, 200, 201, 204, 205, 208, 209, 212); the other five pages of that forme show no differences (§6s). Page files follow Pitt.
- **PDF 511** (§6af): Pitt prints "which is in my name?" where copies 1 and 2 print "which is my name?". Page file follows Pitt.
- **PDF 517–530** (§6af): copy 1 alone differs from Pitt and copy 2 on PDF 517, 518, 520, 521, 525, 528, 529 and 530 (commas, "adolatrys", "murderers", "stireth", "scence", "desolation"). Page files follow Pitt.
- **PDF 536** (§6ag): Pitt prints "but I have not. Friends I have none"; copies 1 and 2 print "but I have not; and ore I have none". Page file follows Pitt.
- **PDF 539, 546, 550** (§6ag): "spotless," / "spotless;" (539), "ro" / "no" (550); copy 1 alone prints "brethren" for "brethern" (546). Page files follow Pitt.
- **PDF 579** (§6ah): Pitt prints "the elder priest"; copies 1 and 2 print "the elder or priest". Page file follows Pitt.
- **PDF 227** (§6r): no full stop after "death" in Pitt; copies 1 and 2 print one. Page file follows Pitt.
- **Clipped pages:** done for those first listed, plus PDF 126; the changes are listed in `transcription-notes.md` §6e. One difference there is reported and not applied (PDF 577, "wben" in Pitt, "when" in copy 1).
- **PDF 294** (checked, not edited): copy 1 prints "Anti-Nephi-Lehies" clearly, agreeing with the current reading.
- **PDF 486** (checked, not edited): copy 1 shows the same odd letter in "do yo?r alms" as Pitt, looking like "yoar". It is therefore probably in the type or forme and not damage to the Pitt copy. The page file reads "your" (owner's decision).
- **Close calls** (checked, not edited): see `transcription-notes.md` §6f. Copies 1 and 2 differ from the page file on PDF 158 ("Lord.—"), 212 ("conferred" where Pitt prints "confered") and 587 ("Moroni.").
- **PDF 177** folio: the last digit is blotted in Pitt and both Library of Congress copies; written "17◊".

## Comparison progress and next steps

State as of 2026-12-10. The page-by-page comparison of the whole text, PDF 9–592, with copy 1 is finished.

**Done:** clipped places (§6e of `transcription-notes.md`); the other close calls of `review-checklist.md` (§6f); page-by-page comparison of **PDF 9–33** (§6g), which also found one error on PDF 134; **PDF 34–58** (§6h), with no differences between copies and no transcription errors found; **PDF 59–83** (§6k), with differences on PDF 73 and 83 and no new transcription errors; **PDF 84–108** (§6l), with no differences in wording and no transcription errors (two punctuation questions below); **PDF 109–133** (§6m), with one difference between copies (PDF 119), two clipped punctuation marks restored on PDF 126 and three punctuation questions; **PDF 134–158** (§6o), with one difference between copies (PDF 148), no page changes and one punctuation question (PDF 153); **PDF 159–183** (§6p), with no differences in wording, no page changes and no new questions; **PDF 184–208** (§6q), with three punctuation differences between copies on PDF 208, no page changes and two punctuation questions (PDF 184, 203); **PDF 209–233** (§6r), with differences between copies on PDF 209, 212 and 227, no page changes and four punctuation questions (PDF 214, 215, 225, 230); **PDF 197, 200, 201, 204 and 205** read line by line in all three copies (§6s), with no differences; **PDF 234–258** (§6t), with two transcription errors fixed (PDF 244, 248) and four punctuation or letter questions (PDF 235, 239, 242, 250); **PDF 259–283** (§6u), with differences between copies on PDF 279, 282 and 283, no page changes and three punctuation questions (PDF 263, 265, 272); **PDF 284–308** (§6v), with differences between copies on PDF 290 and 291, no page changes and three punctuation questions (PDF 285, 289, 290); **PDF 309–333** (§6w), with one difference between copies on PDF 310, no page changes and two punctuation questions (both PDF 311). **Word comparison** over PDF 9–592 (§6i): 11 more transcription errors fixed, and 3 more in the Pitt-only pass (§6j). PDF 74 and 87 were checked only for the word "condescension(s)". **Two-copy word check** of PDF 9–233 (§6x): one transcription error fixed (PDF 214). **PDF 334–358** (§6y), with differences between copies on PDF 346, 347 and 355, no page changes and four punctuation or letter questions (PDF 335, 346, 350, 356). **PDF 359–383** (§6z): one transcription error fixed (PDF 372) and one punctuation question (PDF 375). **PDF 384–408** (§6aa), with no page changes and two letter or punctuation questions (PDF 396, 397). **PDF 409–433** (§6ab): one transcription error fixed (PDF 430) and one punctuation question (PDF 413). **PDF 434–458** (§6ac), with no page changes and one punctuation question (PDF 448). **PDF 459–483** (§6ad): two transcription errors fixed (PDF 466, 476), one difference between copies (PDF 482) and three punctuation questions (PDF 466, 476, 479). **PDF 484–508** (§6ae): no page changes, five differences between copies (PDF 487, 494, 496, 501) and one punctuation question (PDF 492). **PDF 509–533** (§6af): no page changes; one difference between copies (PDF 511) and several where copy 1 alone differs (PDF 517–530). **PDF 534–558** (§6ag): no page changes; differences between copies on PDF 536, 539 and 550, one in copy 1 only (PDF 546) and one punctuation question (PDF 544). **PDF 559–583** (§6ah): one transcription error fixed (PDF 580); one difference between copies (PDF 579) and two punctuation questions (PDF 576, 580). **PDF 584–592** (§6ai): no page changes and two letter or punctuation questions (PDF 586, 589).

**Open (as of 2026-12-10):** (1) the front and back matter, PDF 1–8 and 593–598, has not been compared with the Library of Congress copies (copy 1 has no preface); (2) optional full human proofread. **Earlier next-step note:** nothing is left of the page-by-page comparison (PDF 9–592); the `--differences` word check has been run over the same range (§6t–§6ai). The owner's decisions on the doubtful readings have been applied (below). The front and back matter (PDF 1–8, 593–598) has not had this comparison. (Copy 1 has no preface, PDF 7–8.)

**Doing a batch** (how the comparison was done, for re-checking any page range `A-B`):

1. Once: `python3 -m venv work/venv && work/venv/bin/pip install -r tools/requirements-collate.txt`; install `tesseract`; have `Book-of-Mormon-1830.pdf` in the repo root and copy 1 in `sources/loc-copy1/` (`tools/fetch_secondary.py`).
2. `work/venv/bin/python tools/collate_images.py --pages A-B`, then look at **every** `work/collate/sheetNN.jpg`. A page marked CHECK ALIGNMENT needs its sheets checked for misalignment first; if it did not align (as on the faint PDF 66–67, §6k), compare it another way and say how. Each run replaces the sheets. Then run `work/venv/bin/python tools/collate_edges.py --pages A-B` and look at every `work/collate/edgeNN.jpg`: text lost at the Pitt gutter is not always flagged. PDF 9–592 have had this line-end view (§6m–§6ai).
3. `work/venv/bin/python tools/collate_words.py --pages A-B --differences` (needs copy 2 for those pages). Judge each hit by eye with `collate_crops.py "PAGE:words"`; most are OCR noise (a dropped "I", a dropped word at a line start). On some pages the tool's page trim cuts off line ends (many hits with words cut short); check those pages again with a wider trim (§6x).
4. A difference **between the copies** is sorted by the rule above (wear: follow the clearer copy; a real printing difference: keep Pitt and record it). A **transcription error** (our scan clearly prints something else) is corrected from our scan. When one is found, search the page files for the same word elsewhere and check those too.
5. Record the batch in a new subsection of §6 (like §6g), update this section, rebuild the combined files and `printer-typos.md`. Do not claim a line-by-line reading.

**Decided by the owner (2026-12-10)**, with `tools/review/make_waiting_review.py` (the three scans beside the page text; the decisions were exported and applied; §6aj of `transcription-notes.md`). Nothing is waiting now.

- **Changed (36):** PDF 86 "name." · 110 "saints," · 117 "stripes," · 153 "with them;" at the foot of the page · 158 "Lord.—" · 184 "unto me," · 215 "all the" (hyphen removed) · 230 "Amlicites," · 235 "God," · 239 "Devil;" · 250 "judgment," · 263 "men," · 272 "God," · 285 "him," · 289 "God." · 290 "state," · 311 "And now" and "thyself knowest" · 320 "would" · 335 "righteousness." · 346 "battle," · 371 "soldier," · 397 "end," · 417 "dissensions" · 448 "up," · 466 "cut off" · 476 "repent," · 479 "us," · 492 "Gospel." · 497 "number" · 500 "multitude" · 577 "when" · 580 "him," · 586 "them and" · 587 "son Moroni." (italic summary) · 589 "mercy".
- **Kept as they were (15):** PDF 99 "cut off" · 112 and 203 running heads with a period · 214 no mark after "whole" · 225 no mark after "the last day" · 242 "came" · 265 no mark after "Alma" · 350 "faith;" · 356 "these" · 375 no mark after "had" · 396 "carried" · 413 "them," · 486 "your" · 544 no mark after "me" · 576 "slain,".

**Repository state (2026-12-10):** all of the secondary-source work is committed as v1.1.0 (the tag was moved on 2026-12-11 to take in the `◊` on PDF 177 and the shorter README section). `work/` and `sources/` are gitignored working data and were partly cleared (the venv is recreated with `python3 -m venv work/venv && work/venv/bin/pip install -r tools/requirements-collate.txt`; images are fetched on demand with `tools/fetch_secondary.py --copy N --pages ...`).

## Other candidates found, not in use

| Source | What it is | Why not used |
|---|---|---|
| McGill University Library copy, https://archive.org/details/McGillLibrary-rbsc_book-mormon_OCTAVO-6525-22415 | another catalogued 1830 copy; 300 ppi JP2 zip (210 MB) | lower resolution; no rights statement; images not inspected. Fallback |
| Joseph Smith Papers, https://www.josephsmithpapers.org/paper-summary/book-of-mormon-1830/7 | the Church History Library copy, page by page | the linked terms of use bar automated access and reposting: **view by hand only**, as a tie-breaker; do not script downloads |
| https://archive.org/details/book-of-mormon-1830 JP2 zip | the **same Pitt copy** we transcribed, listed as 600 ppi (668 MB) | not a second witness, but may be sharper than the PDF for faded spots. Not downloaded or inspected |
