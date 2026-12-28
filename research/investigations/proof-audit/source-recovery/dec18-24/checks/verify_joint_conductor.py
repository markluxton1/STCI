"""Exact checks for the two-end conductor calculations. Python 3 and SymPy."""
from itertools import product
import sympy as S

z,x,y,w=S.symbols('z x y w')
F=z*(z**2*y-x**3)-w*(y**3-x*w**2)+x**2*y**2-z**2*w**2
G=(x**2+y*w)*(z**2*y-x**3)+(y**2+z*x)*(y**3-x*w**2)
U=z**2*w+y**3
V=y**2*w**2-z*y**3-x*z**2*y+x**4+x**2*y*w+z*x*w**2
assert S.expand(y**2*U-x*V-G)==0
rev=dict(zip((z,x,y,w),(w,y,x,z)))
assert S.expand(G.xreplace(rev)+G)==S.expand(F.xreplace(rev)-F)==0
assert min(i+j for (i,j),c in S.Poly(G,x,y).terms())==2
R,T=S.symbols('R T')
ends=[(1,R,T**2+R**3,T),(T,T**2+R**3,R,1)]
mon=[R**i*T**(n-i) for n in range(4) for i in range(n+1)]
def vec(f):
    poly=S.Poly(f,R,T)
    return [poly.coeff_monomial(m) for m in mon]
for u in ends:
    for eq in [F,G]:
        assert not any(vec(eq.subs(dict(zip((z,x,y,w),u)),simultaneous=True)))
def homogeneous(j):
    exps=[e for e in product(range(j+1),repeat=4) if sum(e)==j]
    return S.Matrix([sum([vec(S.prod(a**i for a,i in zip(u,e))) for u in ends],[])
                     for e in exps]).T
def check(j,exponents):
    ideals=[]
    for u in ends:
        ideals.append(S.Matrix([vec(u[1]**p*u[2]**q*f)
                               for p,q in exponents for f in mon]).T)
    M=homogeneous(j).row_join(S.diag(*ideals))
    lengths=[10-e.rank() for e in ideals]
    separate=[10-M[:10,:].rank(),10-M[10:,:].rank()]
    return lengths,separate,20-M.rank()
for k,expected in enumerate([([2,2],[0,0],1),([6,6],[0,0],2),
                             ([9,9],[0,0],0),([10,10],[0,0],0)],1):
    result=check(4+k-3,[(p,k-p) for p in range(k+1)])
    print('k',k, 'lengths, separate defects, joint defect',result)
    assert result==expected
for p,q in [(1,2),(2,1)]:
    assert check(3,[(p,0),(0,q)])==([4,4],[0,0],1)
M=homogeneous(3)
assert (M[:10,:].rank(),M[10:,:].rank(),M.rank())==(10,10,18)
print('Cubic ranks and both fraction identities verified.')
