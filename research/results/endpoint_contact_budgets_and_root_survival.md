---
id: STCI-R-0175
type: result
title: Simultaneous endpoint contact budgets and exact detection of surviving roots
scope: "#scope"
statement: "#statement"
proofs:
  - name: "specific and general contact budgets from common extreme factors"
    at: "research/arguments/torus/orbit_endpoint_budget_refinements.md#what-the-two-budgets-determine-about-a-horizontal-end"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "saturation and exact two-cut detection of generic length"
    at: "research/arguments/torus/orbit_endpoint_root_survival.md#exact-local-saturation-and-cut-difference-tests"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "same extremes different entire translated cycles and full pencil fibers"
    at: "research/arguments/torus/orbit_endpoint_root_survival.md#identical-extreme-systems-and-different-actual-translated-cycles"
    using: [STCI-R-0172]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---
# Simultaneous endpoint contact budgets and exact detection of surviving roots

## Scope

Proper homogeneous complete intersections in characteristic zero over
an algebraically closed field, with entire cycle of translated quartics
at interior marks unless a residual-support control is explicitly
identified. The tangent bound below assumes one support and a
generically curvilinear transverse algebra of length \(m=ab/4>1\).
The two-cut test works without generic curvilinearity.

## Statement

The existing equivariant endpoint identities relate the same generic
vertical multiplicities \(n_P\) of common extreme factors to
\[
 S=\sum n_Pd_P=4ab-a\nu-b\mu,\qquad
 B=\sum n_P\lambda_P=3ab-\mu\nu .
\]
At an end where the spectral quadric is not a common factor, let
\(c_P\) be the contact of P with its spectral line at the selected
mark and \(E=\sum n_Pc_P\). For the singleton in the standard frame
\[
 3E\le\min(S,B,4S-B).
\]
The positive integer constraints can determine E, or disprove a
proposed factor set even when an isolated endpoint inequality passes.
Changing G by a homogeneous multiple of F that lowers its incoming
weight by c adds c copies of the first extreme divisor.

Let K count contact with a *general* local line (not E); for a
generically curvilinear singleton with tangent map degree h
and total weight span W,
\[
 W+(m-1)h\le K_0+K_\infty,\qquad
 4K_i\le B_i+n_{A,i},\qquad 3K_i\le B_i .
\]
Here A is the corresponding incoming outer cubic. With \(s\) the
number of missing outer cubics and \(p_i=3\) or 4 according as A is
present or absent, this gives
\[
 (m-1)h\le(8-s)(m-1)-4(a+b)+14
   -\sum_i\left\lceil
      \frac{(\mu_i-p_i)(\nu_i-p_i)}{p_i}\right\rceil .
\]
If \(h=\lfloor 8-(4(a+b)-14)/(m-1)\rfloor\),
both outer cubics are forced. These inequalities do not establish survival of their other
common candidate. Residual-support examples demonstrate the need
for the entire projective support hypothesis.
[Budgets and controls](../arguments/torus/orbit_endpoint_budget_refinements.md).

At a mark p use the raw curve defined by the two normalized
binary rows over an endpoint. Saturate its ideal by powers of the
endpoint parameter t and then cut by t; the length is the actual generic
length \(n_p\). If \(L_j\) is the local length of the cut
\(\ell=t^j\) by a general affine form through p, vertical
components contribute equally to both cuts, and
\[
 n_p=L_2-L_1,\qquad K_i=2L_1-L_2 .
\]
A horizontal spectral-line cut instead gives \(E_i=2L_1-L_2\).
The first colon is obtained by the determinant of the leading
cofactor rows and first displacements. Thick vertical components
may require iterating before saturation. The saturation or two-cut
test detects exact survival even if common endpoint factors occur.
[Local proof](../arguments/torus/orbit_endpoint_root_survival.md).

Actual entire translated CIs can have identical four extreme
forms (even in every scalar pencil basis in the equal-degree
examples) and different
interior cycles. An unbounded powering version gives identical
raw leading and trailing coefficients through arbitrarily large
fixed depth; not identical full initial ideals. A specified
degree-four flat map from opposite quartic pencils explains
the complete balanced fibers in these examples, without
forcing the other sign into the same fiber.
[Actual examples and scope](../arguments/torus/orbit_endpoint_root_survival.md).

## Limitations

The common-factor theorem of Hellus–Hübl concerns sole support.
The tangent budget is conditional, not a new singleton
exclusion. The cut criterion detects actual generic length for
a given pair, not realization from extremes or proposed marks.
No universal fiber-descent assertion follows.
The [horizontal-end rescaling theorem R-0179](horizontal_end_rescaling.md)
adds strictness of the two-end balance for an actual singleton and an exact
per-end comparison with the residual intersection on the projective quadric.
The moving-jump control fixes saturated endpoint fibers and counts, not necessarily the
full primary attachments, and has extra projective support.

## Review

Version-0 sources `STCI-endpoint-distribution.tex` and
`STCI-endpoint-separation.tex`. Existing simultaneous
equivariant class identities are reused, with new contact and
basis-change comparisons.
Fresh independent correctness reconstructed the horizontal and
generic tangent-line budgets and their integer floor bound, actual
quartic–quintic endpoint orders, both residual budget failures and
the boundary-transfer controls. The same-extreme cycle calculation,
first colon, two-cut formula and local ideals, and four-sheet finite
flat descent were independently verified; exact polynomial, small
local length and weight arithmetic replays supplement the geometric
proofs. Literature, exploratory and constructive review compared
existing mixed-space and saturation proofs, Hellus–Hübl’s singleton
hypotheses, Stacks 02QG and 02M1; editorial review distinguished the
three endpoint length quantities and retained all source controls.
The final critic independently checked the integrated scope, including
contact versus attachment, actual cycle versus raw extreme data,
and finite-fiber descent; the corpus synthesis now records these
interfaces without changing strategic priorities.
