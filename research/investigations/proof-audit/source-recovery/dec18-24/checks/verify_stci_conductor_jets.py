"""Exact checks for STCI-endpoint-conductors.md. Run with Python 3 and SymPy."""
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

# Hilbert-Samuel sequences from the four multiplicity-six cases.
H = [[1,3,5], [1,3,4,5], [1,3,4,5,5], [1,2,3,4,5]]
defects = [sum(6-v for v in row) for row in H]
assert defects == [9,11,12,15]
print('Possible local defects in rank six', defects)
print('Sums before global tests', sorted({a+b for a,b in product(defects,repeat=2)}))
