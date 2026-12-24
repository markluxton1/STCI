"""Exact checks for STCI-fivefold-trace.tex, Python 3 with SymPy. Characteristic zero."""
import sympy as s
from sympy import symbols, Rational, binomial, expand, groebner, cancel
r,A,p,t,B,u=symbols('r A p t B u')
a,b,c,d=A/2,(B+t)/4,(B-t)/2,1
R,S=a+b*r,c+d*r
W=R+r*S/2
V=W+r*S
f,h=S/r**3,V/r**4
J=-W/r**5
def x2(n):
    return binomial(n,2)*f**2-n*n*f*h+binomial(n+1,2)*h**2
u2=(h**2-x2(3))/(2*r**3)
v2=(2*h**2+x2(4)-3*(3*h**2-2*f*h))/r**4
T=expand(r**6*(-c*u2+a*v2))
P=expand(r**7*(R*v2-S*u2+J*(a*S-c*R)/r**6))
X,Y,Z=[8*P.coeff(r,-i) for i in (1,2,3)]
Delta=a*d-b*c
g=r-p
phi= -sum(P.coeff(r,i)*r**i for i in (0,1))-X/(8*g)
assert expand(P+phi+X/(8*g)-sum(P.coeff(r,-i)*r**(-i) for i in (1,2,3,4,5)))==0
# Triple gluing, with p finite and d normalized to 1.
assert expand(X-(A+t**2-3*B*t+5*B**2))==0
assert expand(Y-B*(4*A+t**2+2*B**2))==0
assert expand(Z-A*(A+t**2+3*B*t+5*B**2))==0
assert cancel(phi+3*(r+2*B-t)/8+X/(8*g))==0
eqs=[p*X-Y,Z-p*Y]
# Lift r^i e^3 and X^(2-i) e'^3. After the twist take the socle residue.
for i in range(3):
    test=g**2*(Delta*(5*h+(2-i)*r*J)+3*T)+3*g*cancel(g*phi)/r
    eqs.append(16*expand(test).coeff(r,-1-i))
# X != 0 encodes the actual order-one pole.
basis=groebner(eqs+[u*X-1],u,A,p,t,B,order="lex",domain=s.QQ)
expected=[6*B**2*u-1,A-B**2,p-B,t]
assert all(basis.reduce(f)[1]==0 for f in expected)
assert all(cancel(f.subs({A:B**2,p:B,t:0,u:1/(6*B**2)}))==0
           for f in eqs+[u*X-1])
print("Moving direction:",[s.primitive(f.as_expr())[1] for f in basis.polys])

# Normalize the nonzero B to 1. Use a formal weight variable eps.
e,m,eps=symbols("e m eps")
special={A:1,B:1,t:0,p:1}
U=(R*eps*e+b*eps**2*m/Delta).subs(special)
V0=(S*eps*e+d*eps**2*m/Delta).subs(special)
y,w=r**3+V0,r**4+U+3*r*V0/2
cubic=(y-r**3)+(y**3-r*w**2)-2*(y**2-r**2*w)+(1+r-y-w)*(r*y-w)
trunc=sum(expand(cubic).coeff(eps,j) for j in range(3))
assert expand(trunc-2*(r**3-1)*((r-1)*m+3*r*(r+1)*e**2/8))==0
assert cancel(trunc.subs(m,phi.subs(special)*e**2))==0
print("The cubic vanishes through order two.")

# Constant direction. Check the general transition before normalization.
a,c=symbols("a c")
f,h=c/r**3,(a+3*r*c/2)/r**4
u2=(h**2-x2(3))/(2*r**3)
v2=(2*h**2+x2(4)-3*(3*h**2-2*f*h))/r**4
assert expand(r**7*(a*v2-c*u2)-3*(2*a+c*r)*(4*a*a+c*c*r*r)/(8*r**5))==0

# Directly compose the two lifts using m of weight 2. No cubic jet is used.
def trunc(f):
    poly=expand(f)
    return sum(poly.coeff(eps,j)*eps**j for j in range(5))

U=e*eps
V0=2*e*eps+m*eps**2
w=r**4+U+3*r*V0/2
iw=trunc(sum((-(w-r**4)/r**4)**j for j in range(5))/r**4)
xp=trunc((r**3+V0)*iw)
xp2=trunc(xp*xp)
ep=trunc((r*iw-trunc(xp2*xp))/2)
mp=trunc(2*iw+trunc(xp2*xp2)-3*r*trunc(iw*xp)-2*ep)
assert mp.coeff(eps,1)==0
prod=trunc(mp*ep)
cube=trunc(trunc(ep**2)*ep)
# Only the constant and linear terms of the coefficients matter.
def power(i):
    return r**(-i)+i*r**(1-i)*xp.coeff(eps,1)*eps
sinf=trunc(power(6)*prod-3*sum(power(i) for i in range(1,5))*cube)
change=trunc((r**20+5*r**16*(1+3*r)*e*eps)*sinf-e*m*eps**3)
assert all(change.coeff(eps,i)==0 for i in range(4))
g=r*(1-r)
phi=3/g
socle=cancel(g**2*change.coeff(eps,4).subs({m:phi,e:1}))
assert cancel(socle-(r-1)*(9*r**6+4*r**5+9*r**4-4*r**3-2*r**2+2)/(2*r**7))==0
assert expand(socle).coeff(r,-1)==-Rational(5,2)
print("Constant direction: mixed product residue -5/2.")
