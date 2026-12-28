"""The unique exceptional r = 1 graph and its quintic."""
from core import *
delta=t**3*(t**2-t-2)
H=t*(1-t/2)
f=3*(t**3-3*t**2+4*t-8)/8
levels=obs(delta,f,H,hr=1)
X,Y,Z=[u[1] for u in levels]
v,y,w=s.symbols('v y w')
x=t.as_expr()
P=(w**4*x+4*w**4+8*w**3*x**2-10*w**3*x*y+16*w**3*x-16*w**3*y-16*w**3+
   16*w**2*x**3-40*w**2*x**2*y+25*w**2*x*y**2+16*w**2*x*y-w**2*y**3+
   4*w**2*y**2-16*w**2*y-12*w*x*y**3+6*w*y**4+24*w*y**3-9*y**5)
# Substitute v=delta*H*s, so every coordinate is polynomial through order five.
L=delta*H
point_y=t**3+L*j
m=f*delta*H**2*j**2+X*delta*H**2*j**3+Y*delta*H**2*j**4+Z*delta*H**2*j**5
point_w=t**4+(3*t/2-1)*L*j+m
F=R.zero
for (i,l),co in s.Poly(P,y,w).terms():
    F+=R.from_expr(co)*point_y**i*point_w**l
assert all(F.coeff_wrt(j,i)==0 for i in range(6))
print("quintic passed")
