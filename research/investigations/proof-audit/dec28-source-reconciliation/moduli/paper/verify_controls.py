"""Exact reconstruction controls for ordered, embedded schemes over Q.

Run with python verify_controls.py (requires SymPy). The (4,5) equations are
STCI-R-0147, github.com/markluxton1/STCI/blob/main/research/results/
quartic_quintic_ideal_fiber.md. These are finite checks at two parameters.
The triple test uses the entire affine parametrization, not plane samples.
"""
from functools import lru_cache
from itertools import combinations_with_replacement

import sympy as sp

z, x, y, w, r, h = sp.symbols("z x y w r h")
coords = z, x, y, w
samples = range(1, 9)  # 4 + 5 - 1 planes w = t*z


def monomials(degree):
    return [sp.prod(term) for term in combinations_with_replacement(coords, degree)]


def generators(lam):
    lam = sp.Integer(lam)
    H, J = z**2*y - x**3, y**3 - x*w**2
    D = x**2*y**2 - z**2*w**2
    F = lam*z*H - w*J/lam + D
    G = (lam*x**2 + y*w)*H + (y**2/lam + z*x)*J
    # No common point of two binary forms on z = w = 0, even over Qbar.
    assert sp.gcd(F.subs({z: 0, w: 0}), G.subs({z: 0, w: 0})) == 1
    return F, G


def quotient(*forms):
    basis = sp.groebner(forms, x, y, order="grlex", domain=sp.QQ)
    # Count monomials outside the leading ideal, bounded by its pure powers.
    leads = [p.LM(order=basis.order).exponents for p in basis.polys]
    width = min(i for i, j in leads if j == 0)
    height = min(j for i, j in leads if i == 0)
    standard = [(a, b) for a in range(width) for b in range(height)
                if not any(i <= a and j <= b for i, j in leads)]
    return basis, standard


@lru_cache(maxsize=None)
def plane(F, G, t):
    f, g = (p.subs({z: 1, w: t}) for p in (F, G))
    basis, standard = quotient(f, g)
    assert len(standard) == 20
    assert basis.reduce((x**4-t)**3 * (x**4+t)**2)[1] == 0
    assert basis.reduce((y-x**3)**3)[1] == 0
    for a, n in [(x**4-t, 3), (x**4+t, 2)]:
        # Four reduced support points in each group. The first derivatives
        # never vanish simultaneously there, so each local algebra has at
        # most one tangent direction. Its maximal ideal has nth power zero.
        assert all(sp.rem(p.subs(y, x**3), a, x) == 0 for p in (f, g))
        partials = [p.diff(v).subs(y, x**3) for p in (f, g) for v in (x, y)]
        assert sp.gcd_list([a, *partials]) == 1
        block, columns = quotient(f, g, a**n)
        assert len(columns) == 4*n
        for j in range(n+1):
            assert block.reduce(a**(n-j) * (y-x**3)**j)[1] == 0
        # Length at most n at each point and total 4n forces n at all four.
    return basis, standard


def restriction(F, G, t, degree):
    basis, standard = plane(F, G, t)
    columns = []
    for m in monomials(degree):
        remainder = basis.reduce(m.subs({z: 1, w: t}))[1]
        coefficients = sp.Poly(remainder, x, y).as_dict()
        columns.append([coefficients.get(k, 0) for k in standard])
    return sp.Matrix(columns).T


def check_span(matrix, degree, expected):
    """Prove equality with the asserted kernel by inclusion and dimension."""
    mons = monomials(degree)
    polys = [sp.Poly(p, *coords) for p in expected]
    vectors = sp.Matrix([[p.coeff_monomial(m) for p in polys] for m in mons])
    assert vectors.rank() == len(polys)
    assert (matrix * vectors).is_zero_matrix
    assert matrix.cols - matrix.rank() == len(polys)


def reconstruction():
    for degree in (4, 5):
        blocks = {}
        for lam in (1, 2):
            F, G = generators(lam)
            blocks[lam] = [restriction(F, G, t, degree) for t in samples]
            A = sp.Matrix.vstack(*blocks[lam])
            expected = [F] if degree == 4 else [v*F for v in coords] + [G]
            check_span(A, degree, expected)
            print(f"lambda={lam}, degree={degree}, kernel dimension={len(expected)}")
        # Preserve the weighted support of every plane while switching the
        # last embedded scheme. No quartic should vanish on these eight.
        mixed = sp.Matrix.vstack(*blocks[1][:-1], blocks[2][-1])
        dim = mixed.cols - mixed.rank()
        print(f"switched plane t=8, degree={degree}, kernel dimension={dim}")
        if degree == 4:
            assert dim == 0
        else:
            check_span(mixed, 5, [(w - 8*z)*generators(1)[0]])


def triples():
    # Keep exactly the coefficients of r^i h^j for j < 3. They test the
    # whole transverse algebra Q[h]/(h^3) along the parametrized open curve.
    for c in (1, 2):
        substitution = {z: 1, x: r, y: r**3*(1+h), w: r**4*(1+c*h**2)}
        images = [sp.Poly(m.subs(substitution), r, h) for m in monomials(4)]
        A = sp.Matrix([[p.coeff_monomial((i, j)) for p in images]
                       for i in range(17) for j in range(3)])
        kernel = A.nullspace()
        assert len(kernel) == (1 if c == 1 else 0)
        if c == 1:
            check_span(A, 4, [w*x**3 - 2*w*y*z**2 + x*y**2*z])
        print(f"triple c={c}, quartic kernel dimension={len(kernel)}")
        for column in kernel:
            print("  generator", sp.Matrix(monomials(4)).dot(column))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to enable the assertions.")
    reconstruction()
    triples()
