#!/usr/bin/env python3
"""Finite lemma for "A double conic in the tropical boundary".

Use Python 3.10+ with the standard library. By default verify every square
minor of the 20 by 8 matrix. Use --maximal for the eight-row check alone.
All arithmetic is exact. The Chow-coordinate proof is in the note.
"""
import argparse
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations, combinations_with_replacement
from math import comb, prod

LETTERS = "xyzw"
Q = ["".join(m) for m in combinations_with_replacement(LETTERS, 2)]
D = ["".join(m) for m in combinations_with_replacement(LETTERS, 3)]
F_ORDER = "xx xw xz zw zz yw yz yy ww xy".split()
G_ORDER = "xx yy xy".split()
WF = [-5 ** (12 - F_ORDER.index(q)) for q in Q]
WG = [5 ** (2 - G_ORDER.index(q)) if q in G_ORDER else 0 for q in Q]
# 12 times (1,1,2,1,1,-4/3,1,1,1,1/4). The G degree is fixed in each minor.
POINT = [12, 12, 24, 12, 12, -16, 12, 12, 12, 3]
EXPECTED = {
    # size: (nonzero, alpha, beta, gamma)
    1: (80, 0, 0, 0),
    2: (2340, 0, 0, 0),
    3: (30768, 1, 0, 0),
    4: (190308, 25, 1, 0),
    5: (578304, 150, 11, 0),
    6: (855596, 326, 36, 0),
    7: (560632, 245, 43, 1),
    8: (120990, 45, 14, 1),
}
WITNESSES = {
    "alpha": "xxx xxy xxz xxw xyy xzz xzw xww",
    "beta":  "xxx xxy xxz xxw xyz xzz yzw zww",
    "gamma": "xxy xyw xzw xww yyz yyw yzw zww",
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
    "alpha": g_terms((1, "xz xz ww"), (-1, "xz xw zw"), (1, "xw xw zz")),
    "beta": g_terms((1, "yz zz ww"), (-1, "yz zw zw"), (-1, "yw zz zw")),
    "gamma": g_terms((3, "yz ww"), (1, "yw zw")),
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
    row = (sum(counts.values()), counts["alpha"], counts["beta"], counts["gamma"])
    require(row == EXPECTED[size], (size, row, EXPECTED[size]))
    total = comb(20, size) * comb(8, size)
    print(f"{size:4d} {total:10d} {row[0]:10d} {row[1]:6d} {row[2]:6d} {row[3]:6d}",
          flush=True)
    return row


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--maximal", action="store_true", help="Verify size eight only.")
    args = parser.parse_args()
    # The pencil minors all have distinct monomial weights.
    require(len(set(a - b for a, b in zip(WF, WG))) == 10, "pencil weights")
    print("size        all    nonzero  alpha   beta  gamma")
    sizes = [8] if args.maximal else range(8, 0, -1)
    rows = [verify(k) for k in sizes]
    total, a, b, c = map(sum, zip(*rows))
    print(f"Verified {total:,} nonzero minors. {a+b+c:,} initials vanish.")
    print("All three maximal witnesses passed.")


if __name__ == "__main__":
    main()
