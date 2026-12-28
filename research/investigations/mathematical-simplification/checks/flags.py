"""Exact column determinant and Taylor coefficient checks for the sextic flags."""
from math import comb
import sympy as s

a=s.symbols("a")
cols=sorted((3*i+4*j,i,j) for i in range(5) for j in range(5))
assert [w for w,i,j in cols[:10]]==[0,3,4,6,7,8,9,10,11,12]
def jet(i,j):
    return s.Matrix([sum(comb(2*i+3*j,k-h)*comb(i+j,h)*a**h for h in range(min(k,i+j)+1)) for k in range(9)])
M=s.Matrix.hstack(*(jet(i,j) for w,i,j in cols[:9]))
N=M[:,:-1].row_join(jet(0,3))
p=s.Poly(M.det(method='domain-ge'),a)
q=s.Poly(N.det(method='domain-ge'),a)
assert p.all_coeffs()==[7,26,60,110,175,252,336,420,504,364,245,150,80,34,9,0,0,0]
print("p",s.factor(p.as_expr()))
print("q",s.factor(q.as_expr()))
for mod in (None,17):
    polys=[s.Poly(f,a,modulus=mod) for f in (p.as_expr(),q.as_expr(),a**9-1,a**10-10*a+9)]
    assert [f.degree() for f in polys]==[17,17,9,10]
    gcds=[s.gcd(polys[0],f).as_expr() for f in polys[1:]]
    print("gcds",mod,gcds)
    assert gcds==[a**2,1,1]
b=(a-1)/a
def coeff(k,h,j):
    return sum(comb(h,k-l)*s.binomial(-j,l)*b**l for l in range(k+1))
for k,h,j,expected in [
    (8,8,1,(1-b)**8),
    (8,9,1,(a**9-1)/(a**8*(a-1))),
    (8,10,2,(a**10-10*a+9)/(a**8*(a-1)**2)),
    (3,4,1,(1-(1-b)**4)/b),
    (5,7,2,(a**7-7*a+6)/(a**5*(a-1)**2))]:
    assert s.cancel(coeff(k,h,j)-expected)==0
print("Five coefficient identities verified over QQ(a).")
