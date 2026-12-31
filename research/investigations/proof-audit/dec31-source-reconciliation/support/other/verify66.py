"""Exact quadratic-symbol test for the degree-ten common factor."""
import sympy as s
from math import comb
from itertools import product
# x0=1, x1=z, x2=z^3+v, x3=z^4+u+3zv/2.
mon=[(i,j,k) for i,j,k in product(range(7), repeat=3) if i+j+k<=6]
def block(a,b,n):
    B=s.zeros(n,len(mon))
    for col,(i,j,k) in enumerate(mon):
        for h in range(b+1):
            if j<h or k<a+b-h: continue
            d=i+3*(j-h)+4*(k-a-b+h)+b-h
            B[d,col]+=comb(j,h)*comb(k,a)*comb(k-a,b-h)*s.Rational(3,2)**(b-h)
    return B
low=s.Matrix.vstack(*[block(a,b,25) for a,b in [(0,0),(1,0),(0,1)]])
V=s.Matrix.hstack(*low.nullspace())
Q=s.Matrix.vstack(*[block(a,b,25) for a,b in [(2,0),(1,1),(0,2)]])*V
assert all(Q[i,:].is_zero_matrix for i in range(75) if i%25>10)
Q=Q.extract([i for i in range(75) if i%25<=10],range(V.cols))
L=s.Matrix.hstack(*Q.T.nullspace()).T
A=L[:,:22].col_join(L[:,11:])
print(V.cols,Q.rank(),L.shape,A.rank())
z=s.Symbol('z')
for v in A.nullspace():
    f,g=[sum(v[i+j]*z**i for i in range(11)) for j in (0,11)]
    print(f,g)
assert (V.cols,Q.rank(),A.rank())==(23,22,18)
expected=s.zeros(22,4)
for j in range(4):
    expected[3*j,j]=2
    expected[12+3*j,j]=1
assert (A*expected).is_zero_matrix and expected.rank()==4
print("All pairs have common homogeneous factor of degree nine.")
