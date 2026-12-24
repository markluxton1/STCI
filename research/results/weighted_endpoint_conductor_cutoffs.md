---
id: STCI-R-0180
type: result
title: Whole-arrangement weighted endpoint cutoffs, regular-end duality and total contact
scope: "#scope"
statement: "#statement"
proofs:
  - name: "whole-arrangement weighted conductor cutoff"
    at: "research/arguments/torus/weighted_endpoint_conductor_cutoffs.md#whole-arrangement-conductor-cutoff"
    using: [STCI-R-0040, STCI-R-0084]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "mark multiplicity and stable log-zero bounds"
    at: "research/arguments/torus/weighted_endpoint_conductor_cutoffs.md#multiplicity-and-stable-log-zero-cutoffs"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "weighted plane interpolation and regular initial pair"
    at: "research/arguments/torus/weighted_endpoint_conductor_cutoffs.md#computing-the-cutoff-by-weighted-plane-relations"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "exact local conductor and branchwise splitting symmetry"
    at: "research/arguments/torus/weighted_endpoint_conductor_cutoffs.md#exact-conductor-and-splitting-symmetry-at-regular-ends"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "total-contact on a fixed endpoint linear series"
    at: "research/arguments/torus/weighted_endpoint_curve_contact.md#total-contact-on-a-fixed-endpoint-curve"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "cusp missing-coefficient obstruction at every torus point"
    at: "research/arguments/torus/weighted_endpoint_curve_contact.md#a-cusp-with-missing-first-two-coefficients-at-every-torus-point"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "two irreducible extremes numerical test"
    at: "research/arguments/torus/weighted_endpoint_conductor_cutoffs.md#a-uniform-numerical-pure-power-test-for-two-irreducible-extremes"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "quartic-quintic multiplicity reconstruction"
    at: "research/arguments/torus/weighted_endpoint_curve_contact.md#recovering-the-quarticquintic-multiplicities-without-their-values-as-input"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---
# Whole-arrangement weighted endpoint cutoffs, regular-end duality and total contact

## Scope

Actual proper homogeneous CIs in characteristic zero over an algebraically
closed field with entire cycle supported on translated quartics at interior
marks. Total length \(m=ab/4=\sum_p n_p\). Use the full separated finite flat
orbit family \(\mathcal B=\bigoplus_p\mathcal B_p\), not the reduced cycle or
the raw primary endpoint attachments.

## Statement

Let \(\omega_0,\omega_\infty\) be the least weights at which monomials
of weights \((3,4)\), in the respective physical endpoint charts, span
the **whole** saturated fiber algebra (all marked components together).
Set \(D=\omega_0+\omega_\infty-4(a+b)+14\). Then
\[
 \mathcal B\hookrightarrow\mathcal B^\vee(D),\qquad
 0\le\beta_i\le D\quad(\mathcal B=\bigoplus\mathcal O(\beta_i)).
\]
A singleton requires \(D\ge1\); \(D=0\) forces the constant embedded
family, and for an actual entire arrangement this implies first moment zero.

For a repeated generic curvilinear mark with tangent map of degree
\(\delta_p\) in the fixed quotient frame,
\[
 (n_p-1)\delta_p\le D.
\]
A primary coefficient ideal \(K'_p\) formed by weights separated
from every other occurring weight in their own row by a positive integer g
satisfies \(n_p\le\ell(R_p/(K'_p)^{1+\lfloor D/g\rfloor})\).
If those coefficients span both cotangent directions at every actual
mark, the bound improves to \(n_p\le1+\lfloor D/g\rfloor\).
The existing stable log-zero count therefore has lower bound
\(\lceil m/(1+\lfloor D/g\rfloor)\rceil-1\), counting ordinary and
exceptional zeros with multiplicity. A reduced joint coefficient ideal
suffices with \(g=1\).

In the weighted ring \(S=k[X,Y,W]\), with weights (1,3,4) and negative weight spaces zero,
two coprime plane relations H,J of weights alpha,gamma
vanishing on the actual separated fiber in the weight-one chart give
\(\omega_\epsilon\le\alpha+\gamma-7\). When the actual completed local
generators have coprime weighted initials (achievable if one original
lowest form is irreducible), equality holds and
\(\alpha\gamma=12m\). The local conductor of the completed separated algebra B is exactly
\(t_\epsilon^{\omega_\epsilon}B\), with lattice defect
\(m\omega_\epsilon/2\). At two such ends,
\[
 D=\alpha_0+\gamma_0+\alpha_\infty+\gamma_\infty-4(a+b),\qquad
 \mathcal B_p\simeq\mathcal B_p^\vee(D).
\]
Odd D requires every mark length even; a simple mark forces D=0.

If the two irreducible extremes of one degree-a form have weights
\(\alpha_0,\alpha_\infty\), then
\(D\le12m(1/\alpha_0+1/\alpha_\infty)-4b\). Under the reciprocal
bound \(1/\alpha_0+1/\alpha_\infty\le1/12\), an actual mark
where the two curves meet transversely leaves at least \(4b-1\)
units of multiplicity elsewhere. This excludes a pure power when all
candidates are transverse.

For the fixed irreducible lowest curve H of weight alpha and
\(\gamma=12m/\alpha\ge\alpha\), the second weighted plane section
varies in dimension \(m+1-g_H\), with \(g_H=\dim S_{\alpha-8}\).
At smooth torus points outside the finite ramification locus of
this fixed linear series, \(m-n_p\ge g_H\).
If the lowest curve is the cusp \(H=Y^4-W^3\), its section has the
first two positive exponents missing. The resulting inverse-root
moments force at least three distinct spectral marks, even though
higher terms and the mate degree were not specified.

The actual quartic–quintic control has two regular ends with weights
3,20 and D=10, attained on each occupied marked splitting; primitive normal rows have degrees 5 and 10 in the
original parameter. The two candidate marks then have maximal lengths
3 and 2, whose sum forces those precise multiplicities.

[Weighted conductor arguments](../arguments/torus/weighted_endpoint_conductor_cutoffs.md) and [fixed-curve contact and explicit example](../arguments/torus/weighted_endpoint_curve_contact.md).

## Limitations

The cutoff is on the actual whole separated algebra. It does not
construct a homogeneous pair for a proposed quotient. The numerical pure
power test requires the two irreducible lowest forms and the transversality
specified; the Wronskian excludes only ordinary points of a fixed curve
and series, not a moving curve/mark incidence. The cusp conclusion is
a forced-initial-curve condition, not a universal arrangement constraint.
The quartic–quintic example is not a singleton.

## Review

Source `STCI-pure-powers-and-endpoint-contact.md`. Creative comparison
separated the paired Chow form and previously established conductor and
stable zero count from their weighted endpoint applications. Constructive
reconstruction developed the weighted initial CI calculation, whole
arrangement simultaneous basis and regular conductor equality in the
actual physical parameters. Literature verified finite duality, projective
plane Koszul evaluation and character projection, Laksov's fixed-series
Wronskian criterion and the relevant invariant-ideal results. Fresh independent correctness reconstructed both the weighted plane
calculation and the actual conductor equality, mark-length bounds,
fixed-series Wronskian, cusp moments and quartic–quintic normal rows.
Editorial review clarified the stable zero locator, the trace owner,
and the actual maximal degree in each occupied mark of the control.

Final integrated criticism reconstructed the complete proof mechanism and
checked the exact hypotheses, navigation, and absence of an unconditional
realization/exclusion claim. No strategic priority change was warranted.
