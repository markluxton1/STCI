---
id: STCI-R-0182
type: result
title: Constant normal directions, vertical cycle cost and signed residual contact
scope: "#scope"
statement: "#statement"
proofs:
  - name: "balanced and quotient graph degree"
    at: "research/arguments/torus/normal_direction_contact_cost.md#balanced-versus-quotient-graph-degree"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "vertical cost from the saturated primary flag and quadratic extension"
    at: "research/arguments/torus/normal_direction_contact_cost.md#a-constant-section-has-a-minimum-vertical-cost"
    using: [STCI-R-0077, STCI-R-0100]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "signed contact balance"
    at: "research/arguments/torus/normal_direction_contact_cost.md#signed-contact-balance-in-arbitrary-normal-orders"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "actual-pair controls"
    at: "research/arguments/torus/normal_direction_contact_cost.md#actual-pair-controls"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---
# Constant normal directions, vertical cycle cost and signed residual contact

## Scope

Over an algebraically closed field of characteristic zero, an actual proper homogeneous pair of degrees \(a,b\)
whose entire support consists of interior translated rational quartics.
Total cycle length \(m=ab/4\). At one chosen component \(C\), let \(n\)
be its transverse length and \(r,s\) the two generic normal orders.
The constant-section estimate additionally requires \(r=s=1,n>1\).

## Statement

Normalize the chosen mark to \((u,v)=(1,1)\). A primitive balanced
normal-direction graph \([P:Q]\) of degree \(\rho\) has quotient graph
\([tP:sQ]\) in sheared quotient coordinates, of degree
\(\rho+1-\mathbf1_{Q(1,0)=0}-\mathbf1_{P(0,1)=0}\).
For \(r=s=1,n>1\) the exceptional strict-intersection cycle is
\((n-1)[\Gamma]+\sum_x v_x[E_x]\). Its total direction weight is
\(u_E=(n-1)\rho+v\), where \(v=\sum_x v_x\) is actual vertical weight.
For a constant balanced direction, \(\rho=0\),
\[
 v\ge d_T\left\lfloor\frac{n-1}{2}\right\rfloor,
 \qquad d_T=2\text{ (pure)},\quad 3\text{ (mixed)}.
\]
Here pure refers to the two coordinate directions of the specified balanced endpoint frame, and mixed to the others.
This uses the saturated primary flag and the quadratic normal extension
at the constant section, not a Gorenstein hypothesis on that primary
component. In particular, no common singularity along C forces \(n\le2\)
in this constant-direction case.

In arbitrary positive normal orders, put \(A=4(as+br)-14rs\),
\(M=m-rs\), and let \(u_E\) denote the direction degree of the whole
exceptional intersection cycle with weights. Distinct translates have
total exceptional contact six, seven or eight. Let \(n_6\) be the total
contact-six weight and \(n_{\rm opp}\) the weight at the unique opposite mark
(if present). Then
\[
 n_{\rm opp}-n_6=A-7M+u_E,\qquad
 m-n\ge |A-7M+u_E|.
\]
The constant-direction lower bound enters the signed lower estimate for
\(n_{\rm opp}\), not the absolute value.

Actual cubic-mate pairs may have arbitrarily high length at a pure
constant direction and just one unit elsewhere. Integral equal-degree
pairs can have a constant direction and a nonconstant first-row ratio.
A further family of proper pairs of degrees \((b,b)\), \(12\mid b\),
fixes the entire translated cycle while realizing every balanced graph
degree from zero through \(4b-12\).

[Full proofs and explicit controls](../arguments/torus/normal_direction_contact_cost.md).

## Limitations

The estimate neither proves a general bound for higher normal orders
nor forces a singleton exclusion. The controls of high length and zero
direction degree have vanishing first moment. They do not settle
bounds under the nonzero-moment hypothesis. Actual vertical-cycle
weights are not first-row vanishing orders.

## Review

Source `STCI-normal-directions-and-the-moving-resultant.md`.
Creative and constructive comparison separated the balanced/quotient
frame change, actual vertical cost, and signed residual contact from
existing bounds. Literature and canonical comparison retain Jaffe's
no-common-singularity hypothesis and Djaljapayan's singleton degree
constraint; the normal extension and flag calculation use R-0077 and
R-0100. Fresh correctness reconstructed the conormal transition,
quadratic obstruction, torsion comparison through a general cut,
intersection balance, and the explicit controls.

Editorial and final integrated criticism checked frame conventions, the
actual-primary versus full-intersection cuts, signed balance and controls.
The estimate strengthens the contact accounting; no priority change or
new singleton exclusion follows.
