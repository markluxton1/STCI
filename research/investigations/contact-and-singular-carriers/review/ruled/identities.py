"""Exact local identities for the ruled note and degree-four alternative. Run with python3 -B."""
from sympy import Matrix, symbols, expand, diff, Rational

def equal(x, y):
    entries = list(x-y) if isinstance(x, Matrix) else [x-y]
    assert all(expand(p) == 0 for p in entries), entries

def det(*v):
    return Matrix.hstack(*v).det(method="berkowitz").expand()

s,t,x,y,z,h,u = symbols("s t x y z h u")
U = Matrix([1,t,t**3,t**4])
D = [U, *[U.diff(t,k) for k in (1,2,3)]]
_,Up,Upp,Uppp = D
equal(det(*D),72*t**2)
line = Matrix([1,t,(x*x+x*y+y*y)*t-x*y*(x+y),
               (x**3+x*x*y+x*y*y+y**3)*t-x*y*(x*x+x*y+y*y)])
for v in [x,y]:
    equal(line.subs(t,v), U.subs(t,v))
equal(line.subs(y,x), (U+(t-x)*Up).subs(t,x,simultaneous=True) + (t-x)*Up.subs(t,x))
endpoint_line = Matrix([1,t,x**3+(t-x)*h,x**4+(t-x)*x*h])
equal(endpoint_line.subs(t,x),U.subs(t,x))
equal((z-x)*endpoint_line.subs({t:z,h:-x**3/(z-x)}).applyfunc(lambda j:j.cancel()), (z-x)*Matrix([1,z,0,0]))

V = Matrix(symbols("v0:4"))
Vp = Matrix(symbols("vp0:4"))
hp = symbols("hp")
W = V+h*Up
Wp = Vp+h*Upp+hp*Up
equal(2*det(U,V,Up,Wp)+det(U,V,Upp,W),2*det(U,V,Up,Vp)+h*det(U,V,Up,Upp))
a,c,ap,cp,p1,p2,f1,f2,p2p,f2p=symbols("a c ap cp p1 p2 f1 f2 p2p f2p")
osc = a*Upp+c*Up
oscp = ap*Upp+a*Uppp+cp*Up+c*Upp
equal(det(U,osc,Up,oscp),-72*a*a*t**2)
equal(det(U,Up,Uppp,osc)+3*det(U,Up,Upp,oscp),2*a*72*t**2)

p,q,d=symbols("p q d")
W=Matrix([0,p,d+t*t*p,q+t*d+t**3*p])
A=s*d-2*t*t*p
C=2*s*s*q-t*d
equal(A.subs({s:t,t:s,p:-q,d:-d},simultaneous=True),C)
equal(C.subs({s:t,t:s,q:-p,d:-d},simultaneous=True),A)
equal(W,p*Up+Matrix([0,0,A,(C+3*t*A)/2]).subs(s,1))
equal(U[2]*W[3]-U[3]*W[2],t**3*q)
n = Matrix([0,0,a,(c+3*t*a)/2])
np = Matrix([0,0,ap,(cp+3*t*ap+3*a)/2])
W1 = p1*Up+f1*n
W2 = p2*Up+f2*n
W2p = p2p*Up+p2*Upp+f2p*n+f2*np
equal(det(U,W1,Up,W2),0)
equal(det(U,n,Up,Upp),3*t*(c-t*a))
equal(2*det(U,W1,Up,W2p)+det(U,W1,Upp,W2),
      2*f1*f2*det(U,n,Up,np)+(p1*f2+p2*f1)*det(U,n,Up,Upp))
print("All ruled-surface determinant and secant formula checks passed.")
