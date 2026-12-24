"""Exact residual checks for the smooth exceptional cut argument."""
from fractions import Fraction as F


def candidates():
    for e in (2, 3):
        for a in range(3 * e, 7 * e):
            for d in range(1, 7 * e):
                den = a * (7 * e - d) - 16 * e**2
                if den <= 0:
                    continue
                c = 4 * a - 7 * e - d
                b = F(4 * e**2 * c, den)
                if b <= a or b.denominator > 1:
                    continue
                n = a * b / (4 * e) - e
                if n.denominator > 1:
                    continue
                yield e, a, int(b), d, c, int(n)


def bounds(e, a, b, d, c, n):
    K = a * a - F(7, 2) * a * e + 4 * e * e
    R = (F(2, 3) * (a**3 - 12 * a * e * e + 14 * e**3)
         - 2 * a * a + 4 * a * e + e * e + F(19 * a - 31 * e, 3) - 2)
    k = b - a
    J = a * K - e * c - R
    assert e * n * c == b * K
    assert n * d == F(7 * a * b, 4) + 7 * e**2 - 4 * e * (a + b)
    cap = min((a - 1) * (a - 2) - 4 * e * (e - 1), K * (1 + F(2 * e, n)))
    A = 2 * (cap // 2)
    margin = min(k, F(5, 6) * k + 1) * A - k * K - J
    return A, margin


if __name__ == "__main__":
    rows = list(candidates())
    survivors = []
    for row in rows:
        A, margin = bounds(*row)
        print(row, "A <=", A, "upper rank minus required =", margin)
        if margin >= 0:
            survivors.append(row)
    assert len(rows) == 24
    assert survivors == [(2, 8, 14, 4, 14, 12)]
    print("Survives this numerical check only:", survivors)
