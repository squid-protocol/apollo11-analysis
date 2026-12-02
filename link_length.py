"""Do matched routines' links stay short on the partner's layout? Real pinning vs randomly pinned (shuffled partners).
For each link (s,t) in program B whose ends both have a partner in A, its length = distance between the partners'
positions in A's layout (the same seeded layouts as the figures). Null: shuffle which A position each matched B
routine gets (same set of positions), 1000 draws. Also: A's own link lengths, for scale."""
import sys, json
import numpy as np
sys.argv = [sys.argv[0], sys.argv[1]]
from agc_graphs import load, layout, fit, L
C, EC = load('Comanche055'); Lm, EL = load('Luminary099')
PC = fit(layout(len(C), EC, 7)); PL = fit(layout(len(Lm), EL, 11))
def partners(mode, a, b, na, nb):
    ia = {n: i for i, n in enumerate(na)}
    if mode == 'name': return {j: ia[n] for j, n in enumerate(nb) if n in ia}
    ib = {n: i for i, n in enumerate(nb)}
    return {ib[p['b']]: ia[p['a']] for p in json.load(open(f'{L}/sfs_{a}_to_{b}.json'))['pairs'] if p['a'] in ia and p['b'] in ib}
rng = np.random.default_rng(9972); out = {}
for mode in ('sfs', 'name'):
    for (a, b, na, nb, EA, EB, PA) in (('Comanche055', 'Luminary099', C, Lm, EC, EL, PC), ('Luminary099', 'Comanche055', Lm, C, EL, EC, PL)):
        pm = partners(mode, a, b, na, nb)
        keys = np.array(sorted(pm)); pos = PA[np.array([pm[k] for k in keys])]
        idx = {k: i for i, k in enumerate(keys)}
        E = np.array([(idx[s], idx[t]) for s, t in EB if s in idx and t in idx])
        real = np.linalg.norm(pos[E[:, 0]] - pos[E[:, 1]], axis=1)
        null = []
        for _ in range(1000):
            q = pos[rng.permutation(len(pos))]
            null.append(np.linalg.norm(q[E[:, 0]] - q[E[:, 1]], axis=1).mean())
        null = np.array(null); own = np.linalg.norm(PA[EA[:, 0]] - PA[EA[:, 1]], axis=1).mean()
        key = f'{b} on {a} layout ({mode})'
        out[key] = dict(matched=len(keys), links_both_ends_matched=len(E), mean_real=round(float(real.mean()), 4),
                        median_real=round(float(np.median(real)), 4), mean_shuffled=round(float(null.mean()), 4),
                        shuffled_min=round(float(null.min()), 4), ratio=round(float(real.mean() / null.mean()), 3),
                        p_shuffle_le_real=float((null <= real.mean()).mean()), reference_own_links_mean=round(float(own), 4),
                        z=round(float((null.mean() - real.mean()) / null.std()), 1))
        print(key, out[key])
json.dump(out, open(f'{L}/link_length_vs_random.json', 'w'), indent=1)
