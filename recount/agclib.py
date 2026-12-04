"""Independent recount helpers: read an AGC program, def-A code lines."""
import os, re
import os
# Virtual AGC checkout at b2608ca. Override with VIRTUALAGC=/path/to/virtualagc.
BASE = os.environ.get("VIRTUALAGC", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "apollo12", "virtualagc"))
EXCL = {"HeaderTemplate.agc", "MAIN.agc", "CONTRACT_AND_APPROVALS.agc"}

def files(prog):
    d = os.path.join(BASE, prog)
    allf = sorted(f for f in os.listdir(d) if f.endswith(".agc") and f not in EXCL)
    order = []
    for ln in open(os.path.join(d, "MAIN.agc"), errors="replace"):
        m = re.match(r"\s*\$(\S+\.agc)", ln)
        if m and m.group(1) in allf and m.group(1) not in order:
            order.append(m.group(1))
    extra = [f for f in allf if f not in order]
    return order + extra, extra

def raw_lines(prog, fn):
    return open(os.path.join(BASE, prog, fn), errors="replace").read().splitlines()

def norm(line):
    i = line.find("#")
    if i >= 0:
        line = line[:i]
    return " ".join(line.split())

def code_lines(prog):
    """list of (file, lineno, raw, normalised) for def-A code lines, MAIN order"""
    out = []
    fl, _ = files(prog)
    for fn in fl:
        for n, l in enumerate(raw_lines(prog, fn), 1):
            s = norm(l)
            if s:
                out.append((fn, n, l, s))
    return out
