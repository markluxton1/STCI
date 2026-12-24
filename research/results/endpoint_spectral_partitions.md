---
id: STCI-R-0181
type: result
title: Fixed extreme factors, endpoint Jordan partitions and quadric residual divisibility
scope: "#scope"
statement: "#statement"
proofs:
  - name: "fixed extreme factor through a homogeneous degree cutoff"
    at: "research/arguments/torus/endpoint_spectral_partitions.md#one-fixed-extreme-factor-through-a-degree-threshold"
    using: [STCI-R-0042]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "endpoint Jordan dominance and horizontal contact"
    at: "research/arguments/torus/endpoint_spectral_partitions.md#endpoint-jordan-dominance-and-the-horizontal-constraint"
    using: [STCI-R-0042]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "partition jump and equal-block binary zero test"
    at: "research/arguments/torus/endpoint_spectral_partitions.md#a-quadric-section-jump-on-the-completed-orbit"
    using: [STCI-R-0040]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "local equal-block Gram divisibility"
    at: "research/arguments/torus/endpoint_spectral_partitions.md#local-residual-length-divisibility-for-equal-blocks"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "even-degree control passing radical and quadric tests"
    at: "research/arguments/torus/endpoint_spectral_partitions.md#a-boundary-control-passing-the-radical-and-quadric-tests"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---
# Fixed extreme factors, endpoint Jordan partitions and quadric residual divisibility

## Scope

An actual proper homogeneous singleton CI in characteristic zero over an
algebraically closed field, degrees \(a\le b\), length \(m=ab/4\),
unless an explicitly residual-support control. Keep the fixed orbit
chart with spectral function \(\delta=U/V-1\). E is the actual separated
endpoint fiber; the local Gram computation instead uses the completed
projective CI algebra.

## Statement

At an end normalize by homogeneous mate shears until the extreme of F
does not divide the extreme of G. Let h be the gcd of the two new
extremes, \(d=\deg h<a\), \(D'=a+b-d\), and \(d_C\) the total degree
with multiplicity of its factors through C.
Write \(L(H)=\dim E/HE\), evaluating the weight form H in the incoming
mark chart at z=x=1. Then
\[
 L(h)>dD'/4.
\]
Some irreducible factor P of h through C has
\(4L(P)>(\deg P)dD'/d_C\), and this same P divides every
homogeneous equation of the invariant orbit closure of E through
degree \(\lfloor dD'/d_C\rfloor\). This refers to the separated
fiber closure, not the full primary attachments.

For multiplication by delta let lambda and lambda-star be the generic
and endpoint block partitions. Their first-s partial sums satisfy
\(S_s(\lambda^*)\le S_s(\lambda)\).
If the end is horizontal (Q not a factor of h), let \(s_0\) be
the order of the restriction of h to Q along C. Then
\[
 S_{s_0}(\lambda)\ge S_{s_0}(\lambda^*)\ge L(h)
   >dD'/4\ge3s_0(a+b-3s_0)/4 .
\]
If the contrary weak inequalities hold for every
\(1\le s\le\lfloor(a-1)/3\rfloor\), Q occurs at both ends in every
presentation. The fixed factor P either is Q with
\(\dim E/\delta E>dD'/(2d_C)\), or has
\(\lambda_1^*>3dD'/(4d_C)\).

The Jordan partition of delta must jump somewhere on the completed
orbit; otherwise its invariant monomial basis trivializes the full
embedded algebra, contradicting the invariant-ideal exclusion.
If the generic partition is \((N^r)\), the jump already occurs for
the block count (length modulo delta). The two binary rows obtained
by removing the common order r on the quadric test line and evaluating
at its mark have a common zero. This detects a jump on the open orbit;
at an endpoint a common zero is necessary, not sufficient after saturation.

For equal generic blocks, let \(\ell_x\) be the local residual
intersection length on Q at each actual point of C after removing
the common \(rC\). Then
\[
 r\mid\ell_x,\qquad N\ell_x\equiv0\pmod 2.
\]
In the actual completed projective CI algebra B over the local
parameter DVR, the monomial lattice \(M=\langle u^i y^j:
0\le i<N,0\le j<r\rangle\) has index
\(2\ell(B/M)=N\ell_x\), where u is the local equation of Q, y lifts the equation of C
on Q, and the colength is over the local parameter DVR. This follows from the saturated image
filtration and the anti-triangular perfect Gram pairing.

A proper even-degree family \(n\ge8\) with both horizontal extreme
gcds passes the two radical tests and has set-theoretic intersection
with Q only on C, but fails the required common binary zero test.
It contains an explicit point off C and hence extra curve support.

[Full proofs and control](../arguments/torus/endpoint_spectral_partitions.md).

## Limitations

The fixed-factor and partition comparisons give conditional tests,
not a universal requirement that Q is an extreme factor. The
residual-length divisibility is local on the actual projective CI;
the separated endpoint fibers require their own rescaling conditions.
The even-degree control violates entire support, so does not answer
whether both ends of an actual singleton can be horizontal.

## Review

Source `STCI-quadric-endpoints.md`. Creative comparison identified
fixed-factor persistence and partition dominance as distinct from the
prior horizontal contact budgets. Constructive reconstruction checked
individual-exterior-factor averaging, independent normalization at each
end, the constant embedded quotient criterion, the actual local duality
and rectangular lattice index, and explicit even-degree control.
Literature verified Hellus–Hübl's actual extreme common-factor theorem,
Jordan dominance (Iarrobino–Macias Marques–McDaniel, Lemma 2.43),
and finite Gorenstein duality. Fresh independent correctness reconstructed all five routes, including
strict Bézout and fixed-factor averaging, partition bounds, the rectangular
Gram pairing, and the explicit residual control. Editorial review retained
the distinct scopes of the separated and actual projective algebras.

Final integrated criticism reconstructed the complete proof mechanism and
checked the exact hypotheses, navigation, and absence of an unconditional
realization/exclusion claim. No strategic priority change was warranted.
