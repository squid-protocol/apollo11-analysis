"""Share of identical links between two scanned programs, counted over the routine names both have.

Same rule as the 'edges between routines both have' line of tools/sym_files.py, for any two per-program scans.
Usage: python3 -I tools/link_share.py <folder holding scan_<prog>/> Comanche055:Luminary099 Luminary099:Luminary116
"""
import sqlite3,sys,glob
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from code_lines import NON_PROGRAM
S=sys.argv[1]
def load(p):
    m=glob.glob(f'{S}/scan_{p}/*master.db'); assert len(m)==1,m
    db=sqlite3.connect(f'file:{m[0]}?mode=ro',uri=True)
    files={i for i,fp in db.execute('select id,file_path from file_data') if fp.endswith('.agc') and fp.split('/')[-1] not in NON_PROGRAM}
    fn={}; names=set(); dup=0
    for uid,fid,n in db.execute('select id,file_id,func_name from function_data'):
        if fid in files:
            fn[uid]=n; dup+= n in names; names.add(n)
    E=set()
    for sf,sfn,callee,kind,dfn in db.execute('select src_file_id,src_func_id,callee,kind,dst_func_id from fcall_data'):
        if sf not in files or sfn not in fn: continue
        E.add((fn[sfn],fn.get(dfn) or '?'+callee,kind))
    return names,E,dup
def cmp(a,b):
    na,ea,da=load(a); nb,eb,dbb=load(b)
    sh=na&nb
    A={e for e in ea if e[0] in sh and e[1] in sh}; B={e for e in eb if e[0] in sh and e[1] in sh}
    both=len(A&B); tot=len(A|B)
    print(f'{a} vs {b}: routines {len(na)}/{len(nb)} (dup names {da}/{dbb}) shared names {len(sh)} ({len(sh)/len(na|nb):.1%} of distinct); links both {both}, only-{a} {len(A-B)}, only-{b} {len(B-A)}; {both}/{tot} = {both/tot:.1%}; all edges {len(ea)}/{len(eb)}')
for a,b in [x.split(':') for x in sys.argv[2:]]: cmp(a,b)
