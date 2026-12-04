---
id: STCI-R-0028
title: "Ruled projection and normalization models"
kind: theorem
scope:
  characteristic: "0"
  curve: "fixed marked rational quartic"
  hypotheses:
    - "The specific projection center, scroll and ordered endpoints"
statement: "The prescribed cone and projected cubic have the finite normalizations, smooth resolutions, conductors and endpoint corrections recorded below."
dependencies: []
evidence:
  - "research/arguments/curve/quartic_cones_and_ruled_models.md#quartic-cones-graph-sections-and-marked-ruled-models"
  - "research/arguments/carriers/ruled_surface_degree_criterion.md#paired-secant-cubic-normalization-conductor-and-gauss-dual"
  - "research/arguments/carriers/ruled_surface_degree_criterion.md#5-the-quartic-on-the-normalization-and-a-scheme-image-warning"
  - "research/arguments/curve/quartic_cones_and_ruled_models.md#6-a-marked-elementary-transformation-bridge-from-the-quadric"
  - "research/arguments/curve/quartic_cones_and_ruled_models.md#characteristic-reach-and-mathematical-status"
  - "research/arguments/carriers/ruled_surface_degree_criterion.md#4-singularities-and-the-full-conductor"
  - "https://github.com/markluxton1/STCI/blob/5484e6f7760cee5f5512c01529856910007151e7/research/computations/verify_p4_ruled_surfaces_2026_10_24.py"
independent_audits: []

proofs:
  - name: joint cone normalization and paired secant cubic models
    at: "#proof-assembly"
    using: []
    review:
      state: accepted
      basis: inherited
      at: "#mathematical-scope-and-complementary-arguments"
legacy_ids: []
supersedes: []
superseded_by: []
limitations:
  - "Only the specified marked projections"
---
# Ruled projection and normalization models

## Statement
For the specified projection center in P4, the blowup is P_H(O plus O(-1)) under the lines convention, and the inverse image of C is F4. Two sections of E+4f intersect in twice each marked endpoint. The cone has finite normalization P(1,1,4) and smooth resolution F4, which are not the same. The projected cubic has finite normalization F1. Its conductor downstairs is the reduced double-curve line; the reduced conductor section upstairs covers that line with degree two, branched at the endpoints in characteristic zero. The same-center scroll projection has a nonnormal cubic whose intersection with the cone has reduced support C and two embedded length-one endpoint corrections. Ordered-endpoint elementary transformations from Q to F4 change the self-intersection of C through 6,5,4,3,4; the first three centers lie on C and the fourth does not.

## Hypotheses and quantifiers
The specific center, scroll and ordered endpoint marking in the cited audits.

## Proof outline
Projective bundle formulas, finite normalization and conductor calculations, local intersection rings, and tracked elementary transforms establish the statements.

## Dependencies
No other theorem is required; marked setup agrees with R-0026.

## Proof assembly

The projective bundle calculation gives F4 and the finite normal cone P(1,1,4), with graph sections intersecting according to the difference polynomial. The paired-secant cubic uses a different ruling and its finite F1 normalization. The exact affine conductor comparison and full inverse ideal distinguish the reduced lift from its two length-one embedded defects. The marked elementary-transform calculation supplies the changing self-intersections; it does not identify these distinct finite normalizations.

- [Projection cone and ruled resolution](../arguments/curve/quartic_cones_and_ruled_models.md#quartic-cones-graph-sections-and-marked-ruled-models)
- [Paired-secant cubic and finite normalization](../arguments/carriers/ruled_surface_degree_criterion.md#paired-secant-cubic-normalization-conductor-and-gauss-dual)
- [Full inverse ideal and embedded endpoints](../arguments/carriers/ruled_surface_degree_criterion.md#5-the-quartic-on-the-normalization-and-a-scheme-image-warning)
- [Marked elementary transformations](../arguments/curve/quartic_cones_and_ruled_models.md#6-a-marked-elementary-transformation-bridge-from-the-quadric)

## Mathematical scope and complementary arguments

The contraction of F4 is not the finite normalization map. The conductor ring retains the degree-two cover and the branch endpoints, while the full inverse ideal (w-r^2)(r,w) has a length-one defect at each endpoint. These are distinct geometric and scheme-theoretic assertions.

- [Cone and resolution scope](../arguments/curve/quartic_cones_and_ruled_models.md#characteristic-reach-and-mathematical-status)
- [Conductor rings and branching](../arguments/carriers/ruled_surface_degree_criterion.md#4-singularities-and-the-full-conductor)
- [Endpoint ideal computation](../arguments/carriers/ruled_surface_degree_criterion.md#5-the-quartic-on-the-normalization-and-a-scheme-image-warning)

## Consequences
Separates projection, finite normalization, smooth resolution and birational elementary transformation.

## Limitations
No universal projected-scroll classification or STCI exclusion.

## Current proof

[Quartic cones, graph sections and marked ruled models](../arguments/curve/quartic_cones_and_ruled_models.md), [Paired-secant cubic: normalization, conductor and Gauss dual](../arguments/carriers/ruled_surface_degree_criterion.md#paired-secant-cubic-normalization-conductor-and-gauss-dual).
