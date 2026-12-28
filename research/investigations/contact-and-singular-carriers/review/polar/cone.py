"""Exact control for the finite part of a three-polar base (Python 3).

F=x^5+y^5+x^2*y^2*z defines an integral surface in projective three-space
since it is primitive and linear in z.
In H=(w=0), P=(Fx,Fy) has length 16. On z=1 its points away from
(0,0) are (-2*t^2/5,-2*t^3/5), t^5=1, all simple. There are none at
infinity. Thus P has length 11 at (0,0). The scheme B=V(Fx,Fy,Fz)
has length 10 there (checked below), so the residual P:Fz consists of
the five points plus the origin. The monomials x,y,x^2,xy,y^2 restrict
to nonzero multiples of distinct characters of the fifth roots of
unity. Thus no conic contains all six. The residual has Hilbert function 1,3,6,6,...
and the two projective cones over the pure and residual parts share a line.
"""

from fractions import Fraction


def rank(rows):
    pivots = {}
    for row in rows:
        row = row.copy()
        while row:
            key = max(row)
            coeff = row[key]
            if key not in pivots:
                pivots[key] = {k: Fraction(v) / coeff for k, v in row.items()}
                break
            for k, v in pivots[key].items():
                row[k] = row.get(k, 0) - coeff * v
                if not row[k]:
                    del row[k]
    return len(pivots)


def triangle(n):
    return [(i, j) for i in range(n + 1) for j in range(n + 1 - i)]


# Suppress the z exponent, recovered from homogeneity before setting z=1.
h = [{(4, 0): 5, (1, 2): 2}, {(0, 4): 5, (2, 1): 2}, {(2, 2): 1}]


def multiples(monomials, limit):
    return [{(i+x, j+y): c for (i, j), c in f.items() if max(i+x, j+y) < limit}
            for f in h for x, y in monomials]


# On z=1, x*Fx-2*Fz=5*x^5, and likewise for y. Thus the 5-by-5
# truncation presents the entire affine algebra. Its degree filtration
# computes the homogeneous Hilbert function of the saturated plane scheme.
rels = multiples([(i, j) for i in range(5) for j in range(5)], 5)
tau = 25 - rank(rels)
assert tau == 10
pure, base, residual = [], [], []
for n in range(7):
    terms = triangle(n)
    pure.append(rank(rels + [{k: 1} for k in terms if max(k) < 5]) - rank(rels))
    rows = multiples(triangle(n-4), n+1)
    base.append(len(terms) - rank(rows))
    if n >= 4:
        # The first two blocks of rows give P, the third adds Fz.
        residual.append(rank(rows) - rank(rows[:2*len(triangle(n-4))]))
assert residual == [1, 3, 6]
assert pure == [1, 3, 6, 10, 10, 10, 10]
assert base == [1, 3, 6, 10, 12, 12, 10]
# Forever after degree 6, H_B(n)=H_P(n)-H_residual(n-4)=16-6=10.
# Coning puts this finite graded discrepancy at the vertex (w=1).
z = sum(base) - sum(pure)
genus = 1 - 6 + sum(6-i for i in residual)
assert (z, genus) == (4, 3) and z == (4-4)*6 + 2*genus - 2
# Cutting by G=z gives (x^4,y^4,x^2*y^2) on w=1 and no other points.
W = sum(i < 2 or j < 2 for i in range(4) for j in range(4))
assert W == 12 and tau < W < tau + z
print(f"deg T={tau}, deg R=6, p_a(R)={genus}, length K={z}, length cut={W}")
