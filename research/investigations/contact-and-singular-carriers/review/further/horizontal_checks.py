"""Exact arithmetic stress tests for horizontal_derivatives.md. No pair search."""
from fractions import Fraction as F

def twice_target(N, m, k):
    return 2*m*(N-1)-N*(k-m)


tested = 0
for N in range(1, 36):
    C = (N-1)*(N-2)
    for m in range(1, 12):
        assert twice_target(N, m, N*m) == -m*C
        for s in range(1, N+1):
            for alpha in (1, 2, 3, 8):
                if (alpha*N) % s:
                    continue
                j = alpha*N // s
                k = N*(m-1)+s
                assert 2*(j-1)-alpha*twice_target(N, m, k) >= (2*(alpha-1)
                                                              +alpha*(m-1)*C)
            for r in range(1, m+1):
                if (N*r) % s == 0 and (j := N*r//s) >= 2*r:
                    assert twice_target(N, m, N*(m-r)+r*s) <= 2*(j-r)
                if 2*r <= m:
                    assert twice_target(N, m, N*(m-r)+r) <= 2*r
                tested += 1

def threshold(n, e):
    return (F(16*n, 9)-3)**2-e*(4*n+1)


for i in (0, 1, 15):
    assert threshold(F(16*(7+i), 9), 7+i) == F(18880*i*i+133343*i+67330, 6561)
    assert threshold(3*(2+i), 2+i) == F(148*i*i+295*i+79, 9)
    e = i+2
    assert F(512,81)*F(16*e,9) - F(32,3)-4*e == F(5276*i+2776,729)

pairs = controls = 0
for e in range(2, 501):
    for h in range(e//3+1):
        if h*h % e:
            continue
        a = 4*e-2*h
        n = a*a//(4*e)-e
        u = 7*a*a//4+7*e*e-8*a*e
        if u < 0:
            continue
        A = 4*a-7*e
        assert 9*u <= A*n and 9*n >= 16*e
        assert 2*e*(A*n-9*u) == (a-4*e)*(28*e*e-27*e*a+2*a*a)
        assert threshold(n, e) > 0
        for N in range(1, n+1):
            C = (N-1)*(N-2)
            assert ((n-N)*A-u)**2 >= A*A*(e-1)*max(0, n-C)
            controls += 1
        cube = a**3-12*a*e**2+14*e**3
        R = F(2*cube+19*a-31*e,3)-2*a*a+4*a*e+e*e-2
        G = a*(a*a-F(7*a*e,2)+4*e*e)-e*A-R
        if e == 2:
            assert (a,n,u,A,G) == (8,6,12,18,28)
        else:
            assert 2*G > u*max(n-F(u,A),2*e+F(u,A))
        pairs += 1
    if e == 200:
        assert pairs == 252
print(tested, "local parameter tuples,", pairs, "degrees and", controls, "fiber weights passed.")
