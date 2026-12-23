---
id: STCI-R-0160
type: result
title: The middle determinant section generates the singleton two-cut discrepancy
scope: "#scope"
statement: "#statement"
proofs:
  - name: relative perfect pairing and common-cut congruence
    at: "#proof"
    using: [STCI-R-0155]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---

# The middle determinant section generates the singleton two-cut discrepancy

## Scope

A proper homogeneous CI with sole reduced support the fixed quartic, in characteristic zero. Let \(A=S/(F_a,G_b)\), \(B=k[z,w]\), \(D=\operatorname{Ann}_A I_C A\), \(d=a+b-4\), \(J=(w^r,z^s)\) for \(r,s\ge1\). Denote by \(R_1\) the middle member of the degree-\((d+1)\) determinant triple with affine frame \(\Delta(1,x,x^2)\) on \(z=1\).

## Statement

\[
 (D\cap JA)/JD=k[z^{s-1}w^{r-1}R_1]
\]
where the right denotes the one-dimensional span concentrated in degree \(d+r+s-1\). This is the exact obstruction to a common determinant-module lift of two individually liftable determinant-module jets, given that an ambient homogeneous lift exists. It persists for the singleton despite the vanishing balanced log-adjoint space in degree \(d\).

## Proof

The [relative pairing comparison](../arguments/torus/singleton_determinant_cut_defect.md#1-the-fixed-reduced-module-and-the-actual-perfect-pairing) identifies \(D\) with the shifted \(B\)-dual of the reduced coordinate ring. The latter has generators \(1,x,y,x^2,y^2\) with sole \(B\)-module relation \(wx^2=zy^2\). Its dual basis contains the map \(x^2\mapsto z,y^2\mapsto w\) whose inverse Gram image is \(R_1\); the other three basis elements have unit coordinates. Reducing the dual inclusion modulo \(J\) leaves exactly the socle of \(B/J\) in that middle slot. See [the congruence proof](../arguments/torus/singleton_determinant_cut_defect.md#2-the-exact-discrepancy-between-two-common-cuts).

## Review

The module presentation, duality, determinant frame and exact congruence kernel were independently reconstructed. The discrepancy records the unique reduced quartic Rao defect, not an additional obstruction after successful apolar realization.

## Limitations

Conditional on an actual CI or successful rank realization. Abstract discrepancy data alone does not imply existence or nonexistence.
