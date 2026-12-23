---
id: STCI-R-0159
type: result
title: Comparison determinants and vertical exceptional multiplicity
scope: "#scope"
statement: "#statement"
proofs:
  - name: generic layer annihilators and exceptional-fiber socle
    at: "#proof"
    using: [STCI-R-0077]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---

# Comparison determinants and vertical exceptional multiplicity

## Scope

For a proper homogeneous pair with sole support the fixed rational quartic in characteristic zero, blow up the curve, divide both equations by the common minimal normal order \(q\), and call the resulting intersection \(W\). At a vertical fiber \(P_p\) let \(\alpha_p\) be the thickness of the common factor of the order-\(q\) symbols along that fiber, \(w_p\) its cycle coefficient, \(j\) the nilpotence index of the exceptional equation at its generic point, and \(k_i\) the generic-horizontal length of the \(i\)-th exceptional layer. Set \(\nu=ab/4-q^2\).

## Statement

The comparison determinant with \((t^{\alpha_p},u)\) restricts to \(\Theta_p\in H^0(P_p,\mathcal O(2q+1))\). Then \(w_p=\alpha_p\) iff \(\Theta_p\) is a nonzero section, and its zero set in the equality case is exactly the horizontal meeting set. Moreover
\[
 j+2q\le \sum_{i\ge j}k_i,\qquad
 \alpha_p\le w_p\le
 \left\lfloor\frac{\nu-2q+1}{2}\right\rfloor\alpha_p.
\]
For individual strict orders \(r,s\), the same conclusions use \(rs,r+s\) in place of \(q^2,2q\) and the corresponding individual symbols. The rank-one common-order case constrains the cancelled quadratic along each vertical fiber.

## Proof

The [comparison proof](../arguments/normal-geometry/vertical_comparison_layers.md#2-the-next-coefficient-detects-strict-excess) uses equality of generic lengths, purity, and the socle line of the actual proper intersection along the fiber. Successive generic layer annihilators form a product section nonzero generically on the fiber but zero on every horizontal component. Its maximal longitudinal multiple gives a nonzero section of the socle line with degree \(\sum_{i\ge j}k_i-j-2q\); hence that degree is nonnegative. The number and lengths of the vertical layers give the multiplicity bound.

## Review

The first two symbol comparison, generic layer product, local section construction, purity, and adjunction calculation were independently reconstructed. The coefficient factor \(\alpha_p\) is indispensable; the local unbounded examples have growing \(\alpha_p\).

## Limitations

No bound on \(w_p\) solely from the generic transverse algebra is asserted. The constraints do not construct an actual global pair.
