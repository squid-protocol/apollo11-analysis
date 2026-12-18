import re,sys,struct
words=[];odd=set()
for l in open(sys.argv[1]).read().splitlines():
    l=l.split(';')[0].strip()
    if not l or l.startswith(('BANK','CHECK','BUGGER','NUMBANKS')): 
        if l: odd.add(l.split('=')[0]); 
        continue
    for t in l.split():
        if re.fullmatch(r'[0-7]{5}',t): words.append(int(t,8))
        elif t=='@': words.append(None)
        else: odd.add(t)
b=open(sys.argv[2],'rb').read(); bw=[struct.unpack('>H',b[i:i+2])[0]>>1 for i in range(0,len(b),2)]
print(len(words),len(bw),odd)
print('identical:',words==bw[:len(words)], sum(a is not None and a!=c for a,c in zip(words,bw)))
