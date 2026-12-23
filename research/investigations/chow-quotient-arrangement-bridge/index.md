---
id: STCI-I-0006
type: investigation
title: Chow arrangements, embedded limits, and equation incidence
status: active
scope: "#scope"
question: "#question"
findings: "#findings"
relations:
  - kind: motivates
    from: [STCI-F-0001, STCI-F-0002, STCI-F-0006]
    to: [STCI-I-0006]
    at: "#motivation"
---
# Chow arrangements, embedded limits, and equation incidence

## Scope

Work over an algebraically closed field of characteristic zero with the fixed
smooth rational quartic
\(C=[s^4:s^3t:st^3:t^4]\subset\mathbf P^3\) and its translates
\(C_{[w:u:v]}=[ws^4:ws^3t:ust^3:vt^4]\), with \(wuv\ne0\).
The question concerns actual proper homogeneous two-surface intersections
whose **entire fundamental cycle** is a positive integral sum of these
translates, with degree exhausted. It allows multiple and nonreduced
translated components but no other curve components. Use the homogeneous Chow form as the cycle coordinates. The parametrization above identifies the component family; retain the induced torus action on Chow forms, not a parallel transverse-coordinate model.

In type \((4,5)\) exactly one diagonal orbit of translated cycles occurs.
Its paired factors have opposite spectral marks and multiplicities
\((3,2)\). The intrinsic torus moves the CI ideal through a smooth
\(\mathbf G_m\) over each fixed full cycle. For \((4,b)\),
\(b\ge6\), the spectral inverse with at least three distinct marks has
its own carrier classification.
[Quartic–quintic cycle image](../../results/quartic_quintic_cycle_image.md) ·
[Fixed-cycle ideal fiber](../../results/quartic_quintic_ideal_fiber.md) ·
[Quartic spectral inverse](../../results/quartic_spectral_inverse.md)

On every quintic generator of the displayed normalized ideal, the same
two marked curves support exactly the \(3:2\) ray. In the separate
\(G_\kappa\) pencil, the two members \(\kappa=\pm1\) realize opposite
weight assignments on those curves and all others have no entire
translated mate. [Moving quintic comparison](../../arguments/torus/quintic_mate_family.md)

## Question

The question is the birational geometry of Chow-coordinate moduli and their forgetful maps. For degrees \((a,b)\) and \(m=ab/4\), understand marked factor products, subcycle correspondences, their images and fibers, collision strata and the relationship between the cycle, Hilbert and actual equation-incidence spaces. Use existing geometry of the configuration spaces before choosing additional constructions. The [general geometric program](../proof-audit/knowledge-gain-priorities.md#general-geometric-program-and-useful-examples-within-kg02) identifies the moduli, forgetful-map and realization questions that guide the choice of examples. Examples can reveal new geometry as well as test a general idea; the centered quartic partial collision is a useful comparison with actual CI limits, not a prescribed starting task.

### First moment on the realization locus

The distinguished homogeneous coefficient
\(h_1=[A^{m-1}B]\prod_i(v_iA-u_iB)^{n_i}\) measures \(M_1=-h_1/h_0\)
on the translated interior. It can be nonzero on the actual locus.
In [STCI-R-0089](../../results/quartic_quintic_nonzero_first_moment.md) the \((4,5)\) intersection has three copies of
the mark \(+1\) and two of \(-1\). The sign-invariant and other
restricted vanishing results remain useful for comparing realization
strata. A sole-supported complete intersection remains open.

The [paired endpoint line criterion](../../arguments/torus/arrangement_strata_and_orders.md#2-intrinsic-endpoint-planarity-and-the-four-component-threshold)
explains the missing coefficient for four distinct translates in a reduced
\((4,4)\) CI. For the repeated R-0089 cycle, the [generic endpoint evaluation](../../arguments/torus/opposite_endpoint_moment_compatibility.md#the-quarticquintic-counterexample-has-full-evaluation-rank)
has full rank at both ends even after allowing rank loss from noncyclicity.
The [filtered plane-section criterion](../../arguments/torus/endpoint_plane_section_ci_test.md#the-finite-algebra-and-the-test)
addresses recognition on a specified embedded lift. Uniform compatibility of
the actual cuts over a weighted configuration remains a source question.

The November 23 source reassessment identifies a concrete source question. Actual
sign symmetry yields stronger carrier and source-plane exclusions, but
sign-breaking repeated CI controls already exist. The direct conjugate-pair
fiber product now presents the section defect from the original equations;
family cohomology and linked-colon base change give other exact comparisons.
The question concerns their marked multiplication and source maps, not
existence of an unspecified map or a nonzero abstract defect. These source comparisons are available when they inform the active moduli question. These source comparisons can distinguish parts of the realization image. See the [current direction](../proof-audit/knowledge-gain-priorities.md#current-choice-and-reassessment).

## Motivation

[Full torus boundaries (STCI-F-0001)](../../frameworks/torus-supported-boundaries/index.md),
[embedded torus quotients (STCI-F-0002)](../../frameworks/embedded-torus-quotients/index.md),
and [global equation realization (STCI-F-0006)](../../frameworks/global-equation-realization/index.md)
motivate this investigation: respectively, moving supported equations,
embedded quotient limits, and realization by actual homogeneous equations.
The central interface is whether those objects encode compatible data for
the same proper equation pair.
The [Chow realization framework](../../frameworks/chow-realization/index.md)
provides the equation and cycle interfaces used below.

## Findings

- The [paired higher endpoint comparison R-0158](../../results/paired_log_adjoint_compatibility.md) separates universal simultaneous monomials from evaluations shared by special marks. Their extra shared space is a Rao defect of the reduced union, linked to the residual in complementary degree. On a singleton the degree-d log space is zero, but [R-0160](../../results/singleton_determinant_cut_defect.md) detects its middle determinant in degree d+1 by the actual apolar pairing. These do not characterize the nonlinear rank locus.

- The [two ends of the orbit parameter](../../arguments/torus/orbit_endpoint_interpolation.md)
  test an arbitrary proposed subcycle by finite local interpolation.
  [Extreme-factor bounds](../../arguments/torus/orbit_resultant_bounds.md#forcing-a-contribution-outside-a-proposed-list)
  use the same pair to bound the contribution of any one mark, with
  arbitrary generic normal orders. The gap is to prevent all required
  multiplicities and interpolation drops from concentrating at one point.

- The independently reconstructed [two-slot toric-boundary control](../../arguments/torus/spectral_toric_boundary_jet_control.md#matching-all-five-low-trace-values-at-arbitrary-boundary-depth) combines arbitrary finite opposite block-action boundary depth with all five low trace targets and the leading Jacobian class, while the source residue remains arbitrary. The degree grows with the prescribed boundary depth and the pairs retain nontranslated residual components. The [fixed-cycle endpoint-slope example](../../arguments/torus/residue_cycle_and_scheme.md#endpoint-slope-cyclicity-can-change-in-the-same-fixed-cycle-family) supplies a different distinction: cyclicity can vary while the full paired Chow cycle, center and first residue remain fixed. These are comparisons between cycle, source and embedded-limit data for the active geometric investigation.

- **Reviewed November 30 relative tropical model:** the [forgetful-fiber and resolved spectral-limit calculation](../../arguments/torus/relative_tropical_spectral_limits.md) gives a moment-preserving toric degeneration and detects the moment's vanishing in an augmented contracted matroid. The ordinary fixed Chow cycle limit loses the moment. The actual first-jet residue is unchanged under this isotrivial scaling, including on the resolved source-line cocycle. The [two-sided boundary jet control](../../arguments/torus/spectral_toric_boundary_jet_control.md) shows that both full block-action initial ideals and arbitrarily prescribed finite orders of their families can match a reduced translated CI while the first-jet pairing and mixed trace vary. The varying pairs have residual support; the result is a uniform-in-degree limitation on what those boundary ideals retain. The existing residue, norm, embedded-quotient and intrinsic-torus frameworks already cover much of the proposed interpretation. Stop studying individual block-action limits as a new vanishing mechanism. A bounded possible next question is the restriction of the actual ideal's Gröbner fan to the plane \(\ker(\chi_q)_\mathbb R\), where \(\chi_q(h)=h_1+h_2-h_0-h_3\) and the integral kernel in the projective cocharacter lattice is generated by \((1,1,0,0)\) and \((0,1,3,4)\). Seek a concrete compatibility between lifts of the spectral ray under exact translated-support incidence, beyond the existing one-direction source constraints; discontinue if it only reproduces them. A non-isotrivial degeneration in actual source moduli preserving the normalized spectral coefficient is the alternative. The toric calculations and two-slot source control have independent correctness review.

- The [first-jet source gate](../../arguments/torus/first_jet_source_compatibility.md)
  gives explicit necessary quadratic relations on the actual first equation
  layers at a monomial binary center. The first possible normal class of the
  full translated-cycle Jacobian identity is independent of every higher
  correction. With a single matched first-layer overlap and the specified
  channels zero, it forces \(\Theta=M_1=0\). Two overlaps already permit
  nonzero residue on actual global containing pairs passing that leading
  gate; their residual support lies outside the translated family.
- The [second-layer source theorem](../../arguments/torus/second_layer_source_compatibility.md)
  identifies the quadratic-trace response with the central ideal's
  \(\mathfrak{sl}_2\) action. It has rank two at power CIs in independent
  linear coordinates and rank three otherwise; the scalar \(xy\)-response
  vanishes only for powers of the fixed ambient coordinates. For every
  regular center and \(a,b\ge5\), suitable actual containing equations
  can realize arbitrary \(\Theta\) while satisfying all five stated
  linear/quadratic trace values and the equivalent leading Jacobian class.
  This includes the sole-support target \(\Theta=ab/2\). For
  \(a,b\ge6\), reduced residual intersections with normal integral carriers
  can retain the same data. The entire translated support and full memberships
  are not imposed, so this is a limitation of those necessary tests, not a
  nonzero-moment realization or an unrestricted obstruction.

- The [cycle/scheme residue comparison](../../arguments/torus/residue_cycle_and_scheme.md)
  answers the reduced-cycle question: an actual CI with every component
  multiplicity one has zero skew residue. For arbitrary multiplicities,
  \(\Theta=2M_1\) holds in every characteristic different from two, and the actual quartic–quintic pair has \(\Theta=2\). Jacobian weighting
  turns perfect residue duality into a form with radical the generic
  nilradical. An actual flat \((8,8)\) family keeps its cycle and central
  binary algebra fixed while changing its generic nilpotent shape; a local
  model even keeps a perfect bilinear Gram matrix constant as multiplication
  changes. Multiplication or the full ambient-marked functional must remain.
- The [mixed residue tower](../../arguments/torus/residue_moments_and_joint_spectrum.md)
  computes \(H_Z\) and the full paired transverse cycle from actual
  sources. Shifted \(M_{03}\) residues recover spectral collisions by
  higher second-coordinate moments; \((H,K)\) retains only their first
  moment per quadric-parameter group. Actual reduced quartic CIs have
  identical coordinate marginals but different mixed moments, so a second
  marginal polynomial does not replace the joint construction. The
  normal-layer bounds grow with the requested moment and give no fixed-depth
  obstruction or new first-moment vanishing class.

- [Residual liaison](../../results/chow_moment_residual_speciality.md)
  proves vanishing when the reduced support's smallest equation space is
  exhausted by the actual CI sources. Conormal and conductor bounds cover
  one double with simple companions in all degrees and one triple with
  simple companions in all degrees in characteristic zero. The precise
  cohomology dimension is \(\dim(I_Y)_a-\dim J_a\), so it measures
  reduced-support postulation, not independent hidden nilpotent freedom.
  The [quartic–quintic analysis](../../arguments/torus/chow_quintic_mate_partitions.md)
  reduces the possible profiles to \((4,1)\) and \((3,2)\).
  The latter occurs by [STCI-R-0089](../../results/quartic_quintic_nonzero_first_moment.md).
  [R-0118](../../results/quartic_quintic_cycle_image.md) excludes
  the first profile and gives the exact cycle image. Reversing the link
  on the realized profile recovers the [one-parameter family of CI ideals](../../results/quartic_quintic_ideal_fiber.md).
- [Actual sign symmetry and ACMness](../../results/chow_acm_parity_vanishing.md)
  force \(M_1=0\), without a CI presentation or fixed Hilbert numerator,
  in characteristic different from two. Thus both invariant pure hulls
  of a hypothetical characteristic-zero sole-supported CI must be non-ACM.
  Nonzero moment requires a [nonstandard-sign generator in the head of
  the finite section defect](../../arguments/torus/chow_section_parity_defect.md).
  The single reduced quartic exhibits this defect. Direct symmetrization
  now supplies an actual-source presentation; compatibility of its marked
  multiplication on hypothetical sole-support sources remains unresolved.
- The [Hilbert-scheme form](../../arguments/torus/chow_hilbert_symplectic_form.md)
  gives \(f^*\omega=2M_1\,dx_0\wedge dx_3\), including repeated
  components. An exact twisted-cubic-plus-line control shows that endpoint
  collapse and a Gorenstein central fiber alone do not force isotropy.
  The [boundary-modulus interpretation](../../arguments/torus/spectral_boundary_modulus.md)
  makes depression equivalent to triviality in
  \(J(\mathbf P^1,2\infty)\simeq\mathbf G_a\). The additive target
  is constructed. Ordinary carrier norm relations exist for every pair
  with entire translated cycle. The doubled-modulus contribution is the
  first jet, which is nonzero in [STCI-R-0089](../../results/quartic_quintic_nonzero_first_moment.md).

- **Universal first-moment vanishing fails.** [STCI-R-0089](../../results/quartic_quintic_nonzero_first_moment.md) gives
  \(M_1=1\) on the full translated-cycle incidence. The
  [proof boundary and recognized special cases](../../arguments/torus/universal_first_moment_proof_boundary.md)
  retain loci of vanishing and the separate singleton question.
- The first moment has equivalent Chow-coordinate, actual-resultant, and
  first-normal-jet expressions **on the full translated-cycle incidence**;
  these identities do not force it to vanish. The [moment and resultant
  arguments](../../arguments/torus/transverse_chow_moment_realization.md),
  [Jacobian and first-jet bridge](../../arguments/torus/spectral_jacobian_first_jet_bridge.md),
  and [full-Chow envelope](../../arguments/torus/full_transverse_chow_pullback_envelope.md)
  own the formulas and their exact scope. The envelope proof records
  its scoped reconstruction and inherited inputs.
- The [saturation and interpolation theorem](../../arguments/torus/spectral_interpolation_and_polar_saturation.md)
  identifies opposite-chain membership for coordinate-saturated ideals. A full
  translated-support CI is automatically saturated this way; the second chain
  gives no independent cofactor gate. On the distinct-spectral-value stratum,
  \((H,K)\) recovers paired torus points with their multiplicities, including
  nonreduced cycles. Spectral collisions need higher polars. Recovering those
  cycle parameters does not replace full-chain membership and the norm test
  on the actual two-generator ideal.
- The [fixed-depth source controls](../../results/fixed_depth_determinant_incidence.md)
  give scheme-level affine-product incidence and actual residual pairs
  cancelling every bounded fixed containing-surface test. They can be
  reduced CIs of normal integral carriers, with generic multiplicity one on
  \(C\); their residual components need not be translates. Thus they do not
  settle the full translated-cycle question here. The characteristic-zero
  [two-product Jacobian criterion](../../results/jacobian_radical_support.md)
  is a compact alternative exact support incidence, using both full
  equations through a source-dependent growing-degree Jacobian.
- The three parameter spaces stay distinct: the [normalized Chow quotient](../../arguments/torus/chow_quotient_fan_and_blowup_comparison.md)
  compactifies orbit **cycles**; the [endpoint calculation](../../arguments/torus/arrangement_endpoint_delta.md)
  describes Hilbert data for **reduced unions** and shows their Hilbert
  polynomial varies; and the [relative arrangement argument](../../arguments/torus/relative_arrangement_blowup_family.md)
  studies actual equation spaces and blow-ups. A cycle limit is not by itself
  a flat embedded limit or a realization by two equations.
- For the reduced distinct \((4,4)\) locus, the two endpoint conditions give
  an exact realization criterion. The [marked-arrangement argument](../../arguments/torus/marked_arrangement_forgetful_geometry.md)
  also gives its open forgetful reconstruction and a proposed
  arrangement-first compactification; these do not cover arbitrary
  non-invariant repeated-cycle presentations.
- For arrangement blow-ups, restriction of the original universal scheme
  union need not give the reduced union on a special fiber. On finite
  endpoint-rank strata, the correct union is **re-formed** and is flat with
  the intended fibers. The [Hilbert-stratum refinement](../../results/arrangement_strata_and_orders.md)
  shows that constant Hilbert polynomial already forces those ranks locally
  constant on a reduced stratum; reduced CI arrangements with at least five
  components must be nonplanar at an endpoint. Normal flatness of all its infinitesimal neighborhoods
  remains an additional condition for its Rees blow-up to have the intended
  fibers. Independently, the [smooth separated model](../../arguments/torus/relative_arrangement_blowup_family.md#3-a-smooth-simultaneous-blow-up-model-on-the-resolved-quotient)
  has the desired fiberwise blow-ups and an exact section-space dictionary,
  now including arbitrary individual vanishing orders; it is not identified with the singular arrangement blow-up without
  principalization. The one-curve \(V_5\) contraction is known, but a
  complementary contraction for multiple curves across boundary strata is
  not constructed.

The provisional [cycle-first synthesis](../../arguments/torus/transverse_coefficient_realization_synthesis.md) adds complementary product-model equations, moving conormal maps, and the full plane-family criterion; the [marked configuration boundary](../../arguments/torus/marked_chow_configuration_boundary.md) and [two endpoint incidence systems](../../arguments/torus/marked_chow_endpoint_incidence.md) add distinct-marking geometry. The fixed-type plane-CI completion and its degree-labeled generator bundles are separate from the stable extension of marked pairs over collisions. The conductor and corner comparisons recover the same trace scalar and do not force its vanishing. Their compatibility with actual CI presentations remains a question about the image and fibers.

## Remaining questions and retained bounded tests

The [literature discovery review](../../literature/chow_realization_connections.md) gives an existing wonderful compactification of the character-incidence open over \(\mathbf C\). Compare the base and total layer arrangements to obtain a compatible relative model; endpoint rank strata and stable extension remain separate. The multigraded reconstruction criterion limits what one projection retains. Source-parameter geometry and limiting sectional discriminants give two further bounded tests, for the realization geometry.

The following are retained complementary tests, to pursue only when they inform the active geometric investigation:

- Beyond the settled linear/quadratic trace regime, retain the **same**
  two homogeneous equations in the full spectral and Jacobian memberships.
  A bounded candidate is type \((6,6)\), center \((x^6,y^6)\),
  \(\Theta=18\), with two-jets satisfying the new conditions. Determine
  the next class \([\Delta]_3\in A_9\otimes k[x_0,x_3]_3\) and its
  response to third-layer corrections through \(I_C\), jointly with the
  cubic trace vanishings. Stop after deciding whether it adds an
  unrepairable source condition or remains flexible. The power \(Q^9\)
  first becomes nonautomatic at normal order eight; its order-two truncation
  supplies no new test. This remains a bounded source comparison on the specified strata. Compare its expected understanding
  with collision geometry of the actual realization locus before pursuing it.

- Retain the actual pair and its sign transform, both Koszul presentations,
  their sum and intersection, and the
  [explicit section-hull fiber product](../../results/sign_symmetrized_source_defect.md).
  Determine what the marked presentation and multiplication impose beyond
  expected saturation torsion. Calibrate on actual sign-breaking
  zero-moment thickenings. In the generically curvilinear sector, compare
  the two first-normal lines and their coincidence/nonprimitive loci.
  A test that only finds the missing quadric or a nonzero Rao class adds
  no obstruction. The entirely thick sector needs its own source analysis.
- Use the [actual-family specialization maps](../../arguments/normal-geometry/source_specialization_and_linkage.md)
  with their embedded corrections and parameter characters, or the
  [endpoint interpolation profile](../../arguments/torus/boundary_section_cohomology.md).
  The maps already exist; their surviving classes and joint realization are
  the issue. The exact diagonal \((6,6)\) and \((5,8)\) endpoint models
  are excluded by cohomology and are no longer open probes.
- On a named source family, seek a new geometric cancellation condition
  for the [existing norm jet](../../arguments/torus/spectral_boundary_modulus.md).
  Ordinary norm existence is universal for actual pairs, and evaluating
  its aggregate jet reproduces the source residue. That evaluation alone
  is not a new test.

- On a specified endpoint-rank stratum, determine whether normal flatness
  holds for the re-formed union and whether its Rees family agrees with the
  restriction of the original Rees family. Start with the explicit small
  contact cases in the [relative arrangement argument](../../arguments/torus/relative_arrangement_blowup_family.md#7-direct-fiberwise-rees-blow-ups-a-completed-two-curve-model).
- Compare the smooth separated blow-up with the arrangement blow-up by
  testing whether the pulled-back arrangement ideal can be principalized;
  then determine whether any resulting map supports a multiple-curve
  analogue of the \(V_5\) contraction. A section-space identity alone does
  not provide that morphism.
- For the actual-equation incidence, choose a higher-degree collision
  stratum and test whether endpoint evaluation and properness conditions
  extend while retaining the same two generators. Use the
  [\((4,4)\) classification](../../results/quartic_chow_pencil_classification.md)
  as a control for both invariant and non-invariant pencils.
- In characteristic zero every \((4,5)\) CI with entire translated cycle
  has nonzero moment, so its ideal breaks sign symmetry. Comparisons
  with vanishing on actual sources in other bidegrees require their own
  cycle images. The single-support question remains open.
  [Quartic–quintic classification](../../results/quartic_quintic_ideal_fiber.md) ·
  [First-moment corpus review](../../arguments/torus/universal_first_moment_corpus_review.md)

## Arrangement-first compactification

The reusable projective all-subsets configuration model, its compatible
forgetful maps, flat family of sources mapping to \(\mathbf P^3\), and the
distinction between that flat source and its possibly nonflat embedded image
are now recorded in the
[marked-arrangement argument](../../arguments/torus/marked_arrangement_forgetful_geometry.md#7-arrangement-first-compactification).
That construction is a proposed compactification of arrangements; it does
not assert a universal flat family of embedded unions or an unrestricted
complete-intersection locus.

The [fixed-arrangement pencil marks](../../arguments/torus/marked_pencil_test_curves.md)
and [stable test-point pullback](../../arguments/torus/stable_marked_test_curve_pullback.md)
settle the auxiliary curve construction in their stated scope. To advance source
realization, the [common-equation collision tests](../../arguments/torus/framed_collision_restrictions.md)
and [weighted character incidence](../../arguments/torus/marked_character_and_residual_tests.md)
must be compared with actual embedded transverse structures. The intrinsic
boundary with joint variation, rather than auxiliary boundary chosen to
ensure log ampleness, remains open; deletion of a marked translate is
not in general a map on the actual CI locus.
