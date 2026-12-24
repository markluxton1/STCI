"""Exact checks for horizontal_derivatives.md. Run python -B horizontal_derivatives.py with SymPy 1.14."""
import sympy as sy

def match(x,y):
    assert sy.cancel(x-y)==0,sy.factor(x-y)

def positive(x,*variables):
    expr=sy.Poly(sy.expand(x),*variables)
    assert min(expr.coeffs())>=0 and expr.eval(dict.fromkeys(variables,0))>0,expr

N,n,e,m,k,r,l,tau,alpha=sy.symbols('N n e m k r l tau alpha')
B=m*(N-1)-N*(k-m)/2
C=(N-1)*(N-2)
match(2*B.subs(k,N*m),-m*C)
match(2*(alpha*N/l-1-alpha*B.subs(k,N*(m-1)+l)),
      2*(alpha-1)+alpha*(m-1)*C+alpha*N*(l-1)*(l-2)/l)
match(B.subs(k,N*(m-r)+r+tau),r*(N-1)-(m-r)*C/2-N*tau/2)
match(r*(N-1)-r*C/2,r*(N-1)*(4-N)/2)
match(N*r/l-r-B.subs(k,N*(m-r)+r*l),r*N*(l-1)*(l-2)/(2*l)+(m-r)*C/2)
print('Local surpluses in the smooth, simple-root, small gradient and marked A cases verified.')

d,d0,d1,e0,e1,A,u,w,v,z,s,Lambda=sy.symbols('d d0 d1 e0 e1 A u w v z s Lambda')
charge=2*d0*(e0-1)+2*(v-d1)+(A-7)*e1+(e+1)*d1-(A-d)*e1
match(charge,2*d0*e0+2*v+d*e1+e*d1-2*d0-d1-7*e1)
match(charge.subs({v:d1*e0}).subs({d0:d-d1,e0:e-e1}).subs({d1:s*d,e1:z*e}),
      e*d*(2-z+s)-2*(d-s*d)-s*d-7*z*e)
match(charge.subs({v:d0*e1}).subs({d0:d-d1,e0:e-e1}).subs({d1:s*d,e1:z*e}),
      e*d*(2-s+z)-2*(d-s*d)-s*d-7*z*e)
match(B.subs({m:e,k:e+w,N:n-w}),e*(n-1)-e*w-w*(n-w)/2)
match(w*(n-w)+(w-Lambda)**2,w*(n-2*Lambda)+Lambda**2)
match(((u-n*d)*(n-2*Lambda)+(A-d)*Lambda**2).subs(A,u/Lambda),
      u*(n-Lambda)-n*d*(n-2*Lambda)-d*Lambda**2)
print('Weighted discriminants, derivative degrees and variance decomposition verified.')

a,i,j=sy.symbols('a i j')
u0=7*a*a/4+7*e*e-8*a*e
n0=a*a/(4*e)-e
A0=4*a-7*e
match(A0*n0-9*u0,(a-4*e)*(28*e**2-27*e*a+2*a*a)/(2*e))
# The quadratic in a/e is negative throughout [3,4].
assert max(28-27*x+2*x*x for x in (3,4))<0 # convex on the closed interval
variance=(n-Lambda-N)**2+(e-1)*(C-n)
minimum=sy.factor(variance.subs(N,(2*(n-Lambda)+3*(e-1))/(2*e)))
match(minimum,(e-1)*((2*(n-Lambda)-3)**2-e*(4*n+1))/(4*e))
match(variance-minimum,(2*e*N-2*(n-Lambda)-3*(e-1))**2/(4*e))
low=(16*n/9-3)**2-e*(4*n+1)
positive(sy.diff(low,n).subs(n,16*e/9+i).subs(e,2+j),i,j)
positive(low.subs(n,16*e/9).subs(e,7+i),i)
positive(low.subs(n,3*e).subs(e,2+i),i)
assert not [(E,b) for E in range(2,7) for b in range(1,E//3+1) if b*b%E==0]
print('Squared deviations cover every local deficit using exact minima and positive coefficients.')

U=sy.Rational(295,144)
T=sy.Rational(385,144)
match(u0.subs(a,23*e/6),U*e**2)
match(n0.subs(a,23*e/6),T*e)
assert U*T<sy.Rational(11,2) and sy.Rational(7,9)*T>2 and T>sy.Rational(7,3)
match(u*(n-Lambda)+u*(2*e-n+2*Lambda),u*(2*e+Lambda))
assert 12*(6-sy.Rational(2,3))==64 and max(64-42,64-12)<56
print('Both degree intervals and e=2 with positive movement or nonreduced horizontal verified.')

# Independent discrete controls, supplementary to the uniform sign checks above.
from fractions import Fraction as F
count=0
for E in range(2,201):
    for X in range(3*E,4*E+1):
        N0=F(X**2,4*E)-E
        U0=F(7*X**2,4)+7*E*E-8*X*E
        if U0<0 or N0.denominator!=1:
            continue
        AA=4*X-7*E
        LL=U0/AA
        R=F(2,3)*(X**3-12*X*E**2+14*E**3)-2*X**2+4*X*E+E**2+F(19*X-31*E,3)-2
        G=X*(X*X-F(7*X*E,2)+4*E*E)-E*AA-R
        assert (2*(N0-LL)-3)**2>E*(4*N0+1)
        if E>=3:
            assert 2*G>U0*max(N0-LL,2*E+LL)
        else:
            assert G==28
        count+=1
print(count,'admissible numerical pairs checked for 2 <= e <= 200. No global pair existence inferred.')
