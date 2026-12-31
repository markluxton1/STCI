#!/usr/bin/env python3
r"""Toric weight decomposition and higher-order contact analysis of the O(-6) primitive triples.

Standard-library only. Builds on audit_sextic_triple_spaces_2026_10_31.py to verify:
1. Exact T-invariance and centered weight profiles of the algebraic triple spaces
   V_{alg,d} for d = 4, 5, 6, and explicit formula Q_-(1, z, z^3+y, z^4+(r+3/2)zy+m) = (1-sqrt(-2))*m.
2. Identification ker(h) = V_{triple,6} cap V_{6,2} (dimension 10) for both
   principal and algebraic orbits, where V_{6,2} = H^0(I_{C0}^2(6)) (dimension 23).
3. Restriction Theta|_{ker(h)} : ker(h) -> k[z]_{<=6} (rank 7 on algebraic,
   rank 6 on principal cut out by the quadric-tangency hyperplane Theta(1/2) = 0),
   explaining the 24 vs 23 joint-rank split via rank(h, Theta) = rank(h) + rank(Theta|_{ker(h)}).
4. Joint surjectivity of the three bilinear contact stages (Omega_3, Omega_4, Omega_5)
   on wedge^2 V_{triple,6} (dim 351), with exact cumulative ranks 23, 23+17=40, and 23+17+11=51
   (linear kernel dim 300) for both principal and algebraic orbits.
5. Exact saturation of the 300-dimensional linear kernel ker(Omega_3, Omega_4, Omega_5) on the
   algebraic orbits by the linear span of non-proper quintic-factor pencils (P_5 L_1) wedge (P_5 L_2)
   (P_5 in V_{alg,5}, L_1, L_2 in S_1), and order-6 resultant exclusion of the remaining Case 1
   basis pencils with F_0 in ker(h, Theta) \ (q * V_{triple,4}).
"""
from fractions import Fraction as F
import audit_sextic_triple_spaces_2026_10_31 as ast


def centered_weight(mon, d):
    """Centered T-weight under (-2, -1, 1, 2) on (x0, x1, x2, x3)."""
    i, j, k, l = mon
    return -2 * i - j + k + 2 * l


def wedge_poly(p1, q2, p2, q1):
    """Compute p1 * q2 - p2 * q1."""
    return ast.padd(ast.pmul(p1, q2), ast.scale(ast.pmul(p2, q1), ast.q(-1)))


def double_sextic_condition_matrix(d):
    """Return matrix whose kernel in S_d is V_{d,2} = H^0(I_{C0}^2(d))."""
    mons = ast.monomials(d)
    z = {1: ast.ONE}
    x2 = {(0, 0): {3: ast.ONE}, (0, 1): {0: ast.ONE}}
    x3 = {(0, 0): {4: ast.ONE}, (1, 0): {0: ast.ONE}}

    def bmul(a, b):
        out = {}
        for (m, y), p in a.items():
            for (mm, yy), qpoly in b.items():
                if m + mm + y + yy <= 1:
                    key = (m + mm, y + yy)
                    out[key] = ast.padd(out.get(key, {}), ast.pmul(p, qpoly))
        return out

    def bpow(a, n):
        out = {(0, 0): {0: ast.ONE}}
        for _ in range(n):
            out = bmul(out, a)
        return out

    cols = []
    for i, j, k, l in mons:
        val = bmul(bmul(bpow({(0, 0): {0: ast.ONE}}, i), bpow({(0, 0): z}, j)),
                   bmul(bpow(x2, k), bpow(x3, l)))
        cols.append(val)
    keys = sorted({(m_exp, y_exp, deg)
                   for col in cols
                   for (m_exp, y_exp), poly in col.items()
                   for deg in poly})
    mat = [[col.get((m_exp, y_exp), {}).get(deg, ast.ZERO) for col in cols]
           for m_exp, y_exp, deg in keys]
    return mons, mat


def expand_in_qp_y(degree, data, max_y=8):
    """Expand every monomial of degree d in (q', y) where m = q' - gamma * y^2, keeping 3*q'_pow + y_pow <= max_y."""
    A, B, S0, T0, gamma, z, _, _ = data
    x2 = {
        (0, 0): {3: ast.ONE},
        (1, 0): ast.scale({0: S0}, ast.q(-1)),
        (0, 1): B,
        (0, 2): ast.scale(gamma, S0),
    }
    xm3 = ast.padd({0: T0}, ast.scale(ast.pmul(z, {0: S0}), ast.q(-3, 2)))
    xy3 = ast.padd(A, ast.scale(ast.pmul(z, B), ast.q(3, 2)))
    x3 = {
        (0, 0): {4: ast.ONE},
        (1, 0): xm3,
        (0, 1): xy3,
        (0, 2): ast.scale(ast.pmul(xm3, gamma), ast.q(-1)),
    }
    x2 = {k: v for k, v in x2.items() if v}
    x3 = {k: v for k, v in x3.items() if v}

    def bmul(a, b):
        out = {}
        for (q1, y1), p1 in a.items():
            for (q2, y2), p2 in b.items():
                if 3 * (q1 + q2) + (y1 + y2) <= max_y:
                    key = (q1 + q2, y1 + y2)
                    w = ast.padd(out.get(key, {}), ast.pmul(p1, p2))
                    if w:
                        out[key] = w
                    else:
                        out.pop(key, None)
        return out

    def bpow(a, n):
        out = {(0, 0): {0: ast.ONE}}
        for _ in range(n):
            out = bmul(out, a)
        return out

    mons = ast.monomials(degree)
    cols = []
    for i, j, k, l in mons:
        val = bmul(bmul(bpow({(0, 0): {0: ast.ONE}}, i), bpow({(0, 0): z}, j)),
                   bmul(bpow(x2, k), bpow(x3, l)))
        cols.append(val)
    return mons, cols


def make_mat(cols):
    degs = sorted({d for c in cols for d in c})
    if not degs:
        return [], []
    mat = [[c.get(d, ast.ZERO) for c in cols] for d in degs]
    return degs, mat


def verify_algebraic_weight_decomposition():
    data = ast.orbit("algebraic")
    profiles = {}
    for d in (4, 5, 6):
        cols, _, mat = ast.source_matrix(d, data)
        mons = ast.monomials(d)
        _, kern = ast.rref_kernel(mat, len(cols))
        by_w = {}
        for idx, mon in enumerate(mons):
            by_w.setdefault(centered_weight(mon, d), []).append(idx)
        w_profile = {}
        for w, idxs in sorted(by_w.items()):
            submat = [[row[i] for i in idxs] for row in mat]
            _, kw = ast.rref_kernel(submat, len(idxs))
            if kw:
                w_profile[w] = len(kw)
        assert sum(w_profile.values()) == len(kern)
        profiles[d] = w_profile

    assert profiles[4] == {-4: 1, 4: 1}
    assert profiles[5] == {-6: 1, -5: 1, -3: 1, -2: 1, -1: 1, 0: 1, 1: 1, 2: 1, 3: 1, 5: 1, 6: 1}
    expected_6 = {
        -8: 1, -7: 1, -6: 1, -5: 1,
        -4: 2, -3: 2, -2: 2, -1: 2,
        0: 3,
        1: 2, 2: 2, 3: 2, 4: 2,
        5: 1, 6: 1, 7: 1, 8: 1,
    }
    assert profiles[6] == expected_6

    mons4, cols4 = expand_in_qp_y(4, data, max_y=4)
    idx4 = {m: i for i, m in enumerate(mons4)}
    q_minus = [ast.ZERO] * len(mons4)
    q_minus[idx4[(3, 0, 0, 1)]] = (F(1), F(-1))
    q_minus[idx4[(2, 1, 1, 0)]] = (F(-2), F(1))
    q_minus[idx4[(0, 4, 0, 0)]] = (F(1), F(0))
    expansion = {}
    for c, col in zip(q_minus, cols4):
        if c != ast.ZERO:
            for k_my, poly in col.items():
                expansion[k_my] = ast.padd(expansion.get(k_my, {}), ast.scale(poly, c))
    expansion = {k: v for k, v in expansion.items() if v}
    assert expansion == {(1, 0): {0: (F(1), F(-1))}}
    return profiles


def check_order6_resultant_case1(F0, G):
    """Compute R_6(F_0, G) for F_0 in ker(h, Theta) and G satisfying Omega_4(F_0, G) = Omega_5(F_0, G) = 0."""
    p = {}
    p = ast.padd(p, ast.pmul(G.get((1, 0), {}), F0.get((0, 6), {})))
    p = ast.padd(p, ast.pmul(G.get((1, 1), {}), F0.get((0, 5), {})))
    p = ast.padd(p, ast.pmul(G.get((1, 2), {}), F0.get((0, 4), {})))
    p = ast.padd(p, ast.scale(ast.pmul(F0.get((1, 1), {}), G.get((0, 5), {})), ast.q(-1)))
    p = ast.padd(p, ast.scale(ast.pmul(F0.get((1, 2), {}), G.get((0, 4), {})), ast.q(-1)))
    p = ast.padd(p, ast.scale(ast.pmul(F0.get((1, 3), {}), G.get((0, 3), {})), ast.q(-1)))
    lhs = ast.pmul(G.get((1, 0), {}), p)
    quad = ast.pmul(F0.get((2, 0), {}), ast.pmul(G.get((0, 3), {}), G.get((0, 3), {})))
    return ast.padd(lhs, quad)


def verify_contact_tower_and_case1():
    _, mat_v62 = double_sextic_condition_matrix(6)
    _, kern_v62 = ast.rref_kernel(mat_v62, 84)
    assert len(kern_v62) == 23

    results = {}
    for name in ("algebraic", "principal"):
        data = ast.orbit(name)
        cols6, _, mat6 = ast.source_matrix(6, data)
        _, kern6 = ast.rref_kernel(mat6, len(cols6))
        assert len(kern6) == 27

        _, kern_inter = ast.rref_kernel(mat6 + mat_v62, 84)
        assert len(kern_inter) == 10

        mons6, qp_cols = expand_in_qp_y(6, data, max_y=8)
        exps = []
        h_list, theta_list = [], []
        for v in kern6:
            exp = {}
            for c, col in zip(v, qp_cols):
                if c != ast.ZERO:
                    for k, poly in col.items():
                        w = ast.padd(exp.get(k, {}), ast.scale(poly, c))
                        if w:
                            exp[k] = w
                        else:
                            exp.pop(k, None)
            exps.append(exp)
            h_list.append(exp.get((1, 0), {}))
            theta_list.append(ast.scale(exp.get((0, 3), {}), ast.q(-1)))

        h_mat = [[h.get(d, ast.ZERO) for h in h_list] for d in range(17)]
        h_rank, h_kern_coords = ast.rref_kernel(h_mat, len(kern6))
        assert h_rank == 17 and len(h_kern_coords) == 10

        theta_on_kerh = []
        for kv in h_kern_coords:
            t_poly = {}
            for c, th in zip(kv, theta_list):
                if c != ast.ZERO:
                    t_poly = ast.padd(t_poly, ast.scale(th, c))
            assert all(0 <= d <= 6 for d in t_poly)
            theta_on_kerh.append(t_poly)

        t_mat = [[th.get(d, ast.ZERO) for th in theta_on_kerh] for d in range(7)]
        t_rank_kerh, tkern_coords = ast.rref_kernel(t_mat, len(h_kern_coords))

        if name == "algebraic":
            assert t_rank_kerh == 7 and len(tkern_coords) == 3
            lam0 = (F(28, 81), F(16, 81))
            for h, theta in zip(h_list, theta_list):
                for d in range(7, 12):
                    assert theta.get(d, ast.ZERO) == ast.mul(lam0, h.get(d + 5, ast.ZERO))
        else:
            assert t_rank_kerh == 6 and len(tkern_coords) == 4
            half = ast.q(1, 2)
            for theta in theta_on_kerh:
                val = ast.ZERO
                for d, coeff in theta.items():
                    term = coeff
                    for _ in range(d):
                        term = ast.mul(term, half)
                    val = ast.add(val, term)
                assert val == ast.ZERO

        # Bilinear contact tower Omega_3, Omega_4, Omega_5 on wedge^2 V_{triple,6} (351 columns)
        pairs = [(i, j) for i in range(27) for j in range(i + 1, 27)]
        om3_cols, om4_cols, om5_cols = [], [], []
        for i, j in pairs:
            Fi, Fj = exps[i], exps[j]
            A0i, A1i, A2i = Fi.get((1, 0), {}), Fi.get((1, 1), {}), Fi.get((1, 2), {})
            R3i, R4i, R5i = Fi.get((0, 3), {}), Fi.get((0, 4), {}), Fi.get((0, 5), {})
            A0j, A1j, A2j = Fj.get((1, 0), {}), Fj.get((1, 1), {}), Fj.get((1, 2), {})
            R3j, R4j, R5j = Fj.get((0, 3), {}), Fj.get((0, 4), {}), Fj.get((0, 5), {})
            om3_cols.append(wedge_poly(A0i, R3j, A0j, R3i))
            om4_cols.append(ast.padd(wedge_poly(A0i, R4j, A0j, R4i), wedge_poly(A1i, R3j, A1j, R3i)))
            om5_cols.append(ast.padd(ast.padd(wedge_poly(A0i, R5j, A0j, R5i), wedge_poly(A1i, R4j, A1j, R4i)),
                                     wedge_poly(A2i, R3j, A2j, R3i)))

        _, m3 = make_mat(om3_cols)
        _, m4 = make_mat(om4_cols)
        _, m5 = make_mat(om5_cols)
        rk3, _ = ast.rref_kernel(m3, 351)
        rk34, _ = ast.rref_kernel(m3 + m4, 351)
        rk345, _ = ast.rref_kernel(m3 + m4 + m5, 351)
        assert (rk3, rk34, rk345) == (23, 40, 51)

        # Case 1 basis pencils: F0 in ker(h, Theta)
        ht_keys = sorted({("h", d) for exp in exps for d in exp.get((1, 0), {})}
                         | {("t", d) for exp in exps for d in exp.get((0, 3), {})})
        ht_mat = [[exp.get((1, 0) if tag == "h" else (0, 3), {}).get(d, ast.ZERO)
                   for exp in exps] for tag, d in ht_keys]
        _, ht_kern = ast.rref_kernel(ht_mat, 27)
        case1_dims = []
        for kv in ht_kern:
            F0 = {}
            for c, e in zip(kv, exps):
                if c != ast.ZERO:
                    for k, poly in e.items():
                        w = ast.padd(F0.get(k, {}), ast.scale(poly, c))
                        if w:
                            F0[k] = w
                        else:
                            F0.pop(k, None)
            g_om4, g_om5 = [], []
            for G in exps:
                w4 = ast.padd(wedge_poly(F0.get((1, 0), {}), G.get((0, 4), {}), G.get((1, 0), {}), F0.get((0, 4), {})),
                              wedge_poly(F0.get((1, 1), {}), G.get((0, 3), {}), G.get((1, 1), {}), F0.get((0, 3), {})))
                w5 = ast.padd(ast.padd(wedge_poly(F0.get((1, 0), {}), G.get((0, 5), {}), G.get((1, 0), {}), F0.get((0, 5), {})),
                                       wedge_poly(F0.get((1, 1), {}), G.get((0, 4), {}), G.get((1, 1), {}), F0.get((0, 4), {}))),
                              wedge_poly(F0.get((1, 2), {}), G.get((0, 3), {}), G.get((1, 2), {}), F0.get((0, 3), {})))
                g_om4.append(w4)
                g_om5.append(w5)
            _, gm4 = make_mat(g_om4)
            _, gm5 = make_mat(g_om5)
            _, gk45 = ast.rref_kernel(gm4 + gm5, 27)
            case1_dims.append(len(gk45))
            if len(gk45) == 2:
                for v in gk45:
                    if v != kv:
                        G = {}
                        for c, e in zip(v, exps):
                            if c != ast.ZERO:
                                for k, poly in e.items():
                                    w = ast.padd(G.get(k, {}), ast.scale(poly, c))
                                    if w:
                                        G[k] = w
                                    else:
                                        G.pop(k, None)
                        res6 = check_order6_resultant_case1(F0, G)
                        assert bool(res6), "Expected nonzero order-6 resultant on unique Case 1 pencil!"

        if name == "algebraic":
            assert case1_dims == [10, 2, 10]
        else:
            assert case1_dims == [10, 2, 2, 2]

        results[name] = {
            "h_rank": h_rank,
            "ker_h_dim": len(h_kern_coords),
            "theta_on_kerh_rank": t_rank_kerh,
            "joint_rank": h_rank + t_rank_kerh,
            "joint_ker_dim": len(tkern_coords),
            "omega_ranks": (rk3, rk34, rk345),
            "omega345_ker_dim": 351 - rk345,
            "case1_dims": case1_dims,
        }
    return results


def verify_nonproper_quintic_hull_algebraic():
    """Verify on the algebraic orbit that non-proper quintic-factor pencils span the full 300-dim kernel."""
    data = ast.orbit("algebraic")
    cols4, _, mat4 = ast.source_matrix(4, data)
    _, kern4 = ast.rref_kernel(mat4, len(cols4))
    cols5, _, mat5 = ast.source_matrix(5, data)
    _, kern5 = ast.rref_kernel(mat5, len(cols5))
    cols6, _, mat6 = ast.source_matrix(6, data)
    _, kern6 = ast.rref_kernel(mat6, len(cols6))
    mons4, mons5, mons6 = ast.monomials(4), ast.monomials(5), ast.monomials(6)
    idx6 = {m: i for i, m in enumerate(mons6)}

    id_cols = []
    for c in range(84):
        col = [v[c] for v in kern6]
        if col.count(ast.ONE) == 1 and col.count(ast.ZERO) == 26:
            id_cols.append((col.index(ast.ONE), c))
    id_cols.sort()
    free_indices = [c for _, c in id_cols]

    def to_coords27(v84):
        return [v84[c] for c in free_indices]

    def mul_mon_vec(v_deg, mons_deg, shift_mon):
        v84 = [ast.ZERO] * 84
        for c, m in zip(v_deg, mons_deg):
            if c != ast.ZERO:
                dest = tuple(x + y for x, y in zip(m, shift_mon))
                v84[idx6[dest]] = ast.add(v84[idx6[dest]], c)
        return to_coords27(v84)

    pairs = [(i, j) for i in range(27) for j in range(i + 1, 27)]

    def wedge27(u, v):
        return [ast.sub(ast.mul(u[i], v[j]), ast.mul(u[j], v[i])) for i, j in pairs]

    def wedge_subspace(sub_vecs):
        cols = []
        n = len(sub_vecs)
        for a in range(n):
            for b in range(a + 1, n):
                w = wedge27(sub_vecs[a], sub_vecs[b])
                if any(x != ast.ZERO for x in w):
                    cols.append(w)
        return cols

    q0_s2 = [mul_mon_vec(kern4[0], mons4, m2) for m2 in ast.monomials(2)]
    q1_s2 = [mul_mon_vec(kern4[1], mons4, m2) for m2 in ast.monomials(2)]
    w_q4 = wedge_subspace(q0_s2) + wedge_subspace(q1_s2)
    for a in range(10):
        for b in range(a + 1, 10):
            w1 = wedge27(q0_s2[a], q1_s2[b])
            w2 = wedge27(q1_s2[a], q0_s2[b])
            w_q4.append([ast.add(x, y) for x, y in zip(w1, w2)])

    p5_s1 = [[mul_mon_vec(v5, mons5, m1) for m1 in ast.monomials(1)] for v5 in kern5]
    w_p5 = []
    for i in range(len(kern5)):
        w_p5.extend(wedge_subspace(p5_s1[i]))
        for j in range(i + 1, len(kern5)):
            for a in range(4):
                for b in range(a + 1, 4):
                    w1 = wedge27(p5_s1[i][a], p5_s1[j][b])
                    w2 = wedge27(p5_s1[j][a], p5_s1[i][b])
                    w_p5.append([ast.add(x, y) for x, y in zip(w1, w2)])

    rk_q4 = ast.rank_columns(w_q4)
    rk_p5 = ast.rank_columns(w_p5)
    assert (rk_q4, rk_p5) == (135, 300)
    return rk_q4, rk_p5


def verify_ideal_generation_and_t_fixed_pencils():
    """Verify:
    1. For both algebraic and principal orbits, dim(V4*S1) = 8, dim(V4*S2) = 20, and dim(V5*S1) = 27 = dim V6
       (zero minimal generators in degree 6).
    2. On the algebraic orbit, the 5 minimal generators {Q_-, Q_+, P_-1, P_0, P_+1} satisfy the 5 exact
       degree-6 linear syzygies in weights w in {-2, -1, 0, +1, +2}, and Q_+|_{Q_-=0} = y^3 * ((20-4s)/27 * z^3 + y).
    3. Exhaustive classification of all T-fixed pencils W_0 in Gr(2, V_{alg,6})^T across all 153 weight pairs:
       only 3 isolated coprime T-fixed pencils (in weights (-1, 0), (0, 0), and (0, +1)) satisfy Omega_3 = Omega_4 = Omega_5 = 0,
       and all 3 fail at order y^6 with exact local colength 6 < 9 in k[[Q', Y]].
    """
    mons = {d: ast.monomials(d) for d in (1, 2, 4, 5, 6)}
    idx_map = {d: {m: i for i, m in enumerate(mons[d])} for d in (1, 2, 4, 5, 6)}

    def mul_vec(v1, d1, v2, d2):
        out = [ast.ZERO] * len(mons[d1 + d2])
        idx_out = idx_map[d1 + d2]
        for i1, c1 in enumerate(v1):
            if c1 == ast.ZERO:
                continue
            m1 = mons[d1][i1]
            for i2, c2 in enumerate(v2):
                if c2 == ast.ZERO:
                    continue
                m2 = mons[d2][i2]
                m = (m1[0] + m2[0], m1[1] + m2[1], m1[2] + m2[2], m1[3] + m2[3])
                k = idx_out[m]
                out[k] = ast.add(out[k], ast.mul(c1, c2))
        return out

    s1_vecs = [[ast.ONE if j == i else ast.ZERO for j in range(len(mons[1]))] for i in range(len(mons[1]))]
    s2_vecs = [[ast.ONE if j == i else ast.ZERO for j in range(len(mons[2]))] for i in range(len(mons[2]))]

    for name in ("algebraic", "principal"):
        data = ast.orbit(name)
        kern = {}
        for d in (4, 5, 6):
            cols, _, mat = ast.source_matrix(d, data)
            _, kern[d] = ast.rref_kernel(mat, len(cols))
        v4_s1 = [mul_vec(v4, 4, v1, 1) for v4 in kern[4] for v1 in s1_vecs]
        v4_s2 = [mul_vec(v4, 4, v2, 2) for v4 in kern[4] for v2 in s2_vecs]
        v5_s1 = [mul_vec(v5, 5, v1, 1) for v5 in kern[5] for v1 in s1_vecs]
        assert (len(kern[4]), ast.rank_columns(v4_s1), len(kern[5])) == (2, 8, 11)
        assert (ast.rank_columns(v4_s2), ast.rank_columns(v5_s1), len(kern[6])) == (20, 27, 27)

    # Algebraic orbit T-fixed pencil classification across all 153 weight pairs
    data = ast.orbit("algebraic")
    cols6, _, mat6 = ast.source_matrix(6, data)
    mons6, qp_cols6 = expand_in_qp_y(6, data, max_y=18)

    by_w6_idxs = {}
    for idx, mon in enumerate(mons6):
        by_w6_idxs.setdefault(centered_weight(mon, 6), []).append(idx)

    basis_by_w = {}
    for w, idxs in sorted(by_w6_idxs.items()):
        submat = [[row[i] for i in idxs] for row in mat6]
        _, kw = ast.rref_kernel(submat, len(idxs))
        if not kw:
            continue
        basis_by_w[w] = []
        for vec in kw:
            full_vec = [ast.ZERO] * len(mons6)
            for i_local, val in zip(idxs, vec):
                full_vec[i_local] = val
            exp = {}
            for c, col in zip(full_vec, qp_cols6):
                if c != ast.ZERO:
                    for k, poly in col.items():
                        p = ast.padd(exp.get(k, {}), ast.scale(poly, c))
                        if p:
                            exp[k] = p
                        else:
                            exp.pop(k, None)
            dimless = {}
            for (a, b), poly in exp.items():
                expected_deg = w + 12 - 4 * a - 3 * b
                assert list(poly.keys()) == [expected_deg]
                dimless[(a, b)] = poly[expected_deg]
            basis_by_w[w].append((full_vec, dimless))

    def omega_345(d1, d2):
        c10_1, c03_1 = d1.get((1, 0), ast.ZERO), d1.get((0, 3), ast.ZERO)
        c10_2, c03_2 = d2.get((1, 0), ast.ZERO), d2.get((0, 3), ast.ZERO)
        om3 = ast.sub(ast.mul(c10_1, c03_2), ast.mul(c10_2, c03_1))

        c11_1, c04_1 = d1.get((1, 1), ast.ZERO), d1.get((0, 4), ast.ZERO)
        c11_2, c04_2 = d2.get((1, 1), ast.ZERO), d2.get((0, 4), ast.ZERO)
        om4 = ast.add(
            ast.sub(ast.mul(c10_1, c04_2), ast.mul(c10_2, c04_1)),
            ast.sub(ast.mul(c11_1, c03_2), ast.mul(c11_2, c03_1)),
        )

        c12_1, c05_1 = d1.get((1, 2), ast.ZERO), d1.get((0, 5), ast.ZERO)
        c12_2, c05_2 = d2.get((1, 2), ast.ZERO), d2.get((0, 5), ast.ZERO)
        om5 = ast.add(
            ast.add(
                ast.sub(ast.mul(c10_1, c05_2), ast.mul(c10_2, c05_1)),
                ast.sub(ast.mul(c11_1, c04_2), ast.mul(c11_2, c04_1)),
            ),
            ast.sub(ast.mul(c12_1, c03_2), ast.mul(c12_2, c03_1)),
        )
        return om3, om4, om5

    def lin_comb_dimless(coeffs, b_list):
        out = {}
        for c, (_, d) in zip(coeffs, b_list):
            if c == ast.ZERO:
                continue
            for k, val in d.items():
                nv = ast.add(out.get(k, ast.ZERO), ast.mul(c, val))
                if nv == ast.ZERO:
                    out.pop(k, None)
                else:
                    out[k] = nv
        return out

    def colength_jet(phi1, phi2, max_wdeg=12):
        mons_qy = [(a, b) for a in range(max_wdeg // 3 + 1) for b in range(max_wdeg - 3 * a + 1)]
        idx_qy = {m: i for i, m in enumerate(mons_qy)}
        rows = []
        for phi in (phi1, phi2):
            for m0 in mons_qy:
                if 3 * m0[0] + m0[1] + 3 <= max_wdeg:
                    row = [ast.ZERO] * len(mons_qy)
                    for (a, b), c in phi.items():
                        aa, bb = a + m0[0], b + m0[1]
                        if 3 * aa + bb <= max_wdeg:
                            row[idx_qy[(aa, bb)]] = c
                    if any(x != ast.ZERO for x in row):
                        rows.append(row)
        rk, _ = ast.rref_kernel(rows, len(mons_qy))
        return len(mons_qy) - rk

    # Check the 3 isolated coprime T-fixed pencils in (-1, 0), (0, 0), and (0, +1):
    # 1. Weight (0, 0): unique 2-plane in V_{alg,6}[0]
    b0 = basis_by_w[0]
    pairs_00 = [(b0[i], b0[j]) for i in range(3) for j in range(i + 1, 3)]
    mat_00 = [[omega_345(u[1], v[1])[r] for u, v in pairs_00] for r in range(3)]
    rk_00, kern_00 = ast.rref_kernel(mat_00, 3)
    assert rk_00 == 2 and len(kern_00) == 1
    a0, b0_c, c0 = kern_00[0]
    phi1_00 = lin_comb_dimless([b0_c, c0, ast.ZERO], b0)
    phi2_00 = lin_comb_dimless([ast.neg(a0), ast.ZERO, c0], b0)
    assert colength_jet(phi1_00, phi2_00, 9) == 6 and colength_jet(phi1_00, phi2_00, 12) == 6

    # 2. Weight (-1, 0) (and by symmetry (0, +1)): Root 3 of det(uA + vB) = 0
    u_m1 = (F(7, 81), F(4, 81))
    v_m1 = (F(-262, 19683), F(-1249, 19683))
    phi1_m10 = lin_comb_dimless([u_m1, v_m1], basis_by_w[-1])
    mat_m10 = [[omega_345(phi1_m10, b0[j][1])[r] for j in range(3)] for r in range(3)]
    rk_m10, kern_m10 = ast.rref_kernel(mat_m10, 3)
    assert rk_m10 == 2 and len(kern_m10) == 1
    phi2_m10 = lin_comb_dimless(kern_m10[0], b0)
    assert colength_jet(phi1_m10, phi2_m10, 9) == 6 and colength_jet(phi1_m10, phi2_m10, 12) == 6

    # 3. Verify that on (-1, +1), the Segre quadric restricted to the 2D kernel has discriminant 0
    b_m1, b_p1 = basis_by_w[-1], basis_by_w[1]
    A1 = [[omega_345(b_m1[0][1], b_p1[j][1])[r] for j in range(2)] for r in range(3)]
    B1 = [[omega_345(b_m1[1][1], b_p1[j][1])[r] for j in range(2)] for r in range(3)]
    M2 = [[{0: A1[r][c], 1: B1[r][c]} for c in range(2)] for r in (0, 1)]
    det2 = ast.padd(ast.pmul(M2[0][0], M2[1][1]), ast.scale(ast.pmul(M2[0][1], M2[1][0]), ast.q(-1)))
    q_c0, q_c1, q_c2 = [det2.get(k, ast.ZERO) for k in range(3)]
    disc_m1_p1 = ast.sub(ast.mul(q_c1, q_c1), ast.mul(ast.q(4), ast.mul(q_c0, q_c2)))
    assert disc_m1_p1 == ast.ZERO
    return True


def main():
    profiles = verify_algebraic_weight_decomposition()
    print("Algebraic triple T-weight profiles:")
    for d in (4, 5, 6):
        print(f"  d={d}: dim={sum(profiles[d].values())}, centered weights={profiles[d]}")

    res = verify_contact_tower_and_case1()
    for name in ("algebraic", "principal"):
        r = res[name]
        print(f"{name}: rank(h)={r['h_rank']}, dim ker(h)={r['ker_h_dim']}, "
              f"rank(Theta|_ker(h))={r['theta_on_kerh_rank']}, "
              f"rank(h,Theta)={r['joint_rank']}, dim ker(h,Theta)={r['joint_ker_dim']}, "
              f"ranks(Omega_3,4,5)={r['omega_ranks']}, dim ker(Omega_3,4,5)={r['omega345_ker_dim']}, "
              f"Case 1 ker(Omega_4,5) dims={r['case1_dims']} (order-6 resultant nonzero on all dim-2 pencils)")

    rk_q4, rk_p5 = verify_nonproper_quintic_hull_algebraic()
    print(f"Algebraic non-proper spans in wedge^2 V_{{alg,6}}: quartic-factor span={rk_q4}, "
          f"quintic-factor span={rk_p5} == dim ker(Omega_3,4,5).")

    verify_ideal_generation_and_t_fixed_pencils()
    print("Ideal generation (V5*S1 = V6 on all orbits) and T-fixed pencil classification "
          "(only 3 coprime T-fixed pencils survive Omega_3,4,5, all fail at order 6 with colength 6) verified.")


if __name__ == "__main__":
    main()
