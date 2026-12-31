---
id: STCI-F-0002
type: framework
title: Embedded torus quotients and projective endpoint descent
status: in_use
scope: "#scope"
bridges: "#bridges"
relations:
  - kind: uses
    from: [STCI-R-0051, STCI-R-0052, STCI-R-0053, STCI-R-0056, STCI-R-0072, STCI-R-0115, STCI-R-0116]
    to: [STCI-F-0002]
    at: "#available-results"
  - kind: limits
    from: [STCI-R-0054]
    to: [STCI-F-0002]
    at: "#embedded-controls"
---
# Embedded torus quotients and projective endpoint descent

## Scope

Work over an algebraically closed field and the fixed quartic torus action.
On the dense coordinate torus use
\(x=(1,t,t^3u,t^4v)\). A finite *embedded* quotient
\(B=k[u^{\pm1},v^{\pm1}]/K\), of length \(0<n<\infty\), determines a constant
family of orbit closures and its projective scheme image. The full maps from
the Laurent ring are data: an abstract isomorphism class of Artin algebras
does not determine this image. Keep every characteristic restriction of an
example or descent assertion.

The constant-image results do not by themselves cover moving transverse quotients.

For cycle coordinates use the [homogeneous paired Chow formulation](../chow-realization/index.md#scope).
The Laurent algebra here is retained to study embedded multiplication and
its orbitwise variation. The characteristic-zero product cycle space is
\(\operatorname{Sym}^m S\), including repeated and boundary factors; the
actual moving quotient and its endpoint descent are additional source data.

### Universal full-Chow envelope above every moving quotient

The [Chow realization framework](../chow-realization/index.md) follows
the same cycle back to actual equations and their multiplicities.
The [full two-dimensional Chow pullback](../../arguments/torus/full_transverse_chow_pullback_envelope.md)
supplies a canonical constant **fat-point**
algebra above *every* actual translated-cycle
CI, with no invariant-ideal hypothesis.
For \(\sigma=\sum_i n_i[(u_i,v_i)]\),
\[
 B_\sigma=
 k[u^{\pm1},v^{\pm1}]/
       \bigcap_i\mathfrak m_i^{n_i},
 \quad
 \dim B_\sigma=\sum_i\binom{n_i+1}{2}.
\]
The full Chow form, pulled through
the first degree-four three-monomial
torus quotient and its opposite
chart, gives \(2(m+1)\) explicit
homogeneous ideal-membership conditions
for any realizing CI.
The resulting actual finite-flat algebra
over the intrinsic orbit coordinate
\(t\in\mathbf G_m\) is a **rank-\(m\)
moving quotient** of
\(B_\sigma\otimes k[t^{\pm1}]\),
with kernel rank
\(\sum_i\binom{n_i}{2}\).
Its norm of \(X+uY+vZ\) is the
**complete transverse Chow form**;
its trace of \(u/v\) is \(M_1\).
The quotient is forced constant for
reduced cycles, while each double
component adds a moving \(\mathbf P^1\)
normal-direction choice.
Unlike R-0051–R-0056, this is a
**necessary constant envelope for an
arbitrary moving CI quotient**,
not a claim that every moving quotient
comes from a constant embedded image.
Both endpoint descent and generation
by **two actual homogeneous equations**
remain essential. The normalized quartic–quintic pair has a quotient
of this envelope with \(M_1=1\), disproving universal first-moment
vanishing in characteristic zero.
[Explicit equations and cycle](../../results/quartic_quintic_nonzero_first_moment.md)
The [minimal constant envelope and source extension](../../arguments/torus/minimal_constant_envelope.md)
refine this comparison using the actual full endpoint interpolation
pencil: the annihilator gives the least constant envelope, the
coefficient ideal gives the greatest common constant subscheme,
and the pulled-back Koszul extension is nonsplit. The
[pooled equation-space gap test](../../arguments/torus/pooled_equation_gap_certificates.md)
is intrinsic to the homogeneous ideal, including all generator
choices; the powered (8,10) control limits the fiber-only mechanism
uniformly in the nonzero shear, rather than proving general failure.

The [equation-source response theorem](../../arguments/torus/second_layer_source_compatibility.md)
shows that all the specified linear/quadratic trace conditions, including
the leading translated-cycle Jacobian class, admit arbitrary source residue
at every regular binary center in degrees at least five. This neither
realizes arbitrary \(M_1\) on translated cycles nor supplies the moving
quotient's full norm and descent. Further source restrictions must retain
more than those tests of the same equations.

The [residue moment dictionary](../../arguments/torus/residue_moments_and_joint_spectrum.md)
recovers the full paired cycle from a finite shifted residue tower, resolving
collisions of quadric parameters by higher second-coordinate moments.
The earlier \((H,K)\) package retains only their first moment in each
collision group. Separate marginal spectra can coincide even for different
actual reduced CI arrangements. The full joint spectrum still forgets
the nilpotent multiplication of the moving quotient; the
[cycle/scheme comparison](../../arguments/torus/residue_cycle_and_scheme.md)
gives actual flat controls of that distinction.

The [endpoint-slope calculation](../../arguments/torus/residue_cycle_and_scheme.md#endpoint-slope-cyclicity-can-change-in-the-same-fixed-cycle-family)
sharpens this distinction: in that fixed-cycle \((8,8)\) family the slope's
minimal-polynomial degree changes from twelve to the full rank sixteen,
while its characteristic polynomial, central binary CI and first residue
stay fixed. Thus the endpoint cyclicity hypothesis is genuine embedded
source data even when the entire paired Chow cycle has been recovered.

The [missing-coefficient determinant](../../arguments/torus/opposite_endpoint_moment_compatibility.md)
is exactly the moment times a cyclicity determinant. It vanishes throughout
this balanced family, while the evaluation rank changes from twelve to
fifteen. The [quartic–quintic control](../../arguments/torus/opposite_endpoint_moment_compatibility.md#the-quarticquintic-counterexample-has-full-evaluation-rank)
has full evaluation rank five at both ends. The minimal polynomial
records the scheme image of the spectral function, while the characteristic
divisor retains all generic lengths; replacing the latter by the former
can lose the weights in the first moment. A depressed source divisor with
proportional root lengths is sufficient, with uniform finite flatness a
stronger structural condition. Neither is supplied by endpoint rank loss.
The [source deformation comparison](../../arguments/torus/actual_ci_chow_deformation_geometry.md)
also proves different full Chow differential images at the fixed-cycle
sources; its witness leaves the translated incidence and does not force
first-moment variation there.

The [opposite quadric–cubic Chow polarization](../../arguments/torus/weighted_chow_quadric_cubic_polarizations.md) sharpens the constant fat-envelope source below: two degree-\((2m,\ldots,3m)\) coefficient chains, sharing the quadric-spectrum term, generate **the same dense-torus ordinary-power envelope** and have combined radical exactly the translated support. Their first opposite polars satisfy a homogeneous syzygy with coefficient \(M_1\). This gives lower-degree input for comparing the **same actual global two-generator quotient** with the moving-quotient and two-endpoint descent theorems. It does **not** extend the sole-supported movement bounds R-0072 to multiple supports, nor prove first-moment vanishing.

**Saturation correction.**
The [spectral-interpolation review](../../arguments/torus/spectral_interpolation_and_polar_saturation.md)
proves that the *two*
opposite polarized fat-point
envelopes are the **same**
after restriction to the
dense ambient torus.
An actual full-support CI
is saturated by the
coordinate product, so
opposite-polar membership
is automatic from one
chain; the syzygy containing
\(M_1\) is not an
independent obstruction.
What remains is a
**moving finite quotient
of the single canonical
fat-point source**, with
the correct norm and
two-endpoint global descent.
When the quadric parameters
are distinct, the
entire paired configuration
is compactly encoded by
the spectral polynomial
\(H\) and an interpolation
polynomial \(K\), with
\(K/H\) residues
\(n_i/u_i\), even for
nonreduced multiplicities.

## Mathematical scope and interfaces

This approach studies **embedded finite torus quotient images**, their
projective endpoint contractions, contact geometry, and comparisons with
moving torus degenerations. The [complete quotient proof](../../arguments/torus_embedded_quotients.md)
and [endpoint image theorem](../../results/orbit_image_endpoint_polynomial.md)
give constant-image controls. The [intrinsic endpoint-fiber comparison](../../results/intrinsic_limits_endpoint_fibers.md)
determines pure parts and embedded lengths under its hypotheses, but does not
resolve the full source-realization question in the
[Investigation](../../investigations/quotient-hilbert-comparison/index.md).
For CI origin, retain the pure image's free section hull and finite vertex
defect separately from the full limit's finite endpoint correction. The
[section-cohomology comparison R-0115](../../results/pure_boundary_section_cohomology.md)
constrains the whole splitting profile and computes its cohomology by one
two-endpoint interpolation map on the actual embedded algebra. The
[actual-family specialization account](../../arguments/normal-geometry/source_specialization_and_linkage.md)
provides canonical cohomological sources for the pure section defect;
their allowed images under a two-equation presentation remain the issue.

The [pure fixed sextic classification R-0154](../../results/pure_fixed_sextic_exclusion.md) rules out every pure full limit of a hypothetical sextic CI by this first-cohomology comparison. Both full limits must have embedded structure. The [actual-point calculation](../../arguments/torus/supported_actual_attracting_points.md) also separates one-sided supported orbits from their tangent spaces. The impure incidence remains open.

Independently, [symmetrizing the actual ACM source](../../results/sign_symmetrized_source_defect.md)
identifies its invariant union's section defect with the torsion of
\(S/(J+\tau J)\), including its equivariant sign twist. This is an
explicit source comparison before degeneration, distinct from the
endpoint correction and the pure torus limit's section defect.
The [supported-boundary approach](../torus-supported-boundaries/index.md)
provides complementary full-ideal and opposite-limit techniques; neither
approach excludes studying the other's degenerations. Contact, polarization,
and conductor constraints meet in [contact and global descent](contact_and_global_descent.md#the-approaches-and-their-exact-reach).

The paired point projections give an intermediate finite modification,
distinct from the full separated transverse algebra. Its
[first-blowup conductor duality](../../arguments/torus/paired_endpoint_conductor_duality.md)
imposes reduction-number bounds and complementary two-endpoint
restriction. The [joint joining-line test](../../arguments/torus/paired_endpoint_conductor_line.md)
detects sections requiring both endpoint modifications and constrains
one homogeneous generator along the endpoint line when the relevant
truncated conductor rank is positive. These are actual-CI necessities,
not realization from arbitrary independent endpoint algebras.

## Available results

The [involutivity and finite endpoint contact theorem R-0116](../../results/involutive_weight_limits_and_endpoint_contact.md) distinguishes the automatic pure-image condition from the remaining full-boundary condition.

[R-0072](../../results/torus_quotient_movement_bounds.md) bounds the
splitting degrees and the generic secant and tangent ranks of the entire
moving quotient of a characteristic-zero defining pair. Its endpoint
inequality compares the two kernels in the same transverse coordinates.
The fixed-involution refinement bounds the common quotient at \(r,-r\)
by \(m-\lceil(4b-7)/7\rceil\) for general \(r\); in particular the
embedded quotient cannot factor through \(r\mapsto r^2\).
The [one-summand control](../../arguments/torus/tropical_thickenings_and_endpoint_duality.md#one-moving-summand-with-the-complete-intersection-polynomial)
has the CI Hilbert polynomial in arbitrarily high degree and fails the
splitting bound.

The [upper movement bound](../../results/positive_summand_upper_bound.md) uses the joint coefficient ideal, endpoint interpolation and Gorenstein duality to bound the same splitting above; it also supplies an exact least-positive-degree syzygy test. The [tangent reconstruction](../../results/tangent_attachment_reconstruction.md) identifies the first-order relation bundle from the full vertical components of a curvilinear-generic singleton. It does not infer higher layers or realize arbitrary attachments.
The [weighted endpoint cutoff R-0180](../../results/weighted_endpoint_conductor_cutoffs.md) extends the degree constraint to whole arrangements and yields exact local conductor powers at regular weighted initial ends and branchwise splitting symmetry when both ends are regular. The [Jordan constraint R-0181](../../results/endpoint_spectral_partitions.md) forces a spectral section of an actual singleton to jump somewhere on the completed orbit. Equal-block residual divisibility pertains to the actual projective algebra.

The [normal-direction cost R-0182](../../results/normal_direction_vertical_cost.md) distinguishes ambient balanced and quotient directions and constrains vertical cycle weight for a constant order-one direction. The [moving determinant R-0183](../../results/moving_orbit_resultant_recovery.md) measures the two endpoint divisors and recovers the existing paired Chow cycle with multiplicities; it does not recover the embedded primary structures.

The [normal graph reconstruction R-0185](../../results/paired_contact_graph_reconstruction.md) derives a scalar/coprimality test from the two test-section Cartier divisors. Projection to the secant base forgets signs and common projected divisors; a trace on the entire finite primary summand retains the two lengths. This is one-graph reconstruction, not global equation realization.

For multiple supports, [orbit endpoint interpolation](../../arguments/torus/orbit_endpoint_interpolation.md#the-interpolation-formula)
recovers each splitting and the pencil of transverse fiber modules.
The [summed bound for a surviving homogeneous multiplier](../../arguments/torus/orbit_mark_forcing.md#the-test-at-one-point)
extends the splitting estimate using the contacts between branches at
both ends. The secant and tangent statements above retain their original
single-support hypotheses.

[R-0051](../../results/constant_embedded_orbit_image.md) constructs the finite
image and its pure Cohen–Macaulay structure.
[R-0052](../../results/orbit_image_endpoint_polynomial.md) measures its two
endpoint image lattices and gives
\[
P_{Z_B}(d)=4nd+n-\delta_0-\delta_\infty.
\]
[R-0053](../../results/constant_quotient_equation_criterion.md) uses the actual
homogeneous equation spaces: a degree-\((a,b)\) realization requires a
gcd-one pair in those spaces and degree exhaustion \(ab=4n\).
[R-0056](../../results/pure_curve_degree_exhaustion.md) supplies the separate
purity argument that turns inclusion and degree exhaustion into scheme
equality. Equal degrees of unrelated schemes would supply no such conclusion.
The [complete quotient argument](../../arguments/torus_embedded_quotients.md)
retains the construction, proofs, examples, and characteristic comparisons.

## Embedded controls

[Deleting positions](../../arguments/torus/marked_configuration_boundaries.md)
changes the flatness question when comparisons or targets change.
[Deleting embedded layers](../../arguments/torus/marked_embedded_deletions.md)
keeps the actual ideal, including the surjectivity test for coincident
predecessors. [Marked contractions](../../arguments/torus/endpoint_motion_and_lifts.md#what-a-marked-contraction-forgets)
distinguish the constant part from motion and physical endpoint lifts.

[R-0054](../../results/embedded_quotient_endpoint_counterexamples.md) preserves
distinct embeddings with isomorphic abstract algebra and their different
endpoint images, including characteristic-dependent behavior and non-Gorenstein
local structure. Defect lengths alone do not determine the full gluing algebra.
They also do not determine the two-lattice interpolation ranks. The
[diagonal-algebra exclusion](../../arguments/torus/boundary_section_cohomology.md#3-diagonal-endpoint-algebras-can-fail-despite-finite-correction)
rules out \(u=v=1+\epsilon\), \(\epsilon^n=0\), as either endpoint of a
sole-supported CI\((a,b)\) when \(n=ab/4\le a+b-3\). In the surviving
degree range this excludes \((a,b,n)=(6,6,9),(5,8,10)\), up to degree
exchange, even when finite corrections repair the Hilbert polynomial.
This cohomological statement is characteristic free; when
\(n\ge a+b-2\), the full diagonal profile passes every twist test.
[R-0055](../../results/flat_collision_of_orbit_images.md) gives a controlled
collision with verified relative image lattices; constancy of one numerical
defect is not its flatness proof.

The positive-characteristic prescribed quartic control
[R-0021](../../results/quartic_mu4_degeneration.md) retains its own stated
scope. Its flat integral model has three residual quartics on the geometric
generic fiber. The [normal filtration calculation](../../results/quartic_normal_initial_base_change.md)
exhibits failure of associated-graded base change, a different operation from
base change of the projective image. The [finite specialization checks](../../arguments/quartic_specialization_and_symbols.md#finite-quartic-replay-evidence)
replay identities for this pair and the fixed quartic's degree-four symbols.
Actual equation recovery after projective contraction still requires the
embedded quotient and the homogeneous source test.

### Quadrics and cubics as the two quotient characters (PR #173)

The [intrinsic spectral–Jacobian bridge](../../arguments/torus/spectral_jacobian_first_jet_bridge.md)
replaces arbitrary affine quotient coordinates by the two homogeneous
characters
\(\xi=x_1x_2/(x_0x_3)\) and
\(\eta=x_0x_2^2/(x_1^2x_3)\). They determine the
unique containing quadric and a cubic scroll respectively, and
\(Q_\xi\cap R_\eta\) is exactly the translated quartic plus
two fixed endpoint ruling lines. Thus the full arrangement records
paired points in these two character coordinates; a quadric spectral
polynomial alone loses the cubic parameter and the pairing.
In linear transverse coordinates \([W:U:V]\), the alternative second
coordinate is \(\rho=W/V\), with \(\eta=\xi^2/\rho\).
The [mixed-residue control](../../arguments/torus/residue_moments_and_joint_spectrum.md#5-equal-marginal-spectra-different-actual-ci-cycles)
shows that even all three marginal spectra in \(\xi,\rho,\eta\)
can agree for different actual reduced CI cycles. The paired polynomial
or equivalent mixed moments retain the missing attachment of coordinates.
The companion Jacobian identity is valid in the actual nonreduced
CI ring, but does not reconstruct all nilpotent multiplication from
its cycle. The first-jet residue pairing recovers \(2M_1\) under the
entire translated-cycle hypothesis.
[STCI-R-0089](../../results/quartic_quintic_nonzero_first_moment.md)
gives an actual quartic–quintic quotient with trace \(M_1=1\) on the
rank-five separated spectral model. The weighted polynomial and the
marked pairing retain different information from the full nilpotent
multiplication.

The provisional [moving neighborhood/conormal comparison](../../arguments/torus/transverse_neighborhood_motion_and_conormal.md) interprets longitudinal differentiation as the second fundamental form of the kernel in the fixed envelope. The exterior square can lose motion, and the separated closure's conormal need not be locally free at the endpoints. The [first conductor layer](../../arguments/torus/tropical_thickenings_and_endpoint_duality.md) identifies the simple-pole matching hyperplane by evaluation at the unit, not by the total lattice index. Neither comparison establishes global realization or extends the sole-support movement bounds.

## Bridges

The [cyclic cusp comparison](../../arguments/torus/strict_cusp_graph_gap.md#comparing-the-actual-and-canonical-orders-when-the-spectrum-is-cyclic) places the canonical spectral representative and the actual longitudinal graph in the same generic algebra when the spectral element generates it. Their integral indices can still vary over the same Chow point. The weighted characteristic polynomial cannot replace the actual order.
The [strict-graph linkage calculation](../../arguments/torus/spectral_subcycle_linkage.md#what-the-actual-strict-graph-preserves) transports both colons while restricting the linked dualizing module by the conductor. This uses the full generic algebra and does not require cyclicity.

The [comparison investigation](../../investigations/quotient-hilbert-comparison/index.md)
connects this lens to [full supported Hilbert boundaries](../torus-supported-boundaries/index.md).
For a proper degree-\((a,b)\) pair with sole reduced support \(C_0\), the
investigation points to the separate finite-modification and strict-movement
proofs. In characteristic zero or characteristic \(p>0\) with \(p\nmid ab\),
the embedded quotient has positive degree. Its endpoint budget constrains
one moving object. [R-0070](../../results/intrinsic_limits_endpoint_fibers.md)
determines the pure parts of both intrinsic limits and their two embedded
lengths from the corresponding endpoint fibers. The full opposite-endpoint
algebras and moving generator incidence remain open. The pure section hull
must pass cohomological semicontinuity. By contrast, the
[nonstandard-parity condition](../../arguments/torus/chow_section_parity_defect.md)
is automatic for every sole-support constant image in characteristic zero,
with no CI-origin premise. It describes the multiplication and extra
sections that an actual source would have to induce, rather than filtering
the endpoint algebras independently. Endpoint \(T\), vertex defect \(D\),
and the finite contact map on \(T\) are separate retained data.

Use the relative image map in R-0070 when comparing an embedded quotient
and an intrinsic limit, together with the actual-family cohomological
specialization maps when comparing section defects. Recovering the full
special equation module requires further data. Even the two completed endpoint presentations of
one raw equation family can lose first-layer classes along the disjoint
coordinate line. The [endpoint kernel formula](../../results/endpoint_equation_torsion.md#statement)
specifies what that restriction detects. Applying it to a proposed
transverse quotient first requires actual homogeneous equations for the
same family. Any finite prescribed-degree test must retain
the actual source image and establish properness.

## Coverage boundaries

Constant quotients do not cover nonconstant moving families; curvilinearity
or a fixed abstract quotient type requires a coverage argument. The
[finite controls](../../arguments/torus_sextic_residuals.md#finite-replay-evidence)
check identities but do not establish image descent or projective realization.

The [finite primary canonical colon identity](../../arguments/residuals/first_graph_finite_transfer.md#local-canonical-ideal-version-and-several-marked-points) supplies an actual curve-conductor comparison in transverse charts with identical generic algebras. With an image residual it uses the attachment ideal, not the conductor of the ambient surface. The [semigroup primary computation](../../arguments/torus/fixed_carrier_chow_arrangements.md#all-order-primary-structure-and-attachment-on-the-classified-carrier) gives explicit layer indices on the classified carrier.

## From contact to descent

[Contact and global descent](contact_and_global_descent.md) compares the
Jacobian, polarization root, and the full endpoint conductor. The rank of
the moving family, its multiplication, and the contracted endpoint
subalgebras constrain the image together. Comparing with an
[arithmetic collision](../arithmetic-supported-lifts/index.md) requires
checking normal specialization separately from the projective family.

### Reduced cycles and the first nonreduced gap

For [specified reduced Chow cycles](../../arguments/equations/chow_polytope_rigidity.md#realization-of-a-reduced-chow-matched-cycle),
purity forces a reduced scheme and closes the invariance gap in
testing actual generators. On the partial diagonals, the
[exceptional \((4,4)\) orbit](../../arguments/torus/quartic_chow_pencils.md#classification)
has generic length two on each of two translates and full opposite
limits gaining embedded length two at opposite endpoints. Its
[relative different](../../arguments/torus/chow_endpoint_different.md)
recovers the reduced support count and the endpoint normalization
colength from the actual finite pencil algebra.

The [exceptional quartic](../../arguments/torus/quartic_hilbert_chow_limits.md#hilbert-over-chow-and-the-characteristic-two-collision)
is an exact control: a nontrivial \(\mathbf G_m\)-orbit of Hilbert
points has a **constant Chow point**, but its two full flat limits
acquire different embedded endpoint corrections. The
[Hilbert--Burch normal-map model](../../arguments/torus/quartic_chow_pencils.md#hilbert--burch-and-first-normal-interpretation)
retains first-normal data invisible to Chow. The
[geometric classification](../../arguments/torus/quartic_chow_pencils.md#proof-route)
is now complete: linkage excludes asymmetric multiplicities,
and the canonical module of the Hilbert--Burch resolution
with restriction to the residual line forces the
\(\lambda\)-orbit. This applies to actual proper quartic
pencils over the fixed two-support cycle, not arbitrary
embedded torus-quotient families. In
characteristic two, the same formulas give a non-invariant quartic
single-support complete intersection, a \((2,2)\) splitting that
contrasts with the binomial \((1,1,1,1)\) split in characteristic
zero. The [relative different](../../arguments/torus/chow_endpoint_different.md#classical-discriminant-and-index-interpretation)
measures the reduced endpoint normalization lattice, not the
complete Hilbert lift or its limit corrections.

For the characteristic-zero \((4,5)\) cycle \(3[C_{1,1}]+2[C_{1,-1}]\),
linking its reduced support gives a line-bundle quotient on \(C_{1,1}\).
The return link recovers both generators and leaves one parameter
\(\lambda\in\mathbf G_m\) over the full cycle. Prescribing only the
binary spectrum also leaves the common scale of the two paired factors
free. Within the translated CI locus the respective fibers are
\(\mathbf G_m\) and \(\mathbf G_m^2\). For arbitrary repeated cycles,
which moving quotients admit two global generators remains open.
[Quartic–quintic ideal fiber and spectral projection](../../results/quartic_quintic_ideal_fiber.md#geometry-of-the-fiber)


### From endpoint contacts to local divisor classes

The [orbit-lattice/contact theorem](../../arguments/torus/fixed_surface_restriction_lifts.md#local-index-lattice-and-contact-capacity-of-symmetric-arrangements) supplies an intersection-theoretic use of the two-branch endpoint length: actual mate relations bound local index orders, and at odd-index smooth or Du Val common endpoints the first-symbol vanishing cannot exceed the contact length (for the stated involution). For the exchanged sextic translates the two contact lengths are four. Together with the mixed Hodge pairing this excludes both endpoints being smooth or Du Val, independently reconstructed on November 23, 2026 at the scope recorded in the linked proof owners. It does not identify the completed nonreduced endpoint algebra or reconstruct a pair from its cycle.

## Universal translate incidence

Let \(T\) be the diagonal torus, \(H=T_C\), and
\(B=T/H\cong(\mathbf G_m)^2\), the genuine quotient torus. Its
universal translated curve has restriction maps
\(W_d\otimes\mathcal O_B\to\mathcal E_d\), where
\(W_d=H^0(\mathbf P^3,\mathcal O(d))\) and
\((\mathcal E_d)_\beta=H^0(C_\beta,\mathcal O_{C_\beta}(d))\).
These maps have constant rank because the translates are projectively
equivalent. Their kernels \(\mathcal K_d\) are vector bundles, and
\[
 \mathbf P_B(\mathcal K_a)\times_B\mathbf P_B(\mathcal K_b)
\]
parametrizes pairs together with a chosen entire translate they contain,
where the projective bundles are nonempty. Choose a splitting
\(B\to T\) and its diagonal linear lift. Transporting forms
trivializes each kernel as
\(\mathcal K_d\simeq H^0(\mathcal I_C(d))\otimes\mathcal O_B\).
Thus this incidence is noncanonically
\(B\times\mathbf P H^0(\mathcal I_C(a))\times
\mathbf P H^0(\mathcal I_C(b))\), empty if an equation space is zero.
A scalar change of the lift acts trivially on the projectivization.

This standard, trivial incidence construction packages the
[actual coefficient restriction kernels](../../arguments/torus/fixed_surface_restriction_lifts.md#translate-coordinates-constrain-actual-coefficients).
It does not impose properness, exclude coordinate-boundary components,
or compute transverse multiplicities. The smaller locus of proper pairs
whose **entire** cycle consists of translates has the Chow-polytope
criterion of [R-0074](../../results/chow_polytope_rigidity.md).
In characteristic zero the geometric pencils are classified in
\((4,4)\), and the proper \((4,5)\) CI space over its reduced translated
Chow orbit is \(\mathbf G_m^2\times\mathbf G_m\). The
characteristic-two quartic construction gives one single-support
example. The translated CI incidence in arbitrary bidegree remains open.
[Quartic pencils](../../results/quartic_chow_pencil_classification.md) ·
[Quartic–quintic orbit](../../results/quartic_quintic_ideal_fiber.md#geometry-of-the-fiber)

The [longitudinal cover comparison](../../arguments/torus/longitudinal_parameter_and_one_sided_covers.md) extracts the normalized parameter field of embedded ideals, compares the opposite physical coordinate via nilpotent Euler transport, and gives conditional singleton ramification tests. For minimal extra ramification, the [common remainder ideal](../../arguments/torus/longitudinal_recurrence_and_sheet_descent.md) tests descent on every sheet, not just at recurrence and stationarity. [Plane recovery and unit constraints](../../arguments/torus/singleton_degree_reduction_and_plane_units.md) describe the remaining freedom under a large second degree. The [marked relative ambient quotient](../../arguments/torus/marked_ambient_quotient_fans.md) treats the distinct cycle/mark configuration problem and its coarse fans.

For a fixed translate, the [common-quadric boundary](../../arguments/equations/common_quadric_chow_boundary.md)
describes the full special scheme when ambient cofactors are coprime and
first cancellation is nonzero on its containing quadric. With nonzero
cofactor restrictions of gcd class \((h_1,h_2)\), its exact normal image
is known and its kernel has dimension \((h_1+2)h_2\). For \(h_2=0\),
the resultant ideal is the squared center ideal and the graph is the
ordinary blowup; these centers are outside the closure of fixed-degree
sole-support pairs. For \(h_2>0\), the squared-ideal model fails and
the full higher-order graph remains open. The special-cycle
exclusion from the exact Chow-polytope fibre does not exclude the closure
of varying translate arrangements or determine moving transverse quotients.


The [signed higher cut and two-slice bounds](../../arguments/equations/common_quadric_higher_cancellation.md) now constrain disappearance of individual cofactor components, while the [full-pole and fixed-jet tests](../../arguments/equations/common_quadric_pole_interpolation.md) constrain simultaneous lifts on specified strata. Homogeneous controls show that disappearance itself is possible; these are not a complete graph description.
