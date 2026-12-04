"""Validation only: compare my erasable addresses (erasable.py) and per-line word counts
against a yaYUL assembly of the same source (built from the checkout's yaYUL C source into build/)."""
import re, sys, io, contextlib
sys.setrecursionlimit(20000)
LST = sys.argv[1] if len(sys.argv) > 1 else "build/L099/listing.txt"
txt = open(LST, errors="replace").read()
sym = {}
st = txt[txt.index("Symbol Table"):]
for m in re.finditer(r"\d+,([EF]|[A-Z]):\s+(\S+)\s+(\S+)", st):
    kind, name, val = m.groups()
    if kind != "E": continue
    mm = re.fullmatch(r"E(\d),(\d{4})", val)
    if mm: a = int(mm.group(1)) * 256 + int(mm.group(2), 8) - 0o1400
    elif re.fullmatch(r"\d{1,4}", val): a = int(val, 8)
    else: continue
    sym[name] = a
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    sys.argv = ["erasable.py", "Luminary099"]
    g = {}
    exec(open("erasable.py").read(), g)
addr = g["addr"]
same = diff = missing = 0; bad = []
for k, (sp, a) in addr.items():
    if sp != "abs": continue
    if k not in sym: missing += 1; continue
    if sym[k] == a: same += 1
    else: diff += 1; bad.append((k, oct(a), oct(sym[k])))
print(f"erasable names: agree {same}, differ {diff}, not in yaYUL E-symbols {missing}")
print("differ sample:", bad[:20])
