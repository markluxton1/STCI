---
id: STCI-R-0013
title: "Saturated actual-generator rigidity and movement-one exclusion"
kind: theorem
scope:
  characteristic: "algebraically closed field of characteristic zero"
  curve: "fixed C0 in P3"
  hypotheses:
    - "Actual homogeneous complete intersection Y=V(F_a,G_b) with Y_red=C0"
    - "Full generic ordinary initial ideal a coprime binary complete intersection of degrees 2<=r<s"
    - "Actual first degree-r kernel R is a line subbundle (saturated); write R=O(-7r-epsilon), epsilon>=0"
statement: "The actual-generator sequence 0 -> T -> O(-4a)⊕O(-4b) -> R -> 0, where deg T=-7s+s*epsilon/r, is nonsplit; both original equations have exact generic normal order r, and no such STCI has epsilon=1. Necessary identities: ab=4rs, 4(a+b)=7(r+s)-epsilon(s-r)/r, r divides epsilon*s."
dependencies:
  - STCI-R-0001
  - STCI-R-0010
evidence:
  - "research/arguments/normal-geometry/normal_flatness_and_filtered_ci.md"
independent_audits: []

proofs:
  - name: actual generator filtration and movement-one arithmetic
    at: "research/arguments/normal-geometry/normal_flatness_and_filtered_ci.md#generator-sequence-and-movement-one"
    using: 
      - STCI-R-0010
      - STCI-R-0096
    review:
      state: accepted
      basis: inherited
      at: "research/arguments/normal-geometry/normal_flatness_and_filtered_ci.md#exact-arithmetic-support-and-boundary-checks"
legacy_ids: []
supersedes: []
superseded_by: []
limitations:
  - "Does not apply without saturation, a full generic binary-CI initial ideal, or actual two-equation global STCI."
  - "Movement zero and movement at least two are not excluded."
  - "An abstract bundle sequence does not establish global embedded realizability."
---

# Saturated actual-generator rigidity and movement-one exclusion

## Statement and hypotheses

The actual-generator sequence 0 -> T -> O(-4a)⊕O(-4b) -> R -> 0, where deg T=-7s+s*epsilon/r, is nonsplit; both original equations have exact generic normal order r, and no such STCI has epsilon=1. Necessary identities: ab=4rs, 4(a+b)=7(r+s)-epsilon(s-r)/r, r divides epsilon*s.

- Actual homogeneous complete intersection Y=V(F_a,G_b) with Y_red=C0
- Full generic ordinary initial ideal a coprime binary complete intersection of degrees 2<=r<s
- Actual first degree-r kernel R is a line subbundle (saturated); write R=O(-7r-epsilon), epsilon>=0

## Proof, verification, and acceptance

The [generator-filtration proof](../arguments/normal-geometry/normal_flatness_and_filtered_ci.md#generator-sequence-and-movement-one) uses R-0010 and its second quotient-line degree calculation, together with the [strict generator filtration R-0096](strict_initial_ci_generator_filtration.md). Nonsplitting forces both original first symbols to be nonzero and jointly generate the relation line. Restriction to the unique quadric gives a,b>=3r; the integral determinant identity excludes movement one. The quadric argument does not need R-0001.


## Limitations

- Does not apply without saturation, a full generic binary-CI initial ideal, or actual two-equation global STCI.
- Movement zero and movement at least two are not excluded.
- An abstract bundle sequence does not establish global embedded realizability.
