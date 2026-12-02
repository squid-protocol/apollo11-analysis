import sqlite3,collections,re,json,sys
db=sqlite3.connect(f'file:{sys.argv[1]}?mode=ro',uri=True)
files={i:p for i,p in db.execute('select id,file_path from file_data') if p.endswith('.agc')}
norm=lambda p:re.sub(r'[-_]+','_',p.split('/')[-1][:-4].upper())
prog=lambda p:p.split('/')[0]
F={'Comanche055':{},'Luminary099':{}}
for i,p in files.items():
    if prog(p) in F: F[prog(p)][norm(p)]=i
units=collections.defaultdict(dict); fid_of={}
for uid,fid,n,loc in db.execute('select id,file_id,func_name,loc from function_data'):
    if fid in files: units[fid][n]=loc; fid_of[uid]=(fid,n)
edges={'Comanche055':set(),'Luminary099':set()}
xfile={'Comanche055':collections.Counter(),'Luminary099':collections.Counter()}
for sf,sfn,callee,kind,df,dfn in db.execute('select src_file_id,src_func_id,callee,kind,dst_file_id,dst_func_id from fcall_data'):
    if sf not in files or sfn not in fid_of: continue
    pr=prog(files[sf]); src=fid_of[sfn][1]
    dst=fid_of[dfn][1] if dfn in fid_of else None
    edges[pr].add((src,dst or '?'+callee,kind))
C,Lm=F['Comanche055'],F['Luminary099']
both=sorted(set(C)&set(Lm)); onlyC=sorted(set(C)-set(Lm)); onlyL=sorted(set(Lm)-set(C))
print(f'files: shared names {len(both)}, Comanche-only {len(onlyC)}, Luminary-only {len(onlyL)}')
print(' Comanche-only:',onlyC); print(' Luminary-only:',onlyL)
def tot(pr):
    fs=F[pr].values(); return sum(len(units[f]) for f in fs), sum(sum(units[f].values()) for f in fs)
for pr in F: print(pr,'units,loc =',tot(pr),'edges',len(edges[pr]), 'kinds',collections.Counter(k for *_,k in edges[pr]))
# whole-program name overlap
nC={n for f in C.values() for n in units[f]}; nL={n for f in Lm.values() for n in units[f]}
print(f'routine names: shared {len(nC&nL)}, C-only {len(nC-nL)}, L-only {len(nL-nC)}, jaccard {len(nC&nL)/len(nC|nL):.2f}')
eC={(a,b,k) for a,b,k in edges['Comanche055']}; eL={(a,b,k) for a,b,k in edges['Luminary099']}
print(f'call/jump edges by name: shared {len(eC&eL)}, C-only {len(eC-eL)}, L-only {len(eL-eC)}, jaccard {len(eC&eL)/len(eC|eL):.2f}')
# edges among shared routines only
sh=nC&nL
eCs={e for e in eC if e[0] in sh and e[1] in sh}; eLs={e for e in eL if e[0] in sh and e[1] in sh}
print(f'edges between routines both have: shared {len(eCs&eLs)}, C-only {len(eCs-eLs)}, L-only {len(eLs-eCs)}, jaccard {len(eCs&eLs)/max(1,len(eCs|eLs)):.2f}')
rows=[]
for n in both:
    a,b=units[C[n]],units[Lm[n]]
    ja=len(set(a)&set(b))/max(1,len(set(a)|set(b)))
    rows.append((n,len(a),len(b),sum(a.values()),sum(b.values()),round(ja,2)))
json.dump(rows,open(sys.argv[2],'w'))
print('\nshared file | units C/L | loc C/L | name jaccard')
for r in sorted(rows,key=lambda r:r[5]): print(f'{r[0]:45s} {r[1]:4d}/{r[2]:<4d} {r[3]:6d}/{r[4]:<6d} {r[5]}')
