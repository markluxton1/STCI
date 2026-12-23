"""Exact checks for STCI-collision-moments.md. Run with Python 3 and SymPy."""
from itertools import product
from sympy import (Poly, Rational, cancel, diff, discriminant, expand, gcd, resultant,
                   simplify, symbols, integrate)

q, X, Z, U, V, A, B = symbols("q X Z U V A B")


def normalized(p):
    return Poly(p, q).monic().as_expr()


def reverse_poly(p):
    return Poly(cancel(X**6 * p.subs(q, 1/X)), X).as_expr()


def gcd_degree(p, r, x=q):
    return Poly(gcd(p, r), x).degree()


def basis(b):
    return [(i, j) for i in range(b//3+1) for j in range(b//4+1)
            if 3*i+4*j <= b]


def verify_geometry():
    # The parametrized opposite plane curve has exactly this equation.
    for aa, bb in [(A, B), (A, 0), (0, B)]:
        Y = aa+bb*X
        vals = {U: X**2*Y, V: X**3*Y}
        K = U**4-aa*U*V**2-bb*V**3 if bb != 0 else U**3-aa*V**2
        assert expand(K.subs(vals)) == 0
    # Check the individual value and derivative conditions on each monomial.
    for i, j in basis(28):
        p = expand(X**(2*i+3*j)*(A+B*X)**(i+j))
        assert p.coeff(X, 1) == 0
        lam = -A/B
        assert simplify(p.subs(X, lam)-p.subs(X, 0)) == 0
        assert simplify(diff(p, X).subs(X, lam)+2*lam*p.coeff(X, 2)
                        +lam**2*p.coeff(X, 3)) == 0
        assert all(p.subs(A, 0).coeff(X, k) == 0 for k in (1, 2, 5))
    assert len(basis(8)) == 6 and not basis(-1)
    R = (1-13*U+12*V)*(1-14*U+12*V)
    # Verify the simultaneous rank for representative cubic and quartic lines.
    from sympy import Matrix
    for b in (4, 8, 9, 12, 16, 21, 24):
        for lines in [[(1,0)],[(1,2)],[(1,0),(2,0)],[(1,0),(1,2)],[(1,2),(0,3)]]:
            k = sum(3 if t == 0 else 4 for _,t in lines)
            rows = []
            for a0, b0 in lines:
                polynomials = [expand(X**(2*i+3*j)*(a0+b0*X)**(i+j))
                               for i,j in basis(b)]
                rows.extend([[p.coeff(X,h) for p in polynomials] for h in range(b+1)])
            assert Matrix(rows).rank() == len(basis(b))-len(basis(b-3*k))
    # Recover the off-anchor quartic from the exceptional zeros.
    Q = expand(1 + integrate(4*X**3 - 1, (X,-1,q)))
    assert Q == q**4-q-1 and discriminant(Q,q) != 0
    assert cancel(X**4*Q.subs(q,1/X)) == 1-X**3-X**4
    return R


def verify_example(R):
    blocks = [normalized(u*q**3-j*q+12) for u,j in product((1,2),(13,14))]
    assert all(discriminant(p,q)>0 for p in blocks)
    C,D,E,F = blocks
    spectrum = expand(C*D*E*F)
    for kind, pair, expected in [
        ("original", (C*D,E*F), [54,54]),
        ("swapped", (C*E,D*F), [39,84])]:
        assert expand(pair[0]*pair[1]) == spectrum
        assert normalized(gcd(*pair)) == q-1
        opposite = []
        values = []
        zero_values = []
        for u,p in enumerate(pair,1):
            p=expand(p)
            assert gcd_degree(p, diff(p,q)) == 0
            assert gcd_degree(p, p.subs(q,-q)) == 0
            assert p.coeff(q,5) == 0
            opposite.append(resultant(p,Z-u*q**2,q))
            values.append(-2*u*p.coeff(q,4))
            # On the exceptional curve the pole coordinate is q/u.
            tail=expand(p.subs(q,u*q)/u**6)
            critical=normalized(diff(tail,q))
            total=critical.coeff(q,4)**2-2*critical.coeff(q,3)
            zero_values.append(u**3*total)
            assert u**3*total == Rational(2,3)*values[-1]
            P=reverse_poly(p)
            # Any centered six roots here admit their own octic.
            local = 1 + sum(P.coeff(X,2*i+3*j)*u**(i+j)*U**i*V**j
                            for i,j in basis(8) if (i,j) != (0,0))
            assert expand(local.subs({U:X**2/u,V:X**3/u})-P)==0
            assert (expand(local-R) == 0) == (kind=="original")
        assert gcd_degree(*opposite,Z) == 0
        assert values==expected
        print(kind, "scaled second moments", values, "scaled zero sums", zero_values)
        assert zero_values == ([36,36] if kind=="original" else [26,56])
    assert (1+Rational(1,2))/2==Rational(3,4)
    assert (1+2)/Rational(2)==Rational(3,2)


if __name__=="__main__":
    verify_example(verify_geometry())
    print("All exact checks passed.")
