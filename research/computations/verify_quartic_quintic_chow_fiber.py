"""An 84 by 84 minor of the projective Chow differential at the (4,5) pair."""

from itertools import combinations_with_replacement


PRIME = 1013
OMITTED_COLUMNS = {31, 66, 74, 81, 85, 86, 87}


def restricted_monomial(word, line):
    """Ascending coefficients after substituting each coordinate a + b T."""
    polynomial = [1]
    for variable in word:
        a, b = line[variable]
        polynomial = [
            (a * lo + b * hi) % PRIME
            for lo, hi in zip(polynomial + [0], [0] + polynomial)
        ]
    return polynomial


def add_terms(terms, line):
    restricted = [restricted_monomial(word, line) for sign, word in terms]
    return [
        sum(sign * value for (sign, _), value in zip(terms, column)) % PRIME
        for column in zip(*restricted)
    ]


def eliminate(matrix, inverse=False):
    """Return a determinant and, when requested and invertible, the inverse."""
    size = len(matrix)
    rows = [row.copy() for row in matrix]
    if inverse:
        for i, row in enumerate(rows):
            row.extend(int(i == j) for j in range(size))
    determinant = 1
    for j in range(size):
        pivot = next((i for i in range(j, size) if rows[i][j]), None)
        if pivot is None:
            return 0, None
        if pivot != j:
            rows[pivot], rows[j] = rows[j], rows[pivot]
            determinant = -determinant
        value = rows[j][j]
        determinant = determinant * value % PRIME
        reciprocal = pow(value, -1, PRIME)
        rows[j] = [entry * reciprocal % PRIME for entry in rows[j]]
        for i in range(0 if inverse else j + 1, size):
            if i != j and (factor := rows[i][j]):
                rows[i] = [(u - factor * v) % PRIME for u, v in zip(rows[i], rows[j])]
    return determinant, [row[size:] for row in rows] if inverse else None


def log_resultant_row(line):
    # F = z H - w J + D and G = (x²+yw)H + (y²+zx)J.
    h = [(1, "zzy"), (-1, "xxx")]
    j = [(1, "yyy"), (-1, "xww")]
    quartic = [(s, "z" + m) for s, m in h] + [(-s, "w" + m) for s, m in j]
    quartic += [(1, "xxyy"), (-1, "zzww")]
    quintic = [(s, n + m) for n in ("xx", "yw") for s, m in h]
    quintic += [(s, n + m) for n in ("yy", "zx") for s, m in j]
    sylvester = []
    for terms, count in ((quartic, 5), (quintic, 4)):
        coefficients = add_terms(terms, line)
        for shift in range(count):
            sylvester.append([0] * shift + coefficients + [0] * (count - shift - 1))
    _, inverse = eliminate(sylvester, inverse=True)
    if inverse is None:
        return None
    result = []
    for start, count, degree in ((0, 5, 4), (5, 4, 5)):
        # trace(S^-1 dS) for a variation of each binary coefficient.
        dual = [
            sum(inverse[shift + power][start + shift] for shift in range(count)) % PRIME
            for power in range(degree + 1)
        ]
        for word in combinations_with_replacement("zxyw", degree):
            result.append(sum(a * b for a, b in zip(dual, restricted_monomial(word, line))) % PRIME)
    return result


def main():
    rows = []
    for i in range(2, 87):
        line = {"z": (1, 0), "x": (0, 1), "y": (i, i**4), "w": (i**2, i**8)}
        row = log_resultant_row(line)
        assert row is not None, i
        rows.append(row)
    reference = rows[0]
    minor = [
        [(value - reference[j]) % PRIME for j, value in enumerate(row) if j not in OMITTED_COLUMNS]
        for row in rows[1:]
    ]
    assert len(minor) == 84 and all(len(row) == 84 for row in minor)
    determinant, _ = eliminate(minor)
    assert determinant == 326, determinant
    print(f"Projective Chow differential minor (84 x 84) = {determinant} mod {PRIME}")


if __name__ == "__main__":
    main()
