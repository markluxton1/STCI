---
id: STCI-R-0015
title: "Finite arithmetic possibilities for each movement one through eight"
kind: reduction
scope:
  characteristic: "algebraically closed field of characteristic zero"
  curve: "fixed C0 in P3"
  hypotheses:
    - "All hypotheses of STCI-R-0013"
    - "Fixed integer movement 1<=epsilon<=8"
statement: "For each fixed epsilon in 1,...,8 only finitely many numerical tuples (r,s;a,b) satisfy the necessary actual-generator identities and degree bounds; the exact unordered arithmetic counts are respectively 0,6,4,11,9,19,9,19."
dependencies:
  - STCI-R-0013
evidence:
  - "research/arguments/normal-geometry/normal_flatness_and_filtered_ci.md"
independent_audits: []

proofs:
  - name: fixed-movement discriminant and divisor factorization
    at: "research/arguments/normal-geometry/normal_flatness_and_filtered_ci.md#7-finiteness-for-each-fixed-movement-at-most-eight"
    using: 
      - STCI-R-0013
    review:
      state: accepted
      basis: inherited
      at: "research/arguments/normal-geometry/normal_flatness_and_filtered_ci.md#exact-arithmetic-support-and-boundary-checks"
legacy_ids: []
supersedes: []
superseded_by: []
limitations:
  - "No finiteness conclusion is claimed for epsilon>=9."
  - "Finite arithmetic lists are not realizability lists or STCI classifications."
---

# Finite arithmetic possibilities for each movement one through eight

## Statement and hypotheses

For each fixed epsilon in 1,...,8 only finitely many numerical tuples (r,s;a,b) satisfy the necessary actual-generator identities and degree bounds; the exact unordered arithmetic counts are respectively 0,6,4,11,9,19,9,19.

- All hypotheses of STCI-R-0013
- Fixed integer movement 1<=epsilon<=8

## Proof, verification, and acceptance

The [fixed-movement proof](../arguments/normal-geometry/normal_flatness_and_filtered_ci.md#7-finiteness-for-each-fixed-movement-at-most-eight) uses signed divisor pairs and a strict large-order cutoff. The [exact arithmetic certificate](../arguments/normal-geometry/normal_flatness_and_filtered_ci.md#exact-arithmetic-support-and-boundary-checks) gives counts and a cutoff boundary example. R-0014 retains the explicit six movement-two tuples, which this count does not replace.


## Limitations

- No finiteness conclusion is claimed for epsilon>=9.
- Finite arithmetic lists are not realizability lists or STCI classifications.
