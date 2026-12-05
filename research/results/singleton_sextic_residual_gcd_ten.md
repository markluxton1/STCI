---
id: STCI-R-0130
type: result
title: "Proposed degree-ten lower bound on the singleton sextic residual gcd"
scope: "#scope"
statement: "#statement"
proofs:
  - name: "global fixed budget and joint local classification"
    at: "research/arguments/carriers/sextic_degree_nine_gcd.md#global-reduction"
    using: [STCI-R-0124, STCI-R-0125, STCI-R-0126, STCI-R-0127, STCI-R-0128]
    review:
      state: pending
      at: "#review"
---
# Proposed degree-ten lower bound on the singleton sextic residual gcd

## Scope

Over an algebraically closed characteristic-zero field, let a proper \((6,6)\) CI have sole reduced support the fixed rational quartic, with residual-quadric gcd \(E\) as in R-0124.

## Statement

The proposed exclusion is \(\deg E\ge10\). Its proof route requires both the cubic-cone and double-plane local analyses linked from the global reduction. The global implication and the two local classifications were independently reconstructed on PR #214.

## Proof

See the [argument](../../research/arguments/carriers/sextic_degree_nine_gcd.md#global-reduction) and its linked premises.

## Limitations

This candidate addresses residual gcd degree nine. Degree ten and higher remain open. The proof route uses the cubic-cone and double-plane classifications.

## Review

The [PR #214 review](https://github.com/markluxton1/STCI/pull/214#pullrequestreview-6200821431) independently checked the global budget and both local analyses. Integration acceptance remains pending.
