"""Headless DSKY client for yaAGC: send keys on channel 015, decode channel 010 relay words and channel 011 lights."""
import socket, sys, time, threading
DIG={0:' ',21:'0',3:'1',25:'2',27:'3',15:'4',30:'5',28:'6',19:'7',29:'8',31:'9'}
KEY={'V':17,'N':31,'E':28,'C':30,'R':18,'K':25,'+':26,'-':27,'0':16}
for i in range(1,10): KEY[str(i)]=i
class Dsky:
    def __init__(s,port):
        s.sock=socket.create_connection(('localhost',port)); s.rows={}; s.ch11=0; s.ch163=0; s.oprerr_seen=False; s.buf=b''
        threading.Thread(target=s.rx,daemon=True).start()
    def rx(s):
        while True:
            d=s.sock.recv(4096)
            if not d: return
            s.buf+=d
            while len(s.buf)>=4:
                p=s.buf[:4]
                if (p[0]&0xc0)!=0 or (p[1]&0xc0)!=0x40: s.buf=s.buf[1:]; continue
                s.buf=s.buf[4:]
                ch=(p[0]<<3)|((p[1]>>3)&7); v=((p[1]&7)<<12)|((p[2]&0x3f)<<6)|(p[3]&0x3f)
                if ch==0o10: s.rows[v>>11]=v&0x7ff
                elif ch==0o11:
                    s.ch11=v
                    if v&0o100: s.oprerr_seen=True
                elif ch==0o163: s.ch163=v
    def key(s,k):
        c=KEY[k]; v=c
        pk=bytes([0o15>>3,0x40|((0o15<<3)&0x38)|((v>>12)&7),0x80|((v>>6)&0x3f),0xc0|(v&0x3f)])
        s.sock.sendall(pk); time.sleep(0.35)
    def keys(s,seq):
        for k in seq: s.key(k)
    def pair(s,r):
        w=s.rows.get(r,0); return DIG.get((w>>5)&31,'?')+DIG.get(w&31,'?')
    def reg(s,a,b,c,signrows):
        # R digits: row a: D1 (right half of row), etc. simple: return raw digits
        return ''
    def display(s):
        r=s.rows
        def d(row,half): w=r.get(row,0); return DIG.get(((w>>5)&31) if half==0 else (w&31),'?')
        prog=d(11,0)+d(11,1); verb=d(10,0)+d(10,1); noun=d(9,0)+d(9,1)
        r1=d(8,1)+d(7,0)+d(7,1)+d(6,0)+d(6,1)
        r2=d(5,0)+d(5,1)+d(4,0)+d(4,1)+d(3,0)
        r3=d(3,1)+d(2,0)+d(2,1)+d(1,0)+d(1,1)
        sg=lambda p,m:'+' if p else ('-' if m else ' ')
        b=lambda row:(r.get(row,0)>>10)&1
        return f"P{prog} V{verb} N{noun} R1 {sg(b(7),b(6))}{r1} R2 {sg(b(5),b(4))}{r2} R3 {sg(b(2),b(1))}{r3} OPRERR={'ON' if s.ch11&0o100 else 'off'} flash={'Y' if s.ch11&0o40 else 'n'}"
if __name__=='__main__':
    port=int(sys.argv[1]); D=Dsky(port); time.sleep(float(sys.argv[2]))
    print('boot:',D.display(),flush=True)
    for case in sys.argv[3:]:
        D.keys('KR'); time.sleep(1.0); D.oprerr_seen=False
        D.keys(case); time.sleep(2.5)
        print(f'{case:24s} ->',D.display(),'| OPR ERR seen during case:',D.oprerr_seen,flush=True)
