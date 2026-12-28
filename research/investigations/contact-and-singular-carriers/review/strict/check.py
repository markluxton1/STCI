"""Independent arithmetic verification of strict_rank.md and vertical_rank.md.
Run python3 -B check.py with SymPy 1.14. Does not use scripts from either note.
"""
import sympy as s
a,b,e,x,d,z,h,f,delta,w,k=s.symbols("a b e x d z h f delta w k")
def eq(lhs,rhs):
    assert s.factor(lhs-rhs)==0, s.factor(lhs-rhs)
def nonnegative_coeff(poly,*variables):
    p=s.Poly(s.cancel(poly),*variables)
    assert all(c>=0 for c in p.coeffs()), p
    assert p.eval(dict.fromkeys(variables,0))>0
def tr(div):
    p=s.Poly(s.expand(div),h,f)
    return sum(p.coeff_monomial(m)*v for m,v in [(h**3,1),(h**2*f,0),(h*f**2,-4),(f**3,-14)])
def S(y):return y*h-e*f
L=4*h-f
C2H=7+tr((L-h)*h**2)
C2E=4+tr((L-f)*f**2)
assert (C2H,C2E)==(10,16)
c2=tr((S(x)-L)*S(x)**2)+C2H*x-C2E*e
canonical=tr((S(x)-L)**2*S(x))
# For q=0 and a smooth connected projective surface.
pg=(c2+canonical)/12-1
h11=s.expand(c2-2-2*pg)
R=h11-2
eq(tr(S(x)**3),x**3-12*x*e**2+14*e**3)
eq(tr(S(x)**2*L),4*x**2-8*x*e-2*e**2)
eq(tr(S(x)*L**2),12*x-18*e)
eq(R,2*tr(S(x)**3)/3-2*x**2+4*x*e+e**2+(19*x-31*e)/3-2)
def C(y):return y**2-7*y*e/2+4*e**2
def A(y):return 4*y-7*e
def rank(y):return R.subs(x,y)
eq(C(x),(x-7*e/4)**2+15*e**2/16)
gram=s.Matrix([[tr(p*q*S(x)) for p in (h,f)] for q in (h,f)])
eq(gram.det(),-4*C(x))
print('Chern numbers and Gram determinant verified. R =',R)
nu=tr(h*S(a)*S(b))/4
n=nu/e
u=7*nu-tr(f*S(a)*S(b))
eq(n,a*b/(4*e)-e)
eq(u,7*a*b/4+7*e**2-4*e*(a+b))
eq(n*e*A(a)-e*u,b*C(a))
eq(n*e*A(b)-e*u,a*C(b))
G=s.expand(x*C(x)-e*A(x)-R)
eq((e*(A(b)-d)*(n-1)-rank(b)).subs(d,u/n), (G.subs(x,b)+e*u/n-(b-a)*C(b)))
eq(((e*(A(a)-d)-z)*(n-1)-rank(a)).subs(d,u/n), (G.subs(x,a)+e*u/n+(b-a)*C(a)-z*(n-1)))
# Cubic part of G minus 4e^3 factors over the entire domain x>=3e.
cubic=s.expand(G-2*(x-e)*(x-3*e)+(19*x-31*e)/3-2)
eq(cubic-4*e**3,(x-4*e)**2*(2*x-5*e)/6)
i,j=s.symbols('i j')
nonnegative_coeff((G-(cubic-4*e**3)-1).subs(x,3*e+i).subs(e,2+j),i,j)
eq(h11.subs(x,4*e),20*e**3-15*e**2+15*e)
eq(8*e**2*(3*e-1)-h11.subs(x,4*e),e*(4*e**2+7*e-15))
print('Strict inequalities and positivity established by coefficient and square decomposition.')
N=n.subs(b,a)
U=u.subs(b,a)
v=U-N*d
eq(N*e*(A(a)-d),a*C(a)+e*v)
eq((N-w)*(e-w/2)-e,e*(N-1)-e*w-w*(N-w)/2)
eq(1/k-(1-(k-1)/2),(k-1)*(k-2)/(2*k))
eq(3*U-e*A(a),7*(3*a-4*e)*(a-4*e)/4)
eq(4*U,7*(a-(16+s.sqrt(60))*e/7)*(a-(16-s.sqrt(60))*e/7))
assert 16+s.sqrt(60)>s.Rational(70,3)
La=U*(N-U/A(a))/2
eq(s.diff(La,a),(s.diff(U,a)*(N-2*U/A(a))+U*s.diff(N,a)+U**2*s.diff(A(a),a)/A(a)**2)/2)
eq(N.subs(a,10*e/3),16*e/9)
eq(s.diff(U,a).subs(a,10*e/3),11*e/3)
eq((11*e/3)*(16*e/9-2*e/3)/2,55*e**2/27)
eq(s.diff(G,x),(x-3*e)*(x-4*e)+4*x-8*e-s.Rational(19,3))
nonnegative_coeff((55*e**2/27-(8*e-s.Rational(19,3))).subs(e,j+3),j)
eq(G.subs(x,4*e)-La.subs(a,4*e),6*e**2-15*e+2)
nonnegative_coeff((6*e**2-15*e+2).subs(e,j+3),j)
assert (N.subs({a:8,e:2}),U.subs({a:8,e:2}),G.subs({x:8,e:2}))==(6,12,28)
assert not [(i,j) for i in s.divisors(5) for j in s.divisors(5) if i+j==3]
assert all(w0*(6-w0)/2<=2*w0 for w0 in range(2,6))
print('Vertical loss per fiber, interval, derivative bounds, and e=2 divisor test verified.')
# Repeated multiplier fibers. S is a count of simple attachment zeros.
alpha,N,rho,sum_inv=s.symbols("alpha N rho sum_inv")
sum_j=alpha*N*sum_inv
raw=sum_j-(e-rho)*alpha-rho+(e+1-rho)*(alpha-1)
eq(raw,sum_j-e+alpha-1)
eq(raw-alpha*(N*sum_inv-e),(e+1)*(alpha-1))
eq((alpha*(N*(e-w/2)-e)).subs(N,n-w),
   alpha*e*(n-1)-alpha*e*w-alpha*w*(n-w)/2)
nonnegative_coeff((2*alpha-(5*alpha/2-3*(alpha-1))).subs(alpha,i+2),i)
print('Repeated-fiber compensation and the refined e=2 estimate verified.')
# Auxiliary extension in attachments.md for simple fibers, arbitrary horizontal multiplicity.
m,r,c,defect,l,q=s.symbols('m r c defect l q')
k0=N*(m-r)+r+defect
eq(k0-m,(N-1)*(m-r)+defect)
eq(k0.subs(defect,(N-1)*r-N*c),N*(m-c))
B=m*(N-1)-N*(k-m)/2
eq(B.subs(k,N*(m-c)),(N**2*c-(N-1)*(N-2)*m)/2)
eq(B.subs(k,k0.subs(defect,0)),r*(N-1)-(N-1)*(N-2)*(m-r)/2)
eq(B.subs({m:e,k:e+w}),N*(e-w/2)-e)
target=(N**2*c-(N-1)*(N-2)*r)/2
eq(target.subs(c,r*(q-r)/q).subs(q,N*r/l),r*(N-1)-N*r*(l-1)/2)
eq(N*r/l-r-(r*(N-1)-N*r*(l-1)/2),N*r*(l-1)*(l-2)/(2*l))
support=9*r**2/(8*(r-c))-r
eq(support-target,(2*(r-c)*N-3*r)**2/(8*(r-c)))
eq(support.subs(c,5*r/8),2*r)
eq(support.subs({r:2,c:s.Rational(4,3)}),s.Rational(19,4))
eq((r-(2*r+1)/4)-3*r/8,(r-2)/8)
print('Auxiliary simple-fiber attachment identity reductions and Du Val inequalities verified.')
# Repeated vertical fibers, no transversality hypotheses when the next coefficients suffice.
eq(B.subs(k,N*(m-1)+l),N-1-N*(l-1)/2+(m-1)*(N-1)*(1-N/2))
eq(N/l-1-(N-1-N*(l-1)/2),N*(l-1)*(l-2)/(2*l))
eq(B.subs(k,N*m),-m*(N-1)*(N-2)/2)
eq(N*(j*(m-1)+alpha)/j,N*(m-1)+N*alpha/j)
eq((N*(m-1)+l-m).subs(N,5),4*(m-1)+(l-1))
print('Collision restriction, reciprocal estimate and parity identity verified.')
