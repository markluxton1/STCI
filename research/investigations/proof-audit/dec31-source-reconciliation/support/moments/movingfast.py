import sympy as sp
from sympy import Rational as R
r,t,c,h,z=sp.symbols('r t c h z')
def mul(*a):
    out=[1,0,0,0,0]
    for v in a:
        out=[sp.expand(sum(out[k]*v[i-k] for k in range(i+1))) for i in range(5)]
    return out
def add(*a):return [sp.expand(sum(v[i] for v in a)) for i in range(5)]
def sc(x,s):return [sp.expand(v*s) for v in x]
one=[1,0,0,0,0]
def unit(q,n):
    s=one
    p=one
    for j in range(1,5):
        p=mul(p,q)
        s=add(s,sc(p,sp.binomial(n,j)))
    return s
def motion():
    x=[0]*5;z=[0,1,0,0,0]
    for i in range(4):
        y=add(mul(unit(z,R(1,2)),unit(sc(x,2),R(3,2))),sc(one,-1),sc(x,-3))
        q=mul(unit(z,-R(1,2)),unit(sc(x,2),-R(1,2)))
        x=add(sc(mul(y,unit(add(q,sc(one,-1)),-1)),t),sc(mul(add(sc(q,1/t),one),y,y),-1),sc(mul(q,y,y,y),(2-c)/t),sc(mul(y,y,y,y),5*(c-1)/t**2-h/t**3))
    print("x1,x2",x[1],x[2])
    b=mul(unit(z,R(3,2)),unit(sc(x,2),R(1,2)))
    for i in range(1,5):print(i, sp.collect(sp.expand(b[i]),t))
    assert sp.expand((t**2*b[4]+h/(16*t)).expand().coeff(t,0)-(10*c-1)/32)==0
    assert sp.expand(b[4].coeff(h,1)+1/(16*t**3))==0
def inversion():
    x=[0,1/r,-(r+1),(2-c)*r,5*(c-1)*r**2-r**3*h]
    y=add(sc(x,r),sc(mul(x,x),r**4+r**3),sc(mul(x,x,x),2*r**7+4*r**6+c*r**5),sc(mul(x,x,x,x),r**8*(5*r**2+15*r+5+5*c+h)))
    print('inverse:',y)
    assert y==[0,1,0,0,0]
inversion()
motion()
