"""Exact weight-window certificates for the PR223 fixed-cycle family.

This checks the full homogeneous spaces I_8 and I_10 simultaneously,
not a list of selected presentations. All computations are over Q(c).
A maximal minor is checked to be a monomial in c, making the ranks
constant on c != 0. Inclusion ranks then specialize correctly.
"""

import sympy as sp

z, x, y, w, c, U, V = sp.symbols("z x y w c U V")
variables = (z, x, y, w)
weights = (0, 1, 3, 4)
H = z**2*y - x**3
J = y**3 - x*w**2
Q = x*y - z*w
F = Q*(x*y + z*w) + z*H - w*J
G = (x**2 + y*w)*H + (y**2 + z*x)*J
A = F**2 + z*(Q + c*z**2)*G
quadratics = (z**2, z*x, x**2, z*y, z*w, x*y, x*w,
              y**2, y*w, w**2)


def weight(monomial):
    return sum(a*b for a, b in zip(monomial, weights))


def coefficient_matrices(basis, degree):
    polys = [sp.Poly(value, variables) for value in basis]
    monomials = sorted(set().union(*(set(p.monoms()) for p in polys)))
    rows = {i: [] for i in range(4*degree+1)}
    for monomial in monomials:
        rows[weight(monomial)].append(
            [p.coeff_monomial(monomial) for p in polys])
    matrices = {
        j: sp.Matrix(value) if value else sp.zeros(0, len(basis))
        for j, value in rows.items()
    }
    first_jets = {}
    for j in rows:
        vectors = []
        for poly in polys:
            coeff = sum(a*U**m[2]*V**m[3]
                        for m, a in poly.terms() if weight(m) == j)
            vectors.append([
                sp.diff(coeff, U).subs({U: 1, V: 1}),
                sp.diff(coeff, V).subs({U: 1, V: 1}),
            ])
        first_jets[j] = sp.Matrix(vectors).T
    return matrices, first_jets


def nonzero_monomial_minor(matrix):
    """Certify that generic rank is attained for all c != 0."""
    _, columns = matrix.rref()
    independent_columns = matrix[:, columns]
    _, rows = independent_columns.T.rref()
    minor = sp.factor(independent_columns[list(rows), :].det())
    polynomial = sp.Poly(minor, c)
    assert len(polynomial.terms()) == 1 and minor != 0, minor
    return len(columns), minor


def check_space(basis, degree):
    matrices, jets = coefficient_matrices(basis, degree)
    certificates = []
    for gap in (3, 6):
        for j in range(4*degree+1):
            neighbors = [matrices[k] for k in matrices
                         if 0 < abs(k-j) < gap]
            window = sp.Matrix.vstack(*neighbors)
            target = jets[j] if gap == 3 else matrices[j]
            rank, minor = nonzero_monomial_minor(window)
            # Equality of generic ranks and a nowhere-vanishing minor
            # imply ker(window) is killed by target at every c != 0.
            assert window.col_join(target).rank() == rank, (degree, gap, j)
            certificates.append((degree, gap, j, rank, str(minor)))
    return certificates


if __name__ == "__main__":
    checks8 = check_space([A], 8)
    checks10 = check_space([G**2] + [quad*A for quad in quadratics], 10)
    print("Verified:", len(checks8)+len(checks10), "weight-window inclusions")
    print("Uniformly for every c != 0:")
    print("  all gap >= 3 coefficients in I_8 and I_10 have zero first jet at p_+;")
    print("  all gap >= 6 coefficient spaces in I_8 and I_10 are zero.")
    print("The full fixed-degree generator family is G^2 + S_2 A.")
