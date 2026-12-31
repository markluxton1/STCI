---
id: STCI-R-0177
type: result
title: Joint coefficient-ideal upper bound on positive summands and conditional powering
scope: "#scope"
statement: "#statement"
proofs:
  - name: "exact threshold by binary coefficient syzygies"
    at: "research/arguments/torus/orbit_positive_summand_bound.md#certified-positive-degree-threshold"
    using: [STCI-R-0072]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "same-slice reduction and plane multiplicity bound on ranks"
    at: "research/arguments/torus/orbit_positive_summand_bound.md#rank-and-multiplicity-bounds"
    using: [STCI-R-0072]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "endpoint socle comparison and moving tangent degree"
    at: "research/arguments/torus/orbit_positive_summand_bound.md#projective-socle-bound-on-the-top-splitting-degree"
    using: [STCI-R-0072]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "conditional same-support powering with fixed coefficient colength"
    at: "research/arguments/torus/orbit_positive_summand_bound.md#conditional-powering-and-shear-bounded-fixed-colength"
    using: [STCI-R-0042, STCI-R-0072]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---
# Joint coefficient-ideal upper bound on positive summands and conditional powering

## Scope

An actual proper homogeneous pair over an algebraically closed field of
characteristic zero with sole reduced support the fixed rational quartic,
degrees a,b and length \(m=ab/4\). Use the same fixed orbit chart and entire
finite horizontal modification as [R-0072](torus_quotient_movement_bounds.md).
These are conditional necessities, not realization of abstract finite algebras.

## Statement

Let \(J\) be the primary ideal of all transverse coefficients of both
stripped rows in the regular local plane at the mark. Write
\(d=\ell(R/J)\), \(v=\operatorname{ord}J\), \(e=e_R(J)\), and
\(B=\bigoplus\mathcal O(\beta_i)\). Let P count positive summands, H
be the largest degree (not the total splitting degree), and
\(1\le\gamma\le\min_{\beta_i>0}\beta_i\), \(q=\lfloor H/\gamma\rfloor\).
The exact coefficient quotient gives \(d=m-P\).
For \(P>0\),
\[
 P\le m-\max\left\{\binom{v+1}{2},
       \left\lceil\frac{(v+1)m}{2(vq+1)}\right\rceil\right\}.
\]
This follows from \(L=JA_\eta\) in the generic slice CI algebra,
\(L^{q+1}=0\), the two outer lengths bounded by d, and each intermediate
length at most e via a reduction using a member of the same actual slice.
The plane multiplicity formulas yield \(e\le 2vd/(v+1)\).
At every level \(i\ge1\), the rank of the summands of degree at least
\(i\gamma\) is at least \(\max(0,m-d-(i-1)e)\).

The exact smallest positive degree is the first degree of a nonzero
binary syzygy in \((J/\mathfrak nJ)^\vee\) annihilating both reduced
parameter rows. If all consecutive occurring weights in each row have
gap at least gamma, gamma is a valid lower threshold.
The actual full vertical fiber lengths give
\(H=s_0+s_\infty-D\), with D the sum of the stripped widths.
If rho is the generic transverse Loewy length, the projective socle
comparison gives
\[
 H\le8(\rho-1)+14-4(a+b).
\]
In the maximal-moving case \(P=m-1\), equivalently generically
curvilinear with nonconstant tangent, the minimum positive degree is
the tangent-map degree delta and \((m-1)\delta\le H\).
In particular \(\delta\le\lfloor8-(4(a+b)-14)/(m-1)\rfloor\le7\).

If a singleton pair exists, for sufficiently large common multiples N
of a,b the pair
\((F^{N/a},G^{N/b}+x_0^{N-a}F)\) has sole support and degrees N,N,
with fixed coefficient colength \(h=\ell(R/J_F)\), where \(J_F\)
uses coefficients of F alone. Thus \(P_N=N^2/4-h\). Choosing an
order-one F if available preserves generic curvilinearity, in which
case h=d for the original pair.

[Proofs and standard algebra inputs](../arguments/torus/orbit_positive_summand_bound.md).

## Limitations

The bound uses the actual positive threshold and top degree. The [recovered strict sign comparison](../arguments/torus/orbit_positive_summand_bound.md#the-provisional-sign-comparison) proposes \(2c<m\) for common opposite-parameter quotient length \(c\) in the generically curvilinear case. It remains provisional and no accepted conclusion here uses it. R-0072 supplies a different bound. The powering family is strictly conditional on existence;
it is not existence evidence. A uniform upper bound \(P\le c m\) with
fixed \(c<1\) for all actual pairs would imply nonexistence, not simply
a refinement of these estimates. Degree-minimal pairs are a different question.

## Review

Source `STCI-endpoint-upper-bound.tex`. Independent mathematical verification
reconstructed the joint syzygy test, generic same-slice reduction, Gorenstein
annihilator and power layers, socle comparison in the actual projective
endpoint charts, and conditional powering. Literature checked the
fiber-cone reduction criterion, Hoskin–Deligne and multiplicity formulas
(Huneke–Smirnov–Validashti, Thms. 4.1–4.3), and finite duality.
Exploration, constructive reconstruction and editorial review separated
the exact threshold and rank estimates from the unresolved sign comparison,
and recovered the powering conclusion from the established positive
movement instead. See the proof homes for the actual arguments.

The final integrated critic reconstructed the fixed curvilinear subscheme
comparison in the powering proof, including the all-general-fibers argument
and coefficient-ideal equality. No strict sign assertion is used.
