"""Side-by-side call graphs of Comanche055 and Luminary099: raw (independent layouts) and aligned (one on the other)."""
import sys, json, sqlite3, glob
import numpy as np
from PIL import Image, ImageDraw, ImageFont
L = sys.argv[1]; OUT = sys.argv[2]
FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
EDGE_OWN = (240, 170, 120)
BG, EDGE, SHARED, UNIQUE, TEXT, SUB = (250, 250, 248), (200, 200, 205), (52, 101, 164), (230, 120, 30), (30, 30, 30), (110, 110, 110)

def load(prog):
    db = sqlite3.connect(f"file:{glob.glob(f'{L}/scan_{prog}/*master.db')[0]}?mode=ro", uri=True)
    ids, names = {}, []
    for i, n in db.execute('select id, func_name from function_data order by id'):
        ids[i] = len(names); names.append(n)
    edges = {(ids[s], ids[d]) for s, d in db.execute('select src_func_id, dst_func_id from fcall_data')
             if s in ids and d in ids and s != d}
    return names, np.array(sorted(edges)) if edges else np.zeros((0, 2), int)

def layout(n, E, seed, fixed=None, init=None, iters=400):
    """Fruchterman-Reingold in the unit square; `fixed` rows keep their `init` positions."""
    rng = np.random.default_rng(seed)
    P = rng.random((n, 2)) if init is None else init.copy()
    k = 0.6 / np.sqrt(n); t = 0.08
    mask = np.ones(n, bool) if fixed is None else ~fixed
    for _ in range(iters):
        d = P[:, None, :] - P[None, :, :]
        dist = np.sqrt((d ** 2).sum(-1)) + 1e-9
        disp = (d / dist[..., None] * (k * k / dist)[..., None]).sum(1)
        if len(E):
            de = P[E[:, 0]] - P[E[:, 1]]; le = np.sqrt((de ** 2).sum(-1)) + 1e-9
            f = de / le[:, None] * (le ** 2 / k)[:, None]
            np.add.at(disp, E[:, 0], -f); np.add.at(disp, E[:, 1], f)
        disp += (0.5 - P) * 0.08 * n * k  # gentle gravity keeps islands on the page
        ln = np.sqrt((disp ** 2).sum(-1)) + 1e-9
        P[mask] += (disp / ln[:, None] * np.minimum(ln, t)[:, None])[mask]
        t *= 0.992
    return P

def fit(P):
    """Scale to the unit square on the 1st-99th percentile box, so a stray island does not shrink the picture."""
    lo, hi = np.percentile(P, 1, 0), np.percentile(P, 99, 0)
    return np.clip((P - lo) / (hi - lo + 1e-9), -0.02, 1.02)

def place_on(names_b, E_b, partner, P_a, seed):
    """B's nodes on A's positions: matched ones take their partner's spot and stay; the rest settle around them."""
    n = len(names_b); fixed = np.zeros(n, bool); init = np.random.default_rng(seed).random((n, 2))
    for i, j in partner.items():
        init[i] = P_a[j]; fixed[i] = True
    nb = [[] for _ in range(n)]
    for s, d in E_b: nb[s].append(d); nb[d].append(s)
    for i in range(n):
        if not fixed[i]:
            m = [init[x] for x in nb[i] if fixed[x]]
            if m: init[i] = np.mean(m, 0) + np.random.default_rng(i).normal(0, 0.01, 2)
    return fit(layout(n, E_b, seed, fixed=fixed, init=init, iters=250))

def panel(img, x0, P, E, names, other_names, title, sub, other_edges=()):
    W = img.width // 2; d = ImageDraw.Draw(img); m = 70; S = W - 2 * m; y0 = 150
    xy = lambda p: (x0 + m + p[0] * S, y0 + p[1] * S)
    key = set(other_edges)
    for s, t in E:
        own = (names[s], names[t]) not in key
        d.line([xy(P[s]), xy(P[t])], fill=EDGE_OWN if own else EDGE, width=1)
    for i, p in enumerate(P):
        c = SHARED if names[i] in other_names else UNIQUE
        x, y = xy(p); d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=c)
    f1, f2 = ImageFont.truetype(FONT, 34), ImageFont.truetype(FONT, 22)
    d.text((x0 + m, 40), title, font=f1, fill=TEXT); d.text((x0 + m, 90), sub, font=f2, fill=SUB)

def figure(path, left, right, heading):
    W, H = 2400, 1460
    img = Image.new('RGB', (W, H), BG)
    panel(img, 0, *left[:6], other_edges=left[6]); panel(img, W // 2, *right[:6], other_edges=right[6])
    d = ImageDraw.Draw(img); f = ImageFont.truetype(FONT, 22)
    d.text((70, H - 110), heading, font=f, fill=SUB)
    d.line([W - 1180, H - 47, W - 1140, H - 47], fill=EDGE, width=3); d.text((W - 1130, H - 60), 'link in both', font=f, fill=SUB)
    d.line([W - 980, H - 47, W - 940, H - 47], fill=EDGE_OWN, width=3); d.text((W - 930, H - 60), 'link only here', font=f, fill=SUB)
    d.ellipse([W - 760, H - 54, W - 746, H - 40], fill=SHARED); d.text((W - 736, H - 60), 'routine in both programs', font=f, fill=SUB)
    d.ellipse([W - 430, H - 54, W - 416, H - 40], fill=UNIQUE); d.text((W - 406, H - 60), 'only in this program', font=f, fill=SUB)
    img.save(path); print('wrote', path)

C, EC = load('Comanche055'); Lm, EL = load('Luminary099')
sC, sL = set(C), set(Lm)
desc = lambda nm, E: f'{len(nm):,} routines, {len(E):,} call/jump links'
PC = fit(layout(len(C), EC, 7)); PL = fit(layout(len(Lm), EL, 11))
nE = lambda nm, E: {(nm[s], nm[t]) for s, t in E}
NC, NL = nE(C, EC), nE(Lm, EL)
figure(f'{OUT}/1_raw.png', (PC, EC, C, sL, 'Comanche055 (command module)', 'raw layout, ' + desc(C, EC), NL),
       (PL, EL, Lm, sC, 'Luminary099 (lunar module)', 'raw layout, ' + desc(Lm, EL), NC),
       'Each program laid out on its own (seeded force layout); nothing ties the two pictures together.')

def partner_map(mode, a, b, names_a, names_b):
    ia = {n: i for i, n in enumerate(names_a)}
    if mode == 'name':
        return {j: ia[n] for j, n in enumerate(names_b) if n in ia}
    pairs = json.load(open(f'{L}/sfs_{a}_to_{b}.json'))['pairs']
    ib = {n: i for i, n in enumerate(names_b)}
    return {ib[p['b']]: ia[p['a']] for p in pairs if p['a'] in ia and p['b'] in ib}

for mode in ('sfs', 'name'):
    how = 'matched by structure only (sfs, name-blind)' if mode == 'sfs' else 'matched by routine name'
    pm = partner_map(mode, 'Comanche055', 'Luminary099', C, Lm)
    PLa = place_on(Lm, EL, pm, PC, 11)
    figure(f'{OUT}/2_luminary_on_comanche_{mode}.png',
           (PC, EC, C, sL, 'Comanche055 (command module)', 'reference layout', NL),
           (PLa, EL, Lm, sC, 'Luminary099 on Comanche\'s layout', f'{len(pm):,} of {len(Lm):,} routines {how}', NC),
           f'Luminary\'s matched routines sit where their Comanche partners sit; unmatched ones settle around their neighbours.')
    pm = partner_map(mode, 'Luminary099', 'Comanche055', Lm, C)
    PCa = place_on(C, EC, pm, PL, 7)
    figure(f'{OUT}/3_comanche_on_luminary_{mode}.png',
           (PCa, EC, C, sL, 'Comanche055 on Luminary\'s layout', f'{len(pm):,} of {len(C):,} routines {how}', NL),
           (PL, EL, Lm, sC, 'Luminary099 (lunar module)', 'reference layout', NC),
           f'Comanche\'s matched routines sit where their Luminary partners sit; unmatched ones settle around their neighbours.')
