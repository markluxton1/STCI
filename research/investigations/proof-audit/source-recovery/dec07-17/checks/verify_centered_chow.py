"""Exact checks for STCI-Centered-Chow.tex. Run using Python 3 and SymPy.
These computations check the displayed identities, not the global duality argument.
"""
from itertools import product
import sympy as sp

z, x, y, w, t, U, V, T, S, h = sp.symbols("z x y w t U V T S h")
variables = z, x, y, w


def resultant(f, g, v, a, b):
    """Binary resultant, keeping the prescribed degrees after dehomogenizing."""
    def shifted(poly, degree, copies):
        coeffs = [sp.expand(poly).coeff(v, i) for i in range(degree, -1, -1)]
        return [[0]*i + coeffs + [0]*(copies-i-1) for i in range(copies)]
    return sp.Matrix(shifted(f, a, b) + shifted(g, b, a)).det(method="domain-ge")


def verify_specialization():
    x4, zw1, y4, zw3 = x**4, z**3*w, y**4, z*w**3
    f, g = x4-zw1, y4-zw3
    line = {z: 2+U, x: (3+5*U)*h, y: (1+2*U)*h**3, w: (1+4*U)*h**4}

    def scaled(A, B):
        return sp.Poly(resultant(A.subs(line), B.subs(line), U, 4, 4), h)

    special = scaled(f+g, f-g)
    assert special == 16*scaled(f, g)
    assert special.monoms() == [(64,)]
    generic = scaled(f+g, 2*x4+3*zw1+5*y4+7*zw3)
    assert (min(generic.monoms()), max(generic.monoms())) == ((32,), (96,))
    print("Same monomials, intrinsic weight interval [32,96] versus {64}")


def verify_centering():
    a, b = z**2*y-x**3, y**3-x*w**2
    examples = [
        (4, 4, x**4-z**3*w, y**4-z*w**3, (1+U)**4-U**4, 1),
        (4, 5, z*a-w*b+x**2*y**2-z**2*w**2, (x**2+y*w)*a+(y**2+z*x)*b,
         (1+2*U+2*V)**2, 3),
        (6, 8, x**6-z**4*y**2, y**8-z**2*w**6,
         ((1+U+V)**6-(U+V)**6)*((1+U+V)**6-(V-U)**6), 1)]
    for deg_f, deg_g, f, g, expected, weight in examples:
        m = deg_f*deg_g//4
        for value in [1, 2, -3]:
            plane = {z: 1, x: value, y: h, w: value*T*h+value**4*S}
            normalized = resultant(f.subs(plane), g.subs(plane), h, deg_f, deg_g)
            normalized = normalized/normalized.subs({T: 0, S: 0})
            den = 1+U+V
            centered = sp.cancel(den**m*normalized.subs({T: U/den, S: V/den}))
            assert sp.expand(centered-expected) == 0
            assert sp.Poly(centered, U, V).total_degree() == m-weight
        print(f"({deg_f},{deg_g}) residual degree {m-weight}, raw degree {4*m-weight}")


def monomials(n):
    return [z**a*x**b*y**c*w**(n-a-b-c)
            for a, b, c in product(range(n+1), repeat=3) if a+b+c <= n]


def rank(polys):
    vectors = [sp.Poly(f, *variables).as_dict() for f in polys]
    exponents = sorted(set().union(*(v.keys() for v in vectors)))
    return sp.Matrix([[v.get(k, 0) for v in vectors] for k in exponents]).rank()


def verify_sextic_space():
    basis = monomials(6)
    c = {z: 1, x: t, y: t**3, w: t**4}
    d = {**c, w: -t**4}

    def restrictions(f):
        return (f.subs(c), f.diff(y).subs(c), f.diff(w).subs(c), f.subs(d))

    mat = sp.Matrix([[sp.expand(p).coeff(t, i) for p in restrictions(f) for i in range(25)]
                     for f in basis])
    assert len(basis)-mat[:, :75].rank() == 23
    assert len(basis)-mat.rank() == 14
    q = x*y-z*w
    a, b, c2 = z**2*y-x**3, y**3-x*w**2, z*y**2-x**2*w
    p = [z*q, x*q, c2, y*q, -w*q]
    sections = [j*k for j in (a,b) for k in p] + [q**2*(z*w+x*y), a*a, a*b, b*b]
    assert all(all(sp.expand(v) == 0 for v in restrictions(f)) for f in sections)
    assert rank(sections) == 14
    assert rank([f.subs({x:0, y:0}) for f in sections]) == 1
    print("Sextics: double along C = 23, also containing D = 14. Basis rank 14.")


def verify_normal_expansion():
    # z=1 and x=t. Choose u=A and v=B/t. Solve for y,w modulo (u,v)^3.
    u, v, e = sp.symbols("u v e")
    first_y = t**3 + 2*t**4*u*e
    q_series = 2*t*first_y + first_y**2*u*e/t - v*e
    y_series = t**3 + q_series*u*e
    w_series = v*e-t*y_series-y_series**2*u*e/t
    q_series = t*y_series-w_series

    def trunc(p):
        poly = sp.expand(p)
        return sum(poly.coeff(e, i)*e**i for i in range(3))

    assert trunc(y_series-t**3-q_series*u*e) == 0
    assert trunc(y_series**3-t*w_series**2-q_series*t*v*e) == 0
    A, B = u*e, t*v*e
    M = t**2+y_series*A
    assert trunc(y_series**2-t**2*w_series-q_series*M) == 0
    p = [1,t,M,y_series,-w_series]
    sections = [A+B*w_series+w_series+t*y_series]
    sections += [A*p[j]+B*p[j-1] for j in range(1,5)]
    heads = [1-t**5, t, t**2, t**3, t**4]
    remainders = [0,-t**2,0,0,1]
    for f, head, rem in zip(sections, heads, remainders):
        assert sp.expand(trunc(f).coeff(e,1)-head*(u+v)) == 0
        term = trunc(f).coeff(e,2).subs({u:-1, v:1})
        assert sp.expand(term-t*head-rem) == 0
    print("All five conormal heads and all five quadratic remainders agree.")


if __name__ == "__main__":
    verify_specialization()
    verify_centering()
    verify_sextic_space()
    verify_normal_expansion()
