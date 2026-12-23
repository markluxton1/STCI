"""Short-jet validation for R-0147; Python standard library only.

Diagnostic only: this builds and checks a short-graph jet system, not the
full projective Chow differential in the accepted R-0147 proof. Its
identification with that differential is not certified by this script.

No determinant is evaluated.  Work over F_1013 and, at z=1, x=t,
solve F(y,w)=0 through w=sign*t^4.  For the length-m branch the
curvilinear Hilbert--Chow tangent conditions are U(P)=0 and
V-(G_y/F_y)U=0 modulo v^m, with v=w-sign*t^4.

The quotient G_y/F_y is evaluated along the entire truncated graph.
One additional graph coefficient verifies the exact local length.
"""

from itertools import combinations_with_replacement
from fractions import Fraction


P = 1013
VARIABLES = "zxyw"
WEIGHTS = (0, 1, 3, 4)
MONOMIALS = {d: list(combinations_with_replacement(range(4), d)) for d in (2, 4, 5)}


def plus(*polynomials):
    result = {}
    for polynomial in polynomials:
        for monomial, coefficient in polynomial.items():
            result[monomial] = result.get(monomial, 0) + coefficient
    return {m: c for m, c in result.items() if c}


def times(monomial, polynomial, scalar=1):
    return {tuple(sorted(monomial + m)): scalar * c for m, c in polynomial.items()}


H = {(0, 0, 2): 1, (1, 1, 1): -1}
J = {(2, 2, 2): 1, (1, 3, 3): -1}
D = {(1, 1, 2, 2): 1, (0, 0, 3, 3): -1}
F = plus(times((0,), H), times((3,), J, -1), D)
G = plus(times((1, 1), H), times((2, 3), H), times((2, 2), J), times((0, 1), J))


def derivative(polynomial, variable=2):
    result = {}
    for monomial, coefficient in polynomial.items():
        if variable in monomial:
            result[monomial[:monomial.index(variable)] + monomial[monomial.index(variable) + 1:]] = (
                coefficient * monomial.count(variable)
            )
    return result


FY, GY = derivative(F), derivative(G)


def multiply(a, b):
    return [sum(a[j] * b[i - j] for j in range(i + 1)) % P for i in range(len(a))]


def reciprocal(a):
    result = [pow(a[0], -1, P)] + [0] * (len(a) - 1)
    for i in range(1, len(a)):
        result[i] = -result[0] * sum(a[j] * result[i - j] for j in range(1, i + 1)) % P
    return result


def evaluate_monomial(monomial, coordinates):
    result = [1] + [0] * (len(coordinates[0]) - 1)
    for variable in monomial:
        result = multiply(result, coordinates[variable])
    return result


def evaluate(polynomial, coordinates):
    result = [0] * len(coordinates[0])
    for monomial, coefficient in polynomial.items():
        result = [(a + coefficient * b) % P for a, b in zip(result, evaluate_monomial(monomial, coordinates))]
    return result


def graph(t, sign, length):
    """Coordinates through v^length; the last coefficient checks length."""
    n = length + 1
    coordinates = [[1] + [0] * (n - 1), [t] + [0] * (n - 1),
                   [pow(t, 3, P)] + [0] * (n - 1),
                   [sign * pow(t, 4, P) % P, 1] + [0] * (n - 2)]
    fy = evaluate(FY, coordinates)[0]
    assert fy, (t, sign, "F_y vanishes")
    for i in range(1, n):
        coordinates[2][i] = -evaluate(F, coordinates)[i] * pow(fy, -1, P) % P
    assert evaluate(F, coordinates) == [0] * n
    reduced_g = evaluate(G, coordinates)
    assert reduced_g[:length] == [0] * length and reduced_g[length], (t, sign, reduced_g)
    q = pow(t, 5, P)
    expected_leading = (4 * pow(t, 8, P) * pow((1 - q) * (1 + 3 * q) ** 3, -1, P)
                        if sign == 1 else -8 * pow(t, 12, P) * pow(fy * fy, -1, P)) % P
    assert reduced_g[length] == expected_leading
    return [coordinate[:length] for coordinate in coordinates]


def rank(matrix, prime=P):
    normalize = (lambda x: x % prime) if prime else Fraction
    rows = [[normalize(x) for x in row] for row in matrix]
    pivot_row = 0
    for column in range(len(rows[0])):
        pivot = next((i for i in range(pivot_row, len(rows)) if rows[i][column]), None)
        if pivot is None:
            continue
        rows[pivot_row], rows[pivot] = rows[pivot], rows[pivot_row]
        scale = pow(rows[pivot_row][column], -1, prime) if prime else 1 / rows[pivot_row][column]
        rows[pivot_row] = [normalize(value * scale) for value in rows[pivot_row]]
        for i in range(pivot_row + 1, len(rows)):
            coefficient = rows[i][column]
            if coefficient:
                rows[i] = [normalize(a - coefficient * b) for a, b in zip(rows[i], rows[pivot_row])]
        pivot_row += 1
        if pivot_row == len(rows):
            break
    return pivot_row


def pair_vector(u, v):
    return [u.get(m, 0) for m in MONOMIALS[4]] + [v.get(m, 0) for m in MONOMIALS[5]]


def apply(matrix, vectors):
    return [[sum(a * b for a, b in zip(row, vector)) % P for vector in vectors] for row in matrix]


def product(f, g):
    return plus(*(times(m, g, c) for m, c in f.items()))


def restrict(polynomial, sign):
    result = {}
    for monomial, coefficient in polynomial.items():
        weight = sum(WEIGHTS[i] for i in monomial)
        result[weight] = result.get(weight, 0) + coefficient * sign ** monomial.count(3)
    return {weight: c for weight, c in result.items() if c}


def exact_structure(basis_pairs, known_pairs):
    """An exact certificate using five matrices of just six rows.

    On Y, delta Jac(F,G) = -2 z^2 w K for the quartic K in the
    report. In weight class a, K|C_sign=t^((a-1)%5) times a quadratic
    in q=t^5. Its six coefficients give the small first-jet block.
    """
    fw, gw = derivative(F, 3), derivative(G, 3)

    def delta_jac(u, v):
        return plus(product(derivative(u), gw), product(FY, derivative(v, 3)),
                    times((), product(derivative(u, 3), GY), -1),
                    times((), product(fw, derivative(v)), -1))

    residues = [(sum(WEIGHTS[i] for i in next(iter(u or v))) - (0 if u else 2)) % 5
                for u, v in basis_pairs]
    jets = [{s: restrict(delta_jac(u, v), s) for s in (1, -1)} for u, v in basis_pairs]
    ranks = []
    for a in range(5):
        columns = [i for i, residue in enumerate(residues) if residue == a]
        powers = [4 + (a - 1) % 5 + 5 * k for k in range(3)]
        assert all(set(jets[i][s]) <= set(powers) for i in columns for s in (1, -1))
        assert all(c % 2 == 0 for i in columns for s in (1, -1) for c in jets[i][s].values())
        small = [[jets[i][s].get(power, 0) // (-2 * s) for i in columns]
                 for s in (1, -1) for power in powers]
        ranks.append(rank(small, prime=None))
    assert ranks == [5, 5, 4, 4, 4]

    b = plus(times((1,), H), times((0,), J))
    e = plus(times((3,), H), times((2,), J))
    extras = [(times((), e, -1), times((0,), b)),
              (b, plus(times((0, 2), H), times((1, 1), J)))]
    nine = known_pairs + extras
    assert rank([pair_vector(u, v) for u, v in nine]) == 9
    assert all(not restrict(delta_jac(u, v), s) for u, v in nine for s in (1, -1))

    def tangent(polynomial):
        return plus(product(FY, derivative(polynomial, 3)),
                    times((), product(fw, derivative(polynomial)), -1))

    def second(u, v):
        c = plus(product(FY, v), times((), product(GY, u), -1))
        return restrict(tangent(tangent(c)), 1)

    assert all(not second(u, v) for u, v in known_pairs)
    for (u, v), base in zip(extras, (11, 8)):
        assert second(u, v) == {base: 8, base + 5: 8, base + 10: -40, base + 15: 24}
    print("exact first-jet block ranks over Q:", ranks, "; kernel dimension 9")
    print("extra directions: (-E,zB), (B,zyH+x^2 J), where B=xH+zJ and E=wH+yJ")
    print("exact heavy second jet: T^2(F_y V-G_y U)|C+ =")
    print("  8 t^8 (t^5-1)^2 (3t^5+1) (d t^3+e), so d=e=0")


def main():
    rows, support_rows, bad = [], [], []
    for t in range(2, 30):
        for sign, length in ((1, 3), (-1, 2)):
            try:
                coordinates = graph(t, sign, length)
            except (AssertionError, ValueError) as error:
                bad.append((t, sign, str(error)))
                continue
            ratio = multiply(evaluate(GY, coordinates), reciprocal(evaluate(FY, coordinates)))
            u_jets = [evaluate_monomial(m, coordinates) for m in MONOMIALS[4]]
            v_jets = [evaluate_monomial(m, coordinates) for m in MONOMIALS[5]]
            rows.append([u[0] for u in u_jets] + [0] * 56)
            support_rows.extend((rows[-1][:], [0] * 35 + [v[0] for v in v_jets]))
            left = [multiply(ratio, u) for u in u_jets]
            rows.extend([[-u[i] % P for u in left] + [v[i] for v in v_jets] for i in range(length)])
    print("bad samples:", bad)
    assert not bad and len(rows) == 196 and all(len(row) == 91 for row in rows)

    known_pairs = [(F, {}), ({}, G)] + [({}, times((i,), F)) for i in range(4)]
    known_pairs.append((plus(times((0,), H), times((3,), J)),
                        plus(times((1, 1), H), times((2, 2), J, -1))))
    known = [pair_vector(u, v) for u, v in known_pairs]
    assert rank(known) == 7 and all(not any(row) for row in apply(rows, known))
    r = rank(rows)
    assert r == 84
    print(f"short-jet matrix: {len(rows)} x {len(rows[0])}; rank {r}; nullity {91-r}")
    print("known kernel: six presentation directions and the lambda derivative; independent and annihilated")

    # I_Y=(H,J,D); degree-five syzygies eliminate y^2 H and w^2 H.
    u_basis = [times((i,), h) for h in (H, J) for i in range(4)] + [D]
    v_basis = [times(m, H) for m in MONOMIALS[2] if m not in ((2, 2), (3, 3))]
    v_basis += [times(m, J) for m in MONOMIALS[2]] + [times((i,), D) for i in range(4)]
    basis = [pair_vector(u, {}) for u in u_basis] + [pair_vector({}, v) for v in v_basis]
    assert rank(support_rows) == 60 and rank(basis) == 31
    assert all(not any(row) for row in apply(support_rows, basis))
    reduced = apply(rows, basis)
    assert rank(reduced) == 24
    residues = [sum(WEIGHTS[i] for i in next(iter(u))) % 5 for u in u_basis]
    residues += [(sum(WEIGHTS[i] for i in next(iter(v))) - 2) % 5 for v in v_basis]
    print("support conditions: rank 60; remaining coefficient space dimension 31")
    print("residue modulo 5: columns, higher-jet rank, kernel dimension")
    rank_sum = 0
    for residue in range(5):
        columns = [j for j, r in enumerate(residues) if r == residue]
        block_rank = rank([[row[j] for j in columns] for row in reduced])
        rank_sum += block_rank
        print(f"  {residue}: {len(columns)}, {block_rank}, {len(columns)-block_rank}")
    assert rank_sum == 24
    exact_structure([(u, {}) for u in u_basis] + [({}, v) for v in v_basis], known_pairs)


if __name__ == "__main__":
    main()
