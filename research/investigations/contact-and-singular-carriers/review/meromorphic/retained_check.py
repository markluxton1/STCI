"""Independent algebra in the local retained-cycle estimate and global strict sign."""
import sympy as S
x,y,e,a,b,n,q,mu,r,p,z,u,v,c,d=S.symbols('x y e a b n q mu r p z u v c d')
def check(t):
    assert not S.cancel(t),t
def positive(t):
    t=S.Poly(S.cancel(t),x,y)
    print(t.as_expr())
    assert all(coef>=0 for coef in t.coeffs()) and t.coeff_monomial(1)>0
def orthant(t):
    positive(t.subs(a,3*e+x).subs(e,2+y))
# u=positive, v=negative, z=radical; p=geometric genus of suspension.
check((v-u-2*p-1)+(2*p-u-z)+2*(u+v+z-(n-1)*mu)+(mu-r+1-z) -
      (3*v-((2*n-3)*mu+r)))
K=a*a-7*a*e/2+4*e*e
M=(a-1)*(a-2)-4*e*(e-1)
R=(2*(a**3-12*a*e**2+14*e**3)+19*a-31*e)/3-2*a*a+4*a*e+e*e-2
G=a*K-e*(4*a-7*e)-R
theta=S.Rational(2,3)-1/n
check((b-a)-theta*(b-3*e) - ((b-a)/3-2*(a-3*e)/3+(b-3*e)/n))
check(4*(a*b/(4*e)-e)-3*(b-3*e) - ((a-3*e)*b/e+5*e))
# q as in (3). Test the full margin directly in three disjoint ranges.
print('K-M*/3')
orthant(K-M/3)
for A,Q in [(3*e,S.Rational(4,3)),(3*e+1,S.Rational(2,3)),(3*e+2+x,0)]:
    print('3(G-qM*)',A)
    margin=3*(G-Q*M).subs(a,A).subs(e,2+y)
    if Q==0:
        # The subtracted summand is nonnegative on the first quadrant.
        margin-=(x-y)**2*(x+y/2)
    positive(margin)
print('signs verified for all e>=2 and a>=3e')
