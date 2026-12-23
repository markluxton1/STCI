"""Exact checks for the sextic–octic in STCI-characters-and-residuals.md.
Run with Python 3 and SymPy. Uses exact arithmetic in QQ and QQ(sqrt(-2)).
"""
from functools import lru_cache
from itertools import product
from sympy import (Matrix, Poly, cancel, diff, expand, factor, gcd,
                   resultant, sqrt, symbols)

z, x, y, w, t, u, T, H, xi = symbols("z x y w t u T H xi")
a, b = 6, 8
e = a + b - 2
F = x**6 + z**4*y**2 - z**3*x**2*w
G = y**8 + 16*x**2*y**2*w**4 + 2*z*y**4*w**3 + 24*z**2*w**6
v = 1 + u**2
assert F.subs({z: 0, w: 0}) == x**6 and G.subs({z: 0, w: 0}) == y**8
point = {z: 1, x: t, y: u*t**3, w: v*t**4}
assert expand(F.subs(point)) == 0
p = cancel(G.subs(point) / t**24)
L = cancel(p/(u**2 + 2))
assert expand(L-(u**2+2)*(2*u**2+1)*(12*u**6+27*u**4+22*u**2+6)) == 0
assert Poly(gcd(p, diff(p,u)), u).monic().as_expr() == u**2+2
assert gcd(p, u*v) == 1
print('Cut on v = 1 + u^2', factor(p))


def norm(poly, func):
    ans = Poly(resultant(poly, func, u), T).monic()
    return ans.as_expr(), -ans.nth(ans.degree()-1)


for poly, expected_h in [(L, 10), (p, 8)]:
    qp, tq = norm(poly, T*v-u)
    hp, th = norm(poly, T*v-1)
    assert tq == 0 and th == expected_h
    print('q and h polynomials', factor(qp), factor(hp))
assert factor(qp - (T**2+2)**3*(T**6-6*T**4-6*T**2+72)) == 0
assert gcd(T**6-6*T**4-6*T**2+72, diff(qp/(T**2+2)**3,T).cancel()) == 1
assert gcd(T**6-6*T**4-6*T**2+72, T**2+2) == 1

# The residual weight is 2. Eliminate the second h using the
# moment equations. Equal h and opposite q
# with h=-1 specify the two labels uniquely.
assert cancel((u/v)**2 - (1/v)*(1-1/v)) == 0
assert expand(H*(1-H)-(-2-H)*(1-(-2-H))-6*(H+1)) == 0
assert factor(v+1) == u**2+2
for left, right, root in [(2, 1, 1), (1, 2, 0)]:
    tail = cancel(left/(xi+1) + right/(xi-2))
    assert expand(cancel(tail*(xi+1)*(xi-2))-3*(xi-root)) == 0
assert [(i,j) for i,j in product((0,1),repeat=2)
        if 8+3*(1-i)+3*(1-j) == 8] == [(1,1)]
print('Forced tail zeros', (1,1))

# Reduced plane algebra QQ[u,x]/(L,x^4-1/v), with y=u*x^3.
# It is a direct sum of four copies of QQ[u]/L as a vector space.
# Multiplying all columns by the same unit v^floor(3e/4) clears denominators.
columns = [[] for _ in range(4)]
h_R = []
previous = 0
for d in range(e+1):
    for j in range(d+1):
        power, r = divmod(d+2*j, 4)  # x^(d-j)*y^j
        poly = Poly(u**j*v**(3*e//4 - power), u).rem(Poly(L,u))
        columns[r].append([poly.nth(k) for k in range(10)])
    rank = sum(Matrix(block).rank() for block in columns)
    h_R.append(rank - previous)
    previous = rank
assert h_R == [1,2,3,4,5,6,6,6,4,2,1,0,0]
h_CI = [sum(i+j == k for i,j in product(range(a), range(b))) for k in range(e+1)]
h_Z = [h_CI[k] - h_R[e-k] for k in range(e+1)]
assert h_Z == [1,2,2,2,1] + [0]*8
print('Reduced h-vector', h_R)
print('Residual h-vector', h_Z)

# Direct extra check. Compute the space of octic weight-24 cuts through
# all ten unweighted marks. The order is 1,U,V,U^2,UV,V^2.
exponents = [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
assert set(exponents) == {(i,j) for i in range(3) for j in range(3) if 3*i+4*j <= 8}
cuts = [Poly(u**(8-3*i-4*j)*v**(2*i+3*j),u).rem(Poly(L,u)) for i,j in exponents]
evaluation = Matrix([[f.nth(k) for f in cuts] for k in range(10)])
assert evaluation.rank() == 5
assert evaluation*Matrix([1,0,2,16,0,24]) == Matrix.zeros(10,1)
print('Opposite conic evaluation rank', evaluation.rank())


# A separate computation on the full, nonreduced plane intersection.
# Leading forms x^6 and y^8 are coprime, so graded reduction is unique.
f, g = [p.subs({z: 1, w: 1}) for p in (F, G)]
J = diff(f,x)*diff(g,y) - diff(f,y)*diff(g,x)
q, h = x*y, x**4

@lru_cache(None)
def normal_monomial(i, j):
    if i >= 6:  # x^6 = x^2 - y^2
        return normal_monomial(i-4,j) - normal_monomial(i-6,j+2)
    if j >= 8:  # y^8 = -16*x^2*y^2 - 2*y^4 - 24
        return (-16*normal_monomial(i+2,j-6) - 2*normal_monomial(i,j-4)
                -24*normal_monomial(i,j-8))
    return x**i*y**j


def normal(P):
    return expand(sum(c*normal_monomial(i,j) for (i,j), c in Poly(P,x,y).terms()))


def trace_monomial(r, s):
    return sum(normal_monomial(i+r,j+s).expand().coeff(x,i).coeff(y,j)
               for i,j in product(range(a),range(b)))


def degree(P):
    return Poly(normal(P), x, y).total_degree()


assert normal(f) == normal(g) == 0
assert (trace_monomial(1,1), trace_monomial(4,0)) == (0, 32)
assert degree(J) == 12
K = T**6-6*T**4-6*T**2+72
red_q = (T**2+2)*K
assert normal(J*red_q.subs(T,q)) == 0
ordinary = J*cancel((red_q-144)/T).subs(T,q) # scaled reciprocal for T=0
assert normal(-q*ordinary - 144*J) == 0 and degree(ordinary) == 10

# For each c^2=-2 the multiplier below kills the other seven q-blocks
# after multiplication by J. On this tail h=-1 or 2. Test the zero at
# xi=1 and the nonzero value at xi=0 by exact division on the socle.
for c in (1, -1):
    pole = c*sqrt(-2)
    block = J*K.subs(T,q)*(q+pole)
    assert normal((q-pole)*block) == 0 and degree(block) == 12
    at_one, at_zero = -h*block/2, (1-h)*block/2
    assert normal((1-h)*at_one-block) == normal(-h*at_zero-block) == 0
    assert degree(at_one) == 8 and degree(at_zero) == 12
print('Plane traces for xy and x^4', (0,32))
print('Plane degrees away from zeros, at ordinary zero, at tail zero', (12,10,8))
print('All checks passed.')
