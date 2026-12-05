---
id: STCI-R-0122
type: result
title: "Non-Du-Val hypersurface points cost at least six negative directions"
scope: "#scope"
statement: "#statement"
proofs:
  - name: "Enokizono signature and minimally elliptic formulas"
    at: "research/arguments/carriers/milnor_negative_index_budget.md#every-non-du-val-hypersurface-singularity-costs-at-least-six"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---
# Non-Du-Val hypersurface points cost at least six negative directions

## Scope

Let a complex isolated normal hypersurface surface singularity be non-Du-Val.

## Statement

Its local negative Milnor index satisfies \(\mu_-\ge6\). The ordinary triple point attains six.

## Proof

See the [complete argument](../../research/arguments/carriers/milnor_negative_index_budget.md#every-non-du-val-hypersurface-singularity-costs-at-least-six) and its linked premises.

## Limitations

Uses the Gorenstein hypersurface hypothesis. It is a consequence of the cited Enokizono, Laufer and Steenbrink results, not a new classification.

## Review

The #207 reconstruction and #214 literature/correctness review checked the strict Enokizono signature bound, the minimally elliptic formula and the ordinary triple equality case. See the [six-perspective review and findings on PR #214](https://github.com/markluxton1/STCI/pull/214#pullrequestreview-6200821431) and the corrected integrated head `147e8053` for the review evidence. Acceptance is confined to the stated proof route.
