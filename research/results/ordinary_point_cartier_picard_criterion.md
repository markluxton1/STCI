---
id: STCI-R-0123
type: result
title: "Exceptional Picard criterion at ordinary surface points"
scope: "#scope"
statement: "#statement"
proofs:
  - name: "numerical pullback and formal functions"
    at: "research/arguments/carriers/ordinary_point_cartier_picard_test.md#necessary-exceptional-line-bundle-equality"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---
# Exceptional Picard criterion at ordinary surface points

## Scope

Let an algebraically closed characteristic-zero ground field be given, and let a normal hypersurface surface germ have a smooth projectivized tangent cone \(D\) of degree \(r\ge2\). Let \(C_i\) be smooth marked branches with tangent directions \(P_i\in D\), and \(A=\sum_i n_i C_i\) an integral weighted divisor.

## Statement

If \(A\) is Cartier, then \(k=(\sum n_i)/r\in\mathbf Z\) and \(\mathcal O_D(\sum_i n_iP_i)\simeq\mathcal O_D(k)\). For \(r=2,3\), these conditions are also sufficient for local Cartierness.

## Proof

See the [complete argument](../../research/arguments/carriers/ordinary_point_cartier_picard_test.md#necessary-exceptional-line-bundle-equality) and its linked premises.

## Limitations

For higher multiplicity the proof supplies necessity only. This is not a criterion for global ambient mate existence.

## Review

The #207 reconstruction and #214 local classification review checked the numerical pullback, restriction to the exceptional curve and the formal lifting argument at degrees two and three. Only necessity holds in higher degree. See the [six-perspective review and findings on PR #214](https://github.com/markluxton1/STCI/pull/214#pullrequestreview-6200821431) and the corrected integrated head `147e8053` for the review evidence. Acceptance is confined to the stated proof route.
