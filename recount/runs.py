"""In-order LCS (GNU diff --minimal, whole program in MAIN order), counting only matched
lines in contiguous common runs of >= K lines (contiguous in both programs)."""
import subprocess, tempfile, os, agclib
def runs(pa, pb, Ks=(1,3,5,10)):
    a = [x[3] for x in agclib.code_lines(pa)]; b = [x[3] for x in agclib.code_lines(pb)]
    with tempfile.NamedTemporaryFile("w", delete=False) as fa, tempfile.NamedTemporaryFile("w", delete=False) as fb:
        fa.write("\n".join(a)+"\n"); fb.write("\n".join(b)+"\n")
    r = subprocess.run(["diff","--minimal","--unchanged-line-format==\n","--old-line-format=<\n","--new-line-format=>\n",fa.name,fb.name],capture_output=True,text=True)
    os.unlink(fa.name); os.unlink(fb.name)
    rl=[]; cur=0
    for c in r.stdout.split("\n"):
        if c=="=": cur+=1
        else:
            if cur: rl.append(cur)
            cur=0
    if cur: rl.append(cur)
    n=len(a)
    print(pa,"vs",pb," ".join(f"K>={k}: {sum(x for x in rl if x>=k)} ({100*sum(x for x in rl if x>=k)/n:.1f}%)" for k in Ks))
for pa,pb in [("Luminary099","Comanche055"),("Comanche055","Luminary099"),("Comanche055","Colossus237"),("Luminary099","Luminary069"),("Luminary099","Luminary210")]:
    runs(pa,pb)
