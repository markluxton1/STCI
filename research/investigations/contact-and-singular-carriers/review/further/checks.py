"""Bounded exact regression checks for the two independent reconstructions."""

from fractions import Fraction as F
from math import comb, gcd

# Coefficients relevant to the involution argument.
def binom(n, i):
    return comb(n, i) if 0 <= i <= n else 0


coeffs = [sum((-1)**j * comb(2, j) * binom(5, i-j) for j in range(3))
          for i in range(8)]
assert coeffs == [1, 3, 1, -5, -5, 1, 3, 1]

# Exhaust the lower-slope feasibility conditions with b <= 4q.
for r in range(2, 18):
    for q in range(1, 10):
        for b in range(3*q, 4*q+1):
            feasible = [(h, g) for h in range(3*r+1) for g in range(3*r-h+1)
                        if 2*h+g >= 2*r
                        and (b-q)*h + (b-2*q)*g <= 3*r*(b-3*q)]
            assert feasible == ([(r, 0)] if b == 4*q else [])


def test_target(r, c, rank, index=1):
    for n in range(2, 101):
        if n % index:
            continue
        for m in (r, r+1, r+9):
            k = n*(m-c)
            assert k.denominator == 1 and k >= m
            assert not (n % 2 and (k-m) % 2)
            value = m*(n-1) - n*(k-m)/2
            assert value == (n*n*c-(n-1)*(n-2)*m)/2
            assert value <= rank


for q in range(2, 45):
    for r in range(1, q//2+1):
        test_target(r, F(r*(q-r), q), q-1, q//gcd(q, r))
    if q >= 4:
        test_target(2, F(1), q, 2)
        test_target(q//2, F(q, 4), q, 4 if q % 2 else 2)
test_target(2, F(4, 3), 6, 3)
test_target(3, F(3, 2), 7, 2)

for e in range(2, 101):
    for a in range(3*e, 4*e+1):
        A = 4*a - 7*e
        u = F(7*a*a, 4) + 7*e*e - 8*a*e
        if u < 0:
            continue
        n = F(a*a, 4*e)-e
        K = a*a-F(7*a*e, 2)+4*e*e
        cube = a**3-12*a*e*e+14*e**3
        R = F(2*cube+19*a-31*e, 3)-2*a*a+4*a*e+e*e-2
        G = a*K-e*A-R
        L = u*(n-u/A)/2
        assert e*n*A == a*K+e*u and 3*u <= e*A
        if e >= 3:
            assert G-L >= 6*e*e-15*e+2 > 0
        elif n.denominator == 1:
            assert (a, n, u, G) == (8, 6, 12, 28)
            for w in range(1, int(n)):
                N = n-w
                if N >= 4 and not (w % 2 and N % 2):
                    assert 2-F(2+w, N) <= 1

print("Passed slope, involution, marked ADE, rank and e=2 arithmetic checks.")
