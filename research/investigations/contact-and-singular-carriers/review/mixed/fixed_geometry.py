"""Direct chart and local jet checks for the constant-direction argument."""
from sympy import symbols, diff, factorial, cancel, Matrix, expand

t,v,beta=symbols('t v beta')
def coeff(expr,x,n):
    return cancel(diff(expr,x,n).subs(x,0)/factorial(n))

# On the triple, the finite support parameter is x=t.
y=t**3+v
w=t**4+(3*t+1)*v/2+beta*v**2
W=y/w
a=t/w-W**3
b=1/w-W**4
vp=-3*W*a+2*b
mp=(a-vp)/2
h=-3*sum(t**(-j) for j in range(2,6))/8
assert coeff(vp,v,0)==0 and coeff(vp,v,1)==t**(-7)
assert coeff(mp,v,0)==coeff(mp,v,1)==0
assert cancel(coeff(mp,v,2)-t**(-7)*(beta+h))==0

# The fixed branch has w=t^4 and x=t exp(xi).
D,c=symbols('D c')
Q=c*D**2
xi=(1+3*t)*D+3*Q
eta=(3+t)*D+Q
def exp2(x):
    return 1+x+x**2/2
x=t*exp2(xi)
v=t**3*exp2(eta)-x**3
m=t**4-x**4-(3*x+1)*v/2
assert coeff(v,D,1)==-8*t**4
assert coeff(m,D,0)==coeff(m,D,1)==0
assert expand(coeff(m-beta*v**2,D,2)-4*t**3*(c+t*(1+2*t)*(1+3*t)-16*t**5*beta))==0
dims=[]
for d in range(6):
    H=Matrix([[int(2<=j+k<=5) for j in range(d+1)] for k in range(1,7-d)])
    dims.append(d+1-H.rank())
assert dims==[0,0,0,1,3,5]
print("chart transitions, quadratic correction and allowed q dimensions verified")
