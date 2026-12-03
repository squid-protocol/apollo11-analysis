#!/usr/bin/env python3
"""Name-blind routine pairs between two scanned AGC programs, with sfs (structural fingerprint scanner).

Same algorithm as sfs main's lattice.seed_and_extend_with_lattice (Layer 1: fused Gromov-Wasserstein seeds,
then 3 hops of neighbour extension), but it also returns the matched pairs, each with its tier
(0 = seed, 1-3 = the hop that added it). sfs main returns only summary numbers; tools/sfs_match.py needs a local
sfs edit (include_matches) that is not in any sfs commit. This script reproduces that edit's pairs exactly
(checked on Comanche055 -> Luminary099: same 1,169 pairs, same tiers) without the 'sufficient' flag.

Needs SFS_SRC (sfs src/ directory) and numpy/scipy. Usage:
  python3 tools/sfs_pairs.py <repo dir> <progA> <progB> <out.json>     (reads scan_<prog>/ in the repo dir)
"""
import json, os, sys, time
from collections import defaultdict
from pathlib import Path

import numpy as np
from scipy.spatial.distance import cdist

sys.path.insert(0, os.environ['SFS_SRC'])
from structural_fingerprint import blind as BL  # noqa: E402
from structural_fingerprint import lattice as LT  # noqa: E402
from structural_fingerprint.reference import load_reference  # noqa: E402
from structural_fingerprint.scan_io import load_scan, resolve_scans  # noqa: E402


ALIGN = os.environ.get('SFS_ALIGN') == '1'


def pairs_with_tiers(sa, sb, ref, *, min_loc=3, alpha=0.5, eps=0.05, outer=40, hops=3, seed_frac=0.15):
    bp = BL.BlindParams()
    A = LT._prep_repo(sa, ref, bp, min_loc)
    B = LT._prep_repo(sb, ref, bp, min_loc)
    if ALIGN:   # index raw features over the min_loc-filtered rows, as the function table is
        for sc, R in ((sa, A), (sb, B)):
            ft = LT.build(sc, ref, min_loc=min_loc, keyword_mode='composition').functions
            rows = BL.blind_view(ft).rows
            comp_all = LT.F.raw_features(ref, sc.loc, sc.complexity, sc.args, sc.keyword_density, sc.signals,
                                         keyword_mode='composition')
            R['comp'] = comp_all[sc.loc >= min_loc][rows]
            R['cnorm'] = R['comp'] / np.maximum(np.linalg.norm(R['comp'], axis=1, keepdims=True), 1e-9)
    cost = cdist(A['xd'], B['xd'], metric='euclidean')
    cost /= float(np.median(cost)) + 1e-12
    T = BL.fused_gw(cost, A['hm'], B['hm'], alpha=alpha, eps=eps, outer=outer)
    best_r, best_q = np.argmax(T, axis=1), np.argmax(T, axis=0)
    seeds = [(qi, int(best_r[qi]), float(T[qi, best_r[qi]])) for qi in range(A['n']) if best_q[best_r[qi]] == qi]
    seeds.sort(key=lambda x: -x[2])
    k_seed = max(3, min(len(seeds), int(round(seed_frac * len(seeds)))))
    top = seeds[:k_seed]
    delta = np.median(A['comp'][[s[0] for s in top]] - B['comp'][[s[1] for s in top]], axis=0)
    matched = {qi: ri for qi, ri, _ in top}
    tier = {qi: 0 for qi in matched}
    used_b = set(matched.values())
    b_shift = B['comp'] + delta
    b_snorm = b_shift / np.maximum(np.linalg.norm(b_shift, axis=1, keepdims=True), 1e-9)
    for h in range(1, hops + 1):
        cand = []
        for qi in range(A['n']):
            if qi in matched:
                continue
            qn = [u for u in A['nbrs'][qi] if u in matched]
            if not qn:
                continue
            cnt = defaultdict(int)
            for u in qn:
                for rc in B['nbrs'][matched[u]]:
                    if rc not in used_b:
                        cnt[rc] += 1
            for rc, c in cnt.items():
                cand.append((float(np.dot(A['cnorm'][qi], b_snorm[rc])) + 0.1 * c, qi, rc))
        cand.sort(key=lambda x: -x[0])
        for _, qi, rc in cand:
            if qi in matched or rc in used_b:
                continue
            matched[qi] = rc
            used_b.add(rc)
            tier[qi] = h
    for sc, R in ((sa, A), (sb, B)):   # the function-table rows _prep_repo kept, recomputed the same way
        ft = LT.build(sc, ref, min_loc=min_loc, keyword_mode='composition').functions
        rows = BL.blind_view(ft).rows
        R['names'], R['paths'] = ft.name[rows], ft.path[rows]
    return A, B, matched, tier, len(top)


def main():
    L, a, b, out = Path(sys.argv[1]), sys.argv[2], sys.argv[3], sys.argv[4]
    ref = load_reference('portable')
    sa = load_scan(resolve_scans([L / f'scan_{a}'])[0], ref.signal_columns, name=a)
    sb = load_scan(resolve_scans([L / f'scan_{b}'])[0], ref.signal_columns, name=b)
    t = time.time()
    A, B, matched, tier, n_seed = pairs_with_tiers(sa, sb, ref)
    pairs = [{'a': str(A['names'][q]), 'b': str(B['names'][r]), 'tier': tier[q],
              'fa': str(A['paths'][q]), 'fb': str(B['paths'][r])} for q, r in matched.items()]
    names_b = set(sb.func_name)
    keyed = [p for p in pairs if p['a'] in names_b]
    s = {'a': a, 'b': b, 'n_a': A['n'], 'n_b': B['n'], 'matched': len(pairs),
         'coverage': len(pairs) / max(1, min(A['n'], B['n'])), 'seeds': n_seed, 'keyed': len(keyed),
         'right_by_name': sum(p['a'] == p['b'] for p in keyed),
         'shared_names_total': len(set(sa.func_name) & names_b), 'secs': round(time.time() - t, 1)}
    json.dump({'summary': s, 'pairs': pairs}, open(out, 'w'), indent=1)
    print(json.dumps(s))


if __name__ == '__main__':
    main()
