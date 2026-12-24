"""Symbolic checks over Q. Run with python3 -B and SymPy."""
from sympy import Matrix, Poly, expand, symbols, Rational, diff, cancel

def check(left, right):
    entries = list(left-right) if isinstance(left, Matrix) else [left-right]
    assert all(cancel(e) == 0 for e in entries), entries

def det(*v):
    return expand(Matrix.hstack(*v).det(method="berkowitz"))

x,t,u,z,a,b,c,d,theta,s = symbols("x t u z a b c d theta s")
# The residual (1,1) term and the determinant matrix for b=5.
core = (t-u)**2*(t+u)**5
check((1-z)**2*(1+z)**5,1+3*z+z*z-5*z**3-5*z**4+z**5+3*z**6+z**7)
p = Poly(core*(a+b*t+c*u+d*t*u),t,u)
coeff = Matrix(9,9,lambda i,j:p.coeff_monomial(t**i*u**j))
check(coeff[:8,:8].det(method="domain-ge"),225*a**8)
check(coeff[1:,1:].det(method="domain-ge"),225*d**8)
# Differential test for contact at least four and five.
D,H,h,h2,h3,v,w,wp,wpp = symbols("D H h h2 h3 v w wp wpp")
W = w+D*wp+D**2*wpp/2
DeltaH = D*h+D**2*h2/2+D**3*h3/6
A,K,L = 3*x, 6*x*x-3*x*H, 4*x-H
U = Matrix([1,x,x**3,x**4])
Up,Upp,Uppp = [U.diff(x,j) for j in (1,2,3)]
U2 = U.subs(x,x+D)
e2,e3 = Matrix([0,0,1,0]),Matrix([0,0,0,1])
V1 = e2+H*e3+v*Up
V2 = e2+(H+DeltaH)*e3+W*Up.subs(x,x+D)
incidence = det(U,V1,U2,V2)
formula = ((v*D*(A+D)-1)*(DeltaH/D+(2*K+3*L*D+4*D**2)*W)
           +(W-v*(1+(2*A*D+3*D**2)*W))*(K+L*D+D**2))
check(incidence,D**2*formula)
check(incidence.coeff(D,2),-h-K*(v+w))
check(incidence.coeff(D,3),-K*wp-h2/2+(A*h-L)*v-2*L*w)
check(incidence.coeff(D,4).coeff(v,1).coeff(w,1),6*x**2)
check(D*(A+D)*(2*K+3*L*D+4*D**2)-(2*A*D+3*D**2)*(K+L*D+D**2),
      6*x*x*D*D+6*x*D**3+D**4)
C4 = incidence.coeff(D,4)
p0,p1,p2,p3,p4= symbols("p0 p1 p2 p3 p4")
replacement = {w:p0-v,wp:p1+p2*v,wpp:p3+p4*v}
check(expand(C4.subs(replacement)).coeff(v,2),-6*x**2)
check((-(A*h+L)/K).subs({H:3*x/2+theta,h:Rational(3,2)}),-1/(3*x)-13/(3*(x-2*theta)))
vertical = det(U,e3+v*Up,U2,e3+W*Up.subs(x,x+D))
check(vertical.coeff(D,2),3*x*(v+w))
check(vertical.coeff(D,3),3*x*wp+v+2*w)
# The alternative center calculation in exterior square coordinates.
V = Matrix(symbols("V0:4"))
alpha,beta,betap=symbols("alpha beta betap")
A0 = det(Up,V,U,Upp)
omega = det(U,Up,Upp,Uppp)
check(omega,72*x**2)
Pdd = [(1,Upp,V),(2*beta,Up,V),(-alpha,U,Up),(betap+beta**2,U,V)]
Qdd = [(1,Up,Upp),(1,U,Uppp)]
Pp = [(1,Up,V),(beta,U,V)]
Qp = [(1,U,Upp)]
P = [(1,U,V)]
Q = [(1,U,Up)]
def wedge(left,right):
    return sum(f*g*det(a,b,c,d) for f,a,b in left for g,c,d in right)
check(wedge(Pp,Qp),A0)
check(wedge(Q,Pdd),-A0)
check(wedge(P,Qdd),-A0)
check(wedge(Qp,Pdd),2*beta*A0)
check(wedge(Pdd,Pdd),2*alpha*A0)
check(wedge(Qdd,Qdd),2*omega)
plane = Matrix([-2*x**3,x**3/2+3*x*x,-3*x/2-1,1])
center = Matrix([x+2,4*x,8*x**2,4*x*x*(x+2)])
check(plane.dot(U),0)
check(plane.dot(Up),0)
check(plane.dot(center),0)
check(center.diff(x),-8*U/(x*(2-x))+(2/x+1/(2-x))*center)
for indices in [[1,2,3],[1,3,4]]:
    leading=Matrix([[j,-j/(j-c),j*(j-1)] for j in indices])
    assert cancel(leading.det()*((indices[0]-c)*(indices[1]-c)*(indices[2]-c))).is_nonzero
# Tangency arcs and homogeneous end of the candidate strict slope.
lam = symbols("lam")
Wnorm = Up+a*(e2+H*e3)
point=U+lam*Wnorm
Y,Z=point[2]-point[1]**3,point[3]-point[1]**4
check(Y,lam*(a-3*x*lam-lam**2))
check(Z-H*Y,-lam**2*(K+L*lam+lam**2))
point=U+lam*(Up+a*e3)
check(point[2]-point[1]**3,-lam**2*(3*x+lam))
check(point[3]-point[1]**4,lam*(a-6*x*x*lam-4*x*lam**2-lam**3))
p,j,d = -s/2,-2*theta**2*t,-2*theta*s*t
f=s*t*(t-2*theta*s)
check(s*d-2*t*t*p,f)
check(2*s*s*j-t*d,2*theta*f)
check(2*s**3*j-2*t**3*p,(t+2*theta*s)*f)
# The two quartic cones used as a characteristic control.
e1=Matrix([0,1,0,0])
check(det(U,e2,U.subs(x,t),e1),t**4-x**4)
print("Anti-diagonal, contact, center, local tangency and cone identities passed.")
