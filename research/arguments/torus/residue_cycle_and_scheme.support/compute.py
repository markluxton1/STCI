"""Exact binary-CI residues and paired-spectrum controls (standard library).

Run from the repository root with Python 3.12+:
  python3 research/arguments/torus/residue_cycle_and_scheme.support/compute.py

The proof and hypotheses belong to ../residue_cycle_and_scheme.md and
../residue_moments_and_joint_spectrum.md. Coefficient lists represent
sum_i c[i] x**i y**(degree-i); zero leading/trailing entries retain degree.
The residue routine works over Q, requires positive degrees and a regular
binary sequence, and evaluates only the top homogeneous degree.
These exact examples do not test the universal first-moment conjecture.
"""

from fractions import Fraction as Q


def multiply(left, right):
    out = [Q(0)] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            out[i + j] += a * b
    return out


def subtract(left, right):
    if len(left) != len(right):
        raise ValueError("Homogeneous degrees must agree")
    return [Q(a) - Q(b) for a, b in zip(left, right)]


def derivative(poly, variable):
    degree = len(poly) - 1
    if variable == "x":
        return [Q(i + 1) * poly[i + 1] for i in range(degree)]
    if variable == "y":
        return [Q(degree - i) * poly[i] for i in range(degree)]
    raise ValueError("Variable must be x or y")


def solve_square(columns, target):
    """Exact elimination; reject a singular Macaulay/Jacobian matrix."""
    size = len(target)
    if len(columns) != size or any(len(col) != size for col in columns):
        raise ValueError("Expected a square matrix")
    rows = [[Q(col[i]) for col in columns] + [Q(target[i])]
            for i in range(size)]
    for j in range(size):
        pivot = next((i for i in range(j, size) if rows[i][j]), None)
        if pivot is None:
            raise ValueError("Binary forms are not a regular sequence over Q")
        rows[j], rows[pivot] = rows[pivot], rows[j]
        scale = rows[j][j]
        rows[j] = [entry / scale for entry in rows[j]]
        for i in range(size):
            if i != j:
                scale = rows[i][j]
                rows[i] = [a - scale * b for a, b in zip(rows[i], rows[j])]
    return [row[-1] for row in rows]


def top_residue(f, g, h):
    """Return Res_(f,g)(h), with orientation dx wedge dy, over Q."""
    a, b = len(f) - 1, len(g) - 1
    if min(a, b) < 1 or len(h) != a + b - 1:
        raise ValueError("Require positive source degrees and top-degree h")
    if not any(f) or not any(g):
        raise ValueError("Source forms must be nonzero")
    degree = a + b - 2
    columns = []
    for source, other_degree in ((f, b), (g, a)):
        for shift in range(other_degree - 1):
            col = [Q(0)] * (degree + 1)
            col[shift:shift + len(source)] = map(Q, source)
            columns.append(col)
    jacobian = subtract(multiply(derivative(f, "x"), derivative(g, "y")),
                        multiply(derivative(f, "y"), derivative(g, "x")))
    columns.append(jacobian)
    return a * b * solve_square(columns, h)[-1]


def first_jet_residue(f, g, p, q, r, s):
    if any(len(jet) != len(source) - 1
           for source, jet in ((f, p), (f, q), (g, r), (g, s))):
        raise ValueError("First normal jets must have source degree minus one")
    return top_residue(f, g, subtract(multiply(p, s), multiply(q, r)))


def power_sums(monic, count):
    """Newton identities; input monic coefficients in descending order."""
    if monic[0] != 1:
        raise ValueError("Require a monic polynomial")
    n = len(monic) - 1
    sums = [Q(n)]
    for k in range(1, count + 1):
        value = sum(Q(monic[j]) * sums[k - j]
                    for j in range(1, min(k, n + 1)))
        if k <= n:
            value += k * Q(monic[k])
        sums.append(-value)
    return sums


def laurent_product(left, right, order):
    """Multiply (epsilon,x,y)-monomials, truncating only epsilon degree."""
    out = {}
    for lkey, lvalue in left.items():
        for rkey, rvalue in right.items():
            key = tuple(a + b for a, b in zip(lkey, rkey))
            if key[0] <= order:
                out[key] = out.get(key, Q(0)) + lvalue * rvalue
    return {key: value for key, value in out.items() if value}


def geometric_inverse(perturbation, order):
    """Inverse of 1+perturbation, whose terms have positive epsilon degree."""
    if any(key[0] <= 0 for key in perturbation):
        raise ValueError("Perturbation must have positive epsilon order")
    inverse = {(0, 0, 0): Q(1)}
    term = inverse.copy()
    negative = {key: -value for key, value in perturbation.items()}
    for _ in range(order):
        term = laurent_product(term, negative, order)
        for key, value in term.items():
            inverse[key] = inverse.get(key, Q(0)) + value
    return inverse


def main():
    f, g = [0, 0, 0, 0, 1], [1, 0, 0, 0, 0]
    zeros = [0] * 4
    assert first_jet_residue(f, g, zeros, zeros, zeros, zeros) == 0
    # The known containing quartic pair has p=-x²y, s=-xy².
    assert first_jet_residue(f, g, [0, 0, -1, 0], zeros,
                             zeros, [0, -1, 0, 0]) == 1
    # A nonmonomial center: f=x²+y², g=xy; Res(x²-y²)=2.
    assert first_jet_residue([1, 0, 1], [0, 1, 0],
                             [0, 1], [1, 0], [1, 0], [0, 1]) == 2
    assert top_residue([1, 0, 1], [0, 1, 0], [0, 0, 1]) == 1
    # Ordered-source scaling changes numerator and residue denominator together.
    assert first_jet_residue([0, 0, 0, 0, 3], g,
                             [0, 0, -3, 0], zeros,
                             zeros, [0, -1, 0, 0]) == 1
    assert top_residue([0, 1], [1, 0], [1]) == 1
    try:
        top_residue([0, 0, 1], [0, 1, 0], [0, 0, 1])
    except ValueError:
        pass
    else:
        raise AssertionError("Nonregular center was accepted")
    print("Binary residues: invariant 0; containing control 1; nonmonomial 2.")

    # q(T)=T⁴+T²-1, roots xi, paired rho=1±xi.
    sums = power_sums([1, 0, 1, 0, -1], 4)
    assert sums == [4, 0, -2, 0, 6]
    mixed_plus, mixed_minus = sums[1] + sums[2], sums[1] - sums[2]
    assert (mixed_plus, mixed_minus) == (-2, 2)
    # Independent Laurent-residue extraction at z=w=1, source depth 5.
    # F_e=x⁴-e⁴-sign*e²xy, G_e=y⁴-e⁴+sign*e²xy.
    # M03_e*x⁴ = 8e⁶x⁴-4e²x⁶y²; divide by x⁴y⁴.
    for sign, mixed in ((1, mixed_plus), (-1, mixed_minus)):
        finv = geometric_inverse({(4, -4, 0): -1,
                                   (2, -3, 1): -sign}, 4)
        ginv = geometric_inverse({(4, 0, -4): -1,
                                   (2, 1, -3): sign}, 4)
        numerator = {(2, 2, -2): -4}  # e⁶ term is above truncation.
        expansion = laurent_product(laurent_product(numerator, finv, 4),
                                    ginv, 4)
        assert expansion.get((4, -1, -1), 0) == 2 * mixed
    print("Actual quartic controls: identical marginals; mixed moments -2, +2.")
    print("Mixed relative residues independently extracted as -4, +4.")


if __name__ == "__main__":
    main()
