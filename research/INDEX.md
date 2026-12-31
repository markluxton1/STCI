# Intersections and multiple structures through the fixed quartic

Fix an algebraically closed field and the embedding
\(C_0=[s^4:s^3t:st^3:t^4]\subset\mathbf P^3\). Its unrestricted STCI status in
characteristic zero is **open**. Any defining pair in characteristic zero
would have both degrees at least five by the
[quartic carrier exclusion and factor reduction](results/quartic_carrier_exclusion.md).
The [December 21 preprint and numerical comparison](literature/quintic_preprint_comparison.md)
report a stronger bound of six (all quintic carriers and arbitrary mate
degree); the complete computer-assisted argument has not been independently
verified in this repository.
The same curve has a [quartic carrier presentation in every positive characteristic](arguments/arithmetic/positive_characteristic_constructions.md).

A proper degree-\((a,b)\) pair through \(C_0\) gives the cycle
\([V(F,G)]=m[C_0]+R\), with \(ab=4m+\deg R\). Generic length,
exceptional contact, and the residual projective cycle play different
roles. Sole support is the case \(R=0\).

**December 31 integrated mathematics.** Start with the [eleven mathematical perspectives](MAP.md#eleven-perspectives-on-the-same-equations), [relationships](MAP.md#transfers-and-losses-between-perspectives) and [unresolved interfaces](investigations/proof-audit/open-items.md#unresolved-mathematical-interfaces). These distinguish recognition from existence, established proof routes from provisional claims, and source evidence from missing mathematics. For original source material read the [pinned source guide](https://github.com/markluxton1/STCI/blob/a03393a3130be1f71086e5944cc26db929f4ac7a/research/investigations/proof-audit/dec31-source-reconciliation/README.md), [24 provisional notes](investigations/proof-audit/dec31-source-reconciliation/recent.md), and [evidence by claim](investigations/proof-audit/dec31-source-reconciliation/evidence.md). Historical manifests refer to the pinned tree, not necessarily the edited mathematical owners here. Earlier priorities remain historical inputs; no post-review ranking has been made.

For the unrestricted question compare the [exact recognition and existence formulations](MAP.md#eleven-perspectives-on-the-same-equations). The [earlier roadmap](investigations/proof-audit/unrestricted-roadmap.md) retains its original mathematical comparisons and historical strategy.
The [least-surface socle criterion](results/least_surface_socle_bound.md)
recognizes a CI directly from an embedded thickening. The
[moving predecessor](results/moving_predecessor_and_attachment.md)
relates it to relative multiplication and equation spaces.
The [two attachment lengths](results/canonical_degree_and_attachment.md)
and [factorization test](results/factoring_on_the_full_attachment.md)
belong to the residual framework; the
[auxiliary-pencil optimum](results/optimizing_the_socle.md) is another
measurement of the normalized carrier discrepancy. Their respective
frameworks and proof owners give the hypotheses.


The selected universal first-moment question has a negative answer. An actual quartic–quintic CI has cycle \(3[C_+]+2[C_-]\) at marks \(1,-1\), so \(M_1=1\). The same integral equations specialize to \(5[C_0]\) in characteristic two. On the fixed quartic every entire translated mate is a power of the same quintic up to scalar and a multiple of the carrier equation. [Statement and proof](results/quartic_quintic_nonzero_first_moment.md)
In characteristic different from two, the entire translated mates of every quintic generator \(G+LF\) are powers of \(F\) up to scalar and a carrier multiple. [Endpoint contact proof](arguments/torus/quintic_endpoint_contact.md)
In characteristic zero every proper \((4,5)\) ideal over the fixed full \((3,2)\) cycle lies on one smooth \(\mathbf G_m\), with both equations recovered by residual linkage. [Ideal fiber and forgetful maps](results/quartic_quintic_ideal_fiber.md)

A hypothetical sole-support intersection determines its four-coordinate
embedding from its dualizing bundle. It cannot be enlarged by one in
generic length within another locally Gorenstein curve supported on the
quartic in the given \(\mathbf P^3\). Its abstract scheme cannot lie in a
smooth projective surface, and its given embedding admits no single smooth
formal surface along the whole curve. In fact [both surfaces must be
singular at a common point](results/shared_singularity.md) even when
smooth local charts may vary. The [surface obstruction](results/smooth_surface_model_obstruction.md)
and [diagonal and ambient section calculations](arguments/normal-geometry/diagonal_and_transverse_contact.md)
relate these conclusions to the actual equations. On a quartic pencil
with fixed first normal equation, the [maximum contact](results/quartic_pencil_contact_slopes.md)
changes with the singularities at five points.

In the incoming step from \(ab/4-1\) to \(ab/4\), the four coordinate
sections all survive. The [penultimate-layer theorem](results/penultimate_coordinate_sections.md)
tests a fixed predecessor against the actual homogeneous source, including
where both surfaces are singular and the predecessor has type two.
Earlier loss of the omitted fifth section has a
[uniform bound and complementary equation-space test](results/first_loss_complementary_equations.md)
in addition to the sharper [small-degree graph test](results/early_fifth_coordinate_loss.md).

For remaining open mathematics, see the [unresolved interfaces](investigations/proof-audit/open-items.md#unresolved-mathematical-interfaces). The [earlier strategic reassessment](investigations/proof-audit/knowledge-gain-priorities.md#current-choice-and-reassessment) is retained for later evaluation. For the geometric comparison, see [what passes between the actual pair, its limits and its Chow images](arguments/torus/actual_pair_to_chow_transfers.md) and [how this affects the proof routes](arguments/torus/problem_framing_and_proof_routes.md). The [framework map](MAP.md) locates the individual approaches.
For the embedding itself, see the [fixed curve geometry](arguments/curve/fixed_quartic_geometry.md)
and [special plane and line sections](arguments/curve/special_plane_and_line_sections.md).
Find exact claims in the [catalog](CATALOG.md) and external sources in the
[shared literature](literature/README.md).

The [December 24–28 imported research](investigations/proof-audit/dec28-source-reconciliation/README.md)
contains the working agreement, moduli and flatness constructions,
predecessor and partial-partition tests, pure structure computations and
two moment-minima comparisons. These are provisional source accounts,
not newly accepted Results.

The [two independent December 24 branch dispositions](investigations/proof-audit/dec24-independent-branches.md)
preserve the source histories. The [scope of the review](investigations/proof-audit/unrestricted-review.md)
separates the deductions now in use from provisional material.
The [source coverage and content recovery](investigations/proof-audit/source-recovery/README.md)
locates previously unintegrated mathematical sources and the consolidated
proof owners; the latter remain authoritative.

## Find a statement, proof, or open question

Use `python3 scripts/research.py show ID` for a known claim, its proof routes
and declared consumers. For a lane, start with the links below or run
`python3 scripts/research.py route <lane> --compact`. Pass selected addresses
to `python3 scripts/research.py section ADDRESS [ADDRESS ...]`. The route
without `--compact` expands the starting sections.

| Lane | Starting sections | Proofs, controls, and open dependencies |
| --- | --- | --- |
| `quartic` | [Status and degree bounds](frameworks/carrier-normalization/degree_exclusions.md#52-factors-and-the-degree-bound), [integral quartic carriers and factor reduction](results/quartic_carrier_exclusion.md#complete-quartic-carrier-exclusion-for-the-fixed-c0) | [Full quartic-carrier proof](arguments/carriers/quartic_carrier_proof.md), [carrier cases](frameworks/carrier-normalization/open_carrier_cases.md) |
| `lifting` | [Equations for every \(p>0\)](arguments/arithmetic/positive_characteristic_constructions.md#every-positive-characteristic-a-quartic-carrier), [prescribed nonlifting hypotheses](results/prescribed_z4_arithmetic_nonlifting.md#statement-and-hypotheses) and [limitations](results/prescribed_z4_arithmetic_nonlifting.md#limitations), [arithmetic lift strategy and open bridge](frameworks/arithmetic-supported-lifts/index.md#bridges), [strong lifts](arguments/arithmetic/frobenius_power_lifting_precision.md#strong-lifts-and-the-exact-unramified-precision-shift) | [Nonlifting proof](arguments/arithmetic/z4_lifting_and_deformation.md), [prime-to-\(p\) extraction](arguments/arithmetic/prime_to_p_power_extraction.md#extraction-theorem), [exact strong-lift precision](arguments/arithmetic/frobenius_power_lifting_precision.md#exact-obstruction-level-for-the-prescribed-quartic-construction), [endpoint specialization theorem](arguments/arithmetic/frobenius_power_lifting_precision.md#root-specialization-and-the-remaining-endpoint-defects), [prescribed \(\mu_4\) normal base change](results/quartic_normal_initial_base_change.md#statement) |
| `torus` | [Invariant-ideal scope](results/invariant_supported_ci_exclusion.md#scope), [exclusion](results/invariant_supported_ci_exclusion.md#statement) and [limits](results/invariant_supported_ci_exclusion.md#limitations), [sextic eigenpair scope](results/sextic_eigenpair_quotient_bound.md#scope) and [STCI-R-0043 sharp length bound](results/sextic_eigenpair_quotient_bound.md#statement), [STCI-R-0070 intrinsic endpoint statement](results/intrinsic_limits_endpoint_fibers.md#statement), [opposite full limits and generation](frameworks/torus-supported-boundaries/index.md#directional-loci) | [Invariant-ideal proof](arguments/torus_hilbert_boundary.md#invariant-supported-complete-intersections), [sharp sextic bound proof](arguments/torus_sextic_residuals.md#the-sharp-sextic-eigenpair-bound) and [STCI-R-0043 review](results/sextic_eigenpair_quotient_bound.md#statement), [endpoint theorem proof](arguments/torus_hilbert_boundary.md#endpoint-fibers-in-the-two-intrinsic-limits) and [STCI-R-0070 review](results/intrinsic_limits_endpoint_fibers.md#statement), [moving-ideal generator test](arguments/torus_hilbert_boundary.md#the-moving-ideal-generator-test), [residual and loss-of-generation controls](frameworks/torus-supported-boundaries/index.md#controls) |
| `normal-orders` | [Displayed orders and full initial generators](frameworks/formal-normal-geometry/from_symbols_to_equations.md#31-generic-normal-forms-versus-global-relations), [equal-order smooth-root bridge](results/actual_ci_smooth_root_bridge.md#statement), [integral quartic carriers](results/quartic_carrier_exclusion.md#complete-quartic-carrier-exclusion-for-the-fixed-c0) | [Smooth-root bridge proof](arguments/spectral/uniform_root_towers_and_inseparable_bridges.md#2026-10-15-generalization-inseparable-root-blowup-bridge), [entirely-thick bounds](results/entirely_thick.md), [unequal orders and the quotient relation](frameworks/formal-normal-geometry/from_symbols_to_equations.md#unequal-orders-and-the-quotient-relation) |
| `incidence` | [Generator incidence scope](investigations/supported-generator-incidence/index.md#scope), [question](investigations/supported-generator-incidence/index.md#question) and [method](investigations/supported-generator-incidence/index.md#method), [quotient-to-Hilbert scope](investigations/quotient-hilbert-comparison/index.md#scope) and [question](investigations/quotient-hilbert-comparison/index.md#question) | [Closed incidence and both full limits](arguments/torus_hilbert_boundary.md#closed-incidence-and-both-full-limits), [directional loci](frameworks/torus-supported-boundaries/index.md#directional-loci), [proof of the moving-ideal generator test](arguments/torus_hilbert_boundary.md#the-moving-ideal-generator-test), [quotient comparison inputs](investigations/quotient-hilbert-comparison/index.md#inputs) and [findings](investigations/quotient-hilbert-comparison/index.md#findings), [framework connections](MAP.md#questions-and-active-work) |
| `realization` | [Simultaneous realization](frameworks/formal-normal-geometry/index.md#simultaneous-realization-and-compatibility-problems), [embedded ribbon-to-triple statement](arguments/normal-geometry/formal-normal-intersection.md#the-canonical-embedded-extension) | [Canonical extension proof](arguments/normal-geometry/formal-normal-intersection.md#independent-proof), [one-step boundary and Gorenstein repair](arguments/one_step_boundary_repair.md#one-step-boundary-repair-and-the-final-gorenstein-obstruction), [actual global sources](arguments/equations/global_equation_jets.md#exact-homogeneous-equation-spaces-and-fixed-quadric-restrictions) |
| `chow` | [Current realization question](frameworks/chow-realization/index.md#current-question-and-coordinate-hierarchy), [cycle and embedded fibers](frameworks/chow-realization/index.md#fiber-geometry-and-recognition-tools) | [Source-to-cycle comparisons](arguments/torus/actual_pair_to_chow_transfers.md#follow-the-same-pair-through-the-forgetful-maps), [carrier and boundary comparisons](frameworks/chow-realization/index.md#carrier-and-boundary-comparisons), [mixed residues](frameworks/chow-realization/index.md#mixed-residues-and-fixed-cycle-source-deformation), [source jets](frameworks/chow-realization/index.md#jet-compatibility-and-toric-boundary-controls), [scoped balance mechanisms](arguments/torus/universal_first_moment_proof_boundary.md#established-balance-mechanisms), [unresolved mathematical interfaces](investigations/proof-audit/open-items.md#unresolved-mathematical-interfaces) |

For a proposed moving family in any characteristic-zero bidegree, compare
its splitting and generic first-order motion with the [bounds imposed by
two homogeneous equations](results/torus_quotient_movement_bounds.md).

For a normal carrier with fixed order-one quadric section C+R, [symbolic growth](results/fixed_quadric_symbolic_growth.md) and [the residual Jacobian test](results/fixed_quadric_residual_jacobian.md) locate the actual local slope and dense-open all-lift exclusion, respectively.

For actual equation support, the [two-product Jacobian criterion](results/jacobian_radical_support.md)
gives a compact characteristic-zero exact incidence. The
[fixed-depth incidence and residual-control theorem](results/fixed_depth_determinant_incidence.md)
explains why bounded containing-surface characteristic tests cannot replace
full source information, even on reduced CIs of normal integral carriers
in its stated large-degree range.

For the fixed Chow-polytope fiber, use the `chow` lane above.
Select the detailed mathematical account according to the question:

- [Cycle and embedded fibers](frameworks/chow-realization/index.md#fiber-geometry-and-recognition-tools):
  distinguish full Chow data, spectral collisions, pure lifts and actual
  CI recognition.
- [Mixed residues and source deformation](frameworks/chow-realization/index.md#mixed-residues-and-fixed-cycle-source-deformation)
  and [jet compatibility](frameworks/chow-realization/index.md#jet-compatibility-and-toric-boundary-controls):
  recover the paired cycle, distinguish embedded multiplication, and compare
  low trace tests with the full translated-support condition.
- [Residual Cartier and full-support compatibility](frameworks/chow-realization/index.md#residual-cartier-models-and-full-support-compatibility),
  [repeated-source pairings](frameworks/chow-realization/index.md#repeated-source-pairings-and-linkage),
  and [marked residue coverage](arguments/torus/universal_first_moment_proof_boundary.md#residual-quartic-and-marked-rao-socle-coverage):
  locate the exact source, residual and linkage hypotheses.
- [Translation graph and projection geometry](frameworks/chow-realization/index.md#translation-graph-and-projection-geometry),
  [whole-cycle norms](frameworks/chow-realization/index.md#whole-cycle-norms-and-spectral-limits)
  and [group laws and endpoint parity](frameworks/chow-realization/index.md#group-laws-and-endpoint-parity):
  compare cusp descent, framed cuts, intrinsic precision, and spectral limits.
  The [complete endpoint account](frameworks/chow-realization/index.md#first-moment-and-endpoint-tests)
  remains available for synthesis.
- [Cross-framework source transfers](arguments/torus/actual_pair_to_chow_transfers.md#follow-the-same-pair-through-the-forgetful-maps),
  [geometric explanation](arguments/torus/geometry_of_translated_intersections.md)
  and [corpus synthesis](arguments/torus/universal_first_moment_corpus_review.md):
  compare what these constructions explain, and what remains independent.
- [Current realization bridges](frameworks/chow-realization/index.md#bridges)
  and [earlier strategic decisions](investigations/proof-audit/knowledge-gain-priorities.md#current-choice-and-reassessment):
  distinguish open research from established mathematical resources.

The detailed links and scope statements belong to these owners, not to a
second inventory in this index.

For local equation comparison and specialization use [conormal and actual
quartic symbols](arguments/quartic_specialization_and_symbols.md), the
[filtered equation defect](results/local_filtration_comparison_defect.md),
[normal Koszul cancellation](arguments/normal_koszul_cancellation.md),
[transverse specialization](arguments/transverse_specialization.md), and
[punctual defect and support](arguments/punctual_comparison_defects.md#statements-and-proofs).

For boundary reconstruction, see [degree bounds, finite-order counterexamples and distinct defects](arguments/torus/boundary_reconstruction_and_defects.md). The scoped positive and negative results do not settle arbitrary enriched diagrams or unrestricted STCI.
