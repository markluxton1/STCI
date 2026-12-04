---
id: STCI-R-0012
title: "Prescribed characteristic-two Z4 has no flat embedded lift over Z_(2) or Z_2"
kind: theorem
scope:
  characteristic: "special fiber F2; bases Z_(2) and Z_2"
  curve: "fixed relative rational quartic [s^4:s^3t:st^3:t^4] in P3_R"
  hypotheses:
    - "Flat embedded subscheme over R=Z_(2) or Z_2"
    - "Special embedded fiber is precisely V(x1^4-x0^3*x3,x2^4-x0*x3^3)"
    - "Generic reduced support is the fixed relative quartic over Frac(R)"
statement: "No such flat embedded family exists; every hypothetical family forces a primitive triple whose obstruction in H^1(P1_R,O(-4)) has middle Laurent coefficient congruent to 2 modulo 4."
dependencies: []
evidence:
  - "research/arguments/arithmetic/z4_lifting_and_deformation.md#flat-deformation-and-integral-triple-obstruction"
  - "research/arguments/arithmetic/z4_lifting_and_deformation.md#exact-computational-support-and-scope"
independent_audits: []

proofs:
  - name: forced primitive triple and integral Laurent obstruction
    at: "research/arguments/arithmetic/z4_lifting_and_deformation.md#flat-deformation-and-integral-triple-obstruction"
    using: []
    review:
      state: accepted
      basis: inherited
      at: "research/arguments/arithmetic/z4_lifting_and_deformation.md#exact-computational-support-and-scope"
legacy_ids: []
supersedes: []
superseded_by: []
limitations:
  - "Does not rule out characteristic-zero STCI or arbitrary characteristic-zero multiplicity-four schemes."
  - "Does not cover arbitrary ramified DVRs of residue characteristic two."
  - "Does not imply that the prescribed characteristic-two ribbon itself fails to lift."
---

# Prescribed characteristic-two Z4 has no flat embedded lift over Z_(2) or Z_2

## Statement and hypotheses

No such flat embedded family exists; every hypothetical family forces a primitive triple whose obstruction in H^1(P1_R,O(-4)) has middle Laurent coefficient congruent to 2 modulo 4.

- Flat embedded subscheme over R=Z_(2) or Z_2
- Special embedded fiber is precisely V(x1^4-x0^3*x3,x2^4-x0*x3^3)
- Generic reduced support is the fixed relative quartic over Frac(R)

## Proof, verification, and acceptance

The source proves persistence of the global quartic complete-intersection equations under flat embedded deformation, containment of the fourth ideal power and forced primitive intermediate stages. An integral two-chart calculation then produces the universal middle Laurent coefficient `C2=(b-d)(4ah+3b^2-8bd+6d^2)=2 (mod 4)` for all permitted quotient directions and quadratic corrections. The integral and Macaulay2 certificates support the exhaustive cocycle calculation. This is an arithmetic nonlifting result, logically independent of STCI-R-0001.

The [flat-deformation and integral obstruction proof](../arguments/arithmetic/z4_lifting_and_deformation.md#flat-deformation-and-integral-triple-obstruction) retains both essential steps. The quotient-family parameterization and every intermediate-stage flatness assertion are proved there; an execution result alone is not substituted for that reduction.

## Limitations

- Does not rule out characteristic-zero STCI or arbitrary characteristic-zero multiplicity-four schemes.
- Does not cover arbitrary ramified DVRs of residue characteristic two.
- Does not imply that the prescribed characteristic-two ribbon itself fails to lift.

## Related intrinsic theory

The [embedded primitive-tower comparison](../arguments/arithmetic/z4_intrinsic_arithmetic_mechanism.md) develops the reusable ribbon-to-triple obstruction and quadratic-neighborhood gluing theory. It is **not** a second proof of this arithmetic nonlifting theorem: the prescribed special fiber, flatness reduction, and integral obstruction calculation belong to the [nonlifting argument](../arguments/arithmetic/z4_lifting_and_deformation.md).
