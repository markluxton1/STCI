"""Exact checks for the paired first-point-blowup conductor and joining-line interpolation. Run with Python 3 and SymPy."""
from itertools import product
import sympy as S

# The two ambient equations from STCI-R-0089.
z, x, y, w = S.symbols("z x y w")
U, h = z**2*y-x**3, y**3-x*w**2
F = z*U-w*h+x**2*y**2-z**2*w**2
G = (x**2+y*w)*U+(y**2+z*x)*h
R, T = S.symbols('R T')

def low(f):
    return sum(c*R**i*T**j for (i,j),c in S.Poly(f,R,T).terms() if i+j < 4)

ends = [(1,R,T**2+R**3,T), (T,T**2+R**3,R,1)]
for u in ends:
    for eq in F,G:
        assert low(eq.subs(dict(zip((z,x,y,w),u)), simultaneous=True)) == 0

mon = [R**i*T**(n-i) for n in range(4) for i in range(n+1)]
def jets(e):
    v = []
    for u in ends:
        p = S.Poly(low(S.prod(b**i for b,i in zip(u,e))),R,T)
        v.extend(p.coeff_monomial(q) for q in mon)
    return v

for j, (single, joint) in enumerate([(1,1),(4,4),(9,10),(10,18),(10,20),(10,20)]):
    exps = [e for e in product(range(j+1), repeat=4) if sum(e)==j]
    M = S.Matrix([jets(e) for e in exps]).T
    assert M[:10,:].rank() == M[10:,:].rank() == single
    assert M.rank() == joint
    print(f'degree {j}   each {single}   joint {joint}   cokernel {20-joint}')
    if j == 3:
        J = S.eye(20)
        for a,b in [(0,10),(10,0)]:
            row = J[a+mon.index(T**3),:] - J[b,:] - J[b+mon.index(R*T),:]
            assert (row*M).is_zero_matrix
        for e in [(0,2,1,0),(0,1,2,0)]:
            assert M[:,exps.index(e)].is_zero_matrix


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
