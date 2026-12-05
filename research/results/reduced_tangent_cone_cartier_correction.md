---
id: STCI-R-0126
type: result
title: "Cartier corrections on reduced integral and reducible tangent cones"
scope: "#scope"
statement: "#statement"
proofs:
  - name: "exceptional intersections and formal Picard comparison"
    at: "research/arguments/carriers/marked_surface_modification_lemmas.md#reduced-reducible-tangent-cone-with-smooth-point-blowup"
    using: [STCI-R-0123]
    review:
      state: pending
      at: "#review"
---
# Cartier corrections on reduced integral and reducible tangent cones

## Scope

Let a characteristic-zero normal hypersurface surface germ have reduced plane tangent cone \(D=\sum_i D_i\) of degree \(r\), with component degrees \(d_i\). Assume the smooth marked branches have total integral weight \(m\) and common smooth tangent direction on \(D_j\). For the reducible formula assume the point blowup is smooth along \(D\).

## Statement

If the full weighted cycle is Cartier, its exceptional coefficients for a reducible tangent cone are
\[
\beta_i=\frac{m}{r+1}\ (i\ne j),\quad
\beta_j=\frac{m}{r+1}(1+1/d_j).
\]
In particular \(r+1\mid m\) and \(d_j\mid m/(r+1)\). For an integral tangent cone the correction is \(m/r\), even at singular marked directions. For an integral plane cubic and all marked directions smooth, the exceptional Picard equality in R-0123 remains sufficient as well as necessary.

## Proof

See the [argument](../../research/arguments/carriers/marked_surface_modification_lemmas.md#reduced-reducible-tangent-cone-with-smooth-point-blowup) and its linked premises.

## Limitations

The integral-cone proof and cubic Picard extension are in ordinary_point_cartier_picard_test.md, sections Integral tangent cones and Picard criterion for singular integral tangent cubics. The reducible formula is not sufficient for Cartierness; the whole exceptional curve can carry extra gluing information.

## Review

Pending fresh-context independent verification; see PR #208. No acceptance is asserted.
