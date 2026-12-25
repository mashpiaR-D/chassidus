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
