---
id: STCI-F-0010
type: framework
title: Chow cycles and realization by two homogeneous equations
status: in_use
scope: "#scope"
bridges: "#bridges"
relations:
  - kind: uses
    from: [STCI-R-0074, STCI-R-0079, STCI-R-0082, STCI-R-0083, STCI-R-0084, STCI-R-0086, STCI-R-0087, STCI-R-0088]
    to: [STCI-F-0010]
    at: "#scope"
---
# Chow cycles and realization by two homogeneous equations

## Current research direction

UM1 is the current focus. Use the homogeneous Chow polynomial itself as the primary coordinate object:
\[
 [R_Z]=[\prod_i R_{C_i}^{n_i}]\in\mathbf P H^0(\operatorname{Gr}(2,4),\mathcal O(4m)).
\]
The full paired Chow coefficient polynomial is a convenient presentation of the cycle coordinates; the binary spectral polynomial is a projection, not a substitute for the full paired data. The torus action remains relevant through its induced action on Chow forms, including weights and equivariant degenerations. Do not use transverse torus coordinates as a parallel coordinate model; the existing parametrization below identifies the family and the historical formulas.

The purpose is to understand the birational geometry of the moduli of these Chow configurations, the forgetful maps on marked configurations (subcycle correspondences after forgetting labels), their images, fibers, and compatibility on collisions, and their relationship to the actual CI realization locus. Begin with the [marked forgetful geometry](../../arguments/torus/marked_arrangement_forgetful_geometry.md), [marked boundary](../../arguments/torus/marked_chow_configuration_boundary.md), [relative projectivities](../../arguments/torus/transverse_chow_product_models.md#relative-projectivities-and-moving-joining-line-surfaces) and [proof boundary](../../arguments/torus/universal_first_moment_proof_boundary.md).

The homogeneous spectral coefficient \(h_1=[A^{m-1}B]\mathcal H_\sigma\) defines the ambient balanced locus; in the translated interior \(M_1=-h_1/h_0\). **In characteristic zero, UM1 asks only that actual proper homogeneous CI with entire translated cycle implies \(h_1=0\)**, equivalently \(R_{a,b}\subseteq V(M_1)\). It asks neither for the converse nor for equality with the balanced locus. Complete realization criteria and universal smoothing are separate questions; balanced cycles outside the CI image do not weaken UM1. Keep homogeneous factor coordinates and all six Plücker coordinates, with the [homogeneous invariant ring and classical quartic](../../arguments/torus/chow_section_spectral_geometry.md#homogeneous-intrinsic-invariants-and-the-classical-chow-factor) and simultaneous symmetry quotients as the primary formulation. Seek structural understanding, including geometry that does not immediately decide vanishing.

The fixed quartic is rational. Genus one enters through the spectral
positions of its translates. With their actual multiplicities they give a
divisor \(D\) of degree \(m\) on the marked cuspidal cubic \(E\) with
origin \(O=P(0)\). Its class \([D-mO]\in\operatorname{Pic}^0(E)\simeq
\mathbf G_a\) has additive coordinate \(M_1\). The organizing question
is whether the divisor cut by the second equation on each carrier
gives a relation with the common consequence \([D-mO]=0\). It suffices
to show \(N[D-mO]=0\) for some \(N>0\) in characteristic zero. For the
sole-supported cycle \(m[C]\), the fixed mark \(q=1\) gives \(M_1=m\ne0\).
[The marked divisor and the question for varying carriers](../../literature/cuspidal_periods_relative_classes.md#open-question-on-recovering-a-spectral-plane-section)

In characteristic zero the [product Chow image is the symmetric power of the single-orbit Chow surface](../../arguments/torus/marked_chow_configuration_boundary.md#the-product-chow-image-is-the-symmetric-power), including repeated and boundary factors. This supplies the cycle base for comparing forgetful maps with the actual CI source. The [general geometric program](../../investigations/proof-audit/knowledge-gain-priorities.md#general-geometric-program-and-useful-examples-within-kg02) connects the moduli spaces, forgetful maps and realization locus; choose examples when they illuminate these questions, reveal new phenomena or test constructions, rather than treating a particular collision as the research agenda.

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
fixed Chow point. Neither enlarges the proved vanishing locus.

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

### Actual invariant limits and Hilbert boundaries

The [research queue](../../investigations/proof-audit/knowledge-gain-priorities.md#current-choice-and-reassessment)
compares source-imposed relations on the actual realization image. The
fixed-cycle boundary investigation supplies a complementary control:
[deformation to an invariant ideal](../../arguments/torus/chow_source_parameter_geometry.md#deforming-to-an-invariant-boundary-and-preserving-the-coefficient)
inside a fixed Chow fiber, without requiring an invariant original CI.
The longitudinal limits preserve the entire Chow point and hence
\(h_1\). An invariant ACM **pure hull** is already enough to compute
its vanishing, even when the full limit is non-CI and has embedded
points. The remaining source-dependent question concerns the contribution
of the section-parity defect when the pure hull is non-ACM.
The [specialization head comparison](../../arguments/normal-geometry/source_specialization_and_linkage.md#the-section-defect-head-survives-endpoint-removal)
identifies its actual-family source under the full-fiber saturation
hypothesis. A [free multiplication filtration](../../arguments/torus/chow_section_parity_defect.md#4-a-multiplication-filtration-is-sufficient)
is sufficient even with mixed signs and nonzero defect. Its explicit
strictness control is not a possible CI boundary. The
[natural lift of the Rao filtration](../../arguments/normal-geometry/source_specialization_and_linkage.md#why-lifting-the-rao-filtration-cannot-give-a-free-flag)
cannot give such a free flag: every proper lifted stage is nonfree
and its reflexive hull is all of \(N\). A different free flag only
[to first order](../../arguments/torus/chow_section_parity_defect.md#5-only-the-first-order-pairing-needs-to-vanish)
would suffice, but UM1 needs only the weaker cross-pairing cancellation.
Neither is known for arbitrary actual CI limits. The
[selected-block family](../../arguments/torus/intrinsic_limits_linked_rao_defects.md)
has two non-ACM pure hulls even at zero moment.
The [actual flat transform](../../arguments/torus/chow_hilbert_source_geometry.md#5-a-flat-transform-retaining-the-actual-degeneration)
supplies a finite-flat cyclic model on a modified base without requiring
an ACM pure hull. It retains the full Rees source and unchanged moment,
but no automatic vanishing of its pulled-back two-form is proved.
The [marked inverse-duality map](../../arguments/torus/chow_flat_transform_marked_duality.md)
is additional structure supplied by the actual equations. Its explicit
quartic comparison separates degeneration of the equation marking from
loss of Gorensteinness: the residue pole and Jacobian zero cancel even
on a CI flat transform. No extra numerator order can be required for
UM1; an actual balanced source fails that stronger condition.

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

The [November 30 stopping decision](../../arguments/torus/chow_endpoint_spectral_module_and_cores.md#8-research-assessment-and-stopping-point-november-30) parks further endpoint and corner-conductor calculations that recover the known separate-residue criterion \(h_1=0\). The [bounded comparison from the actual equations to cusp descent](../../investigations/dec01-cuspidal-family/relative-conductor-realization-audit.md#8-strategic-consequence) remains active in the [research queue](../../investigations/proof-audit/knowledge-gain-priorities.md#current-choice-and-reassessment). It asks for a relation imposed by the same two equations that forces the marked degree-zero class on the cusp to vanish.

## Fiber geometry and recognition tools

The results below describe which data the source and cycle maps retain.
They can be used to test a proposed source argument. For UM1 the target is
the first coefficient of an actual CI, and that coefficient is fixed on
every spectral fiber.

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
dimension one. For arbitrary multiplicity, asking whether these two tests
force \(h_1=0\) is [exactly UM1](../../arguments/torus/chow_fiber_ci_recognition.md#arbitrary-multiplicity-and-the-first-moment-question),
still unresolved. The [conditional Hilbert-image geometry](../../arguments/torus/chow_hilbert_source_geometry.md#4-why-a-hypothetical-lift-need-not-be-a-symplectic-resolution)
explains why a hypothetical nonzero-moment lift does not supply a
birational symplectic resolution. The [explicit CI fibers for \(m\le4\)](../../arguments/torus/low_degree_ci_chow_fibers.md)
classify actual schemes, including uniqueness over the cubic-cycle families
and the invariant/exceptional quartic fibers. After removing its common
scaling parameter, the invariant quartic source is a double cover of the
centered spectral coefficient space, with branches exchanged by coordinate
reversal. Its ramification is different from spectral-root collision.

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
also traces the open question of extending conductor descent to
arbitrary actual pairs. The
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

The [residual Cartier model](../../arguments/torus/quadric_residual_cartier_geometry.md)
keeps just the first cusp gap and admits a finite graph from every actual
source. Effective Cartierness of the weighted representative is equivalent
to zero moment. The [genus and flat-limit comparison](../../arguments/torus/spectral_carrier_genus_and_limits.md)
exhibits a jump of one and a compensating embedded point for those
representatives. The [relative formula](../../arguments/torus/spectral_carrier_genus_and_limits.md#the-relative-image-and-its-exact-base-change-defect) describes that correction as Tor on the balancing divisor, including at repeated roots, and compares it with the actual cusp order. The source-to-Cartier implication remains the open step.
The [subcycle linkage comparison](../../arguments/torus/spectral_subcycle_linkage.md) relates splitting the cycle, actual residual colons, and the conductor test for the linked dualizing frame.
The [normal-motion restriction](../../arguments/torus/normal_motion_endpoint_restriction.md)
and [higher-order attachment](../../arguments/torus/quadric_higher_order_attachment.md)
retain different parts of the two original equation restrictions.
The image condition recovers zero moment as an equivalence. A source
argument would have to force that image condition or another vanishing
relation.

The [full-support compatibility test](../../arguments/torus/full_translated_support_compatibility.md)
uses a Jacobian-weighted squarefree spectral equation and the full
spectral--Jacobian identity, with exact finite coefficient conditions
depending on the degrees and number of distinct marks. It identifies the
remaining actual-source radical-containment question. Its full-support
degree-eight control also shows that higher-multiplicity Tor classes,
even with the correct degrees and signs, do not determine the marked
first-jet residue.

Its [complete remainder model](../../arguments/torus/full_translated_support_compatibility.md#removing-cofactors-without-discarding-compatibility)
removes auxiliary cofactors by a locally trivial affine bundle. The
[residual-approximation comparison](../../arguments/torus/full_translated_support_compatibility.md#which-residual-intersection-complex-applies)
supplies an exact complex for the actual sequence \((D,F,G)\), without
the CM hypothesis that fails for the natural enlarged ideal. Its
[explicit marked comparison](../../arguments/torus/marked_residual_complex_comparison.md)
retains the actual equation derivatives and central Tor defect. The
natural support homotopy detects only \(K_0P\), already zero by socle
degree; the actual mixed cofactor correction still needs a vanishing
argument on the full source incidence.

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
separates the moment from a cyclicity factor: missing-coefficient evaluation
has ranks twelve and fifteen in that family, despite the fixed cycle.
An independently constructed depressed spectral divisor with proportional
actual root lengths would transfer balance, but no universal source theorem
supplies it. These comparisons sharpen the realization gap without enlarging
the proved UM1 classes.

The [connected source/Chow synthesis](../../arguments/torus/chow_source_compatibility_synthesis.md)
reconciles these descriptions: UM1 is a distinguished Hamiltonian nullity
condition on the actual paired-Chow image; filtered linkage maps its marked
source jets, while spectral Fitting modules and boundary norms retain the
same weighted determinant. Every translated cycle has a punctured cyclic
Hilbert lift, but extension through the projection origin must preserve
coordinate generation and the central binary CI. These comparisons locate
one source-compatibility question, with no new unconditional vanishing class.
The subsequent [relative first-jet theorem](../../arguments/torus/relative_chow_source_jets.md)
proves arbitrary base-change compatibility for the sign-invariant quotient's
first projection-normal layer. On actual proper-CI traits it separates
classes lost through Tor from new special-reduced-support classes. The
[quartic collision control](../../arguments/torus/relative_chow_collision_control.md)
follows the latter layer through linkage, its explicit quintic jet and
its spectral determinant. It restores the weight discarded by reduction
while the actual marked residue specializes unchanged.

The [marked repeated-source investigation](../../arguments/torus/marked_pairing_rao_socle.md)
now factors the square-zero determinant through signed Rao socles of the
entire reduced support. Missing signed pieces or a common cyclic module
force the marked pairing to vanish, even with nonzero residual cohomology.
The [jet-degree criterion](../../arguments/torus/marked_jet_degree_constraints.md)
uses actual nilpotence and central binary roots as a complementary test.
Combining the equation-space comparison with existing extreme-component
geometry gives a [proper invariant limit with the same entire cycle](../../results/quartic_three_support_vanishing.md)
in every mate degree for three or more quartic supports, with arbitrary multiplicities. Every quartic source
with multiplicities at most two is therefore covered; the proposed
three-double probe is retired as an open vanishing task. The remaining
quartic candidates have two supports. The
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
[two-support carrier reduction](../../arguments/torus/two_support_quartic_source_reduction.md)
places possible nonzero-moment quartic sources, for every mate degree, on
three common-cubic loci. Its actual mate-order system and cofactor jets
connect the equation-space and higher-layer formulations. The two
\((4,5)\) profiles remain open; the completed probe stops at this
global interpolation question rather than expanding into special cases.

The [general whole-cycle comparison](../../results/whole_cycle_cofactor_and_spectral_comparison.md)
now proves generic cofactor existence and fixed-mate uniqueness on integral
carriers regular at the support's generic points. Its exact extension
classes and the critical functional retain the marked products. The
first class is confined to the singular locus of the conjugate carrier
and can be nonzero on a balanced actual source. The second has a
fixed-twist Rao description by liaison. The same
scalar is the central residue of \(J_{zw}\), with
\(qJ_{xy}=2J_{zw}\) regular even when \(q\) does not preserve the
annihilator lattice.
Characteristic polynomials retain the weighted cycle; the residual lift
and nilpotent multiplication still carry additional source information.

The reviewed [relative tropical spectral limit](../../arguments/torus/relative_tropical_spectral_limits.md) uses a Losev–Manin spectral forgetful fiber, a full dual probe on the paired Chow quotient, and a one-ray toric refinement preserving the binary polynomial under a common diagonal projective action. The unaugmented tropical arrangement and ordinary fixed Chow limit lose the trace condition; the augmented contracted matroid detects its vanishing exactly. The actual first-jet residue is unchanged by the action, and the resolved source-line cocycle is isotrivial. The [two-sided boundary jet control](../../arguments/torus/spectral_toric_boundary_jet_control.md) shows that the full initial ideals and arbitrarily deep finite boundary jets in the opposite block-action directions do not determine the source pairing uniformly in degree among proper containing pairs. These controls have residual support. The remaining question is whether exact support incidence supplies a new compatibility across the two-dimensional spectral-character kernel, beyond the existing intrinsic-torus framework, or whether a non-isotrivial source degeneration preserves the normalized coefficient. The stated toric and two-slot control calculations have independent correctness review.

The first moment \(M_1=\sum_i n_i u_i/v_i\) is a linear Chow-coefficient
test and is nonzero on every single-support cycle in characteristic zero.
Vanishing on the entire actual CI image in every bidegree would therefore
exclude sole support. The identity with an actual [first-jet
residue](../../arguments/torus/spectral_jacobian_first_jet_bridge.md)
makes the vanishing conjecture a question about homogeneous sources.
The proved cases include [specified one-generator coordinate cone
jets](../../arguments/torus/chow_trace_cone_jets.md), [sign-invariant ACM
ideals or a sign-eigen CI generator](../../results/chow_acm_parity_vanishing.md),
and [linkage criteria covering one double or one triple component with
simple companions in characteristic zero](../../results/chow_moment_residual_speciality.md).
Actual repeated sign-breaking examples can have zero moment.
The [ordinary carrier
norm](../../arguments/torus/spectral_boundary_modulus.md#every-actual-pair-has-such-a-product-of-norms)
exists for every actual translated-cycle pair. Its aggregate first jet
recovers the source residue, and a geometric cancellation criterion
covering all pairs remains open.
The [spectral pole and addition](../../arguments/torus/spectral_cusp_pole_and_addition.md)
explain how the same residue is read by the cusp differential and by
the divided difference of a nodal gluing ratio. At spectral infinity,
with \(t=1/q\), the normalized norm begins \(1-4M_1t+O(t^2)\).
Two known actual norm germs already generate
\(k[[t^2,t^3]]\) as a closed \(k\)-algebra, so universal descent to
this ring hinges exactly on the missing linear term.
[Sharpness of the ordinary cusp](../../arguments/torus/spectral_cusp_pole_and_addition.md#the-ordinary-cusp-is-the-sharp-fixed-target)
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
compute the gluing lengths by finite rank tests on distinct markings. In the
[reduced quartic case](../../arguments/torus/arrangement_endpoint_delta.md#the-reduced-44-locus-as-two-affine-line-incidence-conditions),
nonvertical collinearity in both endpoint planes gives gluing lengths
\((18,18)\). Actual \((4,4)\) realization further requires both lines to
avoid the toric vertex \([1:0:0]\) in their respective planes. A reduced CI
arrangement with at least five components must be nonplanar at an endpoint,
so the [dual-planar Rees
models](../../arguments/torus/relative_arrangement_blowup_family.md#8-a-higher-m-planar-locus-and-a-rigidity-threshold)
do not cover those arrangements. General Rees specialization, flat
collision lifts and joint intersection lengths require additional arguments.

**Universal first-moment conjecture.** Relate the actual two-generator source to
the moment or endpoint different without imposing a sign or cone-jet
hypothesis. A vanishing theorem would separate the realization locus
from all single-support cycles. The [strategic
queue](../../investigations/proof-audit/knowledge-gain-priorities.md#current-choice-and-reassessment)
sets UM1 as the sole active objective. Seek geometric relations from the
same two equations that constrain the paired Chow image at generic points
of actual realization components. Special families are controls for what
the maps retain and for the hypotheses of proposed relations.

The [trace and simultaneous-projection
investigation](../../investigations/trace-residue-projection-geometry/index.md)
compares the Jacobian data of the same two equations in complementary
projections. Its explicit quartic control has nonzero central residue
despite satisfying the tested first-order congruences. The pair lies
outside the full translated-cycle locus, so a vanishing argument still
needs a condition that uses global support beyond those congruences.

The provisional [cycle-first coefficient synthesis](../../arguments/torus/transverse_coefficient_realization_synthesis.md)
compares the same homogeneous source across the product models, quadric
graph and global section maps. The [plane-pencil criterion](../../arguments/torus/plane_pencil_equation_bundles.md)
leaves the full family completion open. The [marked Chow boundary](../../arguments/torus/marked_chow_configuration_boundary.md)
and [endpoint incidence systems](../../arguments/torus/marked_chow_endpoint_incidence.md)
describe distinct-marking models. Their open steps are stable extension
across collisions and comparison with actual nonreduced CI structures.

The reviewed [residual-plane boundary model](../../arguments/torus/residual_plane_poisson_boundary.md)
shows that even the correct plane-CI length split and constant derived
boundary data do not imply the needed paired-scaling nullity. A comparison
must retain the same global equations throughout the pencil. The focused
[full-support literature review](../../literature/full_support_compatibility_review.md)
compares this geometric route with the exact residual-equation complex
and identifies applicable work in the parallel source checkout.

The [literature discovery comparison](../../literature/chow_realization_connections.md) supplies a toric wonderful model for the character-incidence open, a multigraded reconstruction dimension test, and Benoist's actual CI parameter-space geometry. The independently checked [general source-map comparison](../../arguments/torus/chow_source_parameter_geometry.md) gives generic birationality, affine equal-degree fibers and complete curves in unequal-degree fibers. A separate source-sensitive direction uses limiting Hurwitz forms, which cannot be recovered from a weighted Chow cycle alone; the needed deformation and projection corrections remain open. These general map properties do not by themselves constrain the first spectral coefficient on the actual translated-cycle image.

The [cross-ratio source note](https://chatgpt.com/space/page_d434441dcb688191999bf266b13c4c11)
records a relative-projectivity interpretation of reduced moment balance,
including the two-component harmonicity case.
The [integrated relative-projectivity and moving incidence surface account](../../arguments/torus/transverse_chow_product_models.md#relative-projectivities-and-moving-joining-line-surfaces)
separates this cycle identity from the flat degeneration of the joining-line surface and the still-open compatibility of actual equation sections. The [explicit quartic Bézout matrix](../../arguments/equations/chow_bundle_maps.md#the-explicit-quartic-bézout-representation) records incidence length by corank but does not replace the prescribed Sylvester bundle presentation. The [symmetric-power and configuration quotient comparison](../../arguments/torus/marked_arrangement_forgetful_geometry.md#symmetric-powers-versus-projective-configuration-quotients) distinguishes subcycle deletion from projective equivalence and Gale duality. The [geometric generic space-curve question](../../arguments/arithmetic/rational_quartics_in_positive_characteristic.md#general-irreducible-space-curves-a-separate-research-question) uses fixed-degree constructibility without assuming the special quartic moment extends to arbitrary curves.
