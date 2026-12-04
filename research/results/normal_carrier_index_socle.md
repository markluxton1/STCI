---
id: STCI-R-0034
title: "Normal-carrier local Cartier-index and socle compatibility"
kind: theorem
scope:
  characteristic: "characteristic zero"
  curve: "smooth curve on a normal integral carrier surface"
  hypotheses:
    - "Actual mate with divisor nC on the carrier"
    - "Actual local Cartier index r divides n, with k=n/r"
    - "Generic transverse complete intersection curvilinear"
statement: "At P, the actual top ordinary-power socle defects satisfy D_n,P=(k-1)A_F,P+k D_r,P. The ordinary curvilinear filtration satisfies 2 sum_i length(T_i)_P=n D_n,P."
dependencies: []
evidence:
  - "research/arguments/carriers/normal_carrier_symbolic_torsion.md#local-power-socle-identities"
  - "research/arguments/carriers/normal_index_socle_and_torsion.md"
independent_audits: []
proofs:
  - name: local Cartier power and Frobenius lattice identities
    at: "research/arguments/carriers/normal_carrier_symbolic_torsion.md#local-power-socle-identities"
    using: []
    review:
      state: accepted
      basis: inherited
      at: "research/arguments/carriers/normal_carrier_symbolic_torsion.md#3-the-local-normal-index-theorem"
legacy_ids: []
supersedes: []
superseded_by: []
limitations:
  - "Actual local Cartier index cannot be replaced by surface multiplicity"
  - "No unconditional carrier exclusion follows"
---

# Normal-carrier local Cartier-index and socle compatibility

## Statement and hypotheses

At P, the actual top ordinary-power socle defects satisfy D_n,P=(k-1)A_F,P+k D_r,P. The ordinary curvilinear filtration satisfies 2 sum_i length(T_i)_P=n D_n,P.

Required hypotheses:
- Actual mate with divisor nC on the carrier
- Actual local Cartier index r divides n, with k=n/r
- Generic transverse complete intersection curvilinear

## Proof and verification

- [Local Cartier-power and Frobenius lattice proof](../arguments/carriers/normal_carrier_symbolic_torsion.md#local-power-socle-identities)
- [Degree and index consequences](../arguments/carriers/normal_index_socle_and_torsion.md#local-power-socle-theorem-and-bounded-index-exclusion)

## Dependencies and limitations

The local theorem uses the actual Cartier index and the full ordinary filtration.
- Actual local Cartier index cannot be replaced by surface multiplicity
- No unconditional carrier exclusion follows
