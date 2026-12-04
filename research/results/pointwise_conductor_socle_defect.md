---
id: STCI-R-0036
title: "Pointwise conductor contact and top-socle defect"
kind: theorem
scope:
  characteristic: "characteristic zero"
  curve: "smooth curve in a smooth threefold"
  hypotheses:
    - "Actual complete intersection supported on C and integral carrier generically regular on C"
    - "Finite normalization with full inverse support a single smooth Cartier curve c isomorphic to C"
    - "Normalization smooth along c; invertible conductor O(-B) with no c component"
    - "Generic intersection length n>=2"
statement: "With A the transverse differential zero divisor and J^(n-1)=Soc(Y)(-D_n), equality of actual divisors holds: D_n=(n-1)A-B|c."
dependencies: []
evidence:
  - "research/arguments/carriers/actual_pair_top_socle_and_colength.md"
  - "research/arguments/carriers/carrier_conductor_differential_comparison.md#the-actual-differential-has-a-smaller-zero-divisor"
  - "research/arguments/carriers/normal_index_socle_and_torsion.md#2026-10-14-generalization-transverse-socle-independent-audit"
independent_audits: []
proofs:
  - name: conductor Jacobian and actual top-power lattices
    at: "research/arguments/carriers/actual_pair_top_socle_and_colength.md#exact-top-socle-divisor-and-normalized-thickening-colength-for-an-actual-pair"
    using: []
    review:
      state: accepted
      basis: inherited
      at: "research/arguments/carriers/actual_pair_top_socle_and_colength.md#scope-of-the-pointwise-statement"
legacy_ids: []
supersedes: []
superseded_by: []
limitations:
  - "Not established for multiple branches, non-Cartier lift, singular normalization along c, or generically singular carrier"
  - "Jacobian argument cannot be transferred to characteristic dividing n"
---

# Pointwise conductor contact and top-socle defect

## Statement and hypotheses

With A the transverse differential zero divisor and J^(n-1)=Soc(Y)(-D_n), equality of actual divisors holds: D_n=(n-1)A-B|c.

Required hypotheses:
- Actual complete intersection supported on C and integral carrier generically regular on C
- Finite normalization with full inverse support a single smooth Cartier curve c isomorphic to C
- Normalization smooth along c; invertible conductor O(-B) with no c component
- Generic intersection length n>=2

## Proof and verification

- [Exact pointwise top-socle identity](../arguments/carriers/actual_pair_top_socle_and_colength.md#exact-top-socle-divisor-and-normalized-thickening-colength-for-an-actual-pair)
- [Differential comparison and degree consequences](../arguments/carriers/carrier_conductor_differential_comparison.md#the-actual-differential-has-a-smaller-zero-divisor)
- [Transverse first-layer reconstruction](../arguments/carriers/normal_index_socle_and_torsion.md#2026-10-14-generalization-transverse-socle-independent-audit)

## Dependencies and limitations

The proof uses finite duality and conductor residue identities.
- Not established for multiple branches, non-Cartier lift, singular normalization along c, or generically singular carrier
- Jacobian argument cannot be transferred to characteristic dividing n
