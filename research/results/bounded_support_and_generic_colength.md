---
id: STCI-R-0174
type: result
title: Sharp reduced mark separation and exact finite generic colength tests
scope: "#scope"
statement: "#statement"
proofs:
  - name: "degree 3k reduced support separation"
    at: "research/arguments/torus/top_products_and_generic_colength.md#reduced-support-recovery-in-bounded-degree"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "truncated generic local rank criterion"
    at: "research/arguments/torus/top_products_and_generic_colength.md#exact-finite-local-colength-test"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---
# Sharp reduced mark separation and exact finite generic colength tests

## Scope

Characteristic zero over an algebraically closed field. Interior
translated quartic marks, distinct pairs \((U_i,V_i)\) in the orbit
torus. For the local length test use actual homogeneous forms
of degrees \((a,b)\) over the generic longitudinal slice. Do not
assume generic curvilinearity or invariance.

## Statement

For k distinct translated curves, their reduced homogeneous ideal
in degrees at most \(3k\) determines the reduced mark support on
the torus. For a candidate outside the union, a product of k
separating quadrics or cubics gives a nonvanishing value. This
bound is sharp for k marks on a common smooth quadric, where their
divisor has class \((3k,k)\) up to exchanging the rulings.
This is set-theoretic recovery, not a bound for generators of
the scheme ideal.
[Proof](../arguments/torus/top_products_and_generic_colength.md#reduced-support-recovery-in-bounded-degree).

For actual equations evaluated over \(K=k(r)\) at a proposed
mark \((U_i,V_i)\), shift to that mark. Let \(F_i,G_i\) denote the actual local rows,
whose multiplications below act on \(B_i=K[u,v]/(u,v)^{n_i}\).
Then
\[
 \operatorname{length}\big(K[u,v]_{(u,v)}/(F_i,G_i)\big)\ge n_i
 \quad\Longleftrightarrow\quad
 \operatorname{rank}[M_{F_i}\ M_{G_i}]\le
 \binom{n_i+1}{2}-n_i .
\]
Here use the local quotient of the Laurent coordinate chart
at the mark, and length may be infinite. For distinct marks,
positive prescribed integers, and a proper homogeneous pair,
the ranks together with \(\sum_i n_i=ab/4\) are equivalent to
the prescribed entire weighted cycle: degree exhaustion leaves
no other component. The minors give finite coefficient
conditions after clearing the longitudinal denominators.
For a given entire translated CI the joint multiplication
determinant recovers all full paired marks with their actual
lengths.
[Proof and explicit (4,5) control](../arguments/torus/top_products_and_generic_colength.md#exact-finite-local-colength-test).

## Limitations

The rank conditions alone do not ensure properness or the existence
of an actual pair. The common zero scheme of all separated longitudinal coefficients
only gives the largest constant subscheme. Neither the reduced
support nor its spectral projection determines all local lengths.
The conditional top products in the same argument use the established
conormal and socle mechanism; the hypothetical (4,5) singleton
remains excluded by R-0001.

## Review

Version-0 source `STCI-fourth-products.tex`. The proof uses the
finite local filtration, Nakayama, multiplication matrices and
Bézout/purity. The conditional socle formulas are not a new
carrier exclusion.
Fresh reconstruction checked the generic local filtration and
nilpotence cutoff, the separation bound and its sharpness, the
conormal frame and saturated perfect pairing, and the alternate
quartic–quintic syzygy and local orders (exact symbolic replay
including truncated ranks). Literature, exploratory, constructive,
editorial and critic comparisons retain the stronger earlier
sextic exclusion and distinguish the rank incidence from existence.
