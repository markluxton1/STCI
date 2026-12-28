"""Exact arithmetic controls. Run python3 -B check.py. No third-party dependencies."""
from fractions import Fraction as F
from itertools import product
from math import comb, ceil, gcd


def splitting():
    count = 0
    for d in range(1, 13):
        for gaps in product((0,1), repeat=d-1):
            b = [-d]
            for gap in gaps:
                b.append(b[-1] - gap)
            N = -sum(b) - d*(d-1)//2
            q,f = divmod(N,d)
            c = [-q-(i<f)-i for i in range(d)]
            assert all(sum(c[:k]) >= sum(b[:k]) for k in range(d+1))
            assert sum(c) == sum(b)
            sq = lambda seq: sum(x*x for x in seq)
            assert sq(c) >= sq(b)
            assert d*(sq(c)-sq(range(d))) == d*(d-1)*N + N*N - (d-1)*f*(d-f)
            count += 1
    return count


def residues():
    count = 0
    for m in range(1,81):
        ds = [r for r in range(1,m+1) if m%r==0]
        for r,t in product(ds,repeat=2):
            i = list(range(m))
            R = [j%r for j in i]
            T = [j%t for j in i]
            def covariance_numerator(x,y):
                return m*sum(a*b for a,b in zip(x,y)) - sum(x)*sum(y)
            assert 12*covariance_numerator(i,R) == m*m*(r*r-1)
            assert 12*covariance_numerator(R,T) == m*m*(gcd(r,t)**2-1)
            count += 1
    for A in range(121):
        shifts = [(A+j)//4 for j in (3,4,5,6)]
        u = (A+3)%4
        assert sum(shifts)==A+3
        assert 4*sum(v*v for v in shifts)-sum(shifts)**2 == u*(4-u)
        for t in range(-2,35):
            assert sum(max(0,t+1-v) for v in shifts) == max(0,4*t+1-A)
    return count


def constants():
    for a in range(5,501):
        d = a//2
        r = F(a,d)*(ceil(F(comb(d+3,3),4*d+1))-1)
        assert 48*r > a*a
        if a<=9:
            assert 24*r > a*a
    q = F(4,5)
    first, second = q-q*q/2, q*q/2-q**3/3
    assert first==F(12,25) and second==F(56,375)
    assert F(4,81)-(F(2,3)*first-second/6)/6 == F(2,10125)
    # Both sides are polynomials of degree <=4, so five distinct evaluations suffice.
    for d in range(6,11):
        M=4*d+1
        U=M*(1+F(2,3*d))+F((3*d+2)**2,96)*(M*first-d*second+F(8*M,15*d))
        z=d-6
        assert 9000*d*(comb(d+3,3)-U) == 6*z**4+4947*z**3+64196*z*z+215680*z+37600


if __name__=="__main__":
    print("Splitting lists",splitting())
    print("Covariance triples",residues())
    constants()
    print("Quartic thresholds, shift counts, integrals and polynomial identity verified")
