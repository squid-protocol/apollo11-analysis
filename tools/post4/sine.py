import math
import numpy as np
# AGC SP constants (FIXED-FIXED_CONSTANT_POOL): C1/2, C3/2, C5/2
c1,c3,c5 = 2*.7853134, 2*-.3216147, 2*.0363551
y = np.linspace(-1,1,200001)  # y = theta/(pi/2)
th = y*math.pi/2
s = np.sin(th)
def err(p): return np.max(np.abs(p-s))
tay = [math.pi/2, -(math.pi/2)**3/6, (math.pi/2)**5/120, -(math.pi/2)**7/5040]
print("taylor 1 term", err(tay[0]*y))
print("taylor 2 terms", err(tay[0]*y+tay[1]*y**3))
print("taylor 3 terms", err(tay[0]*y+tay[1]*y**3+tay[2]*y**5))
print("taylor 4 terms", err(tay[0]*y+tay[1]*y**3+tay[2]*y**5+tay[3]*y**7))
agc = c1*y+c3*y**3+c5*y**5
print("AGC 3 terms", err(agc), "at deg", th[np.argmax(np.abs(agc-s))]*180/math.pi)
print("AGC first 1", err(c1*y), "first 2", err(c1*y+c3*y**3))
print("1 unit 2^-14", 2**-14)
# best least squares 2-term? skip
# Fixed-point emulation of SPSIN for 30 deg
def trunc(v): # ones complement MP: product upper word, truncation toward zero at 2^-14
    return math.trunc(v*16384)/16384
def q(v): return round(v*16384)/16384
C1,C3,C5=q(.7853134),q(-.3216147),q(.0363551)
def spsin(deg):
    x = q(deg/180)   # scaled at pi
    t = 2*x          # DOUBLE
    sq = trunc(t*t)
    a = trunc(sq*C5); a = a + C3
    a = trunc(a*sq); a = a + C1
    a = trunc(a*t)
    return 2*a, x, t, sq
for d in (30, 10, 45, 60, 89):
    r, x, t, sq = spsin(d)
    print(d, "x",x, x*16384, "t",t, "sq",sq, "res", r, "true", math.sin(math.radians(d)), "err", r-math.sin(math.radians(d)), (r-math.sin(math.radians(d)))*16384)
# steps for 30 deg
x=q(30/180); t=2*x; sq=trunc(t*t)
a1=trunc(sq*C5); a2=a1+C3; a3=trunc(a2*sq); a4=a3+C1; a5=trunc(a4*t); 
print("steps", x, t, sq, a1, a2, a3, a4, a5, 2*a5)
# DP sine 5 coefficients in u (u=theta/pi, |u|<=.5); result (1/2)sin = 4u*p(u^2)
co=[.3926990796,-.6459637111,.318758717,-.074780249,.009694988]
u=np.linspace(-.5,.5,200001); p=sum(c*u**(2*i) for i,c in enumerate(co))*4*u
print("DP err", np.max(np.abs(p-0.5*np.sin(math.pi*u))), "2^-28", 2**-28)
for n in range(1,6):
    pp=sum(c*u**(2*i) for i,c in enumerate(co[:n]))*4*u
    print("DP first",n, np.max(np.abs(pp-0.5*np.sin(math.pi*u)))*2)
