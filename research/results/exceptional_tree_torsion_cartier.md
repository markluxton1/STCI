---
id: STCI-R-0137
type: result
title: "Integral numerical pullback promotes torsion to Cartierness on rational exceptional trees"
scope: "#scope"
statement: "#statement"
proofs:
  - name: "finite etale root torsor and formal functions"
    at: "research/arguments/carriers/exceptional_tree_torsion_cartier.md#numerical-to-actual-cartier-promotion"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---
# Integral numerical pullback promotes torsion to Cartierness on rational exceptional trees

## Scope

Let a normal characteristic-zero surface germ over an algebraically closed field admit a resolution whose reduced exceptional fiber is a connected normal-crossings tree of smooth rational curves. Let \(A\) be a Weil divisor, \(mA\) Cartier, and \(n\mid m\).

## Statement

If the numerical pullback of \(nA\) is integral on that resolution, then \(nA\) is Cartier near the singularity.

## Proof

See the [proof owner](../../research/arguments/carriers/exceptional_tree_torsion_cartier.md#numerical-to-actual-cartier-promotion) and its mathematical premises.

## Limitations

Requires the actual finite Cartier multiple and the rational tree. Integrality of numerical pullback without the torsion or exceptional Picard hypotheses is not sufficient in general.

## Review

The #210 reconstruction and #214 geometry review checked numerical integrality, the torsion bundle on the rational exceptional tree and lifting through the thickenings. The actual finite Cartier multiple is essential. See the [six-perspective review and findings on PR #214](https://github.com/markluxton1/STCI/pull/214#pullrequestreview-6200821431) and the corrected integrated head `147e8053` for the review evidence. Acceptance is confined to the stated proof route.
