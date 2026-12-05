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
      state: pending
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

Pending fresh-context independent verification. See PR #207 for the lead review and remaining obligations. No acceptance is asserted.
