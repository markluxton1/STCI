"""Print the complete table in 01-polars.md. Python 3 standard library."""
from fractions import Fraction as Q
from math import isqrt, ceil

def rows():
    for ell in (1, 2, 3):
        product = 4*((ell-7)**2 + 15)
        for r in range(1, isqrt(product)+1):
            if product % r:
                continue
            a, rem = divmod(r+16, ell)
            b, rem2 = divmod(product//r+16, ell)
            if rem or rem2 or a < 5 or a*b % 4:
                continue
            m, d = a*b//4, a-1
            assert (m-1)*ell == 4*(a+b)-14 and a<=b
            g0 = ceil(Q(2*a+8-a*(16//a), 8))
            L = d + 2*g0
            W = (m-1)*(4*a-14+ell)
            assert W == b*(a*a-Q(7*a,2)+4)
            def E(t):
                return W - b*(d*d-t) - Q(t*t,d)
            assert E(d*d) > 0
            if E(L) <= 0:
                assert (a,b,d,L) == (13,16,12,18)
                assert E(19) == Q(119,12)
                assert W-b*(d*d-L) == 24
                assert max(w*w+w+(18-w)*(21-w) for w in range(7,13)) == 210
            yield a,b,m,ell,g0,L,W,d*E(L),E(d*d)

if __name__ == "__main__":
    for row in sorted(rows()):
        print("| " + " | ".join(map(str, row)) + " |")
