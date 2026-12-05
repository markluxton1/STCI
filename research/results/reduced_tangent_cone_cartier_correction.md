---
id: STCI-R-0126
type: result
title: "Cartier corrections on reduced integral and reducible tangent cones"
scope: "#scope"
statement: "#statement"
proofs:
  - name: "exceptional intersections and formal Picard comparison"
    at: "#proof"
    using: [STCI-R-0123]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---
# Cartier corrections on reduced integral and reducible tangent cones

## Scope

Let a characteristic-zero normal hypersurface surface germ have reduced plane tangent cone \(D=\sum_i D_i\) of degree \(r\), with component degrees \(d_i\). Assume smooth marked branches of total integral weight \(m\). For the integral-cone coefficient no smoothness of their marked directions on \(D\) is required. For the reducible formula assume the branches have a common smooth tangent direction on \(D_j\) and the point blowup is smooth along \(D\). For the cubic Picard criterion assume an algebraically closed ground field and all marked directions smooth on the integral cubic.

## Statement

If the full weighted cycle is Cartier, its exceptional coefficients for a reducible tangent cone are
\[
\beta_i=\frac{m}{r+1}\ (i\ne j),\quad
\beta_j=\frac{m}{r+1}(1+1/d_j).
\]
In particular \(r+1\mid m\) and \(d_j\mid m/(r+1)\). For an integral tangent cone the correction is \(m/r\), even at singular marked directions. For an integral plane cubic and all marked directions smooth, the exceptional Picard equality in R-0123 remains sufficient as well as necessary.

## Proof

The proof uses three complementary calculations.

- The [reducible cone intersection matrix](../arguments/carriers/marked_surface_modification_lemmas.md#reduced-reducible-tangent-cone-with-smooth-point-blowup) gives the componentwise coefficients and divisibilities.
- The [integral tangent-cone calculation](../arguments/carriers/ordinary_point_cartier_picard_test.md#integral-tangent-cones) gives the scalar correction for any marked direction.
- The [singular integral cubic Picard criterion](../arguments/carriers/ordinary_point_cartier_picard_test.md#picard-criterion-for-singular-integral-tangent-cubics) supplies the actual Cartier criterion when every marked direction is smooth.

## Limitations

The reducible formula gives necessary numerical conditions. Actual Cartierness can depend on gluing across the whole exceptional curve.

## Review

The #208 reconstruction and #214 correctness review checked the reducible-cone numerical system, integral-cone coefficient and formal cubic Picard criterion. The corrected joint proof entry reaches all three clauses. See the [six-perspective review and findings on PR #214](https://github.com/markluxton1/STCI/pull/214#pullrequestreview-6200821431) and the corrected integrated head `147e8053` for the review evidence. Acceptance is confined to the stated proof route.
