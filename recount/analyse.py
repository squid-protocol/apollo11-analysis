"""Items 4,5,6,7,9,11 from my own parse (parse.py / ops.py)."""
import collections, json, sys, parse

def program(prog):
    R = parse.parse(prog)
    code_modes = ("basic", "interp")
    # R1: every label on a code line (basic or interpretive instruction), or label-only line followed by code
    r1 = []
    for i, r in enumerate(R):
        if r["label"] and (r["mode"] in code_modes or (r["mode"] == "labelonly" and i + 1 < len(R) and R[i+1]["mode"] in code_modes and R[i+1]["file"] == r["file"])):
            r1.append(i)
    R1 = set(R[i]["label"] for i in r1)
    # transfers with enclosing R1 label
    cur = None; curfile = None
    xf = []
    for i, r in enumerate(R):
        if r["file"] != curfile: cur = None; curfile = r["file"]
        if i in set_r1(r1): cur = r["label"]
        for kind, form, tgt in r.get("xfer", []):
            xf.append((i, cur, kind, form, tgt))
    # R2: R1 labels that are targets of call-type links (call or sched)
    R2 = set(t for (_, _, k, _, t) in xf if k in ("call", "sched") and t in R1)
    return R, r1, R1, R2, xf

_cache = {}
def set_r1(r1):
    k = id(r1)
    if k not in _cache: _cache[k] = set(r1)
    return _cache[k]

def edges(R, r1, xf, routines):
    """edge = (enclosing routine, target routine); enclosing = nearest preceding label in `routines` in the same file"""
    enc = {}; cur = None; curfile = None
    for i in r1:
        pass
    labels_at = {i: R[i]["label"] for i in r1}
    out = set(); per_form = collections.Counter()
    curfile = None; cur = None
    xi = collections.defaultdict(list)
    for (i, _, k, f, t) in xf: xi[i].append((k, f, t))
    for i, r in enumerate(R):
        if r["file"] != curfile: cur = None; curfile = r["file"]
        if i in labels_at and labels_at[i] in routines: cur = labels_at[i]
        for k, f, t in xi.get(i, []):
            if t in routines and cur is not None:
                out.add((cur, t, k)); per_form[k] += 1
    return out

def main():
    L = program("Luminary099"); C = program("Comanche055")
    res = {}
    for name, (R, r1, R1, R2, xf) in (("Luminary099", L), ("Comanche055", C)):
        res[name] = dict(R1=len(R1), R1_label_lines=len(r1), R2=len(R2), xfers=len(xf),
                         xfer_kinds=dict(collections.Counter(k for (_, _, k, _, _) in xf)))
    s1 = L[2] & C[2]; s2 = L[3] & C[3]
    res["shared_R1"] = len(s1); res["shared_R2"] = len(s2)
    for tag, rs, sh in (("R1", (L[2], C[2]), s1), ("R2", (L[3], C[3]), s2)):
        for kinds_tag, kinds in (("call+jump", ("call", "jump")), ("call+jump+sched", ("call", "jump", "sched")), ("call-only", ("call",))):
            eL = set((a, b) for (a, b, k) in edges(L[0], L[1], L[4], rs[0]) if k in kinds and a in sh and b in sh and a != b)
            eC = set((a, b) for (a, b, k) in edges(C[0], C[1], C[4], rs[1]) if k in kinds and a in sh and b in sh and a != b)
            res[f"links_{tag}_{kinds_tag}"] = dict(LM=len(eL), CM=len(eC), identical=len(eL & eC), union=len(eL | eC))
    json.dump(res, sys.stdout, indent=1)

if __name__ == "__main__":
    main()
