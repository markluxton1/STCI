"""Exact checks for Resultant coordinates in general position.

Run with Python 3 and SymPy. The two lists of coordinates are ordinary
monomial coefficients before and after reduction by the Pluecker relation.
The script checks the linear algebra in the proof, including all square
minors of the two bordered matrices. The flatness argument is in the note.
"""
from itertools import combinations, combinations_with_replacement, product
import sympy as S

I = range(4)
edges = list(combinations(I, 2))
labels = list(combinations_with_replacement(I, 2))
variables = S.symbols(" ".join(f"a{i}{j}" for i, j in labels))
pos = {p: i for i, p in enumerate(labels)}
A = S.Matrix(4, 4, lambda i, j: variables[pos[tuple(sorted((i, j)))]])
inc = S.Matrix(4, 6, lambda i, j: int(edges[j][0] == i) - int(edges[j][1] == i))
W = inc.T * A * inc
c = [S.expand(W[i, i]/2) for i in range(6)]
R = {(i, j): S.expand(W[i, j]/(2 if i == j else 1))
     for i, j in combinations_with_replacement(range(6), 2)}
rr = R.copy()
removed = rr.pop((2, 3))  # p03 p12 = p02 p13 - p01 p23
rr[1, 4] += removed
rr[0, 5] -= removed


def check_frames():
    for rows in (R, rr):
        for divided in (False, True):
            marks = {S.expand(r / (2 if divided and i != j else 1))
                     for (i, j), r in rows.items()}
            assert 0 not in marks and len(marks) == len(rows)
    assert S.expand(rr[0, 5] - R[0, 5] + R[2, 3]) == 0
    print("Both frames have generically distinct nonzero marks.")


a, t, f, g, b, i, j, k, s, d = variables
z1, z2, z3, z4 = d, f-a, g-t, j-i
z5, z6, z7 = 2*c[3], 2*c[5], rr[0, 5]
xi, L = b - 3*t + 2*a, b - 4*t + 4*a
D = a*b - t*t
h = rr[0, 2] - rr[0, 3]
q, p, r = c[1]-c[2], c[3], 2*c[0]-c[4]


def check_coordinates():
    assert S.expand(2*c[0]*L - xi**2 - D) == 0
    assert S.expand(L-(z1-4*z2+2*z3-4*z4+z5-z6+2*z7)) == 0
    assert S.expand(h-(xi+z2-z3+z4)) == 0
    assert S.expand(h-(r+p-q)) == 0
    assert S.expand(L-(d-2*(j-a)+2*r)) == 0
    assert S.expand(rr[0, 2]-(c[0]+c[2]-c[4])) == 0
    assert S.expand(rr[0, 3]-(c[1]-c[0]-c[3])) == 0
    assert S.Matrix([z1,z2,z3,z4,*[2*x for x in c]]).jacobian(variables).det() == 8
    assert S.Matrix([d,j-a,xi,k,*[2*x for x in c]]).jacobian(variables).det() == -16
    assert S.Matrix([d,j-a,p,q,h,xi,k,2*c[0],c[2],c[5]]).jacobian(variables).det() != 0
    old = {a:1,f:1,g:t,b:4*t-4,i:2*t+s-2,j:2*t+s-2,k:2*s,d:0}
    for test in [z1,z2,z3,z4,z5,z6,z7]:
        assert S.expand(test.subs(old)) == 0
    assert S.expand(rr[0, 2].subs(old)-(s-1)) == 0
    assert S.expand(rr[0, 3].subs(old)-(s-t+1)) == 0
    print("Both coordinate charts and determinant identities verified.")


def check_matrix(B, expected, dets, repeated):
    K = B.row_join(S.ones(4,1)).col_join(S.Matrix([[1,1,1,1,0]]))
    assert (B.det(), K.det()) == dets
    n = 0
    zeros = set()
    for m in range(1,6):
        indices = list(combinations(range(5), m))
        for J, T in product(indices, repeat=2):
            n += 1
            if not K.extract(J,T).det():
                zeros.add(tuple(sorted([J,T])))
    assert n == 251
    assert zeros == expected, zeros
    assert {x for x in labels if B[x] == 0} == {(3,3)}
    assert {pair for pair in combinations(labels, 2) if B[pair[0]] == B[pair[1]]} == repeated
    assert all(B[u]+B[v] > 0 for u,v in combinations(labels,2))
    print("All 251 minors verified. Determinants", dets)


def check_examples():
    first = S.Matrix([[1,2,1,2], [2,4,5,5], [1,5,6,3], [2,5,3,0]])
    second = S.Matrix([[1,2,8,3], [2,4,7,1], [8,7,10,9], [3,1,9,0]])
    common = {((3,),(3,)), ((4,),(4,)), ((0,1),(0,1)), ((1,2,4),(1,2,4))}
    check_matrix(first, common | {((0,2),(0,4)), ((0,4),(1,3)), ((1,4),(2,3)),
                                  ((2,3,4),(2,3,4))}, (37,-3),
                 {((0,0),(0,2)), ((0,1),(0,3)), ((1,2),(1,3))})
    check_matrix(second, common, (729,-77), {((0,0),(1,3))})
    subs = {A[x]: second[x] for x in labels}
    assert [2*v.subs(subs) for v in c] == [1,-5,-5,0,2,-8]
    assert all(v.subs(subs) == 0 for v in [p,q,h,xi,d,j-a,L,D])
    lam = S.Symbol("lambda")
    v = S.Matrix([1,2,0,0])
    g = S.ones(4,1)
    family = second + lam * (v*g.T + g*v.T)
    assert S.expand(family[:2,:2].det()) == -lam**2
    assert inc.T * family * inc == inc.T * second * inc
    assert family[3,3] == family[1,3]-family[0,0] == 0
    print("Fixed Chow family and its quadratic contact verified.")


if __name__ == "__main__":
    check_frames()
    check_coordinates()
    check_examples()
