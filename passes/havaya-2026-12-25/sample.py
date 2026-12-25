"""Blind, seeded draw for the Havaya pass. No thematic keyword is used anywhere.

Frame: the manuscripts in this repository that read one primary work (or one author's works) in order.
Strata are by author / school / genre. The principal (k == 1) manuscript of each result is left out because it is
a synthesis, not a reading. From each stratum two different manuscripts are drawn: the first for DISCOVERY, the
second HELD OUT until the hypotheses are saved. Inside each drawn manuscript one '## ' section is drawn uniformly
from the sections that carry at least MINQ Hebrew quotations; that section is read whole.
If a stratum's draw has no eligible section, the next manuscript in the same shuffled order is taken.
"""
import json, random, re, sys

SEED = 20261225
MINQ = 4
STRATA = {
    "A  Alter Rebbe: Tanya (treatise)":                         ["006"],
    "B  Mitteler Rebbe: Gate of Unity, Imrei Binah, Hitpa'alut": ["007", "008", "009"],
    "C  R. Aharon of Strashelye: Sha'arei HaYichud":            ["013"],
    "D  Rebbe Rashab: Samach Vav, Ayin Beis, the prayer tracts": ["010", "011", "012"],
    "E  Letters and conduct: Darkei HaChassidus source books":  ["015"],
    "F  Piaseczno (non-Chabad Chassidus, 20th c.)":             ["025"],
    "G  Philosophy: Rambam, Kuzari":                            ["016", "017"],
    "H  Zohar, Tikkunim, Zohar Chadash":                        ["018", "019", "020"],
    "I  Kabbalists: R. Meir ibn Gabbai, Ramak":                 ["021", "022"],
    "J  Maharal, Shelah":                                       ["023", "024"],
}
HEB = re.compile(r"[\u05d0-\u05ea][\u05d0-\u05ea\u0591-\u05c7\"'׳״\-־]*(?:[ ,.;:]+[\u05d0-\u05ea][\u05d0-\u05ea\u0591-\u05c7\"'׳״\-־]*){3,}")

def sections(folder):
    lines = open(f"manuscripts/{folder}/manuscript.md", encoding="utf-8").read().split("\n")
    heads = [i for i, l in enumerate(lines) if l.startswith("## ")]
    out = []
    for n, i in enumerate(heads):
        j = heads[n + 1] if n + 1 < len(heads) else len(lines)
        q = len(HEB.findall("\n".join(lines[i:j])))
        out.append((i + 1, j, q))            # 1-based first line, last line (inclusive), Hebrew quote count
    return out

def main():
    rng = random.Random(SEED)
    ms = json.load(open("manuscripts.json", encoding="utf-8"))
    for name, results in STRATA.items():
        pool = sorted(x["folder"] for x in ms if x["result"] in results and x["k"] != 1)
        rng.shuffle(pool)
        picks = []
        for folder in pool:
            elig = [s for s in sections(folder) if s[2] >= MINQ]
            if not elig:
                continue
            s = rng.choice(elig)
            picks.append((folder, s))
            if len(picks) == 2:
                break
        for role, (folder, s) in zip(("DISCOVERY", "HELD OUT "), picks):
            print(f"{name[:1]} | {role} | {folder} | manuscript.md lines {s[0]}-{s[1]} | {s[2]} Hebrew quotations")
        print(f"    (stratum {name.strip()}; pool of {len(pool)})")

if __name__ == "__main__":
    main()
