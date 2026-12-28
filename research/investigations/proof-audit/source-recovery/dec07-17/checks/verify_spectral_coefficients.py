"""Exact checks for STCI-One-Coefficient. Run with Python 3 and SymPy.
The general arguments are in the note. The finite ranges below are examples.
"""
import sympy as sp

z, x, y, w, t, T, H, h = sp.symbols("z x y w t T H h")
Z, X, Y, s, rho, alpha, beta = sp.symbols("Z X Y s rho alpha beta")
Q = x*y - z*w
C = {z: 1, x: t, y: t**3, w: t**4}
U, V = T**2*(T-2), T**3*(T-2)


def check_restriction(f, g, expected):
    """Keep the prescribed binary degrees even if dehomogenization drops degree."""
    assert sp.expand(f.subs(C)) == sp.expand(g.subs(C)) == 0
    a, b = [sp.Poly(p, z, x, y, w).total_degree() for p in (f, g)]
    line = {z: 1, x: t, y: H, w: t*T*H}

    def rows(form, degree, count):
        p = sp.Poly(form.subs(line), H)
        coeffs = [p.nth(i) for i in range(degree, -1, -1)]
        return [[0]*i + coeffs + [0]*(count-i-1) for i in range(count)]
    determinant = sp.Matrix(rows(f, a, b)+rows(g, b, a)).det(method="domain-ge")
    scale = determinant.subs(T, 0)
    assert scale != 0 and sp.expand(determinant-scale*expected) == 0
    return scale


def outside():
    f = y**2*Q
    g = x**4 + y**4 - z**3*w - z*w**3
    assert check_restriction(f, g, (1-T)**4) in (t**16, -t**16)
    assert sp.gcd(f, g) == 1

    def H_d(d):
        return x**(d-3)*(x**3-z**2*y) - y**(d-3)*(y**3-x*w**2)
    for a, b in [(4, 3), (4, 6), (6, 6), (6, 10), (8, 7), (10, 6)]:
        k, j = a//4, (a % 4)//2
        f = y**(a-2*k-j)*(x-y)**j*Q**k
        g = H_d(b) if not j else Q**(b//2)+(x-y)*H_d(b-1)
        assert sp.gcd(f, g) == 1
        assert check_restriction(f, g, (1-T)**(a*b//4)) in (t**(a*b), -t**(a*b))
        print(f"({a},{b}) extra components, exact target on the restricted lines")


def translated():
    f = x**4 - 2*z**2*x*y + z**3*w
    g = y**6 - (1-h)*x*y**3*w**2 - 2*h*z*y**2*w**3 + h*x**2*w**4
    p = sp.expand(1+U+h*(U**2+2*V-U))
    check_restriction(f, g, p)
    assert [p.coeff(T, i) for i in range(7)] == [1, 0, -2+2*h, 1-5*h, 6*h, -4*h, h]
    for j in range(2, 7):
        target = (-1)**j * sp.binomial(6, j)
        value, = sp.solve(p.coeff(T, j) - target, h)
        witness = sp.Poly(p.subs(h, value), T)
        assert witness.degree() == 6 and witness.is_sqf
        assert witness.eval(1) == 0 and witness.eval(0) == witness.eval(2) == 1
        assert witness.nth(j) == target
        print(f"(4,6) h={value}, c_{j}={target}, squarefree")


def moving():
    # A marked translate and two other translates, one repeated.
    K = Z*(Z+2*X-Y)**2*(Z-X+3*Y)
    m = 4
    # H(A,B)=K(A-B,B,0). First polar in the binary specialization.
    spectral = K.subs({Z: 1-T, X: T, Y: 0})
    polar = K.subs({Z: s*(1-T), X: 1+s*T, Y: 0})
    expected = m*spectral + (1-T)*sp.diff(spectral, T)
    assert sp.expand(sp.Poly(polar, s).nth(m-1)-expected) == 0
    for R in (K, (Z+X+Y)**(3*m)*K):
        N = sp.Poly(R, Z, X, Y).total_degree()
        q = N-m+1
        moved = R.subs({Z: s, X: (1+rho*s)*alpha, Y: (1+rho*s)*beta})
        lhs = sp.Poly(moved, s).nth(m-1)
        line = R.subs({Z: 1, X: rho*alpha, Y: rho*beta})
        rhs = sp.diff(line, rho, q)/sp.factorial(q)
        assert sp.expand(lhs-rhs) == 0
        assert sp.degree(lhs, rho) == 2
        print(f"Degree {N}, derivative order {q}, moving coefficient degree 2")
    # The raw singleton has a factor Z^m, so this coefficient vanishes.
    target = s**m*(s+(1+rho*s)*(alpha+beta))**(3*m)
    assert sp.Poly(target, s).nth(m-1) == 0


def directions():
    for b in range(6, 31):
        w_b = (U**2+2*V-U, U**2+V-U-U*V, U**2+3*V-U+V**2)[b % 3]
        w_b = sp.Poly(w_b*(1-U)**((b-6)//3), T)
        assert w_b.eval(0) == w_b.eval(1) == w_b.eval(2) == 0
        assert w_b.degree() == b
        assert all((-1)**j*w_b.nth(j)>0 for j in range(2,b+1))
        for r in range(1, 7):
            p = (sp.Poly(1+U,T)+2*w_b)**r
            assert all((-1)**j*p.nth(j)>0 for j in range(2, b*r+1))
    print("Direction signs checked for 6 <= b <= 30 and 1 <= r <= 6")


if __name__ == "__main__":
    translated()
    outside()
    directions()
    moving()
