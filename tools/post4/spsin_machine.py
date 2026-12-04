import math
C1,C3,C5=12867,-5269,596
def mp(a,b): # returns DP product as integer at 2^-28, truncation toward zero for A, exact full
    return a*b
def tz(v,d): return int(v/d) if v>=0 else -int(-v/d)
worst=(0,0); ov=[]
for X in range(0,8192):  # x scaled at pi, 0..<90deg
    t=2*X
    sq=tz(t*t,16384)
    a=tz(sq*C5,16384)+C3
    a=tz(a*sq,16384)+C1
    p=a*t  # 28-bit
    r=tz(2*p,16384)
    if r>=16384: ov.append(X); continue
    deg=X/16384*180
    e=r/16384-math.sin(math.radians(deg))
    if abs(e)>abs(worst[0]): worst=(e,deg)
print("worst",worst, worst[0]*16384,"LSB")
print("overflow inputs", len(ov), ov[:3], ov[0]/16384*180 if ov else None)
# also using only A (writer's model)
w2=(0,0)
for X in range(0,8192):
    t=2*X; sq=tz(t*t,16384); a=tz(sq*C5,16384)+C3; a=tz(a*sq,16384)+C1; a=tz(a*t,16384); r=2*a
    if r>=16384: continue
    e=r/16384-math.sin(math.radians(X/16384*180))
    if abs(e)>abs(w2[0]): w2=(e,X/16384*180)
print("writer model worst", w2, w2[0]*16384)
