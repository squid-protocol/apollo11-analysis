"""Legacy: how the first published sfs pairs were made. Needs a local sfs edit (include_matches) that is in no sfs commit,
so it cannot be re-run from a clean sfs. Use tools/sfs_pairs.py with SFS_ALIGN=1 instead (see README)."""
import os
import sys, json, time
from pathlib import Path
sys.path.insert(0, os.environ['SFS_SRC'])  # path to the structural-fingerprint-scanner (sfs) src/ directory
from structural_fingerprint import lattice as LT
from structural_fingerprint.reference import load_reference
from structural_fingerprint.scan_io import load_scan, resolve_scans
L = Path(sys.argv[1]); a, b, out = sys.argv[2], sys.argv[3], sys.argv[4]
ref = load_reference('portable')
sa = load_scan(resolve_scans([L / f'scan_{a}'])[0], ref.signal_columns, name=a)
sb = load_scan(resolve_scans([L / f'scan_{b}'])[0], ref.signal_columns, name=b)
t = time.time()
r = LT.seed_and_extend_with_lattice(sa, sb, ref, include_matches=True)
pairs = [{'a': sa.func_name[m.row_a], 'b': sb.func_name[m.row_b], 'tier': m.tier, 'sufficient': bool(m.sufficient),
          'fa': sa.file_path[int(sa.func_file[m.row_a])], 'fb': sb.file_path[int(sb.func_file[m.row_b])]} for m in r.matches]
names_b = set(sb.func_name)
keyed = [p for p in pairs if p['a'] in names_b]
right = sum(p['a'] == p['b'] for p in keyed)
s = {'a': a, 'b': b, 'n_a': r.n_a, 'n_b': r.n_b, 'matched': len(pairs), 'coverage': r.se_coverage, 'seeds': r.t1_n,
     'keyed': len(keyed), 'right_by_name': right, 'sufficient': sum(p['sufficient'] for p in pairs),
     'shared_names_total': len(set(sa.func_name) & names_b), 'secs': round(time.time() - t, 1)}
json.dump({'summary': s, 'pairs': pairs}, open(out, 'w'), indent=1)
print(json.dumps(s))
