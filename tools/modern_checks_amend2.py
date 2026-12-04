#!/usr/bin/env python3
"""Amendment 2 recount for the modern-checks study (research/modern-checks/AMENDMENT-2.md).

Reads the registered run's flag files (unchanged) and the source, and recounts under four readings raised in review:
  C2a+FIX  a KILLTASK target is also "scheduled" when it is the label right after `TC FIXDELAY` + its delay word, or
           right after `TC VARDELAY` (both make the running task wait and resume at that label).
  C3-own   a pair counts only when no file writes both names (the writer-file sets are disjoint).
  C3-der   additionally drop pairs where one name is defined from the other through an EQUALS/= chain
           (e.g. TRAPEDQ = TRAPEDP +1): same storage by construction, not two owners.
  clusters connected groups of names linked by the remaining C3 pairs: one engineer decision per group, at most.
Usage: python3 -I tools/modern_checks_amend2.py VIRTUALAGC_DIR research/modern-checks
Writes research/modern-checks/amend2.json.
"""
import json, re, sys
from collections import defaultdict
from pathlib import Path

SRC, OUT = Path(sys.argv[1]), Path(sys.argv[2])


def code(line):
    return line.split('#', 1)[0].split()


def fixdelay_targets(prog):
    got = set()
    for f in (SRC / prog).glob('*.agc'):
        rows = [code(l) for l in f.read_text(errors='replace').split('\n') if not l.startswith('##')]
        rows = [r for r in rows if r]
        for i, r in enumerate(rows):
            if 'FIXDELAY' in r or 'VARDELAY' in r:
                if r[-1] not in ('FIXDELAY', 'VARDELAY') or r[-2:-1] not in (['TC'], ['TCF']):
                    continue
                j = i + (2 if r[-1] == 'FIXDELAY' else 1)
                if j < len(rows):
                    lab = rows[j][0]
                    got.add(lab)
    return got


def aliases(prog):
    """name -> base name for `A EQUALS B [+-n]` / `A = B [+-n]` in ERASABLE_ASSIGNMENTS."""
    base = {}
    for l in (SRC / prog / 'ERASABLE_ASSIGNMENTS.agc').read_text(errors='replace').split('\n'):
        if l.startswith('##') or not l or l[0] in ' \t#':
            continue
        t = code(l)
        if len(t) >= 3 and t[1] in ('EQUALS', '=') and re.match(r'^[A-Za-z/+\-][^\s]*$', t[2]) and not re.match(r'^\d', t[2]):
            base[t[0]] = t[2]
    return base


def derived(a, b, base):
    def chain(x):
        seen = []
        while x in base and x not in seen:
            seen.append(x)
            x = base[x]
        return seen + [x]
    return b in chain(a) or a in chain(b)


def run(prog):
    flags = json.loads((OUT / f'flags-{prog}.json').read_text())['flags']
    fx = fixdelay_targets(prog)
    c2a = [x for x in flags if x['check'] == 'C2a']
    c2a_left = [x for x in c2a if x['names'][-1] not in fx]
    c3 = [x for x in flags if x['check'] == 'C3']
    own = [x for x in c3 if not ({f for f, _ in x['writes'][x['names'][0]]} & {f for f, _ in x['writes'][x['names'][1]]})]
    base = aliases(prog)
    der = [x for x in own if not derived(x['names'][0], x['names'][1], base)]
    parent = {}
    def find(k):
        parent.setdefault(k, k)
        while parent[k] != k:
            parent[k] = parent[parent[k]]; k = parent[k]
        return k
    for x in der:
        a, b = (find(n) for n in x['names'])
        if a != b: parent[a] = b
    groups = defaultdict(set)
    for x in der:
        for n in x['names']: groups[find(n)].add(n)
    sizes = sorted((len(g) for g in groups.values()), reverse=True)
    key_hits = sorted({r for x in der for r in x.get('caught_rows', [])})
    c1 = sum(x['check'] == 'C1' for x in flags); c2b = sum(x['check'] == 'C2b' for x in flags)
    return dict(C1=c1, C2a_registered=len(c2a), C2a_fixdelay=len(c2a_left), C2a_left=[x['names'] for x in c2a_left],
                C2b=c2b, C3_registered=len(c3), C3_disjoint_owners=len(own), C3_no_derived=len(der),
                C3_clusters=len(groups), C3_cluster_sizes_top=sizes[:8], C3_key_rows_still_hit=key_hits,
                vec1_vmoon_kept=any(set(x['names']) == {'VEC1', 'VMOON'} for x in der),
                total_registered=len(flags), total_items_after=c1 + len(c2a_left) + c2b + len(groups))


res = {p: run(p) for p in ('Luminary099', 'Luminary116')}
(OUT / 'amend2.json').write_text(json.dumps(res, indent=1))
print(json.dumps(res, indent=1))
