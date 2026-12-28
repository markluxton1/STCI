"""Exact plane-section test over QQ for complete intersections of translated quartics.

Use SymPy. Run 'python section_test.py' for the built-in checks.
Import x, y, z, w, reconstruct, and optionally sections_from_pair. Example:

    cycle = [(1, 1, 3), (1, -1, 2)]    # (u, v, n), C=[1:r:u*r**3:v*r**4]
    sections = {t: [f_t, g_t] for t in ...}   # ideal in QQ[x,y], z=1, w=t
    pair = reconstruct(4, 5, cycle, sections)

Each ideal describes the ENTIRE affine plane section and may have any number
of generators. Supply polynomials as SymPy expressions and rationals as exact
numbers. A list of (t, generators) pairs also works. Bad sample data raises
ValueError. For valid data the result is a witness (F, G) or None if the
proposed sections are incompatible. This does not search over unknown sections.

The test requires N >= max(b+1,a+b-3) distinct nonzero t. For the proof
with fewer than a+b-1 planes see the duality calculation on page 12 of
STCI-moduli.pdf. Here is the elementary proof for N >= a+b-1:
A nonzero restriction of F to z=w=0 and a basepoint-free system for G there
allow a pair missing that line. Then all their sliced intersections have full
length ab by Bezout, hence equal the given subschemes by containment. N>b
forces vanishing on each marked quartic by evaluating at 4N distinct roots.
The CI ring is free over QQ[z,w], with a basis in degrees <= a+b-2 given by
lifting a monomial basis of the central binary CI. The predicted and actual
multiplication traces on each basis element are binary forms of its degree.
They agree at the N samples, so agree everywhere. On the generic plane fiber
the marked points are among the actual points. Traces of their idempotents
now certify all lengths and exclude any other components in characteristic 0.
"""
from itertools import combinations_with_replacement
from fractions import Fraction

import sympy as sp

z, x, y, w = sp.symbols("z x y w")
T = sp.Symbol("T")
coords = z, x, y, w


def _rational(c):
    if not isinstance(c, (int, Fraction, sp.Rational)) or isinstance(c, bool):
        raise ValueError("Use exact rational numbers, e.g. sp.Rational(1, 2).")
    return sp.Rational(c)


def _positive_integer(c):
    c = _rational(c)
    if c.q != 1 or c <= 0:
        raise ValueError("Degrees and multiplicities must be positive integers.")
    return int(c)


def _expr(f):
    if isinstance(f, sp.Poly):
        f = f.as_expr()
    if not isinstance(f, sp.Expr):
        f = _rational(f)
    if f.has(sp.Float):
        raise ValueError("Use exact polynomial coefficients.")
    return f


def sections_from_pair(F, G, parameters):
    """Specialize two projective equations; useful for preparing sample controls."""
    return [(t, [_expr(f).subs({z: 1, w: _rational(t)}) for f in (F, G)])
            for t in parameters]


def _multiplication(forms, degree):
    try:
        gb = sp.groebner([_expr(f) for f in forms], x, y, order="grlex", domain=sp.QQ)
    except (sp.PolynomialError, sp.polys.polyerrors.CoercionFailed) as exc:
        raise ValueError("Plane ideals require polynomials in QQ[x,y].") from exc
    if not gb.is_zero_dimensional:
        raise ValueError("Expected a nonempty, zero-dimensional section.")
    leads = [p.LM(order=gb.order).exponents for p in gb.polys]
    width = min(i for i, j in leads if j == 0)
    height = min(j for i, j in leads if i == 0)
    std = [(i, j) for i in range(width) for j in range(height)
           if not any(a <= i and b <= j for a, b in leads)]
    if len(std) != degree:
        raise ValueError(f"Section length {len(std)} should be {degree}.")

    def column(f):
        coeff = sp.Poly(gb.reduce(f)[1], x, y, domain=sp.QQ).as_dict()
        return sp.Matrix([coeff.get(k, 0) for k in std])

    basis = [x**i * y**j for i, j in std]
    return tuple(sp.Matrix.hstack(*(column(v*p) for p in basis)) for v in (x, y))


def _plane(forms, t, cycle, degree, b):
    X, Y = _multiplication(forms, degree)
    # The norm of T-x-c*y has coefficients of degree <= degree in c.
    # Equality for degree+1 values establishes the two-variable identity.
    # Over Qbar the factors T-x_i-c*y_i recover each point and local length.
    for c in range(degree + 1):
        expected = sp.Poly(1, T, domain=sp.QQ)
        for u, v, n in cycle:
            alpha, h = t/v, c*u
            # x^4=alpha, y=u*x^3, (x+c*y)^2=2*h*alpha+(1+h^2*alpha)*x^2.
            factor = T**4 - 4*h*alpha*T**2 - alpha*(1-h*h*alpha)**2
            expected *= sp.Poly(factor, T, domain=sp.QQ)**n
        if (X + c*Y).charpoly(T).all_coeffs() != expected.all_coeffs():
            raise ValueError(f"Wrong support or local lengths in plane t={t}.")
    # Standard basis starts with 1. Compute all remainders through degree b.
    col = {(0, 0): sp.eye(degree)[:, 0]}
    for n in range(1, b+1):
        for i in range(n+1):
            j = n-i
            col[i, j] = X*col[i-1, j] if i else Y*col[0, j-1]
    return t, col


def _kernel(planes, d):
    exps = [tuple(term.count(j) for j in range(4))
            for term in combinations_with_replacement(range(4), d)]
    mons = [z**i*x**j*y**k*w**l for i, j, k, l in exps]
    rows = [sp.Matrix.hstack(*(t**l*columns[j, k] for i, j, k, l in exps))
            for t, columns in planes]
    return [sum(v*m for v, m in zip(vector, mons))
            for vector in sp.Matrix.vstack(*rows).nullspace()]


def reconstruct(a, b, cycle, sections, *, verbose=False):
    """Test this tuple of sections. See module docstring for conventions."""
    a, b = _positive_integer(a), _positive_integer(b)
    if not 2 <= a <= b:
        raise ValueError("Require 2 <= a <= b.")
    cycle = [(_rational(u), _rational(v), _positive_integer(n)) for u, v, n in cycle]
    if any(not u or not v for u, v, n in cycle) or len({p[:2] for p in cycle}) != len(cycle):
        raise ValueError("Require distinct marks with nonzero coordinates.")
    if 4*sum(n for u, v, n in cycle) != a*b:
        raise ValueError("Require 4*sum(n_i) = a*b.")
    samples = sections.items() if hasattr(sections, "items") else sections
    samples = [(_rational(t), forms) for t, forms in samples]
    if (len(samples) < max(b+1,a+b-3) or len({t for t, _ in samples}) != len(samples)
            or any(not t for t, _ in samples)):
        raise ValueError("Require at least max(b+1,a+b-3) distinct nonzero plane parameters.")
    planes = [_plane(forms, t, cycle, a*b, b) for t, forms in samples]
    A = _kernel(planes, a)
    B = A if a == b else _kernel(planes, b)
    if verbose:
        print(f"kernel dimensions {(len(A), len(B))}")

    def central(f):
        return sp.Poly(f.subs({z: 0, w: 0}), x, y, domain=sp.QQ)

    F = next((f for f in A if not central(f).is_zero), None)
    if F is None:
        return None
    f = central(F)
    restricted = [(g, central(g)) for g in B if not central(g).is_zero]
    common = f
    for _, g in restricted:
        common = common.gcd(g)
    if common.total_degree() > 0:
        return None
    # F times degree-(b-a) forms lies in B. Thus the common divisor check
    # tests basepoint-freeness. At each of at most a roots of f, the sum
    # below forbids at most len(restricted)-1 scalar choices.
    for s in range(a*(len(restricted)-1)+1):
        g = sum((s**i*h for i, (_, h) in enumerate(restricted)), sp.Poly(0, x, y))
        if f.gcd(g).total_degree() == 0:
            return F, sum(s**i*h for i, (h, _) in enumerate(restricted))
    raise ArithmeticError("Binary avoidance bound failed.")


def _self_test():
    # STCI-R-0147, markluxton1/STCI research/results/quartic_quintic_ideal_fiber.md
    cycle = [(1, 1, 3), (1, -1, 2)]
    H, J = z**2*y-x**3, y**3-x*w**2
    samples = []
    for lam in (sp.Integer(1), sp.Integer(2)):
        F = lam*z*H - w*J/lam + x**2*y**2 - z**2*w**2
        G = (lam*x**2+y*w)*H + (y**2/lam+z*x)*J
        samples.append(sections_from_pair(F, G, range(1, 9)))
        pair = reconstruct(4, 5, cycle, samples[-1], verbose=True)
        if pair is None:
            raise ArithmeticError("Known CI rejected.")
        gb = sp.groebner([F, G], *coords, order="grlex", domain=sp.QQ)
        if any(gb.reduce(p)[1] != 0 for p in pair):
            raise ArithmeticError("Witness differs from the known ideal.")
        print(f"lambda={lam}: recovered the original ideal")
    switched = samples[0][:-1]+samples[1][-1:]
    if reconstruct(4, 5, cycle, switched, verbose=True) is not None:
        raise ArithmeticError("Unexpected CI for switched sections.")
    print("switched t=8: incompatible")
    try:
        reconstruct(4, 5, [(1, 1, 2), (1, -1, 3)], samples[0])
    except ValueError as exc:
        if "Wrong support or local lengths" not in str(exc):
            raise
        print("switched multiplicities: rejected")
    else:
        raise ArithmeticError("Wrong cycle was accepted.")


if __name__ == "__main__":
    _self_test()
