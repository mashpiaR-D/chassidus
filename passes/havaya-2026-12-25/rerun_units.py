"""Step 2 of the rerun draw: one line per downloaded file, and the unit around it. See RERUN-RULE.md.
Usage: rerun_units.py BOOKS_DIR UNITS_DIR   (prints the boundaries only; unit text is written outside the repo)
"""
import os, random, re, sys

SEED, LO, HI = 20261226, 1500, 12000
MARK = re.compile(r"^(#{1,6} .+|\[(?! ?scan p\.).*\]\s*|[\[\(][\u05d0-\u05ea]{1,3}[\]\)] .*)$")

def unit(L, key):
    start = 0
    for i, l in enumerate(L[:12]):                       # skip the short English header of the .txt files
        if re.search(r"[A-Za-z]{4}", l) and not l.startswith("#"): start = i + 1
    body = [i for i in range(start, len(L)) if L[i].strip() and not L[i].startswith("#")
            and not re.match(r"^\[.*\]\s*$", L[i])]
    d = random.Random(f"{SEED}:{key}").choice(body)
    marks = [i for i in range(start, len(L)) if MARK.match(L[i])]
    prev = max([m for m in marks if m <= d], default=None)
    nxt = min([m for m in marks if m > d], default=len(L))
    size = lambda a, b: sum(len(L[i]) for i in range(a, b))
    note = "complete section"
    if prev is None or not marks:
        a, b, note = d, min(len(L), d + 40), "no marker: drawn line and the 39 after it"
    else:
        a, b = prev, nxt
        while size(a, b) < LO and b < len(L):            # too short: add following sections
            b = min([m for m in marks if m > b], default=len(L)); note = "short sections joined"
    if size(a, b) > HI:                                  # too long: window of whole lines
        sec = (a, b); a = d; b = d
        while b < sec[1] and size(a, b + 1) <= HI: b += 1
        while a > sec[0] and size(a - 1, b) <= HI and b >= sec[1]: a -= 1
        if b == a: b = a + 1
        note = f"window inside a longer section (section lines {sec[0]+1}-{sec[1]})"
    head = L[prev].strip()[:60] if prev is not None else "-"
    return d, a, b, size(a, b), note, head

books, out = sys.argv[1], sys.argv[2]
for f in sorted(os.listdir(books)):
    key = f.split("__")[0]
    L = open(os.path.join(books, f), encoding="utf-8").read().split("\n")
    d, a, b, n, note, head = unit(L, key)
    with open(os.path.join(out, key + ".txt"), "w", encoding="utf-8") as o:
        o.write("".join(f"{i+1}\t{L[i]}\n" for i in range(a, b) if L[i].strip()))
    print(f"{key}\t{f.split('__')[1].rsplit('.',1)[0]}\tdrawn line {d+1}\tunit lines {a+1}-{b}\t{n} chars\t{note}\tunder: {head}")
