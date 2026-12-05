---
id: STCI-R-0118
type: result
title: "Quartic–quintic translated-cycle image"
scope: "#scope"
statement: "#statement"
proofs:
  - name: "residual genus and A7 Cartier parity"
    at: "research/arguments/torus/quartic_quintic_cycle_classification.md#reduction-by-liaison"
    using: [STCI-R-0001, STCI-R-0020, STCI-R-0083, STCI-R-0084, STCI-R-0087, STCI-R-0089]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---
# Quartic–quintic translated-cycle image

## Scope

Over an algebraically closed field of characteristic zero, consider a proper homogeneous \((4,5)\) CI whose entire cycle consists of translates \(C_{U,V}\) of the fixed ordered rational quartic, \(UV\ne0\).

## Statement

The possible cycles are exactly the ambient diagonal orbit of \(3[C_{1,1}]+2[C_{1,-1}]\). Every member of that orbit is realized. The remaining candidate profile \((4,1)\) is excluded by residual genus rigidity followed by local Cartier integrality.

## Proof

See the [complete argument](../../research/arguments/torus/quartic_quintic_cycle_classification.md#reduction-by-liaison) and its linked premises.

## Limitations

This classifies cycles, not realizing ideals. The proof additionally uses the partition and carrier reductions, algebraic liaison and ordinary normal-layer genus identity linked in the Argument.

## Review

The #205 reconstruction and the #214 connections review checked the partition reduction, residual genus and conormal rigidity, the marked A7 computation and Cartier parity. The conclusion is the exact characteristic-zero cycle image; realizing ideals remain open. See the [six-perspective review and findings on PR #214](https://github.com/markluxton1/STCI/pull/214#pullrequestreview-6200821431) and the corrected integrated head `147e8053` for the review evidence. Acceptance is confined to the stated proof route.
