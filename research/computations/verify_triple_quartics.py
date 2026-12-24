"""Exact checks for STCI-triple-quartics.tex. Run with Python 3 and SymPy.
All equations use characteristic zero. No sampling or numerical ranks.
"""
import sympy as s
from functools import lru_cache
from sympy.polys.rings import ring

r, A, t, p = s.symbols("r A t p")
z, x, y, w = s.symbols("z x y w")
Q, H, J, K = x*y-z*w, z**2*y-x**3, y**3-x*w**2, z*y**2-x**2*w
lin = [z, x, 0, y, w]
quad = [z**2, z*x, x**2, z*y, z*w, x*w, y**2, y*w, w**2]


def coeff(f, i):
    return s.expand(f).coeff(r, i)


def lift(f, basis):
    return sum(coeff(f, i)*v for i, v in enumerate(basis))


def restriction(D):
    return s.expand(D.subs({z: 1, x: r, y: r**3, w: r**4}))


def transition(a, b, c, d, moving=True):
    """Second coefficient of r^(7+e) m' on the linear normal section.
    X=(1+v/r^3)/(r*(1+(u+3rv/2)/r^4))."""
    U, V = a+b*r, c+d*r
    f, g = V/r**3, (U+3*r*V/2)/r**4
    # X^i has second coefficient r^(-i) times the expression below.
    def x2(i):
        return s.binomial(i, 2)*f**2-i*i*f*g+s.binomial(i+1, 2)*g**2
    u2 = (g**2-x2(3))/(2*r**3)
    v2 = (2*g**2+x2(4)-3*(3*g**2-2*f*g))/r**4
    extra = (f-g)*(a*V-c*U)/r**8 if moving else 0
    return s.expand(r**7*(U*v2 - V*u2 + r*extra))


def matrix(U, V, pole, numerator, basis):
    """Columns for the chosen lifts of the basis, then Q^2. Use phi = numerator/pole."""
    W = U+r*V/2
    T = W+r*V
    cols, forms = [], []

    def derivative(B):
        return V*restriction(s.diff(B, y))+T*restriction(s.diff(B, w))

    for S in basis:
        R = s.expand(W*S)
        L = lift(R, lin)
        M = lift(sum(coeff(R, i+6)*r**i for i in range(5)), lin)
        M0 = restriction(M)
        B = lift(V*S-2*r**5*M0, quad)
        assert s.expand(R-restriction(L)-r**6*M0) == 0
        assert s.expand(V*S-restriction(B)-2*r**5*M0) == 0
        forms.append(s.expand(L*H+M*J+B*Q))
        error = (V*derivative(L)-2*r**5*U*derivative(M)
                 + M0*(3*r**3*V**2-r*T**2)-W*derivative(B))
        cols.append(s.expand(8*(pole*error+numerator*S)))
    forms.append(Q**2)
    cols.append(s.expand(8*pole*W**2))
    if any(g.has(p) for g in cols):
        # Terms above degree five vanish by the two gluing equations.
        X = p*(A+t**2-3*t+5)-(4*A+t**2+2)
        Y = A*(A+t**2+3*t+5)-p*(4*A+t**2+2)
        cols[4] = s.expand(cols[4]-r**6*X)
        cols[5] = s.expand(cols[5]-r**6*(A*X+Y)+r**7*X)
    assert max(s.degree(g, r) for g in cols) <= 5
    return s.Matrix([[coeff(g, i) for g in cols] for i in range(6)]), forms


def check_cubic(mat, forms, cubic):
    assert len(forms)-mat.rank() == 4
    for vector in mat.nullspace():
        D = sum(f*v for f, v in zip(forms, vector))
        assert s.div(D, cubic, z, x, y, w)[1] == 0


def constant_case():
    assert s.expand(transition(1, 0, 2, 0, False)-3*(1+r)*(1+r*r)/r**5) == 0
    constraints = s.Matrix([[coeff((1+r)*r**j, i) for j in range(10)] for i in (2, 5, 8)])
    basis = [sum(v[i]*r**i for i in range(10)) for v in constraints.nullspace()]
    mat, _ = matrix(s.Integer(1), s.Integer(2), r*(1-r), 3, basis)
    assert mat.shape == (6, 8) and mat.rank() == 6
    pencil = [r*(r-1)*(2*r**6+r**4+2*r**3+r**2+2), r**3*(r-1)**3]
    check, _ = matrix(s.Integer(1), s.Integer(2), r*(1-r), 3, pencil)
    assert check*s.Matrix([[1, 0], [0, 1], [0, 2]]) == s.zeros(6, 2)
    print("Constant direction with exact defect 3: dimension 2.")


def normalized_matrix():
    b, c = (1+t)/4, (1-t)/2
    P = transition(A/2, b, c, 1)
    B = (A+t**2-3*t+5)
    assert s.expand(8*P-3*(r+2-t)-B/r-(4*A+t**2+2)/r**2
                    - A*(A+t**2+3*t+5)/r**3-3*A**2*(2+t)/r**4-3*A**3/r**5) == 0
    basis = [r**i*f for i in (0, 3, 6) for f in (1-r, r**2-A*r)]
    return matrix(A/2+b*r, c+r, r-p, -(3*(r+2-t)*(r-p)+B)/8, basis)


def endpoints(M):
    # p=0, 2b+c=1. Each quadratic polynomial is irreducible over Q.
    for value, relation in [(0, t**2+2), (1+t, t**2+4*t+6)]:
        mat = M.subs({p: 0, A: value})
        for i in range(7):
            m = mat[:, [j for j in range(7) if i != j]].det(method="domain-ge")
            if s.rem(m, relation, t):
                break
        else:
            raise AssertionError("Expected a nonzero minor at this endpoint")
    # p=0, 2b+c=0. W=r^2/2, so S has gaps at 0,3,6.
    P = transition(0, 1, -2, 1)
    basis = [r**i for i in (1, 2, 4, 5, 7, 8)]
    mat, forms = matrix(r, r-2, r, -r*P, basis)
    check_cubic(mat, forms, J-4*w*Q)
    print("Endpoint defect: dimensions 1, 1, 4 for the three types. Reverse for infinity.")


def interior(M, forms):
    special = {A: 1, t: 0, p: 1}
    check_cubic(M.subs(special), [f.subs(special) for f in forms],
                H+J-2*K+(z+x-y-w)*Q)
    example = M.subs({A: 4, t: 0, p: 2})
    assert example.rank() == 6
    vector = example.nullspace()[0]
    basis = [r**i*f for i in (0, 3, 6) for f in (1-r, r**2-4*r)]
    assert vector[-1] == 1
    assert s.expand(176*sum(v*b for v, b in zip(vector, basis))-(r-2)**3*(r+2)**5) == 0
    # Work with pairs in Q[h][v] / (v^2-D*N), v = D*t.
    R, h = ring("h", s.QQ)
    D, E, N = h*h-h+1, h*h+2, 3*h*h*(h-1)
    def entry(expr):
        # D^5 E times a matrix entry. A=(h+1)^2/D, p=(h+1)(h+2+t)/E.
        pair = [R.zero, R.zero]
        for (i, j, k), c in s.Poly(expr, A, p, t).terms():
            assert j <= 1
            for m in range(j+1):
                order = k+m
                exponent = 5-i-(order+1)//2
                assert exponent >= 0
                pair[order%2] += (int(c)*(h+1)**(2*i+j)*(h+2)**(j-m)*
                                  E**(1-j)*N**(order//2)*D**exponent)
                assert int(c) == c
        return tuple(pair)
    entries = [[entry(v) for v in row] for row in M.tolist()]
    @lru_cache(None)
    def determinant(columns):
        if not columns:
            return R.one, R.zero
        u, v = R.zero, R.zero
        for index, col in enumerate(columns):
            a, b = entries[6-len(columns)][col]
            f, g = determinant(columns[:index]+columns[index+1:])
            sign = (-1)**index
            u += sign*(a*f+D*N*b*g)
            v += sign*(b*f+a*g)
        return u, v
    def norm(skip):
        u, v = determinant(tuple(i for i in range(7) if i != skip))
        return u*u-D*N*v*v
    gcd = norm(0).gcd(norm(6)).monic()
    assert gcd == h**22*(h+1)**10*D**34*E**6
    print("Interior defect: gcd = h^22 (h+1)^10 D^34 E^6.")
    print("Dimension 1 away from h=0, dimension 4 at h=0 (only cubic multiples).")


if __name__ == "__main__":
    constant_case()
    M, forms = normalized_matrix()
    endpoints(M)
    interior(M, forms)
