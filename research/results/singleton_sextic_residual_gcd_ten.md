---
id: STCI-R-0130
type: result
title: "Degree-ten lower bound on the singleton sextic residual gcd"
scope: "#scope"
statement: "#statement"
proofs:
  - name: "global fixed budget and joint local classification"
    at: "research/arguments/carriers/sextic_degree_nine_gcd.md#global-reduction"
    using: [STCI-R-0124, STCI-R-0125, STCI-R-0126, STCI-R-0127, STCI-R-0128]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---
# Degree-ten lower bound on the singleton sextic residual gcd

## Scope

Over an algebraically closed characteristic-zero field, let a proper \((6,6)\) CI have sole reduced support the fixed rational quartic, with residual-quadric gcd \(E\) as in R-0124.

## Statement

The conclusion is \(\deg E\ge10\). Its proof route requires both the cubic-cone and double-plane local analyses linked from the global reduction. The global implication and the two local classifications were independently reconstructed on PR #214.

## Proof

See the [argument](../../research/arguments/carriers/sextic_degree_nine_gcd.md#global-reduction) and its linked premises.

## Limitations

This bound excludes residual gcd degree nine. Degree ten and higher remain open. The proof route uses the cubic-cone and double-plane classifications.

## Review

The #214 correctness review independently reconstructed the global fixed-point budget and both the cubic-cone and double-plane local classifications, including the concurrent and tacnodal intersections, discriminant budget, weighted transfer and finite numerical systems. The corrected integrated proof and its premises were read back; the deferred different-based and odd-Cartier estimates are not required. See the [six-perspective review and findings on PR #214](https://github.com/markluxton1/STCI/pull/214#pullrequestreview-6200821431) and the corrected integrated head `147e8053` for the review evidence. Acceptance is confined to the stated proof route.

The [independent contact branch](../investigations/contact-and-singular-carriers/synthesis.md#a-test-where-the-descriptions-meet) uses this bound with a further nonzero quadric symbol in the quotient. This is automatic in its \(\ell=5\) case, not for every ribbon. Other branch-local sextic reductions have their own hypotheses; see the [two independent branch accounts](../investigations/proof-audit/dec24-independent-branches.md).
