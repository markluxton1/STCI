---
id: STCI-I-0008
type: investigation
title: Exceptional comparisons of actual CIs and their endpoint limits
status: active
scope: "#scope"
question: "#question"
findings: "#findings"
relations:
  - kind: motivates
    from: [STCI-F-0003, STCI-F-0005, STCI-F-0010]
    to: [STCI-I-0008]
    at: "#question"
---
# Exceptional comparisons of actual CIs and their endpoint limits

## Scope

Characteristic zero, fixed smooth quartic \(C=[s^4:s^3t:st^3:t^4]\), its translated arrangements, and actual homogeneous pairs. Singleton existence is open. A normal general pencil member does not authorize replacing a fixed nonnormal member or omitting nonnormal carriers.

## Question

Which actual equation data survive passage to the exceptional surface, the six flag projections, and a normalization? Which data constrain the next lift beyond the reduced support or Hilbert polynomial?

## Findings

- [R-0159](../../results/vertical_layer_multiplicity_bound.md) gives pointwise comparison determinant and layer-tail bounds for vertical multiplicity relative to common first-symbol vanishing. The generic length alone still does not control vertical multiplicity. The [singleton rank bound R-0157](../../results/singleton_extremal_loewy_bounds.md) gives an additional necessary Loewy constraint, not emptiness of the mixed sextic exceptional histories.

- **Established baseline.** [R-0003](../../results/fixed_carrier_conductor_criterion.md), [R-0109](../../results/unit_power_nilpotent_descent.md) and [R-0110](../../results/pure_normalization_quotient_descent.md) already give the fixed-carrier divisor relation, full conductor descent and its generic-to-global hypothesis. [R-0094](../../results/sole_support_blowup_inequality.md) and [R-0077](../../results/connected_normal_directions.md) already give the exceptional degree, equality, connectedness and deep-order tests. The entirely second-order \((6,6)\) branch was already excluded. The classical cubic-carrier theorem is unchanged.
- **Reusable links between models.** The [finite exceptional test](../../results/finite_exceptional_support_test.md) detects degree exhaustion on a bounded thickening, but needs the same global equations. The [quadratic transition](../../arguments/normal-geometry/exceptional_quadratic_transition.md) shows why the first normal bundle and direction do not determine the next ruled surface. The [flag calculation](../../arguments/normal-geometry/exceptional_jet_and_flag_comparison.md) retains old boundary curves missed by the longitudinal projection. The [conductor control](../../arguments/carriers/marked_conductor_on_coordinate_modifications.md) shows on a cubic cusp how the flag blow-up can hide a genuine descent obstruction.
- **Actual comparison families.** The [collision controls](../../arguments/torus/translated_quadric_collision_controls.md) separate merging quadric labels, merging the branches, changing ribbon directions, and changing endpoint torsion. Fixed-cycle and fixed-Hilbert-polynomial comparisons need not be the same family. The degree-48 merger [R-0140](../../results/isolated_shared_quadric_collision.md) remains a reduced CI at the joined quadric. The old same-quadric Hilbert-polynomial counterexample and partial \((4,4)\) collisions are not new. These controls do not realize a singleton in the reduced translated CI closure.
- **Cubic calibration.** The [alternative cubic proof](../../arguments/carriers/cubic_carrier_exceptional_descent.md) retains both normal and nonnormal cases. The proposed two-cubic control at the same degree-one direction was false. The corrected cubic-symbol argument shows that a nonquadric degree-one direction determines the cubic if it exists, even when the preliminary cubing-map rule leaves choices.
- **New sextic restriction.** For generic orders \((1,2)\), the [exceptional histories](../../arguments/carriers/sextic_exceptional_order_histories.md) remove the endpoint-axis branch and degree-five escape. Both possible mixed defect degrees force \(F\) singular at the marked ruling point; in degree three \(G\) has a double or triple residual ruling and its triple screen is a five-dimensional actual equation space. This is [R-0141](../../results/sextic_mixed_triple_quadric_ruling.md), not an exclusion of either remaining history.

## What still needs to be understood

**Bounded next test in KG07.** Use the same pair with \(G\) in the five-dimensional source on the first exceptional divisor and on the cuts by powers of the original supporting \(Q\). The reduced exceptional roots constrain the support of \(F\)'s scalar factor by the actual mixed quadratic coefficient of \(G\), with common vertical vanishing at most five. On the original quadric, each residual ruling must concentrate its intersection with the other residual divisor at marked points of \(C\). Compare this with the marked ruling of multiplicity two or three and the full cut profile before imposing higher coefficients blindly. Even an empty degree-three source would not settle degree four or the genuine two-order-one history. The degree-ten gcd theorem remains useful in the latter section; it is automatic in the mixed row with one identically vanishing restricted cofactor.

**Independent nonnormal direction in KG06.** Use the [marked conductor chart](../../arguments/carriers/marked_conductor_on_coordinate_modifications.md#concrete-next-use-the-rank-two-conductor-of-a-genus-five-quintic) at the simultaneous coefficient zero of the genus-five quintic. The [local denominator screen](marked_quintic_denominator.md) needs a nonordinary marked contact, and supplies a conditional line–conic comparison. Ramified and more complicated conductor models still require the actual coefficient jets and descent. This is not another statement of the fixed-carrier criterion.

The targeted tests use actual equation or conductor data rather than more numerical profiling. Neither supersedes the broader strategy or decides every remaining normalization, index, or polarization question.
