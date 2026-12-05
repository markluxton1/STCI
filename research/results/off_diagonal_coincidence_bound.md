---
id: STCI-R-0135
type: result
title: "Off-diagonal coincidence bound for ruling-map ramification"
scope: "#scope"
statement: "#statement"
proofs:
  - name: "normalized fiber product and diagonal degree"
    at: "research/arguments/carriers/anticanonical_residual_inverse_geometry.md#a-coincidence-bound-without-a-global-deck-involution"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---
# Off-diagonal coincidence bound for ruling-map ramification

## Scope

Let \(R\) be a smooth projective integral curve over an algebraically closed characteristic-zero field, with maps \(u,v:R\to\mathbf P^1\) of positive degrees \(d,n\), such that \((u,v)\) is birational onto its image. At \(P\), assume \(u(P)\) is finite and nonzero, \(v\) has ramification index \(r\), and \(v-u^k\), \(k>0\), has finite positive order \(M\).

## Statement

Then \((r-1)M\le2d(n-1)\). The coincidence divisor of the two \(u\)-maps on the normalized off-diagonal self-fiber product over \(v\) has degree \(2d(n-1)\); the \(r-1\) local branches over \((P,P)\) each contribute at least \(M\).

## Proof

See the [proof owner](../../research/arguments/carriers/anticanonical_residual_inverse_geometry.md#a-coincidence-bound-without-a-global-deck-involution) and its mathematical premises.

## Limitations

Requires birationality of the pair and the nonendpoint condition. No global deck involution or Galois assumption is required.

## Review

The #210 reconstruction checked both projection degrees and the local off-diagonal coincidence orders in characteristic zero. The birationality and nonendpoint hypotheses are retained. See the [six-perspective review and findings on PR #214](https://github.com/markluxton1/STCI/pull/214#pullrequestreview-6200821431) and the corrected integrated head `147e8053` for the review evidence. Acceptance is confined to the stated proof route.
