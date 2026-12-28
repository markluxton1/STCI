"""Exact arithmetic for axis.md. Run alongside density_check.py with python -B."""
from density_check import transition, B,B1,B2,C,C1,t,v
import sympy as s
p3,p4=transition(0,4)
a,b,c,d,k,l,e,L=s.symbols("a b c d k l e L")
assert s.expand(p3-t**9*(7-32*B*t**2-8*B1*t**3)/16)==0
assert s.expand(p4+t**13*(960*B**2*t**4+128*B*B1*t**5-952*B*t**2-208*B1*t**3
                       -16*B2*t**4+416*C*t**5+64*C1*t**6+147)/128)==0

def part(P,n):
    return s.Integer(0)+sum(u/t**n for u in s.Add.make_args(P)
                            if u.as_powers_dict().get(t,0)>=n)
def conditions(delta,E,R=1,r=0):
    H=s.sympify(E*R)
    delta=s.expand(delta)
    f=s.cancel(3*(delta-1)/(8*t**2))
    f1=f.diff(t)*delta-f*delta.diff(t)
    f2=f1.diff(t)*delta-2*f1*delta.diff(t)
    J=((p3.coeff(B)*f*delta+p3.coeff(B1)*f1+p3.subs({B:0,B1:0})*delta**2)
        *H/t**(11+r)).expand()
    tests=[J.coeff(t,j) for j in range(1,3-r)]
    X=-part(J,3-r)
    val=0
    for (i,j,h,m,n),cf in s.Poly(p4,B,B1,B2,C,C1).terms():
        if m: val+=cf*X*delta*H
        elif n: val+=cf*(delta*H*X.diff(t)-X*(2*delta.diff(t)*H+delta*H.diff(t)))
        else: val+=cf*H**2*f**i*f1**j*f2**h*delta**(3-i-2*j-3*h)
    K=(val/t**(17+2*r)).expand()
    tests+=[K.coeff(t,j) for j in range(1,4-2*r)]
    Y=-part(K,max(4-2*r,1))
    if r==1:
        tests.append(K.coeff(t,0)+8*J.coeff(t,0)**2/3 if R==1
                     else (Y+8*t**2*X**2/3).subs(t,1))
    if r==2 and R!=1:
        tests.append(s.rem(Y+8*t**2*X**2/3,R,t).expand().coeff(t,1))
    if delta==1: assert X==0
    print("r",r,"E",E,"tests",[s.factor(f) for f in tests],flush=True)
    return tests,X

# No excess R.
tests,X=conditions(1+t**2*(a+2*a*t+(a**2-2*a)*t**2/4+d*t**3),1+t)
assert s.groebner(tests,a,d).reduce(a)[1]==s.groebner(tests,a,d).reduce(d)[1]==0
conditions(1+t**2*(c*t**2+d*t**3),t)
conditions(1+t**2*(a+a**2*t**2/4+d*t**3),1)
delta=(1+L*t**2)**2
_,X=conditions(delta,1)
beta=s.cancel(3*(delta-1)/(8*t**2*delta))
gamma=s.cancel(X/delta**2)
assert s.cancel(gamma+L**3*t*(L*t**2+4)/(16*delta**2))==0
y=t**3+v
w=t**4+3*t*v/2+beta*v**2+gamma*v**3
P=2*t**4-3*L*t**3*y-L**3*t**2*w**2+6*L*t**2*w+L**3*t*y**3-6*t*y+4*w-3*L*y**2
assert all(s.cancel(P.expand().coeff(v,i))==0 for i in range(4))

# R consists of one point.
conditions(1+k*t**2+l*t**3,1,1,1)
conditions(1+k*t**2,1+e*t,1,1)
conditions(1+k*t**2,t,1,1)
conditions((1-t)**3*(1+3*t+k*t**2),t,1-t,1)
for delta,E,y in [
    ((1-t)**2*(1+2*t+k*t**2+l*t**3),1-t,l),
    ((1-t)**3*(1+3*t+k*t**2),1+e*t,e)
]:
    (p,q,r),_=conditions(delta,E,1-t,1)
    z=s.solve(p,y)[0]
    f,g=[s.primitive(s.cancel(h.subs(y,z)).as_numer_denom()[0],k)[1] for h in (q,r)]
    print(y,z,f,g)
    assert s.gcd(f,g,k)==s.gcd(f,g,k,modulus=11)==1

# R has degree two.
conditions(1,1,1,2)
conditions((1-t)**4*(1+4*t),1-t,(1-t)**2,2)
conditions((1-t)**3*(1+3*t/2)**2,1+3*t/2,(1-t)*(1+3*t/2),2)
