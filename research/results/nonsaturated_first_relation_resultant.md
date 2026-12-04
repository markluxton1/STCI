---
id: STCI-R-0016
title: "Effective resultant budget for nonsaturated actual first relations"
kind: theorem
scope:
  characteristic: "algebraically closed field of characteristic zero"
  curve: "smooth connected projective curve in smooth threefold"
  hypotheses:
    - "Actual lci thickening Y with unique reduced support C"
    - "Full generic ordinary initial algebra a coprime binary CI of degrees 2<=r<s"
    - "First actual kernel K_r=R(-D), R its line-subbundle saturation, D effective; saturated filtration and generation lengths c_j as in source"
statement: "The quotient-relation resultant defines an effective divisor Delta supported on first-relation saturation defects, with deg Delta=(r-1)c_(s-1)-r*c_s and 0<=deg Delta<=(r-1)*binom(s-r,2)*length(D). For gaps s-r<=2 normal flatness follows, without assuming the first kernel is saturated."
dependencies:
  - STCI-R-0010
  - STCI-R-0011
evidence:
  - "research/arguments/spectral/spectral_torsion_and_syzygy_splitting.md#first-relation-defects-and-the-effective-resultant-budget"
  - "research/arguments/spectral/spectral_torsion_and_syzygy_splitting.md#independent-audit-first-relation-defects-and-the-effective-resultant-budget"
  - "research/arguments/normal-geometry/normal_flatness_and_filtered_ci.md#local-normal-flatness-theorem"
  - "research/arguments/spectral/saturated_duality_and_moving_powers.md#2-saturation-and-perfect-complementary-pairings"
independent_audits: []

proofs:
  - name: saturated layer generation defects and quotient resultant
    at: "research/arguments/spectral/spectral_torsion_and_syzygy_splitting.md#first-relation-defects-and-the-effective-resultant-budget"
    using: [STCI-R-0092, STCI-R-0093, STCI-R-0095]
    review:
      state: accepted
      basis: inherited
      at: "research/arguments/spectral/spectral_torsion_and_syzygy_splitting.md#independent-audit-first-relation-defects-and-the-effective-resultant-budget"
legacy_ids: []
supersedes: []
superseded_by: []
limitations:
  - "The formula is conditional on full generic binary CI and actual lci with unique support; it is not a general STCI obstruction."
  - "Nonsaturated roots may pay an effective degeneration divisor, rather than being excluded."
  - "Local gap-three counterexamples do not establish global homogeneous examples."
  - "R0010 is a comparison/special case, not an input establishing the nonsaturated resultant formula; R0011 is used only for the optional repeated-root strengthening."
---

# Effective resultant budget for nonsaturated actual first relations

## Statement and hypotheses

The quotient-relation resultant defines an effective divisor Delta supported on first-relation saturation defects, with deg Delta=(r-1)c_(s-1)-r*c_s and 0<=deg Delta<=(r-1)*binom(s-r,2)*length(D). For gaps s-r<=2 normal flatness follows, without assuming the first kernel is saturated.

- Actual lci thickening Y with unique reduced support C
- Full generic ordinary initial algebra a coprime binary CI of degrees 2<=r<s
- First actual kernel K_r=R(-D), R its line-subbundle saturation, D effective; saturated filtration and generation lengths c_j as in source

## Proof, verification, and acceptance

The [defect and resultant proof](../arguments/spectral/spectral_torsion_and_syzygy_splitting.md#first-relation-defects-and-the-effective-resultant-budget) uses the [saturated Gorenstein pairings R-0092](saturated_complementary_pairings.md) and the [local exact-order theorem R-0093](local_exact_order_normal_flatness.md), not R-0010 applied to a nonsaturated first relation. The [ordinary/saturated length comparison R-0095](ordinary_saturated_filtration_comparison.md) supplies the generation-defect budget. The [complementary defect calculation](../arguments/spectral/spectral_torsion_and_syzygy_splitting.md#independent-audit-first-relation-defects-and-the-effective-resultant-budget) retains the generation lengths, degree signs and gap-two local classification. R-0010 is the zero-defect comparison; R-0011 is used only for the optional repeated-root strengthening. The stronger pure-power payment has the additional restriction s-r>=2.


## Limitations

- The formula is conditional on full generic binary CI and actual lci with unique support; it is not a general STCI obstruction.
- Nonsaturated roots may pay an effective degeneration divisor, rather than being excluded.
- Local gap-three counterexamples do not establish global homogeneous examples.
