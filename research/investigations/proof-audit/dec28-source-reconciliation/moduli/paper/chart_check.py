"""Independent fourth-layer check via the opposite coordinate chart.

In this file x denotes the algebraic parameter rho and u the infinitesimal
normal parameter h of page 20. The initial arc maps to the opposite chart,
with m the first linear equation and Z the new transverse parameter. We
correct m by g(t)Z^2 to kill the quadratic term. The contribution from
varying t is included in the cubic coefficient. In the quadratic field,
x^(-1) = -4*x-4/3. Only the nine Cech coefficients of the answer matter.
"""
import sympy as s
r,u,x=s.symbols('r u x',nonzero=True)
for typ in (1,0):
 if typ: a,b,A,B,S,T,G=1,1,-2,-8,s.Rational(4,3),s.Rational(1,6),96+192*r
 else:a,b,A,B,S,T,G=0,x,1,0,0,1,0
 D=s.sympify(b*A-a*B)
 Sp,Tp=A/D,-a/D
 H=(a+b*r)*u-T*G*u**2
 V=(A+B*r)*u+S*G*u**2
 y=r**3+V
 w=H+s.Rational(3,2)*r*V
 def tr(P):return s.expand(P).as_poly(u).rem(s.Poly(u**4,u)).as_expr()
 iw=sum((-w/r**4)**j/r**4 for j in range(4))
 t=tr(y*iw)
 aa=tr(r*iw-t**3)
 bb=tr(iw-t**4)
 U0=aa/2
 V0=tr(-3*t*aa+2*bb)
 m=tr((A*t+B)*U0-(a*t+b)*V0)
 Z=tr(Sp*U0+Tp*V0)
 assert m.coeff(u,1)==0 and Z.coeff(u,1)==r**(-6)
 print('linear:',m.coeff(u,1),Z.coeff(u,1))
 g=s.expand(-m.coeff(u,2)*r**12)
 c=s.expand(-r**8*(m.coeff(u,3)+2*g*Z.coeff(u,2)*r**(-6)-r**2*g.diff(r)*t.coeff(u,1)*r**(-12)))
 C=[c.coeff(r,-j) for j in range(1,10)]
 if not typ: C=[s.rem(s.cancel(k*x**5)*(-4*x-s.Rational(4,3))**5,12*x**2+4*x+3,x) for k in C]
 expected=[512,-384,64,0,0,0,4,-6,2] if typ else [0,0,0,0,(16*x+12)/27,0,0,0,0]
 assert all(s.expand(k-l)==0 for k,l in zip(C,expected))
 print('class',C)
 print('det',s.Matrix(5,5,lambda i,j:C[i+j]).det())
