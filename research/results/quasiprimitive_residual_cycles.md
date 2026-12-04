---
id: STCI-R-0019
title: "Saturated quasiprimitive residual intersection cycle and first-normal defect bound"
kind: theorem
scope:
  characteristic: "arbitrary for the local determinant and first-normal bound; quartic application characteristic zero"
  curve: "smooth reduced support curve; arbitrary smooth ambient threefold locally"
  hypotheses:
    - "Finite-flat curvilinear generic algebra K[y]/(y^m) with saturated order flag and invertible quotients E_i=L^i(D_i), D0=D1=0"
    - "For cycle identity: smooth auxiliary surface Q containing C, nonzero generic first class of its local equation, and proper residual intersection of restrictions"
    - "For A<=D_(m-1): the first-normal image and primitive horizontal kernel as defined in source"
statement: "For q with nonzero generic first class, length tors(B/qB)=(m-1)ord(q_1)+ord(D_(m-1)); globally the proper residual zero-cycle satisfies [rho cap sigma]=(m-1)T+D_(m-1), and the first-normal divisor satisfies A<=D_(m-1) coefficientwise."
dependencies: []
evidence:
  - "research/arguments/residuals/quasiprimitive_residual_cycles.md#saturated-flag-determinant-and-residual-cycle-proof"
independent_audits: []

proofs:
  - name: saturated flag multiplication determinant and residual cycle
    at: "research/arguments/residuals/quasiprimitive_residual_cycles.md#saturated-flag-determinant-and-residual-cycle-proof"
    using: [STCI-R-0100]
    review:
      state: accepted
      basis: inherited
      at: "research/arguments/residuals/quasiprimitive_residual_cycles.md#a-uniform-first-normal-bound"
legacy_ids: []
supersedes: []
superseded_by: []
limitations:
  - "All identities are length cycles or divisor inequalities, not scheme or ideal equalities."
  - "Unsaturated ordinary associated gradeds and improper residual intersections are outside the claim."
  - "Historical quartic (4,b) applications remain illustrations, not open mate cases after STCI-R-0001."
  - "Vertical exceptional cycles are not residual curves downstairs."
---

# Saturated quasiprimitive residual intersection cycle and first-normal defect bound

## Statement and hypotheses

For q with nonzero generic first class, length tors(B/qB)=(m-1)ord(q_1)+ord(D_(m-1)); globally the proper residual zero-cycle satisfies [rho cap sigma]=(m-1)T+D_(m-1), and the first-normal divisor satisfies A<=D_(m-1) coefficientwise.

- Finite-flat curvilinear generic algebra K[y]/(y^m) with saturated order flag and invertible quotients E_i=L^i(D_i), D0=D1=0
- For cycle identity: smooth auxiliary surface Q containing C, nonzero generic first class of its local equation, and proper residual intersection of restrictions
- For A<=D_(m-1): the first-normal image and primitive horizontal kernel as defined in source

## Proof, verification, and acceptance

The [determinant and residual-cycle proof](../arguments/residuals/quasiprimitive_residual_cycles.md#saturated-flag-determinant-and-residual-cycle-proof) applies the [saturated flag multiplication determinant (R-0100)](saturated_flag_multiplication_determinant.md), which computes a triangular nonzero minor for multiplication by q and telescopes valuations. Cancellation on Q and finite flatness identify the torsion quotient with the proper residual intersection. The conormal quotient bounds A, with an explicit example showing why equality need not hold. The local determinant and bound generalize beyond quartic carriers; the explicit classes, bidegrees, and historical numerical consequences on the unique quadric do not.


## Limitations

- All identities are length cycles or divisor inequalities, not scheme or ideal equalities.
- Unsaturated ordinary associated gradeds and improper residual intersections are outside the claim.
- Historical quartic (4,b) applications remain illustrations, not open mate cases after STCI-R-0001.
- Vertical exceptional cycles are not residual curves downstairs.
