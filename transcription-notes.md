# Transcription notes — 1830 Grandin Palmyra Book of Mormon

Companion to the `book-of-mormon-1830-pages/` folder (one markdown file per PDF page). This file records how the text was produced, the conventions used, and every place where the transcription is doubtful, illegible, or reflects a judgment call. Structure follows `../1828-phinney-cooperstown-bible/transcription-notes.md`. **Extraction is complete: all 598 PDF pages are transcribed, audited once against the scan, and then proofread a second time, blind, against fresh 4x renders (§6b). The 76 close calls were reviewed by a person (§6c); the book as a whole has not been proofread by a person.**

## 1. Source and method

- **Source:** `Book-of-Mormon-1830.pdf` (repo root, gitignored) from https://archive.org/details/book-of-mormon-1830 (University of Pittsburgh, Darlington Memorial Library copy). The scan is 598 PDF pages (about 367 x 659 pt each, single column; an Internet Archive digitization with a Pitt library conservation sheet near the end).
- **Layout (PDF pages):** 1 marbled endpaper with a cloth binding strip; 2 Pittsburgh Darlington Memorial Library bookplate (arms, motto CRUCE DUM SPIRO SPERO, typed shelfmark Dar. BX8623 1830); 3 blank endpaper; 4 Internet Archive digitization notice (identifier `bookofmormonacco1830smit`); 5 title page; 6 title-page verso (copyright notice, District of New-York, 11 June 1829; the scan is cropped at the right and slightly at the left edge, so line ends are cut off); 7–8 Preface (7 has no printed folio and the signature mark "1*"; 8 is folio IV; "THE AUTHOR." closes it, lower half blank); **9–592 the Book of Mormon text** (1 Nephi opens on 9, printed p. 5; printed page = PDF − 4; the Second Book of Nephi opens mid-page on 63 (printed 59), the Book of Jacob at the top of 127, Enos mid-page on 147, Jarom at the top of 150, Omni at the top of 152 the Words of Mormon mid-page on 155 (continuing to the foot of p. 157) the Book of Mosiah at the foot of 157 the Book of Alma mid-page on 225 and the Book of Helaman mid-page on 411 and the Book of Nephi (the third book of that name) at the top of 456, a further Book of Nephi mid-page on 518 and the Book of Mormon mid-page on 522, the Book of Ether mid-page on 542 and the Book of Moroni at the top of 578; Moroni ends on 592 with "THE END,"); 593 Testimony of Three Witnesses; 594 Testimony of Eight Witnesses; 595–596 blank; 597 library conservation record; 598 back cover. (Boundaries after 8 inferred from the embedded OCR; every page verified against the images.)
- **Embedded OCR** exists for most pages but is very noisy (e.g. "Sariali", "mnsT BOOK of nephi"); it is a helper only.
- **Not in this edition:** verse numbers, marginal notes, reference letters. It has italic chapter summaries, long paragraphs, and a thin space before `; : ? !` (not transcribed: the files have no space there; decided after the first audit showed it could not be judged reliably).
- **Process:** each page is rendered at 2x and cut into two overlapping crops (top/bottom) plus a low-resolution overview. An AI model reads the crops and the embedded OCR text (if any) and writes the page. The image is authoritative; the OCR text is only a helper. Pages are processed in batches of 16.
- **Models:** All 598 PDF pages were written by Claude Sonnet 5.5: pages 9–11 directly in the main session (pilot), the rest by subagents in batches of 16 (12–27, 28–43, 44–59; then 60–75, 76–91, 92–107 and the front matter 1–8 in parallel; then 108–123, 124–139, 140–155 in parallel; then 156–171, 172–187, 188–203 in parallel; then 204–219, 220–235, 236–251 in parallel; then 252–267, 268–283, 284–299 in parallel; then 300–315, 316–331, 332–347 in parallel; then 348–363, 364–379, 380–395 in parallel, their first audit run being cut off by a weekly rate limit and rerun in full after the reset; then 396–411, 412–427, 428–443 in parallel; then 444–459, 460–475, 476–491 in parallel; then 492–507, 508–523, 524–539 in parallel; then 540–555, 556–571, 572–587 and 588–598 in parallel, the 540–555 agent being stopped by an API content-filter error after page 542 and its remaining pages 543–555 rerun by a second agent).
- **Review:** (1) a scripted structural check (page comment matches filename, `<!-- cont -->` joins, no space before `; : ? !`, compile runs); (2) pages 1–598 were each **audited page by page against both crops of the scan** by a second Sonnet 5.5 subagent (see §6), with zoomed 5x renders for doubtful spots; (3) the main session spot-read pages 13 and 25 against the images. No page has been proofread by a person.

## 2. Conventions

See `tools/transcription-spec.md`. In short: one file per PDF page starting `<!-- PDF page NNN -->`; `**Header:**` running head; `#` book titles, `## CHAPTER X.`; one paragraph per printed paragraph with `<!-- cont -->` marking a paragraph continued from the previous page; `*italic*` as printed; line-end hyphenations joined; spelling, punctuation and printer's errors kept as printed; no space before `; : ? !`; doubtful readings `<!-- uncertain: … -->`, unreadable letters or characters `◊` (one each), unreadable whole words `[illegible]`; signature marks / catchwords on a `Footer:` line.

## 3. Silent corrections and judgment calls

- **Silent correction caught (p. 13):** the first-pass transcriber wrote "rebel against thee"; the scan prints **"againt thee"**. Found in the main-session spot check and restored. The audits of PDF 9–59 found no other silent corrections of spelling or wording. Printer's errors kept as printed include "percieve" (p. 188), "devlish" and "ye had ought" (pp. 192–193), "threatnings" (p. 198), "for the / the space" (p. 200), "fait" (p. 165), "remebrance" (p. 167), "adminster" (p. 168), "hence forth" (p. 156), "brethen" (p. 133), "obout" (p. 148, 'went obout among'), "bare re-/record" (p. 148, closed up as "rerecord"), "dilgence" (p. 148), "recieve" (p. 148), "deadnes" (p. 109), "againstt hem" (p. 110), "darknesss" (p. 116), "to-mrrow" (p. 117), "peeple" (p. 131), "sould" (p. 123), "fo notwithstanding" (p. 119), "wildernesss" (p. 80), "prohesy" (p. 64, printed "prohe-sy"), "fiulfilled" (p. 76), "bloodsheds" (pp. 79, 88), "resurection" and "unto they" (p. 83), "wo unto they" (p. 86), "neeeds" (p. 68), "Irsael" (p. 61), "spritual" (p. 60), "establised" (p. 62), "reedeemed" and "holines" (p. 67), "deliteth" (p. 73), "againt" (p. 13), "commmandments" (p. 17), "vison" (p. 25), "chid" (p. 29), "daghter" (p. 43), "firy-flying", "savlation" and "ancles" (pp. 44–59), and printed spellings such as "shew", "shewn", "sayeth".
- **Spacing before `; : ? !` is not transcribed.** The type has a thin space there, but the first audit (pp. 9–27) made about 20 corrections to it and its own report called the tall-letter cases unjudgeable. Decision: write no space; the 173 spaces already written on pp. 9–27 were stripped by script. Punctuation marks, their order and the capital after a colon are kept as printed.
- **Specks are ignored.** A mark that does not read as a deliberate punctuation mark or letter (foxing, ink specks, a dot at the trim edge) is not transcribed and gets no comment. Several marks were settled this way at zoom: p. 25 after "ministry;", p. 42 after "against", p. 47 after "work", p. 52 "and,", p. 56 "the God", p. 57 "I am he;", p. 58 after "Holy One of Israel". Borderline calls the auditor flagged could go the other way: p. 48 "yea," (comma vs period), p. 52 (the "wind," on the next line also looks period-like), p. 56 ("the God" followed by a speck).
- **Page-end hyphens** are kept on the page and the next page starts `<!-- cont -->` (pp. 10/11, 19/20, 23/24, 27/28, 40/41, 43/44). Line-end compounds are closed up ("byword" p. 55: a single ordinary hyphen, nothing to compare). **p. 54:** "other" / "wise purposes" at a line end has no hyphen (the worn `r` of "other" looks like one at normal size; checked at 8× zoom), so it is two words, `other wise`; the earlier "otherwise" was wrong.
- **Flush-left versus indented:** a page that opens flush-left continues the previous paragraph even after a full stop (e.g. p. 10 continues p. 9, which ended "destroyed."). All checked in the audits.
- **Chapter headings and rules:** a thick decorative rule (dinkus) is printed above most chapter headings (1 Nephi II–VII on pp. 20, 25, 39, 42, 56, 60; 2 Nephi II, III, IV, VI, VII, IX, X, XI on pp. 70, 72, 75, 82, 87, 95, 103, 106), recorded as an HTML comment. It is **not** printed above 2 Nephi V (p. 78) or VIII (p. 90), which sit at the top of a page, so no comment is written there. The first chapter of each book has an italic summary (1 Nephi p. 9); 2 Nephi I on p. 63 has one too and no subtitle.
- **A new book opening mid-page (p. 63):** THE SECOND BOOK OF NEPHI. begins part-way down p. 63, after the end of 1 Nephi, with a dinkus above the title, then `## CHAPTER I.` and its italic summary. The page keeps its running head (`FIRST BOOK OF NEPHI. | 59`) because the book starts mid-page.
- **Title page (p. 5):** written as stacked centered lines with a layout comment; the display word "MOR-/MON" is joined; small caps are written as capitals; handwritten annotations (shelfmark-like numbers) are described in the comment, not transcribed. One doubt remains: the mark after the second "Lamanites" (period written).
- **Verso (p. 6):** the scan is trimmed, so the visible fragments are written as they appear ("the", "get t", "all n", "Lor", "Clerk of the Northern District of New-Yor") and nothing is completed from memory of the copyright notice; a comment says so. (Since superseded: the clipped places were completed from a secondary copy, §6e.) "Prophesy" (as on the title page) was restored by the audit from a silent "Prophecy". "Ne-/phi", "interpre-/tation" and "me-/tioned" were joined at line ends (the last two hyphens are cut off in the scan).
- **Edge-trimmed lines (pp. 142, 145):** the scan itself trims the right edge of some lines on p. 142 and the left edge of about 18 lines on p. 145. The first-pass transcriber completed the clipped letters to the "evident" word, which broke the "never complete from memory" rule; the audit rewrote those lines as the visible fragments ("he right way", "s the right way", "e cannot", "n all", "nto him", "tonement", "ign", "empt"; "pour-" + "d" joined as "pourd"). Threshold used: a letter is kept if about half or more of it is visible, slivers are dropped. This is a judgment call and the likeliest to be disputed; each page has a comment at the top.
- **Worn type read as the expected word:** p. 145 "blaspheiny" (worn m) is written "blasphemy" and p. 151 "diiigence" is written "diligence". p. 146 "mims-/tering" is written as printed ("mimstering") with an `uncertain` comment, since the third letter might be an n.
- **Small caps versus ordinary type:** "NOW" opening a chapter on pp. 128, 133 and 150 and "AND now" on p. 82 are ordinary capitalized type in the scan, not small caps, and are written "Now" / "And now"; "AND now" on p. 116 (Chapter XII) is small caps.
- **Book openings:** Jacob (p. 127) is at the top of the page with the title "THE BOOK OF JACOB, / THE BROTHER OF NEPHI.", an italic summary, no running head and no dinkus. Enos (p. 147) and the Words of Mormon (p. 155) open mid-page with a dinkus above the title and keep the running head of the previous book (p. 155 already prints WORDS OF MORMON. at the top although Omni text fills the page's first lines). Jarom (p. 150) and Omni (p. 152) open at the top of a page with no rule and no running head; none of the short books has a printed summary.
- **Mosiah opening (p. 157):** the Words of Mormon ends on p. 157, whose running head already reads `BOOK OF MOSIAH. | 153` (copied as printed); the Book of Mosiah opens at the foot with a dinkus, the title, `## CHAPTER I.` and no italic summary. Chapter VI (p. 177) has the subtitle "THE RECORD OF ZENIFF." as a plain line, an italic summary, and "ZENIFF" in small caps. Chapters III (p. 170) and IX (p. 194) sit at the top of a page with no rule.
- **Alma opening (p. 225):** the Book of Mosiah ends mid-page; a dinkus, `# THE BOOK OF ALMA,` with the subtitle line "THE SON OF ALMA.", `## CHAPTER I.` and an italic summary follow. The page's running head already reads `BOOK OF ALMA. | 221` (copied as printed, with a comment).
- **Printer's slips in the folios and text (pp. 204–251):** p. 216's printed folio reads "122" (should be 212) and is recorded as printed in the header with a comment; "tbat" and "nnto" (p. 209), "Lananites" and "verry" (p. 209), "Sidom" (p. 230, an m at zoom), "lifed up" (p. 235), "bgan" and "peopeople" (p. 248, printed "peo-" then "people"), "transgransgressions" (p. 251, printed "trans-" then "gransgressions") and "aginst" (p. 251) are kept as printed. p. 227 has no full stop after "punished unto death" (comment). p. 240 reads "therefore. for his wages" and "brethren. I say" (periods read at zoom).
- **Alma, continued (pp. 252–299):** Chapters VIII–XIV; a thick rule precedes XI (p. 270), XIII (p. 286) and XIV (p. 293) and not XII (p. 273, top of page). Printer's slips kept as printed: "aaswer", "Kowest", "shublons" (p. 256), "knwon" (p. 265), "percieved" and "recieved" (pp. 254–255), "belive", "adultry" (pp. 269, 272), "therfore" (p. 275), "Great Sprit" (p. 277), "yars" (p. 282), "commannded" (p. 285), "destoy" (p. 286), "traditons" (p. 287), "theit hands" (p. 296); p. 275 "gn blessed" begins the page after the break "hav-" (a missing "in", confirmed at 5x). Signature marks "17"/"17*" (pp. 261, 263), "18"/"18*" (pp. 277, 279), "19"/"19*" (pp. 293, 295).
- **Alma, continued (pp. 300–347):** Chapters XV–XX; a thick rule precedes XV (p. 303), XVI (p. 308), XVII (p. 327), XVIII (p. 334), XIX (p. 336) and XX (p. 344). XVII–XIX carry italic summaries naming Alma's sons ("The Commandments of Alma, to his son Helaman / Shiblon / Corianton."). Printer's slips kept as printed: "rufused" (p. 303), "powful" (p. 314), "senine" (p. 311), "wouid" (p. 320), "amog them" (p. 327), "restoiation" (p. 340), "seeond" (p. 338), "heen racked" (p. 300); names "Antionam" (p. 344) and "Antionum" (pp. 345–346) are as printed. Signature marks "20"/"20*" (pp. 309, 311), "21"/"21*" (pp. 325, 327), "22"/"22*" (pp. 341, 343). Audit habit: a transcriber's claim that every page starts flush-left (or its first-line list) was verified each time; p. 285's missing `<!-- cont -->` and p. 332's indent were caught that way.
- **Alma, continued (pp. 348–395):** Chapters XXI–XXV (XXI at the top of p. 352 with an italic summary "The account of the people of Nephi, and their wars and dissentions, in the days of Helaman…" and no rule above; XXII–XXIV and XXV with rules; XXVI at the top of p. 386, no rule). The Book of Alma simply continues across pp. 351/352: no title or ending line is printed there. Printer's slips kept as printed: "armss" (p. 369), "prohesy" (p. 352), "fraid", "Helama" (p. 353), "king had gave" (p. 359), "came to to pass" (p. 378), "drunkennes", "surronded" (p. 384), "possesion", "atempt", "Morionton" beside "Morianton" (p. 385), "numerority" (p. 386), "provisons" (p. 391), "expdient", "Lamanitas" (p. 394), the heading "GHAPTER XXVI." (p. 386). Running heads on pp. 388–394 print OF with a blotted f that can look like P; they are written OF. Signature marks "23"/"23*" (pp. 357, 359), "24"/"24*" (pp. 373, 375), "25"/"25*" (pp. 389, 391).
- **Alma's end and Helaman (pp. 396–443):** Alma Chapters XXVII–XXX (rules above each). The Book of Alma ends after three lines at the top of p. 411, then a dinkus, `# THE BOOK OF HELAMAN.` (no subtitle, no ending line), `## CHAPTER I.` and an italic summary ending "…which is called the Book of Helaman, &c."; the running head on p. 411 already reads `BOOK OF HELAMAN. | 407`. Helaman Chapter II at the top of p. 416 (no rule); Chapter III on p. 430 (rule, display lines "THE PROPHECY OF NEPHI," / "THE SON OF HELAMAN." — the first as `###`, the second a plain line — then an italic summary naming "Samnel", printed with an n); Chapter IV on p. 440 (rule). Printer's slips kept as printed: "exeeeding", "whieh" (p. 398), "possessson", "continnally" (p. 397), "prisones" (p. 407), "word of Gid" (p. 409), "govereor" (p. 412), "betweem" (p. 414), "dissensious" (p. 417), "steeling" (p. 420), "evidencess" (p. 426), "hardnes" (p. 429), "citties" (p. 432), "iniqities" (p. 433), "uncircumsised" (p. 437), "unwearyingness" (p. 438), "mine angles" (p. 439). Signature marks "26"/"26*" (pp. 405, 407), "27"/"27*" (pp. 421, 423), "28"/"28*" (pp. 437, 439). The environment note: the scratch venv under /private/tmp was found broken after an idle spell and rebuilt.
- **Helaman's end and the third Book of Nephi (pp. 444–491):** Helaman Chapter V opens mid-page on p. 445 (rule above; display lines "THE PROPHECY OF SAMUEL, THE LAMANITE, / TO THE NEPHITES.", the first as `###`, the second a plain line); p. 455 ends "And thus ended the book of Helaman, according to the record of Helaman and his sons." with no ending line or rule. `# THE BOOK OF NEPHI,` opens at the top of p. 456 with the plain subtitle line "THE SON OF NEPHI, WHICH WAS THE SON OF HELAMAN." (wrapping onto two printed lines), no running head and no rule above the title, then `## CHAPTER I.` and an italic summary "And Helaman was the son of Helaman…". The running head from p. 457 is `BOOK OF NEPHI.`; chapters II (p. 461, top of page, no rule), III (p. 469), IV (p. 474), V (p. 480, italic summary "Jesus Christ sheweth himself unto the people of Nephi…"), VI (p. 487), VII (p. 489), the later ones with a rule. Printer's slips kept as printed: "arrrriven" (p. 447), "bebeld" (p. 449), "beginnning" (p. 450), "neverthelers" (p. 468), "Gaddianhi" beside "Giddianhi" (p. 465), "wat he would" (p. 489). Signature marks "29"/"29*" (pp. 453, 455), "30"/"30*" (pp. 469, 471), "31"/"31*" (pp. 485, 487). Auditing note: an ink scribble overlies three lines on p. 476 but the words are legible through it.
- **Nephi's end and the Book of Mormon (pp. 492–539):** Nephi Chapters VIII–XIV (a rule precedes VIII, IX, XI and XIV; X at the top of p. 505, XII at the top of p. 510 and XIII at the top of p. 513 have none). A further `# THE BOOK OF NEPHI,` opens mid-page on p. 518 (dinkus above; subtitle "WHICH IS THE SON OF NEPHI, ONE OF THE DISCIPLES OF JESUS CHRIST.", printed on two lines and written as one plain line; `## CHAPTER I.`; italic summary "An account of the people of Nephi, according to his Record."); `# BOOK OF MORMON.` (no "THE") opens mid-page on p. 522 (dinkus, `## CHAPTER I.`, no summary) after "…the end of the record of Ammaron.", with the running head already `518 | BOOK OF MORMON.`. Mormon Chapters II (p. 528, rule), III (p. 533, top of page) and IV (p. 535, rule). Printer's slips kept as printed: "numher" (p. 497), "thejoy" (p. 493), "wben" (p. 496), "muititude" (p. 500), "break/berak" (p. 494), "babtized" (p. 496), "utttered" (p. 499), "writen" (p. 502), "remant" (p. 505), "rumderers" (p. 525). A dropped word ("of", p. 532) and a missing `<!-- cont -->` (p. 527) were caught by the audit. Signature marks "32"/"32*" (pp. 501, 503), "33"/"33*" (pp. 517, 519), "34"/"34*" (pp. 533, 535).
- **The end of the book (pp. 540–598):** the Book of Mormon text ends in Mormon (running head `BOOK OF MORMON.`); `# BOOK OF ETHER.` opens mid-page on p. 542 (dinkus above, `## CHAPTER I.`, no summary, running head already `BOOK OF ETHER.`); Ether Chapters II (p. 551, foot of page, rule) and III (p. 552, rule) then IV (p. 559), V (p. 566) and VI (p. 570), each mid-page with a rule. Ether ends on p. 577 with "…kingdom of God. Amen." and no ending line; `# THE BOOK OF MORONI.` opens at the top of p. 578 (no running head, no page number; `## CHAPTER I.`; a rule above II on the same page); Moroni Chapters III (p. 579, top, no rule), IV and V (p. 579, rules), VI (p. 580, rule), VII (p. 581, top, no rule), VIII (p. 585, top, no rule) and IX (p. 587, rule, italic summary "The second epistle of Mormon to his son Moroni:"), with the running head `BOOK OF MORONI.` from p. 579. The text ends on p. 592 with a centered "THE END."; pp. 593–594 are the two testimonies, 595–596 are blank, 597 is the typed conservation record, 598 the back endpaper. Printer's slips kept as printed: "meroy" (p. 589), "beold" (p. 589), "wben" (p. 577), "wildernsss" (p. 573), "changeble" (p. 585), "iniqiuty" (p. 572), "clowd", "brethern" (pp. 545–546), "iniqutity" (p. 550), "maner" (p. 546), "bonds iniquity" (no "of", p. 586), a folio printed "122" on p. 216 and the Moroni heads on pp. 588+ . Signature marks "35"/"35*" (pp. 549, 551), "36"/"36*" (pp. 565, 567), "37"/"37*" (pp. 581, 583); the first leaf "1*" is on p. 7. A first-line indentation test was applied at every page top, and flush-left versus indented was corrected by an audit on pp. 285, 332, 527, 546, 558, 570 and elsewhere.
- **A transcriber's insertion caught by the audit (p. 381):** the first pass wrote "…and which ye are still determined…"; "which" is not printed.
- **Long unbroken runs of flush-left pages:** from p. 204 on, most pages open flush-left (pages 205–219, 220–235 and 236–251 are continuations; chapter headings at the top of a page are new paragraphs). The audits checked each first line against the scan and confirmed this.
- **A misreading caught by the audit:** p. 198 "Almo," was a low-resolution misreading; the scan prints "Alma" and it is written so. Printed-looking oddities are checked at 5x zoom before they are kept.
- **Judgment calls on dots (pp. 191, 196, 198):** the audit read marks as periods in "his people. which" (p. 191), "eternal life. through" (p. 196) and "children, and." at the end of p. 198 (a dot on the baseline); the transcriber had written commas. These are visual judgments and could be disputed; the same applies to the p. 167 "before," (a faint dot above the comma was ignored). Running-head marks on pp. 193 and 199 look like a semicolon and a comma and were treated as blemishes: the heads read `BOOK OF MOSIAH.`.
- **Hyphens at a line end inside an already hyphenated word:** decided by the printing itself. "highway" (p. 103) is joined because p. 96 prints it unhyphenated mid-line; "Maher-shalal-hash-baz" (p. 97) keeps the name's hyphens; "not-/turned" (p. 99) is "not turned" with a comment. Where nothing in the printing settles it, the word is closed up.
- **Em dashes after periods** (`.—`) occur as printed (pp. 11, 39, 41, 42).
- **Signature marks** (Footer lines): "1*" p. 7, "2" p. 21, "2*" p. 23, "3" p. 37, "3*" p. 39, "4" p. 53, "4*" p. 55, "5" p. 69, "5*" p. 71, "6" p. 85, "6*" p. 87, "7" p. 101, "7*" p. 103, "8" p. 117, "8*" p. 119, "9" p. 133, "9*" p. 135, "10" p. 149, "10*" p. 151, "11" p. 165, "11*" p. 167, "12" p. 181, "12*" p. 183, "13" p. 197, "13*" p. 199, "14" p. 213, "14*" p. 215, "15" p. 229, "15*" p. 231, "16" p. 245, "16*" p. 247 (the first and second leaves of each 16-page gathering); no mark is shown on p. 9.

## 4. Totals

Final totals (598 pages; compiled Markdown about 273,400 words, plain text about 270,900, sparse about 269,600 (title page + text); 1 Nephi I–VII, 2 Nephi I–XV, Jacob I–V, Enos, Jarom, Omni, Words of Mormon I, Mosiah I–XIII, Alma I–XXX, Helaman I–V, Nephi I–XIV, Nephi (second) I, Mormon I–IV, Ether I–VI, Moroni I–IX):

- `uncertain` comments: 0 (the last ten, pp. 146, 247, 294, 486, 524, 528, 538, 564, 585 and 587, were resolved by the owner's review; ten others were settled earlier by the proofread and the comma/period sweep)
- `◊` (illegible letter or character) marks: 1 (p. 177, last digit of the folio)
- `[illegible]` (illegible word) marks: 0 (p. 6 is cropped by the scan edge and written as fragments, not marked)
- Other explanatory comments: 130 (dinkus rules, layout, bookplate/endpaper/notice descriptions, hyphen notes, ornament notes, edge-trim notes)
- Pages with a Footer line: 73

`◊` and `[illegible]` marks: one `◊` (p. 177 folio, "17◊": blotted in all three copies, so not filled in from the page sequence); no `[illegible]`. A by-section table has not been generated.

## 5. Per-page log

Every flagged item as it currently stands (PDF 1–598). Dinkus rules and the layout comments on pp. 1–8 are described in §3.

- **p. 001–004:** notes: endpaper, bookplate, blank endpaper and Internet Archive notice (descriptions in the page comments).
- **p. 005:** uncertain: mark after the second "Lamanites" may be a period or a comma (period written).
- **p. 006:** note: scan cropped at the edges; line ends completed from a secondary copy (§6e).
- **p. 007, 008:** notes: Preface layout (double rule; folio IV and "THE AUTHOR." on p. 8).
- **p. 018, 019:** note: small ornamental mark in the bottom margin below the last line, not text.
- **p. 022:** uncertain: mark after "my father" may be a period rather than a comma (comma kept).
- **p. 027:** uncertain: mark after "O man" may be a period rather than a comma (comma kept).
- **p. 063:** note: a dinkus above the new book title; running head kept (see §3).
- **p. 080:** uncertain: mark after "fire" is a dot with a small tail; period or comma (period written).
- **p. 099:** note: "not-" at a line end, "turned" on the next; written as two words.
- **p. 127:** note: title block at the top of the page, no running head, no rule.
- **p. 142:** note: right edge of the scan trims the last letter(s) of some lines; fragments written as visible.
- **p. 145:** note: left edge of the scan trims the first letter(s) of many lines; fragments written as visible; "pour-" + "d" joined.
- **p. 146:** uncertain: line-end "mims-/tering", the third letter might be n.
- **p. 147:** note: bottom edge shows only the top of a mark (probably a signature mark), not transcribed.
- **p. 155:** note: running head already reads WORDS OF MORMON. above Omni text.
- **p. 157:** note: Mosiah running head over the end of the Words of Mormon; Mosiah opens at the foot with a dinkus.
- **p. 198:** note: a stray dot after "and" at the end of the page was transcribed as a period (judgment call).
- **p. 216:** note: printed folio reads "122", not 212.
- **p. 225:** note: running head BOOK OF ALMA. printed although Mosiah ends on this page; dinkus above the Alma title.
- **p. 227:** note: no full stop printed after "death".
- **p. 247:** uncertain: a dot follows "be", a speck or a period.
- **p. 294:** uncertain: "Anti-Nephi-Lchies" is printed with an open c with no crossbar where e is expected; written as printed.
- **p. 486:** uncertain: the third letter of "your" in "do your alms" is blotted and may be an a ("yoar"); written "your".
- **p. 524:** uncertain: a hyphen-like mark after "was" at a line end ("was-/cursed"), written "was cursed".
- **p. 528:** uncertain: "all" is printed with a broken or undotted last letter ("ali"); written "all".
- **p. 538:** uncertain: "polluted" is printed with an ink-filled o that reads like c; written "polluted".
- **p. 564:** uncertain: "of cloth": the first letter of "of" is a filled-in ink blot, o or e; written o.
- **p. 585:** uncertain: a blot hides the n of "endurance".
- **p. 587:** uncertain: the mark after "Moroni" at the end of the italic summary is a colon with a speck, or a colon-like blemish; colon written.
- **p. 558 and p. 577:** note: the scan trims the right edge of p. 558 and the left edge of p. 577 so line-end or line-start letters are partly clipped; the audit judged each clipped letter at least half visible and the words are written whole (the closest calls are the t of "heart", "secret" and "get" on p. 558).
- **p. 592:** note: after "…the Eternal Judge of both quick and dead. Amen." and a large blank space, "THE END." is centered; nothing follows on the page.
- **pp. 593–594:** notes: testimonies, no running head; witness names set on separate lines (`<br>`); handwriting, stains and a number "2819-68" are described in comments only.
- **p. 597:** note: typed library conservation record transcribed; handwriting not transcribed; "Boək" overstrike read as "Book"; "½" as printed.
- **p. 598:** note: back endpaper with a cloth strip; no text.

## 6. Audits

Audit method: for each page the auditor viewed both crops, compared the page file word by word and mark by mark, rendered 5x zooms for doubtful spots, and logged every change (`work/audit-log-*.md`, gitignored, not part of the repo).

| PDF pages | Written by | Audited by | Edits | Notes |
|---|---|---|---|---|
| 9–11 | Sonnet 5.5 (main session) | Sonnet 5.5 subagent | 0 | |
| 12–27 | Sonnet 5.5 subagent | Sonnet 5.5 subagent (9–27 together) | 22 | 20 thin-space corrections (rule later dropped), 2 uncertain comments added; p. 13 "againt" had already been restored by the spot check |
| 28–43 | Sonnet 5.5 subagent | Sonnet 5.5 subagent | 3 | 3 uncertain comments removed after zoom ("chid", "daghter", worn "came") |
| 44–59 | Sonnet 5.5 subagent | Sonnet 5.5 subagent | 7 | punctuation and uncertain-comment resolutions only |
| 1–8 | Sonnet 5.5 subagent | Sonnet 5.5 subagent | 1 | p. 6 "Prophecy" restored to the printed "Prophesy" |
| 60–75 | Sonnet 5.5 subagent | Sonnet 5.5 subagent | 4 | p. 65 "O'" tick judged a speck; p. 70 colon to period; two uncertain comments removed; all 16 first lines confirmed flush-left |
| 76–91 | Sonnet 5.5 subagent | Sonnet 5.5 subagent | 4 | p. 80 "wildernesss" restored; p. 82 "AND now" to "And now" (ordinary type, not small caps); p. 87 mark is a semicolon; p. 80 plaees comment removed |
| 92–107 | Sonnet 5.5 subagent | Sonnet 5.5 subagent | 4 | punctuation only: p. 94 "viol,"; p. 105 "rulers:"; p. 107 "Babylon:" and "because that;" |
| 108–123 | Sonnet 5.5 subagent | Sonnet 5.5 subagent | 4 | p. 110 comma to semicolon; uncertain comments removed on pp. 111, 113, 119 (readings: comma, comma, semicolon; the last two are best calls on smudged marks) |
| 124–139 | Sonnet 5.5 subagent | Sonnet 5.5 subagent | 5 | p. 133 "brethen" restored; "NOW" to "Now" on pp. 128, 133; comments removed on pp. 127, 132 |
| 156–171 | Sonnet 5.5 subagent | Sonnet 5.5 subagent | 0 | every call of the transcriber confirmed at zoom (p. 157 Mosiah opening, "fait", "adminster", "never ending") |
| 172–187 | Sonnet 5.5 subagent | Sonnet 5.5 subagent | 1 | p. 176 "look." to "look," (comment removed); worn-type words kept as the expected word |
| 188–203 | Sonnet 5.5 subagent | Sonnet 5.5 subagent | 5 | p. 198 "Almo" corrected to "Alma"; dot readings on pp. 191, 196, 198; p. 199 semicolon; comments removed |
| 204–219 | Sonnet 5.5 subagent | Sonnet 5.5 subagent | 2 | two uncertain comments removed on p. 209 ("tbat", "nnto" are printed); p. 216 folio "122" confirmed |
| 220–235 | Sonnet 5.5 subagent | Sonnet 5.5 subagent | 0 | every call confirmed; Alma opening verified |
| 236–251 | Sonnet 5.5 subagent | Sonnet 5.5 subagent | 3 | p. 240 two commas changed to periods; p. 251 uncertain comment added after "promises" |
| 252–267 | Sonnet 5.5 subagent | Sonnet 5.5 subagent | 3 | p. 262 two dots kept as periods (comments removed); p. 265 comma after "Alma" added with a comment |
| 268–283 | Sonnet 5.5 subagent | Sonnet 5.5 subagent | 0 | every call confirmed; p. 275 "gn blessed" (after "hav-") confirmed as a printer's error, not an edge clip |
| 284–299 | Sonnet 5.5 subagent | Sonnet 5.5 subagent | 5 | p. 285 missing `<!-- cont -->` added; p. 294 "Lchies" restored with a comment and "Lord; never"; comments removed on pp. 286, 292 |
| 300–315 | Sonnet 5.5 subagent | Sonnet 5.5 subagent | 4 | p. 303 "rufused" restored (file had "refused"); p. 308 "land." read as a period; two comments removed |
| 316–331 | Sonnet 5.5 subagent | Sonnet 5.5 subagent | 4 | p. 320 "wouid" restored (dotted i; file had "would"); p. 328 "If" capital restored; two comments removed |
| 332–347 | Sonnet 5.5 subagent | Sonnet 5.5 subagent | 6 | p. 336 "Siron," and p. 346 "battle;" read at zoom; p. 338 "cast out" (not hyphenated); comments removed on pp. 337, 338, 344 |
| 348–363 | Sonnet 5.5 subagent | Sonnet 5.5 subagent | 3 | p. 362 "blood," read as a comma at 10x; comments on pp. 351, 362 removed; p. 351/352 confirmed to have no book title (Alma continues) |
| 364–379 | Sonnet 5.5 subagent | Sonnet 5.5 subagent | 4 | p. 369 "armss" restored (file had "arms"); p. 365 "pass;"; p. 368 "yea." read as a period; p. 367 comment removed (a scratch) |
| 380–395 | Sonnet 5.5 subagent | Sonnet 5.5 subagent | 5 | p. 381: the word "which" had been inserted and is not printed (removed); p. 387 "Nephihah.." doubled period; comments on pp. 382, 386, 395 resolved |
| 396–411 | Sonnet 5.5 subagent | Sonnet 5.5 subagent | 2 | p. 398 "exeeeding" and "whieh" confirmed as printed (e), comments removed; Helaman opening on p. 411 verified |
| 412–427 | Sonnet 5.5 subagent | Sonnet 5.5 subagent | 1 | p. 412 "pitch battle" comment removed (the dot is a speck) |
| 428–443 | Sonnet 5.5 subagent | Sonnet 5.5 subagent | 4 | comments removed on pp. 428, 431, 435; p. 430 subtitle "THE SON OF HELAMAN." made a plain line |
| 444–459 | Sonnet 5.5 subagent | Sonnet 5.5 subagent | 2 | p. 447 "arrrriven" (three r's) restored; p. 454 "captains." dot (comment removed); Nephi opening on p. 456 verified |
| 460–475 | Sonnet 5.5 subagent | Sonnet 5.5 subagent | 2 | p. 468 "neverthelers" confirmed (comment removed); p. 472 comment added |
| 476–491 | Sonnet 5.5 subagent | Sonnet 5.5 subagent | 0 | the transcriber did no zoom checks; the audit zoomed the worn and scribbled spots (p. 476 ink scribble over three lines) and confirmed them. A main-session check of p. 486 "yoar" added an uncertain comment |
| 492–507 | Sonnet 5.5 subagent | Sonnet 5.5 subagent | 4 | p. 497 "numher" restored (file had "number"); p. 493 "thejoy" (no gap) and p. 496 "wben" kept as printed, comments removed; p. 500 "muititude" |
| 508–523 | Sonnet 5.5 subagent | Sonnet 5.5 subagent | 3 | three uncertain comments removed (pp. 514, 519 twice); book openings on pp. 518 and 522 verified |
| 524–539 | Sonnet 5.5 subagent | Sonnet 5.5 subagent | 3 | p. 527 `<!-- cont -->` added; p. 532 dropped word "of" restored ("unbelieving of the Jews"); p. 531 comment removed |
| 540–555 | Sonnet 5.5 subagents (540–542 by an agent stopped by a content-filter error; 543–555 by a second agent) | Sonnet 5.5 subagent | 3 | p. 546 `<!-- cont -->` added; comments removed on pp. 553, 554; Ether opening on p. 542 verified |
| 556–571 | Sonnet 5.5 subagent | Sonnet 5.5 subagent | 8 | `<!-- cont -->` added on pp. 558 and 570 (the transcriber had taken p. 570's flush-left line for an indent); p. 560 "nevertheless,"; p. 564 "ore."; comments on pp. 559, 560, 565 resolved |
| 572–587 | Sonnet 5.5 subagent | Sonnet 5.5 subagent | 4 | p. 577 "wben" restored (closed-bowl b; the transcriber had written "when"); comments on p. 582 (twice) and p. 584 resolved; Moroni opening on p. 578 verified |
| 588–598 | Sonnet 5.5 subagent | Sonnet 5.5 subagent | 2 | p. 589 "meroy" restored (the transcriber had written "mercy"); p. 592 "THE END." comment removed; testimonies and back matter verified |
| 140–155 | Sonnet 5.5 subagent | Sonnet 5.5 subagent | 33 | 21 edge-trim rewrites on pp. 142 and 145; p. 148 "obout" and "rerecord" restored; p. 146 "mimstering"; p. 149 "truth."; p. 150 "NOW" to "Now". Spot-checked by the main session against the scan on p. 148 |

Silent spelling slips found by audits and spot checks: p. 13 "againt" (spot check), p. 6 "Prophecy", p. 80 "wildernesss", p. 133 "brethen", p. 148 "obout" (audits). Most audits found none. Borderline calls the auditors flagged as possibly going the other way: pp. 48, 52, 56, 94, 107, 113, 119, 142, 145, 167, 191, 196, 198, 240, 251, 263, 265, 294, 308, 346, 362, 365, 368 and 387 (marks and edges on worn or trimmed type), plus the p. 5 and p. 80 doubts above. The audited pages have **not** been checked a third time, and no page has been proofread by a person.

## 6a. Known limits

- Every page was transcribed by one Sonnet 5.5 agent and audited once by another; where the two disagreed the audit's reading (checked against zoomed images) was taken. A third, blind reader then covered every page (§6b).
- The borderline calls listed in §6 are visual judgments: commas versus periods versus specks on worn type, blots over letters, a thin space or hyphen at a line end. They affect punctuation, not words, with a few exceptions (p. 158 "king..", p. 387 "Nephihah..", p. 486 "your").
- The thin space the type puts before `; : ? !` is not transcribed (§3). Printed folios and running heads are kept as printed, errors included.
- The embedded OCR in the PDF was only a helper and never the source of a reading.

## 6b. Second independent audit (proofread) and the comma/period sweep

A third reading of every page (PDF 1–598), run blind (the proofreaders did not see the earlier audit logs) from fresh 4x renders,
under `tools/proofread-spec.md`: 38 batches in all. Edits only where the scan plainly disagreed with the file; borderline marks
were logged as disagreements and, for comma-versus-period doubts, settled by the owner's rule (below). Logs were in
`work/proof-log-*.md` (28 of them were deleted by an over-broad `rm` pattern during a disk-full cleanup; the lists below were
compiled from them first), and `work/pf-log-*.md` (the rest; gitignored).

**Results:** about 30 edits in total, none of which changed a printed form to the standard one. A diff of every page against a
snapshot taken during the pass confirmed that every changed word is a restoration of the print, an inserted/restored text or marker,
or a punctuation call.

- **Dropped or run-together text restored:** p. 161 a whole clause ("the beginning, and art preserving you"); p. 248 "an hungered"; p. 21 a missing paragraph break; p. 286 a missing blank line between the italic summary and the first paragraph.
- **Printed errors restored (the file had normalized them):** "confered" (p. 212), "langauge" (p. 220), "comnands" (p. 309), "judegment" (p. 414), "affliction" with two f's (p. 385), "therfore" (p. 523), and the dropped letter in "according" (p. 144; a worn r that reads like i, the earlier "accoring" was a transcription slip). Also restored from the last settling step: p. 483 reads "shall he called" (an h is printed, not a b) and p. 486 "yoar" (a blotted letter that reads more like an a than a u; it keeps an uncertain comment).
- **Markers:** `<!-- cont -->` added on pp. 144, 187 and 238; a blank line on p. 286; "seashore" closed up at a line end (p. 367).
- **Dash spacing:** about 200 line-end dashes were written ".— And" and 26 ".—And" (three proofreaders had also changed some); one convention (a space after a line-end dash) was applied to the whole book by script, since the scan cannot show whether a space is printed at a line wrap.
- **p. 6 (title-page verso):** the clipped right-edge readings "the House" and "ar etching"/"engraving, ar" were re-examined twice; "ar" is a clipped n that reads as r, borderline, kept; "an" at "sealed up, an", "gift an" (clipped d about half visible) is the one place a stricter threshold would change the file.

**The comma-versus-period rule (set by the owner):** when a mark is uncertain, use the gap after it and the case of the next word (more space + capital = period; less space + lowercase = comma); if the two signals disagree, fall back on the shape; a plainly shaped mark is written as printed. Applied by three sweeps to every `uncertain` comment about such a mark, every period followed by a lowercase word (20 places) and the logged borderline marks:

- **Periods changed to commas (17):** pp. 5 ("Lamanites,"), 80, 118, 149, 157, 191, 196, 240, 262 (first mark), 308, 338, 339 (twice), 368, 454, 544, 560, 564, 582, and p. 586 ("them, and", a comma added). **Periods kept (4):** p. 236 and p. 262 (second mark), both at line ends where the gap could not be measured and the mark is a flat round dot; p. 496 (a clear round dot with a wide gap).
- **Other settlements:** p. 27 "man." (a round dot, no tail: comma changed to period); p. 83 "grave, And" (a heavy plain comma, written as printed despite the wide gap before a capital); p. 335 "Christ: Behold" (a baseline dot with a faint upper dot: period changed to colon); p. 230 a semicolon inserted after "Amlicites" (a tailed lower mark and a distinct upper dot where the file had no mark). Kept as they were: p. 22 ", they", 238 ", through", 251 ", of", 263 ". Amen." (wide gap before a capital), 265 ", and", 272 ", throughout", 459/471/477/478 (specks), 472 and 199 (semicolons).
- The least certain of these: p. 308 and p. 544 (periods read as commas on the gap and case alone), p. 157, p. 83, p. 263 and p. 335/p. 230 (beyond comma/period).

**A consolidated list for a person to review is in `review-checklist.md`.** **Still open, logged and not edited (borderline, for a human to settle):** p. 33, 52, 58, 82, 278 specks near "covenants", "and", "Israel", "ye", "saying:"; p. 127 hyphen-like marks after "suffer" and "brother" at line ends; p. 142 "m"/"me", "and"/"had" clipped; p. 143 a blotted "?" after "words"; p. 145 "powr"/"he cannot" clipped slivers; p. 151 "diiigence"; p. 158 a possible ".—" after "the Lord."; p. 174 "one half"; p. 177 folio 173/178; p. 191 "rssurrection"; p. 216 "seivant" kept as "servant" (worn r); p. 247, 524, 528, 538, 564, 585, 587 (their uncertain comments); p. 294 "Lchies" (kept as printed with its comment); p. 337/338/350 tiny ticks between words (read as spaces).

## 6c. Review of the close calls by the owner

The 76 items in `review-checklist.md` were reviewed by the owner against the scan with `tools/review/review_app.py`: **45 confirmed as they were, 31 changed**. Decisions and before/after text are in `review-decisions.json`. After the review the page files, the compiled files and the notes were verified: 28 pages were modified, exactly the pages with a recorded decision; no stray edits; no spaces before `; : ? !`; the dash convention holds; no `uncertain` comments remain.

What the owner changed:

- **Clipped letters completed (the owner's call, against the "write what is visible" rule):** p. 6 "sealed up, and hid" (was "an") and "engraving, and etching" (was "ar"); p. 142 "unto me again" and "like as it was in"; p. 145 "for he cannot tell" and "hath power" (were "e cannot", "powr").
- **Marks added, removed or changed:** p. 58 "Israel:" (colon added); p. 83 "the grave. And" (comma to period); p. 143 "these words?" (a "?" added); p. 199 "ceremony," (was a semicolon); p. 236 "king Noah, by" (was a period); p. 251 "the promises of" (comma removed); p. 262 "a holy calling" (period removed); p. 265 "Alma and Amulek" (comma removed); p. 272 "established throughout" (comma removed); p. 335 "Christ. Behold" (colon back to a period); p. 472 "enemies," (was a semicolon); p. 544 "unto me of thy seed" (comma removed); p. 27 "O man, for" (period back to a comma); p. 587 the colon at the end of the italic summary removed.
- **Words and letters:** p. 146 "ministering" (was "mimstering"); p. 191 "rssurrection" (a worn glyph read as printed, was "resurrection"); p. 294 "Anti-Nephi-Lehies" (was "Lchies"); p. 309 "commands" (was the restored "comnands"); p. 486 "your" (was "yoar").
- **Uncertain comments removed with the reading kept:** pp. 247, 524, 528, 538, 564, 585.

One slip found while verifying: the p. 587 edit also removed the closing `*` of the italic summary; the asterisk was restored.


## 6d. Printer's-typo catalog

`printer-typos.md` lists the likely printer's typos and misspellings (about 140 occurrences: letters dropped, added, transposed or substituted, repeated syllables, run-together or doubled words, recurring misspellings, and a few name variants), each with its PDF page, printed page and context, and ends with the categories of spelling that were deliberately left out as normal or intentional (`shew`, `-eth` forms, King James-era spellings like `marvellous`, grammar of the dictated text, the Alma 11 measures). It was built from a dictionary scan of the whole compiled text (words not in `/usr/share/dict`, with an inflection-aware check), triaged by hand, and is generated by `tools/make_typo_catalog.py`. It is likely, not exhaustive: a slip that yields another real word is only caught where it was noticed. All 142 occurrences were then checked against the scan at standard size by four separate passes (110 pages): none differed from the print; three were not settled at that size and rest on the earlier zoomed audits (`utttered` p. 499, `wben` p. 577, `Mulok` p. 211).

## 6e. Clipped places checked against a secondary copy

The five pages where the Pitt scan cuts off letters (PDF 6, 142, 145, 558, 577) were compared with Library of Congress copy 1 (`secondary-sources.md`) by Claude Sonnet 5.5 in the main session, under the owner's rule: change a page only where Pitt is unreadable or clipped and the other copy agrees with the visible traces. Only the clipped edges (and, on p. 577, one word noticed in passing) were checked; this is not a collation of these pages.

| PDF p. | LOC copy 1 image | Changes (was -> now) |
|---|---|---|
| 6 | 7 (copy 2 image 5 also viewed; it agrees) | "Book o" -> "Book of"; "commandment and" -> "commandment, and"; "gift an" -> "gift and"; "Moroni, an" -> "Moroni, and"; "Also which" -> "Also, which"; "the Lor" -> "the Lord"; "get t" -> "get to"; "great thing" -> "great things"; "of th Lord" -> "of the Lord"; "Jew an" -> "Jew and"; "all n tions" -> "all nations"; "condemn n" -> "condemn not"; "Christ.— B" -> "Christ.—By"; "An a" -> "An act"; "Charts, an" and "Charts, ar" -> "Charts, and"; "me tioned" (twice) -> "mentioned"; "'A act" -> "'An act"; "New-Yor" -> "New-York:" (the colon is wholly cut off in Pitt; both Library copies show it) |
| 142 | 141 | "and have preserved" -> "and I have preserved" (the "I" is a sliver at the Pitt edge; it had been missed); "corrupted and" -> "corrupted, and"; final "with me" -> "with me," |
| 145 | 144 | "he right way" -> "the right way"; "which s" -> "which is"; "pourd" -> "poured"; "n all" -> "in all"; "be Christ" -> "be a Christ" (the "a" had been omitted as a sliver); "nto him" -> "unto him"; "hey truly" -> "they truly"; "nd it also" -> "and it also"; "of he Holy" -> "of the Holy"; "tonement" -> "atonement"; "ign" -> "sign"; "o much" -> "so much"; "empt" -> "tempt"; "art f" -> "art of"; "ome." -> "come."; "vords" -> "words"; "e fell" -> "he fell"; "e sayeth" -> "he sayeth" |
| 558 | 565 | "and to lie and" -> "and to lie, and" |
| 577 | 584 | none: the words already written whole agree |

**Reported, not applied:** p. 577, "wben Coriantumr" (the audit's reading of a closed-bowl b). Copy 1 prints a plain "when" with an odd final n. The Pitt letter is readable, so the rule does not allow a change; at high zoom it may be an h whose foot is closed by ink. For the owner to decide.

## 6f. Close calls compared with the secondary copies

On 2026-12-04 the 66 items of `review-checklist.md` that are not clipped places (§6e) were compared by eye with Library of Congress copy 1, in side-by-side crops against the Pitt scan; copy 2 was also viewed for PDF 158, 177, 212 and 587. This covers only those spots, not whole pages, and is not a collation. **No page file was changed:** none of these places is truly unreadable in Pitt.

| Result | Items |
|---|---|
| Copy 1 supports the current reading | 58 |
| Copy 1 shows much the same blurred or faint mark as Pitt; consistent with the current reading but adds little (PDF 157 "soul,", 230 "Amlicites;", 454 "captains,") | 3 |
| PDF 177 folio: the last digit is blotted in all three copies; still unsettled between 3 and 8 | 1 |
| PDF 486: copy 1 has the same odd letter as Pitt in "do your alms" (looks like "yoar"); the page file reads "your" (owner's decision) | 1 |
| Copy 1 differs from the page file (below) | 3 |

Differences, reported and not applied:

| PDF p. | Page file (Pitt) | Copies 1 and 2 | Comment |
|---|---|---|---|
| 158 | "commandments of the Lord." at the end of the page | "Lord.—" | Pitt has a blot after the period where the others have a dash; probably the same dash, badly printed |
| 212 | "confered" | "conferred" | Pitt clearly prints one r, with no gap where a second would be. Apparently a real difference between copies |
| 587 | chapter summary ends "son Moroni" with no mark (owner's decision) | "son Moroni." | Pitt has a faint mark there |

Among the worn letters, copy 1 also prints "rssurrection" (PDF 191), "Anti-Nephi-Lehies" (PDF 294) and "shall he called" (PDF 483).

## 6g. Page-by-page comparison with copy 1: PDF 9–33

On 2026-12-04 (Claude Sonnet 5.5) PDF 9–33 were compared with Library of Congress copy 1. Method: (1) the two scans were aligned automatically, and the 366 places where their ink differed were viewed side by side; (2) copy 1 was read by OCR (tesseract) and compared with the page files, also using the Pitt PDF's own text layer, and doubtful results were checked by eye. This is **not** a line-by-line human reading: a very faint or small difference could be missed. As a test, the alignment method did flag the "confered"/"conferred" difference on PDF 212.

**Differences between the copies:** none found in the wording or punctuation of these pages. The places flagged were wear, inking, specks and stains.

**Transcription errors found** (our scan clearly prints these, and copy 1 agrees; corrected from our scan):

| PDF p. | Was | Now (as printed) |
|---|---|---|
| 29 | "Knowest thou the condescension of God?" | "condescention" |
| 29 | "behold the condescen-/sion of God!" read as "condescension" | "condescention" |
| 31 | "Thou rememberest the twelve apostles" | "remembereth" |
| 134 | "his great condescensions" (outside the range; found by searching for the same word) | "condescentions" |

All four replaced the printed form with a more usual one, and had passed the transcription, the audit and the second proofread. The other two occurrences of the word (PDF 74, 87) were checked in our scan and are printed with "s". The word comparison has only been run on PDF 9–33.

## 6h. Page-by-page comparison with copy 1: PDF 34–58

On 2026-12-04 (Claude Sonnet 5.5) PDF 34–58 were compared with Library of Congress copy 1 by the method of §6g. The alignment method flagged stretches that merged into 715 places, all viewed side by side on the review sheets (no page was marked as misaligned); a few were then enlarged. The word comparison reported nine hits. Those enlarged or judged on the sheets were OCR noise. This is **not** a line-by-line human reading: a very faint or small difference could be missed.

**Differences between the copies:** none found in the wording or punctuation. The places flagged were wear, inking, specks, scratches and stains; where one copy had a stray mark beside a punctuation mark or at a line end (for example after "whatsoever" at the foot of PDF 51 in copy 1) it was judged a speck.

**Transcription errors found:** none. No page file was changed.

## 6i. Word comparison of PDF 9–592 with copy 1

On 2026-12-04 (Claude Sonnet 5.5), at the owner's request, `tools/collate_words.py` was run over all of PDF 9–592. It reports a word only where the Pitt PDF's text layer and an OCR reading of copy 1 give the same word and the page file differs. It does not compare punctuation or capitals, and it misses any word that either reading does not catch, so **finding nothing on a page does not show the page is correct**. It is not the image comparison of §6g and §6h.

All 86 hits were viewed in both scans, and the doubtful ones enlarged.

**Transcription errors found** (both scans clearly print these; corrected from our scan):

| PDF p. | Was | Now (as printed) |
|---|---|---|
| 83 | "Jerusalem" | "Jeresalem" (broken "Je-/resalem" at a line end) |
| 101 | "remnant" | "remant" |
| 148 | "feeding upon beasts of prey" | "feading" |
| 158 | "distinguished" | "distinguised" |
| 253 | "thou shalt receive him" | "thou shall" |
| 272 | "temples" | "tempels" |
| 288 | "therefore they departed" | "therefere" |
| 318 | "stubbornness" | "stubborness" |
| 422 | "Redeemer" | "Redemer" |
| 435 | "treasures" | "treusures" |
| 571 | "wherefore" | "wherfore" |

All replaced the printed form with the usual one, and had passed the transcription, the audit and the second proofread. The Pitt text layer was then searched on PDF 9–592 for these printed forms; it showed no other place where one occurs and the page file lacks it. That search cannot find a form the text layer misreads.

**Possible differences between the copies** (page files not changed; see `secondary-sources.md`): PDF 209, 320, 371, 417, 497, 500.

The other hits were OCR noise (most often a dropped "I") or places where the page file already matches the print in both scans.

## 6j. Words where only the Pitt readings disagree with the page files

On 2026-12-04 (Claude Sonnet 5.5), at the owner's request, a further pass over PDF 9–592 looked for errors that §6i could not report. Places where the Pitt PDF's text layer had a different but similar word from the page file (2,781) were triaged with a second OCR reading, tesseract without its dictionary on a render of the Pitt scan: where tesseract read the page file's word (2,394) the place was **dismissed without being viewed**; the rest not already judged in §6i (357) were all viewed in the Pitt render, and the doubtful ones beside copy 1. The triage scripts were temporary and are not in `tools/`. Places where the text layer and the page file have different numbers of words, or very unlike words, were not examined. This is not a proofread.

**Transcription errors found** (our scan clearly prints these; corrected from our scan):

| PDF p. | Was | Now (as printed) | Copy 1 |
|---|---|---|---|
| 83 | "the power of the resurrection of the Holy One" (broken at a line end) | "resurection" ("resu-/rection") | "resur-/rection" |
| 130 | "rejoice exceedingly, because of you" | "excedingly" | the same as Pitt |
| 368 | "the twenty and second year" | "seeond" | the same as Pitt |

**A real difference between the copies, PDF 83:** all three occurrences of the word on this page lack an r in the Pitt copy ("resurection", "resurection", "resu-/rection"), and copy 1 prints all three with two ("resurrection", "resurrection", "resur-/rection"). Checked on the unaligned copy 1 image. This looks like a correction made during the print run. The page file follows Pitt.

The other places viewed were OCR noise from broken, faint or blotted type, clipped page edges, or places where the page file already matches the print.

## 6k. Page-by-page comparison with copy 1: PDF 59–83

On 2026-12-04 (Claude Sonnet 5.5) PDF 59–83 were compared with Library of Congress copy 1 by the method of §6g. On the 23 pages other than 66 and 67 the alignment method flagged 619 places, all viewed side by side on the review sheets, and the doubtful ones enlarged. **PDF 66 and 67** are faint in the Pitt scan and failed to align; they were aligned again from matching words with a temporary script (not in `tools/`), and every line of both pages was viewed with the two copies one above the other. The word comparison reported five hits, all OCR noise. Apart from PDF 66–67 this is **not** a line-by-line reading, and a very faint or small difference could be missed.

**Real differences between the copies** (page files follow Pitt). Both were then checked in copy 2 as well, which agrees with copy 1:

| PDF p. | Pitt | Copies 1 and 2 |
|---|---|---|
| 73 | "Behold, my soul deliteth in the things of the Lord" | "delighteth". The earlier "my soul deliteth in the Scriptures" on the same page is "deliteth" in all three |
| 83 | "resurection" twice and "resu-/rection" (found in §6j) | "resurrection" twice and "resur-/rection" |

Both look like corrections made during the print run.

**Not changed:** on the faint PDF 66, some marks in the Pitt scan have lost their lower parts (after "his life" and "Laban" they can look like colons); the page file's semicolons agree with copy 1 and were left. Other places flagged were wear, inking, specks, stains and warping at the page edges.

**Transcription errors found:** none. No page file was changed.

## 6l. Page-by-page comparison with copy 1: PDF 84–108

On 2026-12-04 (Claude Sonnet 5.5) PDF 84–108 were compared with Library of Congress copy 1 by the method of §6g. All pages aligned. The alignment method flagged 476 places, all viewed side by side on the review sheets, and the doubtful ones enlarged. The word comparison reported one hit (OCR noise, PDF 90). This is **not** a line-by-line reading, and a very faint or small difference could be missed.

**Differences in wording between the copies:** none found.

**Two small points of punctuation** (page files not changed; both checked in copy 2 as well, which agrees with copy 1; listed for the owner in `secondary-sources.md`):

| PDF p. | Pitt and the page file | Copies 1 and 2 |
|---|---|---|
| 86 | "God is his name: And whoso knocketh" | "name." The upper mark in Pitt is small and, unlike the printer's colons, has no space before it, so it may be a speck over a period |
| 99 | "the Lord cut / off from Israel", with only a faint speck after "cut" | a hyphen at the line end, "cut-/off" |

A few other marks seen only in one scan (such as a dot after the folio "103" on PDF 107) were judged specks. The other places flagged were wear, inking, specks, stains and warping at the page edges.

**Transcription errors found:** none. No page file was changed.

## 6m. Page-by-page comparison with copy 1: PDF 109–133

On 2026-12-04 (Claude Sonnet 5.5) PDF 109–133 were compared with Library of Congress copy 1 by the method of §6g. All pages aligned. The alignment method flagged 566 places, all viewed side by side on the review sheets, and the doubtful ones enlarged. The word comparison reported six hits; each was OCR noise or, on PDF 126, text lost at the Pitt edge (below). Because the sheets did not flag everything lost there, the gutter-side end of every line of these pages was also viewed beside copy 1 (new script `tools/collate_edges.py`). This is **not** a line-by-line reading, and a very faint or small difference could be missed. PDF 9–108 had this view afterwards (§6n).

**Clipped text on PDF 126** (the right ends of about ten lines near the foot are cut off in Pitt; not listed in §6e). The page file already had the letters written whole ("the", "that", "also", "everlasting", "and I"), and they agree with copy 1. Two punctuation marks were missing or different and were changed from copy 1 (LOC image 125) under the owner's rule for clipped places; copy 2 agrees, and no trace in Pitt contradicts them:

| Was | Now |
|---|---|
| "I speak unto you as the voice" | "I speak unto you, as the voice" |
| "condemn you at the last day; for what" | "condemn you at the last day: for what" |

**A difference between copies (not applied):** PDF 119, "saith the Lord God of Hosts: fo notwithstanding": Pitt and copy 2 print "fo"; copy 1 prints "for", with a weak r. The page file follows Pitt.

**Points of punctuation** (page files not changed; listed for the owner in `secondary-sources.md`):

| PDF p. | Pitt and the page file | Other copies |
|---|---|---|
| 110 | "and the saints; and stone them" (small upper dot, no space before it) | copies 1 and 2: "saints," |
| 117 | "with a few stripes; and" (the same kind of mark) | copies 1 and 2: "stripes," |
| 112 | running head: Pitt's mark after "NEPHI" looks like a comma; the page file has a period | copy 1: a period, with a speck above (copy 2 not checked) |

The other places flagged were wear, inking, specks, stains and warping at the page edges. **Transcription errors found:** none apart from the two clipped-edge changes above.

## 6n. Line-end view of PDF 9–108

On 2026-12-04 (Claude Sonnet 5.5) the gutter-side end of every line of PDF 9–108 was viewed beside copy 1 (`tools/collate_edges.py`; the check introduced in §6m), using for PDF 66–67 the word-matched alignment of §6k. **No text cut off at the Pitt gutter was found**, and no page file was changed. A few differences in marks at line ends seen on the way (PDF 10, 22, 52, 58, 66) were enlarged: each is a speck, blot or faded mark, and the page files were left as they are. Only the gutter-side ends were viewed, not the outer, top or bottom edges.

## 6o. Page-by-page comparison with copy 1: PDF 134–158

- **Scope:** PDF 134–158. All pages aligned; PDF 141, flagged for an alignment check (faint in Pitt), was seen on its sheets to be aligned. The 738 flagged places on 24 review sheets and the gutter-side line ends of all 25 pages (5 sheets, `tools/collate_edges.py`) were viewed. This is not a line-by-line reading.
- **Word comparison:** six hits (PDF 134, 144, 146, 147, 150, 156), each viewed; all OCR noise.
- **Clipping:** the line-end view showed no new place needing a change. PDF 142 and 145 had their clipped places completed earlier (§6e).
- **No page file was changed.**
- **Difference between copies (not applied):** PDF 148, Pitt and copy 2 print "went obout", copy 1 prints "about". The page file follows Pitt (a printer's error, already in `printer-typos.md`). The other odd spellings looked at on that page ("dilgence", "recieve", "re-/record", "covenated", "feading") are the same in Pitt and copy 1.
- **Punctuation question for the owner (not applied):** PDF 153, last word of the page: the page file reads "with them", as Pitt looks, where copies 1 and 2 print "them;". The Pitt margin is intact there; only a faint speck shows.
- **Inking:** PDF 139, the last word "have" has a heavily inked e in Pitt that looks like an o; other e's on the line are filled too, copy 1 prints "have", and the page file is unchanged.

## 6p. Page-by-page comparison with copy 1: PDF 159–183

- **Scope:** PDF 159–183. All pages aligned. The 675 flagged places on 22 review sheets and the gutter-side line ends of all 25 pages (5 sheets) were viewed. This is not a line-by-line reading.
- **Word comparison:** five hits (PDF 161, 162, 169, 176, 180), each viewed; all OCR noise (on PDF 176 "gift", read as "gilt" from the Pitt text layer, shows as "gift" in all three copies).
- **No difference in wording between copies, no clipped text needing a change, and no page file changed.**
- **Marks also viewed in copy 2** (PDF 161 "you,", 164 "behold,", 167 "therefore," and running head, 171 "made,", running heads of PDF 168, 178 and 179): small extra marks in one scan or another were judged specks or ink; the page files were left as they are.

## 6q. Page-by-page comparison with copy 1: PDF 184–208

- **Scope:** PDF 184–208. **PDF 197** did not align by the usual method (copy 1 is heavily foxed there); it was aligned from matching words with a temporary script (not in `tools/`) and every line was viewed with the two copies one above the other. PDF 192 was flagged for a check (many places, from faint printing in Pitt) and was seen on the sheets to be aligned. On the other 24 pages, 772 flagged places on 25 review sheets were viewed; the gutter-side line ends of all 25 pages (5 sheets) were viewed. Apart from PDF 197 and 208 this is **not** a line-by-line reading.
- **Word comparison:** two hits (PDF 184 and 201), both viewed; OCR noise.
- **PDF 208** was then viewed line by line in Pitt and both Library of Congress copies.

**Real differences between the copies** (page file follows Pitt; copies 1 and 2 agree with each other):

| PDF p. | Pitt | Copies 1 and 2 |
|---|---|---|
| 208 | "they built a city which they called Helam" | "a city, which" |
| 208 | "yea in the city of Helam" | "yea, in" |
| 208 | "which was the daughters, of the Lamanites" | "daughters of" |

- **Marks also viewed in copy 2** (PDF 184, 187, 188, 191, 198, 199, 200, 203, 207 and 208): the doubtful ones in the waiting table of `secondary-sources.md` are PDF 184 ("me;") and the running head of PDF 203. The others (among them extra small marks in Pitt at "Abinadi" on PDF 184, "them," on 198, "ceremony," on 199 and "so I" on 207) were judged specks, stains or inking.
- **No clipped text needing a change, no transcription error found, and no page file changed.**

## 6r. Page-by-page comparison with copy 1: PDF 209–233

- **Scope:** PDF 209–233. All 25 pages aligned. 779 flagged places on 25 review sheets were viewed, and the gutter-side line ends of all 25 pages (5 sheets). Apart from PDF 209 and 212 this is **not** a line-by-line reading.
- **Word comparison:** eight hits (PDF 209, 212, 214, 215, 218 twice, 220, 229), all viewed. PDF 209 "tbat" is a difference between the copies (below); the others are OCR noise.
- **PDF 209 and 212** were then viewed line by line in Pitt and both Library of Congress copies.

**Real differences between the copies** (page file follows Pitt; copies 1 and 2 agree with each other):

| PDF p. | Pitt | Copies 1 and 2 |
|---|---|---|
| 209 | "tbat they would grant" | "that" |
| 209 | "grant nnto them" | "unto" |
| 209 | "king of the Lananites" | "Lamanites" |
| 209 | "a verry cunning people" | "very" |
| 212 | "confered" (already noted in §6f) | "conferred" |
| 227 | "punished unto death", no full stop printed | "death." |

- **The comparison tool missed two of these.** "tbat" came from the word comparison of an earlier pass and "nnto" from the line-by-line view of PDF 209; neither was flagged on the review sheets, because the letters are too alike in shape. A page not read line by line can hide differences of this kind.
- **Same side of one sheet:** PDF 208, 209 and 212 belong, with PDF 197, 200, 201, 204 and 205, to the outer forme of signature 13. This suggests that the Pitt copy has an earlier, less corrected state of that forme. The other five pages were afterwards read line by line in all three copies and show no difference (§6s).
- **PDF 214:** the letters "sha" of "him shall" near the foot are barely printed in Pitt; the traces agree with copies 1 and 2, which print "shall", as the page file already reads.
- **PDF 216:** the folio "122" is the same in all three copies.
- **Marks also viewed in copy 2:** the doubtful ones are PDF 214, 215, 225 and 230 (waiting table of `secondary-sources.md`). Others, among them extra small marks in Pitt after "what" and "given" on PDF 213, "no" on 216 and "yea" on 219, were judged specks, stains or inking. Copy 2 did not align automatically on PDF 229, 231 and 233; no doubtful mark depended on it.
- **No clipped text needing a change, no certain transcription error found, and no page file changed.** One possible omission (a mark after "day" at the foot of PDF 225) is left for the owner.

## 6s. Line-by-line comparison of three copies: PDF 197, 200, 201, 204 and 205

- **Why:** these are the other pages of the outer forme of signature 13, where §6q and §6r found differences on PDF 208, 209 and 212.
- **Scope:** every printed line of the five pages, with the running heads and the signature mark "13" of PDF 197, was viewed in Pitt, copy 1 and copy 2, one above the other. PDF 197 used the word-matched alignment of §6q for copy 1. At many line ends of PDF 200 and 204 copy 2 runs into the gutter, so those rest on Pitt and copy 1. The scans were compared **with one another**; this was not a new proofread of the page files against Pitt.
- **Result:** no difference between the copies in wording, spelling or punctuation was found. Two line-end marks that look like periods in Pitt (PDF 200 "come up," and 201 "for behold,") were enlarged and judged broken commas, as the page files read. "for the the space" on PDF 200 is in all three copies.
- **No page file changed.**

## 6t. Secondary-copy comparison of PDF 234–258

- **Scope:** all 25 pages aligned with copy 1; every one of the 906 flagged places (29 sheets) and the 5 line-end sheets was viewed. Copy 2 (third witness) was used to judge the doubtful places. This was not a line-by-line reading.
- **New word check:** `collate_words.py --differences` was added after §6r showed that the image comparison can miss letters of like shape. It reports a word where readings of **both** Library of Congress copies give the same word and it is not the page file's. It finds copy differences and also errors on which the Pitt OCR layer had "corrected" the same way we had. Most of its hits are words lost at a line end.
- **Two transcription errors fixed** (both silent corrections of printer's errors, printed so in all three copies): PDF 244 "suffer his people according" → "acccording"; PDF 248 "would not receive me" → "reccive". Both added to `printer-typos.md`.
- **Differences or doubtful marks, not applied** (see the waiting table in `secondary-sources.md`):

| PDF p. | Pitt (page file) | Other copies |
|---|---|---|
| 235 | "followers of God;" | "God," in copies 1 and 2 |
| 239 | "child of the Devil:" | copy 1 "Devil;" (copy 2 not usable there) |
| 242 | the page file reads "it also came"; the c is filled in and looks like e | copy 1 the same; copy 2 a clear "came" |
| 250 | "day of judgment;" | "judgment," in copies 1 and 2 |

- Other marks viewed in three copies (broken commas on PDF 236, 238, 239 and 240 where the page files already read ","; specks on PDF 247, 252, 253 and 254) need no change.

## 6u. Secondary-copy comparison of PDF 259–283

- **Scope:** all 25 pages aligned with copy 1; every one of the 834 flagged places (27 sheets) and the 5 line-end sheets was viewed. Copy 2 (third witness) was used to judge the doubtful places. This was not a line-by-line reading.
- **Word check:** `collate_words.py --differences` gave four hits (PDF 264, 268, 273, 274); all are machine misreadings. No transcription error was found and no page file was changed.
- **Limit:** copy 2 is tightly bound here and hides some gutter-side text (it would not align at all on PDF 274 and 275), so the two-copy word check is weaker on such pages.
- **Differences between copies** (the page files follow Pitt):

| PDF p. | Pitt (page file) | Copy 1 | Copy 2 |
|---|---|---|---|
| 279 | "And Ammon saith, This is God." | lowercase "this" | "This" |
| 282 | "their servants, prostrate" | "prostate" | "prostrate" |
| 283 | "the self-same thing:" | "thing," | "thing:" |

- **Doubtful marks, not applied** (waiting table in `secondary-sources.md`): PDF 263 "children of men;", PDF 265 a comma-like mark after "destroy Alma" at a line end, PDF 272 "the word of God;".
- Other marks viewed in three copies (faint marks above commas, broken commas and line-end specks on PDF 262–264, 267, 268, 273 and 278) need no change.

## 6v. Secondary-copy comparison of PDF 284–308

- **Scope:** all 25 pages aligned with copy 1; every one of the 1015 flagged places (32 sheets) and the 5 line-end sheets was viewed. Copy 2 (third witness) was used to judge the doubtful places. This was not a line-by-line reading.
- **Word check:** `collate_words.py --differences` gave one hit (PDF 296, "now" read as "new"): all three copies have the same flawed "o", and the page file's "now" stands. No transcription error was found and no page file was changed.
- **Faint places:** on PDF 294 and 306–308 parts of the Pitt print are faint. The faintest first lines viewed on PDF 294, 306, 307 and 308 agree with the page files and copy 1; no reading was changed from another copy.
- **Limit:** copy 2 would not align on PDF 294, 306 and 307, and its tight binding hides some gutter-side text elsewhere.
- **Differences between copies** (the page files follow Pitt):

| PDF p. | Pitt (page file) | Copy 1 | Copy 2 |
|---|---|---|---|
| 290 | "eternal" | "Eternal" | "eternal" |
| 290 | "receive" (two places on adjacent lines) | "recieve" (both) | "receive" (both) |
| 291 | "receiving his strength" | "recieving" | "receiving" |
| 291 | "his people which was" | "hia" | "his" |

- **Doubtful marks, not applied** (waiting table in `secondary-sources.md`): PDF 285 "return with him;", PDF 289 "the commandments of God:", PDF 290 "their carnal state;".
- Other marks viewed (faint specks above commas on PDF 284, 285, 290, 291, 299 and 303, a faint upper mark by a full stop on PDF 292, 303 and 305, Pitt-only specks at line ends on PDF 286, 288 and 290, a broken "y" in "they" on PDF 295 and a stray hair across a line on PDF 300) need no change.

## 6w. Secondary-copy comparison of PDF 309–333

- **Scope:** all 25 pages aligned with copy 1; every one of the 584 flagged places (19 sheets) and the 5 line-end sheets was viewed. Copy 2 (third witness) was used to judge the doubtful places. This was not a line-by-line reading.
- **Word check:** `collate_words.py --differences` gave seven hits (PDF 310, 314, 316, 321, 322, 329); all seven were viewed in three copies and are machine misreadings or worn type. No transcription error was found and no page file was changed.
- **Faint or blotted places:** the lower part of PDF 325 is faintly printed in Pitt, and a blot on PDF 322 covers part of "of" and "understand" on two lines. The page files agree with the copies there; nothing was changed.
- **Difference between copies** (the page file follows Pitt):

| PDF p. | Pitt (page file) | Copy 1 | Copy 2 |
|---|---|---|---|
| 310 | "according to thy words." | "words:" | "words." |

- **Doubtful marks, not applied** (waiting table in `secondary-sources.md`): PDF 311 "And, now" and "of thyself, knowest".
- Other marks viewed (faint specks above commas on PDF 312 and 323, a broken comma in "For behold," at the foot of PDF 332, specks in the margin or at line ends on PDF 314 and 325) need no change.

## 6x. Two-copy word check of PDF 9–233

- **Scope:** `collate_words.py --differences` (reports words where both Library of Congress copies read something other than the page file), which had been run only from PDF 234 on, was run over all 225 pages of PDF 9–233 after downloading the missing copy 2 images. Its page trim cut off line ends on some pages (clusters on PDF 17, 94, 110, 144, 168, 182 and 218), so a second pass was made over all 225 pages with a wider trim. The two passes gave 265 and 111 hits, 318 distinct.
- **Viewed:** 96 places by eye, in three copies except where a copy did not align (PDF 67 was judged from Pitt alone; on PDF 197 and 229 one copy was missing from some crops). Not viewed: words merely cut short at a line end that only one pass reported, the small-capital "AND" and "NEPHI" of headings, a dropped "I", other dropped words reported by only one pass (except some on PDF 9, 11, 17, 23, 45, 54 and 191), and the differences already recorded on PDF 73, 83 and 209.
- **One transcription error:** PDF 214 prints "and **shall** gather together my sheep" in all three copies; the page file had silently changed it to "shalt". Corrected. All 108 places where the page files read "shalt" before this fix were viewed on the Pitt scan; the other 107 print "shalt".
- No other transcription error and no new difference between copies was found.
- **Limits:** the check compares words only, not punctuation or capitals, and misses a place where the OCR reads a misprint as the correct word.

## 6y. Secondary-copy comparison of PDF 334–358

- **Scope:** all 25 pages aligned with copy 1; every one of the 746 flagged places (24 sheets) and the 5 line-end sheets was viewed. Copy 2 (third witness) was used to judge the doubtful places. PDF 341 was marked for an alignment check: its Pitt print is faint and broken, the alignment itself is good, and its places agree with copy 1. This was not a line-by-line reading.
- **Word check:** `collate_words.py --differences` was run with its own page trim and again with a wider one (§6x), because the first clipped line ends on PDF 350, 352, 354 and 356. The hits on PDF 338 ("seeond") and 340 ("restoiation") are printer's errors in all three copies that the page files already keep; the other hits viewed or reported by one pass only are machine misreadings, worn type or clipped words. No transcription error was found and no page file was changed.
- **Differences between copies** (the page file follows Pitt):

| PDF p. | Pitt (page file) | Copy 1 | Copy 2 |
|---|---|---|---|
| 346 | "the river Sidon" | "the River Sidon" | "river" |
| 346 | "in the wilderness," (end of line) | "wilderness,)" (no opening parenthesis seen) | "wilderness," |
| 347 | "the river Sidon" (first two on the page) | "River" both times | "river" |
| 347 | "their lands and their liberty, and" | "lands, and their liberty and" | as Pitt |
| 355 | "their armours girded about their loins" | "armors", with a wide gap before "loins" | as Pitt |

- **Doubtful marks and letters, not applied** (waiting table in `secondary-sources.md`): PDF 335 "righteousness:", 346 "battle;", 350 "faith", 356 "these".
- Other marks viewed (a hyphen-like speck after "there" at a line end on PDF 343, a stray mark under "salvation" on PDF 337, a speck between "cast" and "out" on PDF 338, a broken semicolon after "Amalickiahites" on PDF 356, damaged letters in "faithful" and "church" on PDF 349) need no change.

## 6z. Secondary-copy comparison of PDF 359–383

- **Scope:** all 25 pages aligned with copy 1; the 658 flagged places (21 sheets) and the 5 line-end sheets were viewed. Copy 2 (third witness) was used to judge the doubtful places. This was not a line-by-line reading.
- **Word check:** `collate_words.py --differences` was run with its own page trim and again with a wider one (§6x); the first clipped many line ends on the even-numbered pages from PDF 366 on. The hits of the wider pass were viewed or traced to a word divided at a line end.
- **One transcription error:** PDF 372 prints "**yieided** to the standard of liberty" (a dotted i for the l) in all three copies; the page file had silently changed it to "yielded". The Pitt l is broken but the dot is visible. Corrected and added to `printer-typos.md`. The other 31 places where the page files read "yield…" or "yiel-" were viewed on the Pitt scan and print an l.
- No difference in wording or punctuation between copies was established on these pages.
- **Doubtful mark, not applied** (waiting table in `secondary-sources.md`): PDF 375, a possible dot after "save they had".
- Other marks viewed (faint specks after "army" at a line end on PDF 360 in copy 1, above the comma after "wild" on PDF 361, and after "city" at a line end on PDF 376 in Pitt; damaged letters in "ward" on PDF 367 and "Ammon" at a line end on PDF 380) need no change.

## 6aa. Secondary-copy comparison of PDF 384–408

- **Scope:** all 25 pages aligned with copy 1; the 570 flagged places (18 sheets) and the 5 line-end sheets were viewed. Copy 2 (third witness) was used to judge the doubtful places (it was marked for an alignment check on PDF 384–386 and 401). This was not a line-by-line reading.
- **Word check:** `collate_words.py --differences` was run with its own page trim and again with a wider one (§6x); the first clipped many line ends, mostly on PDF 394, 396, 404 and 406. The hits of the wider pass were viewed and agree with the page files.
- No transcription error was found, no difference in wording or punctuation between copies was established, and no page file was changed.
- **Doubtful letter and mark, not applied** (waiting table in `secondary-sources.md`): PDF 396 "carried", PDF 397 "latter end;".
- Other marks viewed (specks in Pitt between "that" and "we" on PDF 387, after "-parah" (the end of "Antiparah") at the top of PDF 391 and after "Lamanites" lower on that page, before the semicolon after "army" on PDF 392, above the period after "possessions" on PDF 396 and above the comma after "behold" on PDF 399) need no change.

## 6ab. Secondary-copy comparison of PDF 409–433

- **Scope:** all 25 pages aligned with copy 1 (PDF 433 only after retrying with the other copy's image cropped); the 668 flagged places (21 sheets) and the 5 line-end sheets were viewed. The left line ends of PDF 433 did not line up on the line-end sheet and were compared on the aligned page images instead. Copy 2 (third witness) was used to judge doubtful places (it aligned badly on several pages; PDF 421 and 428 were realigned, 433 could not be). This was not a line-by-line reading.
- **Word check:** `collate_words.py --differences` was run with its own page trim and again with a wider one (§6x). The hits of the wider pass and the non-obvious ones of the first were viewed.
- **One transcription error** (found by the word check and confirmed in all three copies): the page file had silently corrected a printer's error. Added to `printer-typos.md`.

| PDF p. | Page file had | Pitt, copy 1 and copy 2 print |
|---|---|---|
| 430 | "go unpunished, because of their money" | "go unpunished, bacause of their money" |

- No difference in wording or punctuation between copies was established.
- **Doubtful mark and letter, not applied** (waiting table in `secondary-sources.md`): PDF 413 "them, notwithstanding"; PDF 417 "dissensious" (already listed).
- Other places viewed need no change: PDF 412 "band" has a d with a broken ascender in all three copies; the rest are specks, stains and creases.

## 6ac. Secondary-copy comparison of PDF 434–458

- **Scope:** all 25 pages aligned with copy 1; the 503 flagged places (16 sheets) and the 5 line-end sheets were viewed. Copy 2 (third witness) was used to judge doubtful places (PDF 436 was realigned; 450 was marked for an alignment check). This was not a line-by-line reading.
- **Word check:** `collate_words.py --differences` was run with its own page trim and again with a wider one (§6x). The first clipped many line ends. The hits of the wider pass were viewed and agree with the page files.
- No transcription error was found, no difference in wording or punctuation between copies was established, and no page file was changed.
- **Doubtful mark, not applied** (waiting table in `secondary-sources.md`): PDF 448 "lift him up;".
- Other places viewed need no change: PDF 440 "And" (before "this war") has a d with a broken ascender in all three copies; Pitt has specks after "loveth" (PDF 450), "slow" (PDF 444) and "night" (PDF 457) and beside a comma on PDF 452; copy 1 has ink marks on PDF 445 and 446.

## 6ad. Secondary-copy comparison of PDF 459–483

- **Scope:** all 25 pages aligned with copy 1; the 648 flagged places (21 sheets) and the 5 line-end sheets were viewed. Copy 2 (third witness) was used to judge doubtful places (PDF 482 was realigned; 464, 465, 479 and 483 were marked for an alignment check). This was not a line-by-line reading.
- **Word check:** `collate_words.py --differences` was run with its own page trim and again with a wider one (§6x).
- **Transcription errors fixed (2):**
  - PDF 466 "this people in righteonsness" (turned u; all three copies). The page file had "righteousness".
  - PDF 476 "would not have been burned in that great city Zarahemla". The page file had "buried". Pen marks cross the first letters in the Pitt copy; the "ed" and parts of the other letters show, and copies 1 and 2 print "burned" clearly, with b and u in italic types (written `*bu*rned`).
- **Difference between copies, not applied:** PDF 482, last line: copy 1 prints "Fathre"; Pitt and copy 2 print "Father".
- **Doubtful marks, not applied** (waiting table in `secondary-sources.md`): PDF 466 "cut-off", PDF 476 "repent;", PDF 479 "us;".
- Other places viewed need no change: Pitt has specks after "verily" (PDF 477), "enemies" (PDF 472), "wings" (PDF 478), "that" (PDF 467) and "whoso" (PDF 483).

## 6ae. Secondary-copy comparison of PDF 484–508

- **Scope:** all 25 pages aligned with copy 1; the 582 flagged places (19 sheets) and the 5 line-end sheets were viewed. Copy 2 (third witness) was used to judge doubtful places (PDF 495 was marked for an alignment check). This was not a line-by-line reading.
- **Word check:** `collate_words.py --differences` was run with its own page trim and again with a wider one (§6x).
- No transcription error was found, and no page file was changed.
- **Differences between copies, not applied** (the page files follow Pitt; copies 1 and 2 agree with each other):
  - PDF 487: Pitt "to morrow" (no hyphen, clean paper); copies "to-morrow".
  - PDF 494: Pitt "he took of the break, and berak"; copies "bread".
  - PDF 494: Pitt "unto the disciples, behold"; copies "Behold".
  - PDF 496: Pitt "partake of my flesh, and blood"; copies "flesh and".
  - PDF 501: Pitt "I will make thy hoops brass"; copies "hoofs".
- "break" (PDF 494) and "hoops" (PDF 501) were added to the typo catalog.
- **Doubtful mark, not applied** (waiting table in `secondary-sources.md`): PDF 492 "my Gospel:". The earlier questions on PDF 497 "numher" and 500 "muititude" stand; copy 2 reads as copy 1.
- Other places viewed need no change: Pitt has specks after "say" (PDF 485), "after" (PDF 501) and "years" (PDF 508). On PDF 497 the warped copy 1 image makes "chosen." look italic; the copy 1 original is roman.

## 6af. Secondary-copy comparison of PDF 509–533

- **Scope:** all 25 pages aligned with copy 1; the 614 flagged places (20 sheets) and the 5 line-end sheets were viewed. Copy 2 (third witness) was used to judge doubtful places. This was not a line-by-line reading.
- **Word check:** `collate_words.py --differences` was run with its own page trim and again with a wider one (§6x).
- No transcription error was found, and no page file was changed.
- **Difference between copies, not applied:** PDF 511: Pitt "the name of Christ, which is in my name?"; copies 1 and 2 "which is my name?" (their line is spaced differently, with a smeared look in the aligned images; the raw images are clean). Added to the typo catalog.
- **Differences in copy 1 only, not applied** (copy 2 reads as Pitt, and so do the page files):
  - PDF 517: copy 1 lacks commas in "yea wo", "Turn all", "Gentiles from" and "abominations and", and prints "adolatrys" for "idolatries".
  - PDF 518: "land." for "land,". PDF 520: "church which". PDF 521: "year there" and "ites and".
  - PDF 525: copy 1 prints "mur-/derers" where Pitt and copy 2 have "rum-/derers".
  - PDF 528: "commence" without the comma. PDF 530: "numbered" without the comma.
  - PDF 529: "stireth" for "stirreth", "scence" for "scene", "desolation" for "Desolation".
- Other places viewed need no change (specks in Pitt on PDF 510, 517 and 531, and ink damage).

## 6ag. Secondary-copy comparison of PDF 534–558

- **Scope:** all 25 pages aligned with copy 1 (PDF 557 failed with the standard settings and was aligned with the copy image reduced to 0.7); the 491 flagged places (16 sheets) and the 5 line-end sheets were viewed, and the line starts of PDF 557 were compared separately because the line-end tool could not align that page. Copy 2 (third witness) was used to judge doubtful places. This was not a line-by-line reading.
- **Word check:** `collate_words.py --differences` was run with its own page trim and again with a wider one (§6x).
- No transcription error was found, and no page file was changed.
- **Differences between copies, not applied** (the page files follow Pitt):
  - PDF 536: Pitt "upon the plates; but I have not. Friends I have none, for I am alone"; copies 1 and 2 "but I have not; and ore I have none". This is the largest difference in wording found so far in the comparison.
  - PDF 539: Pitt "found spotless,"; copies "spotless;".
  - PDF 550: Pitt "shew ro greater things"; copies "no" (noted in the typo catalog).
- **Difference in copy 1 only:** PDF 546: copy 1 "brethren of their sins"; Pitt and copy 2 "brethern".
- **Doubtful mark, not applied** (waiting table in `secondary-sources.md`): PDF 544 "unto me of thy seed", where Pitt has a dot after "me".

## 6ah. Secondary-copy comparison of PDF 559–583

- **Scope:** all 25 pages aligned with copy 1; the 504 flagged places (16 sheets) and the 5 line-end sheets were viewed. Copy 2 (third witness) was used to judge doubtful places. This was not a line-by-line reading.
- **Word check:** `collate_words.py --differences` was run with its own page trim and again with a wider one (§6x).
- **Transcription error fixed:** PDF 580 "baptism, save they took upon them" (the page file had "save, they"). The mark after "save" on the Pitt page is an orange-brown stain, unlike the ink, and neither Library of Congress copy has a comma there.
- **Difference between copies, not applied** (the page files follow Pitt): PDF 579: Pitt "and the elder priest did minister it"; copies 1 and 2 "the elder or priest", with the words before it set more tightly (noted in the typo catalog).
- **Doubtful marks, not applied** (waiting table in `secondary-sources.md`): PDF 576 "had not been slain," and PDF 580 "remember him;".

## 6ai. Secondary-copy comparison of PDF 584–592

- **Scope:** all 9 pages aligned with copy 1; the 188 flagged places (6 sheets) and the 2 line-end sheets were viewed. Copy 2 (third witness) was used to judge doubtful places. This was not a line-by-line reading. With these pages the image comparison has covered the whole of the text, PDF 9–592.
- **Word check:** `collate_words.py --differences` was run with its own page trim and again with a wider one (§6x).
- No transcription error was found, no page file was changed, and no clear difference between copies was seen.
- **Doubtful readings, not applied** (waiting table in `secondary-sources.md`): PDF 586 "unto them, and" and PDF 589 "meroy". The mark on PDF 587 after "son Moroni" was already in the table.

## 6aj. The owner's decisions on the waiting readings

The 51 doubtful readings collected in §6e–§6ai (the "Waiting for the owner" table of `secondary-sources.md`) were reviewed by the owner on 2026-12-10 in a page built by `tools/review/make_waiting_review.py` (the Pitt scan and both Library of Congress copies at each place, beside the page text).

- **Changed (36):** PDF 86 ":" to "."; 110, 117, 184, 230, 235, 250, 263, 272, 285, 290, 346, 397, 448, 476, 479, 580 ";" to ","; 153 ";" added at the foot of the page; 158 a dash added ("Lord.—"); 215 the hyphen after "the" removed; 239 ":" to ";"; 289, 335, 492 ":" to "."; 311 the commas in "And, now" and "thyself, knowest" removed; 586 the comma after "them" removed; 587 a period added after "son Moroni"; 466 "cut-off" to "cut off"; letters: 320 "wouid" to "would", 371 "soldiers" to "soldier", 417 "dissensious" to "dissensions", 497 "numher" to "number", 500 "muititude" to "multitude", 577 "wben" to "when", 589 "meroy" to "mercy".
- **Kept (15):** PDF 99, 112, 203, 214, 225, 242, 265, 350, 356, 375, 396, 413, 486, 544, 576.
- Copy 2 on PDF 239, earlier not usable, was aligned for this review and prints "Devil;" like copy 1.
- Catalog entries for the corrected readings (`numher`, `muititude`, `wben`, `wouid`, `meroy`, and the page-end "the-") were removed from `tools/make_typo_catalog.py`; `printer-typos.md` now has 163 occurrences. The combined files were rebuilt.
- A few of these change a printed reading to the other copies' (for example "soldier," and "dissensions"), by the owner's decision; the rule for changing from another copy stays as before.

### Rule change, 2026-12-10

The owner revised the rule for secondary copies: the goal is the text of the 1830 edition, not of one physical copy. Where the Library of Congress copies are clearer and Pitt differs only through wear or image quality, the page files follow them; where the copies were genuinely printed differently, Pitt stays and the difference is recorded. The differences recorded in §6g–§6ai were made under the earlier, stricter rule (reported, not applied) and have not yet been re-sorted. Only the decisions in §6aj and the earlier clipped-place changes (§6e) were applied under the old rule.

## 6ak. Re-sorting the recorded differences under the revised rule

On 2026-12-10 the 24 places where copies 1 and 2 agreed against Pitt (§6g–§6ai: PDF 73, 83 three times, 208 three times, 209 four times, 212, 227, 487, 494 twice, 496 twice, 501, 511, 536, 539, 550, 579) were viewed in all three copies (`tools/review/make_waiting_review.py --items tools/review/difference-items.py`). Twenty-one differ in the type itself (another letter, word, or printed mark), so they are real printing differences and the page files keep Pitt. No page was changed. Three could not be sorted (PDF 227 no full stop, PDF 496 "wben", PDF 539 "spotless,") and were decided by the owner the same day: PDF 227 and 539 kept as Pitt, PDF 496 "wben" changed to "when" (wear). PDF 496 "wben" was found by this pass and had not been compared before. Where only copy 1 differs, copy 2 agrees with Pitt and nothing was changed.

## 7. Compiled text

`book-of-mormon-1830.md` (about 273,400 words) is generated by `tools/compile_markdown.py`: it leaves out PDF 2, 4 and 597 (library bookplate, Internet Archive notice and conservation record, all added after 1830), removes comments, running heads, footers and marginal-note sections, and rejoins paragraphs marked `<!-- cont -->`; a `<!-- page NNN -->` comment marks the start of each page's text. `book-of-mormon-1830.txt` is the same with all markup removed. `book-of-mormon-1830-sparse.txt` is the Book of Mormon text only, limited to the PDF ranges in `PAGE_RANGES` in `tools/make_sparse.py`: the title page (PDF 5, because it was translated from the plates, without the 1830 imprint paragraphs at its foot) and PDF 9–592. (Changed at the owner's request after the first build, which started at PDF 9.) **A compile bug was found and fixed late:** where a page ends in the middle of a paragraph and also carries a signature-mark footer (`---` rule + `Footer:` line), the rule line was mistaken for the paragraph being continued, so the next page's first word was glued onto it as `--word` and the real paragraph was left unjoined (about 60 places in each of the `.md`, `.txt` and sparse files, for example "the Laman-" … "--ites"). `tools/compile_markdown.py` now drops the rule line before joining; the three compiled files were rebuilt (Markdown 273,395 words, plain text 270,890, sparse 269,535) and checked: no `--` fragments, no unjoined hyphen at a paragraph end, and only the two Internet Archive notice lines (no longer included) began in lowercase. The page files were never affected. `README.md` was edited by hand by the owner after the AI draft; treat the current text as the owner's and edit it in place, not by regenerating it.
