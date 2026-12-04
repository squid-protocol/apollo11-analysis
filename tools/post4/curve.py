import math, numpy as np
c1,c3,c5 = 2*.7853134, 2*-.3216147, 2*.0363551
t=[math.pi/2, -(math.pi/2)**3/6, (math.pi/2)**5/120]
for d in (5,15,30,45,60,70,80,85,90):
    y=d/90; s=math.sin(math.radians(d))
    print(d, round(c1*y+c3*y**3+c5*y**5-s,6), round(t[0]*y+t[1]*y**3+t[2]*y**5-s,6))
