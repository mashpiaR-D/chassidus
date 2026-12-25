# Havaya pass: the rule for the rerun on the source books, fixed before the books can be seen

Written on December 25, 2026, while the full-library server was still refusing connections (seven attempts, all
HTTP 502). The rule is fixed now so that it cannot be shaped by what the library turns out to hold.

**Seed.** 20261226.

**Strata.** The same ten as in `sample.py`, taken from the server's own list of works, not from the manuscripts:
Alter Rebbe; Mitteler Rebbe; R. Aharon of Strashelye; Rebbe Rashab; letters and conduct (Hayom Yom, Igros
Kodesh, Tzava'at HaRivash and the like); non-Chabad Chassidus; philosophy (Rambam, Kuzari); Zohar and Tikkunim;
R. Meir ibn Gabbai and the Ramak; Maharal and Shelah. Two further works are added for the prediction already on
record: Sefer HaChakirah and Likkutei Moharan.

**Draw.** In each stratum, list the works in the order the server gives them, shuffle with the seed, take the
first two: one for discovery, one held out. In each work draw one line number uniformly over the whole file.

**Unit.** The complete section that contains the drawn line, as the file itself marks sections (chapter, maamar,
letter, numbered section). Where a file marks none, the drawn line and the 39 lines after it. The unit is read
whole, in order, in the language of the file. No keyword search is used to choose or to trim it.

**Already seen.** The source lines quoted in the twenty manuscript sections of `SELECTION.md` have been seen. If
a drawn unit overlaps them by more than a quarter, the next line number from the same generator is taken, and the
redraw is reported.

**Order.** The drawn list is committed before any unit is opened. The discovery units are read first. The
hypotheses in `HYPOTHESES.md` stand as written; anything added after the discovery units is committed before a
held-out unit is opened.

**Three lines to read in any case,** because the first pass could not settle them: Sha'arei HaYichud VeEmunah
line 373 whole; the Guide file lines 456-459; and the Likkutei Torah line the release's second quote check gives
for `כח הפלא לחבר שני הפכים בנושא אחד` (line 3614 in that check's copy).

## Change of source, recorded before the draw (same day)

The text server never connected. The owner pointed to the books in his Drive instead. The rule above stands, with
"the server's own list of works" replaced by the Drive catalogue: 174 Hebrew files of the foundations library
(folders 01-10) and 85 Hebrew files of the Chabad corpus. Only file titles were seen before the draw. Pools, and
what was left out by genre or as possibly reserved, are written at the top of `rerun_draw.py`. The draw is in
`RERUN-DRAW.tsv`. Drive file ids are kept out of this repository, and so is the text of the books, several of
which carry a publisher's notice against redistribution; only short quotations with line numbers are recorded.

Not available in the Drive: Likkutei Moharan (so that half of the saved prediction is untested), Hemshech Samach
Vav and the Piaseczno books under any title that could be found.

Reserved material in the Drive, none of it opened: the folders "CPT test results" and "1:5 Evaluation", and files
named heldout, holdout, bench, eval or test.

## Unit size, fixed after seeing only the shape of the files (line counts and heading counts, no text)

The files mark sections very unevenly: some headings enclose two lines, others a whole part of a book. So:

- **Section** means the span from the nearest marker line at or before the drawn line to the next marker line.
  Marker lines are Markdown headings of any level, whole-line bracketed titles, and lines that open with a
  bracketed Hebrew number. Scan-page markers are not sections.
- **Too short** (under 1,500 characters): the following sections are added until the unit reaches 1,500.
- **Too long** (over 12,000 characters): the unit is a run of whole lines inside the section, starting at the
  drawn line and running forward to 12,000 characters, or backward from the section's end if the drawn line is
  too near it. Such a unit is reported as a window inside a longer section, and what would have to be read next
  is said.
- **No markers:** the drawn line and the 39 after it, with the same 12,000-character limit.
- **Line draw:** `random.Random("20261226:" + key)`, uniform over the non-empty lines after the file header.
- **Readers.** Each unit is read whole by a reader that has not been shown the hypotheses, and answers the same
  fixed questions. Every Hebrew phrase a reader reports is checked by script against the unit, letter for letter,
  before it is used.

## The units as drawn (`RERUN-UNITS.tsv`), with two things noticed and left as they fell

- **Toras Shalom.** The section headings show this file is the Rebbe Rashab's responsa, arranged by the parts of
  the Shulchan Arukh, not his talks. Responsa were meant to be left out by genre. The title misled the pool; the
  draw stands, and the unit is read as drawn.
- **Derishot BeInyanei HaMalachim.** The marker pattern caught a bracketed word, not a section number. The unit
  is the run of lines the rule produced and is treated as a window, not as a complete section.

Overlap with the first pass, measured by script before reading: one line in one unit (Kuntres HaHitpa'alut)
carries a phrase quoted in the first-pass sections; no unit comes near the one-quarter limit, so nothing was
redrawn.

## A second Sefer HaChakirah unit, added after the first was read

The first Sefer HaChakirah unit fell in `הוספה ג`, which its reader found to be an editor's dictionary of Hebrew
roots with page references, not the book's argument. Read strictly, the saved prediction fails on it, and that
is what the outcome records. Because a dictionary cannot show how the book reasons, one more unit is drawn from
the body of the book only (the part headed `דרך אמונה`, file lines 14-796), with the same seed and the key
`K-P2`, by the same unit rule. It is reported as a second, later test and does not replace the first.
