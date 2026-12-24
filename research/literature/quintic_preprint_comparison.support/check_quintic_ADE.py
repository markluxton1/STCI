"""Check the all-Du-Val-on-C part of Djaljapayan, Hexagon 2612.05475v1,
Proposition 4.7. Compare the four rows in markluxton1/STCI,
research/arguments/carriers/quintic_octic_ade_cover_and_triple.md, §4.
Python 3.10+, standard library only. Run with assertions on.

This enumerates necessary numerical data. It assumes the geometric inputs in
§§2 and 4 of the paper. It does not test geometric realization, non-Du-Val
marks, or nonnormal carriers. The surface may have other points off C.
"""
from collections import Counter
from fractions import Fraction
from functools import cache
from math import gcd, lcm
from typing import NamedTuple

if not __debug__:
    raise RuntimeError("Run without -O to enable consistency checks.")

# Every possible local index divides the common scale. All calculations exact.
unit = lcm(*range(1, 46))


class Mark(NamedTuple):
    label: str
    rank: int
    gradient: int
    # c(h), scaled by unit and indexed cyclically from h = 0
    values: tuple[int, ...]


def marks():
    # D4 has a single orbit of marked arms. E8 has no admissible mark.
    for N in range(2, 46):
        for k in range(1, min(N // 2, 13) + 1):
            residues = (k * h % N for h in range(N // gcd(N, k)))
            yield Mark(f"A{N-1}^{k}", N-1, k,
                       tuple(a * (N-a) * (unit // N) for a in residues))
    for n in range(4, 45):
        yield Mark(f"D{n}v", n, 2, (0, unit))
        if n > 4 and n // 2 <= 13:
            v = n * (unit // 4)
            yield Mark(f"D{n}s", n, n // 2, (0, v, unit, v) if n % 2 else (0, v))
    yield Mark("E6", 6, 2, (0, 4*unit//3, 4*unit//3))
    yield Mark("E7", 7, 3, (0, 3*unit//2))


types = sorted(marks(), key=lambda p: (p.rank, p.gradient, p.label))
assert len(types) == 482
for p in types:
    assert p.values[1] * (p.gradient+p.rank) <= unit * p.gradient * p.rank

# Take the largest rank first. For remaining rank m and upper bound j on
# type, the remaining correction has denominator dividing lcm(1,...,m+1)
# as well as the lcm of the individual denominators in types[:j].
prefix = [1]
for p in types:
    prefix.append(lcm(prefix[-1], unit // gcd(unit, p.values[1])))
denom = [lcm(*range(1, m+2)) for m in range(45)]


def enumerate_marks(j, m=44, r=13, v=46*unit//5):
    if v == 0:
        yield ()
        return
    # Concavity of xy/(x+y) and the verified local bound above.
    if v < 0 or v * (m+r) > unit * m * r or m*r == 0:
        return
    if v % (unit // gcd(prefix[j], denom[m])):
        return
    for i in range(j):
        p = types[i]
        if p.rank > m:
            break
        if p.gradient <= r and p.values[1] <= v:
            for tail in enumerate_marks(i+1, m-p.rank, r-p.gradient, v-p.values[1]):
                yield (p,) + tail


def corrections(row):
    """Compute K_h only on demand. The global index is the period used."""
    n = lcm(*(len(p.values) for p in row))

    @cache
    def K(h):
        value = sum(p.values[h % len(p.values)] for p in row)
        k, rem = divmod(5*value, unit)
        assert rem == 0
        return k

    return n, K


def section_failure(n, K):
    """First failure of (4.4), returned as h, d, chi, U, U_dual."""
    def chi(d, h):
        assert (d+h) % 5 == 0
        q, rem = divmod(d*(d-5) - K(h % n), 10)
        assert rem == 0
        return 5 + q

    def upper(d, h):
        if d < 0:
            return 0
        if d == 0:
            return int(h % n == 0)
        delta = chi(d, h) - chi(d-4, h-1)
        bound = upper(d-4, h-1) + max(0, delta)
        return min(bound, (0, 1, 1, 1, 2)[d]) if d <= 4 else bound

    for h in range(1, n):
        d = (-h) % 5
        x, a, b = chi(d, h), upper(d, h), upper(5-d, -h)
        if x > a + b:
            return h, d, x, a, b
    return None


def run():
    by_name = {p.label: p for p in types}
    rows = ((1,3,0,0,3), (0,1,0,0,4), (1,3,1,1,2), (0,1,1,1,3))
    names = ("A1^1", "A4^1", "A4^2", "A9^1", "A9^3")
    row3 = None
    for i, mult in enumerate(rows, 1):
        row = [by_name[x] for x, a in zip(names, mult) for _ in range(a)]
        n, K = corrections(row)
        assert n == 10 and K(2) == 54
        e2 = (K(3)-24)//10
        e3 = (K(4)+44)//10 - e2
        print("Row", i, "K1..5", [K(h) for h in range(1,6)],
              "e2,e3", (e2, e3), "restriction failure", section_failure(n, K))
        if i == 3:
            row3 = Counter(row)
            assert (e2,e3) == (2,7)

    initial, bounded, after = Counter(), Counter(), Counter()
    for row in enumerate_marks(len(types)):
        n, K = corrections(row)
        assert n % 5 == 0 and K(1) == 46
        b = 4*n//5
        initial[b] += 1
        # The weaker bounds used in the first three columns of the count.
        if n < 10 or K(2) < 54 or K(3) < 34 or K(4) < 26:
            continue
        if any(K(h) < (40 if 2*h == n else 30) for h in range(5, n, 5)):
            continue
        bounded[b] += 1
        failure = section_failure(n, K)
        if b == 56:
            print("b=56", [p.label for p in row], "failure", failure)
            assert (K(3),K(4),K(5)) == (54,36,30)
            assert failure == (4,1,1,0,0)
        if failure is None:
            after[b] += 1
            assert Counter(row) == row3
            print("Sole survivor", [p.label for p in row], "index", n)

    print("b_min   initial   bounds   section test")
    for b in sorted(bounded):
        print(f"{b:5} {initial[b]:9} {bounded[b]:8} {after[b]:14}")
    print("Totals", initial.total(), bounded.total(), after.total())
    assert (initial.total(), bounded.total(), after.total()) == (10709,466,1)
    assert max(initial) == 624 and after == {8:1}
    assert [bounded[i] for i in (16,24,28,48,56)] == [18,220,15,47,1]
    # Proposition 2.6 or the fixed-embedding cocycle is a separate input.
    print("The surviving (2,7) is excluded by Proposition 2.6.")


if __name__ == "__main__":
    run()

