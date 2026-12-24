"""Independent symbolic checks of vertical contacts, slope manipulations, local controls."""
from sympy import symbols, expand, cancel, Matrix, diff, resultant, Poly

def check(a,b):
    assert cancel(a-b)==0,(a,b)

x,y,u,t,a,c,s,j,p,g,q=symbols("x y u t a c s j p g q")
A,B,f,R,J=symbols("A B f R J")
P=A-3*x*u-u*u
Q=B-6*x*x*u-4*x*u**2-u**3
eps=symbols("eps")
for h in [1,3,4]:
    expected={1:1,3:3*x*x+(3*x*a+a*a),4:4*x**3+(6*x*x*a+4*x*a*a+a**3+eps)-eps}[h]
    check(((x+a)**h-x**h)/a,expected)
check(diff(Q,u).subs(u,a)/diff(P,u).subs(u,a),2*(x+a)-a*(2*x+a)/(3*x+2*a))
# The two secant residuals in the quotient plane.
X,Y,T,V=symbols("X Y T V")
def sec(k,x,y):
    return cancel((x**k-y**k)/(x-y))
st=X+T
ss=X*X+X*T+T*T
P1=sec(3,X,Y)-sec(3,X,T)
P2=sec(3,T,V)-sec(3,X,T)
Q1=sec(4,X,Y)-sec(4,X,T)
Q2=sec(4,T,V)-sec(4,X,T)
check(P1,(Y-T)*(st+Y))
check(Q1,(Y-T)*(Y**2+st*Y+ss))
check(P1*Q2-P2*Q1,(Y-T)*(V-X)*(V-Y)*((st+Y)*(st+V)-ss))
check(((st+Y)*(st+V)-ss).subs({X:x,T:x,Y:x,V:x}),6*x*x)
# Eliminate a residual generator and confirm the leading lengths.
D=3*x*x+A
E=B-x*A
check(Q-(E-D*u),(x+u)*P)
check(resultant(-P,Q,u),E**2+3*x*D*E-A*D**2)
check(Q.subs({A:f*a/p,B:f*(c+3*x*a)/(2*p)})-
      (f*(c-x*a)/(2*p)-(2*x+u)*u**2),2*x*P.subs(A,f*a/p))
def v(poly):
    return min(i[0] for i,coeff in Poly(expand(poly),t).terms())
norm=E**2+3*x*D*E-A*D**2
for m in [1,2,5]:
    assert v(norm.subs({x:t**m,A:t**m,B:t**(2*m)}))==3*m
    assert v(norm.subs({x:t**m,A:t**m,B:t**m}))==2*m
    a0=t**m
    assert v(norm.subs({x:1+t,A:3*x*a0+a0**2,
             B:6*x*x*a0+4*x*a0**2+a0**3+t**(3*m)}))==3*m
# Residual osculation and the endpoint vector under the low-degree hypothesis.
K=s*t*(t*a-s*c)
check(s**3*(2*R*j+t*c*c*J)-t**3*(2*R*p+s*a*a*J),
      (2*s**3*j-2*t**3*p)*R-(s*c+t*a)*K*J)
p0=-s*a*a*J/(2*R)
j0=-t*c*c*J/(2*R)
d0=-s*t*a*c*J/R
check(s*d0-2*t*t*p0,a*K*J/R)
check(2*s*s*j0-t*d0,c*K*J/R)
check((d0/p0).subs({s:1,t:x})+x*x,x*x+2*x*c/a)
check(((j0+t*d0)/p0).subs({s:1,t:x})+x**3,x*(x+c/a)**2)
print("Vertical contacts, model lengths and residual osculation identities passed.")
