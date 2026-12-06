"""Replay the mixed-order degree-three sextic screen over the rationals."""

from functools import reduce
from math import gcd


def mul(lhs, rhs):
    out = {}
    for (t1, m1, v1), a in lhs.items():
        for (t2, m2, v2), b in rhs.items():
            if m1 + m2 + v1 + v2 <= 3:
                key = (t1 + t2, m1 + m2, v1 + v2)
                out[key] = out.get(key, 0) + a * b
    return out


def columns():
    for a in range(7):
        for b in range(7 - a):
            for c in range(7 - a - b):
                d = 6 - a - b - c
                out = {(b, 0, 0): 1}
                for _ in range(c):
                    out = mul(out, {(3, 0, 0): 1, (0, 0, 1): 1})
                for _ in range(d):
                    out = mul(out, {
                        (4, 0, 0): 2, (0, 1, 0): 2,
                        (1, 0, 1): 3, (0, 0, 1): -2,
                    })
                yield out


def rank(rows):
    pivots = {}
    for row in rows:
        while any(row):
            index = next(i for i, value in enumerate(row) if value)
            if index not in pivots:
                pivots[index] = row
                break
            pivot = pivots[index]
            row = [pivot[index] * x - row[index] * y for x, y in zip(row, pivot)]
            factor = reduce(gcd, row)
            if factor:
                row = [x // factor for x in row]
    return len(pivots)


def main():
    cols = list(columns())
    assert len(cols) == 84

    def coefficient(col, t, m, v):
        return col.get((t, m, v), 0)

    rows = []
    for t in range(29):
        for m, v in [(0, 0), (1, 0), (0, 1), (0, 2)]:
            rows.append([coefficient(col, t, m, v) for col in cols])
        rows.append([
            8 * coefficient(col, t - 2, 0, 3)
            + 16 * coefficient(col, t - 1, 0, 3)
            + 3 * coefficient(col, t, 1, 1) for col in cols
        ])

    # Four times the v^2 coefficient after m=(1-t/2)v.
    quadric_rows = []
    for t in range(0, 13, 3):
        quadric_rows.append([
            4 * coefficient(col, t, 0, 2)
            + 4 * coefficient(col, t, 1, 1)
            - 2 * coefficient(col, t - 1, 1, 1)
            + 4 * coefficient(col, t, 2, 0)
            - 4 * coefficient(col, t - 1, 2, 0)
            + coefficient(col, t - 2, 2, 0) for col in cols
        ])
    ranks = rank(rows), rank(rows + quadric_rows)
    assert ranks == (79, 82), ranks
    print(f"Exact ranks {ranks[0]}, {ranks[1]} (84 columns).")


if __name__ == "__main__":
    main()
