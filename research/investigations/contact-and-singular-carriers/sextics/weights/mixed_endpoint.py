"""Mixed endpoints of a hypothetical sextic CI in characteristic zero.
Run with python3 -B mixed_endpoint.py, without -O. No dependencies.
All polynomial lists are ascending in lambda, reduced modulo p unless stated.
"""
from math import comb, factorial

p = 65521
assert all(p % i for i in range(2,257))
mono = [(i,j) for i in range(9) for j in range((8-i)//2+1)]
N = sum(i-j for i,j in mono)
assert len(mono)==25 and N==40


def forbidden(e, rho):
    """Projected lattice coordinates (U,V) in the forbidden union."""
    beta = 4 * e - rho
    for i in range(max(rho, beta)):
        stop = max((rho - i + 2) // 3, beta - 3 * i)
        for j in range((i - rho) % 4, stop, 4):
            yield (i + 3 * j, 3 * i + j)


def mat(pts, z, inf=False):
    return [[(u * z - v) ** i * (u if not inf else v) ** j % p for i, j in mono] for u, v in pts]


def norm(a):
    while a and (not a[-1] % p):
        a.pop()
    return a


def rem(a, b):
    a = a[:]
    while len(a) >= len(b):
        k = a[-1] * pow(b[-1], -1, p) % p
        for i, v in enumerate(b):
            a[i - len(b)] = (a[i - len(b)] - k * v) % p
        norm(a)
    return a


def gcd(a, b):
    while b:
        a, b = (b, rem(a, b))
    if not a:
        return []
    return [v * pow(a[-1], -1, p) % p for v in a]


def choose(pts, x):
    """Choose independent rows modulo p at lambda=x."""
    rows = mat(pts, x)
    piv = {}
    inds = []
    for n, work in enumerate(rows):
        for j in range(len(work)):
            if not work[j]:
                continue
            if j not in piv:
                work = [v * pow(work[j], -1, p) % p for v in work]
                piv[j] = work
                inds.append(n)
                break
            work = [(a - work[j] * b) % p for a, b in zip(work, piv[j])]
    return [pts[n] for n in inds]


def zdet(M):
    """Bareiss determinant over the integers."""
    n = len(M)
    sign = div = 1
    for j in range(n - 1):
        t = next((i for i in range(j, n) if M[i][j]), None)
        if t is None:
            return 0
        if t != j:
            M[t], M[j] = (M[j], M[t])
            sign = -sign
        q = M[j][j]
        for i in range(j + 1, n):
            a = M[i][j]
            for k in range(j + 1, n):
                M[i][k], residue = divmod(q * M[i][k] - a * M[j][k], div)
                assert residue == 0
        div = q
    return sign * M[-1][-1]


def zinterp(pts):
    """Interpolate a maximal minor over the integers, strip lambda factors, then reduce mod p."""
    vals = [zdet([[(u * x - v) ** i * u ** j for i, j in mono] for u, v in pts]) for x in range(N + 1)]
    out = [0] * len(vals)
    f = [1]
    for i in range(len(vals)):
        coeff, r = divmod(vals[0], factorial(i))
        assert r == 0
        for j, b in enumerate(f):
            out[j] += b * coeff
        f = [x - i * y for x, y in zip([0] + f, f + [0])]
        vals = [b - a for a, b in zip(vals, vals[1:])]
    while out and (not out[0]):
        out.pop(0)
    while out and (not out[-1]):
        out.pop()
    assert out and out[0] % p and out[-1] % p
    return [x % p for x in out]


def leading(pts, x):
    selected = choose(pts, x)
    assert len(selected) == 25
    return zinterp(selected)


def polyadd(a, b):
    c = a[:]
    for i, v in enumerate(b):
        if i < len(c):
            c[i] = (c[i] + v) % p
        else:
            c.append(v % p)
    return norm(c)


def scale(a, c):
    return norm([v * c % p for v in a])


def mul(a, b):
    if not a or not b:
        return []
    c = [0] * (len(a) + len(b) - 1)
    for i, v in enumerate(a):
        for j, w in enumerate(b):
            c[i + j] += v * w
    return norm([v % p for v in c])


def div(a, b):
    a = a[:]
    quot = [0] * max(0, len(a) - len(b) + 1)
    inv = pow(b[-1], -1, p)
    while len(a) >= len(b):
        c = a[-1] * inv % p
        q = len(a) - len(b)
        quot[q] = c
        for i, v in enumerate(b):
            a[q + i] = (a[q + i] - c * v) % p
        norm(a)
    return (quot, a)


def radical(a):
    if len(a) < 2:
        return [1]
    return div(a, gcd(a, [(i + 1) * v % p for i, v in enumerate(a[1:])]))[0]


def inverse(x, a):
    r, s = (x, a)
    y, z = ([1], [])
    while s:
        q, t = div(r, s)
        r, s = (s, t)
        y, z = (z, polyadd(y, scale(mul(q, z), -1)))
    if len(r) != 1:
        return (None, r)
    return (scale(y, pow(r[0], -1, p)), r)


def times(a, b, g):
    return rem(mul(a, b), g)


def matrixE(pts):
    return [[norm([comb(i, t) * u ** (t + j) * (-v) ** (i - t) % p for t in range(i + 1)]) for i, j in mono] for u, v in pts]


def elim(M, g):
    """Echelon reduction over squarefree factors of g. Split whenever a nonzero pivot fails to be a unit."""
    if len(g) < 2:
        return
    sol = {}
    for row in M:
        u = [rem(v, g) for v in row]
        for j, a in enumerate(u):
            if not a:
                continue
            if j in sol:
                r = sol[j]
                for k in range(j, len(u)):
                    if r[k]:
                        u[k] = polyadd(u[k], scale(times(a, r[k], g), -1))
            else:
                c, factor = inverse(a, g)
                if c is None:
                    yield from elim(M, factor)
                    yield from elim(M, div(g, factor)[0])
                    return
                sol[j] = [times(c, v, g) for v in u]
                break
    yield (g, sol)


def one(sol, g):
    """A normalized null vector when the kernel is a line."""
    assert len(sol) == 24
    v = [[] for _ in mono]
    v[next((i for i in range(25) if i not in sol))] = [1]
    for j in sorted(sol, reverse=True):
        row = sol[j]
        for k in range(j + 1, 25):
            v[j] = polyadd(v[j], scale(times(row[k], v[k], g), -1))
    return v


def diffop(v, g):
    """Assuming rank nine, solve partial_M P = c(partial_L)P at M=0."""
    vals = {ij: q for ij, q in zip(mono, v)}
    assert vals[8, 0] == [1]
    pc = {}
    for deg in range(2, 9):
        c = vals.get((8 - deg, 1), [])
        for k in range(2, deg):
            m = 8 - deg + k
            c = polyadd(c, scale(times(pc[k], vals[m, 0], g), -factorial(m) // factorial(m - k)))
        pc[deg] = scale(c, pow(factorial(8) // factorial(8 - deg), -1, p))
    return pc


def tanrow(u, v, pc, g):
    """Taylor coefficients of exp((lambda*u-v)*x + u*c(x)), then u times the first eight."""
    A = {1: [-v % p, u % p]}
    A.update({d: scale(a, u) for d, a in pc.items()})
    W = [[1]]
    for i in range(1, 9):
        c = []
        for j in range(1, i + 1):
            c = polyadd(c, scale(times(A[j], W[i - j], g), j))
        W.append(scale(c, pow(i, -1, p)))
    return W + [scale(a, u) for a in W[:8]]

def survivors(rho):
    """One maximal minor bounds every candidate root, then enforce all rows."""
    pts = list(forbidden(10, rho))
    g = radical(leading(pts, 7))
    for h, sol in elim(matrixE(pts), g):
        if len(sol) == 25:
            continue
        v = one(sol, h)
        a = dict(zip(mono, v))
        assert a[8, 0] == [1]
        # 2 a_42 = 30 c_2 a_61, a_61 = 56 c_2 a_80.
        test = polyadd(scale(mul(a[4, 2], a[8, 0]), 112),
                       scale(mul(a[6, 1], a[6, 1]), -30))
        yield h, v, gcd(h, test)


def tangent_ranks(g, v):
    pc = diffop(v, g)
    for rho in range(26, 4, -1):
        rows = [tanrow(u, w, pc, g) for u, w in forbidden(10, rho)]
        ranks = {len(sol) for h, sol in elim(rows, g)}
        assert ranks == ({16} if rho >= 24 else {17})
        yield next(iter(ranks))


def check():
    counts = []
    remaining = []
    for rho in range(20, 36):
        data = list(survivors(rho))
        counts.append(sum(len(h)-1 for h, v, a in data))
        remaining.append(sum(len(a)-1 for h, v, a in data))
        if rho == 27:
            for h, v, a in data:
                print('tangent ranks at weight 27 for 26 down to 5', list(tangent_ranks(a, v)))
    print('weights 20 to 35, roots after linear test', counts)
    print('after necessary quadratic equation', remaining)
    assert counts == [32, 32, 28, 24, 20, 14, 8, 8]+[0]*8
    assert remaining == [0]*6+[8, 8]+[0]*8


if __name__ == '__main__':
    check()
