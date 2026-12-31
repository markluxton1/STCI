---
id: STCI-F-0010
type: framework
title: Chow cycles and realization by two homogeneous equations
status: in_use
scope: "#scope"
bridges: "#bridges"
relations:
  - kind: uses
    from: [STCI-R-0074, STCI-R-0079, STCI-R-0082, STCI-R-0083, STCI-R-0084, STCI-R-0086, STCI-R-0087, STCI-R-0088, STCI-R-0089, STCI-R-0090, STCI-R-0091]
    to: [STCI-F-0010]
    at: "#scope"
  - kind: uses
    from: [STCI-R-0118, STCI-R-0147]
    to: [STCI-F-0010]
    at: "#current-question-and-coordinate-hierarchy"
---
# Chow cycles and realization by two homogeneous equations

## Current research direction

### Current question and coordinate hierarchy

The current inquiry asks which weighted arrangements two homogeneous
equations realize. The [earlier post-UM1 reassessment](../../investigations/proof-audit/knowledge-gain-priorities.md#current-choice-and-reassessment)
compares recovery of a cycle with restrictions on its realization.
The [earlier unrestricted roadmap](../../investigations/proof-audit/unrestricted-roadmap.md)
asks how the linked residual meets the quartic, which depends on
the embedded scheme.
Start with the [opposite marks of a quartic–quintic pair](../../arguments/torus/chow_quintic_mate_partitions.md#4-recovering-the-paired-arrangement-from-the-spectrum),
the [inverse spectral theorem on quartic carriers](../../results/quartic_spectral_inverse.md),
and [endpoint contact for the quintic generators](../../arguments/torus/quintic_endpoint_contact.md).
The [transverse Chow coefficient bound](../../arguments/torus/residue_moments_and_joint_spectrum.md#a-degree-bound-for-recovering-paired-marks-from-chow-polars)
also applies to repeated marks in higher degrees. For two sextics
whose entire translated cycle has one spectral mark, the
[ruling pencil and residual norm](../../results/sextic_single_spectral_quadric.md)
force the reduced support to be a single quartic.

In arbitrary degrees the [orbit endpoint interpolation test](../../arguments/torus/orbit_endpoint_interpolation.md)
decides which multiplicities in an auxiliary balanced intersection survive
as an actual subcycle. The [homogeneous constraints](../../arguments/torus/orbit_mark_forcing.md)
can force support outside a proposed list. Whether every entire translated
CI with nonzero moment admits some nonempty balanced subcycle remains open.

Take the homogeneous Chow polynomial as the primary coordinate
\[
 [R_Z]=[\prod_i R_{C_i}^{n_i}]\in\mathbf P H^0(\operatorname{Gr}(2,4),\mathcal O(4m)).
\]
The paired polynomial presents the cycle. Its binary spectral projection
can lose the pairing. Use the torus action on Chow forms for weights
and equivariant limits. The transverse parameters below identify the
family and translate the earlier formulas.

Compare the images and fibers of the marked forgetful maps with
actual CI realization, especially at collisions. Forgetting labels
gives subcycle correspondences. Begin with the [marked forgetful geometry](../../arguments/torus/marked_arrangement_forgetful_geometry.md), [marked boundary](../../arguments/torus/marked_chow_configuration_boundary.md), [relative projectivities](../../arguments/torus/transverse_chow_product_models.md#relative-projectivities-and-moving-joining-line-surfaces) and [proof boundary](../../arguments/torus/universal_first_moment_proof_boundary.md).

The homogeneous spectral coefficient \(h_1=[A^{m-1}B]\mathcal H_\sigma\)
defines the balanced locus, with \(M_1=-h_1/h_0\) on the translated
interior. [STCI-R-0089](../../results/quartic_quintic_nonzero_first_moment.md)
refutes UM1 in characteristic zero. Its proper \((4,5)\) pair has entire
cycle \(3[C_+]+2[C_-]\) at spectral marks \(+1,-1\), so \(M_1=1\) and
\(h_1\ne0\). The [complete (4,5) cycle classification](../../results/quartic_quintic_cycle_image.md) excludes the residual \((4,1)\) candidate by liaison, balanced conormal rigidity and marked Cartier parity. The actual characteristic-zero image is the diagonal orbit of the \((3,2)\) cycle. Its [proper-CI fiber and both forgetful maps](../../results/quartic_quintic_ideal_fiber.md#geometry-of-the-fiber) have an explicit description. One nonzero parameter moves the ideal over a fixed full Chow form, and a second moves its paired Chow factors over a fixed spectrum. Whether the fixed curve \(C_0\) is a set-theoretic complete intersection in unrestricted degrees remains open.
Keep the homogeneous factors and all six Plücker coordinates in the
[homogeneous invariant ring and classical quartic](../../arguments/torus/chow_section_spectral_geometry.md#homogeneous-intrinsic-invariants-and-the-classical-chow-factor).

### Carrier and boundary comparisons

The fixed quartic is rational. Genus one enters through the divisor \(D\)
of weighted spectral marks on the marked cusp \(E\). Its class
\([D-mO]\in\operatorname{Pic}^0(E)\simeq\mathbf G_a\) has coordinate
\(M_1\). For the reversed quartic family a finite map from \(E\) to a
plane section of the carrier pulls the actual mate back to a function
with divisor \(D-mO\), in every mate degree. In characteristic zero the R-0089 class and every positive multiple are
nonzero. Over a field of characteristic \(p>0\), multiplication by \(p\)
kills the additive class. The pullback
description gives a balance mechanism on its specified carrier family.
[Actual-mate restriction](../../arguments/torus/elliptic_line_carrier_restriction.md#restricting-an-actual-mate-to-the-spectral-cusp)

The [common ambient translation quotient of marked configurations](../../arguments/torus/marked_ambient_quotient_fans.md) supplies relative open-torus coordinates and a two-label coarse fan comparison; it does not resolve interior collisions or recover nilpotent multiplication. The [longitudinal cover comparison](../../arguments/torus/longitudinal_parameter_and_one_sided_covers.md) retains embedded transverse ideals and gives necessary ramification and splitting tests for actual singleton sources. The [sheet-descent continuation](../../arguments/torus/longitudinal_recurrence_and_sheet_descent.md) uses both homogeneous rows; [low-degree recovery](../../arguments/torus/singleton_degree_reduction_and_plane_units.md) then tests plane-curve and unit freedom without a general global degree reduction.

For individual orbits the [rank-two toric Hilbert resolution](../../arguments/torus/single_orbit_hilbert_surface.md) gives a graded flat universal ideal over the ten-ray refinement, explicit boundary ideals and the split equation bundles over the quadric pencil. It is not a moduli space of arbitrary primary multiples. The [free-mark four-label tower](../../arguments/torus/free_mark_chain_tower.md) compares auxiliary marked chains with the individual Chow factors; the deletion morphisms do not preserve actual CI realization or resolve embedded collisions.

In characteristic zero the [product Chow image is the symmetric power of the single-orbit Chow surface](../../arguments/torus/marked_chow_configuration_boundary.md#the-product-chow-image-is-the-symmetric-power), including repeated and boundary factors. This supplies the cycle base for comparing forgetful maps with the actual CI source. The [general geometric program](../../investigations/proof-audit/knowledge-gain-priorities.md#general-geometric-program-and-useful-examples-within-kg02) connected the moduli spaces, forgetful maps and realization locus in the UM1 investigation. Its examples tested constructions and isolated behavior at particular collisions.

The [actual paired cubic markings](../../arguments/torus/marked_pencil_test_curves.md)
give fixed-arrangement maps to stable pointed curves and translate contact
lengths into degrees of cross-ratio maps. The [stable test-curve pullback](../../arguments/torus/stable_marked_test_curve_pullback.md)
is hübsch over an already hübsch base with a classifying map to the
genus-zero moduli space; there are explicit framed auxiliary opens.
This does not establish an intrinsic hübsch compactification of the
whole actual CI locus or log-smooth deletion of entire translates.

The [geometric synthesis](../../arguments/torus/geometry_of_translated_intersections.md)
distinguishes the extension of the ambient coordinate algebra from the
extension of the marked section on the cusp or the endpoint planes.
The known vanishing proofs explain why that section extends under their
respective carrier, symmetry or linkage hypotheses.

The [sign-cross and branch comparison](../../arguments/torus/crossed_endpoint_residue_geometry.md)
places the mixed residue on the whole endpoint plane and distinguishes
it from an exceptional carrier correction. The
[inversion-twist comparison](../../arguments/torus/inversion_twisted_crosses.md)
and [translated splitting test](../../arguments/torus/actual_ci_chow_deformation_geometry.md#the-fixed-chow-point-does-not-determine-liftable-translated-splittings)
give two ways the actual equations retain information invisible at a
fixed Chow point. The scoped balance results and their hypotheses are
recorded in the [proof boundary](../../arguments/torus/universal_first_moment_proof_boundary.md).

The [ordinary blowup dictionary](../../arguments/torus/separated_longitudinal_cusp_cut.md#an-ordinary-blowup-model-of-the-separated-scheme)
and the [marked conductor gluing](../../arguments/torus/tropical_thickenings_and_endpoint_duality.md#functions-marked-actions-and-tangent-data-in-the-gluing-diagram)
retain the actual separated algebra and its contraction at both ends.
The [first-order characteristic comparison](../../arguments/torus/relative_tropical_spectral_limits.md#the-tangent-vector-and-the-characteristic-equation)
identifies the weighted spectral data on this modification. For the
boundary of the spectral configurations themselves, the
[two-heavy-mark and difference models](../../arguments/torus/fixed_endpoint_tropical_forgetful_fibers.md#balance-on-the-chain-with-two-heavy-endpoints)
compactify different amounts of marked data and give a paired forgetful
map on the distinct-character open. Extending actual source data and
their gluing to such a boundary remains a separate realization question.

For scoped retrieval of this account, choose the relevant topic: [Longitudinal pencils and intrinsic limits](#longitudinal-pencils-and-intrinsic-limits); [Translation graph and projection geometry](#translation-graph-and-projection-geometry); [Residual Cartier models and full-support compatibility](#residual-cartier-models-and-full-support-compatibility); [Jet compatibility and toric boundary controls](#jet-compatibility-and-toric-boundary-controls); [Mixed residues and fixed-cycle source deformation](#mixed-residues-and-fixed-cycle-source-deformation); [Repeated-source pairings and linkage](#repeated-source-pairings-and-linkage); [Whole-cycle norms and spectral limits](#whole-cycle-norms-and-spectral-limits); [Group laws and endpoint parity](#group-laws-and-endpoint-parity).

### Actual invariant limits and Hilbert boundaries

The [two sextic–octic collision controls](../../arguments/torus/translated_quadric_collision_controls.md#3-two-exact-sexticoctic-controls) exhibit distinct reduced curves on a joined quadric and, separately, an actual CI-compatible double branch lying inside that quadric. The [matched collision comparisons](../../arguments/torus/translated_quadric_collision_controls.md#5-matched-branches-versus-matched-hilbert-polynomial) distinguish cycle, ribbon direction, and endpoint gluing. Neither control tests unrestricted singleton realization.

The [invariant degree-type classification](../../arguments/torus/invariant_translated_cycle_degree_types.md) gives the exact degree pairs admitting an invariant CI ideal with entire translated cycle, with reduced realizations. The distinction between this existence classification and invariance of a full limit or pure hull is essential.

The [historical research queue](../../investigations/proof-audit/knowledge-gain-priorities.md#current-choice-and-reassessment)
compares source-imposed relations on the actual realization image. The
fixed-cycle boundary investigation supplies a complementary control:
[deformation to an invariant ideal](../../arguments/torus/chow_source_parameter_geometry.md#deforming-to-an-invariant-boundary-and-preserving-the-coefficient)
inside a fixed Chow fiber, without requiring an invariant original CI.
The longitudinal limits preserve the entire Chow point and hence
\(h_1\). An invariant ACM **pure hull** is already enough to compute
its vanishing, even when the full limit is non-CI and has embedded
points. The nonzero moment of R-0089 is preserved by these limits. Each
invariant pure hull of that source must therefore be non-ACM. The
section-parity defect records part of the marked multiplication of
such hulls.
The [specialization head comparison](../../arguments/normal-geometry/source_specialization_and_linkage.md#the-section-defect-head-survives-endpoint-removal)
identifies its actual-family source under the full-fiber saturation
hypothesis. A [free multiplication filtration](../../arguments/torus/chow_section_parity_defect.md#4-a-multiplication-filtration-is-sufficient)
is sufficient even with mixed signs and nonzero defect. Its explicit
strictness control is not a possible CI boundary. The
[natural lift of the Rao filtration](../../arguments/normal-geometry/source_specialization_and_linkage.md#why-lifting-the-rao-filtration-cannot-give-a-free-flag)
cannot give such a free flag: every proper lifted stage is nonfree
and its reflexive hull is all of \(N\). A different free flag only
[to first order](../../arguments/torus/chow_section_parity_defect.md#5-only-the-first-order-pairing-needs-to-vanish)
forces balance under its cross-pairing hypothesis. R-0089 supplies an
actual source whose moment-preserving limits cannot satisfy a general
criterion of that kind. The
[selected-block family](../../arguments/torus/intrinsic_limits_linked_rao_defects.md)
has two non-ACM pure hulls even at zero moment.
The [actual flat transform](../../arguments/torus/chow_hilbert_source_geometry.md#5-a-flat-transform-retaining-the-actual-degeneration)
supplies a finite-flat cyclic model on a modified base without requiring
an ACM pure hull. It retains the full Rees source and unchanged moment.
The trace two-form of R-0089 is nonzero on the original projection base.
The [marked inverse-duality map](../../arguments/torus/chow_flat_transform_marked_duality.md)
is additional structure supplied by the actual equations. Its explicit
quartic comparison separates degeneration of the equation marking from
loss of Gorensteinness: the residue pole and Jacobian zero cancel even
on a CI flat transform. The extra numerator order already fails on a
balanced actual source.

## Scope

For positive degrees \(a,b\) with \(ab=4m\), study the image of actual
proper homogeneous pairs \((F_a,G_b)\) whose **entire fundamental cycle**
is \(\sum_i n_i[C_{[w_i:u_i:v_i]}]\), where
\(C_{[w:u:v]}=[ws^4:ws^3t:ust^3:vt^4]\), \(wuv\ne0\), and \(\sum_i n_i=m\). Older formulas with \(C_{u,v}\) use the representative \(w=1\).
Over an algebraically closed field of any characteristic, the [full
Chow-polytope theorem](../../results/chow_polytope_rigidity.md) identifies
these cycles by equality with \(mP_{C_0}\) in the full, unshifted column-weight
lattice. The cycle space consists of unordered products of the corresponding degree-four component Chow forms.
The point \(m[C_0]\) represents the characteristic-zero STCI target.
The realization question also asks which other cycles occur, which embedded
schemes lift them, and what happens to those schemes in flat families.

Keep the source-to-cycle map and the [classical Chow restriction and spectral geometry](../../arguments/torus/chow_section_spectral_geometry.md) in view. Actual homogeneous equations define an embedded CI, which has a fundamental cycle and its classical Chow form. Restricting to the plane through one fixed point of the first axis and the entire second axis, and removing the fixed endpoint contribution, gives the residual zero-cycle Chow polynomial
\(\mathcal C_\sigma(X,Y,W)=\prod_i(w_iX+u_iY+v_iW)^{n_i}\), which records the cycle.
The homogeneous specialization
\[
 \mathcal H_\sigma(A,B)=\mathcal C_\sigma(0,-B,A)
 =\prod_i(v_i A-u_i B)^{n_i}
\]
records the weighted divisor in the quadric pencil \([u:v]\mapsto V(vx_1x_2-ux_0x_3)\). It is the Chow form of the projection of the residual zero-cycle onto the second axis. Use it as a spectral projection of the full paired Chow coordinates. Each root gives a quadric carrier; it does not determine a curve. The ternary form recovers the full paired cycle on the translated-family interior. The [Gelfand–MacPherson and projected-collision comparison](../../arguments/torus/chow_projection_collision_transfer.md) supplies established projective-quotient contraction/deletion morphisms, explains why full-point FM and projected-root FM need different collision data, and splits the ambient centered locus off as a translation fiber in the affine FM model. Above a repeated cycle,
even the full paired polynomial leaves the transverse algebra and its
longitudinal motion undetermined. The [embedded-quotient
framework](../embedded-torus-quotients/index.md) studies those algebras and
their endpoint images. The [global equation
framework](../global-equation-realization/index.md) studies extension to
the same two sections throughout projective space. This spectrum is distinct
from the Picard-torsion roots in [normal
geometry](../spectral-roots/index.md).

The [homogeneous-coordinate conversation coverage map](../../arguments/torus/chow_homogeneous_endpoint_conversation_coverage.md) records the full development through the [crossed endpoint filtrations and simultaneous liaison](../../arguments/torus/chow_endpoint_plane_filtrations.md) and [spectral Sylvester module and cores](../../arguments/torus/chow_endpoint_spectral_module_and_cores.md). The actual Sylvester module retains embedded data. The two endpoint families jointly recover the degree-\(a\) generator space precisely when the stated liaison cohomology vanishes, equivalently when the two core conditions leave no additional sections. Independent correctness review reconstructed these source-recovery and core applications at the scope recorded by their proof owners.

The [November 30 stopping decision](../../arguments/torus/chow_endpoint_spectral_module_and_cores.md#8-research-assessment-and-stopping-point-november-30)
parks repeated calculations recovering the separate-residue criterion.
The cusp and endpoint tests detect the same scalar; R-0089 shows that
the equations need not make it vanish.

## Fiber geometry and recognition tools

[Paired cycle recognition](../../arguments/torus/paired_cycle_recognition.md) separates actual fibers, projected tests, cut lengths and provisional closure claims.

The results below describe which data the source and cycle maps retain.
The first coefficient is fixed on every spectral fiber. The other
coordinates and the embedded scheme can vary within that fiber.

The [full-Chow fiber classification](../../arguments/torus/full_chow_scheme_fibers.md)
describes every embedded scheme over a fixed cycle by its generic primary
ideals, their unique pure contraction, and a finite-length quotient of that
pure ideal. It includes the complete conormal-quotient classification of
pure doubles of a smooth translated quartic. The
[spectral fiber classification](../../arguments/torus/spectral_chow_fibers.md)
adds the cycle choices: over roots of multiplicities \(m_j\), its reduced
cycle fiber is \(\prod_j\operatorname{Sym}^{m_j}\mathbf G_m\), while the
actual symmetric-power fiber has coinvariant nilpotents and generic
multiplicity \(\prod_jm_j!\). These parameter-space nilpotents do not mean
that the corresponding quartics coincide or that their union is nonreduced.
Global homogeneous two-generation is a further condition on the pure ideal.

For a specified pure lift, the
[central-length and socle test](../../arguments/torus/chow_fiber_ci_recognition.md)
decides that condition and constructs its equations: the graded Artin
reduction at the fixed disjoint line must have length \(4m\) and socle
dimension one. R-0089 satisfies both tests with \(h_1\ne0\). Its
rank-twenty Hilbert family pulls the symplectic form back to
\(2\,dz\wedge dw\). [The two-support lift](../../arguments/torus/chow_hilbert_symplectic_form.md#3-the-additional-full-support-condition)
The [Hilbert-image comparison](../../arguments/torus/chow_hilbert_source_geometry.md#4-why-a-hypothetical-lift-need-not-be-a-symplectic-resolution)
separates a nonzero-moment lift from a birational symplectic resolution.
The [explicit CI fibers for \(m\le4\)](../../arguments/torus/low_degree_ci_chow_fibers.md)
classify actual schemes, including uniqueness over the cubic-cycle families
and the invariant/exceptional quartic fibers. After removing its common
scaling parameter, the invariant quartic source is a double cover of the
centered spectral coefficient space, with branches exchanged by coordinate
reversal. Its ramification is different from spectral-root collision.

The [apolar realization criterion on fixed marks](../../arguments/torus/marked_apolar_realization.md)
starts earlier than this central-length test. It provides a bounded
projective space of twisted dualizing sections on a fixed union of fat
curves, with generic cyclic-rank caps and central catalecticant rank.
Equality forces the actual global free quotient. For simple and double
marks the local caps are automatic; for higher multiplicities the
nonlinear rank conditions remain essential. The opposite-pair control
recovers the known \(3+2\) and excludes \(4+1\) despite the same central
pencil. Its residue vector gives the logarithmic hyperplane, not an
identification of the log configuration space with embedded ideals.

[R-0161](../../results/marked_jacobian_character.md) recognizes a
weighted cycle on a proper pair by Jacobian trace components; its
compression describes log zeros, not nilpotents.
[R-0162](../../results/common_collision_restrictions.md) tests one common
mate across detected collision factors and separates same-spectrum
reduced arrangements, in all bidegrees. [Actual smoothing](../../arguments/torus/actual_collision_smoothing.md)
removes triple concurrences while retaining a framed chord condition.
Cut lengths need not equal cycle lengths; singleton log degree is zero.

For one mark, the [exact inverse-system triangles](../../arguments/torus/singleton_weight_availability.md) describe the available longitudinal functionals; the [extreme-weight rank bounds R-0157](../../results/singleton_extremal_loewy_bounds.md) constrain actual realization and strengthen the Loewy budget. The [explicit two-cut discrepancy R-0160](../../results/singleton_determinant_cut_defect.md) identifies the middle determinant section with the degree-one Rao defect through the same perfect pairing. It is automatic at a rank-successful tuple, not an extra singleton obstruction. The [occupied-quadric partition budget R-0165](../../results/occupied_quadric_layer_budget.md) constrains every positive Jordan width; [R-0167](../../results/occupied_quadric_residual_linkage.md) links residual ideals on that quadric, and [R-0166](../../results/one_block_residual_decrease_budget.md) imposes stronger conditions only in the one-block singleton setting. These constrain actual sources, not the existence of a cycle-first solution.

For a reduced cycle, the CI would be reduced by purity, so its invariant
ideal gives actual weight eigenforms. [Weighted evaluation and the
coprime-pair gate](../../arguments/equations/chow_polytope_rigidity.md#realization-of-a-reduced-chow-matched-cycle)
are exact in this case. [Paired coefficient and moment
matrices](../../arguments/torus/transverse_chow_moment_realization.md#3-degreeweight-evaluation-maps-and-coefficient-determinants)
present the same containment spaces. For repeated cycles, evaluating
at the support does not recover the generic lengths.

In characteristic zero, the [full Chow
pullback](../../arguments/torus/full_transverse_chow_pullback_envelope.md)
and the lower-degree [quadric/cubic coefficient
chains](../../arguments/torus/weighted_chow_quadric_cubic_polarizations.md)
give homogeneous ideal memberships for the *same* unknown pair. The
[saturation and interpolation
theorem](../../arguments/torus/spectral_interpolation_and_polar_saturation.md)
explains why one full chain suffices on coordinate-saturated ideals.
Properness, boundary exclusion and the finite norm test are needed to
recognize exact multiplicities. A prescribed coefficient identity, or
membership in the canonical fat-point envelope on the torus, does not
provide homogeneous generators. Conversely, under its finite-pencil
hypotheses the [paired source
determinant](../../arguments/torus/chow_arrangement_moments.md#a-two-operator-determinant-recovers-the-full-transverse-chow-polynomial)
recovers the full paired polynomial of an actual translated CI. Its
order-\(j\) coefficient depends on source depth \(4j\); the coefficients
are regular on the resultant-nonzero source open.

The independent [two-translate sextic
criterion](../../arguments/torus/fixed_surface_restriction_lifts.md#a-two-translate-sextic-construction-criterion)
would construct sole support from an actual symmetric-carrier pair in one
of the surviving unequal multiplicity partitions. Existence of those
pairs remains open.

The [characteristic-zero quartic-pencil
classification](../../results/quartic_chow_pencil_classification.md)
gives a test for the full realization problem in \((4,4)\). Its exceptional
non-invariant orbit over \(2[C_{u,v}]+2[C_{u,-v}]\) lies outside the invariant
Chow closure and has [opposite full Hilbert
limits](../../arguments/torus/quartic_hilbert_chow_limits.md#chow-closure-and-full-opposite-limits)
with the same cycle and different embedded endpoints. In contrast, every
depressed quartic spectral polynomial with nonzero constant term occurs
on the invariant locus. Thus restrictions on the paired configurations can
persist when the spectral coefficients already fill the predicted open
hyperplane. See the [complete low-degree spectral
images](../../arguments/torus/chow_realization_moment_separation.md#13-complete-quadric-spectrum-projections-in-degrees-34-and-44).

## First moment and endpoint tests

For two prescribed pencils see [ratio matching and polynomial descent](../../arguments/torus/joint_endpoint_projection.md). The [sign interpolation argument](../../arguments/torus/orbit_positive_summand_bound.md#the-provisional-sign-comparison) requires overlap and remains provisional.

### Longitudinal pencils and intrinsic limits

The [longitudinal plane pencil](../../arguments/torus/longitudinal_plane_pencil_endpoints.md)
views a pair disjoint from the axis as a moving length-\(ab\) configuration.
It gives a joint endpoint test from the Koszul multiplication matrices and
explains why collapse at both ends forces a zero sum in every fiber while
allowing the mixed trace that records \(M_1\) for entire translated cycles.

The [selected-block CI family](../../arguments/torus/intrinsic_limits_linked_rao_defects.md)
has explicit full intrinsic limits. The two directions can share a
non-ACM pure hull with nonstandard Rao parity and have different finite
endpoint corrections at zero moment. The [marked cusp trace](../../arguments/torus/marked_cusp_trace_modules.md)
also distinguishes fixed-Chow source presentations. Ordinary
normalization pullback adds torsion carrying the opposite first jet,
and its torsion-free quotient retains the marked trace. The
[strict graph gap](../../arguments/torus/strict_cusp_graph_gap.md)
varies at fixed bidegree and cycle, and can stay constant when a shear
changes the moment. The open geometric question concerns source-imposed
relations on the marked multiplication of the quotient.

### Translation graph and projection geometry

For the [product of the two point projections](../../arguments/torus/actual_pair_to_chow_transfers.md#the-product-of-the-two-point-projections),
the first finite blowup modifies each endpoint but retains the punctured
embedded source. The [conductor restriction](../../arguments/torus/paired_endpoint_conductor_duality.md#4-compatibility-across-the-two-endpoints)
and [joint joining-line test](../../arguments/torus/paired_endpoint_conductor_line.md)
compare sections in complementary degrees and give conditional homogeneous
order constraints; neither can be read from the Chow cycle alone.


The [common translation graph](../../arguments/torus/spectral_translation_projection_graph.md)
places the marked tangent directions and the exceptional line marking
the spectral origin in the same pencil. A shift of the binomial quartet
changes the genus through one endpoint projection. The
[semigroup projection comparison](../../arguments/torus/semigroup_descent_projection_resultants.md)
returns the known first-jet residue, and the
[Newton defect](../../arguments/torus/toric_residue_newton_defect.md)
is presentation-dependent. The
[relative plane section](../../literature/cuspidal_periods_relative_classes.md#transferable-argument-2-relative-koszul-classes)
already reduces its supported relative class to the spectral moment
before pushforward.
On the [normalized invariant quartic-carrier chart](../../investigations/dec01-cuspidal-family/relative-conductor-realization-audit.md#4-actual-quartic-carrier-why-the-relative-zero-is-the-mate-fiber),
the realization scheme for degree-\(d\) mates of weight \(3d\) is the
zero scheme of a relative Picard class, including over nonreduced
coefficient bases. The common cusp quotient records the first descent
equation.
The [cuspidal-family coverage map](../../investigations/dec01-cuspidal-family/coverage-and-second-pass.md)
records the original comparison. R-0089 separates descent on that
carrier chart from arbitrary actual pairs. The
[exact crossed-parity incidence](../../arguments/torus/sign_source_controls.md#exact-translated-cycle-incidence-in-the-parity-family)
keeps the reduced support fixed throughout its translated locus.
For a cycle without a nonempty balanced subcycle, that reduced
parameter locus is finite.
The [quadric-pencil comparison](../../arguments/torus/spectral_cusp_pencil_descent.md)
shows that the full pencil and endpoint scheme can fail ordinary cusp
descent. Moving a carrier cut changes its norm by explicit fixed-point
evaluations. Cuts through the crossing give an all-pair ramified model
for the corrected aggregate norm.
The [fixed-cut identity](../../arguments/torus/ramified_slice_norm_and_endpoint_divisors.md)
identifies that normalized norm with \(\det(1-tA_H)\) for spectral
multiplication \(A_H\) on the actual affine plane section.
The ordered ruling class forces its
carrier function to have a nonzero normalized divisor on each generic
carrier component. The [two-endpoint contraction](../../arguments/torus/spectral_cusp_endpoint_contraction.md)
does give a map to the cusp. Its contact divisor depends on the actual
ideal and can have a nonzero period for a balanced Chow cycle.
The [residual endpoint bound](../../arguments/torus/paired_residual_endpoint_bound.md)
uses both endpoint attachments to force an original eigen-equation
for specified mixed multiplicities, and hence zero mixed norm jet.
The [separated longitudinal cut](../../arguments/torus/separated_longitudinal_cusp_cut.md)
gives the weighted spectral divisor on either strict endpoint cut.
The original endpoint ideals together with the pencil frames give
the weighted norm. The [paired conormal refinement](../../arguments/torus/paired_conormal_endpoint_separation.md)
uses the complementary conormal directions at the two ends to improve
the uniform eigen-equation bound.
The [embedded endpoint frames](../../arguments/torus/two_endpoint_cut_frames.md)
determine the first moment from the two complete static cuts and
force descent under a nontrivial scaling symmetry of one cut.
The [joint endpoint exchange](../../arguments/torus/matched_endpoint_exchange.md)
forces vanishing through the preserved thickness even when neither
individual plane cut has scaling symmetry.
The [middle-coordinate reflection](../../arguments/torus/framed_cusp_middle_reflection.md)
fixes both endpoints and forces vanishing from the same residue
without assuming the action preserves \(xy\).
The [first-order endpoint reflection](../../arguments/torus/nilpotent_endpoint_reflections.md)
can be confined to a single full nilpotent endpoint algebra
over the dual numbers, with the ordered residue and minor
retained. Actual examples distinguish bare and framed lifts.
The [mixed Jacobian transfer](../../arguments/torus/endpoint_jacobian_transfer.md)
can force local vanishing without an involution by comparing
the marked ambient minor through nested complete intersections.
For [intrinsic eigen-equations](../../arguments/torus/intrinsic_eigen_cut_precision.md),
thickness \(\ell\) determines \(3\ell-1\) moments.
The [single-factor shear](../../arguments/torus/factorable_frame_shear.md)
has no flat first-order image after blowdown for an actual
source. The [tilted conormal jets](../../arguments/torus/tilted_endpoint_conormal_jets.md)
use one coupled evaluation map to improve the separation range.

### Residual Cartier models and full-support compatibility

The [residual Cartier model](../../arguments/torus/quadric_residual_cartier_geometry.md)
keeps just the first cusp gap and admits a finite graph from every actual
source. Effective Cartierness of the weighted representative is equivalent
to zero moment. The [genus and flat-limit comparison](../../arguments/torus/spectral_carrier_genus_and_limits.md)
exhibits a jump of one and a compensating embedded point for those
representatives. The [relative formula](../../arguments/torus/spectral_carrier_genus_and_limits.md#the-relative-image-and-its-exact-base-change-defect) describes that correction as Tor on the balancing divisor, including at repeated roots, and compares it with the actual cusp order.
For R-0089 the pure weighted representative on the intermediate surface
fails effective Cartierness at the cusp.
The [subcycle linkage comparison](../../arguments/torus/spectral_subcycle_linkage.md) relates splitting the cycle, actual residual colons, and the conductor test for the linked dualizing frame.
The [full finite fiber criterion](../../results/full_fiber_descent_and_projection.md)
instead extracts the maximal complete pullback for a specified map.
Invariant equations give a finite flat trace-zero rectangle; selected
mixed weight rows need not recover the actual constant subscheme.
Actual reduced and mixed controls have no balanced divisor in the
quadric scheme image although their full cycle balances and their
natural graph retains a full fiber. This is not an obstruction to
arbitrary embedded subcycle linkage or a new nonzero-moment theorem.
The [middle-cubic bound](../../results/middle_cubic_fibers_and_balanced_detection.md) forces balance in the equality case and gives conditional full-fiber tests. Its nonzero-moment control shows that pure-power row selection can fail even after reducing the repeated first row. The grouped residue quotient and additive-compound criterion test prescribed sizes of balanced subcycles in an actual CI without proving their existence in the mixed nonzero-moment sector.
The [normal-motion restriction](../../arguments/torus/normal_motion_endpoint_restriction.md)
and [higher-order attachment](../../arguments/torus/quadric_higher_order_attachment.md)
retain different parts of the two original equation restrictions.
The image condition recovers zero moment as an equivalence. R-0089
has nonzero opposite endpoint residues and fails the one-sided lift
at the distinguished cut.

The [smooth-endpoint forcing criterion](../../results/smooth_endpoint_coefficient_roots.md) conditionally identifies the joint constant coefficient scheme with that of one actual surface. On a fixed quartic test line the gcd of the longitudinal rows recovers restricted local lengths. For a single mark on the fixed line in characteristic zero and degree d at least five, the missing semigroup degrees at the opposite endpoint bound the restricted length by d−3. Neither controls the whole moving algebra without further hypotheses.

The [bounded support and generic colength test](../../results/bounded_support_and_generic_colength.md) recovers k distinct marks using degrees through 3k (sharp on a common quadric), and prescribes the weighted cycle by local ranks plus properness and degree exhaustion. The local length test does not split longitudinal coefficients.

The [sharp generic generator degrees R-0186](../../results/sharp_arrangement_generator_bounds.md) hold for general reduced arrangements and the specified general common-slope jet model, with the finer table verified through total length nine. [R-0187](../../results/monogenic_transverse_graph_extension.md) gives conditional CRT graph coordinates and the fourth/fifth-layer residual-line control. [R-0188](../../results/five_mark_carrier_and_saturated_ideal.md) separates reduced five-mark common-carrier divisibility and saturated recovery from actual proper CI realization.

The [full-support compatibility test](../../arguments/torus/full_translated_support_compatibility.md)
uses a Jacobian-weighted squarefree spectral equation and the full
spectral--Jacobian identity, with exact finite coefficient conditions
depending on the degrees and number of allowed marks. The two-mark
\((4,5)\) pair satisfies these conditions with residue \(\Theta=2\), so
the residue lies outside the radical of their coefficient ideal on that
chart. For one allowed mark \(q\ne0\), the same equations give
\(\Theta=qab/2\) on the incidence. Proving vanishing there would require
proving emptiness. The full-support degree-eight control shows that even
the required degrees and signs of higher-multiplicity Tor classes leave
the marked first-jet residue undetermined.
[Exact source incidence and residue](../../arguments/torus/full_translated_support_compatibility.md#the-exact-source-incidence-and-the-nonzero-residue)

Its [complete remainder model](../../arguments/torus/full_translated_support_compatibility.md#removing-cofactors-without-discarding-compatibility)
removes auxiliary cofactors by a locally trivial affine bundle. The
[residual-approximation comparison](../../arguments/torus/full_translated_support_compatibility.md#which-residual-intersection-complex-applies)
supplies an exact complex for the actual sequence \((D,F,G)\), without
the CM hypothesis that fails for the natural enlarged ideal. Its
[explicit marked comparison](../../arguments/torus/marked_residual_complex_comparison.md)
retains the actual equation derivatives and central Tor defect. The
natural support homotopy detects only \(K_0P\), already zero by socle
degree. The mixed cofactor retains the marked residue, which can be
nonzero on the full source incidence.

### Jet compatibility and toric boundary controls

The reviewed [first-jet source gate](../../arguments/torus/first_jet_source_compatibility.md)
and [second-layer response theorem](../../arguments/torus/second_layer_source_compatibility.md)
distinguish restrictions on prescribed first jets from the image of all
source presentations. The quadratic response has rank two at powers of
independent linear forms and rank three at other regular binary centers.
Nevertheless, for every regular center and \(a,b\ge5\), suitable first and
second layers lift to actual containing pairs with arbitrary \(\Theta\),
the five specified low trace values and the leading Jacobian class. For
\(a,b\ge6\) they can have normal integral carriers and reduced residual
intersection. Their marked component has multiplicity one; they do not
impose the full translated cycle or a high-multiplicity sole-support stratum.

The [two-slot boundary control](../../arguments/torus/spectral_toric_boundary_jet_control.md#matching-all-five-low-trace-values-at-arbitrary-boundary-depth)
strengthens the comparison simultaneously: for any finite opposite block-action
boundary depth \(N\), suitable actual proper containing pairs in degree
\(D=4(2N+4)\) match a reduced translated CI at both boundaries and have
arbitrary \(\Theta\) while satisfying all five low trace targets and the
leading Jacobian class. Their residual components remain outside the translated
family. The degree grows with \(N\); exact growing-depth support criteria
and fixed-rank whole-support tests retain their scope.

### Mixed residues and fixed-cycle source deformation

The [mixed residue tower](../../arguments/torus/residue_moments_and_joint_spectrum.md)
recovers the full paired Chow cycle from the actual source, including at
spectral collisions where \((H,K)\) alone retains only a first moment in
each collision group. Separate marginals do not retain the pairing. The
[cycle/scheme comparison](../../arguments/torus/residue_cycle_and_scheme.md)
exhibits a flat actual \((8,8)\) family with fixed cycle and central binary
CI but changing generic nilpotent multiplication. Thus the symmetric-power
cycle base and even all its mixed moments leave genuine source-fiber data.
The perfect residue pairing together with actual multiplication remains
different from its Jacobian-weighted trace forms, whose radical is the
generic nilradical in characteristic zero.

The [endpoint-slope calculation](../../arguments/torus/residue_cycle_and_scheme.md#endpoint-slope-cyclicity-can-change-in-the-same-fixed-cycle-family)
sharpens this distinction: in that fixed-cycle \((8,8)\) family the slope's
minimal-polynomial degree changes from twelve to the full rank sixteen,
while its characteristic polynomial, central binary CI and first residue
stay fixed. Thus the endpoint cyclicity hypothesis is genuine embedded
source data even when the entire paired Chow cycle has been recovered.

The reviewed [actual-source deformation comparison](../../arguments/torus/actual_ci_chow_deformation_geometry.md)
now shows that this same fixed-cycle family has different images under the
full CI-to-Chow differential. Its explicit homogeneous tangent leaves the
reduced whole-translated incidence. At these sources the first-normal
equation layers vanish, so the first moment is stationary to first order;
its leading possible variation on translated arcs is the quadratic residue
of their first-layer variations. The [endpoint determinant factorization](../../arguments/torus/opposite_endpoint_moment_compatibility.md)
separates the moment from a cyclicity factor. Missing-coefficient evaluation
has ranks twelve and fifteen in that family, despite the fixed cycle.
The [quartic–quintic control](../../arguments/torus/opposite_endpoint_moment_compatibility.md#the-quarticquintic-counterexample-has-full-evaluation-rank)
has full evaluation rank five at both generic endpoints. Thus
\(D_1=M_1D_0\) can be nonzero on an actual CI's endpoint algebra.
The degree-\((8,8)\) [reduced Chow specialization](../../arguments/torus/actual_ci_chow_deformation_geometry.md#a-reduced-chow-approach-need-not-lift-through-the-embedded-source)
reaches that Chow point through the unsheared source. The non-invariant
embedded source cannot be a Hilbert limit of reduced translated
arrangements. For R-0089 the stronger cycle-level obstruction applies
also: the nonzero \(h_1\) excludes its Chow point from the closure of
balanced realized cycles on the translated interior. This includes the
cycles of reduced translated CIs and of sign-invariant translated CIs.
In the same bidegree the invariant and reduced entire-translated spectral
images are empty, so R-0089 also disproves universal same-degree inclusion
in their spectral closure.
[Spectral inclusion test](../../arguments/torus/spectral_closure_degree_tests.md#the-quarticquintic-counterexample-also-defeats-spectral-inclusion)

The [connected source/Chow synthesis](../../arguments/torus/chow_source_compatibility_synthesis.md)
relates the trace two-form to the marked jets, spectral Fitting modules,
and boundary norms. The \((4,5)\) counterexample has nonzero trace
two-form \(2\,dz\wedge dw\) despite exact translated support. Every
translated cycle has a punctured cyclic Hilbert lift. Extension through
the projection origin must still preserve coordinate generation and a
central binary CI.
The subsequent [relative first-jet theorem](../../arguments/torus/relative_chow_source_jets.md)
proves arbitrary base-change compatibility for the sign-invariant quotient's
first projection-normal layer. On actual proper-CI traits it separates
classes lost through Tor from new special-reduced-support classes. The
[quartic collision control](../../arguments/torus/relative_chow_collision_control.md)
follows the latter layer through linkage, its explicit quintic jet and
its spectral determinant. It restores the weight discarded by reduction
while the actual marked residue specializes unchanged.

Actual reduced quartic CIs can have equal marginal spectra but different
mixed residues; see the mixed-residue extraction route above and the
[paired source determinant](../../arguments/torus/chow_arrangement_moments.md#a-two-operator-determinant-recovers-the-full-transverse-chow-polynomial).
In the endpoint factorization, proportional root lengths transfer balance
from an independently derived depressed divisor; that input can fail for
actual sources, as R-0089 shows. See the
[opposite-endpoint moment comparison](../../arguments/torus/opposite_endpoint_moment_compatibility.md).

### Repeated-source pairings and linkage

The [marked repeated-source investigation](../../arguments/torus/marked_pairing_rao_socle.md)
now factors the square-zero determinant through signed Rao socles of the
entire reduced support. Missing signed pieces or a common cyclic module
force the marked pairing to vanish, even with nonzero residual cohomology.
The [jet-degree criterion](../../arguments/torus/marked_jet_degree_constraints.md)
uses actual nilpotence and central binary roots as a complementary test.
Combining the equation-space comparison with existing extreme-component
geometry gives a [proper invariant limit with the same entire cycle](../../results/quartic_three_support_vanishing.md)
in every mate degree for three or more quartic supports, with arbitrary
multiplicities. The theorem and the low-degree classification cover all
quartic sources with multiplicities at most two. The nonzero-moment
quartic witness has two supports and a triple component. The
[sign-linked projection-line argument](../../arguments/torus/marked_pairing_rao_socle.md#a-residual-cut-by-the-projection-line-forces-a-cyclic-pair)
also covers the whole simple/double range \(b\ge2a-2\), including
every such quintic source. At equality the two marked classes reduce
to a cyclic comparison on the auxiliary residual. The
[nonsplit self-linkage presentation](../../arguments/torus/self_linkage_spectral_pairing.md)
retains additional global data in the other all-double degrees.
Separately, the [complete-family comparison](../../arguments/torus/chow_source_parameter_geometry.md#extracting-a-square-from-a-complete-all-double-family)
recovers an actual lower-degree mate under hypotheses on the
source orbit. The [quintic support bound](../../arguments/torus/chow_source_parameter_geometry.md#a-quintic-generator-can-contain-at-most-four-supports)
then removes a proposed small-degree application: an actual quintic
has at most four distinct supports, so the simple/double quintic
locus is empty.

For the seven-support \((6,8)\) simple/double profile, the [coprime sign-conjugate link](../../arguments/torus/marked_pairing_rao_socle.md#the-auxiliary-plane-cut-dichotomy)
has general off-line length two with a Cartier line section and unit
plane ratio there, or length zero with one root where the line section
is non-Cartier and the ratio fails to extend. After [endpoint separation](../../arguments/torus/paired_conormal_endpoint_separation.md#five-reduced-residual-branches-in-type-68),
the remaining test is the even degree-two Rao socle-to-head image and
what the actual mate forces if the image survives.

The [higher-nilpotent pairing](../../arguments/torus/higher_nilpotent_marked_pairing.md)
identifies the annihilator cross-pairing with the Rao socle-to-head map,
strengthening square-zero tests and isolating the ambient row-transfer
condition for larger multiplicities. The
[first-loss complementary pairing](../../arguments/torus/first_loss_complementary_pairing.md)
uses a prescribed Jacobian class and recovers five leading quartic
multiples on the actual complementary equations. For arrangements
the shared fifth section requires common \(u_i^2/v_i\); the unweighted
class tests loss even at zero period. No additional UM1 coverage follows.
The [two-support carrier reduction](../../arguments/torus/two_support_quartic_source_reduction.md)
places nonzero-moment two-support quartic sources on three common-cubic
loci. In \((4,5)\) [residual conics](../../arguments/torus/two_support_residual_conics.md)
exclude all three exact one-character loci. R-0089 realizes the \((3,2)\)
weights on an overlap of two common-cubic loci. Its extreme intrinsic
quartic components each have a linear factor. On that fixed quartic,
the [full mate classification](../../results/quartic_quintic_nonzero_first_moment.md#all-mate-degrees-on-this-quartic)
gives exactly degrees \(5j\), with cycles \(3j[C_+]+2j[C_-]\) and
mate sections proportional to \(G^j\).

### Whole-cycle norms and spectral limits

The [general whole-cycle comparison](../../results/whole_cycle_cofactor_and_spectral_comparison.md)
now proves generic cofactor existence and fixed-mate uniqueness on integral
carriers regular at the support's generic points. Its exact extension
classes and the critical functional retain the marked products. The
first class is confined to the singular locus of the conjugate carrier
and can be nonzero on a balanced actual source. The second has a
fixed-twist Rao description by liaison. In R-0089 the marked row
functional evaluates to \(2\). The same scalar is the central residue of
\(J_{zw}\), with
\(qJ_{xy}=2J_{zw}\) regular even when \(q\) does not preserve the
annihilator lattice.
Characteristic polynomials retain the weighted cycle; the residual lift
and nilpotent multiplication still carry additional source information.

The reviewed [relative tropical spectral limit](../../arguments/torus/relative_tropical_spectral_limits.md) uses a Losev–Manin spectral forgetful fiber, a full dual probe on the paired Chow quotient, and a one-ray toric refinement preserving the binary polynomial under a common diagonal projective action. The unaugmented tropical arrangement and ordinary fixed Chow limit lose the trace condition; the augmented contracted matroid detects its vanishing exactly. The actual first-jet residue is unchanged by the action, and the resolved source-line cocycle is isotrivial. The [two-sided boundary jet control](../../arguments/torus/spectral_toric_boundary_jet_control.md) shows that the full initial ideals and arbitrarily deep finite boundary jets in the opposite block-action directions do not determine the source pairing uniformly in degree among proper containing pairs. These controls have residual support. The remaining question is whether exact support incidence supplies a new compatibility across the two-dimensional spectral-character kernel, beyond the existing intrinsic-torus framework, or whether a non-isotrivial source degeneration preserves the normalized coefficient. The stated toric and two-slot control calculations have independent correctness review.

The first moment \(M_1=\sum_i n_i u_i/v_i\) is nonzero on every
single-support cycle in characteristic zero. Its equality with half the
actual [first-jet residue](../../arguments/torus/spectral_jacobian_first_jet_bridge.md)
gives a necessary nonzero pairing for a hypothetical sole-support pair.
The proved balance cases include [specified one-generator coordinate cone
jets](../../arguments/torus/chow_trace_cone_jets.md), [sign-invariant ACM
ideals or a sign-eigen CI generator](../../results/chow_acm_parity_vanishing.md),
and [linkage criteria covering one double or one triple component with
simple companions in characteristic zero](../../results/chow_moment_residual_speciality.md).

The [ordinary carrier norm](../../arguments/torus/spectral_boundary_modulus.md#every-actual-pair-has-such-a-product-of-norms)
exists for every actual translated-cycle pair. The
[spectral pole and addition](../../arguments/torus/spectral_cusp_pole_and_addition.md)
read its first jet through the cusp differential and the divided difference
of a nodal gluing ratio. At spectral infinity its normalized expansion is
\(1-4M_1t+O(t^2)\), with \(t=1/q\). The norm of R-0089 has linear
coefficient \(-4\) and fails descent to \(k[[t^2,t^3]]\). The ordinary
principal-divisor relation still holds.

### Group laws and endpoint parity

One [Weierstrass line section](../../arguments/torus/elliptic_line_and_translated_quartics.md)
exhibits all three group laws on the same marked divisor family. Its
plane Picard relation holds everywhere, its spectra are centered on a
line of parameters, and its prescribed weighted triple is an entire CI
only at the origin. Two paths there have [different embedded endpoint lengths](../../arguments/torus/elliptic_line_endpoint_limits.md#the-flat-limit-on-the-nodal-arc)
with the same central Chow cycle.
The [framed torsion comparison](../../arguments/torus/framed_norm_torsion_coalescence.md)
identifies an exact two-moving-mark nodal identity arc with
ramification of the norm at spectral infinity on the same source.

[Section parity](../../arguments/torus/chow_section_parity_defect.md)
identifies a necessary defect for nonzero moment on an invariant pure hull.
The [conjugate-pair section hull](../../results/sign_symmetrized_source_defect.md)
expresses a related defect using the actual equations and their sign
transform. [Boundary section
cohomology](../../arguments/torus/boundary_section_cohomology.md)
excludes the exact diagonal endpoint models in types \((6,6)\) and
\((5,8)\). The marked multiplication and source maps remain to be controlled
in general. See the [proof
boundary](../../arguments/torus/universal_first_moment_proof_boundary.md)
and the [cross-framework
comparison](../../arguments/torus/universal_first_moment_corpus_review.md).

The [spectral forgetful collision-strata account](../../arguments/torus/spectral_forgetful_collision_strata.md) applies residual speciality to the spectral partition. A component with nonzero generic moment has collision excess at least three for \(b\ge6\), at least four for \(b\ge8\), and at least five for \(b\ge9\). The reduced \((6,6)\) spectral image has dimension at most six before scaling, so a universal hypersurface model is not justified. Whole support-block deletion and its algebraic collision compatibility retain the actual multiplicities. See the [conversation record](../../investigations/spectral-forgetful-chat/README.md).

The [quartet spectral and directional filtration account](../../arguments/torus/chow_spectral_directional_filtration.md) connects the finite multiplication algebra and symplectic pairing with the middle exceptional curve of the \(A_3\) quotient. It records why the CI Hilbert function alone does not force vanishing, why an actual torus limit can lose base flatness, and how simultaneous directional powers constrain the central binary ideal for sole support. Its follow-up identifies the outer nilpotent-layer bundles and a zero-moment multiplication-defect control. Further filtration work is parked pending a meaningful link to the moment.

For an already given Chow-matched proper CI in characteristic zero, the
[endpoint different](../../arguments/torus/chow_endpoint_different.md)
reads the number of distinct supports from finite jets of the actual
relative Jacobian. This concerns the original pair. A different endpoint
problem concerns the full ideals of torus limits, which can gain embedded
structure and generators. See [full torus
boundaries](../torus-supported-boundaries/index.md). The
[fixed-depth determinant control](../../results/fixed_depth_determinant_incidence.md)
shows why bounded lists of leading source tests have a residual-pair
comparison even for reduced CIs in its large-degree range. Its conclusion
concerns fixed depth and does not negate the exact full support tests.

## Bridges

**Repeated-cycle construction.** Lift the coefficient chain and norm to
one proper homogeneous pair, with control of the embedded structure at
both endpoints and no additional cycle. The [arrangement
investigation](../../investigations/chow-quotient-arrangement-bridge/index.md)
links the quotient fan, endpoint incidence and separated blowups.
[Reduced-union Hilbert strata and the individual-order
dictionary](../../results/arrangement_strata_and_orders.md)
give flat re-formed reduced unions on constant-polynomial strata and
section spaces for prescribed individual vanishing orders. The
[two endpoint evaluation filtrations](../../arguments/torus/arrangement_endpoint_delta.md#the-exact-two-endpoint-rank-formula)
compute the gluing lengths by finite rank tests on distinct markings.

The [actual determinant triple](../../arguments/torus/endpoint_determinant_triples.md) realizes these filtrations by full-scheme divisibility; the [paired endpoint compatibility R-0158](../../results/paired_log_adjoint_compatibility.md) distinguishes a homogeneous common lift from a log-adjoint common lift using a residual Rao module. When multiplicities are at most two, the extra common measurements vanish in the stated high orders. These tests retain the actual equations and do not recover a thickening from its labels alone.

The [embedded Jacobian endpoint cuts](../../results/embedded_jacobian_endpoint_cuts.md)
refine the full-support different to an active-branch lattice
filtration and identify the same moving Fitting scheme at both
ends. For the stated actual whole-translated CI and nonzero balanced tuple,
the embedded divided cut, active marked reduced union and twist d
determine the CI; abstract torsion does not. The
[Laurent adjoint criterion](../../results/laurent_determinant_gluing.md)
recovers every pole order and the residual attachment degree on
a simple label. It is not a condition on entirely repeated cycles.

The [homogeneous logarithmic adjoint lifts](../../results/homogeneous_logarithmic_adjoints.md)
retain the actual same two equations at ordinary and exceptional
net zeros and throughout the quadric pencil, with conditional
contact/gradient and opposite-pair tests. The [logarithmic zero scheme](../../results/logarithmic_zero_scheme_duality.md)
owns the stable residue pairing, log Kodaira–Spencer quotient and
trace discriminant, separate from actual CI incidence.

In the [reduced quartic case](../../arguments/torus/arrangement_strata_and_orders.md#2-intrinsic-endpoint-planarity-and-the-four-component-threshold),
nonvertical collinearity in both endpoint planes gives gluing lengths
\((18,18)\). For four distinct interior marks, collinearity in both planes
and absence of a common quadric characterize the reduced \((4,4)\) CI.
In the affine line equations this is the condition that both lines avoid
their toric vertex \([1:0:0]\). A reduced CI
arrangement with at least five components must be nonplanar at an endpoint,
so the [dual-planar Rees
models](../../arguments/torus/relative_arrangement_blowup_family.md#8-a-higher-m-planar-locus-and-a-rigidity-threshold)
do not cover those arrangements. General Rees specialization, flat
collision lifts and joint intersection lengths require additional arguments.

For a specified pure embedded lift, the [filtered endpoint section test](../../arguments/torus/endpoint_plane_section_ci_test.md#the-finite-algebra-and-the-test)
recognizes global homogeneous CI using the whole length-\(4m\) cut and
the Euler characteristic of the curve. The moving-plane [joint liaison
comparison](../../arguments/torus/chow_endpoint_plane_filtrations.md#7-simultaneous-blowup-one-liaison-problem-for-both-endpoints)
instead measures equation-recovery ambiguity for an actual pair using
the length-\(3m\) endpoint pieces in the two pencils. The filtered test
is pointwise on embedded lifts. The uniform problem is to constrain those
schemes and their compatibility with one pair of global equations over a
prescribed weighted arrangement.

**Actual image and single support.** The \((4,5)\) witness lies outside
the balanced locus. The single-support points still require a separate
realization test using the same two equations. The
[proof boundary](../../arguments/torus/universal_first_moment_proof_boundary.md)
records the remaining scopes of the vanishing arguments.

The [trace and simultaneous-projection
investigation](../../investigations/trace-residue-projection-geometry/index.md)
compares the Jacobian data of the same two equations in complementary
projections. Its quartic control has nonzero central residue despite the
tested first-order congruences but also has residual support. R-0089 is
a full translated-cycle witness with nonzero central residue.

The provisional [cycle-first coefficient synthesis](../../arguments/torus/transverse_coefficient_realization_synthesis.md)
compares the same homogeneous source across the product models, quadric
graph and global section maps. The [plane-pencil criterion](../../arguments/torus/plane_pencil_equation_bundles.md)
leaves the full family completion open. The [marked Chow boundary](../../arguments/torus/marked_chow_configuration_boundary.md)
and [endpoint incidence systems](../../arguments/torus/marked_chow_endpoint_incidence.md)
describe distinct-marking models. Their open steps are stable extension
across collisions and comparison with actual nonreduced CI structures.

The reviewed [residual-plane boundary model](../../arguments/torus/residual_plane_poisson_boundary.md)
shows that even the correct plane-CI length split and constant derived
boundary data do not imply paired-scaling nullity. A comparison of
restricted classes can retain the same global equations throughout the
pencil. The focused
[full-support literature review](../../literature/full_support_compatibility_review.md)
compares this geometric route with the exact residual-equation complex
and identifies applicable work in the parallel source checkout.

The [literature discovery comparison](../../literature/chow_realization_connections.md) supplies a toric wonderful model for the character-incidence open, a multigraded reconstruction dimension test, and Benoist's actual CI parameter-space geometry. The independently checked [general source-map comparison](../../arguments/torus/chow_source_parameter_geometry.md) gives generic birationality, affine equal-degree fibers and complete curves in unequal-degree fibers. A separate source-sensitive direction uses limiting Hurwitz forms, which cannot be recovered from a weighted Chow cycle alone; the needed deformation and projection corrections remain open. These general map properties do not by themselves constrain the first spectral coefficient on the actual translated-cycle image.

The [cross-ratio source note](https://chatgpt.com/space/page_d434441dcb688191999bf266b13c4c11)
records a relative-projectivity interpretation of reduced moment balance,
including the two-component harmonicity case.
The [integrated relative-projectivity and moving incidence surface account](../../arguments/torus/transverse_chow_product_models.md#relative-projectivities-and-moving-joining-line-surfaces)
separates this cycle identity from the flat degeneration of the joining-line surface and the still-open compatibility of actual equation sections. The [explicit quartic Bézout matrix](../../arguments/equations/chow_bundle_maps.md#the-explicit-quartic-bézout-representation) records incidence length by corank but does not replace the prescribed Sylvester bundle presentation. The [symmetric-power and configuration quotient comparison](../../arguments/torus/marked_arrangement_forgetful_geometry.md#symmetric-powers-versus-projective-configuration-quotients) distinguishes subcycle deletion from projective equivalence and Gale duality. The [geometric generic space-curve question](../../arguments/arithmetic/rational_quartics_in_positive_characteristic.md#general-irreducible-space-curves-a-separate-research-question) uses fixed-degree constructibility without assuming the special quartic moment extends to arbitrary curves.
