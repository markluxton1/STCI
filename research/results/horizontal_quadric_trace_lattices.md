---
id: STCI-R-0192
type: result
title: Linked horizontal quadric trace and paired endpoint ideal lattices
scope: "#scope"
statement: "#statement"
proofs:
  - name: "excess homology and finite residual"
    at: "research/arguments/torus/horizontal_quadric_trace_lattices.md#excess-homology-and-the-finite-residual-on-the-quadric"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "actual linked u-linear endpoint lattices"
    at: "research/arguments/torus/horizontal_quadric_trace_lattices.md#the-linked-quadric-trace-and-its-endpoint-lattices"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "interpolation pencil and kernel comparison"
    at: "research/arguments/torus/horizontal_quadric_trace_lattices.md#recover-the-trace-from-the-original-interpolation-pencil"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "actual coefficient intervals and normal jet rank"
    at: "research/arguments/torus/horizontal_quadric_trace_lattices.md#actual-coefficient-intervals-and-normal-jet-ranks"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "homogeneous noncurvilinear diagnostic with extra support"
    at: "research/arguments/torus/horizontal_quadric_trace_lattices.md#a-homogeneous-noncurvilinear-diagnostic-with-two-horizontal-ends"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---
# Linked horizontal quadric trace and paired endpoint ideal lattices

## Scope

An actual proper homogeneous singleton complete intersection of ordered
degrees \(a\le b\), characteristic zero, with entire support the fixed
rational quartic. Both restrictions to \(Q=(xy=zw)\) are nonzero.
Both extreme gcds are horizontal relative to that quadric (neither
contains \(Q\)). Use the normalized binary rows of widths \(d,e\),
\(D=d+e\), their full horizontal closure \(X\), and the two contracted
endpoint primary unions \(W\) in the separated product. The example
with additional boundary support is explicitly outside the full
singleton hypothesis.

## Statement

Set \(\delta=q-1\) and \(u=\eta-1\). The restrictions of the two
normalized rows to \(S=(\delta=0)\) have common divisor \(u^c\), and
after cancellation their intersection \(\mathcal R\) is finite. The
Koszul excess homology is
\(\operatorname{Tor}_1(\mathcal O_Y,\mathcal O_S)
=\mathcal O_{(u^c)}(-D)\), where \(Y\) is their raw complete
intersection in the separated product. Its finite residual sequence is
\[
 0\to\mathcal O_{\mathcal R}\xrightarrow{u^c}
 \mathcal O_{Y\cap S}\to\mathcal O_{(u^c)}\to0 .
\]
Let \(B=\pi_*\mathcal O_X\), \(N\) be multiplication by \(\delta\),
\(K=\ker N\), and \(\mathcal T\) the parameter torsion of
\(\operatorname{coker}N\), of length \(\tau\).
The saturated torsion-free quotient, as algebra, is
\(\mathcal O_{\mathbf P^1}[u]/u^c\).
One has \(\operatorname{rank}K=c,\ \deg K=\tau\).
Actual linkage and base change give an \(u\)-linear injection
\[
 \Theta:K^\vee(-D)\hookrightarrow\mathcal O[u]/(u^c)
\]
whose image is an ideal, with cokernel supported on the two ends and
identified with \(\pi_*\mathcal O_{W\cap V(\delta,u^c)}\).
The same diagram yields
\[
 0\to \pi_*\mathcal O_{\mathcal R}/\mathcal T^\dagger(-D)
 \to \pi_*\mathcal O_{W\cap S}
 \to \operatorname{coker}\Theta\to0,\qquad
 \mathcal T^\dagger=\mathcal E xt^1(\mathcal T,\mathcal O).
\]
This recovers the actual two \(u\)-linear lattices and residual extension
beyond the previously proved scalar length equality. The determinant
degree of the lattice modification is \(cD+\tau\); the scalar total
trace length is \(cD+\ell(\mathcal R)\).

The full original interpolation pencil recovers the algebra and
\[
 (E_{D-2+h}/\delta^j E_{D-2+h})^\vee
 \simeq H^0(\ker N^j(-h)),\qquad h\ge0 .
\]
If \(B=\bigoplus\mathcal O(\beta_i)\),
\(K=\bigoplus\mathcal O(\kappa_i)\), and \(\beta_*=\max\beta_i\), at
least \(c\) of the \(\beta_i\) are zero,
\(\kappa_i\ge-D,\ \max\kappa_i=\beta_*\), and
\(\ell(\mathcal R_*)\ge\tau\ge\max(0,\beta_*-(c-1)D)\)
for the residual part at \(u=0\).

For a single fixed homogeneous weight space of degree \(a\), weight
\(\ell\), put
\[
 n_-=\max(0,\lceil(\ell-a)/3\rceil),\quad
 n_+=\min(a,\lfloor\ell/3\rfloor),\quad
 w_n=\min(n,a-n,\ell-3n,a+3n-\ell).
\]
Its evaluation on the \(J\)th quadric-normal jet has exact rank
\(\sum_{n=n_-}^{n_+}\min(J,w_n+1)\).
On \(q=1\) the coefficient support is \([n_-,n_+]\), so a surviving
weight after division by \(u^c\) requires \(c\le n_+-n_-\) and has
support \([n_-,n_+-c]\). At either end the necessary comparison uses
the *maximum* of the two extreme weight widths, since only one
restricted row need survive. This is a test of the actual whole
weight spaces, not a bound on the joined two-row elimination rank.

[Proofs and noncurvilinear homogeneous diagnostic](../arguments/torus/horizontal_quadric_trace_lattices.md).

## Limitations

The Jordan and scalar contact bounds belong to existing owners.
A proper homogeneous diagnostic with both horizontal ends, no finite
residual on the quadric, and a constant noncurvilinear rank-\(c^2\)
algebra has two extra boundary lines, so it fails the indispensable
degree exhaustion \(c^2=ab/4\). The module and jet tests do not prove
that an actual singleton must have a vertical extreme. The lattice
quotients use both full endpoint primary unions, not just the
splitting degrees or separate saturated limit fibers.

## Review

Corrected source `STCI-orbit-quartics-section9-continuation-2026-12-20.md`.
Independent creative intake identified the joint trace lattice as the
distinct content beyond the existing scalar and Jordan bounds.
Constructive reconstruction and fresh independent correctness
verified the restricted Koszul complex, actual linkage and finite
duality, the torsion decomposition, the ideal image of Θ and its
quotient by the two endpoint primary unions, pencil comparison and
the normal jet ranks. The homogeneous diagnostic was checked on
the torus and at the extremes, including exact extra boundary support.
Primary literature review verified local linkage hypotheses and finite
duality without assuming Gorenstein for the horizontal closure. Editorial
review kept the shared evaluation resolution and monomial intervals
in their existing owners. The final integrated critic independently checked the
actual ideal image and quotient, normal ranks, and exact extra boundary
support, and clarified that the residual rank-jump interpretation is
only automatic over the punctured parameter line.
Full degree exhaustion remains indispensable; no priority change follows.
