"""Exact calculations for Simultaneous discriminants on the (1,2) space.

Run with Python 3 and SymPy. All monomial coefficients are ordinary
coefficients of Q(sum_j p_ij), reduced by the Pluecker relation. The two
numerical points certify that no unspecified linear or determinantal mark
must vanish on the indicated centers. The scheme and rank computations
use polynomial identities. This is not an enumeration of a Groebner fan.
"""
from itertools import combinations, combinations_with_replacement
import sympy as s

indices = range(4)
edges = list(combinations(indices, 2))
upper = list(combinations_with_replacement(indices, 2))
coords = s.symbols(' '.join(f'a{i}{j}' for i, j in upper))
A = s.Matrix(4, 4, lambda i, j: coords[upper.index(tuple(sorted((i, j))))])
edge_names = [''.join(map(str, e)) for e in edges]


def chow(B):
    """The twenty coefficients, using p03 p12 = p02 p13 - p01 p23."""
    E = s.Matrix(4, 6, lambda i, j: int(i == edges[j][0])-int(i == edges[j][1]))
    W = E.T * B * E
    cs = {'R'+edge_names[i]+edge_names[j]: W[i, j]/(2 if i == j else 1)
          for i, j in combinations_with_replacement(range(6), 2)}
    removed = cs.pop('R0312')
    cs['R0213'] += removed
    cs['R0123'] -= removed
    assert len(cs) == 20
    return {k: s.expand(f) for k, f in cs.items()}


def linear_marks(B):
    """Input and Chow marks, with all pair comparisons within each frame."""
    out = {}
    for block in ({str(A[i, j]): B[i, j] for i, j in upper}, chow(B)):
        out.update(block)
        for i, j in combinations(block, 2):
            out[i+'-'+j] = s.expand(block[i]-block[j])
    assert len(out) == 265
    return out


def bordered(B):
    return B.row_join(s.ones(4, 1)).col_join(s.Matrix([[1, 1, 1, 1, 0]]))


def check_point(B, vanishing, extra_zeros, determinants):
    got = {k for k, val in linear_marks(B).items() if val == 0}
    assert got == vanishing, got ^ vanishing
    D = {e: B.extract(e, e).det() for n in range(2, 5) for e in combinations(indices, n)}
    assert len(D) == 11
    assert {e for e in D if not D[e]} == {(0, 1), (0, 2)}
    K = bordered(B)
    assert (B.det(), K.det()) == determinants
    zeros, count = set(), 0
    for n in range(1, 6):
        subsets = list(combinations(range(5), n))
        for I in subsets:
            for J in subsets:
                count += 1
                if K.extract(I, J).det() == 0:
                    zeros.add(tuple(sorted((I, J))))
    expected = {((4,), (4,)), ((0, 1), (0, 1)), ((0, 2), (0, 2))} | extra_zeros
    assert count == 251 and zeros == expected, zeros ^ expected
    print('Verified all 265 linear tests, 11 principal determinants and 251 bordered minors.')


def det_pair(B):
    return [s.expand(B.extract(J, J).det()) for J in [(0, 1), (0, 2)]]


def double_contact():
    p, q, u, v = s.symbols('p q u v')
    B = s.Matrix([[1, 2+p, q-1, u+2*p+2*q],
                  [2+p, 4+4*p+q, -u, 0],
                  [q-1, -u, 1, 2+p],
                  [u+2*p+2*q, 0, 2+p, v]])
    cuts = {'a13', 'a00-a22', 'a01-a23', 'R0102-R0223', 'R0103-R0112'}
    rows = s.Matrix([linear_marks(A)[k] for k in sorted(cuts)])
    assert rows.jacobian(coords).rank() == 5
    assert all(linear_marks(B)[k] == 0 for k in cuts)
    assert s.Matrix([B[e] for e in upper]).jacobian([p, q, u, v]).rank() == 4
    center = B.subs({p: 0, q: 0})
    check_point(center.subs({u: 8, v: -6}), cuts, {((1,), (3,))}, (4440, -344))
    pts = [s.Matrix([-2, 1, 0, 0]), s.Matrix([1, 0, 1, 0])]
    for i, w in enumerate(pts, 1):
        assert s.expand((w.T*B*w)[0]) == i*q
        assert all(s.expand((center*w)[j]) == 0 for j in (0, i))
    f, g = det_pair(B)
    assert (f, g) == (q-p**2, 2*q-q**2)
    assert s.Matrix([f, g]).jacobian([p, q]).subs({p: 0, q: 0}) == s.Matrix([[0, 1], [0, 2]])
    # Invert 2-q at the origin. The two generators then generate (q,p^2).
    assert s.cancel(g/(2-q)) == q and s.expand(q-f) == p**2
    # The stronger signed line comparison from (H,P_1) does see this example.
    assert s.expand(B[1, 1]-2*B[0, 1]+B[1, 3]) == 2*p+q
    # Ordinary (1,1) conditions for 11 planes at the generic center.
    T = center.col_join(s.ones(1, 4)).col_join(s.Matrix([
        list(center.row(i)-center.row(j)) for i, j in edges]))
    assert [(i, j) for i in range(11) for j in indices if s.expand(T[i,j]) == 0] == [(1, 3), (3, 1)]
    hits = {(i, j, l, h) for i, j in combinations(range(11), 2) for l, h in edges
            if not s.expand(T.extract((i, j), (l, h)).det())}
    assert hits == {(0, 1, 0, 1), (0, 2, 0, 2), (0, 5, 0, 1),
                    (0, 6, 0, 2), (1, 5, 0, 1), (2, 6, 0, 2)}
    print('Double contact: two distinct projective points, evaluation rank 1, local ideal (q,p^2).')


def clean_contact():
    cuts = {'a01-a02', 'a11-a22', 'R0101-R0202', 'R0212-R1212'}
    B = s.Matrix([[1, 3, 3, -17], [3, 9, 14, 25], [3, 14, 9, 40], [-17, 25, 40, -32]])
    check_point(B, cuts, {((0, 4), (1, 2))}, (77185, -20905))
    rows = s.Matrix([linear_marks(A)[k] for k in sorted(cuts)])
    assert rows.jacobian(coords).rank() == 2
    x, z, t, P, L, Y, Z = s.symbols('x z t P L Y Z')
    C = A.subs({A[0, 0]: 1, A[0, 1]: x, A[0, 2]: x+t*P,
                A[1, 1]: z, A[2, 2]: z+t*L})
    f, g = det_pair(C)
    first = f-t*Y
    residual = s.cancel((g-t*Z-first)/t)
    assert first == z-x**2-t*Y
    assert s.expand(residual-(L-2*x*P-t*P**2+Y-Z)) == 0
    assert abs(s.Matrix([first, residual]).jacobian([z, Z]).det()) == 1
    print('Clean dependence: evaluation rank 1, common codimension 1, saturated rank 2.')


if __name__ == '__main__':
    double_contact()
    clean_contact()
