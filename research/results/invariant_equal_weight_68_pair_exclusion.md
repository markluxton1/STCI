---
id: STCI-R-0120
type: result
title: "Invariant equal-weight sextic–octic opposite-U pair exclusion"
scope: "#scope"
statement: "#statement"
proofs:
  - name: "eigenweights and smooth quotient contact"
    at: "research/arguments/torus/binomial_pair_carrier_exclusions.md#the-invariant-equal-weight-68-case"
    using: [STCI-R-0038]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---
# Invariant equal-weight sextic–octic opposite-U pair exclusion

## Scope

Over an algebraically closed field of characteristic zero, suppose a proper homogeneous \((6,8)\) CI ideal is invariant under the intrinsic torus and its entire cycle is \(6[C_{1,1}]+6[C_{-1,1}]\).

## Statement

No such CI exists. The two opposite marks force impossible degree-six contact on the smooth sextic quotient germ.

## Proof

See the [complete argument](../../research/arguments/torus/binomial_pair_carrier_exclusions.md#the-invariant-equal-weight-68-case) and its linked premises.

## Limitations

Invariance of the entire ideal is essential. Noninvariant sextic–octic pairs and higher degrees are not excluded.

## Review

The #206 reconstruction and #214 connections review checked the exhaustive eigenweight lists and contact contradiction on the smooth quotient germ. This does not exclude a noninvariant pair. See the [six-perspective review and findings on PR #214](https://github.com/markluxton1/STCI/pull/214#pullrequestreview-6200821431) and the corrected integrated head `147e8053` for the review evidence. Acceptance is confined to the stated proof route.
