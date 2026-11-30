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
\(C=[s^4:s^3t:st^3:t^4]\subset\mathbf P^3\) and its transverse translates
\(C_{u,v}=[s^4:s^3t:u st^3:v t^4]\), \((u,v)\in T=(\mathbf G_m)^2\).
The question concerns actual proper homogeneous two-surface intersections
whose **entire fundamental cycle** is a positive integral sum of these
translates, with degree exhausted. It allows multiple and nonreduced
translated components but no other curve components. It is not the
sole-support problem alone, and it asserts no characteristic-zero STCI result.

## Question

For degrees \((a,b)\) and \(m=ab/4\), can the cycle, Hilbert, and actual
equation-incidence descriptions be connected strongly enough to construct or
obstruct a proper pair realizing a full translated cycle? In particular, can
the embedding and boundary conditions lost by the Chow quotient be recovered
from endpoint data and the same two global equations?

### Current first-moment probe

The current investigation asks what **two actual global homogeneous
equations**, together with their entire translated-support condition,
force on \(M_1\) and their residues. The direction is from the source
equations to restrictions on residue, not from residue data to reconstruction
of the cycle or scheme. The spectral polynomial \(H_Z\) and a second
transverse construction matter as simultaneous identities in the **same**
two-generated ideal. Understanding their compatibility is an objective in
its own right; a quick STCI obstruction is not presumed.
The unresolved UM1 question remains: why should the spectral
polynomial \(H_\sigma(T,1)=\prod_i(T-u_i/v_i)^{n_i}\) be depressed in
the distinguished quadric-pencil coordinate for every actual complete
intersection with full translated support? The target includes arbitrary
non-invariant repeated structures. An arbitrary translation of the spectral
coordinate, containment of a translate, or a bounded determinant truncation
does not establish this assertion.

The renewed November 23 reassessment changes the source question. Actual
sign symmetry yields stronger carrier and source-plane exclusions, but
sign-breaking repeated CI controls already exist. The direct conjugate-pair
fiber product now presents the section defect from the original equations;
family cohomology and linked-colon base change give other exact comparisons.
The question concerns their marked multiplication and source maps, not
existence of an unspecified map or a nonzero abstract defect. The strategic
queue compares this with endpoint interpolation, the actual carrier norm
jet and whole elliptic inverse support. Full spectral classification is not
a prerequisite to UM1, and UM1 is not a prerequisite to those other routes.

## Motivation

[Full torus boundaries (STCI-F-0001)](../../frameworks/torus-supported-boundaries/index.md),
[embedded torus quotients (STCI-F-0002)](../../frameworks/embedded-torus-quotients/index.md),
and [global equation realization (STCI-F-0006)](../../frameworks/global-equation-realization/index.md)
motivate this investigation: respectively, moving supported equations,
embedded quotient limits, and realization by actual homogeneous equations.
The central interface is whether those objects encode compatible data for
the same proper equation pair.

## Findings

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
  \(\Theta=2M_1\) holds in every characteristic different from two, but
  universal characteristic-zero vanishing remains open. Jacobian weighting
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
  leaves only \((4,1)\) and \((3,2)\) unexcluded in characteristic zero.
- [Actual sign symmetry and ACMness](../../results/chow_acm_parity_vanishing.md)
  force \(M_1=0\), without a CI presentation or fixed Hilbert numerator,
  in characteristic different from two. Thus both invariant pure hulls
  of a hypothetical characteristic-zero sole-supported CI must be non-ACM.
  Nonzero moment requires a [nonstandard-sign generator in the head of
  the finite section defect](../../arguments/torus/chow_section_parity_defect.md).
  The single reduced quartic exhibits this defect. Direct symmetrization
  now supplies an actual-source presentation; compatibility of its marked
  multiplication with nonzero moment remains unresolved.
- The [Hilbert-scheme form](../../arguments/torus/chow_hilbert_symplectic_form.md)
  gives \(f^*\omega=2M_1\,dx_0\wedge dx_3\), including repeated
  components. An exact twisted-cubic-plus-line control shows that endpoint
  collapse and a Gorenstein central fiber alone do not force isotropy.
  The [boundary-modulus interpretation](../../arguments/torus/spectral_boundary_modulus.md)
  makes depression equivalent to triviality in
  \(J(\mathbf P^1,2\infty)\simeq\mathbf G_a\). The additive target
  is constructed; compatibility with actual CI/Cartier relations is not.

- **UM1 remains a conjecture.** If a proper actual CI \(Z=V(F_a,G_b)\) has
  \[
  [Z]=\sum_i n_i[C_{u_i,v_i}],\qquad n_i>0,\qquad \sum_i n_i=ab/4,
  \]
  then the proposed conclusion is \(\sum_i n_i u_i/v_i=0\). This includes
  repeated translated components with their cycle multiplicities. The
  [proof boundary and recognized special cases](../../arguments/torus/universal_first_moment_proof_boundary.md)
  do not establish the general non-invariant nonreduced case.
- The first moment has equivalent Chow-coordinate, actual-resultant, and
  first-normal-jet expressions **on the full translated-cycle incidence**;
  these identities do not force it to vanish. The [moment and resultant
  arguments](../../arguments/torus/transverse_chow_moment_realization.md),
  [Jacobian and first-jet bridge](../../arguments/torus/spectral_jacobian_first_jet_bridge.md),
  and [full-Chow envelope](../../arguments/torus/full_transverse_chow_pullback_envelope.md)
  own the formulas and their exact scope. The latter's UM1 implication
  remains open; its proof owner records the precise scoped reconstruction
  and inherited inputs.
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

## Remaining questions and bounded tests

The following are **proposed tests**, not a priority ranking:

- Beyond the settled linear/quadratic trace regime, retain the **same**
  two homogeneous equations in the full spectral and Jacobian memberships.
  A bounded candidate is type \((6,6)\), center \((x^6,y^6)\),
  \(\Theta=18\), with two-jets satisfying the new conditions. Determine
  the next class \([\Delta]_3\in A_9\otimes k[x_0,x_3]_3\) and its
  response to third-layer corrections through \(I_C\), jointly with the
  cubic trace vanishings. Stop after deciding whether it adds an
  unrepairable source condition or remains flexible. The power \(Q^9\)
  first becomes nonautomatic at normal order eight; its order-two truncation
  supplies no new test. This probe does not inherit a higher expected-payoff
  ranking than the independent carrier or elliptic questions.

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
- For the actual-equation incidence, test whether endpoint evaluation and
  properness conditions extend over a chosen collision stratum while
  retaining the same two generators. The reduced \((4,4)\) model is an
  available bounded test; its conclusions must not be promoted to
  non-invariant or nonreduced equation pairs without a separate argument.
- For UM1, the exact remaining gate is to derive vanishing of the
  distinguished first-moment coefficient from the full support of the same
  actual equation pair. The [corpus review](../../arguments/torus/universal_first_moment_corpus_review.md)
  compares the existing approaches and records why moment identities,
  invariant cases, and endpoint budgets alone do not settle it.

## Arrangement-first compactification

The reusable projective all-subsets configuration model, its compatible
forgetful maps, flat family of sources mapping to \(\mathbf P^3\), and the
distinction between that flat source and its possibly nonflat embedded image
are now recorded in the
[marked-arrangement argument](../../arguments/torus/marked_arrangement_forgetful_geometry.md#7-arrangement-first-compactification).
That construction is a proposed compactification of arrangements; it does
not assert a universal flat family of embedded unions or an unrestricted
complete-intersection locus.
