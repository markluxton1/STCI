---
id: STCI-R-0179
type: result
title: Strict two-end contact excess and local quadric rescaling identity
scope: "#scope"
statement: "#statement"
proofs:
  - name: "strict contact excess from invariant ideal exclusion"
    at: "research/arguments/torus/horizontal_end_rescaling.md#strict-contact-excess-at-two-horizontal-ends"
    using: [STCI-R-0040, STCI-R-0042, STCI-R-0175]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "local rescaling via kernel and quotient lattice indices"
    at: "research/arguments/torus/horizontal_end_rescaling.md#exact-rescaling-of-one-horizontal-end"
    using: [STCI-R-0042]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "moving interior jumps with fixed saturated endpoint fibers"
    at: "research/arguments/torus/horizontal_end_rescaling.md#fixed-endpoint-fibers-and-moving-interior-jumps-with-residual-support"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---
# Strict two-end contact excess and local quadric rescaling identity

## Scope

Actual proper homogeneous pairs in characteristic zero over an algebraically
closed field with entire support the fixed rational quartic, unless a
residual-support control is indicated. An end is horizontal *relative to
the quadric test* if the spectral test line \(U=V\) is not a component
of the incoming gcd. Use the [R-0175](endpoint_contact_budgets_and_root_survival.md)
contact quantities for the full vertical cycles, not just the fibers of
the separated family. No generic curvilinearity or smooth carrier is required.

## Statement

Let W be the sum of the actual stripped binary widths, \(r\) the largest
common order of the two rows on the quadric test line at the mark, J the
interior residual intersection length after removing that common power,
\(j_i\) the raw residual length at each end. For two horizontal ends,
the existing balance is \(E_0+E_\infty=rW+J+j_0+j_\infty\).
An actual singleton with both horizontal ends necessarily satisfies
\[
 E_0+E_\infty>W .
\]
Equality would force a constant whole embedded quotient, excluded in
characteristic zero, even when its tangent direction is allowed to be constant.

At a horizontal end let \(\ell_i\) be the local residual intersection
length on the projective quadric Q after dividing both restrictions
by the common \(rC\). With incoming weights \(\mu_i,\nu_i\),
\[
 \boxed{E_i=j_i-\ell_i+ab+3r^2-r(\mu_i+\nu_i).}
\]
Here E is the multiplicity-weighted vertical contact and both residual
lengths are intersection lengths, not saturated fiber colengths.
The identity follows by comparing the actual local algebra M to its
separated algebra B, with raw algebra A before quotienting out parameter
torsion, and the determinant–annihilator descriptions of their kernels.
For two horizontal ends, summing agrees with the classical residual
intersection number on Q:
\[
 \ell_0+\ell_\infty+J=2ab+6r^2-4r(a+b).
\]

An explicit complementary residual-support control has cubics
\(A=z^2y-x^3, D=zy^2-x^2w, N=A+D\) and
\[
 F=(z^k+\lambda z^{k-1}x+w^k)N+zD^\ell,\quad G=N^n,
 \qquad k=3\ell-2,\ \ell\ge2,\ n\ge\ell+1.
\]
Its interior generic length is \(m=\ell n\), with
\(E_0=(6\ell-3)n\), \(E_\infty=(9\ell-2)n\).
As lambda varies on a nonempty open, the two extreme pairs, the two
saturated endpoint fiber ideals, and both contact counts are fixed.
The \(4k\) simple roots of \(1+\lambda t+t^{4k}\) move; their
residual lengths are \(n-1\). The three roots of \(1+t^3\) each
have residual length \(m-1\).

[Proofs](../arguments/torus/horizontal_end_rescaling.md).

## Limitations

The strict inequality and local index comparison do not rule out
two horizontal ends. The moving-jump control has extra projective
lines, and its open-orbit length is not the required entire-cycle
length. It fixes saturated endpoint fiber ideals, with no claim of fixing full
completed attachments or all higher jets. The [endpoint spectral partition theorem](endpoint_spectral_partitions.md) complements this comparison with a necessary spectral-section jump for every actual singleton and local divisibility for equal-block projective residual cuts. The simultaneous bounds and the
two-cut measurement in R-0175 retain their original scope.

## Review

Source `STCI-horizontal-ends.md`, §§4–7. Creative and constructive
comparison retained only the incremental strictness, local rescaling,
and fixed-fiber moving-jump control; the earlier contact and tangent
budgets remain in R-0175. Independent literature and correctness
reconstructed the raw/finite algebra comparison, regular sequence
determinant–annihilator application (Simon–Strooker, Prop. 1.2, with no
dimension-zero restriction), signed lattice indices and reverse frame,
and the global quadric product check. Fresh correctness independently
checked the constant-quotient contradiction and explicit control.

Editorial review retained the punctured residual jump diagnostic and the
extreme radical equalities and clarified the fixed-fiber scope. The final
integrated critic reconstructed the strictness, signed index comparison and
control, with no new strategic priority or assertion about full attachments.
