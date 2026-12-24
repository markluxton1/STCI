---
id: STCI-R-0194
type: result
title: Complete Laurent determinant gluing and simple-label residual separators
scope: "#scope"
statement: "#statement"
proofs:
  - name: "complete Laurent threshold moment criterion"
    at: "research/arguments/torus/endpoint_determinant_triples.md#all-pole-orders-and-the-simple-label-residual-attachment"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "weighted simple-label residual separator"
    at: "research/arguments/torus/endpoint_determinant_triples.md#simple-label-attachment-and-weighted-separators"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---
# Complete Laurent determinant gluing and simple-label residual separators

## Scope

An actual proper homogeneous CI over an algebraically closed
field of characteristic zero, of degrees
\(a\le b\) with entire translated-quartic cycle. Use its fixed
two-end determinant frames, \(d=a+b-4\), \(q_i=u_i/v_i\), and
opposite \((u_i^-,v_i^-)\) as in the
[determinant-triple account](../arguments/torus/endpoint_determinant_triples.md#1-one-common-normalization).

## Statement

The full Laurent pole test at degree \(j\) has plus pole threshold
\(h\) and opposite threshold
\[
 l=4(d-j)+2-h,\qquad c'_i=c_i v_i^{d-j}q_i^{l-1}.
\]
The two moment tests are precisely
\[
 \sum_i c_i u_i^p v_i^r=0\ (3p+4r<h),\qquad
 \sum_i c'_i(u_i^-)^p(v_i^-)^r=0\ (3p+4r<l),
\quad p,r\ge0.
\]
Their direct sum over Laurent powers recovers the whole space of
degree-\(j\) adjoints annihilated by the ideal of the reduced union.
For a specified pair at degree \(d-1\), the only possible thresholds
are \((h,l)=(4,2),(3,3),(2,4)\), yielding exactly the three
cubic-pencil adjacent-quotient tests.

For a simple label \(i\), at either end let \(k_i^\pm\) be the
order of the restricted branch determinant, \(\sigma_i^\pm\)
the least weighted degree (weights \(3,4\)) of a polynomial
separating it from all other labels, and \(\rho_i^\pm\) the
analogous degree separating it from only repeated labels.
If \(b_i^\pm\) is its intersection length with the residual
to the whole reduction, then
\[
 k_i^\pm=\sigma_i^\pm+b_i^\pm,\quad b_i^\pm\ge\rho_i^\pm,
 \quad k_i^++k_i^-=4(a+b)-14.
\]
Consequently the sum of the four separator degrees cannot exceed
\(4(a+b)-14\). In the reduced case the two complete separator
degrees sum to exactly \(4(a+b)-14\).

[Laurent gluing](../arguments/torus/endpoint_determinant_triples.md#all-pole-orders-and-the-simple-label-residual-attachment)
and [residual separator](../arguments/torus/endpoint_determinant_triples.md#simple-label-attachment-and-weighted-separators).

## Limitations

The pairwise completeness does not cover larger subsets with
higher Laurent cancellation. The separator test requires a
simple label, and is vacuous for entirely repeated cycles. It
does not recover the embedded CI ideal from the Chow cycle.

## Review

Source: STCI-gluing-the-branch-determinants.md. Creative intake
retained the general Laurent thresholds, completeness for two
labels and the new simple-label attachment identity; earlier
moment, triple and fixed-factor tests remain their proof owner.
Constructive and fresh independent correctness reconstruction
checked the exact two-chart transitions, completeness from
the pole budgets, and the two opposite inequalities for the
simple-label equality via actual regular socle division and a
minimal separator. Independent literature review verified
Rosenlicht residues on the normalization and their finite-duality
inclusion into the reduced union, followed by the separate
closed-immersion identification in the actual CI. Editorial
review keeps the elementary moment tests in their existing owner.
The final integrated critic independently reconstructed the active torsion, exact Fitting presentation, low-degree recovery, Laurent descent and simple-separator valuation; distinguished the evaluated balanced condition from a global differential; and checked the related current owners.
