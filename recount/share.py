"""Items 2,3,10-support: share of program A's def-A lines present in B.
Rule M (multiset): sum over distinct normalised lines of min(countA, countB) / |A|.
Rule S (in-order): LCS length of the two whole-program line sequences (MAIN.agc order),
  computed with GNU diff --minimal; matched = |A| - deleted lines.
Rule F (in-order, file-to-file): LCS per same-named file, summed."""
import sys, subprocess, tempfile, os, collections, agclib

def lcs(a, b):
    with tempfile.NamedTemporaryFile("w", delete=False) as fa, tempfile.NamedTemporaryFile("w", delete=False) as fb:
        fa.write("\n".join(a) + "\n"); fb.write("\n".join(b) + "\n")
    r = subprocess.run(["diff", "--minimal", fa.name, fb.name], capture_output=True, text=True)
    os.unlink(fa.name); os.unlink(fb.name)
    dels = sum(1 for l in r.stdout.splitlines() if l.startswith("< "))
    return len(a) - dels

def compare(pa, pb):
    A = agclib.code_lines(pa); B = agclib.code_lines(pb)
    a = [x[3] for x in A]; b = [x[3] for x in B]
    ca, cb = collections.Counter(a), collections.Counter(b)
    m = sum(min(ca[k], cb[k]) for k in ca)
    s = lcs(a, b)
    fa = collections.defaultdict(list); fb = collections.defaultdict(list)
    for x in A: fa[x[0]].append(x[3])
    for x in B: fb[x[0]].append(x[3])
    f = sum(lcs(fa[k], fb[k]) for k in fa if k in fb)
    n = len(a)
    print(f"{pa} vs {pb}: |A|={n} |B|={len(b)}  multiset {m} ({100*m/n:.1f}%)  in-order-whole {s} ({100*s/n:.1f}%)  in-order-file-to-file {f} ({100*f/n:.1f}%)")

pairs = [("Luminary099","Comanche055"),("Comanche055","Luminary099"),
         ("Comanche055","Colossus237"),("Luminary099","Luminary069"),("Luminary099","Luminary210")]
if __name__ == "__main__":
    for pa, pb in pairs: compare(pa, pb)
