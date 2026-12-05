---
id: STCI-R-0119
type: result
title: "Opposite-U translated pair excludes quartic carriers"
scope: "#scope"
statement: "#statement"
proofs:
  - name: "extreme eigenforms and marked D7 line"
    at: "research/arguments/torus/binomial_pair_carrier_exclusions.md#no-quartic-carrier-in-any-mate-degree"
    using: [STCI-R-0084, STCI-R-0087]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---
# Opposite-U translated pair excludes quartic carriers

## Scope

Over an algebraically closed field of characteristic zero, take the entire weighted support \(m[C_{1,1}]+n[C_{-1,1}]\), \(m,n>0\), allowing simultaneous ambient diagonal changes of coordinates.

## Statement

No proper homogeneous CI of this cycle has a quartic defining equation, for any mate degree. Neither degree can be below five. For equal weights the first remaining possible unordered degree type is \((5,8)\).

## Proof

See the [complete argument](../../research/arguments/torus/binomial_pair_carrier_exclusions.md#no-quartic-carrier-in-any-mate-degree) and its linked premises.

## Limitations

The opposite-V pair of R-0089 is different. The proof uses the regular-initial-sequence and quartic factor and weight reductions; it does not classify all paired supports.

## Review

The #206 reconstruction and #214 connections review checked the extreme weight and quartic reductions, D7 resolution, marked numerical pullback and restriction to the test line. The opposite-U scope is essential. See the [six-perspective review and findings on PR #214](https://github.com/markluxton1/STCI/pull/214#pullrequestreview-6200821431) and the corrected integrated head `147e8053` for the review evidence. Acceptance is confined to the stated proof route.
