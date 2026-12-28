"""Check the numerical and polynomial certificates in Plane–quadric intersections.

Run with Python 3.9 or later. Only the standard library is used. Coordinate
order is 0, 1, 2, 3, with the border indexed by 4. Calculations are exact.
"""
from collections import defaultdict
from itertools import combinations, combinations_with_replacement, permutations, product
from math import gcd, comb


I = range(4)
E = list(combinations(I, 2))
A = ((1, 2, 1, 2), (2, 4, 5, 5), (1, 5, 6, 3), (2, 5, 3, 0))
K = tuple(row + (1,) for row in A) + ((1, 1, 1, 1, 0),)


def determinant(matrix, rows, columns):
    value = 0
    for indices in permutations(columns):
        inv = sum(i > j for i, j in combinations(indices, 2))
        term = (-1) ** inv
        for i, j in zip(rows, indices):
            term *= matrix[i][j]
        value += term
    return value


def check_minors():
    expected = {
        1: {((3,), (3,)), ((4,), (4,))},
        2: {((0, 1), (0, 1)), ((0, 2), (0, 4)), ((0, 4), (1, 3)),
            ((1, 4), (2, 3))},
        3: {((1, 2, 4), (1, 2, 4)), ((2, 3, 4), (2, 3, 4))},
        4: set(), 5: set(),
    }
    for k in range(1, 6):
        subsets = list(combinations(range(5), k))
        zeros = [(r, c) for r, c in product(subsets, repeat=2)
                 if not determinant(K, r, c)]
        assert {tuple(sorted(pair)) for pair in zeros} == expected[k]
        print("Size", k, "zero minors", len(zeros), "of", comb(5, k)**2)
    assert determinant(A, I, I) == 37
    assert determinant(K, range(5), range(5)) == -3
    assert all(determinant(A, J, J) != 0 for k in range(1, 5)
               for J in combinations(I, k) if J not in ((0, 1), (3,)))


def check_configuration():
    upper = list(combinations_with_replacement(I, 2))
    labels = [A[i][j] for i, j in upper]
    equal = {pair for pair in combinations(upper, 2)
             if A[pair[0][0]][pair[0][1]] == A[pair[1][0]][pair[1][1]]}
    assert equal == {((0, 0), (0, 2)), ((0, 1), (0, 3)), ((1, 2), (1, 3))}
    assert min(labels) == 0 and labels.count(0) == 1
    assert all(a + b > 0 for a, b in combinations(labels, 2))
    print("Equal labels", sorted(equal))


def chow_expansion(matrix, stiefel=False):
    """Expand twice the Chow form. Keep structural zero tests independent of A."""
    y = [[] for i in I]
    for k, (i, j) in enumerate(E):
        parts = [(1, (i, j+4)), (-1, (j, i+4))] if stiefel else [(1, (k,))]
        for sign, mon in parts:
            y[i].append((sign, mon))
            y[j].append((-sign, mon))
    form = defaultdict(int)
    for i, j in product(I, repeat=2):
        for (u, m), (v, n) in product(y[i], y[j]):
            form[tuple(sorted(m+n))] += matrix[i][j]*u*v
    if not stiefel:
        # p03 p12 = p02 p13 - p01 p23
        scalar = form.pop((2, 3))
        form[(1, 4)] += scalar
        form[(0, 5)] -= scalar
    return form


def required_chow(M, stiefel):
    """Represent the six, twelve, and two (or three) tests on page 3."""
    c = [[M[i][i] + M[j][j] - 2*M[i][j] for j in I] for i in I]
    out = [c[i][j] for i, j in E]
    out += [c[i][j]+c[i][k]-c[j][k] for i in I
            for j, k in E if i not in (j, k)]
    sums = [c[0][1]+c[2][3], c[0][2]+c[1][3], c[0][3]+c[1][2]]
    out += [3*v-sum(sums) for v in sums[:3 if stiefel else 2]]
    return out


def check_chow():
    c = [A[i][i] + A[j][j] - 2*A[i][j] for i, j in E]
    assert c == [1, 5, -3, 0, -6, 0]
    sums = [c[0]+c[5], c[1]+c[4], c[2]+c[3]]
    assert [3*u-sum(sums) for u in sums] == [6, 0, -6]
    for stiefel in (False, True):
        # Compare the full linear forms coefficient by coefficient, up to scale.
        basis = []
        for i, j in combinations_with_replacement(I, 2):
            basis.append([[int((min(p, q), max(p, q)) == (i, j))
                           for q in I] for p in I])
        columns = [chow_expansion(M, stiefel) for M in basis]
        rows = {k: tuple(m[k] for m in columns) for k in columns[0]}
        rows = {k: r for k, r in rows.items() if any(r)}
        normal = {normalize_row(r) for r in rows.values()}
        assert (len(rows), len(normal)) == ((72, 21) if stiefel else (20, 20))
        required = [required_chow(M, stiefel) for M in basis]
        assert normal == {normalize_row(row) for row in zip(*required)}
        units = [tuple(int(i == j) for i in range(10)) for j in range(10)]
        marks = set(units) | {normalize_row(tuple(a-b for a, b in zip(x, y)))
                              for x, y in combinations(units, 2)}
        assert len(marks) == 55 and not marks.intersection(normal)
        special = chow_expansion(A, stiefel)
        inactive = {r for r in normal if sum(v * A[i][j] for v, (i, j) in
                    zip(r, combinations_with_replacement(I, 2))) == 0}
        tests = [linear_forms(M) for M in basis]
        assert inactive == {normalize_row(row) for row in list(zip(*tests))[4:]}
        print("Two-row" if stiefel else "Pluecker", len(rows), "coefficients,",
              len(normal), "distinct hyperplanes,", len(inactive), "vanish")
        assert any(special[k] == 0 for k in rows)


def normalize_row(row):
    sign = 1 if next(u for u in row if u) > 0 else -1
    scale = gcd(*row)
    return tuple(sign * x // scale for x in row)


def linear_forms(M):
    a = M
    return (a[3][3], a[0][2]-a[0][0], a[0][3]-a[0][1], a[1][3]-a[1][2],
            a[1][1]+a[2][2]-2*a[1][2], a[2][2]+a[3][3]-2*a[2][3],
            2*(a[0][2]+a[1][3])-a[0][1]-a[2][3]-a[0][3]-a[1][2])


def reconstruct(t, s, z):
    z1, z2, z3, z4, z5, z6, z7 = z
    r = 2*t+s-2+z7-2*z2-2*z4+z3
    a22 = 2*s-z1+z6
    return ((1, t, 1+z2, t+z3), (t, 2*r-a22+z5, r, r+z4),
            (1+z2, r, a22, s), (t+z3, r+z4, s, z1))


def check_local_equation():
    assert reconstruct(2, 3, (0,)*7) == A
    weights = (1, -4, 2, -4, 1, -1, 2)
    # After subtracting the identical t^2 terms the checks are affine linear.
    # Evaluating at zero and on every coordinate vector is exact.
    for i in range(10):
        t, s, *z = (int(i == j) for j in range(9))
        M = reconstruct(t, s, z)
        assert (M[0][1], M[2][3], *linear_forms(M)) == (t, s, *z)
        D = M[1][1]-t*t
        assert D+(t-2)**2 == sum(w*v for w, v in zip(weights, z))
    print("Chart inverse and determinant identity verified")


def check_relabeling():
    """All six edge discriminants work with both retained opposite pairings."""
    good_edges = set()
    for per in permutations(I):
        M = [[A[i][j] for j in per] for i in per]
        c = required_chow(M, False)
        if sum(v == 0 for v in c[-2:]) == 1:
            assert sum(v == 0 for v in c) == 3
            good_edges.add(tuple(sorted((per.index(0), per.index(1)))))
    assert good_edges == set(E)
    print("All six coordinate lines covered")


def check_earlier_crossing():
    B = ((3, 0, 1, -1), (0, 4, -1, 1), (1, -1, 5, 0), (-1, 1, 0, 6))
    C = tuple(row + (1,) for row in B) + ((1, 1, 1, 1, 0),)
    zero = {tuple(sorted((r, c))) for k in range(1, 6)
            for r, c in product(combinations(range(5), k), repeat=2)
            if not determinant(C, r, c)}
    assert zero == {((4,), (4,)), ((0,), (1,)), ((2,), (3,)),
                    ((0, 1), (2, 3))}
    values = required_chow(B, True)
    assert [j for j, v in enumerate(values) if not v] == [18]
    # A product grid with three values in each variable suffices for degree two.
    for y, z, w in product(range(-1, 2), repeat=3):
        L, r, p = 1+y+z+w, w-1, y-z
        assert 4*(w-y*z) == L*(4+2*r-L)+p*p-r*r
    print("Earlier crossing and local graph equation verified")


if __name__ == "__main__":
    check_configuration()
    check_minors()
    check_chow()
    check_local_equation()
    check_relabeling()
    check_earlier_crossing()
    print("All certificate checks passed")
