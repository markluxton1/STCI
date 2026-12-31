import sympy as s
r,f,u,x=s.symbols('r f u x')
# set r=1. y=1+2u, w=1+3u+x. F'=V'-f rho U'
y=1+2*u;w=1+3*u+x
# Vi=(1/w-rho**3)/2 Ui=1/w-rho**4-3*rho*Vi
F=s.expand((w**2-y**3)*y*(1+3*f)-2*f*(w**3-y**4))
# solve for x=f*u+B u²+C u³+D u⁴
H=f*u
for k in range(2,5):
 v=s.factor(-s.expand(F.subs(x,H)).coeff(u,k)/F.coeff(x,1).subs(u,0))
 print(k, v)
 H+=v*u**k
