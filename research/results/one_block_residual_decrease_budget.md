---
id: STCI-R-0166
type: result
title: Common first-normal row budget for one-block quadric residual decreases
scope: "#scope"
statement: "#statement"
proofs:
  - name: saturated rank-one flag and finite auxiliary quotient
    at: "#proof"
    using: [STCI-R-0100]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---

# One-block quadric residual decrease budget

## Scope

Actual characteristic-zero proper homogeneous CI supported solely on the
fixed rational quartic, of multiplicity \(m=ab/4\ge2\), with multiplication
by its quadric equation \(\kappa\) having one generic Jordan block.
Write \(W_i\) for the finite colon residuals, \(Z_i\) for their pointwise
loss divisors, \(\Theta\) for the first saturated symbol zero divisor
of \(\kappa\), \(D_i\) for the saturated multiplication defects,
\(\delta_i=D_i-D_{i-1}\), and \(B\) for the common first normal-row zero
divisor on the reduced quartic.

## Statement

\[
 Z_i=\Theta+\delta_i=Z_{m-i},\qquad
 [W_0]=(m-1)\Theta+D_{m-1},\qquad W_{m-1}=\varnothing .
\]
At any point let \(b_p=B(p)\), \(\epsilon_i=\delta_i(p)\) and
\(d_i=D_i(p)\). Then
\[
 \epsilon_i+\epsilon_{i+1}\le b_p,\quad
 b_p\le d_{m-1}\le(\lfloor m/2\rfloor-1)b_p.
\]
If \(r\) is the first index of positive defect, every window of \(r\)
successive extra losses has sum at most \(b_p\), and
\(d_{m-1}\le(\lfloor m/r\rfloor-1)b_p\).
In particular for \(w=\ell_pW_0\), \(e=\ell_p(W_0\cap C)\)
a lift must admit an integer \(0\le\theta\le e\) such that
\[
 e-\theta\le w-(m-1)\theta\le(\lfloor m/2\rfloor-1)(e-\theta).
\]
If \(\Theta(p)=0\) and \(W_0\) is nonempty there, the local
equation \(s\) of \(C\) on \(Q\) also satisfies
\(s^{\lfloor m/r\rfloor-1}=0\) in \(\mathcal O_{W_0,p}\).

## Proof

The [individual loss identity](../arguments/normal-geometry/one_block_quadric_decrease_budgets.md#2-the-common-contribution)
uses the saturated flag and its perfect complementary pairings.
The [window bound and scheme test](../arguments/normal-geometry/one_block_quadric_decrease_budgets.md#3-why-consecutive-extra-losses-compete)
remove the first symbol contribution by an auxiliary normal coordinate,
then bound the length of a window by the kernel of multiplication by
a second normal coordinate. At an untangent point the actual local
equation on the quadric shifts the residual ideals by at least \(r\),
yielding the stronger nilpotence test.

## Review

Independent reconstruction checked the saturated flag, local window
bounds, normal-row quotient and actual powered two-mark comparison.
The scheme-level shift and exponent, developed in exploration and
constructive review, were independently reconstructed; the linked
exact Artin algebra control passes the length screen but fails the
scheme condition.

## Limitations

One generic block is essential. Neither the sharp local model nor the
powered quartic–quintic control is a global singleton. Passing the
length and scheme tests is not sufficient for simultaneous lifting.
