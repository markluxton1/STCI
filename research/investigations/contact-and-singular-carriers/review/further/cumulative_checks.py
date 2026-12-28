"""Independent exact controls for the cumulative restriction estimate."""
from fractions import Fraction as F
from math import comb, ceil

# Expand 9000*d*(binom(d+3,3)-U) in ascending powers of d.
def prod(*factors):
    p = [1]
    for factor in factors:
        q = [0]*(len(p)+len(factor)-1)
        for i, x in enumerate(p):
            for j, y in enumerate(factor):
                q[i+j] += x*y
        p = q
    return p


d, M, weight = [0,1], [1,4], [2,3]
parts = [prod([1500],d,[1,1],[2,1],[3,1]), prod([-3000],M,weight),
         prod([F(-9000,96)*F(12,25)],weight,weight,M,d),
         prod([F(9000,96)*F(56,375)],weight,weight,d,d),
         prod([F(-9000,96)*F(8,15)],weight,weight,M)]
expanded = [sum(p[i] for p in parts if i < len(p)) for i in range(5)]
shifted = [sum(expanded[j]*comb(j,i)*6**(j-i) for j in range(i,5)) for i in range(5)]
assert shifted == [37600,215680,64196,4947,6]
print("Shifted numerator coefficients", list(map(int, shifted)))

for a in range(5, 10001):
    B = F(a*a, 24)
    if a < 10:
        d = a//2
        assert F(a,d)*(ceil(F(comb(d+3,3),4*d+1))-1) > B
        continue
    d = 2*a//3
    T, Q = 4*a-14+F(16,a), 7-F(16,a)
    H = a*a//30
    M = 4*d+1
    assert 0 < M-F(16*H,a) <= M <= T and Q/(2*T) <= F(1,a)
    # Direct finite sum in (C) by first and second moments, retaining the floor.
    cutoff = 1+Q/(2*T)
    total = ((H+1)*M*cutoff - (M/B+F(16,a)*cutoff)*(H*(H+1)//2)
             + F(16,a)/B*(H*(H+1)*(2*H+1)//6))
    assert total < comb(d+3,3)

for r in range(1, 251):
    for u in range(r):
        assert 5*u*(r-u) < r*(r+u)
        # A single nonzero endpoint branch has w_i=(i mod r)/r.
        assert u*(r-1)-u*(u-1) == u*(r-u)
print("Quartic degrees 5 through 10000 and all residues through period 250 passed.")
