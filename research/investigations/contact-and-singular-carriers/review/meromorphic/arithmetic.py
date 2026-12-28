"""Symbolic checks and a bounded necessary-data probe. This finds no surfaces."""
import sympy as s
from fractions import Fraction as Fr
a,b,e,d,t=s.symbols('a b e d t')
def K(x,e):
    return x**2-7*x*e*s.Rational(1,2)+4*e**2
def R(x,e):
    return s.Rational(2,3)*(x**3-12*x*e**2+14*e**3)-2*x**2+4*x*e+e**2+s.Rational(1,3)*(19*x-31*e)-2
def vanishes(p):
    assert not s.cancel(p),p
H,E=s.symbols('H E')
def triple(p):
    c=s.Poly(s.expand(p),H,E)
    return c.nth(3,0)-4*c.nth(1,2)-14*c.nth(0,3)
S=a*H-e*E
L=4*H-E
c_2=triple(S**2*(S-L))+10*a-16*e
canonical=triple(S*(S-L)**2)
vanishes((5*c_2-canonical)/6-2-R(a,e))
vanishes(triple(H**2*S)*triple(E**2*S)-triple(H*E*S)**2-(a*(14*e-4*a)-16*e**2))
m=a*b/(4*e)
n=m-e
dd=(7*a*b/4+7*e**2-4*e*(a+b))/n
c=4*a-7*e-dd
vanishes(e*n*c-b*K(a,e))
vanishes(dd-(7*e-16*e**2/a-4*e**2*c/(a*b)))
M0=a*dd*(e-1)/(2*e)
vanishes(K(a,e)-M0 - ((a-3*e)*(a-4*e)+7*a/2-8*e+2*e*(e-1)*c/b))
vanishes(M0-n*dd*(e-1)/b-(1-n/(2*m))*M0)
G=a*K(a,e)-e*(4*a-7*e)-R(a,e)
print('G at a=3e+t:',s.expand(G.subs(a,3*e+t)))
j=s.symbols('j')
print('G at e=2+j, a=3e+t:',s.expand(G.subs(a,3*e+t).subs(e,2+j)))
T=t*(e-t)-7*(3*e+t)/2+8*e
vanishes(T+(t-(e-s.Rational(7,2))/2)**2 - (e**2-17*e+s.Rational(49,4))/4)
print('completed square holds. e=16 upper',Fr(16**2-17*16,4)+Fr(49,16))
print('first unexcluded tuple from necessary integer data alone (g=0,Rsm=0):')
for E in range(2,19):
    candidates=[]
    for A in range(3*E+1,4*E):
        if 2*(A-3*E)*(4*E-A)<=7*A-16*E: continue
        for D in range(1,7*E):
            C=4*A-7*E-D
            delta=A*(7*E-D)-16*E**2
            if C<=0 or delta<=0: continue
            B,rem=divmod(4*E**2*C,delta)
            if rem or B<=A or A*B%(4*E): continue
            N=A*B//(4*E)-E
            assert 4*N*D==7*A*B+28*E**2-16*E*(A+B)
            r=int(R(A,E))
            minM=(E*C*(N-1)-r+B-A-1)//(B-A)
            maxM=min(A*D*(E-1)//(2*E),(A-1)*(A-2)-4*E*(E-1))
            if maxM<minM: continue
            C2=4*B-7*E-D
            if E*C2*(N-1)>R(B,E): continue
            candidates.append((E,A,B,D,C,N,minM,maxM))
    if candidates:
        print(candidates[:8])
        break

assert candidates==[(18,61,99792,41,77,84528,1175,1181)]
E=17
def margin(A,E):
    return (A-3*E)*(4*E-A)-Fr(7*A,2)+8*E
data=[(A,margin(A,E),(-16*E**2-1)%A+1) for A in range(3*E,4*E+1) if margin(A,E)>0]
print('e=17, positive margins and minimum delta:',data)
for A,gap,delta in data:
    assert Fr(E-1,2*E)*delta > gap
