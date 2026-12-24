"""Replay the endpoint equations and finite interpolation over Q with SymPy."""
from sympy import Matrix, Poly, QQ, expand, factor, resultant, symbols

U, V, t, u, v, r = symbols("U V t u v r")
h, j, q = U - 1, U**3 - V**2, U - V
f = h + t*(U**2-V**2) - t**2*V*j
g = h*(1+t*U*V) + t*j*(1+t*U**2)
changed = f-t*q**2
assert expand((1+t*U**2)**2*f-(1+t*q-t**2*U**2*V)*g-t*q*h**2) == 0
assert expand(resultant(f, g, t)-h**3*j**3) == 0
residual = factor(resultant(changed, g, t)/(h*j))
assert Poly(residual, U, V).total_degree() == 8
assert all(residual.subs(cut) != 0 for cut in ({U: 1}, {U: 0}, {V: 0}))
assert Poly(residual, U, V).gcd(Poly(j, U, V)).total_degree() == 0
point = {U: 1, V: -3, t: -1}
assert changed.subs(point) == g.subs(point) == 0 and j.subs(point) != 0
print("Residual factor in compressed parameter:", residual)

z, x, y, w = symbols("z x y w")
H, J = z**2*y-x**3, y**3-x*w**2
F_new = 2*z*w*(x*y-z*w)+z*H-w*J
G_old = (x**2+y*w)*H+(y**2+z*x)*J
for coord in [z, x, y, w]:
    first, second = (Poly(row.subs(coord, 0), z, x, y, w, domain=QQ)
                     for row in (F_new, G_old))
    assert first.gcd(second).total_degree() == 0


def local_coefficients(expr, sign):
    return Poly(expr.subs({U: 1+u, V: sign+v}), u, v, domain=QQ).as_dict()


def jet_basis(k):
    return [(i, n-i) for n in range(k) for i in range(n+1)]


def multiplication(expr, sign, k):
    """Multiplication on Q[u,v]/(u,v)^k."""
    basis = jet_basis(k)
    terms = local_coefficients(expr, sign)
    return Matrix([[terms.get((x-i, y-j), 0) for i, j in basis]
                   for x, y in basis])


def endpoint_drop_table(sign, k):
    """Endpoint rings in the t=r^5 model, each modulo the cube of its parameter."""
    n = len(jet_basis(k))
    columns = Matrix.zeros(6*n, 6*n)
    # Relations f on the first length-three jet and reversed f on the second.
    f_coeffs = [h, U**2-V**2, -V*j]
    for start, coeffs in [(0, f_coeffs), (3, f_coeffs[::-1])]:
        for src in range(3):
            for i in range(3-src):
                row, col = start+src+i, start+src
                columns[n*row:n*(row+1), n*col:n*(col+1)] = multiplication(
                    coeffs[i], sign, k
                )
    table = []
    for degree in range(2, 6):
        # Simultaneous evaluation of a single binary form at 0 and infinity.
        ev = Matrix.zeros(6*n, (degree+1)*n)
        for i in range(3):
            ev[i*n:(i+1)*n, i*n:(i+1)*n] = Matrix.eye(n)
            ev[(3+i)*n:(4+i)*n, (degree-i)*n:(degree-i+1)*n] = Matrix.eye(n)
        table.append(6*n - columns.row_join(ev).rank())
    return table


for sign, multiplicity in [(1, 3), (-1, 2)]:
    for k in [1, 2, 3, 4]:
        table = endpoint_drop_table(sign, k)
        print("mark", sign, "jet", k, "defects", table)
        assert table[0] - table[1] == min(k, multiplicity)
    assert table == ([6, 3, 1, 0] if sign == 1 else [4, 2, 1, 0])


def common_lengths(c, sign):
    F, G = r**3*f.subs(t, r**5), r**5*g.subs(t, r**5)
    rows = [F**2+(r**4*q+c)*G, G**2]
    coeffs = [a for row in rows for a in Poly(row, r).coeffs()]
    dims = []
    for k in [1, 2, 3]:
        matrix = Matrix.hstack(*(multiplication(a, sign, k) for a in coeffs))
        dims.append(matrix.rows-matrix.rank())
    return dims


for c in [0, 1]:
    for sign in [1, -1]:
        dims = common_lengths(c, sign)
        print("shear", c, "mark", sign, "coefficient lengths through jet 3", dims)
        assert dims == ([1, 3, 3] if c == 0 and sign == 1 else [1, 1, 1])

# December 24 fixed-subcurve comparison: verify the source identities,
# not an all-parameter classification of the residual schemes.
sigma = symbols("sigma")
D = x**2*y**2-z**2*w**2
F44, G44 = x*H+D-y*J, y*H+x*J
F45, G45 = z*H+D-w*J, G_old
Gpad = (z+w)*G44+(x-y)*F44
K = y*(z-x)*H+(x-y)*D+x*(w-y)*J
assert expand(Gpad-G45-K) == 0

def weight_rows(row):
    return {sum(a*b for a, b in zip(exps, (0, 1, 3, 4)))
            for exps, c in Poly(row, z, x, y, w).terms() if c}

assert weight_rows(F44) == {4, 8, 12}
assert weight_rows(F45) == {3, 8, 13}
assert weight_rows(G45) == {5, 10, 15}
assert weight_rows(Gpad-G45) == {6, 7, 9, 11, 13, 14}

Fs = (1-sigma)*F44+sigma*F45
Gs = (1-sigma)*(z+w)*G44+sigma*G45
def torus_row(row):
    return expand(row.subs({z: 1, x: r, y: U*r**3, w: V*r**4}))

for sign in [1, -1]:
    point = {U: 1, V: sign}
    assert torus_row(Fs).subs(point) == torus_row(Gs).subs(point) == 0
    normal_jacobian = Matrix([[torus_row(row).diff(q).subs(point)
                               for q in (U,V)] for row in (Fs,Gs)])
    frame_jacobian = Matrix([[torus_row(row).diff(q).subs(point)
                              for q in (U,V)] for row in (H,J)])
    normal_det = factor(normal_jacobian.det()/frame_jacobian.det())
    expected = 2*sigma*(1-sigma)*r**5*(r-1)**2 if sign == 1 else 0
    assert expand(normal_det-expected) == 0
    print("Fixed-subcurve interpolation normal determinant at", sign, ":", normal_det)
