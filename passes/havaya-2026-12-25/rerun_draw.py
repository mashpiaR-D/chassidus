"""Rerun draw on the source books in the owner's Drive. Seed and unit rule as fixed in RERUN-RULE.md.

Step 1 (this script, no file opened): shuffle each stratum's works, take two (discovery, held out).
Step 2 (rerun_units.py, after download): draw one line per file and take the section that contains it.

The catalogue is two listings of file titles made from Drive without opening any book:
foundations.tsv (174 Hebrew .md files, folders 01-10) and chabad.tsv (85 Chabad Hebrew .txt files).
Pools are fixed by author and genre only. Left out by genre, not by topic: law codes, responsa, prayer-book text,
histories and bibliographies, editors' source notes, and commentaries on the Zohar. Left out as possibly reserved:
every collection titled as maamarim or issued as a year series (a file named heldout_maamarim exists in the Drive
and was not opened, so its contents are unknown).
"""
import csv, random, sys

SEED = 20261226
F = {(r["folder"], r["title"]): r["id"] for r in csv.DictReader(open(sys.argv[1], encoding="utf-8"), delimiter="\t")}
C = {r["work"]: r["file_id"] for r in csv.DictReader(open(sys.argv[2], encoding="utf-8"), delimiter="\t")}

def fol(n, skip=(), only=()):
    out = []
    for (f, t), i in F.items():
        if f != n: continue
        if any(s in t for s in skip): continue
        if only and not any(s in t for s in only): continue
        out.append((t, i))
    return out

def chab(*works):
    return [(w, C[w]) for w in works]

STRATA = [
 ("A Alter Rebbe", chab("Tanya", "Likkutei-Torah", "Torah-Ohr")),
 ("B Mitteler Rebbe", chab("Imrei-Binah", "Ner-Mitzvah-VeTorah-Or", "Pirush-HaMilos", "Shaarei-Orah",
                           "Shaarei-Teshuvah", "Kuntres-HaHitpaalut")),
 ("C R. Aharon of Strashelye", fol("10", only=("Strashelye",))),
 ("D Rebbe Rashab", chab("Hemshech-Ayin-Beis", "Kuntres-HaAvodah", "Kuntres-HaTefillah", "Kuntres-Umaayan",
                         "Toras-Shalom")),
 ("E Letters and conduct", chab("Igros-Kodesh-Alter-Rebbe", "Igros-Kodesh-Mitteler-Rebbe",
                                "Igros-Kodesh-Tzemach-Tzedek", "Igros-Kodesh-Rashab", "Igros-Kodesh-Rayatz",
                                "Igros-Kodesh-Lubavitcher-Rebbe", "Hayom-Yom")
                           + fol("10", only=("Tzavaat HaRivash", "Darkhei Yesharim"))),
 ("F Non-Chabad Chassidus", fol("10", skip=("Strashelye", "Tzavaat HaRivash", "Darkhei Yesharim"))),
 ("G Philosophy", fol("08")),
 ("H Zohar and Tikkunim", fol("01", skip=("Mikdash Melekh",))),
 ("I Ibn Gabbai and Ramak", fol("04", only=("Ibn Gabbai",)) + fol("03", only=("Ramak", "Elimah", "Ohr Neerav",
                             "Or Yakar", "Pardes Rimmonim", "Tomer Devorah"))),
 ("J Maharal and Shelah", fol("06") + fol("07", only=("Shenei Luchot",))),
]
rng = random.Random(SEED)
for name, pool in STRATA:
    pool = sorted(pool)
    rng.shuffle(pool)
    for role, (t, i) in zip(("DISCOVERY", "HELD OUT "), pool[:2]):
        print(f"{name[:1]}\t{role}\t{t}\t{i}")
    print(f"#\t{name}: pool of {len(pool)}")
print(f"K\tPREDICTION\tSefer-HaChakirah\t{C['Sefer-HaChakirah']}")
print("#\tLikkutei Moharan is named in the saved prediction but is not in the Drive, so that half is not tested.")
