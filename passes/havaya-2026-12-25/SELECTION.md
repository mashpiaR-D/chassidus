# Havaya pass, December 25, 2026: selection, recorded before reading

**Question.** What conception of reality makes Chassidic reasoning possible in the first place? The collection's
own answer ("Chassidus is one point") is treated here as a question, not a premise.

**What evidence this pass has.** The source books are not in this repository, and the full-library server
(ChassidusIntelligence) refused every connection during this pass (HTTP 502, four attempts). So the only Hebrew
this pass can see is what the manuscripts quote, each with the source file and line the earlier research gave.
That has two consequences, stated now so they cannot be forgotten later:

1. The unit read is a *complete section of a manuscript*, not a complete section of a source book. The Hebrew in
   it was chosen by earlier research that asked of every line "how does this carry the one idea". The draw below
   uses no thematic keyword, but the pool it draws from is already filtered toward unity. A pass on the source
   books themselves would not have this tilt.
2. The manuscripts' English is the earlier research's reading. It is treated as a gloss to be tested, not as
   evidence. Only the quoted Hebrew, its file and its line count as evidence.

**Draw.** `sample.py` in this folder, seed 20261225, run once, output below unedited. Ten strata by author, school
and genre; from each, one manuscript section for discovery and one held out. The held-out sections are not opened
until `HYPOTHESES.md` is committed.

**Disclosure.** Before the draw, the first 60 lines of one manuscript were read only to learn the citation format:
`Derekh-Chayyim-lines-420-717-...`. The draw then happened to pick a later section of that same manuscript
(stratum J, discovery). The section drawn (lines 71-78) was not among the lines seen.

**Reserved material.** Nothing in the repository is marked reserved or held out. The ten HELD OUT sections below
are treated as reserved by this pass.

```
A | DISCOVERY | Tanya-lines-841-1120-Shaar-HaYichud-VehaEmunah-7-19-to-Iggeret-HaKodesh-8-7-October-5-2026 | manuscript.md lines 10-45 | 19 Hebrew quotations
A | HELD OUT  | Tanya-lines-1121-1400-Iggeret-HaKodesh-8-8-to-25-26-October-5-2026 | manuscript.md lines 10-49 | 78 Hebrew quotations
    (stratum A  Alter Rebbe: Tanya (treatise); pool of 6)
B | DISCOVERY | Imrei-Binah-lines-182-265-how-the-range-builds-the-one-idea-October-5-2026 | manuscript.md lines 82-95 | 6 Hebrew quotations
B | HELD OUT  | Imrei-Binah-lines-266-351-how-the-range-builds-the-one-idea-October-5-2026 | manuscript.md lines 83-102 | 5 Hebrew quotations
    (stratum B  Mitteler Rebbe: Gate of Unity, Imrei Binah, Hitpa'alut; pool of 11)
C | DISCOVERY | Shaarei-HaYichud-VeEmunah-lines-779-931-the-Fourth-Gate-the-Gate-of-Lights-and-October-5-2026 | manuscript.md lines 48-63 | 4 Hebrew quotations
C | HELD OUT  | Shaarei-HaYichud-VeEmunah-lines-282-421-the-first-half-of-the-Second-Gate-October-5-2026 | manuscript.md lines 60-73 | 6 Hebrew quotations
    (stratum C  R. Aharon of Strashelye: Sha'arei HaYichud; pool of 7)
D | DISCOVERY | Hemshech-Samach-Vav-lines-2701-3377-Havayah-and-Elokim-the-two-knowledges-and-October-5-2026 | manuscript.md lines 90-105 | 4 Hebrew quotations
D | HELD OUT  | Hemshech-Samach-Vav-lines-1-759-how-the-range-builds-the-one-idea-October-5-2026 | manuscript.md lines 90-115 | 5 Hebrew quotations
    (stratum D  Rebbe Rashab: Samach Vav, Ayin Beis, the prayer tracts; pool of 26)
E | DISCOVERY | Darkei-HaChassidus-sources-B-the-Lubavitcher-Rebbe-the-Tzemach-Tzedek-the-September-29-2026 | manuscript.md lines 51-82 | 28 Hebrew quotations
E | HELD OUT  | Darkei-HaChassidus-sources-D-the-wider-Chassidic-world-beyond-Chabad-September-29-2026 | manuscript.md lines 231-254 | 25 Hebrew quotations
    (stratum E  Letters and conduct: Darkei HaChassidus source books; pool of 4)
F | DISCOVERY | Derekh-HaMelekh-lines-1309-1620-the-inner-meditative-world-October-5-2026 | manuscript.md lines 97-110 | 20 Hebrew quotations
F | HELD OUT  | Chovat-HaTalmidim-the-inner-meditative-world-October-5-2026 | manuscript.md lines 147-190 | 21 Hebrew quotations
    (stratum F  Piaseczno (non-Chabad Chassidus, 20th c.); pool of 11)
G | DISCOVERY | Kuzari-parts-4-and-5-lines-279-350-the-God-of-Abraham-and-the-God-of-Aristotle-October-5-2026 | manuscript.md lines 98-134 | 5 Hebrew quotations
G | HELD OUT  | The-Guide-for-the-Perplexed-Part-One-how-the-range-builds-the-one-idea-October-5-2026 | manuscript.md lines 16-55 | 8 Hebrew quotations
    (stratum G  Philosophy: Rambam, Kuzari; pool of 11)
H | DISCOVERY | Tikkunei-Zohar-17b-42a-Tikkunim-1-20-September-30-2026 | manuscript.md lines 110-183 | 18 Hebrew quotations
H | HELD OUT  | Zohar-part-1-Vayishlach-September-30-2026 | manuscript.md lines 36-43 | 8 Hebrew quotations
    (stratum H  Zohar, Tikkunim, Zohar Chadash; pool of 55)
I | DISCOVERY | Avodat-HaKodesh-range-10-the-Part-of-Purpose-chapters-34-47-lines-1526-1653-October-5-2026 | manuscript.md lines 52-95 | 6 Hebrew quotations
I | HELD OUT  | Or-Yakar-on-prophecy-and-on-Bereshit-1-1-October-5-2026 | manuscript.md lines 35-44 | 5 Hebrew quotations
    (stratum I  Kabbalists: R. Meir ibn Gabbai, Ramak; pool of 36)
J | DISCOVERY | Derekh-Chayyim-lines-420-717-The-Evil-Inclination-as-Twoness-the-Caused-Cleaving-October-5-2026 | manuscript.md lines 71-78 | 9 Hebrew quotations
J | HELD OUT  | Shenei-Luchot-HaBerit-Torah-Shebikhtav-Vayikra-through-Korach-lines-8456-9406-October-5-2026 | manuscript.md lines 23-34 | 4 Hebrew quotations
    (stratum J  Maharal, Shelah; pool of 51)
```
