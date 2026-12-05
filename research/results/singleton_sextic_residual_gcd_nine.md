---
id: STCI-R-0124
type: result
title: "Residual quadric gcd of a singleton sextic pair has degree at least nine"
scope: "#scope"
statement: "#statement"
proofs:
  - name: "moving A8 budget and ADE surviving row"
    at: "research/arguments/carriers/milnor_negative_index_budget.md#the-sextic-singleton-the-degree-eight-gcd-is-impossible"
    using: [STCI-R-0091, STCI-R-0121, STCI-R-0122]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---
# Residual quadric gcd of a singleton sextic pair has degree at least nine

## Scope

Over an algebraically closed characteristic-zero field, let a proper \((6,6)\) CI have sole reduced support the fixed rational quartic. Use the residual restrictions and their gcd \(E\) on the curve from the all-pair sextic reduction.

## Statement

Necessarily \(\deg E\ge9\), without assuming that the general pencil carrier has only Du Val singularities.

## Proof

See the [complete argument](../../research/arguments/carriers/milnor_negative_index_budget.md#the-sextic-singleton-the-degree-eight-gcd-is-impossible) and its linked premises.

## Limitations

Uses the all-pair sextic and moving-symbol reductions and the established globally ADE surviving row. Does not exclude degree nine or higher.

## Review

The #207 reconstruction and #214 correctness review checked the moving-root count with the corrected theorem reference, the budget 85 and the ADE surviving-row contradiction. R-0130 gives the subsequent stronger bound. See the [six-perspective review and findings on PR #214](https://github.com/markluxton1/STCI/pull/214#pullrequestreview-6200821431) and the corrected integrated head `147e8053` for the review evidence. Acceptance is confined to the stated proof route.
