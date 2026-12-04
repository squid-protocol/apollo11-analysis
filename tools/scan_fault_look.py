#!/usr/bin/env python3
"""EXPLORATORY (not a registered study): do GitGalaxy per-routine / per-file signals
from a scan of Luminary 099 point at the 25 known flown faults?

Usage (from sym-main):
  python3 -I tools/scan_fault_look.py SCAN_DB KEY_JSON FAULTSORT_JSON SRC_DIR OUT_JSON

Reads the scan DB read-only. Every number in research/gitgalaxy-scan-look/NOTES.md
comes from OUT_JSON or this script's stdout.

Methods
- Fault -> routine: a fault range maps to every routine (same file) whose span
  start_line .. start_line+loc-1 overlaps the range.
- AUC: Mann-Whitney AUC (midranks for ties) of fault routines vs all other routines.
  0.5 = no signal; >0.5 = fault routines score higher.
- p_perm: two-sided permutation p, 10,000 random relabellings, seed 1969.
- Size control (three ways):
  resid: AUC of the residual of rank(signal) regressed on rank(loc), plain permutation.
         Only for dense signals (nonzero in >= 50% of units): for a mostly-zero count
         the residual just re-encodes -loc on the zero mass and gives spurious AUC < 0.5.
         Near-constant signals (one value in >= 95% of units) are skipped for the same reason.
  strat: loc-quintile stratified AUC (pooled within-bin U / pooled pairs), labels
         permuted within bins.
  linew: line-weighted null. Faults landing uniformly per source line hit a routine
         with probability proportional to its loc; draw the same number of
         routines that way 10,000 times and ask whether the raw AUC is unusual.
- Multiple testing: Bonferroni and Holm (alpha 0.05) over the signals tested in each
  family.
"""
import json, re, sqlite3, sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
from scipy.stats import rankdata, kruskal, mannwhitneyu

SEED = 1969; NPERM = 10_000; ALPHA = 0.05
db, key_p, sort_p, src_dir, out_p = sys.argv[1:6]
con = sqlite3.connect(f'file:{db}?mode=ro', uri=True)
con.row_factory = sqlite3.Row


def q(sql, *a):
    return [dict(r) for r in con.execute(sql, a)]


files = {r['id']: r for r in q('select * from file_data')}
base = {i: Path(f['file_path']).name for i, f in files.items()}
funcs = q('select * from function_data order by file_id, start_line')
N = len(funcs)
idx_of = {f['id']: i for i, f in enumerate(funcs)}

# ---------------- 1. fault ranges -> routines ----------------
key = json.load(open(key_p))['rows']
sort_rows = {r['row']: r for r in json.load(open(sort_p))['all25']['rows']}


def majority(r):
    c = Counter([r['A'], r['B'], r['C']]).most_common(1)[0]
    return c[0]


by_file = defaultdict(list)
for i, f in enumerate(funcs):
    by_file[base[f['file_id']]].append(i)

fault_map, unmapped = [], []
fault_of = defaultdict(set)  # routine index -> fault rows
for r in key:
    hits = set()
    for g in r['ranges']:
        h = [i for i in by_file.get(g['file'], [])
             if funcs[i]['start_line'] <= g['end'] and funcs[i]['start_line'] + funcs[i]['loc'] - 1 >= g['start']]
        if not h:
            why = ('file has no routines' if g['file'] not in by_file else 'range lies between routines')
            unmapped.append(dict(row=r['row'], id=r['id'], **g, why=why))
        hits |= set(h)
    for i in hits:
        fault_of[i].add(r['row'])
    fault_map.append(dict(row=r['row'], id=r['id'], coding_fault=r['coding_fault'],
                          category=majority(sort_rows[r['row']]),
                          routines=[f"{base[funcs[i]['file_id']]}:{funcs[i]['func_name']}" for i in sorted(hits)],
                          routine_idx=sorted(hits)))
y_all = np.zeros(N, bool); y_all[list(fault_of)] = True
coding_rows = {r['row'] for r in key if r['coding_fault']}
y_cod = np.zeros(N, bool)
y_cod[[i for i, rs in fault_of.items() if rs & coding_rows]] = True

# ---------------- signals ----------------
SKIP = {'id', 'file_id', 'parent_class_id', 'start_line'}
sig_names = []
for c in funcs[0]:
    if c in SKIP:
        continue
    vals = [f[c] for f in funcs]
    if all(v is None or isinstance(v, (int, float)) for v in vals):
        v = np.array([np.nan if x is None else float(x) for x in vals])
        if np.isnan(v).any():
            v = np.nan_to_num(v, nan=0.0)
        if len(np.unique(v)) >= 2:
            sig_names.append(c)
const_sigs = [c for c in funcs[0] if c not in SKIP and c not in sig_names and
              all(f[c] is None or isinstance(f[c], (int, float)) for f in funcs)]
X = np.array([[float(f[c] or 0) for c in sig_names] for f in funcs]).T  # S x N
R = np.vstack([rankdata(x) for x in X])
loc = X[sig_names.index('loc')]
rloc = rankdata(loc)


def auc_from_ranks(rk, y):
    n1 = y.sum(); n0 = len(y) - n1
    return (rk[y].sum() - n1 * (n1 + 1) / 2) / (n1 * n0)


rng = np.random.default_rng(SEED)


def perm_matrix(n, k, nperm, rng):
    M = np.zeros((nperm, n), np.float32)
    for p in range(nperm):
        M[p, rng.choice(n, k, replace=False)] = 1
    return M


def holm(ps):
    order = np.argsort(ps); m = len(ps); passed = np.zeros(m, bool)
    for j, o in enumerate(order):
        if ps[o] <= ALPHA / (m - j):
            passed[o] = True
        else:
            break
    return passed


def residual_ranks(R, rloc):
    A = np.vstack([np.ones_like(rloc), rloc]).T
    out = []
    for rk in R:
        beta, *_ = np.linalg.lstsq(A, rk, rcond=None)
        out.append(rankdata(rk - A @ beta))
    return np.vstack(out)


def strat_bins(loc, nb=5):
    edges = np.quantile(loc, np.linspace(0, 1, nb + 1))
    b = np.clip(np.searchsorted(edges, loc, side='right') - 1, 0, nb - 1)
    return b


def run_family(X, R, y, rloc, loc, label, rng, names):
    n = len(y); k = int(y.sum()); n0 = n - k
    out = {}
    # raw
    M = perm_matrix(n, k, NPERM, rng)
    obs = np.array([auc_from_ranks(rk, y) for rk in R])
    null = (R.astype(np.float32) @ M.T - k * (k + 1) / 2) / (k * n0)  # S x NPERM
    p_raw = ((np.abs(null - 0.5) >= np.abs(obs[:, None] - 0.5) - 1e-12).sum(1) + 1) / (NPERM + 1)
    # resid (dense signals only)
    modal = np.array([np.unique(x, return_counts=True)[1].max() / len(x) for x in X])
    dense = ((X != 0).mean(1) >= 0.5) & (modal < 0.95)
    RR = residual_ranks(R, rloc)
    obs_r = np.array([auc_from_ranks(rk, y) for rk in RR])
    null_r = (RR.astype(np.float32) @ M.T - k * (k + 1) / 2) / (k * n0)
    p_res = ((np.abs(null_r - 0.5) >= np.abs(obs_r[:, None] - 0.5) - 1e-12).sum(1) + 1) / (NPERM + 1)
    # stratified
    b = strat_bins(loc)
    bins = [np.where(b == j)[0] for j in np.unique(b)]

    def strat_auc(Xs, ylab):
        num = np.zeros(Xs.shape[0]); den = 0
        for ix in bins:
            yy = ylab[ix]; k1 = yy.sum(); k0 = len(ix) - k1
            if k1 == 0 or k0 == 0:
                continue
            rk = np.vstack([rankdata(x) for x in Xs[:, ix]])
            num += rk[:, yy].sum(1) - k1 * (k1 + 1) / 2; den += k1 * k0
        return num / den
    obs_s = strat_auc(X, y)
    # within-bin permutations: precompute within-bin ranks once
    WR = np.zeros_like(R)
    for ix in bins:
        WR[:, ix] = np.vstack([rankdata(x) for x in X[:, ix]])
    kb = [int(y[ix].sum()) for ix in bins]
    den = sum(kk * (len(ix) - kk) for kk, ix in zip(kb, bins))
    const = sum(kk * (kk + 1) / 2 for kk in kb)
    Ms = np.zeros((NPERM, n), np.float32)
    for p in range(NPERM):
        for ix, kk in zip(bins, kb):
            if kk:
                Ms[p, rng.choice(ix, kk, replace=False)] = 1
    null_s = (WR.astype(np.float32) @ Ms.T - const) / den
    p_str = ((np.abs(null_s - 0.5) >= np.abs(obs_s[:, None] - 0.5) - 1e-12).sum(1) + 1) / (NPERM + 1)
    # line-weighted null on raw AUC
    w = loc / loc.sum()
    Ml = np.zeros((NPERM, n), np.float32)
    for p in range(NPERM):
        Ml[p, rng.choice(n, k, replace=False, p=w)] = 1
    null_l = (R.astype(np.float32) @ Ml.T - k * (k + 1) / 2) / (k * n0)
    mu_l = null_l.mean(1)
    p_lw = ((np.abs(null_l - mu_l[:, None]) >= np.abs(obs - mu_l)[:, None] - 1e-12).sum(1) + 1) / (NPERM + 1)
    S = len(names)
    res = []
    for j, nm in enumerate(names):
        res.append(dict(signal=nm, auc=round(float(obs[j]), 3), p_perm=round(float(p_raw[j]), 4),
                        auc_resid_loc=None if nm == 'loc' or not dense[j] else round(float(obs_r[j]), 3),
                        p_resid=None if nm == 'loc' or not dense[j] else round(float(p_res[j]), 4),
                        auc_strat_loc=None if nm == 'loc' else round(float(obs_s[j]), 3),
                        p_strat=None if nm == 'loc' else round(float(p_str[j]), 4),
                        linew_null_mean_auc=round(float(mu_l[j]), 3), p_linew=round(float(p_lw[j]), 4),
                        fault_mean=round(float(X[j][y].mean()), 4), other_mean=round(float(X[j][~y].mean()), 4),
                        frac_nonzero=round(float((X[j] != 0).mean()), 3)))
    fam = {}
    for tag in ('p_perm', 'p_resid', 'p_strat', 'p_linew'):
        sub = [(i, r[tag]) for i, r in enumerate(res) if r[tag] is not None]
        ps = np.array([p for _, p in sub]); m = len(ps)
        bon = ps <= ALPHA / m; hl = holm(ps)
        for (i, _), bo, ho in zip(sub, bon, hl):
            res[i][tag + '_bonf'] = bool(bo); res[i][tag + '_holm'] = bool(ho)
        fam[tag] = dict(m=m, pass_bonferroni=int(bon.sum()), pass_holm=int(hl.sum()),
                        nominal_p_le_05=int((ps <= 0.05).sum()))
    return dict(label=label, n=n, n_fault=k, n_signals=S, family=fam, signals=res)


rout = run_family(X, R, y_all, rloc, loc, 'routines, all 25 faults', rng, sig_names)
rout_cod = run_family(X, R, y_cod, rloc, loc, 'routines, 23 coding faults', rng, sig_names)

# ---------------- 2a. leave-one-file-out (line-weighted null) ----------------
LOFO_SIGS = ['arch_concurrency', 'def_cleanup', 'arch_globals', 'func_fan_out', 'func_pagerank']
LOFO_SIGS = [c for c in LOFO_SIGS if c in sig_names]
lofo = {c: [] for c in LOFO_SIGS}
fault_files_r = sorted({base[funcs[i]['file_id']] for i in np.where(y_all)[0]})
for ff in fault_files_r:
    keep = np.array([base[f['file_id']] != ff for f in funcs])
    yk = y_all[keep]; k = int(yk.sum()); n = int(keep.sum()); lk = loc[keep]
    Ml = np.zeros((NPERM, n), np.float32)
    for pp in range(NPERM):
        Ml[pp, rng.choice(n, k, replace=False, p=lk / lk.sum())] = 1
    for c in LOFO_SIGS:
        rk = rankdata(X[sig_names.index(c)][keep]).astype(np.float32)
        obs = auc_from_ranks(rk, yk)
        nul = (Ml @ rk - k * (k + 1) / 2) / (k * (n - k)); mu = nul.mean()
        pv = ((np.abs(nul - mu) >= abs(obs - mu) - 1e-12).sum() + 1) / (NPERM + 1)
        lofo[c].append(dict(dropped=ff, n_fault=k, auc=round(float(obs), 3), null_mean=round(float(mu), 3),
                            p_linew=round(float(pv), 4)))
lofo_summary = {c: dict(max_p=max(r['p_linew'] for r in v), min_auc=min(r['auc'] for r in v),
                        max_auc=max(r['auc'] for r in v), worst=max(v, key=lambda r: r['p_linew'])['dropped'])
                for c, v in lofo.items()}

# ---------------- 2b. file level ----------------
frows = sorted(files.values(), key=lambda f: f['id'])
fault_files = {g['file'] for r in key for g in r['ranges']}
yf = np.array([Path(f['file_path']).name in fault_files for f in frows])
FSIG = [c for c in frows[0] if c.startswith('risk_')] + [
    'pagerank_score', 'betweenness_score', 'closeness_score', 'normalized_blast_radius', 'popularity',
    'import_count', 'internal_dependency_links', 'func_z_max', 'func_z_mean', 'avg_func_complexity',
    'max_func_complexity', 'function_count', 'total_loc']
fsig = [c for c in FSIG if len({f[c] for f in frows}) >= 2]
fconst = [c for c in FSIG if c not in fsig]
XF = np.array([[float(f[c] or 0) for c in fsig] for f in frows]).T
RF = np.vstack([rankdata(x) for x in XF])
floc = XF[fsig.index('total_loc')]
frout = run_family(XF, RF, yf, rankdata(floc), floc, 'files', rng,
                   [('loc' if c == 'total_loc' else c) for c in fsig])
for r in frout['signals']:
    if r['signal'] == 'loc':
        r['signal'] = 'total_loc'

# ---------------- 3. extras ----------------
pct = {nm: rankdata(X[j]) / N for j, nm in enumerate(sig_names)}
def rinfo(i):
    f = funcs[i]
    return dict(routine=f"{base[f['file_id']]}:{f['func_name']}", loc=f['loc'], complexity=f['complexity'],
                pagerank=round(f['func_pagerank'] or 0, 6), fan_in=f['func_fan_in'], fan_out=f['func_fan_out'],
                archetype=f['func_archetype'], fault_rows=sorted(fault_of.get(i, [])))

calls = q('select src_func_id, dst_func_id from fcall_data where src_func_id is not null and dst_func_id is not null')
nbr = defaultdict(set)
for c in calls:
    a, b = idx_of.get(c['src_func_id']), idx_of.get(c['dst_func_id'])
    if a is not None and b is not None and a != b:
        nbr[a].add(b); nbr[b].add(a)
hubs = {}
for col in ('func_pagerank', 'func_fan_in', 'func_fan_out', 'complexity', 'loc'):
    v = X[sig_names.index(col)]
    top = list(np.argsort(-v, kind='stable')[:20])
    top_set = set(top)
    hubs[col] = dict(top20=[rinfo(i) for i in top],
                     fault_routines_in_top20=int(sum(y_all[i] for i in top)),
                     fault_routines_in_top5pct=int(sum(1 for i in np.where(y_all)[0] if pct[col][i] > 0.95)),
                     fault_routines_adjacent_to_top20=int(sum(1 for i in np.where(y_all)[0]
                                                             if i not in top_set and nbr[i] & top_set)),
                     other_routines_adjacent_to_top20_frac=round(float(np.mean(
                         [bool(nbr[i] & top_set) for i in np.where(~y_all)[0] if i not in top_set])), 3),
                     fault_routines_adjacent_frac=round(float(np.mean(
                         [bool(nbr[i] & top_set) for i in np.where(y_all)[0] if i not in top_set])), 3))
fault_routines = [dict(rinfo(i), pct_pagerank=round(float(pct['func_pagerank'][i]), 3),
                       pct_fan_in=round(float(pct['func_fan_in'][i]), 3),
                       pct_complexity=round(float(pct['complexity'][i]), 3),
                       pct_loc=round(float(pct['loc'][i]), 3), degree=len(nbr[i]))
                  for i in np.where(y_all)[0]]

arch_all = Counter(f['func_archetype'] for f in funcs)
arch_f = Counter(funcs[i]['func_archetype'] for i in np.where(y_all)[0])
arch_lines = defaultdict(int)
for f in funcs:
    arch_lines[f['func_archetype']] += f['loc']
tot_lines = sum(arch_lines.values())
kf = int(y_all.sum())
archetypes = {a: dict(all=arch_all[a], fault=arch_f[a], expected_by_count=round(kf * arch_all[a] / N, 2),
                      expected_by_lines=round(kf * arch_lines[a] / tot_lines, 2)) for a in arch_all}

# dead / unreferenced: check fan_in==0 routines against the source text
src = {}
for p in Path(src_dir).glob('*.agc'):
    src[p.name] = p.read_text(errors='replace').splitlines()
operand_tokens = Counter()
for name, lines in src.items():
    for ln in lines:
        code = ln.split('#', 1)[0]
        if not code.strip():
            continue
        toks = code.split()
        if code[:1] not in (' ', '\t'):
            toks = toks[1:]  # drop the label in column 1
        for t in toks:
            operand_tokens[t] += 1
            for part in re.split(r'[+\-,]', t):
                if part and part != t:
                    operand_tokens[part] += 1
zero_in = [i for i in range(N) if (funcs[i]['func_fan_in'] or 0) == 0]
zero_names = {funcs[i]['func_name'] for i in zero_in}
zero_ops = Counter(); zero_tc_lines = []
for name, lines in src.items():
    for ln in lines:
        code = ln.split('#', 1)[0]
        if not code.strip():
            continue
        toks = code.split()
        if code[:1] not in (' ', '\t'):
            toks = toks[1:]
        for a, b in zip(toks, toks[1:]):
            if a in ('TC', 'TCF') and (b in zero_names or any(p in zero_names for p in re.split(r'[+\-,]', b) if p)):
                zero_tc_lines.append(f"{name}: {ln.strip()[:60]}")
            if b in zero_names or any(p in zero_names for p in re.split(r'[+\-,]', b) if p):
                zero_ops[a] += 1
        if toks and toks[0] in zero_names:
            zero_ops['(bare word / data)'] += 1
zero_in_named = [i for i in zero_in if operand_tokens[funcs[i]['func_name']] > 0]
dead = dict(routines=N, fan_in_zero=len(zero_in),
            fan_in_zero_but_name_used_as_operand=len(zero_in_named),
            fan_in_zero_name_never_operand=len(zero_in) - len(zero_in_named),
            examples_used=[dict(routine=f"{base[funcs[i]['file_id']]}:{funcs[i]['func_name']}",
                                operand_uses=operand_tokens[funcs[i]['func_name']]) for i in zero_in_named[:15]],
            usage_status_counts=dict(Counter(str(f['usage_status']) for f in funcs)),
            state_unreferenced_nonzero=int(sum((f['state_unreferenced'] or 0) > 0 for f in funcs)),
            sec_dead_code_nonzero=int(sum((f['sec_dead_code'] or 0) > 0 for f in funcs)),
            file_risk_dead_code_nonzero=int(sum((f['risk_dead_code'] or 0) > 0 for f in frows)),
            file_raw_state_unreferenced_sum=int(sum(f['raw_state_unreferenced'] or 0 for f in frows)),
            fault_routines_fan_in_zero=int(sum(1 for i in zero_in if y_all[i])),
            opcode_before_operand_use=dict(zero_ops.most_common(15)),
            tc_tcf_uses_of_fan_in_zero_names=len(zero_tc_lines), tc_tcf_examples=zero_tc_lines)

# 'commented-out code' (dead_code / graveyard rule): full-line comments vs trailing prose comments
GRAVE = re.compile(r"(?i)#[ \t]*(?:TCF|CCS|INDEX|BZF|BZN|CA|CS)\b")
grave = Counter(); grave_ex = defaultdict(list)
for name, lines in src.items():
    for ln in lines:
        if GRAVE.search(ln):
            k = 'full-line comment' if ln.lstrip().startswith('#') else 'trailing comment after code'
            grave[k] += 1
            if len(grave_ex[k]) < 6:
                grave_ex[k].append(f"{name}: {ln.strip()[:80]}")
dead['graveyard_rule_hits'] = dict(grave); dead['graveyard_examples'] = dict(grave_ex)

# presence: share of fault routines with signal > 0 vs share expected by count / by lines
PRES = ['arch_concurrency', 'def_cleanup', 'arch_globals', 'state_pointers', 'def_listeners', 'def_sync_locks',
        'complexity', 'state_heat_triggers']
presence = {}
for c in PRES:
    if c not in sig_names:
        continue
    v = X[sig_names.index(c)] > 0
    presence[c] = dict(fault_with=int(v[y_all].sum()), fault_n=int(y_all.sum()),
                       other_with=int(v[~y_all].sum()), other_n=int((~y_all).sum()),
                       expected_by_lines=round(float(kf * loc[v].sum() / loc.sum()), 2),
                       fault_rows_with=sorted({r for i in np.where(v & y_all)[0] for r in fault_of[i]}))

# orphan flag (usage_status 1 = 'nothing in the same file names it') vs the scan's own call graph
fan_in_v = np.array([f['func_fan_in'] or 0 for f in funcs])
us = np.array([f['usage_status'] or 0 for f in funcs])
orphan = dict(usage_status_1=int((us == 1).sum()),
              usage_status_1_with_resolved_callers=int(((us == 1) & (fan_in_v > 0)).sum()),
              usage_status_1_fan_in_zero=int(((us == 1) & (fan_in_v == 0)).sum()),
              usage_status_0_fan_in_zero=int(((us == 0) & (fan_in_v == 0)).sum()),
              fault_routines_usage_status_1=int(((us == 1) & y_all).sum()),
              files_where_state_unreferenced_equals_flag_count=int(sum(
                  1 for fid, f in files.items()
                  if (f['state_unreferenced'] or 0) == sum(1 for g in funcs if g['file_id'] == fid and g['usage_status'] == 1))),
              in_files_with_popularity_gt0=int(sum(1 for i in range(N) if us[i] == 1 and fan_in_v[i] > 0
                                                  and (files[funcs[i]['file_id']]['popularity'] or 0) > 0)),
              examples=[f"{base[funcs[i]['file_id']]}:{funcs[i]['func_name']} fan_in={fan_in_v[i]}"
                        for i in np.where((us == 1) & (fan_in_v > 0))[0][np.argsort(-fan_in_v[(us == 1) & (fan_in_v > 0)])][:8]])

# coverage: how much of the program the routines cover
cov = dict(files=len(files), files_with_routines=len(by_file),
           total_lines=int(sum(f['total_loc'] or 0 for f in frows)),
           routine_lines=int(sum(f['loc'] for f in funcs)))

# debt markers
dm = q('select d.line, d.class, d.text, f.file_path from debt_marker d join file_data f on f.id=d.file_id')
def dm_kind(t):
    if re.search(r'X{1,3}\.X{1,3}', t):
        return 'false: display format XXX.XX'
    if re.search(r'\d{4}-\d\d-XX', t):
        return 'false: modern mod-history date placeholder'
    if re.search(r'\b[A-Z0-9]{3}( [A-Z0-9]{3}){3,}', t):
        return 'false: bit-layout diagram (XXX = bit field)'
    return 'hand-read'
debt = dict(n=len(dm), classes=dict(Counter(d['class'] for d in dm)),
            kinds=dict(Counter(dm_kind(d['text']) for d in dm)),
            hand_read=[dict(file=Path(d['file_path']).name, line=d['line'], text=d['text'])
                       for d in dm if dm_kind(d['text']) == 'hand-read'])

# fault-sort category vs signals (per fault: mean percentile over its routines)
CATSIG = ['loc', 'complexity', 'func_pagerank', 'func_fan_in', 'func_fan_out', 'token_mass', 'func_z_score', 'impact']
CATSIG = [c for c in CATSIG if c in sig_names]
per_fault = []
for fm in fault_map:
    if not fm['routine_idx']:
        continue
    per_fault.append(dict(row=fm['row'], category=fm['category'],
                          **{c: round(float(np.mean([pct[c][i] for i in fm['routine_idx']])), 3) for c in CATSIG}))
cat_tab = {}
for c in CATSIG:
    groups = defaultdict(list)
    for pf in per_fault:
        groups[pf['category']].append(pf[c])
    LA = [pf[c] for pf in per_fault if pf['category'] in 'LA']
    rest = [pf[c] for pf in per_fault if pf['category'] not in 'LA']
    kw = kruskal(*[g for g in groups.values() if len(g) > 1]) if sum(len(g) > 1 for g in groups.values()) > 1 else None
    mw = mannwhitneyu(LA, rest, alternative='two-sided') if LA and rest else None
    cat_tab[c] = dict(median_pct_by_cat={k: round(float(np.median(v)), 3) for k, v in sorted(groups.items())},
                      n_by_cat={k: len(v) for k, v in sorted(groups.items())},
                      kruskal_p=None if kw is None else round(float(kw.pvalue), 4),
                      LA_vs_rest_median=[round(float(np.median(LA)), 3), round(float(np.median(rest)), 3)],
                      LA_vs_rest_p=None if mw is None else round(float(mw.pvalue), 4))

out = dict(exploratory=True,
           note='EXPLORATORY look, not a registered study. GitGalaxy engine fbe02c1647, Virtual AGC b2608ca.',
           coverage=cov, fault_map=fault_map, unmapped_ranges=unmapped,
           n_fault_routines_all=int(y_all.sum()), n_fault_routines_coding=int(y_cod.sum()),
           faults_mapped=sum(1 for f in fault_map if f['routine_idx']),
           routine_signals_tested=sig_names, routine_signals_constant=const_sigs,
           routine_level=rout, routine_level_coding23=rout_cod, leave_one_file_out=lofo, leave_one_file_out_summary=lofo_summary,
           file_fault_files=sorted(fault_files), file_signals_constant=fconst, file_level=frout,
           hubs=hubs, presence=presence, orphan_flag=orphan, fault_routines=fault_routines, archetypes=archetypes, dead_code=dead,
           debt_markers=debt, category_vs_signals=cat_tab, per_fault_percentiles=per_fault)
Path(out_p).parent.mkdir(parents=True, exist_ok=True)
Path(out_p).write_text(json.dumps(out, indent=1, default=lambda o: o.item() if hasattr(o, 'item') else str(o)))

# ---------------- stdout summary ----------------
print('coverage', cov)
print('faults mapped', out['faults_mapped'], 'fault routines', out['n_fault_routines_all'], 'coding', out['n_fault_routines_coding'])
for u in unmapped:
    print('UNMAPPED', u)
for fm in fault_map:
    print(fm['row'], fm['id'], fm['category'], fm['routines'])
for fam in (rout, rout_cod, frout):
    print(f"\n== {fam['label']} n={fam['n']} faults={fam['n_fault']} signals={fam['n_signals']}")
    print(json.dumps(fam['family']))
    srt = sorted(fam['signals'], key=lambda r: r['p_perm'])
    print(f"{'signal':32s} {'auc':>6s} {'p':>7s} {'aucR':>6s} {'pR':>7s} {'aucS':>6s} {'pS':>7s} {'lwμ':>6s} {'pLW':>7s} nz")
    for r in srt[:25]:
        fm = lambda v, w, d: f"{v:{w}.{d}f}" if v is not None else ' ' * (w - 1) + '-'
        print(f"{r['signal']:32s} {r['auc']:6.3f} {r['p_perm']:7.4f} {fm(r['auc_resid_loc'], 6, 3)} {fm(r['p_resid'], 7, 4)} "
              f"{fm(r['auc_strat_loc'], 6, 3)} {fm(r['p_strat'], 7, 4)} {r['linew_null_mean_auc']:6.3f} {r['p_linew']:7.4f} {r['frac_nonzero']}"
              + (' BONF' if r.get('p_perm_bonf') else '') + (' HOLM' if r.get('p_perm_holm') else '')
              + (' R-HOLM' if r.get('p_resid_holm') else '') + (' S-HOLM' if r.get('p_strat_holm') else '')
              + (' LW-HOLM' if r.get('p_linew_holm') else ''))
print('\nleave-one-file-out', json.dumps(lofo_summary))
print('\nhubs')
for col, h in hubs.items():
    print(col, {k: v for k, v in h.items() if k != 'top20'})
    for t in h['top20'][:10]:
        print('   ', t)
print('\nfault routines')
for fr in fault_routines:
    print('  ', fr)
print('\narchetypes', json.dumps(archetypes))
print('\ndead', json.dumps(dead))
print('\npresence', json.dumps(presence))
print('\norphan', json.dumps(orphan))
print('\ndebt', json.dumps(debt))
print('\ncategory', json.dumps(cat_tab))
