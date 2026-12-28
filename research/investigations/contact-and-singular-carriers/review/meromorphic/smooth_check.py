"""Independent symbolic inequalities and enumeration using b as the bounded integer."""
import sympy as S
from fractions import Fraction as Q
x,y,t,e,u=S.symbols('x y t e u')
def vanishes(p): assert not S.cancel(p)
def nonnegative(p):
    p=S.Poly(S.expand(p),u)
    print(p.as_expr())
    assert all(c>=0 for c in p.all_coeffs())
y=4*(t+1)/x
a=e*x
b=e*y
n=e*t
K=a**2-7*a*e/2+4*e**2
R=(2*(a**3-12*a*e**2+14*e**3)+19*a-31*e)/3-2*a**2+4*a*e+e**2-2
d=(7*a*b/4+7*e**2-4*e*(a+b))/n
c=4*a-7*e-d
J=a*K-e*c-R
A0=2-4*e+a/2+a*d/2-a*d/(2*e)
Amax=(a-1)*(a-2)-4*e*(e-1)-A0+2*e*c/b
vanishes(Amax-K*(1+2/t))
D=x*x-7*x/2+4
h=x*x/4-1
j=(2*x**3-21*x**2+72*x-56)/(6*D)
q=(2*x**2-4*x-1)/D
w=(19*x-31)/(3*D)
L=e*j+q-1-w/e+2/(e**2*D)
vanishes(J/K-(L+1-y/t))
T=10*h-3*(x+2)/e
rhs=2*e/(3*x)*(10+h-t-T/t)+4/x
vanishes((L-rhs)-((b-a)+J/K-(5*(b-a)/6+1)*Amax/K))
for v in (j-S.Rational(1,2),q-2,S.Rational(6,5)-w):
    nonnegative((v*D).cancel().subs(x,7+u))
line=9*x/5-S.Rational(5,2)
sq=(T.subs(e,4)-line**2).expand()
assert sq.coeff(x,2)<0 and sq.subs(x,3)>0 and sq.subs(x,7)>0
print('endpoint margins',sq.subs(x,3),sq.subs(x,7))
m=S.Rational(2,3)*(h+10-2*line)
P0=x*D*j-D*m
Q0=4*P0+x*D*(q-1-w/4)-4*D
vanishes(x*D*(L-e*m/x-4/x)-(e-4)*P0-Q0 - x*D*w*(S.Rational(1,4)-1/e)-2*x/e**2)
for poly in (P0,Q0):
    p=S.expand(S.cancel(poly).subs(x,u+4))
    print(p)
    assert p.coeff(u,3)>0 and p.coeff(u,4)>0
    low=p.subs(u**4,0).subs(u**3,-u**2)
    assert S.discriminant(low,u)<0 and low.coeff(u,2)>0
    print('lower quadratic',low,'discriminant',S.discriminant(low,u))
rows=[]
survivors=[]
for E in (2,3):
    for A in range(3*E,7*E):
        # d>=1 implies c<=4a-7e-1, denominator a(7e-d)-16e^2 is a positive integer.
        Bmax=4*E*E*(4*A-7*E-1)
        for B in range(A+1,Bmax+1):
            if A*B%(4*E):continue
            N=A*B//(4*E)-E
            D,rem=divmod(7*A*B+28*E**2-16*E*(A+B),4*N)
            if rem or D<1:continue
            C=4*A-7*E-D
            rows.append((E,A,B,D,C,N))
            K=Q(2*A*A-7*A*E+8*E*E,2)
            assert K*B==E*C*N
            # Raw rank from adjunction
            C3=A**3-12*A*E*E+14*E**3
            C2L=4*A*A-8*A*E-2*E*E
            CL2=12*A-18*E
            c2=C3-C2L+10*A-16*E
            ks=C3-2*C2L+CL2
            rank=Q(5*c2-ks,6)-2
            # Loop genus, avoiding a prior rounding convention for the cap.
            p=(A-1)*(A-2)//2-2*E*(E-1)
            for g in range(p+1):
                alpha=2*p-2*g
                if alpha>K*(1+Q(2*E,N)):continue
                if E*C*(N-1)<=rank+min(B-A,Q(5*(B-A),6)+1)*alpha:
                    survivors.append((E,A,B,D,C,N,g,alpha))
print('rows',len(rows),'survivors',survivors)
assert len(rows)==24 and survivors==[(2,8,14,4,14,12,1,32),(2,8,14,4,14,12,2,30)]
