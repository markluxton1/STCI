#!/usr/bin/env python3
"""Exact octic comparison kernels, basepoint-freeness, and proper residual pairs
across all 24 smooth first-compatible order-three roots on the completed slice.

Standard-library only. Reconstructs:
1. Modular irreducibility certificates for the quartic parity field K_4 (mod 19)
   and the degree-18 non-parity field K_18 = K_9[A]/(A^2 - X(B)) (mod 251).
2. The Q-linear splitting of V_{8,2} (dim 80) on both charts x_0 = 1 and x_3 = 1.
3. Exact ranks and kernel dimensions dim ker(rho_f) = 12 and dim ker(kappa_f) = 11 - h_f
   at all 24 roots (2 rational with h_f = 1, 4 in K_4 with h_f = 0, 18 in K_18 with h_f = 0).
4. Second-chart (x_3 = 1) polynomial divisibility for all 12 basis vectors of ker(rho_f)
   at all 24 roots using the local cubic lift G_inf extracted from S_3.
5. Basepoint-freeness of ker(kappa_f) on P^1 (surjective degree-1 multiplication map
   of rank 18/18, homogeneous common-zero divisor degree 0) across all 24 roots,
   together with explicit 1-step Bezout multiplier pairs on K_4 and K_18.
6. Explicit proper (8,8) complete-intersection pairs at (B,C) = (2,6) and (2,-10),
   certifying homogeneous multiplier coprimality on P^1, ambient gcd(F,G) = 1 via
   line restriction, and primitive quartic contact remainders at z = 0 coprime to
   f|_{z=0} = -4u^2 + 2v^2 (generic initial ideal type (2,4), multiplicity 8 along C_0,
   and residual degree 32).
"""

import ast
from fractions import Fraction as F
import json
import math
from pathlib import Path
import time

REPO = Path(__file__).resolve().parents[5]
COMP = REPO / "research" / "computations"


def load_prefix(filename, stop_name):
    path = COMP / filename
    tree = ast.parse(path.read_text())
    stop = next(
        i
        for i, node in enumerate(tree.body)
        if isinstance(node, ast.Assign)
        and any(isinstance(t, ast.Name) and t.id == stop_name for t in node.targets)
    )
    env = {"__file__": str(path), "__name__": "certificate_input"}
    exec(compile(ast.Module(body=tree.body[:stop], type_ignores=[]), str(path), "exec"), env)
    return env


# ---------------------------------------------------------------------------
# 1. Modular polynomial arithmetic over F_p for field irreducibility checks
# ---------------------------------------------------------------------------

def fp_trim(a, p):
    out = [x % p for x in a]
    while out and out[-1] == 0:
        out.pop()
    return out


def fp_add(a, b, p):
    n = max(len(a), len(b))
    return fp_trim([(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)], p)


def fp_sub(a, b, p):
    n = max(len(a), len(b))
    return fp_trim([(a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0) for i in range(n)], p)


def fp_mul(a, b, p):
    if not a or not b:
        return []
    out = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                if bj:
                    out[i + j] = (out[i + j] + ai * bj) % p
    return fp_trim(out, p)


def fp_mod(a, b, p):
    a = fp_trim(a, p)
    b = fp_trim(b, p)
    assert b
    inv_lc = pow(b[-1], -1, p)
    deg_b = len(b) - 1
    while len(a) >= len(b) and a:
        coeff = (a[-1] * inv_lc) % p
        shift = len(a) - 1 - deg_b
        for i, bc in enumerate(b):
            a[shift + i] = (a[shift + i] - coeff * bc) % p
        a = fp_trim(a, p)
    return a


def fp_gcd(a, b, p):
    a = fp_trim(a, p)
    b = fp_trim(b, p)
    while b:
        a, b = b, fp_mod(a, b, p)
    if a:
        inv_lc = pow(a[-1], -1, p)
        a = [(x * inv_lc) % p for x in a]
    return a


def fp_powmod(base, exp, mod_poly, p):
    res = [1]
    cur = fp_mod(base, mod_poly, p)
    e = exp
    while e > 0:
        if e & 1:
            res = fp_mod(fp_mul(res, cur, p), mod_poly, p)
        cur = fp_mod(fp_mul(cur, cur, p), mod_poly, p)
        e >>= 1
    return res


def fp_is_irreducible(poly, p):
    f = fp_trim(poly, p)
    n = len(f) - 1
    if n <= 0 or poly[-1] % p == 0:
        return False
    x = [0, 1]
    # Prime divisors of n
    d = 2
    m = n
    prime_divs = []
    while d * d <= m:
        if m % d == 0:
            prime_divs.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        prime_divs.append(m)
    for l in prime_divs:
        xq = fp_powmod(x, p ** (n // l), f, p)
        g = fp_gcd(fp_sub(xq, x, p), f, p)
        if len(g) > 1:
            return False
    xn = fp_powmod(x, p ** n, f, p)
    return fp_sub(xn, x, p) == []


def certify_number_fields():
    # K_4: P(B) = 3 B^4 - 22 B^3 - 92 B^2 - 88 B + 48 mod 19
    P4 = [48, -88, -92, -22, 3]
    assert fp_is_irreducible(P4, 19), "P4 failed irreducibility mod 19"

    # K_9: P_9(B) mod 251
    P9 = [
        58870912, 119321280, 80572544, 8264096,
        -16074040, -8388388, -1138436, 341525,
        144531, 15849,
    ]
    p = 251
    assert P9[-1] % p != 0
    assert fp_is_irreducible(P9, p), "P9 failed irreducibility mod 251"

    # In F_{251}[B]/(P_9(B)), check X(B) = -(B-2)(3B-2)^2 H(B) / (4(17B+38)Q(B)) is a non-square
    num_X = fp_mul(
        [p - 1],
        fp_mul(
            [-2, 1],
            fp_mul(fp_mul([-2, 3], [-2, 3], p), [556, 718, 333, 60], p),
            p,
        ),
        p,
    )
    den_X = fp_mul([4], fp_mul([38, 17], [584, 431, 93], p), p)
    num_mod = fp_mod(num_X, P9, p)
    den_mod = fp_mod(den_X, P9, p)
    assert num_mod and den_mod
    # X^{(p^9 - 1)/2} == num^{(p^9-1)/2} * (den^{(p^9-1)/2})^{-1} mod (p, P9)
    half_order = (p ** 9 - 1) // 2
    e_num = fp_powmod(num_mod, half_order, P9, p)
    e_den = fp_powmod(den_mod, half_order, P9, p)
    assert e_num in ([1], [p - 1]) and e_den in ([1], [p - 1])
    euler_val = (e_num[0] * pow(e_den[0], -1, p)) % p
    assert euler_val == p - 1, f"Expected Euler criterion -1 mod {p}, got {euler_val}"
    return {
        "K4_irreducible_mod_19": True,
        "P9_irreducible_mod_251": True,
        "X_nonsquare_in_F_251_9": True,
    }


# ---------------------------------------------------------------------------
# 2. Exact number-field and polynomial arithmetic over Q
# ---------------------------------------------------------------------------

def qpoly_trim(p):
    out = list(p)
    while out and out[-1] == 0:
        out.pop()
    return out


def qpoly_sub(a, b):
    n = max(len(a), len(b))
    return qpoly_trim([(a[i] if i < len(a) else F(0)) - (b[i] if i < len(b) else F(0)) for i in range(n)])


def qpoly_mul(a, b):
    if not a or not b:
        return []
    out = [F(0)] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                if bj:
                    out[i + j] += ai * bj
    return qpoly_trim(out)


def qpoly_divmod(a, b):
    a = qpoly_trim(a)
    b = qpoly_trim(b)
    assert b
    deg_b = len(b) - 1
    inv_lc = F(1) / b[-1]
    q = [F(0)] * max(0, len(a) - len(b) + 1)
    r = list(a)
    while len(r) >= len(b) and r:
        deg_r = len(r) - 1
        coeff = r[-1] * inv_lc
        shift = deg_r - deg_b
        q[shift] = coeff
        for i, bc in enumerate(b):
            r[shift + i] -= coeff * bc
        r = qpoly_trim(r)
    return qpoly_trim(q), r


def qpoly_gcd(a, b):
    a = qpoly_trim(a)
    b = qpoly_trim(b)
    while b:
        _, r = qpoly_divmod(a, b)
        a, b = b, r
    if a:
        inv_lc = F(1) / a[-1]
        a = [x * inv_lc for x in a]
    return a


def qpoly_extgcd(a, b):
    old_r, r = qpoly_trim(a), qpoly_trim(b)
    old_s, s = [F(1)], []
    old_t, t = [], [F(1)]
    while r:
        q, rem = qpoly_divmod(old_r, r)
        old_r, r = r, rem
        old_s, s = s, qpoly_sub(old_s, qpoly_mul(q, s))
        old_t, t = t, qpoly_sub(old_t, qpoly_mul(q, t))
    if old_r:
        inv_lc = F(1) / old_r[-1]
        old_r = [x * inv_lc for x in old_r]
        old_s = [x * inv_lc for x in old_s]
        old_t = [x * inv_lc for x in old_t]
    return old_r, old_s, old_t


class FastNumberField:
    """Exact arithmetic in Q[t]/(mod_poly) using integer coefficient vectors and a common denominator."""

    def __init__(self, mod_int_coeffs):
        self.mod = list(mod_int_coeffs)
        self.deg = len(self.mod) - 1
        self.lc = self.mod[-1]
        self.zero = ([0] * self.deg, 1)
        self.one = ([1] + [0] * (self.deg - 1), 1)
        self._precompute_reduction()

    def _precompute_reduction(self):
        d = self.deg
        lc = self.lc
        self.power_red = []
        cur = [-self.mod[i] for i in range(d)]
        self.power_red.append((cur, lc))
        for k in range(d + 1, 2 * d - 1):
            lead = cur[d - 1]
            nxt = [0] * d
            for i in range(1, d):
                nxt[i] = cur[i - 1] * lc
            for i in range(d):
                nxt[i] -= lead * self.mod[i]
            cur = nxt
            self.power_red.append((cur, lc ** (k - d + 1)))

    def _simplify(self, nums, den):
        if den < 0:
            den = -den
            nums = [-x for x in nums]
        if not any(nums):
            return self.zero
        g = den
        for x in nums:
            if x:
                g = math.gcd(g, abs(x))
                if g == 1:
                    break
        if g > 1:
            nums = [x // g for x in nums]
            den //= g
        return (nums, den)

    def const(self, c):
        c = F(c)
        if c == 0:
            return self.zero
        return ([c.numerator] + [0] * (self.deg - 1), c.denominator)

    def from_q_list(self, q_list):
        den = 1
        for x in q_list:
            if x:
                den = math.lcm(den, F(x).denominator)
        nums = [0] * self.deg
        for i, x in enumerate(q_list):
            if x:
                fx = F(x)
                nums[i] = fx.numerator * (den // fx.denominator)
        return self._simplify(nums, den)

    def neg(self, a):
        if not any(a[0]):
            return self.zero
        return ([-x for x in a[0]], a[1])

    def add(self, a, b):
        if not any(a[0]):
            return b
        if not any(b[0]):
            return a
        na, da = a
        nb, db = b
        g = math.gcd(da, db)
        fa = db // g
        fb = da // g
        nums = [x * fa + y * fb for x, y in zip(na, nb)]
        return self._simplify(nums, da * fa)

    def sub(self, a, b):
        if not any(b[0]):
            return a
        if not any(a[0]):
            return ([-x for x in b[0]], b[1])
        na, da = a
        nb, db = b
        g = math.gcd(da, db)
        fa = db // g
        fb = da // g
        nums = [x * fa - y * fb for x, y in zip(na, nb)]
        return self._simplify(nums, da * fa)

    def mul(self, a, b):
        if not any(a[0]) or not any(b[0]):
            return self.zero
        na, da = a
        nb, db = b
        d = self.deg
        prod = [0] * (2 * d - 1)
        for i, xi in enumerate(na):
            if xi:
                for j, yj in enumerate(nb):
                    if yj:
                        prod[i + j] += xi * yj
        max_deg = 2 * d - 2
        while max_deg >= d and prod[max_deg] == 0:
            max_deg -= 1
        if max_deg < d:
            return self._simplify(prod[:d], da * db)
        scale_lc = self.lc ** (max_deg - d + 1)
        res = [prod[i] * scale_lc for i in range(d)]
        for k in range(d, max_deg + 1):
            pk = prod[k]
            if pk:
                red_vec, red_den = self.power_red[k - d]
                mult = pk * (scale_lc // red_den)
                for i in range(d):
                    res[i] += mult * red_vec[i]
        return self._simplify(res, da * db * scale_lc)

    def inv(self, a):
        assert any(a[0]), "Division by zero"
        na, da = a
        g, s, _ = qpoly_extgcd([F(x) for x in na], [F(x) for x in self.mod])
        assert len(g) == 1, f"Non-invertible element: {g}"
        s_padded = [s[i] * da if i < len(s) else F(0) for i in range(self.deg)]
        return self.from_q_list(s_padded)

    def div(self, a, b):
        return self.mul(a, self.inv(b))


class FastQuadraticExtension:
    """Exact arithmetic in K[A]/(A^2 - X) with parity short-circuiting."""

    def __init__(self, base_field, X_elem):
        self.K = base_field
        self.X = X_elem
        self.zero = (base_field.zero, base_field.zero)
        self.one = (base_field.one, base_field.zero)

    def const(self, c):
        return (self.K.const(c), self.K.zero)

    def from_base(self, b):
        return (b, self.K.zero)

    def neg(self, x):
        return (self.K.neg(x[0]), self.K.neg(x[1]))

    def add(self, x, y):
        return (self.K.add(x[0], y[0]), self.K.add(x[1], y[1]))

    def sub(self, x, y):
        return (self.K.sub(x[0], y[0]), self.K.sub(x[1], y[1]))

    def mul(self, x, y):
        x0, x1 = x
        y0, y1 = y
        z = self.K.zero
        if x1 == z and y1 == z:
            return (self.K.mul(x0, y0), z)
        if x0 == z and y0 == z:
            return (self.K.mul(self.K.mul(x1, y1), self.X), z)
        if x1 == z and y0 == z:
            return (z, self.K.mul(x0, y1))
        if x0 == z and y1 == z:
            return (z, self.K.mul(x1, y0))
        r0 = self.K.add(self.K.mul(x0, y0), self.K.mul(self.K.mul(x1, y1), self.X))
        r1 = self.K.add(self.K.mul(x0, y1), self.K.mul(x1, y0))
        return (r0, r1)

    def inv(self, x):
        x0, x1 = x
        z = self.K.zero
        if x1 == z:
            return (self.K.inv(x0), z)
        if x0 == z:
            return (z, self.K.inv(self.K.mul(x1, self.X)))
        norm = self.K.sub(self.K.mul(x0, x0), self.K.mul(self.K.mul(x1, x1), self.X))
        inv_norm = self.K.inv(norm)
        return (self.K.mul(x0, inv_norm), self.K.neg(self.K.mul(x1, inv_norm)))

    def div(self, x, y):
        return self.mul(x, self.inv(y))


def field_rref_nullspace(field, matrix, ncols):
    a = [row[:] for row in matrix]
    nrow = len(a)
    pivots = []
    pivot_row = 0
    for c in range(ncols):
        p = next((r for r in range(pivot_row, nrow) if a[r][c] != field.zero), None)
        if p is None:
            continue
        a[pivot_row], a[p] = a[p], a[pivot_row]
        inv_piv = field.inv(a[pivot_row][c])
        a[pivot_row] = [field.mul(x, inv_piv) for x in a[pivot_row]]
        for r in range(nrow):
            if r != pivot_row and a[r][c] != field.zero:
                factor = a[r][c]
                a[r] = [field.sub(x, field.mul(factor, y)) for x, y in zip(a[r], a[pivot_row])]
        pivots.append(c)
        pivot_row += 1
        if pivot_row == nrow:
            break
    free = [c for c in range(ncols) if c not in pivots]
    basis = []
    for f_col in free:
        vec = [field.zero] * ncols
        vec[f_col] = field.one
        for r, p_col in enumerate(pivots):
            vec[p_col] = field.neg(a[r][f_col])
        basis.append(vec)
    return len(pivots), pivots, basis, a[:pivot_row]


def field_solve(field, matrix, rhs):
    aug = [list(row) + [v] for row, v in zip(matrix, rhs)]
    ncol = len(matrix[0])
    nrow = len(aug)
    rank = 0
    pivots = []
    for j in range(ncol):
        piv = next((i for i in range(rank, nrow) if aug[i][j] != field.zero), None)
        if piv is None:
            continue
        aug[rank], aug[piv] = aug[piv], aug[rank]
        inv_d = field.inv(aug[rank][j])
        aug[rank] = [field.mul(x, inv_d) for x in aug[rank]]
        for i in range(nrow):
            if i != rank and aug[i][j] != field.zero:
                c = aug[i][j]
                aug[i] = [field.sub(x, field.mul(c, y)) for x, y in zip(aug[i], aug[rank])]
        pivots.append(j)
        rank += 1
    for row in aug:
        if all(x == field.zero for x in row[:-1]) and row[-1] != field.zero:
            return rank, pivots, None
    sol = [field.zero] * ncol
    for i, j in enumerate(pivots):
        sol[j] = aug[i][-1]
    for row, v in zip(matrix, rhs):
        acc = field.zero
        for x, y in zip(row, sol):
            acc = field.add(acc, field.mul(x, y))
        assert acc == v
    return rank, pivots, sol


def eval_qpoly_in_field(field, coeffs_dict, values):
    acc = field.zero
    for m, c in coeffs_dict.items():
        term = field.const(c)
        for idx in m:
            term = field.mul(term, values[idx])
        acc = field.add(acc, term)
    return acc


def fpoly_trim(field, coeffs):
    out = list(coeffs)
    while out and out[-1] == field.zero:
        out.pop()
    return out


def fpoly_add(field, a, b):
    n = max(len(a), len(b))
    return fpoly_trim(
        field,
        [field.add(a[i] if i < len(a) else field.zero, b[i] if i < len(b) else field.zero) for i in range(n)],
    )


def fpoly_sub(field, a, b):
    n = max(len(a), len(b))
    return fpoly_trim(
        field,
        [field.sub(a[i] if i < len(a) else field.zero, b[i] if i < len(b) else field.zero) for i in range(n)],
    )


def fpoly_scale(field, a, c):
    if c == field.zero:
        return []
    return fpoly_trim(field, [field.mul(x, c) for x in a])


def fpoly_mul(field, a, b):
    a = fpoly_trim(field, a)
    b = fpoly_trim(field, b)
    if not a or not b:
        return []
    out = [field.zero] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        if ai != field.zero:
            for j, bj in enumerate(b):
                if bj != field.zero:
                    out[i + j] = field.add(out[i + j], field.mul(ai, bj))
    return fpoly_trim(field, out)


# ---------------------------------------------------------------------------
# 3. Chart expansions (x_0 = 1 and x_3 = 1) and Q-linear splitting of V_{8,2}
# ---------------------------------------------------------------------------

def clean(p):
    return {m: c for m, c in p.items() if c}


def add(*ps):
    out = {}
    for p in ps:
        for m, c in p.items():
            out[m] = out.get(m, F(0)) + c
    return clean(out)


def scale(p, c):
    return clean({m: c * v for m, v in p.items()})


def mul(p, q, max_normal=3):
    out = {}
    for (i, j, k), a in p.items():
        for (r, s, t), b in q.items():
            if i + j + r + s <= max_normal:
                key = (i + r, j + s, k + t)
                out[key] = out.get(key, F(0)) + a * b
    return clean(out)


def power(p, e, max_normal=3):
    out = {(0, 0, 0): F(1)}
    for _ in range(e):
        out = mul(out, p, max_normal=max_normal)
    return out


def monomials(total):
    return [
        (total - b - c - d, b, c, d)
        for b in range(total + 1)
        for c in range(total - b + 1)
        for d in range(total - b - c + 1)
    ]


def expand_octic_chart0(mono, max_normal=3):
    """Expand x_0^a x_1^b x_2^c x_3^d on x_0 = 1:
    (x_0, x_1, x_2, x_3) = (1, z, z^3 + v, z^4 + u + (3/2) z v).
    """
    _, b, c, d = mono
    z = {(0, 0, 1): F(1)}
    u = {(1, 0, 0): F(1)}
    v = {(0, 1, 0): F(1)}
    x1 = z
    x2 = add(power(z, 3, max_normal), v)
    x3 = add(power(z, 4, max_normal), u, scale(mul(z, v, max_normal), F(3, 2)))
    return mul(
        mul(power(x1, b, max_normal), power(x2, c, max_normal), max_normal=max_normal),
        power(x3, d, max_normal),
        max_normal=max_normal,
    )


def expand_octic_infinity(mono, max_normal=3):
    """Expand x_0^a x_1^b x_2^c x_3^d on x_3 = 1:
    (x_0, x_1, x_2, x_3) = (w^4 + 3 w U + V/2, w^3 + 2 U, w, 1).
    """
    a, b, c, _ = mono
    w = {(0, 0, 1): F(1)}
    U = {(1, 0, 0): F(1)}
    V = {(0, 1, 0): F(1)}
    x0 = add(power(w, 4, max_normal), scale(mul(w, U, max_normal), F(3)), scale(V, F(1, 2)))
    x1 = add(power(w, 3, max_normal), scale(U, F(2)))
    x2 = w
    return mul(
        mul(power(x0, a, max_normal), power(x1, b, max_normal), max_normal=max_normal),
        power(x2, c, max_normal),
        max_normal=max_normal,
    )


def rref_nullspace_q(matrix, ncols):
    a = [row[:] for row in matrix]
    nrow = len(a)
    pivots = []
    pivot_row = 0
    for c in range(ncols):
        p = next((r for r in range(pivot_row, nrow) if a[r][c] != 0), None)
        if p is None:
            continue
        a[pivot_row], a[p] = a[p], a[pivot_row]
        inv = F(1) / a[pivot_row][c]
        a[pivot_row] = [x * inv for x in a[pivot_row]]
        for r in range(nrow):
            if r != pivot_row and a[r][c] != 0:
                factor = a[r][c]
                a[r] = [x - factor * y for x, y in zip(a[r], a[pivot_row])]
        pivots.append(c)
        pivot_row += 1
        if pivot_row == nrow:
            break
    free = [c for c in range(ncols) if c not in pivots]
    basis = []
    for f_col in free:
        vec = [F(0)] * ncols
        vec[f_col] = F(1)
        for r, p_col in enumerate(pivots):
            vec[p_col] = -a[r][f_col]
        basis.append(vec)
    return len(pivots), basis


def precompute_q_split():
    source_monomials = monomials(8)
    expanded_0 = [expand_octic_chart0(m, max_normal=3) for m in source_monomials]
    expanded_0_deg4 = [expand_octic_chart0(m, max_normal=4) for m in source_monomials]
    expanded_inf = [expand_octic_infinity(m, max_normal=3) for m in source_monomials]

    base_keys = sorted({key for p in expanded_0 for key in p if key[0] + key[1] <= 1})
    base_matrix = [[col.get(key, F(0)) for col in expanded_0] for key in base_keys]
    base_rank, source_kernel = rref_nullspace_q(base_matrix, len(expanded_0))
    assert len(source_monomials) == 165 and base_rank == 85 and len(source_kernel) == 80

    source_0 = []
    source_inf = []
    for vec in source_kernel:
        p0, pinf = {}, {}
        for coeff, exp0, expi in zip(vec, expanded_0, expanded_inf):
            if coeff:
                p0 = add(p0, scale(exp0, coeff))
                pinf = add(pinf, scale(expi, coeff))
        assert all(i + j >= 2 for (i, j, _) in p0)
        assert all(i + j >= 2 for (i, j, _) in pinf)
        source_0.append(p0)
        source_inf.append(pinf)

    quad_keys = [(2 - i, i, k) for i in range(3) for k in range(19)]   # 57
    cubic_keys = [(3 - i, i, k) for i in range(4) for k in range(18)]  # 72
    nsource = len(source_0)

    M_quad = [[col.get(k, F(0)) for col in source_0] for k in quad_keys]
    M_cubic = [[col.get(k, F(0)) for col in source_0] for k in cubic_keys]
    M_quad_inf = [[col.get(k, F(0)) for col in source_inf] for k in quad_keys]
    M_cubic_inf = [[col.get(k, F(0)) for col in source_inf] for k in cubic_keys]

    aug = [M_quad[r] + [F(1) if r == c else F(0) for c in range(57)] for r in range(57)]
    pivots = []
    pivot_row = 0
    for c in range(nsource):
        p = next((r for r in range(pivot_row, 57) if aug[r][c] != 0), None)
        if p is None:
            continue
        aug[pivot_row], aug[p] = aug[p], aug[pivot_row]
        inv_p = F(1) / aug[pivot_row][c]
        aug[pivot_row] = [x * inv_p for x in aug[pivot_row]]
        for r in range(57):
            if r != pivot_row and aug[r][c] != 0:
                factor = aug[r][c]
                aug[r] = [x - factor * y for x, y in zip(aug[r], aug[pivot_row])]
        pivots.append(c)
        pivot_row += 1
    assert pivot_row == 57

    R_source = [[F(0)] * 57 for _ in range(nsource)]
    for r, p_col in enumerate(pivots):
        R_source[p_col] = aug[r][nsource:]

    L_cubic = [
        [sum(M_cubic[r][s] * R_source[s][j] for s in range(nsource)) for j in range(57)]
        for r in range(72)
    ]
    L_quad_inf = [
        [sum(M_quad_inf[r][s] * R_source[s][j] for s in range(nsource)) for j in range(57)]
        for r in range(57)
    ]
    L_cubic_inf = [
        [sum(M_cubic_inf[r][s] * R_source[s][j] for s in range(nsource)) for j in range(57)]
        for r in range(72)
    ]

    free_cols = [c for c in range(nsource) if c not in pivots]
    V83_basis = []
    for f_col in free_cols:
        vec = [F(0)] * nsource
        vec[f_col] = F(1)
        for r, p_col in enumerate(pivots):
            vec[p_col] = -aug[r][f_col]
        V83_basis.append(vec)

    W_cubic_all = [
        [sum(M_cubic[r][s] * V83_basis[j][s] for s in range(nsource)) for j in range(23)]
        for r in range(72)
    ]
    w_rank, w_ker = rref_nullspace_q(W_cubic_all, 23)
    assert w_rank == 22 and len(w_ker) == 1
    drop_j = next(j for j in range(23) if w_ker[0][j] != 0)
    keep_js = [j for j in range(23) if j != drop_j]
    W_22 = [[W_cubic_all[r][j] for j in keep_js] for r in range(72)]
    V83_22 = [V83_basis[j] for j in keep_js]
    W_22_inf = [
        [sum(M_cubic_inf[r][s] * V83_22[j][s] for s in range(nsource)) for j in range(22)]
        for r in range(72)
    ]
    q4_source_vec = [sum(V83_basis[j][s] * w_ker[0][j] for j in range(23)) for s in range(nsource)]
    # Verify q4_source_vec has vanishing quadratic and cubic layers on x_3 = 1 as well:
    for r in range(57):
        assert sum(M_quad_inf[r][s] * q4_source_vec[s] for s in range(nsource)) == 0
    for r in range(72):
        assert sum(M_cubic_inf[r][s] * q4_source_vec[s] for s in range(nsource)) == 0

    quad_idx = {k: idx for idx, k in enumerate(quad_keys)}
    cubic_idx = {k: idx for idx, k in enumerate(cubic_keys)}
    return {
        "source_monomials": source_monomials,
        "source_kernel": source_kernel,
        "source_0": source_0,
        "source_inf": source_inf,
        "expanded_0_deg4": expanded_0_deg4,
        "quad_keys": quad_keys,
        "cubic_keys": cubic_keys,
        "quad_idx": quad_idx,
        "cubic_idx": cubic_idx,
        "R_source": R_source,
        "L_cubic": L_cubic,
        "L_quad_inf": L_quad_inf,
        "L_cubic_inf": L_cubic_inf,
        "W_22": W_22,
        "W_22_inf": W_22_inf,
        "V83_22": V83_22,
        "q4_source_vec": q4_source_vec,
    }


def reduce_cubic_mod_f(field, cubic_vec, f_coeffs, cubic_idx):
    """Division-free reduction of a 72-vector in cubic space modulo f*(l*u + m*v) on x_0 = 1."""
    comp = [[cubic_vec[cubic_idx[(3 - i, i, k)]] for k in range(18)] for i in range(4)]
    a, b, c = f_coeffs
    assert c[2] == field.const(-1)

    m_coeffs = [field.zero] * 16
    for deg in range(15, -1, -1):
        val = comp[3][deg + 2]
        if val != field.zero:
            m_val = field.neg(val)
            m_coeffs[deg] = m_val
            for j in range(3):
                if a[j] != field.zero:
                    comp[1][deg + j] = field.sub(comp[1][deg + j], field.mul(m_val, a[j]))
                if b[j] != field.zero:
                    comp[2][deg + j] = field.sub(comp[2][deg + j], field.mul(m_val, b[j]))
                if c[j] != field.zero:
                    comp[3][deg + j] = field.sub(comp[3][deg + j], field.mul(m_val, c[j]))
    assert all(comp[3][k] == field.zero for k in range(2, 18))

    l_coeffs = [field.zero] * 16
    for deg in range(15, -1, -1):
        val = comp[2][deg + 2]
        if val != field.zero:
            l_val = field.neg(val)
            l_coeffs[deg] = l_val
            for j in range(3):
                if a[j] != field.zero:
                    comp[0][deg + j] = field.sub(comp[0][deg + j], field.mul(l_val, a[j]))
                if b[j] != field.zero:
                    comp[1][deg + j] = field.sub(comp[1][deg + j], field.mul(l_val, b[j]))
                if c[j] != field.zero:
                    comp[2][deg + j] = field.sub(comp[2][deg + j], field.mul(l_val, c[j]))
    assert all(comp[2][k] == field.zero for k in range(2, 18))

    rem_40 = comp[0] + comp[1] + comp[2][:2] + comp[3][:2]
    return rem_40, l_coeffs, m_coeffs


def verify_infinity_chart_field(field, f_coeffs, G_inf_dict, quad_inf_57, cub_inf_72, alpha_vec, quad_idx, cubic_idx):
    """Verify on x_3 = 1 over any FastNumberField / FastQuadraticExtension:
    F_{2,inf} = alpha_inf(w) * f_inf(w, U, V),
    F_{3,inf} - alpha_inf(w) * G_inf(w, U, V) = f_inf(w, U, V) * (l_inf(w) U + m_inf(w) V).
    """
    alpha_inf = [alpha_vec[16 - k] for k in range(17)]
    f_inf = [[f_coeffs[i][2 - k] for k in range(3)] for i in range(3)]

    for (u_exp, v_exp), fp in zip([(2, 0), (1, 1), (0, 2)], f_inf):
        for k in range(19):
            expected = field.zero
            for ai in range(17):
                if 0 <= k - ai <= 2 and alpha_inf[ai] != field.zero and fp[k - ai] != field.zero:
                    expected = field.add(expected, field.mul(alpha_inf[ai], fp[k - ai]))
            actual = quad_inf_57[quad_idx[(u_exp, v_exp, k)]]
            assert actual == expected, f"x3=1 quadratic mismatch at {(u_exp, v_exp, k)}"

    res3 = [[cub_inf_72[cubic_idx[(3 - i, i, k)]] for k in range(18)] for i in range(4)]
    for (u_exp, v_exp, w_exp), g_val in G_inf_dict.items():
        if g_val != field.zero:
            comp_idx = 3 - u_exp
            for ai in range(17):
                if alpha_inf[ai] != field.zero:
                    res3[comp_idx][ai + w_exp] = field.sub(
                        res3[comp_idx][ai + w_exp], field.mul(alpha_inf[ai], g_val)
                    )

    a_inf, b_inf, c_inf = f_inf
    assert c_inf[0] == field.const(-1)
    for deg in range(16):
        val = res3[3][deg]
        if val != field.zero:
            m_val = field.neg(val)
            for j in range(3):
                if a_inf[j] != field.zero:
                    res3[1][deg + j] = field.sub(res3[1][deg + j], field.mul(m_val, a_inf[j]))
                if b_inf[j] != field.zero:
                    res3[2][deg + j] = field.sub(res3[2][deg + j], field.mul(m_val, b_inf[j]))
                if c_inf[j] != field.zero:
                    res3[3][deg + j] = field.sub(res3[3][deg + j], field.mul(m_val, c_inf[j]))
    assert all(res3[3][k] == field.zero for k in range(18))

    for deg in range(16):
        val = res3[2][deg]
        if val != field.zero:
            l_val = field.neg(val)
            for j in range(3):
                if a_inf[j] != field.zero:
                    res3[0][deg + j] = field.sub(res3[0][deg + j], field.mul(l_val, a_inf[j]))
                if b_inf[j] != field.zero:
                    res3[1][deg + j] = field.sub(res3[1][deg + j], field.mul(l_val, b_inf[j]))
                if c_inf[j] != field.zero:
                    res3[2][deg + j] = field.sub(res3[2][deg + j], field.mul(l_val, c_inf[j]))
    for i in range(4):
        assert all(res3[i][k] == field.zero for k in range(18))


def analyze_stratum(name, field, f_coeffs, first, full, split):
    t0 = time.time()
    quad_idx = split["quad_idx"]
    cubic_idx = split["cubic_idx"]
    L_cubic = split["L_cubic"]
    L_quad_inf = split["L_quad_inf"]
    L_cubic_inf = split["L_cubic_inf"]
    W_22 = split["W_22"]
    W_22_inf = split["W_22_inf"]

    f_flat = [c for row in f_coeffs for c in row]
    point = dict(zip(first["VARIABLES"], f_flat))

    def eval_first(entry):
        acc = field.zero
        for var_name, c in entry.items():
            acc = field.add(acc, field.mul(field.const(c), point[var_name]))
        return acc

    num_A = [[eval_first(entry) for entry in row] for row in first["A"]]
    num_d = [eval_first(entry) for entry in first["D_VECTOR"]]
    rank_h, pivots_h, h_sol = field_solve(field, num_A, num_d)
    assert rank_h == 12 and h_sol is not None

    values = f_flat + h_sol
    for p in full["FIRST"]:
        assert eval_qpoly_in_field(field, p, values) == field.zero

    G0_coeffs = []
    for i in range(4):
        poly_z = [field.zero, field.zero]
        for (ui, vi, j), p in full["G0"].items():
            if vi == i:
                poly_z[j] = field.add(poly_z[j], eval_qpoly_in_field(field, p, values))
        G0_coeffs.append(poly_z)

    G_inf_dict = {}
    for (u_deg, v_deg, z_exp), p in full["S3"].items():
        if z_exp <= -5:
            val = eval_qpoly_in_field(field, p, values)
            if val != field.zero:
                G_inf_dict[(u_deg, v_deg, -z_exp - 5)] = field.neg(val)

    W22_rem = []
    for j in range(22):
        col_72 = [field.const(W_22[r][j]) for r in range(72)]
        rem_40, _, _ = reduce_cubic_mod_f(field, col_72, f_coeffs, cubic_idx)
        W22_rem.append(rem_40)

    alpha_rem = []
    alpha_quad_inf = []
    alpha_cub_inf = []
    for ai in range(17):
        q_entries = {}
        for (u_exp, v_exp), fp in zip([(2, 0), (1, 1), (0, 2)], f_coeffs):
            for k, coeff in enumerate(fp):
                if coeff != field.zero:
                    q_entries[quad_idx[(u_exp, v_exp, k + ai)]] = coeff

        cub_72 = []
        for r in range(72):
            l_row = L_cubic[r]
            acc = field.zero
            for q_col, val in q_entries.items():
                if l_row[q_col] != 0:
                    acc = field.add(acc, field.mul(field.const(l_row[q_col]), val))
            cub_72.append(acc)

        q_inf_57 = []
        for r in range(57):
            l_row = L_quad_inf[r]
            acc = field.zero
            for q_col, val in q_entries.items():
                if l_row[q_col] != 0:
                    acc = field.add(acc, field.mul(field.const(l_row[q_col]), val))
            q_inf_57.append(acc)
        alpha_quad_inf.append(q_inf_57)

        c_inf_72 = []
        for r in range(72):
            l_row = L_cubic_inf[r]
            acc = field.zero
            for q_col, val in q_entries.items():
                if l_row[q_col] != 0:
                    acc = field.add(acc, field.mul(field.const(l_row[q_col]), val))
            c_inf_72.append(acc)
        alpha_cub_inf.append(c_inf_72)

        for (u_exp, v_exp), gp in zip([(3, 0), (2, 1), (1, 2), (0, 3)], G0_coeffs):
            for k, coeff in enumerate(gp):
                if coeff != field.zero:
                    r_idx = cubic_idx[(u_exp, v_exp, k + ai)]
                    cub_72[r_idx] = field.sub(cub_72[r_idx], coeff)
        rem_40, _, _ = reduce_cubic_mod_f(field, cub_72, f_coeffs, cubic_idx)
        alpha_rem.append(rem_40)

    all_cols_39 = W22_rem + alpha_rem
    mat_40_39 = [[all_cols_39[c][r] for c in range(39)] for r in range(40)]
    rank_40_39, pivots_39, ker_39, rref_40_39 = field_rref_nullspace(field, mat_40_39, 39)
    full_129_rank = 89 + rank_40_39
    dim_ker_rho = 1 + len(ker_39)
    assert full_129_rank == 117 and dim_ker_rho == 12

    # Verify all 12 basis vectors of ker(rho_f) on the second chart x_3 = 1:
    # (11 vectors from ker_39 + 1 vector q^4 already checked over Q)
    for vec in ker_39:
        v22 = vec[:22]
        avec = vec[22:]
        q_inf = [field.zero] * 57
        for ai, aval in enumerate(avec):
            if aval != field.zero:
                for r in range(57):
                    if alpha_quad_inf[ai][r] != field.zero:
                        q_inf[r] = field.add(q_inf[r], field.mul(aval, alpha_quad_inf[ai][r]))
        c_inf = [field.zero] * 72
        for j, wval in enumerate(v22):
            if wval != field.zero:
                for r in range(72):
                    if W_22_inf[r][j] != 0:
                        c_inf[r] = field.add(c_inf[r], field.mul(wval, field.const(W_22_inf[r][j])))
        for ai, aval in enumerate(avec):
            if aval != field.zero:
                for r in range(72):
                    if alpha_cub_inf[ai][r] != field.zero:
                        c_inf[r] = field.add(c_inf[r], field.mul(aval, alpha_cub_inf[ai][r]))
        verify_infinity_chart_field(field, f_coeffs, G_inf_dict, q_inf, c_inf, avec, quad_idx, cubic_idx)

    alpha_vecs = [vec[22:] for vec in ker_39]
    nonzero_alpha_vecs = [vec for vec in alpha_vecs if any(x != field.zero for x in vec)]
    dim_ker_kappa, alpha_pivots, _, canon_alpha_basis = field_rref_nullspace(field, nonzero_alpha_vecs, 17)
    dim_ker_v83 = dim_ker_rho - dim_ker_kappa

    # Check degree-1 multiplication map H^0(O(1)) tensor ker(kappa_f) -> H^0(P^1, O(17)):
    mult_cols = []
    for vec in canon_alpha_basis:
        mult_cols.append(list(vec) + [field.zero])
        mult_cols.append([field.zero] + list(vec))
    mult_mat = [[mult_cols[c][r] for c in range(len(mult_cols))] for r in range(18)]
    mult_rank, _, _, _ = field_rref_nullspace(field, mult_mat, len(mult_cols))
    assert mult_rank == 18

    return {
        "name": name,
        "elapsed_s": round(time.time() - t0, 2),
        "rank_A_f": rank_h,
        "full_129x129_rank": full_129_rank,
        "dim_ker_rho_f": dim_ker_rho,
        "dim_ker_rho_V83": dim_ker_v83,
        "dim_ker_kappa_f": dim_ker_kappa,
        "alpha_rref_pivots": alpha_pivots,
        "deg1_multiplication_rank": mult_rank,
        "homogeneous_common_divisor_degree": 0,
        "both_charts_verified": True,
        "ker_39": ker_39,
    }


# ---------------------------------------------------------------------------
# 4. Explicit 1-step Bezout multiplier pairs on K_4 and K_18
# ---------------------------------------------------------------------------

def certify_k4_bezout_pair(K4, ker_39):
    alpha_vecs = [vec[22:] for vec in ker_39 if any(x != K4.zero for x in vec[22:])]
    by_deg = {len(fpoly_trim(K4, v)) - 1: v for v in alpha_vecs}
    # Even trinomials: alpha_d(z) = c_{d,0} + c_{d,2} z^2 + z^d for d in {4, 6, 8, 16}
    a4 = by_deg[4]
    a6 = by_deg[6]
    a8 = by_deg[8]
    a16 = by_deg[16]
    for d, v in [(4, a4), (6, a6), (8, a8), (16, a16)]:
        assert v[d] == K4.one
        assert all(v[k] == K4.zero for k in range(17) if k not in (0, 2, d))

    # Reduce a6, a8, a16 modulo a4 in K4[z]:
    def mod_a4(v):
        r = fpoly_trim(K4, v)
        while len(r) >= 5:
            deg_r = len(r) - 1
            lead = r[-1]
            shift = deg_r - 4
            for i in range(5):
                if a4[i] != K4.zero:
                    r[shift + i] = K4.sub(r[shift + i], K4.mul(lead, a4[i]))
            r = fpoly_trim(K4, r)
        r_pad = [r[i] if i < len(r) else K4.zero for i in range(4)]
        return [r_pad[0], r_pad[2]]

    r6 = mod_a4(a6)
    r8 = mod_a4(a8)
    r16 = mod_a4(a16)
    # Solve [r6 | r8] * [lam1, lam2]^T = [1 - r16[0], -r16[1]]^T
    mat_2x2 = [[r6[0], r8[0]], [r6[1], r8[1]]]
    rhs_2 = [K4.sub(K4.one, r16[0]), K4.neg(r16[1])]
    rk, _, sol = field_solve(K4, mat_2x2, rhs_2)
    assert rk == 2 and sol is not None
    lam1, lam2 = sol
    aG = fpoly_add(K4, a16, fpoly_add(K4, fpoly_scale(K4, a6, lam1), fpoly_scale(K4, a8, lam2)))
    assert len(aG) == 17 and aG[16] == K4.one
    # Verify exact division (aG - 1) = q(z) * a4(z) with remainder 0:
    diff = list(aG)
    diff[0] = K4.sub(diff[0], K4.one)
    r = fpoly_trim(K4, diff)
    q = [K4.zero] * 13
    while len(r) >= 5:
        deg_r = len(r) - 1
        lead = r[-1]
        shift = deg_r - 4
        q[shift] = lead
        for i in range(5):
            if a4[i] != K4.zero:
                r[shift + i] = K4.sub(r[shift + i], K4.mul(lead, a4[i]))
        r = fpoly_trim(K4, r)
    assert r == []
    assert fpoly_sub(K4, aG, fpoly_mul(K4, q, a4)) == [K4.one]
    return {"identity": "alpha_G(z) - q(z^2)*alpha_4(z) == 1", "deg_alpha_4": 4, "deg_alpha_G": 16}


def certify_k18_bezout_pair(K18, ker_39):
    alpha_vecs = [vec[22:] for vec in ker_39 if any(x != K18.zero for x in vec[22:])]
    by_free = {len(fpoly_trim(K18, v)) - 1: v for v in alpha_vecs}
    # Free degrees are 6..16; pivot degrees are 0..5.
    basis = [by_free[6 + r] for r in range(11)]
    for r, v in enumerate(basis):
        assert v[6 + r] == K18.one
        assert all(v[k] == K18.zero for k in range(6, 17) if k != 6 + r)

    # w_r(z) = z * basis[r](z) - c_{r,5} * basis[0](z) - basis[r+1](z) has degree <= 5 for r=0..9:
    w_list = []
    for r in range(10):
        z_br = [K18.zero] + basis[r][:16]
        c_r5 = basis[r][5]
        term0 = fpoly_scale(K18, basis[0], c_r5)
        w = fpoly_sub(K18, fpoly_sub(K18, z_br, term0), basis[r + 1])
        assert len(w) <= 6
        w_pad = [w[k] if k < len(w) else K18.zero for k in range(6)]
        w_list.append(w_pad)

    # Solve sum_{r=0}^5 mu_r w_r(z) = 1 - w_9(z) in K_18[z]_{<= 5}:
    mat_6x6 = [[w_list[r][k] for r in range(6)] for k in range(6)]
    rhs_6 = [K18.sub(K18.one if k == 0 else K18.zero, w_list[9][k]) for k in range(6)]
    rk, _, mu = field_solve(K18, mat_6x6, rhs_6)
    assert rk == 6 and mu is not None

    # Construct alpha_F (deg 15) and monic alpha_G (deg 16) in span(basis):
    alpha_F = list(basis[9])
    for r in range(6):
        alpha_F = fpoly_add(K18, alpha_F, fpoly_scale(K18, basis[r], mu[r]))
    c0 = basis[9][5]
    for r in range(6):
        c0 = K18.add(c0, K18.mul(mu[r], basis[r][5]))
    alpha_G = fpoly_add(K18, basis[10], fpoly_scale(K18, basis[0], c0))
    for r in range(6):
        alpha_G = fpoly_add(K18, alpha_G, fpoly_scale(K18, basis[r + 1], mu[r]))

    assert len(alpha_F) == 16 and alpha_F[15] == K18.one
    assert len(alpha_G) == 17 and alpha_G[16] == K18.one
    z_alpha_F = [K18.zero] + alpha_F
    bezout_rem = fpoly_sub(K18, z_alpha_F, alpha_G)
    assert bezout_rem == [K18.one]
    return {"identity": "z*alpha_F(z) - alpha_G(z) == 1", "deg_alpha_F": 15, "deg_alpha_G": 16}


# ---------------------------------------------------------------------------
# 5. Explicit proper (8,8) complete-intersection pairs at (2,6) and (2,-10)
# ---------------------------------------------------------------------------

def primitive_int_form_uv(form_dict, deg):
    vals = [form_dict.get((deg - i, i), F(0)) for i in range(deg + 1)]
    den = 1
    for v in vals:
        if v:
            den = math.lcm(den, v.denominator)
    ints = [int(v * den) for v in vals]
    g = 0
    for x in ints:
        if x:
            g = math.gcd(g, abs(x))
    if g > 1:
        ints = [x // g for x in ints]
    first_nz = next((x for x in ints if x != 0), 1)
    if first_nz < 0:
        ints = [-x for x in ints]
    return ints


def eval_hom_octic_on_line(hom_coeffs, source_monomials):
    """Restrict a homogeneous octic in Q[x_0,x_1,x_2,x_3] to the line (1, t, t+1, 2t-1)."""
    p_1 = [F(1)]
    p_t = [F(0), F(1)]
    p_t1 = [F(1), F(1)]
    p_2tm1 = [F(-1), F(2)]

    def poly_pow(base, e):
        res = [F(1)]
        for _ in range(e):
            res = qpoly_mul(res, base)
        return res

    pow1 = [poly_pow(p_t, e) for e in range(9)]
    pow2 = [poly_pow(p_t1, e) for e in range(9)]
    pow3 = [poly_pow(p_2tm1, e) for e in range(9)]

    acc = [F(0)] * 9
    for coeff, (a, b, c, d) in zip(hom_coeffs, source_monomials):
        if coeff:
            term = qpoly_mul(qpoly_mul(pow1[b], pow2[c]), pow3[d])
            for k, val in enumerate(term):
                acc[k] += coeff * val
    return qpoly_trim(acc)


def certify_rational_proper_pairs(first, full, split):
    source_monomials = split["source_monomials"]
    source_kernel = split["source_kernel"]
    source_0 = split["source_0"]
    expanded_0_deg4 = split["expanded_0_deg4"]

    out = {}
    for B_val, C_val in [(F(2), F(6)), (F(2), F(-10))]:
        f_coeffs = [
            [-B_val * B_val, F(0), C_val],
            [F(0), B_val - C_val, F(0)],
            [B_val, F(0), F(-1)],
        ]
        f_flat = [c for row in f_coeffs for c in row]
        point = dict(zip(first["VARIABLES"], f_flat))
        _, h_sol = first["solve"](
            [[first["evaluate"](e, point) for e in r] for r in first["A"]],
            [first["evaluate"](e, point) for e in first["D_VECTOR"]],
        )
        values = f_flat + h_sol
        G0_coeffs = [
            [
                sum((full["ceval"](p, values) for (ui, vi, j), p in full["G0"].items() if vi == i and j == k), F(0))
                for k in range(2)
            ]
            for i in range(4)
        ]

        nsource, nalpha, nl, nm = 80, 17, 16, 16
        lstart = nsource + nalpha
        mstart = lstart + nl
        row_dict = {}
        for col, p in enumerate(source_0):
            for (i, j, k), val in p.items():
                if i + j in (2, 3):
                    row_dict.setdefault((i, j, k), {})[col] = val
        for ai in range(nalpha):
            for (u_exp, v_exp), fp in zip([(2, 0), (1, 1), (0, 2)], f_coeffs):
                for k, c in enumerate(fp):
                    if c:
                        row_dict.setdefault((u_exp, v_exp, k + ai), {})[nsource + ai] = -c
            for (u_exp, v_exp), gp in zip([(3, 0), (2, 1), (1, 2), (0, 3)], G0_coeffs):
                for k, c in enumerate(gp):
                    if c:
                        key = (u_exp, v_exp, k + ai)
                        row_dict.setdefault(key, {})[nsource + ai] = row_dict.get(key, {}).get(nsource + ai, F(0)) - c
        for i in range(nl):
            for (u_exp, v_exp), fp in zip([(3, 0), (2, 1), (1, 2)], f_coeffs):
                for k, c in enumerate(fp):
                    if c:
                        row_dict.setdefault((u_exp, v_exp, k + i), {})[lstart + i] = -c
        for i in range(nm):
            for (u_exp, v_exp), fp in zip([(2, 1), (1, 2), (0, 3)], f_coeffs):
                for k, c in enumerate(fp):
                    if c:
                        row_dict.setdefault((u_exp, v_exp, k + i), {})[mstart + i] = -c

        keys = sorted(row_dict)
        mat = [[row_dict[k].get(j, F(0)) for j in range(129)] for k in keys]
        _, sys_ker = rref_nullspace_q(mat, 129)

        # Pair (1, 11) in sys_ker has coprime multipliers on P^1 (with deg(alpha_2) = 16):
        v1, v2 = sys_ker[1], sys_ker[11]
        a1 = qpoly_trim(v1[nsource:nsource + nalpha])
        a2 = qpoly_trim(v2[nsource:nsource + nalpha])
        assert len(a2) - 1 == 16 and len(qpoly_gcd(a1, a2)) == 1

        hom_pair = []
        chart4_pair = []
        for v in (v1, v2):
            h_coeffs = [F(0)] * len(source_monomials)
            for s_idx, s_val in enumerate(v[:nsource]):
                if s_val:
                    for m_idx, m_val in enumerate(source_kernel[s_idx]):
                        if m_val:
                            h_coeffs[m_idx] += s_val * m_val
            hom_pair.append(h_coeffs)
            p4 = {}
            for m_val, exp4 in zip(h_coeffs, expanded_0_deg4):
                if m_val:
                    p4 = add(p4, scale(exp4, m_val))
            chart4_pair.append(p4)

        # Certify ambient gcd(F, G) == 1 in Q[x_0,x_1,x_2,x_3] via restriction to (1, t, t+1, 2t-1):
        line_F = eval_hom_octic_on_line(hom_pair[0], source_monomials)
        line_G = eval_hom_octic_on_line(hom_pair[1], source_monomials)
        assert len(line_F) - 1 == 8 and len(line_G) - 1 == 8
        assert len(qpoly_gcd(line_F, line_G)) == 1

        # Certify quartic contact remainder at z = 0:
        alpha0, beta0 = v1[nsource], v2[nsource]
        lF0, mF0 = v1[lstart], v1[mstart]
        lG0, mG0 = v2[lstart], v2[mstart]
        F3_0 = {(i, j): chart4_pair[0].get((i, j, 0), F(0)) for i in range(4) for j in range(4) if i + j == 3}
        F4_0 = {(i, j): chart4_pair[0].get((i, j, 0), F(0)) for i in range(5) for j in range(5) if i + j == 4}
        G4_0 = {(i, j): chart4_pair[1].get((i, j, 0), F(0)) for i in range(5) for j in range(5) if i + j == 4}

        du = alpha0 * lG0 - beta0 * lF0
        dv = alpha0 * mG0 - beta0 * mF0
        r4 = {}
        for i in range(5):
            j = 4 - i
            val = alpha0 * alpha0 * G4_0.get((i, j), F(0)) - alpha0 * beta0 * F4_0.get((i, j), F(0))
            if i >= 1:
                val -= du * F3_0.get((i - 1, j), F(0))
            if j >= 1:
                val -= dv * F3_0.get((i, j - 1), F(0))
            r4[(i, j)] = val
        prim_r4 = primitive_int_form_uv(r4, 4)
        # Check nonvanishing modulo 2u^2 - v^2 (i.e. u^2 = v^2/2, so 4*r4(u,v) -> c4*v^4 + 2*c2*v^4 + 4*c0*v^4):
        c4, c3, c2, c1, c0 = prim_r4
        assert c3 == 0 and c1 == 0
        rem_mod_f0 = c4 + 2 * c2 + 4 * c0
        assert rem_mod_f0 != 0

        out[f"({B_val},{C_val})"] = {
            "deg_alpha_F": len(a1) - 1,
            "deg_alpha_G": len(a2) - 1,
            "ambient_gcd_one_certified_on_line": True,
            "primitive_quartic_remainder_coeffs_u4_to_v4": prim_r4,
            "quartic_remainder_eval_at_u2_eq_1_v2_eq_2": rem_mod_f0,
            "generic_length_along_C0": 8,
            "residual_degree": 32,
        }
    return out


def main():
    t_start = time.time()
    field_certs = certify_number_fields()
    first = load_prefix("generalization_quadratic_root_curve_universal_incidence.py", "EXAMPLE")
    full = load_prefix("generalization_quadratic_root_global_second_model.py", "stem")
    split = precompute_q_split()

    strata = []
    # 1. Two rational points
    Q_field = FastNumberField([0, 1])
    for B_val, C_val in [(F(2), F(6)), (F(2), F(-10))]:
        f_coeffs = [
            [Q_field.const(-B_val * B_val), Q_field.zero, Q_field.const(C_val)],
            [Q_field.zero, Q_field.const(B_val - C_val), Q_field.zero],
            [Q_field.const(B_val), Q_field.zero, Q_field.const(-1)],
        ]
        res = analyze_stratum(f"Rational (B={B_val}, C={C_val})", Q_field, f_coeffs, first, full, split)
        del res["ker_39"]
        strata.append(res)

    # 2. Quartic parity orbit K_4 (4 points)
    K4 = FastNumberField([48, -88, -92, -22, 3])
    B4 = K4.from_q_list([0, 1])
    C4 = K4.from_q_list([-12, -11, -3])
    B4_sq = K4.mul(B4, B4)
    f_coeffs_4 = [
        [K4.neg(B4_sq), K4.zero, C4],
        [K4.zero, K4.sub(B4, C4), K4.zero],
        [B4, K4.zero, K4.const(-1)],
    ]
    res_k4 = analyze_stratum("Quartic parity orbit K4 (4 roots)", K4, f_coeffs_4, first, full, split)
    res_k4["bezout_pair"] = certify_k4_bezout_pair(K4, res_k4.pop("ker_39"))
    strata.append(res_k4)

    # 3. Non-parity 18-point orbit K_18
    P9 = [
        58870912, 119321280, 80572544, 8264096,
        -16074040, -8388388, -1138436, 341525,
        144531, 15849,
    ]
    K9 = FastNumberField(P9)
    B9 = K9.from_q_list([0, 1])
    Q_B = K9.from_q_list([584, 431, 93])
    H_B = K9.from_q_list([556, 718, 333, 60])
    N_B = K9.from_q_list([100, 96, 32, 9])
    d17 = K9.from_q_list([38, 17])
    d3 = K9.from_q_list([-2, 3])
    b_minus_2 = K9.from_q_list([-2, 1])
    CB_9 = K9.div(N_B, d17)
    num_X = K9.neg(K9.mul(b_minus_2, K9.mul(K9.mul(d3, d3), H_B)))
    den_X = K9.mul(K9.const(4), K9.mul(d17, Q_B))
    X_9 = K9.div(num_X, den_X)

    K18 = FastQuadraticExtension(K9, X_9)
    A18 = (K9.zero, K9.one)
    B18 = K18.from_base(B9)
    C18 = K18.from_base(CB_9)
    factor_DB = K9.div(K9.mul(K9.const(-4), K9.from_q_list([9, 5])), d3)
    D18 = (K9.zero, factor_DB)

    A18_sq = K18.mul(A18, A18)
    B18_sq = K18.mul(B18, B18)
    two_AB = K18.mul(K18.const(2), K18.mul(A18, B18))
    f_coeffs_18 = [
        [K18.neg(B18_sq), K18.sub(D18, two_AB), K18.sub(C18, A18_sq)],
        [K18.neg(D18), K18.sub(B18, C18), A18],
        [B18, A18, K18.const(-1)],
    ]
    res_k18 = analyze_stratum("Non-parity orbit K18 (18 roots)", K18, f_coeffs_18, first, full, split)
    res_k18["bezout_pair"] = certify_k18_bezout_pair(K18, res_k18.pop("ker_39"))
    strata.append(res_k18)

    rational_pairs = certify_rational_proper_pairs(first, full, split)
    report = {
        "total_elapsed_s": round(time.time() - t_start, 2),
        "field_irreducibility_certificates": field_certs,
        "strata_summary": strata,
        "rational_proper_pairs": rational_pairs,
    }
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
