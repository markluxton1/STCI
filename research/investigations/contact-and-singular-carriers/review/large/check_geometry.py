"""Exact Q checks independent of the producer's jet and row construction.

From this directory, after a source-only replay in replay/, run with Python -B.
SymPy 1.14.0. The chart checks import the proposed jump expressions to compare
against the independently expanded transition, never to generate its input.
"""
from pathlib import Path
from itertools import combinations
import os,sys
import sympy as S
from sympy.polys.rings import ring
from sympy.polys.domains import QQ
from math import factorial
folder = Path(__file__).resolve().parent / 'replay'
os.chdir(folder)
sys.path.insert(0,str(folder))
import mixed

def eq(x,y=0):
    assert S.cancel(x-y)==0, (x,y)

def truncate(p):
    return p.ring.from_dict({k:c for k,c in p.items() if k[0]<=5})

def mul(*args):
    prod=args[0]
    for x in args[1:]:
        prod=truncate(prod*x)
    return prod

def pow5(x,n):
    return mul(*([x.ring.one]+[x]*n))

def coefficient(p,n):
    return sum(S.Rational(c)*S.prod(v.as_expr()**d for v,d in zip(p.ring.gens[1:],k[1:]))
               for k,c in p.items() if k[0]==n)
def chart(theta):
    # Exact Laurent polynomials, degree at most 5 in the normal variable l.
    R,l,z,f,g,h,J,fu,s1,s2,s3,gu,t1,t2,hu,u1,ju = ring(
        'l,z,f,g,h,J,fu,s1,s2,s3,gu,t1,t2,hu,u1,ju',QQ)
    zi = R.from_dict({(0,-1)+(0,)*14:QQ.one})
    Y = z**3+l
    V = (QQ(3,2)*z-theta)*l+f*l**2+g*l**3+h*l**4+J*l**5
    inv = zi**4*sum(pow5(-V*zi**4,k) for k in range(6))
    assert mul(inv,z**4+V)==1
    W = mul(Y,inv)
    alpha = (z*inv-pow5(W,3))/2
    L = truncate(2*inv-2*pow5(W,4)-6*mul(W,alpha))
    Q = z**7*(alpha+theta*L)
    assert coefficient(W,0)==1/S.Symbol('z') and coefficient(z**7*L,1)==1
    residual=Q
    for i,series in enumerate([[fu,s1,s2,s3],[gu,t1,t2],[hu,u1],[ju]],2):
        # Ordinary Taylor expansion in the actual upstairs base coordinate.
        residual-=mul(pow5(z**7*L,i),
                      sum(b*pow5(W-zi,k)/factorial(k) for k,b in enumerate(series)))
    jumps = mixed.expressions(S.sympify(Path('constant_'+str(theta)+'.txt').read_text()))
    for n,base,top,jump in zip([2,3,4,5],[f,g,h,J],[fu,gu,hu,ju],jumps):
        eq(coefficient(residual,n),base.as_expr()-top.as_expr()+jump)
    print("direct chart and four jumps passed, theta",theta)

for theta in [0,1]:chart(theta)
z,t,x,y,r,u,v,f,g,h,j,w,m,n = S.symbols('z t x y r u v f g h j w m n')
cols=S.Matrix([[f,0,0,0,0,0],[g,f,0,0,0,0],[h,g,f,0,f**2,0],
               [j,h,g,f,2*f*g,f**2]])
eq(cols.extract([1,2,3],[0,1,4]).det(),f**3*j-3*f**2*g*h+2*f*g**3)
eq(cols.extract([2,3],[0,1]).det(),h**2-g*j)
eq(cols.extract([1,2],[0,1]).det(),g**2-f*h)
print("critical minors passed")
delta=z*(z+2)
beta=z**4+8*z+16
i2=-3/(8*z**2)+3/(4*z**3)-3/(2*z**4)+3/z**5
for a in [4,5]:
    for theta in [0,1]:
        i=i2 if theta else -3/(8*z**2)
        K=S.Matrix([[S.expand(z**b*i).coeff(z,-k) for b in range(a+1)]
                    for k in range(1,7-a)])
        assert K.rank()==6-a
        if theta: polys=[delta*z**e for e in range(a-2)]+[beta*z**e for e in range(a-3)]
        else: polys=[z**e for e in range(2,a+1)]+([S.Integer(1)] if a==5 else [])
        B=S.Matrix([[S.expand(q).coeff(z,k) for q in polys] for k in range(a+1)])
        assert B.rank()==a+1-K.rank() and (K*B).is_zero_matrix
print("second coefficient kernels passed")
def upper(poly,degree):return S.cancel(z**degree*poly.subs(z,1/z))
def jets(poly,degree):return [S.expand(S.diff(upper(poly,degree),z,k).subs(z,-r)/factorial(k)) for k in range(3)]
D0=r*(2*r-1)
B0=1-8*r**3+16*r**4
X=-D0*(24*r**2-64*r**3)+B0*(1-4*r)
Y=-B0*D0+r*X
alpha=64*r**6-96*r**5+48*r**4-8*r**3+12*r*r-6*r+1
jet4=jets(D0**2*beta+delta*(X+Y*z),4)
eq(jet4[0]);eq(jet4[1]);print("mixed degree-four triple coefficient",S.factor(jet4[2]))
assert S.cancel(jet4[2]/alpha) in (-1,1)
A=(1+r*z)**2*(16+(2*v-24+4*(1-4*r)*u)*z+v*z**2+(6-8*r-(1-2*r)**2*u)*z**3)
eq(S.expand(A*i2).coeff(z,-1))
jet5=jets(A,5)
eq(jet5[0]);eq(jet5[1])
eq(jet5[2],-(16*r**3-4*r+1)*u+r*(2*r-1)*v-16*r**3-24*r**2-8*r+6)
param={u:6-24*r+r*(2*r-1)*x,v:40-40*r-192*r**2+(16*r**3-4*r+1)*x}
eq(jet5[2].subs(param))
assert S.gcd(16*r**3-4*r+1,r*(2*r-1))==1
assert S.gcd(1-4*r,(1-2*r)**2)==1
eq(A.subs(param).subs({r:0,x:-42}),16-4*z-2*z**2)
print("mixed upper-chart substitutions passed")

# Read equations produced by the replay, without relying on its string parser.
def terms(q):
    names='x y w t m n r u v'
    variables={a:S.Symbol(a) for a in names.split()}
    # Every printed term is a single rational times a monomial.
    return sum(S.prod(variables[b.split('^')[0]]**int(b.split('^')[1] if '^' in b else 1)
                     if b[0].isalpha() else S.Rational(b) for b in line.lstrip('-').split('*'))*
               (-1 if line.startswith('-') else 1)
               for line in q.replace('-','+-').split('+') if line)
def readideal(name,index):
    line=Path(name).read_text().splitlines()[index]
    return [terms(q) for q in line.split('ideal(')[1][:-1].split(',')]
M=S.Matrix(readideal('m43.m2',1)).jacobian([w,t,m,n])
L=[S.expand(M[:,[i,j]].det()) for i,j in combinations(range(4),2)]
I=S.groebner(L,x,y,domain=S.QQ)
assert I==S.groebner([(x-4)**2,(x-4)*(y-4),(y-4)**2],x,y,domain=S.QQ)
print("rank-drop ideal of linear equations",I)
Phi=(x+2*y+6)*(x**2-2*x*y+4*y**2-24*y+48)
assert Phi.subs({x:4,y:4})==0
for k,q in enumerate(readideal('rank43clean_12.m2',3)):
    eq(q.subs({x:4,y:4}))
    assert S.rem(q,Phi,x)==0,k
print("all divided minors and special point passed")

A=16-4*z-2*z*z
D=z-2
Y=z**3+A*D*t
W=z**4+(3*z/2-1)*A*D*t + A*D**2*(-S.Rational(3,4)*t**2-
    S.Rational(1,4)*t**3-S.Rational(3,16)*t**4-S.Rational(3,16)*t**5)
F=(W**2*z+4*W**2-4*W*Y*z-16*W*Y-24*W*z**3-16*W*z**2+256*W*z-256*W
   -Y**3+40*Y**2*z-32*Y**2+48*Y*z**3-400*Y*z**2+640*Y*z-256*Y
   +144*z**5-384*z**4+256*z**3)
F=S.expand(F)
assert all(F.coeff(t,k)==0 for k in range(6))
print("displayed quintic is zero through order five, coefficient of order six",S.factor(F.coeff(t,6)))
