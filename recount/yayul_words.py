"""Validation of item 7 word counts: assembled fixed-memory words per source line from the yaYUL listing,
joined to my line classification (parse.py)."""
import re, sys, collections, parse
prog, LST = sys.argv[1], sys.argv[2]
cur = None; w = collections.Counter()
for ln in open(LST, errors="replace"):
    m = re.match(r"^\d{6},(\d{6}): (.*)$", ln.rstrip("\n"))
    if not m: 
        m2 = re.search(r"resuming MAIN.agc", ln)
        if m2: cur = None
        continue
    n = int(m.group(1)); rest = m.group(2)
    inc = re.match(r"^\$(\S+\.agc)", rest.strip()) if cur is None else None
    if cur is None:
        mi = re.search(r"\$(\S+\.agc)", rest)
        if mi: cur = mi.group(1); continue
    if cur is None: continue
    mm = re.match(r"^\s*(?:(\d\d),)?(\d{4})\s+(\d{5})(?: (\d{5}))?\s", rest)
    if mm and mm.group(3):
        w[(cur, n)] += 2 if mm.group(4) else 1
R = parse.parse(prog)
tot = collections.Counter(); unmatched = 0
for r in R:
    k = (r["file"], r["line"])
    cls = "interp" if (r["mode"] == "interp" or r.get("owner") is not None) else ("basic" if r["mode"] == "basic" else "data/pseudo")
    tot[cls] += w.get(k, 0)
    if w.get(k, 0) != r["words"]: unmatched += 1
allw = sum(w.values())
print(prog, "listing words", allw, "matched to my lines", sum(tot.values()), dict(tot), "lines whose word count differs from mine", unmatched)
print(f"  interp share of all assembled words {100*tot['interp']/allw:.1f}%, of instruction words {100*tot['interp']/(tot['interp']+tot['basic']):.1f}%")
