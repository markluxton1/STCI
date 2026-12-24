"""Exact algebra and controls for the ramified-attachment proof. Run with Python -B and SymPy."""
import sympy as s
N,r,beta,tau,m,k,n,e,a,d,v=s.symbols('N r beta tau m k n e a d v')
def eq(x,y):
    assert s.cancel(x-y)==0,(x,y,s.cancel(x-y))
def positive(P,*variables):
    T=s.Poly(s.expand(P),*variables)
    assert min(T.coeffs())>=0 and T.eval(dict.fromkeys(variables,0))>0
rhs=m*(N-1)-N*(k-1)/2
target=r*(N-1)-N*(tau+r-1)/2
eq(rhs.subs(k,N*(m-r)+r+tau),target+(m-r)*(N-1-N**2/2))
eq(rhs.subs({k:N+1,m:2}),-(N-2)**2/2)
eq((r-tau)*(N-1)-target,N*(r-1-tau)/2+tau)
eq(target.subs(tau,r+1),-r)
eq(target.subs(tau,r),N/2-r)
eq((N*r/2-2*r+1)/2-(N/2-r),N*(r-2)/4+s.Rational(1,2))
# Real sign ranges and endpoint split in the last global comparison
x,i=s.symbols('x i')
A=4*a-7*e
u=7*a**2/4+7*e**2-8*a*e
n0=a**2/(4*e)-e
U=s.Rational(295,144)
L=s.Rational(385,288)
eq(u.subs(a,23*e/6),U*e**2)
eq(n0.subs(a,23*e/6),2*L*e)
assert U*L<s.Rational(11,4) and L-s.Rational(1,3)>1
positive((4*e**3-26*e/3+2-11*e**3/4).subs(e,3+i),i)
right=v*(n-v/A)/2+n*d*(e-1)
eq(s.diff(right.subs(d,(u-v)/n),v),n/2-v/A-(e-1))
eq((3*v+6*d).subs(v,12-6*d),36-12*d)
print('Local target, endpoint split, loss monotonicity, and e=2 comparison verified.')
# Exact test families with both even and odd exponent N.
# For the odd family interpolate the two opposite critical values at T=±sqrt(y).
T,y=s.symbols('T y')
def test(A,B,N,expected):
    delta,rem=s.div(s.expand(B**2-y**N),A**2,T)
    assert not rem
    degree=s.degree(A.subs(y,0),T)
    assert s.degree(B.subs(y,0),T)==s.degree(delta.subs(y,0),T)==2*degree
    disc=s.Poly(s.discriminant(delta,T),y)
    assert not disc.is_zero
    val=min(j for ((j,),c) in disc.terms() if c)
    assert val==expected and 2*val>=N*degree
    print('N =',N,'r =',degree,'discriminant valuation =',val,'lower bound =',s.Rational(N*degree,2))
for degree,p in [(2,6),(3,9),(4,15),(4,23)]:
    A=s.prod(T-j*y for j in range(degree))
    test(A,A**2+y**p,2*p,degree*(p+2*degree-2))
for N0 in (7,9,11,23):
    A=T**2-y
    B=A**2+y**((N0-3)//2)*(3*T*y-T**3)/2
    test(A,B,N0,N0+2)
