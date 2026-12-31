#!/usr/bin/env python3
"""Exact projective Jacobian checks for ARTIFACT-20260821-018.

Requires SymPy (tested with 1.14):
  python3 -m pip install sympy
  python3 research/investigations/proof-audit/dec31-source-reconciliation/august/vahlen_singular_loci.py

It reuses the exact cubic basis constructed by vahlen_quintic_exact.py.  For
each retained cubic, it computes lexicographic Groebner bases of the four
partial derivatives in all four standard projective charts.  A unit basis is
an empty chart; the displayed linear bases prove that the remaining chart
point is the sole singular point.
"""
import runpy
import sympy as sp

state = runpy.run_path("research/computations/vahlen_quintic_exact.py")
K, monomials = state["K"], state["ms"]
u = sp.symbols("U0:4")
witnesses = [
    ((0, 1, 0, -3), (301, 2536, 1890, -3045)),
    ((1, 2, -1, 1), (383, -988, -1170, 525)),
    ((1, 3, -1, -2), (155, -1504, -1410, 1365)),
]

for point, weights in witnesses:
    coeffs = [sum(sp.Rational(a) * sp.Rational(v[i].numerator, v[i].denominator)
                  for a, v in zip(weights, K)) for i in range(len(monomials))]
    cubic = sp.expand(sum(c * sp.prod(u[j] ** m[j] for j in range(4))
                          for c, m in zip(coeffs, monomials)))
    print("witness", point)
    for chart in range(4):
        variables = [u[i] for i in range(4) if i != chart]
        derivatives = [sp.diff(cubic, v).subs({u[chart]: 1}) for v in u]
        basis = sp.groebner(derivatives, *variables, order="lex", domain=sp.QQ)
        print(" chart", chart, [p.as_expr() for p in basis.polys])
