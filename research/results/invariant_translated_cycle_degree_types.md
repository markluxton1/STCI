---
id: STCI-R-0117
type: result
title: "Invariant translated-cycle complete-intersection degree types"
scope: "#scope"
statement: "#statement"
proofs:
  - name: "eigenform boundary and binomial realization"
    at: "research/arguments/torus/invariant_translated_cycle_degree_types.md#invariant-degree-types"
    using: [STCI-R-0038]
    review:
      state: pending
      at: "#review"
---
# Invariant translated-cycle complete-intersection degree types

## Scope

Work over an algebraically closed field of characteristic zero. Use the fixed translated quartics \(C_{U,V}=[s^4:s^3t:Ust^3:Vt^4]\), \(UV\ne0\), and the intrinsic torus of weights \((0,1,3,4)\). Require invariance of the full proper homogeneous CI ideal and that its entire support consists of such translates.

## Statement

For positive integers \(a,b\), such an invariant CI exists in degree type \((a,b)\) if and only if \(a,b\in\langle3,4\rangle\) and at least one is divisible by four. Every admissible degree type has a realization with \(ab/4\) distinct translates, each of multiplicity one.

## Proof

See the [complete argument](../../research/arguments/torus/invariant_translated_cycle_degree_types.md#invariant-degree-types), using [R-0038](torus_eigenvector_generator_lifting.md).

## Limitations

This classifies degree types, not ideals or nonreduced multiplicity profiles. Invariant support alone is not enough; the proof uses invariant ideal generators.

## Review

Pending fresh-context independent verification. The proof has been reconstructed by the lead; see PR #204. No acceptance is asserted.
