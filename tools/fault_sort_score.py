#!/usr/bin/env python3
"""Score the registered fault sort (research/fault-sort/REGISTRATION.md).
Usage: python3 -I tools/fault_sort_score.py research/fault-sort
Reads reader-A.json and reader-B.json (each a list of {row, category, hw, confidence, reason}); writes score.json."""
import json, sys
from collections import Counter
from pathlib import Path

D = Path(sys.argv[1]); CATS = 'LAMRD'; NONCODING = {18, 19}


def load(n):
    rows = {r['row']: r for r in json.loads((D / f'reader-{n}.json').read_text())}
    assert sorted(rows) == list(range(1, 26)), f'reader {n}: rows must be 1-25'
    for r in rows.values():
        assert r['category'] in CATS and r['hw'] in ('Y', 'N'), r
    return rows


def summary(rows, keep):
    c = Counter(rows[k]['category'] for k in keep)
    return dict(n=len(keep), by_category={x: c[x] for x in CATS}, L=c['L'], L_A=c['L'] + c['A'],
                L_A_M=c['L'] + c['A'] + c['M'], hw=sum(rows[k]['hw'] == 'Y' for k in keep))


def kappa(a, b, keep):
    n = len(keep); po = sum(a[k]['category'] == b[k]['category'] for k in keep) / n
    ca, cb = Counter(a[k]['category'] for k in keep), Counter(b[k]['category'] for k in keep)
    pe = sum(ca[x] * cb[x] for x in CATS) / n / n
    return dict(agreement=round(po, 3), kappa=round((po - pe) / (1 - pe), 3) if pe < 1 else None)


a, b = load('A'), load('B'); out = {}
for name, keep in (('all25', list(range(1, 26))), ('coding23', [k for k in range(1, 26) if k not in NONCODING])):
    agreed = [k for k in keep if a[k]['category'] == b[k]['category']]
    ag = Counter(a[k]['category'] for k in agreed)
    out[name] = dict(A=summary(a, keep), B=summary(b, keep), **kappa(a, b, keep),
                     agreed=dict(n=len(agreed), by_category={x: ag[x] for x in CATS}, L=ag['L'], L_A=ag['L'] + ag['A'],
                                 L_A_M=ag['L'] + ag['A'] + ag['M']),
                     hw_both=sum(a[k]['hw'] == b[k]['hw'] == 'Y' for k in keep),
                     disagreements=[dict(row=k, A=a[k]['category'], B=b[k]['category']) for k in keep if k not in agreed])
(D / 'score.json').write_text(json.dumps(out, indent=1))
print(json.dumps(out, indent=1))
