"""Item 8: Luminary099 erasable words named by >=2 names used by code.
Own mini-assembler for ERASABLE_ASSIGNMENTS.agc: SETLOC (octal), ERASE [+n] allocation,
NAME EQUALS/= expr where expr = number (octal; 'D' suffix = decimal) or symbol [+/-n]."""
import re, collections, sys, agclib, parse
sys.setrecursionlimit(20000)
PROG = sys.argv[1] if len(sys.argv) > 1 else "Luminary099"
F = "ERASABLE_ASSIGNMENTS.agc"

def num(t):
    m = re.fullmatch(r"([+-]?)(\d+)(D?)", t)
    if not m: return None
    v = int(m.group(2), 10 if m.group(3) else 8)
    return -v if m.group(1) == "-" else v

defs = {}      # name -> ("abs", addr) | ("vac", off) | ("sym", sym, off)
alloc = {}     # name -> size (ERASE)
loc = 0
for fn, n, raw, s in agclib.code_lines(PROG):
    if fn != F: continue
    body = raw.split("#")[0]; toks = body.split()
    lab = None
    if not body[0].isspace(): lab, toks = toks[0], toks[1:]
    if not toks: continue
    op, arg = toks[0], toks[1:]
    if op == "SETLOC":
        loc = num(arg[0]); continue
    if op == "ERASE":
        size = 1 + (num(arg[0]) if arg else 0)
        if lab: defs[lab] = ("abs", loc); alloc[lab] = size
        loc += size; continue
    if op in ("EQUALS", "=") and lab:
        if not arg: defs[lab] = ("abs", loc); continue     # '=' with no operand = current location
        off = 0
        if len(arg) > 1 and num(arg[1]) is not None: off = num(arg[1])
        a0 = arg[0]
        m = re.fullmatch(r"(.+?)([+-]\d+D?)", a0)
        if num(a0) is not None:
            v = num(a0)
            defs[lab] = ("vac", v) if a0.endswith("D") else ("abs", v)
        else:
            defs[lab] = ("sym", a0, off)

def resolve(name, depth=0):
    d = defs.get(name)
    if d is None or depth > 5000: return None
    if d[0] in ("abs", "vac"): return d
    r = resolve(d[1], depth + 1)
    if r is None: return None
    return (r[0], r[1] + d[2])

addr = {}; unresolved = []
for k in defs:
    r = resolve(k)
    if r is None: unresolved.append((k, defs[k]))
    else: addr[k] = r

# code uses: operand tokens on def-A code lines outside the assignment files
EXCL_OPS = {"EQUALS", "=", "ERASE", "SETLOC", "BANK", "BLOCK", "EBANK=", "SBANK=", "COUNT", "COUNT*", "BNKSUM"}
users = collections.defaultdict(set)    # name -> set of files using it
users_rt = collections.defaultdict(set) # name -> set of enclosing code labels
R = parse.parse(PROG)
cur = None; curfile = None
for r in R:
    if r["file"] != curfile: cur = None; curfile = r["file"]
    if r["label"] and r["mode"] in ("basic", "interp"): cur = r["label"]
    if r["file"] == F: continue
    t = r["toks"]
    if not t or t[0] in EXCL_OPS: continue
    for tok in (t if r["mode"] == "operand" else t[1:]):
        nm = tok.split(",")[0] if re.search(r",[12]$", tok) else tok
        nm = nm.rstrip("*") if nm not in defs else nm
        if nm in addr:
            users[nm].add(r["file"]); users_rt[nm].add((r["file"], cur))

words = collections.defaultdict(set)
for k, (sp, a) in addr.items():
    if sp == "abs" and 0 <= a <= 0o3777: words[a].add(k)
used_words = {a: {k for k in ns if k in users} for a, ns in words.items()}
used_words = {a: ns for a, ns in used_words.items() if ns}

def report(lo):
    W = {a: ns for a, ns in used_words.items() if a >= lo}
    ge2 = {a: ns for a, ns in W.items() if len(ns) >= 2}
    def diff_files(ns):
        ns = list(ns)
        return any(users[x] != users[y] for i, x in enumerate(ns) for y in ns[i+1:])
    def diff_rt(ns):
        ns = list(ns)
        return any(users_rt[x] != users_rt[y] for i, x in enumerate(ns) for y in ns[i+1:])
    def disjoint(ns):
        ns = list(ns)
        return any(not (users[x] & users[y]) for i, x in enumerate(ns) for y in ns[i+1:])
    print(f"addresses >= {lo:o} (octal): words named by >=1 code-used name: {len(W)}")
    print(f"   (a) words with >=2 code-used names: {len(ge2)} ({100*len(ge2)/len(W):.1f}%)")
    b = sum(1 for ns in ge2.values() if diff_rt(ns))
    c = sum(1 for ns in ge2.values() if diff_files(ns))
    d = sum(1 for ns in ge2.values() if disjoint(ns))
    print(f"   (b) ... where two of those names are used by different routines (user-routine sets differ): {b} ({100*b/len(W):.1f}%)")
    print(f"   (c) ... where two names' user-file sets differ: {c} ({100*c/len(W):.1f}%)")
    print(f"   (d) ... where two names are used in disjoint sets of files: {d} ({100*d/len(W):.1f}%)")
    def disjoint_rt(ns):
        ns = list(ns)
        return any(not (users_rt[x] & users_rt[y]) for i, x in enumerate(ns) for y in ns[i+1:])
    e = sum(1 for ns in ge2.values() if disjoint_rt(ns))
    print(f"   (e) ... where two names are used in disjoint sets of routines (no routine uses both): {e} ({100*e/len(W):.1f}%)")
print(f"{PROG}: names defined {len(defs)}, resolved {len(addr)} (abs {sum(1 for v in addr.values() if v[0]=='abs')}, work-area-relative {sum(1 for v in addr.values() if v[0]=='vac')}), unresolved {len(unresolved)}")
print("   unresolved sample:", unresolved[:15])
print(f"   final allocation pointer {loc:o}; names used by code: {len(users)}")
report(0); report(0o61)
big = sorted(used_words.items(), key=lambda x: -len(x[1]))[:8]
for a, ns in big: print(f"   {a:04o}: {sorted(ns)}")
