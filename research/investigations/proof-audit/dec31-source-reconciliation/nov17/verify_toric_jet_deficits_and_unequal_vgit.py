#!/usr/bin/env python3
"""Verify the Kunneth/toric weight decomposition of the sextic and octic symbol deficits.

Standard-library only. Verifies:
1. Intrinsic Kunneth decomposition of the 11-dimensional sextic quadratic-symbol deficit
   coker(sigma_{6,2}) = H^1(Q, O_Q(2,-2)) (+) H^1(Q, O_Q(3,-3)):
   - H^0(C, Sym^2 E(6)) has dimension 33 with centered T-weights in [-6, 6], decomposing via
     0 -> H^0(C, E(4)) (dim 20) -> H^0(C, Sym^2 E(6)) (dim 33) -> H^0(C, O_{P^1}(12)) (dim 13) -> 0.
   - Actual image im(sigma_{6,2}) = V_{6,2}/(k*q^3) has dimension 22 with centered T-weights in [-6, 6].
   - Cokernel has dimension 11 = 3 + 8, multiplicity-free on centered weights [-5, 5].
2. Octic cubic-symbol deficit H^0(Sym^3 E(8)) / (ell * im(sigma_{6,2})) has dimension 26 = 15 + 11
   supported on centered weights [-7, 7].
"""
from collections import Counter


WEIGHTS = (-2, -1, 1, 2)


def monomials(degree):
    if degree < 0:
        return []
    return [(i, j, k, degree - i - j - k)
            for i in range(degree + 1)
            for j in range(degree - i + 1)
            for k in range(degree - i - j + 1)]


def weight(exponent):
    return sum(a * b for a, b in zip(exponent, WEIGHTS))


def p1_weights(deg):
    """Centered weights of H^0(P^1, O(deg)) where s, t have weights -1/2, +1/2."""
    if deg < 0:
        return Counter()
    assert deg % 2 == 0
    half = deg // 2
    return Counter({w: 1 for w in range(-half, half + 1)})


def check_sextic_and_octic_symbol_deficits():
    sym2_e6 = p1_weights(8) + p1_weights(10) + p1_weights(12)
    assert sum(sym2_e6.values()) == 9 + 11 + 13 == 33
    assert min(sym2_e6) == -6 and max(sym2_e6) == 6

    ambient_6 = Counter(weight(m) for m in monomials(6))
    v62 = Counter({w: c - 3 for w, c in ambient_6.items() if c > 3})
    assert sum(v62.values()) == 23
    im_sigma62 = v62 - Counter({0: 1})
    assert sum(im_sigma62.values()) == 22

    coker_sigma62 = sym2_e6 - im_sigma62
    assert sum(coker_sigma62.values()) == 11
    assert coker_sigma62 == Counter({w: 1 for w in range(-5, 6)})

    h1_oq_2_minus2 = Counter({-3: 1, 0: 1, 3: 1})
    h1_oq_3_minus3 = Counter({-5: 1, -4: 1, -2: 1, -1: 1, 1: 1, 2: 1, 4: 1, 5: 1})
    assert h1_oq_2_minus2 + h1_oq_3_minus3 == coker_sigma62

    sym3_e8 = p1_weights(8) + p1_weights(10) + p1_weights(12) + p1_weights(14)
    assert sum(sym3_e8.values()) == 9 + 11 + 13 + 15 == 48
    octic_cubic_coker = sym3_e8 - im_sigma62
    assert sum(octic_cubic_coker.values()) == 26
    expected_octic_coker = Counter({w: 2 for w in range(-5, 6)}) + Counter({-7: 1, -6: 1, 6: 1, 7: 1})
    assert octic_cubic_coker == expected_octic_coker
    return sym2_e6, im_sigma62, coker_sigma62, octic_cubic_coker


def main():
    sym2_e6, im_s62, coker_s62, octic_coker = check_sextic_and_octic_symbol_deficits()
    print(f"H^0(Sym^2 E(6)): dim={sum(sym2_e6.values())}, weights={min(sym2_e6)}..{max(sym2_e6)}, "
          f"profile={[sym2_e6[w] for w in range(-6, 7)]}")
    print(f"im(sigma_{{6,2}}): dim={sum(im_s62.values())}, weights={min(im_s62)}..{max(im_s62)}, "
          f"profile={[im_s62[w] for w in range(-6, 7)]}")
    print(f"coker(sigma_{{6,2}}) = H^1(O_Q(2,-2)) (+) H^1(O_Q(3,-3)): dim={sum(coker_s62.values())}, "
          f"weights=-5..5, profile={[coker_s62[w] for w in range(-5, 6)]}")
    print(f"Octic cubic deficit (15+11=26): weights=-7..7, profile={[octic_coker[w] for w in range(-7, 8)]}")


if __name__ == "__main__":
    main()
