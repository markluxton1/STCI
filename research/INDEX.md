# Intersections and multiple structures through the fixed quartic

Fix an algebraically closed field and the embedding
\(C_0=[s^4:s^3t:st^3:t^4]\subset\mathbf P^3\). Its unrestricted STCI status in
characteristic zero is **open**. Any defining pair in characteristic zero
would have both degrees at least five by the
[quartic carrier exclusion and factor reduction](results/quartic_carrier_exclusion.md).
The same curve has a [quartic carrier presentation in every positive characteristic](arguments/arithmetic/positive_characteristic_constructions.md).

A proper degree-\((a,b)\) pair through \(C_0\) gives the cycle
\([V(F,G)]=m[C_0]+R\), with \(ab=4m+\deg R\). Generic length,
exceptional contact, and the residual projective cycle play different
roles. Sole support is the case \(R=0\).

The selected universal first-moment question has a negative answer. An actual quartic–quintic CI has cycle \(3[C_+]+2[C_-]\) at marks \(1,-1\), so \(M_1=1\). The same integral equations specialize to \(5[C_0]\) in characteristic two. On the fixed quartic every entire translated mate is a power of the same quintic up to scalar and a multiple of the carrier equation. [Statement and proof](results/quartic_quintic_nonzero_first_moment.md)
In characteristic different from two, the entire translated mates of every quintic generator \(G+LF\) are powers of \(F\) up to scalar and a carrier multiple. [Endpoint contact proof](arguments/torus/quintic_endpoint_contact.md)

For current decisions and the remaining single-support question, see the [open mathematics](investigations/proof-audit/open-items.md) and [strategic reassessment](investigations/proof-audit/knowledge-gain-priorities.md#current-choice-and-reassessment). For the geometric comparison, see [what passes between the actual pair, its limits and its Chow images](arguments/torus/actual_pair_to_chow_transfers.md) and [how this affects the proof routes](arguments/torus/problem_framing_and_proof_routes.md). The [framework map](MAP.md) locates the individual approaches.
For the embedding itself, see the [fixed curve geometry](arguments/curve/fixed_quartic_geometry.md)
and [special plane and line sections](arguments/curve/special_plane_and_line_sections.md).
Find exact claims in the [catalog](CATALOG.md) and external sources in the
[shared literature](literature/README.md).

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

For a proposed moving family in any characteristic-zero bidegree, compare
its splitting and generic first-order motion with the [bounds imposed by
two homogeneous equations](results/torus_quotient_movement_bounds.md).

For actual equation support, the [two-product Jacobian criterion](results/jacobian_radical_support.md)
gives a compact characteristic-zero exact incidence. The
[fixed-depth incidence and residual-control theorem](results/fixed_depth_determinant_incidence.md)
explains why bounded containing-surface characteristic tests cannot replace
full source information, even on reduced CIs of normal integral carriers
in its stated large-degree range.

For pairs in the fixed Chow-polytope fiber, start with the
[Chow realization framework](frameworks/chow-realization/index.md).
It routes to the [exact reduced and repeated-cycle
criteria](frameworks/chow-realization/index.md#fiber-geometry-and-recognition-tools),
[trace and endpoint tests](frameworks/chow-realization/index.md#first-moment-and-endpoint-tests),
and [arrangement families and open realization
questions](frameworks/chow-realization/index.md#bridges).

The [cycle/scheme residue comparison](arguments/torus/residue_cycle_and_scheme.md)
and [mixed residue tower](arguments/torus/residue_moments_and_joint_spectrum.md)
distinguish full paired cycle recovery from recovery of embedded multiplication.
The [first-jet source gate](arguments/torus/first_jet_source_compatibility.md)
and [second-layer response](arguments/torus/second_layer_source_compatibility.md)
give exact restrictions on prescribed first jets, while suitable containing
pairs at every regular binary center in degrees at least five realize
arbitrary source residue with the specified low trace values. Full
translated-cycle support remains additional information. The
[cross-framework synthesis](arguments/torus/universal_first_moment_corpus_review.md)
compares those source tests with the explicit entire translated example.
For the cycle base itself see the [symmetric-power product isomorphism](arguments/torus/marked_chow_configuration_boundary.md#the-product-chow-image-is-the-symmetric-power);
for the [invariant quartic spectral image and its three-mark extension](arguments/torus/invariant_quartic_spectral_image.md) and [quartic–quintic orbits](arguments/torus/chow_quintic_mate_partitions.md#4-recovering-the-paired-arrangement-from-the-spectrum), see the corresponding proofs.

For schemes sharing a polynomial, use the
[full-Chow classification by generic ideals and point defects](arguments/torus/full_chow_scheme_fibers.md)
and the [spectral fibers, including their nilpotent structure](arguments/torus/spectral_chow_fibers.md).
The latter separates the choice of a full cycle over a fixed spectrum from
the choice of an embedded scheme over that cycle.
For the actual CI schemes within them, use the
[constructive recognition tests](arguments/torus/chow_fiber_ci_recognition.md)
and [complete scheme-fiber classification for total multiplicity at most four](arguments/torus/low_degree_ci_chow_fibers.md).
For the remaining full-support and marked-jet implications, use the
[focused literature and repository review](literature/full_support_compatibility_review.md),
including exact remainder models and the residual-plane boundary comparison.
For the all-cases cusp formulation on a surface, use the
[intermediate carrier and actual finite correspondence](arguments/torus/quadric_residual_cartier_geometry.md).
The [cuspidal-family coverage map](investigations/dec01-cuspidal-family/coverage-and-second-pass.md)
connects the relative invariant mate chart and crossed-carrier
investigation to the later actual-source proofs.
For the [sign-cross residue and moving-root correction](arguments/torus/crossed_endpoint_residue_geometry.md)
and [inversion-twisted residual families](arguments/torus/inversion_twisted_crosses.md),
start with the distinction in the
[geometric synthesis](arguments/torus/geometry_of_translated_intersections.md#crossed-residue-is-not-a-carrier-correction).
For the distinction between the cusp norm and the full quadric family,
use the [pencil descent and moving-cut comparison](arguments/torus/spectral_cusp_pencil_descent.md).
For the map from the full pencil graph and the gluing of its fixed
endpoint sections, use the [two-endpoint contraction](arguments/torus/spectral_cusp_endpoint_contraction.md).
For weighted deletion, actual residuals and cusp specialization,
see [subcycle linkage](arguments/torus/spectral_subcycle_linkage.md).
For the actual ramified determinant and its normalized divisors, see
[ramified slice and endpoint divisors](arguments/torus/ramified_slice_norm_and_endpoint_divisors.md).
For the disjoint blowup model, weighted longitudinal cuts and the
original endpoint frames, see the
[separated longitudinal cut](arguments/torus/separated_longitudinal_cusp_cut.md).
For first-order transport of the distinguished factor through the
actual image, see the [spectral shear test](arguments/torus/factorable_frame_shear.md).
For the framed jet determined by the full cuts and the
one-end symmetry criterion, see the [embedded endpoint frames](arguments/torus/two_endpoint_cut_frames.md).
For vanishing through thickness \(\ell\) when the cuts are jointly
exchanged, see [matched endpoint exchange](arguments/torus/matched_endpoint_exchange.md).
For the sharper order determined by cuts of eigen-equations, see
[intrinsic eigen-cut precision](arguments/torus/intrinsic_eigen_cut_precision.md).
For the pole at spectral infinity, the framed norm and the passage
from nodal multiplication to cusp addition, see
[spectral pole and addition](arguments/torus/spectral_cusp_pole_and_addition.md).
For the same line section on smooth elliptic, nodal and cuspidal cubics and
its lift to a family of space curves, see [the Weierstrass comparison](arguments/torus/elliptic_line_and_translated_quartics.md).
Its [carrier restriction](arguments/torus/elliptic_line_carrier_restriction.md)
and [linked endpoint limits](arguments/torus/elliptic_line_residual_specialization.md)
explain the divisor relation and the embedded defects. The separate
[residual conic argument](arguments/torus/two_support_residual_conics.md)
locates the remaining entire quartic–quintic question.
For torsion through coalescence, including the comparison with both
marks moving, see [framed norm torsion](arguments/torus/framed_norm_torsion_coalescence.md).
For framed cusp vanishing with both physical endpoints fixed, see
the [middle-coordinate reflection](arguments/torus/framed_cusp_middle_reflection.md).
For reflections confined to the full nilpotent endpoint schemes
over the first-order pencil, see [nilpotent endpoint reflections](arguments/torus/nilpotent_endpoint_reflections.md).
For a direct endpoint calculation on the pair without local
involutions, see [mixed Jacobian transfer](arguments/torus/endpoint_jacobian_transfer.md).
For an equation-forcing range with mixed multiplicities, see the
[paired residual endpoint bound](arguments/torus/paired_residual_endpoint_bound.md).
The [paired conormal estimate](arguments/torus/paired_conormal_endpoint_separation.md)
strengthens its uniform bound and gives weighted separators for mixed residual marks.
The [tilted endpoint jets](arguments/torus/tilted_endpoint_conormal_jets.md)
give further forcing when the two sets of coefficient conditions couple.
For source variation at fixed Chow cycle, see the
[strict graph gap](arguments/torus/strict_cusp_graph_gap.md).
For the varying quadric restrictions, start at the
[normal-motion residue image](arguments/torus/normal_motion_endpoint_restriction.md)
and [higher-order attachment](arguments/torus/quadric_higher_order_attachment.md).

For local equation comparison and specialization use [conormal and actual
quartic symbols](arguments/quartic_specialization_and_symbols.md), the
[filtered equation defect](results/local_filtration_comparison_defect.md),
[normal Koszul cancellation](arguments/normal_koszul_cancellation.md),
[transverse specialization](arguments/transverse_specialization.md), and
[punctual defect and support](arguments/punctual_comparison_defects.md#statements-and-proofs).

For boundary reconstruction, see [degree bounds, finite-order counterexamples and distinct defects](arguments/torus/boundary_reconstruction_and_defects.md). The scoped positive and negative results do not settle arbitrary enriched diagrams or unrestricted STCI.
