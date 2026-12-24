"""Finite rational substitutions. No global realizability is presumed."""
from fractions import Fraction as F

adjunction = 0
for e in range(2, 16):
    for a in range(3*e, 5*e+1):
        for b in range(a, a+13):
            n = F(a*b, 4*e)-e
            d = (F(7*a*b, 4)+7*e*e-4*e*(a+b))/n
            c = 4*a-7*e-d
            assert 7*e-d == F(16*e*e, a)+F(4*e*e, a*b)*c
            # Formal inputs test the algebra of (5), (6), (11), (12) and (17).
            pD = (d-1)*(e-1)
            r, cstar = 3, 5
            p1, gamma, count, Z, KR, KV = 7, 2, 6, 9, F(3, 4), F(-9, 2)
            away = 2*gamma-2+count-e*(r-2)
            BG = 2*(pD-p1)+e*c-Z-KR
            KG = 2*pD-2+e*c-BG-(7*e-d)
            assert KG == 2*p1-2+Z+KR-(7*e-d)
            g2 = 2+a+((n+e)*KG+e*KV)/b
            A0 = 2-4*e+F(a, 2)+F(a, 2)*d-F(a, 2*e)*d
            assert g2 == A0+F(a, 4*e)*(e*c-BG)+F(e, b)*(KV-c)
            rem = 2*(p1-gamma)+away+Z-count+KR
            lower = 2+F(a, 4)*(r-5)+F(a, 4*e)*d-F(e*cstar, b)
            assert g2 == lower+F(e, b)*(KV+cstar)+F(a, 4*e)*rem
            assert rem == 2*d*(e-1)+e*(c-r)-BG
            gap = lower-A0-c*F((e-1)*(5*e-2), 2*b)
            assert gap == ((a-3*e)*(a-4*e)+F(7*a, 2)-8*e
                           +F((e+1)*(e-2), 2*b)*c-F(a, 4)*(c-r)
                           +F(e, b)*(c-cstar))
            adjunction += 1

# Test the reciprocal-loss compensation for rational N = numerator/m.
collisions = exceptional = 0
for m in range(1, 27):
    for numerator in range(2*m, 13*m):
        N = F(numerator, m)
        for s in range(1, 13):
            ell = N-s
            if ell <= 0:
                continue
            k = numerator-s
            B = m*(N-1)-N*(k-m)/2
            assert 2*(N/ell-1-B) == (N*(ell-1)*(ell-2)/ell
                                     +(m-1)*(N-1)*(N-2))
            assert B <= N/ell-1
            collisions += 1
            exceptional += (1 < ell < 2)
print(adjunction, "adjunction substitutions and", collisions,
      "local targets passed, including", exceptional, "with 1 < ell < 2.")
