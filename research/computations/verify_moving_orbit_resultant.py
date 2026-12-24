"""Exact checks for STCI-normal-directions-and-the-moving-resultant.md.

Run with Python 3 and SymPy. Uses only polynomial arithmetic over the rationals.
"""
import sympy as sp

t, x, h, u, v, z, T, S = sp.symbols("t x h u v z T S")


def move_chart(poly, degree):
    """Write t = 2 + 1/x and homogenize to the given width."""
    return sum(c * (1 + 2*x)**j * x**(degree-j)
               for (j,), c in sp.Poly(poly, t).terms())


def moving(f, g, d, e, point):
    """Use P = (2,5) and Q = (7,3)."""
    a, b = point
    A = sp.Poly(f, u, v).total_degree()
    B = sp.Poly(g, u, v).total_degree()
    repl = {u: a + h*(2 + 7*x), v: b + h*(5 + 3*x)}
    first = move_chart(f, d).subs(repl).expand()
    second = move_chart(g, e).subs(repl).expand()
    assert (sp.degree(first, x), sp.degree(second, x)) == (d+A, e+B)
    return sp.Poly(sp.resultant(first, second, x), h), A*B


def order(poly):
    assert not poly.is_zero
    return min(j for (j,) in poly.monoms())


def quartic_quintic():
    tau = t**5
    f = u - 1 + (u**2-v**2)*tau - v*(u**3-v**2)*tau**2
    g = (u - 1)*(1+tau*u*v) + tau*(1+tau*u**2)*(u**3-v**2)
    old = sp.factor(sp.resultant(f, g, t))
    assert sp.expand(old - (u-1)**15*(u**3-v**2)**15) == 0
    c = None
    for point, expected in [((1, 1), 3), ((1, -1), 2), ((1, 2), 0), ((2, 3), 0)]:
        a, b = point
        raw, correction = moving(f, g, 10, 10, point)
        zero = (15 if a == 1 else 0) + (15 if a**3 == b**2 else 0)
        # The direction (2,5) avoids the initial cones of the ordinary divisor.
        assert order(sp.Poly(old.subs({u: a+2*h, v: b+5*h}), h)) == zero
        assert order(raw) - zero - correction == expected
        # In this x-chart the original endpoints are -1/2 and 0.
        B0 = (a+h*(2-sp.Rational(7, 2))-1)**15
        Binf = ((a+2*h)**3-(b+5*h)**2)**15
        def line(sign):
            return 7*(b+5*h-sign)-3*(a+2*h-1)
        pred = sp.Poly(h**correction * B0*Binf * line(1)**3 * line(-1)**2, h)
        if c is None:
            c = raw.LC()/pred.LC()
        assert raw == sp.Poly(pred.as_expr()*c, h)
        print("quartic-quintic", point, "orders", zero, order(raw), "n", expected)
    # Project the generic t=2 slice in direction (T,1).
    def at_line(row):
        return row.subs({u: T*z-S, v: z, t: 2})
    r = sp.resultant(at_line(f), at_line(g), z)
    primitive = sp.cancel(r / sp.Poly(r, S).LC())
    assert sp.expand(primitive - (S-T+1)**3*(S+T+1)**2) == 0
    print("monic in T", sp.factor(-primitive))


def lift(poly, k):
    """Return the weight polynomial after removing t^(12k)."""
    g = 0
    for (j,), c in sp.Poly(poly, v).terms():
        i = (2*j) % 3
        l = (j-2*i)//3
        y_exp = 4*k - 3*i - 4*l
        assert min(l, y_exp) >= 0 and 2*i + 3*l == j
        assert y_exp + j + i + l == 4*k and 3*y_exp + 4*j + i == 12*k
        g += c*u**y_exp*v**j
    assert sp.expand(g.subs(u, 1) - poly) == 0
    return g


def cubic():
    for k in (1, 2, 3):
        m = 3*k
        P = (1-v)**(m-1)*(1+(m-1)*v)
        g = lift(P, k)
        for w, expected in [(1, m-1), (sp.Rational(-1, m-1), 1), (2, 0)]:
            raw, correction = moving(u-1, g, 0, 0, (1, w))
            assert order(raw) - correction == expected
        print("cubic, mate degree", 4*k, "multiplicities", m-1, 1)


def same_resultant():
    # Check the simplest equal-degree example with both widths positive.
    b = 12
    j, N, l = b-3, 3*b//4, b//3
    for P, count in [((1-v)**(N-1)*(1+(N-1)*v), 2),
                     ((1-v)**2*(1+2*v)*(1+v**(N-3)), N-1)]:
        g0 = lift(P, b//4)
        c = sp.diff(g0, u).subs({u: 1, v: 1})
        g0 -= c*(u-1)*u**(b-9)*v**6
        assert all(sp.diff(g0, w).subs({u: 1, v: 1}) == 0 for w in (u,v))
        assert sp.degree(sp.sqf_part(P, v), v) == count
        f = (u-1)*(1+t**(4*j)*v**j) + t**(3*b-3)*g0
        g = f + t**j*(u-1)**l
        # Check the root-product expression on two independent specializations.
        for a,w in [(2,3),(3,-2)]:
            raw = sp.resultant(f.subs({u:a,v:w}), g.subs({u:a,v:w}), t)
            assert raw == (a-1)**(4*j*(l+1))*w**(3*j*j)
        print("equal degrees", b, "distinct orbits", count, "zeros", count-1)


if __name__ == "__main__":
    quartic_quintic()
    cubic()
    same_resultant()
