"""Certify the table in STCI-arrangement-generators.pdf with Python 3.8+.

For every partition of m=1,...,9 verify maximal evaluation rank and the
sharp lower bound on minimal generators, separately for each degree and
weight through D. All calculations use one explicit specialization modulo
a prime. A nonzero minor there proves nonvanishing over Q. No conclusion
about the generic rank is inferred from any vanishing minor alone.
"""

from collections import defaultdict
from functools import lru_cache
from math import comb, isqrt

PRIME = 1_000_000_007
WEIGHTS = (0, 1, 3, 4)
EXPECTED = {
    1: (1, 3), 2: (7,), 3: (7, 2), 4: (10, 2), 5: (1, 11, 2),
    6: (4, 8, 2), 7: (10, 4, 2), 8: (1, 16, 2, 2), 9: (7, 10, 0, 2),
}


def partitions(total, limit):
    if total == 0:
        yield ()
    for first in range(1, min(total, limit) + 1):
        for rest in partitions(total - first, first):
            yield (first,) + rest


@lru_cache(None)
def groups(degree):
    result = defaultdict(list)
    for w in range(degree + 1):
        for y in range(degree - w + 1):
            for x in range(degree - w - y + 1):
                z = degree - x - y - w
                result[x + 3*y + 4*w].append((z, x, y, w))
    return dict(result)


def nullspace(rows, width):
    """Return a basis for the right kernel. Reduce the input in place."""
    pivots = []
    for j in range(width):
        i = len(pivots)
        r = next((r for r in range(i, len(rows)) if rows[r][j]), None)
        if r is None:
            continue
        rows[i], rows[r] = rows[r], rows[i]
        inverse = pow(rows[i][j], -1, PRIME)
        rows[i] = [b * inverse % PRIME for b in rows[i]]
        for r, row in enumerate(rows):
            if r != i and row[j]:
                rows[r] = [(a - row[j]*b) % PRIME for a, b in zip(row, rows[i])]
        pivots.append(j)
    basis = []
    for j in range(width):
        if j not in pivots:
            vector = [0] * width
            vector[j] = 1
            for i, k in enumerate(pivots):
                vector[k] = -rows[i][j] % PRIME
            basis.append(vector)
    return basis


def multiple_rows(degree, weight, monomials, previous):
    """Lift each relation of degree d-1 by each possible variable."""
    index = {term: i for i, term in enumerate(monomials)}
    rows = []
    for k, shift in enumerate(WEIGHTS):
        source = weight - shift
        if source not in previous:
            continue
        targets = []
        for term in groups(degree - 1)[source]:
            product = list(term)
            product[k] += 1
            targets.append(index[tuple(product)])
        for vector in previous[source]:
            row = [0] * len(monomials)
            for j, a in zip(targets, vector):
                row[j] = a
            rows.append(row)
    return rows


def verify(partition):
    m = sum(partition)
    # Integer versions of the two ceiling formulas.
    alpha = isqrt(12*m + 3) - 1
    last = isqrt(24*m + 15) - 3
    slope = last + 1
    previous, counts = {}, []
    for degree in range(last + 1):
        current, new_count = {}, 0
        for weight, monomials in groups(degree).items():
            exponents = [y + slope*w for _, _, y, w in monomials]
            width = len(exponents)
            # The i-th support is (t,t^slope), with t = i+2.
            values = [[pow(t, e, PRIME)*comb(e, h) % PRIME for e in exponents]
                      for t, length in enumerate(partition, start=2)
                      for h in range(length)]
            relations = nullspace(values, width)
            dim = max(0, width - m)
            if len(relations) != dim:
                raise ArithmeticError(('evaluation', partition, degree, weight))
            if not dim:
                continue
            current[weight] = relations
            rows = multiple_rows(degree, weight, monomials, previous)
            bound = min(dim, len(rows))
            rank = width - len(nullspace(rows, width))
            if rank != bound:
                raise ArithmeticError(('multiplication', partition, degree, weight))
            new_count += dim - rank
        previous = current
        if degree >= alpha:
            counts.append(new_count)
        elif new_count:
            raise ArithmeticError(('first degree', partition, degree))
    if tuple(counts) != EXPECTED[m]:
        raise ArithmeticError(('table', partition, counts))
    return dict(enumerate(counts, alpha))


if __name__ == '__main__':
    tested = 0
    for m in range(1, 10):
        for partition in partitions(m, m):
            counts = verify(partition)
            tested += 1
        print(f'm={m}   generators by degree = {counts}')
    print(f'Verified {tested} multiplicity partitions.')
