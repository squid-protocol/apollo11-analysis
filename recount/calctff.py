"""Item 10: does Luminary099's CALCTFF block (def-A normalised lines, in order) appear contiguously and
unchanged in each program? Block A = CALCTFF label .. line before T(X) label (end of the routine's own code,
including its internal labels ENDTFF/NEGTFF/MAXTFF/TFFELL/TFFEL1). Block B = A plus T(X)/ENDT(X)/TCDANZIG."""
import agclib
PROGS = ["Luminary099", "Comanche055", "Colossus237", "Luminary069", "Luminary210", "Luminary116", "Luminary131",
         "Luminary178", "Comanche067", "Comanche072", "Colossus249", "Sundance306ish", "Artemis072", "Skylark048", "Comanche045"]
def block(prog, end_label, incl_end=False):
    L = [x for x in agclib.code_lines(prog) if x[0] == "TIME_OF_FREE_FALL.agc"]
    s = next(i for i, x in enumerate(L) if not x[2][0].isspace() and x[3].split()[0] == "CALCTFF")
    e = next(i for i, x in enumerate(L) if i > s and not x[2][0].isspace() and x[3].split()[0] == end_label)
    return [x[3] for x in L[s:e + (1 if incl_end else 0)]]
A = block("Luminary099", "T(X)"); B = block("Luminary099", "TCDANZIG", True)
print("block A lines", len(A), "block B lines", len(B))
def contains(seq, sub):
    n = len(sub)
    return any(seq[i:i + n] == sub for i in range(len(seq) - n + 1))
import difflib
for p in PROGS:
    allp = [x[3] for x in agclib.code_lines(p)]
    try: own = block(p, "T(X)")
    except StopIteration: own = None
    sm = difflib.SequenceMatcher(None, A, own or [], autojunk=False)
    print(f"{p:15s} A:{contains(allp, A)!s:5s} B:{contains(allp, B)!s:5s} own CALCTFF..T(X) length {len(own) if own else None}, LCS with L099 block {sum(b.size for b in sm.get_matching_blocks())}")
    if own and own != A:
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            if tag != "equal": print("     ", tag, A[i1:i2][:3], "->", own[j1:j2][:3])

print("-- variant: compare with ALL whitespace removed (transcription spacing like 'E-1 *' vs 'E-1*')")
ns = lambda L: [l.replace(" ", "") for l in L]
for p in PROGS:
    allp = ns([x[3] for x in agclib.code_lines(p)])
    print(f"{p:15s} A:{contains(allp, ns(A))!s:5s} B:{contains(allp, ns(B))!s:5s}")
