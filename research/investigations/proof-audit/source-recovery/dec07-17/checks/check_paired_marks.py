#!/usr/bin/env python3
"""Check the finite determinant lemma in 'Two configurations on one line'.

Python 3.10+ with no third-party packages. By default verify all the cubic
and polar minors. Use --maximal to omit the smaller cubic minors, which
apply only to ordered generators. The Chow argument is uniform in the
choice of weight basis and is given in the note. All calculations are exact.
"""
import argparse
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations, combinations_with_replacement
from math import prod

LETTERS = "xyzw"
Q = ["".join(m) for m in combinations_with_replacement(LETTERS, 2)]
D = ["".join(m) for m in combinations_with_replacement(LETTERS, 3)]
F_ORDER = "xx xw xz zw zz yz yw yy ww xy".split()
G_ORDER = "xx yy".split()
WF = [-5 ** (12 - F_ORDER.index(q)) for q in Q]
WG = [5 ** (1 - G_ORDER.index(q)) if q in G_ORDER else 0 for q in Q]
# 12 times the normalized G vector. Its degree is fixed in each determinant.
POINT = [12, -8, -24, 12, 12, -16, 12, 12, 12, 3]
EXPECTED = {
    # size: (nonzero, a, c, d, e, beta)
    1: (80, 0, 0, 0, 0, 0),
    2: (2340, 0, 0, 0, 0, 0),
    3: (30768, 4, 0, 0, 0, 0),
    4: (190308, 56, 1, 1, 0, 0),
    5: (578304, 240, 7, 9, 0, 0),
    6: (855596, 386, 14, 24, 0, 0),
    7: (560632, 247, 10, 23, 1, 1),
    8: (120990, 51, 2, 6, 1, 0),
}
WITNESSES = {
    "a": "xxx xxy xxz xxw xyy xyw xzw yyz",
    "c": "xxx xxy xxz xxw xyw xzw yzz zww",
    "d": "xxx xxy xxz xxw xyz xzz xww yzw",
    "e": "xxy xyw xzw xww yyz yyw yzw zww",
}


def require(condition, evidence):
    if not condition:
        raise AssertionError(evidence)


def odd_crossings(rows, new_bit):
    """When appending a row, count previous rows with larger index."""
    return (rows // (new_bit << 1)).bit_count() % 2


@cache
def exterior(columns):
    """Wedge one generator's selected columns, keeping all terms.

    Keys are row masks. A coefficient monomial is a sorted tuple of indices
    into Q. Each value is a dictionary from such monomials to integers.
    """
    if not columns:
        return {0: {(): 1}}
    accum = defaultdict(Counter)
    for j, q in enumerate(Q):
        row = 1 << D.index("".join(sorted(columns[-1] + q, key=LETTERS.index)))
        for mask, poly in exterior(columns[:-1]).items():
            if mask & row:
                continue
            sign = 1 - 2 * odd_crossings(mask, row)
            target = accum[mask | row]
            for m, a in poly.items():
                target[tuple(sorted(m + (j,)))] += sign * a
    return {r: {m: a for m, a in p.items() if a}
            for r, p in accum.items() if any(p.values())}


@cache
def f_groups(columns):
    """Process F-monomials in increasing weight, with all their row choices."""
    groups = defaultdict(list)
    for mask, p in exterior(columns).items():
        flips = sum(1 << j for j in range(20) if odd_crossings(mask, 1 << j))
        for m, a in p.items():
            groups[m].append((mask, a, flips))
    return sorted(groups.items(), key=lambda item: sum(WF[i] for i in item[0]))


def signature(terms):
    """Remove the common monomial in the full ten G variables."""
    common = Counter(terms[0][0])
    for m, a in terms[1:]:
        common &= Counter(m)
    return sorted((tuple((Counter(m) - common).elements()), a) for m, a in terms)


def g_terms(*terms):
    return signature([(tuple(sorted(Q.index(s) for s in m.split())), a)
                      for a, m in terms])


TARGETS = {
    "a": g_terms((1, "xy zw"), (-1, "xz yw"), (1, "xw yz")),
    "c": g_terms((1, "xy zz zw ww"), (-1, "xz yw zz ww"),
                 (1, "xw yz zw zw"), (1, "xw yw zz zw")),
    "d": g_terms((1, "xy xw zz zw"), (-1, "xz xz yz ww"),
                 (-1, "xz xw yz zw"), (-1, "xz xw yw zz")),
    "e": g_terms((3, "yz ww"), (1, "yw zw")),
    "beta": g_terms((1, "yz zz ww"), (-1, "yz zw zw"), (-1, "yw zz zw")),
    "polar": g_terms((4, "zz ww"), (-1, "zw zw")),
}


@cache
def classify(poly):
    nonzero = [(m, a) for m, a in poly if a]
    if not nonzero:
        return None
    weight = min(sum(WG[i] for i in m) for m, a in nonzero)
    low = [(m, a) for m, a in nonzero if sum(WG[i] for i in m) == weight]
    if len(low) == 1:
        return "monomial"
    if sum(a * prod(POINT[i] for i in m) for m, a in low):
        return "other"
    test = signature(low)
    for name, target in TARGETS.items():
        if len(target) == len(test) and all(
            m == n and a * target[0][1] == b * test[0][1]
            for (m, a), (n, b) in zip(test, target)
        ):
            return name
    raise AssertionError(("unexpected vanishing initial", low))


def nonzero_minors(f_cols, g_cols):
    """Laplace expansion with F columns first and early exit per row set.

    Retire a row set only after a whole F group has been summed and the
    resulting G polynomial is nonzero. Every term of this group precedes
    every term of the next group in the indicated order.
    """
    done = set()
    right = exterior(g_cols)
    for _, group in f_groups(f_cols):
        current = {}
        for f_mask, coeff, flips in group:
            for g_mask, p in right.items():
                if f_mask & g_mask:
                    continue
                r = f_mask | g_mask
                if r in done:
                    continue
                scale = -coeff if (g_mask & flips).bit_count() % 2 else coeff
                if r not in current:
                    current[r] = p, scale
                else:
                    old, factor = current[r]
                    result = {m: a * factor for m, a in old.items()}
                    for m, a in p.items():
                        result[m] = result.get(m, 0) + scale * a
                    current[r] = result, 1
        for r, (p, factor) in current.items():
            # The remaining scalar is nonzero and cannot affect the test.
            name = classify(tuple(p.items()))
            if name is not None:
                done.add(r)
                yield r, name


def verify(size):
    counts = Counter()
    witnesses = {sum(1 << D.index(c) for c in s.split()): name
                 for name, s in WITNESSES.items()} if size == 8 else {}
    for nf in range(max(size - 4, 0), min(4, size) + 1):
        for fs in combinations(LETTERS, nf):
            for gs in combinations(LETTERS, size - nf):
                for r, name in nonzero_minors(fs, gs):
                    counts[name] += 1
                    if r in witnesses:
                        require(witnesses.pop(r) == name, (size, r, name))
    require(not witnesses, witnesses)
    row = (sum(counts.values()), *(counts[k] for k in ("a", "c", "d", "e", "beta")))
    require(row == EXPECTED[size] and not counts["polar"], (size, row))
    print(f"{size:4d}", *(f"{x:8d}" for x in row), flush=True)


# A packed monomial uses ten base-5 digits for F and ten for G. No exponent
# exceeds four, so multiplying monomials is integer addition without carries.
# F occupies the upper digits with the highest-priority label most significant.
BASE = 5 ** 10
F_CODE = [BASE * 5 ** (9 - F_ORDER.index(q)) for q in Q]
G_CODE = [5 ** j for j in range(10)]


@cache
def polar_entry(row, col):
    """Coefficients of the derivative in variable i of f_k G - g_k F."""
    k, i = divmod(row, 4)
    j = Q.index(LETTERS[min(i, col)] + LETTERS[max(i, col)])
    if k == j:
        return ()
    c = 1 + (i == col)
    return ((F_CODE[k] + G_CODE[j], c), (F_CODE[j] + G_CODE[k], -c))


@cache
def decode_g(code):
    return tuple(j for j in range(10) for _ in range((code // 5**j) % 5))


def polar_determinant(rows, cols):
    """Expand in the last column, caching only the lower orders."""
    if not cols:
        return ((0, 1),)
    p = defaultdict(int)
    for j, r in enumerate(rows):
        sign = (-1) ** (j + len(cols) - 1)
        for entry, coeff in polar_entry(r, cols[-1]):
            for m, c in lower(rows[:j]+rows[j+1:], cols[:-1]):
                p[entry + m] += sign * coeff * c
    return tuple((m, c) for m, c in p.items() if c)


lower = cache(polar_determinant)


def verify_polars():
    expected = {1: (144, 0), 2: (4608, 9), 3: (37552, 315), 4: (76146, 0)}
    print("Polar determinants, including mixed rows")
    print("size  nonzero   4h-1")
    for k in range(1, 5):
        total = hits = 0
        for cols in combinations(range(4), k):
            for rows in combinations(range(40), k):
                p = polar_determinant(rows, cols)
                if not p:
                    continue
                total += 1
                leading = max(m // BASE for m, c in p)
                q = tuple((decode_g(m % BASE), c) for m, c in p if m // BASE == leading)
                name = classify(q)
                require(name in ("other", "monomial", "polar"), (rows, cols, name))
                hits += name == "polar"
        require((total, hits) == expected[k], (k, total, hits))
        print(f"{k:4d} {total:8d} {hits:6d}", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--maximal", action="store_true", help="Omit smaller cubic minors.")
    args = parser.parse_args()
    require(len(set(a - b for a, b in zip(WF, WG))) == 10, "pencil weights")
    print("Cubic multiplication")
    print("size  nonzero        a        c        d        e     beta")
    for k in ([8] if args.maximal else range(8, 0, -1)):
        verify(k)
    print("All four cubic witnesses passed.")
    verify_polars()
    print("All selected checks passed.")


if __name__ == "__main__":
    main()
