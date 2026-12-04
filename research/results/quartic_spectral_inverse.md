---
id: STCI-R-0090
type: result
title: Inverting the spectral map for translated quartic intersections
scope: "#scope"
statement: "#statement"
proofs:
  - name: invariant coefficient elimination, normalization and paired recovery
    at: "research/arguments/torus/invariant_quartic_spectral_image.md#the-conductor-equations-in-spectral-coefficients"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: the actual cycle image with at least three distinct marks
    at: "research/arguments/torus/invariant_quartic_spectral_image.md#scope-and-exact-inverse"
    using: [STCI-R-0087]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---
# Inverting the spectral map for translated quartic intersections

## Scope

Over an algebraically closed field of characteristic zero fix a proper
homogeneous pair of degrees \((4,b)\), \(b\ge6\), whose entire cycle is a
sum of interior translates. The theorem describes the image of invariant
ideals in all profiles and of arbitrary ideals with at least three
distinct spectral marks. Ambient coordinates are fixed.

## Statement

Write the homogeneous binary Chow projection in its monic frame
as \(A^b+c_1 A^{b-1}B+\cdots+c_b B^b\), with \(c_b\ne0\).
Within the specified scope it is realized precisely when \(c_1=0\)
and the following two polynomials have a common root.
\[
   D(\lambda)=\sum_{j=2}^b c_j\lambda^{j-2},\qquad
   E(\lambda)=\sum_{j=5}^b (j-4)c_j\lambda^{j-5}.
\]
For each such root the paired Chow factors in one orientation are
\([\rho(1-\lambda q):q:1]\), where \(q\) runs over the spectral
marks with their weights and \(\rho\ne0\) is common to all. The other
orientation is obtained by simultaneous ambient coordinate reversal.
The common-root incidence normalizes the reduced spectral image
on this coefficient open. Generically it recovers a unique \(\lambda\).

## Proof

The [relative conductor](../investigations/dec01-cuspidal-family/relative-conductor-realization-audit.md#2-one-conductor-algebra-over-the-whole-parameter-line)
gives the exact fixed-carrier mate conditions. The
[inverse construction](../arguments/torus/invariant_quartic_spectral_image.md)
eliminates the carrier, lifts each solution to homogeneous equations
and proves generic uniqueness. The [proper invariant limit](quartic_three_support_vanishing.md#statement)
extends the cycle-image statement to all pairs with at least three marks.

## Limitations

Embedded schemes above a weighted cycle can vary. Two-mark noninvariant
sources can fall outside the invariant image.

## Review

Independent reviewers reconstructed the elimination, including the
coalesced carrier at \(\lambda=0\), lifting and degree exhaustion at
repeated roots, and the length-one fiber proving generic uniqueness.
The proper invariant limit retains the full cycle in the stated
three-support range. The relative conductor and eigenform descriptions
retain the review scopes at their owners.
