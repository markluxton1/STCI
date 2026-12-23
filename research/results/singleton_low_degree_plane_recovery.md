---
id: STCI-R-0164
type: result
title: Low-degree recovery of a singleton transverse plane equation
scope: "#scope"
statement: "#statement"
proofs:
  - name: factor lift and residual plane Bezout
    at: "#proof"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---

# Low-degree recovery of a singleton plane equation

## Scope

Actual proper homogeneous pair of degrees \(a\le b\) over an algebraically
closed field of characteristic zero, supported solely on the fixed
rational quartic. Write \(K=\mathbf k(r)\), \(f,g\in K[U,V]\) for its generic
normalized affine transverse rows, \(l=\deg f\), \(m=ab/4\).
No irreducibility or generic smoothness of the carrier is required.

## Statement

For every nonnegative integer \(j<b/4\), the space of affine plane
relations of total degree at most \(j\) is exactly
\[
 (f,g)\cap K[U,V]_{\le j}=f\cdot K[U,V]_{\le j-l},
\]
with the right side zero if \(j<l\). This remains true after field
extension. If \(l<b/4\), in particular if \(b>4a\), the embedded transverse
scheme recovers the line of the smaller plane equation.

## Proof

The [low-degree proof](../arguments/torus/singleton_degree_reduction_and_plane_units.md#2-the-threshold-4a-has-a-geometric-meaning-independent-of-covers)
removes the gcd of a relation with the smaller row, lifts the residual
factor to a homogeneous divisor, uses its actual singleton length and
bounds that length by Bézout with the residual plane relation. An
independent relation of degree below \(b/4\) would violate the bound.

## Review

Independent reconstruction checked factor lifting including reducible
and repeated rows, the colon ideal, lengths and field extension.
The [plane-unit continuation](../arguments/torus/singleton_degree_reduction_and_plane_units.md#3-return-to-the-minimal-extra-ramification-cover)
uses recovery to constrain an actual descending ideal by monodromy
and a resultant, without supposing an integral smooth carrier.

## Limitations

This is recovery of an equation of the existing transverse thickening,
not a smaller global presentation. The ordered degree-ratio bound
remains open, as does an upper bound on the local almost-Cartier
indices sufficient for that reduction.
