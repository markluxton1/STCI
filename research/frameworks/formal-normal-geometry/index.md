---
id: STCI-F-0003
type: framework
title: Formal normal geometry of intersections containing the rational quartic
status: in_use
scope: "#fixed-setup"
bridges: "#simultaneous-realization-and-compatibility-problems"
relations:
  - kind: uses
    from: [STCI-R-0077]
    to: [STCI-F-0003]
    at: "#exceptional-geometry-and-components-downstairs"
  - kind: uses
    from: [STCI-R-0148, STCI-R-0151, STCI-R-0201, STCI-R-0207, STCI-R-0210, STCI-R-0217, STCI-R-0221, STCI-R-0222, STCI-R-0223, STCI-R-0225, STCI-R-0226]
    to: [STCI-F-0003]
    at: "#classical-primitive-exclusion-and-the-fixed-nonprimitive-defect"
  - kind: uses
    from: [STCI-R-0150]
    to: [STCI-F-0003]
    at: "#fixed-setup"
---
# Formal normal geometry of intersections containing the rational quartic

## Fixed setup

Let k be algebraically closed of characteristic zero and
\[
C=\{[s^4:s^3t:st^3:t^4]\}\subset\mathbf P^3_k.
\]
Use the [characteristic-zero conormal splitting](../../results/quartic_conormal_characteristic_jump.md)
to obtain \(N_{C/\mathbf P^3}\simeq\mathcal O_{\mathbf P^1}(7)^{\oplus2}\).

Let \(F,G\) define distinct integral surfaces containing \(C\), and set \(Z=V(F,G)\). **Do not assume** \(Z_{\mathrm{red}}=C\). The eventual STCI condition is a constraint to detect, not a standing hypothesis. In particular, a component of \(Z\) different from \(C\) may meet \(C\) at finitely many points, and the formal completion along \(C\) need not record its full global geometry.

A complete section of the **ambient twist** on the entire marked formal
neighborhood already determines a unique form. The
[polarized recovery theorem](../../arguments/equations/polarized_sections.md)
does not produce such sections from local generators. Even the ruling
retraction inside the quadric cannot extend to a first-order ambient
retraction, by the Euler sequence.

The [diagonal and transverse contact](../../arguments/normal-geometry/diagonal_and_transverse_contact.md)
comparison identifies the graph on the quadric as a pullback of the diagonal,
describes the actual first normal symbols at the two boundary degrees, and
compares the two surface neighborhoods in the same completion.
On a smooth cubic, [five points off the diagonal](../../arguments/carriers/smooth_cubic_diagonal_sections.md)
give the difference between formal sections and homogeneous equations.
On the [quartic pencil](../../results/quartic_pencil_contact_slopes.md), five
singular points account for different all-degree bounds with the same quadric cut.

### The first-jet symplectic residue of an actual Chow-matched pair

The [spectral–Jacobian calculation](../../arguments/torus/spectral_jacobian_first_jet_bridge.md)
uses the independently established mixed-minor/socle lemma without
normal flatness, saturated first relations or normal-order hypotheses.
For a proper CI whose **entire cycle** consists of translates,
\(A M_{12}-2B M_{03}\in(F,G)\) as a relation in the actual
nonreduced ring. The relative-residue trace converts the remaining
first moment into an alternating perfect Macaulay pairing of the
**first normal equation jets** along the canonically disjoint
projection line. The proper \((4,5)\) source of
[STCI-R-0089](../../results/quartic_quintic_nonzero_first_moment.md)
has this entire support and pairing \(2\), so the incidence admits
nonisotropic first jets. These first-normal layers are taken along a
line disjoint from \(C\). The conormal filtration along \(C\) measures
a different part of the embedded scheme.

The provisional [moving-neighborhood comparison](../../arguments/torus/transverse_neighborhood_motion_and_conormal.md) connects the conormal graph of an actual translated-cycle CI on the coordinate torus with the derivative of its embedded quotient in the fixed fat-point envelope. The socle-valued exterior square can forget longitudinal motion. The ordinary endpoint cotangent lattices and the conormal module of the separated closure must be distinguished from the pulled-back projective equation bundle; this does not extend the sole-support movement theorem or construct a global realization.

The [higher residue extraction](../../arguments/torus/residue_moments_and_joint_spectrum.md)
extends that first scalar to joint transverse moments; its depth grows with
the moment, and the \(j\)-th \(H_Z\) coefficient uses layers through
\(2j-1\) on the full translated incidence. Even the whole trace-derived
spectrum does not retain nilpotent multiplication: the
[flat square/curvilinear source comparison](../../arguments/torus/residue_cycle_and_scheme.md#4-same-cycle-and-central-pairing-different-generic-local-algebras)
keeps that spectrum and the central binary algebra fixed. Unweighted
residue duality with the actual multiplication remains a different object.

## Simultaneous realization and compatibility problems

For the reverse implication from the same actual equations to residue
restrictions, the [first-jet source gate](../../arguments/torus/first_jet_source_compatibility.md)
computes the leading class of the translated-cycle Jacobian identity at a
monomial binary center. Its constraints survive arbitrary higher corrections;
they force vanishing in the single-overlap sector, but not for general first
layers. This is a specific source restriction, not normalization of every
binary central CI or a complete support criterion.
The [second-layer classification](../../arguments/torus/second_layer_source_compatibility.md)
identifies the missing response with the central ideal's
\(\mathfrak{sl}_2\) stabilizer. The particular \(xy\)-response vanishes
only for ambient-axis pure powers; all quadratic responses have rank two
for powers in arbitrary independent linear coordinates and rank three
otherwise. Nonetheless, for every regular center and \(a,b\ge5\),
suitable first and second layers realize arbitrary \(\Theta\), zero
linear/square traces and the required mixed trace, on actual equations
through \(C\). This does not allow repairing every prescribed exceptional
first jet or identify the full source-incidence image as unrestricted.

The [two-slot boundary control](../../arguments/torus/spectral_toric_boundary_jet_control.md#matching-all-five-low-trace-values-at-arbitrary-boundary-depth)
strengthens the comparison simultaneously: for any finite opposite block-action
boundary depth \(N\), suitable actual proper containing pairs in degree
\(D=4(2N+4)\) match a reduced translated CI at both boundaries and have
arbitrary \(\Theta\) while satisfying all five low trace targets and the
leading Jacobian class. Their residual components remain outside the translated
family. The degree grows with \(N\); exact growing-depth support criteria
and fixed-rank whole-support tests retain their scope.

For any homogeneous form nonzero on a characteristic-zero CI supported on
the fixed quartic, its degree gives a lower bound on the generic length of
its multiplication image. The proof maps the last conormal layer of the
colon curve into the socle of the original CI. Applied to a differentiated
defining equation, this tests how many directions of the entire embedded
quotient move at first order. The bound concerns this intrinsic torus family
and uses no smooth-root or saturated first-relation hypothesis.
[Multiplier rank and its application](../../results/torus_quotient_movement_bounds.md#proof).

The problem is simultaneous realization of a generic local ideal, its embeddings in two carriers, and the ambient intersection.

At the generic point of C, choose a finite-colength ideal \(J_\eta\subset K[[X,Y]]\), where \(K=k(C)\), representing a candidate generic thickening \(T_\eta=\operatorname{Spec}(K[[X,Y]]/J_\eta)\). For the actual intersection, \(J_\eta=(F,G)K[[X,Y]]\) when this quotient has finite length. More generally, ask whether a candidate \(J_\eta\) can arise from a coherent ideal sheaf \(\mathcal J\subset\mathcal O_{\mathbf P^3}\) with \(\mathcal J\subset I_C\), whose generic completion is \(J_\eta\). Such a global realization can have extra components or special-point structure; no purity or STCI hypothesis is implicit.

There are **four interdependent tests**, not a sequential list of independent classifications:

1. **Abstract/generic thickening:** what finite-length \(K[[X,Y]]\)-algebras (with specified embedding in the formal normal plane) can occur, and what intrinsic invariants and deformations do they possess?
2. **Realization inside each carrier:** for integral surfaces \(X_F=V(F)\) and \(X_G=V(G)\) containing C, can the same thickening be embedded as a closed subscheme of each? In ideals, this requires \((F)\subset\mathcal J\) and \((G)\subset\mathcal J\) (and the corresponding containments after completion). Separate embeddings into unrelated abstract surfaces do not suffice.
3. **Ambient realization:** does the candidate thickening and its chosen normal embedding extend to a coherent closed subscheme of \(\mathbf P^3\) with the prescribed restrictions along C? This imposes global section, gluing, degree and normal-bundle constraints not visible over K alone.
4. **Joint compatibility and actual intersection:** can the *same ambient embedding* and the *same pair of global integral surface equations* realize all of the preceding data with \(\mathcal J=(F,G)\)? Merely having \((F,G)\subset\mathcal J\) shows the candidate thickening lies in the intersection; equality is stronger. To obtain an STCI, one must additionally prove \(V(F,G)_{\mathrm{red}}=C\), excluding extra components globally.

Thus the question is not only whether \(T\) lies in \(X_F\), in \(X_G\), and in \(\mathbf P^3\) separately, but whether these are **the same closed immersion and compatible factorisations**
\[
T\hookrightarrow X_F\hookrightarrow\mathbf P^3,
\qquad
T\hookrightarrow X_G\hookrightarrow\mathbf P^3,
\]
with the additional equality \(I_T=(F,G)\) when T is meant to be the full intersection scheme.

## Three distinct constructions

Write \(J=I_C\subset\mathcal O_{\mathbf P^3}\) and \(I=(F,G)\subset J\). Distinguish:

1. The \(J\)-adic completion of \(\mathcal O_Z=\mathcal O_{\mathbf P^3}/I\), with its induced filtration.
2. The normal cone \(\operatorname{Spec}_C\operatorname{gr}_{J\mathcal O_Z}\mathcal O_Z\), and its projectivization (which can lose information).
3. The scheme-theoretic intersection of the **strict transforms** of the two surfaces on \(E=\mathbf P(N_{C/\mathbf P^3})\subset\operatorname{Bl}_C\mathbf P^3\).

These are related, but generally not identical. In particular, the intersection on E is described by the leading normal forms of the individual surfaces, while the initial ideal of (F,G) may contain additional initial forms arising from combinations of generators. Saturation and higher relations matter.

Their comparison requires exact ideals and saturations, distinguishing
intrinsic data from dependence on chosen generators. For proved local comparisons
of full initial ideals and actual equations, see
[R-0030](../../results/local_filtration_comparison_defect.md).

The [normal-flat generic-CI consequence](../../results/normal_flat_comparison_specialization.md)
closes the punctual comparison question on that restricted locus: the
relative full initial ideal remains a two-generator CI and its equation
comparison defect vanishes. Off that locus the
[sharp local example and bounds](open_normal_geometry.md#punctual-relative-defect-under-sole-support)
give the minimum length nine in the split finite-flat model. The
projective example is on a line. Realization on this quartic is separate.
The [actual-source specialization sequences](../../arguments/normal-geometry/source_specialization_and_linkage.md)
compare section base change and linked-colon base change with different
correction modules. Cross-regime comparisons must name an operation
changing the actual object; generic curvilinearity and a binary generic
initial CI with both relation degrees at least two are disjoint hypotheses
on the same quotient.

At the generic point \(\eta_C\), after a choice of formal parameters, study \(I\subset K[[X,Y]]\), \(K=k(C)\simeq k(t)\). Orders \(r=\operatorname{ord}_C F\), \(s=\operatorname{ord}_C G\) and the leading forms provide the first layer, not a complete invariant. When \(C\) is an isolated generic component of the intersection, the length \(\ell_{K[[X,Y]]}(K[[X,Y]]/I)\) measures its generic multiplicity. The identity \(de/4\) for this length requires that C be the only one-dimensional component of the global complete intersection; it must not be imposed in the broader setup.

<a id="which-mixed-degree-pairs-truly-need-an-entirely-thick-analysis"></a>
### Which actual pairs truly need an entirely-thick analysis?

The [all-degree normal-replacement theorem](../../arguments/carriers/normal_carrier_divisor_geometry.md#47-unequal-degree-pairs-can-acquire-an-actual-normal-carrier) (independently reconstructed on November 23, 2026 at the scope recorded in the linked proof owner) characterizes precisely when the larger-degree generator system of a sole-supported CI admits a normal integral member: the generic transverse Artin algebra has embedding dimension at most one. Equivalently at least one first normal symbol is nonzero. Equal degrees are included. This is a property of the actual CI ideal, independent of its degree-compatible generators; two generic order-at-least-two generators cannot be changed into an order-one member of that system. A different thickening on the same reduced support is not excluded by this observation. The quadric bound gives this reduction for every hypothetical \((5,b)\) pair, and the graph bound for \((6,6)\). The Hodge equality and exact-index criterion then decide mate existence on a fixed normal carrier.

On a normal complex carrier with fixed order-one quadric cut C+R, [R-0168](../../results/fixed_quadric_symbolic_growth.md) identifies the actual symbolic residual colength ell_{n,p}=n b_p+d_{n,p} with these saturated multiplication defects and gives an exact slope comparison. Its auxiliary Z_n is distinct from the actual-pair occupied-quadric colon filtration of R-0165–0167.

The [almost-Cartier power–socle extension](../../arguments/carriers/normal_carrier_symbolic_torsion.md#normality-is-unnecessary-the-actual-almost-cartier-power-theorem) applies the same top-defect, symbolic-power, and first-layer arguments to any integral hypersurface carrier which is generically regular along the support: the DVR at its generic point and the surface's S2 property suffice for the necessary divisions. The [normalized Hodge/APic test](../../arguments/carriers/fixed_carrier_descent_and_cartier_models.md#the-normalized-hodge-matrix-and-downstairs-almost-cartier-indices) then identifies precisely when that local geometry can give a sole-support mate on the fixed carrier. Normality away from the curve is not a premise of these extensions. Generic embedding dimension two for the actual pair remains a separate case. The scoped correctness reconstruction of November 23, 2026 is recorded in the linked proof owner.

#### Entirely-thick sources and normalized graph geometry

The [branch valuation dictionary and exact marked-ideal Hodge gap](../../arguments/carriers/numerical_surface_pullback.md#branch-valuations-and-the-actual-first-blowup) now work also in the entirely-thick regime on a specified integral carrier. They identify the actual first-blowup coefficients with \(n_i-qe_i\) and put componentwise restrictions on the special exceptional contributions. Even without generic regularity, a no-vertical single-root carrier cannot admit a mate, and for two no-vertical branches the necessary rational intersection matrix and [Cartier cluster partition](../../arguments/carriers/numerical_surface_pullback.md#cartier-test-divisors-and-the-degree-three-per-order-boundary) are explicit. This is a bridge from generic transverse excess to normalized special-point geometry, not a classification of the filtered pair or its Rees valuations. The scoped correctness reconstruction of November 23, 2026 is recorded at the linked proof owners.

The first mixed pair where
**both** equations can have
normal order two is \((6,8)\):
the universal [graph residual
bound](../../arguments/residuals/blowup_residual_geometry.md#5-integer-strengthening-usefulness-region-and-exact-limitations)
specializes to \(K=80-10b\)
for \((6,b)\) with orders
\((2,2)\). It is positive at
\(b=6\), giving the established
\((6,6)\) exclusion of that
order pattern, but vanishes
at \(b=8\). This is a
**failure of the available
necessary bound**, not a
construction or a claim that
the higher-order algebra is
noncurvilinear everywhere.
It identifies a precise
interface where the full
initial ideal, higher normal
coefficients and actual
homogeneous sources cannot
be replaced by the normal
Hodge criterion. Neither
case's special geometry
has been silently promoted
to an all-degree result.

The [strict-carrier and finite-graph comparisons](../residual-construction/index.md#strict-carrier-compression-and-marked-finite-transfer)
retain the full pointwise top-defect, finite-modification and SC6
statements with their scopes. For formal normal geometry, the same
source has different saturated-layer and attachment data on the two
presentations of the first graph. SC6 recovers generic curvilinearity
on its specified mixed edge, not primitivity everywhere; the
marked-line comparison excludes the globally primitive mixed
\((6,8)\) row. Keep the exceptional geometry and original homogeneous
source conditions in this comparison.

### Classical primitive exclusion and the fixed nonprimitive defect

For the fixed embedding in characteristic zero the
[polar calculation](../../results/shared_singularity.md) forces a
common singularity in any defining pair. It includes the finite
contribution of the polar base. This closes the everywhere primitive
possibility left by [Ellia's finite list](../../literature/README.md#ellia).
The common singular locus is finite and nonempty for a generically
curvilinear pair and is all of \(C\) when both first symbols vanish.

An arbitrary pure embedded \(m[C]\), \(m\ge2\), has a
[socle test](../../arguments/equations/predecessor_residue_comparison.md#which-embedded-input-is-given)
using the least containing degree and the **largest** socle splitting
degree, even when the generic socle has rank greater than one.
For an incoming family the [converse](../../arguments/residuals/primary_specialization.md#the-incoming-family-and-its-converse)
uses instead the **minimum** of the special equation bundle modulo
torsion and a condition on the actual degree-\(b\) space. The
[sextic comparison](../../arguments/residuals/primary_specialization.md#the-sextic-comparison)
shows why the flat old part and the full new primary part must be
identified separately.

Before a last collision use [fixed traces](../../results/trace_and_residual_motion.md)
and the [equation module along the reduced curve](../../results/moving_predecessor_and_attachment.md).
At the limit compare [top normal multiplication](../../results/limiting_attachment_and_top_multiplication.md)
with the [canonical degree of the predecessor](../../results/canonical_degree_and_attachment.md).
The latter comparison requires generic curvilinearity of the
special pair. When both equations are singular along the curve,
[lower-order perturbations](../../results/normal_order_and_first_trace.md)
can pass all first traces. [Rescaling an actual motion](../../results/rescaling_and_descent_of_normal_forms.md)
adds a choice of directions over the function field.

The [smooth-model argument](../../results/smooth_surface_model_obstruction.md)
and its [next-layer comparison](../../arguments/normal-geometry/complete_intersection_next_layer.md)
distinguish local smooth charts, a single formal surface and an
abstract embedding in a smooth surface. The impossibility of a
one-step locally Gorenstein enlargement in the given embedding still
applies at the nonprimitive points. Primitivity of a shorter truncation
or of a strict transform has to be tested on that object separately.

At the incoming step the four coordinate sections lift even across a
common singular point. There the predecessor has Cohen–Macaulay type
two. The restricted equation module recovers the common zero scheme
and the unique quotient line under the actual proper-pair hypothesis.
[Incoming section and equation module theorems](../../results/penultimate_coordinate_sections.md).

For an integral surface and a generic principal equation, the
[socle line of the pure closure](../../results/socle_and_branch_variation.md)
measures whether the equation globalizes. On a surface normal off the
curve its [growth under powers](../../results/socle_growth_under_powers.md)
uses the largest required vanishing on any sheet above each point.
A bounded error can persist in the choice of generic unit.

The [early fifth-coordinate result](../../results/early_fifth_coordinate_loss.md)
couples the actual equations to the pure truncation graph in \(\mathbf P^4\):
at \(j=\lceil b/2\rceil\) it excludes quadrics through the projection center.
Complementary saturated layers and short-stage elimination force loss of
the omitted section by stage three in hypothetical (6,6) and (5,8) pairs.
The double-stage direction determines whether a lift survives; a pure
nonprimitive triple control
separates the layer-degree budget from this actual-equation obstruction.
This is not an exclusion of either whole bidegree.
The [uniform first-loss bound and complementary equations](../../results/first_loss_complementary_equations.md)
give the endpoint cubic/Tor test, a generally weaker all-degree stage
bound, and a degree-one failure whose five quartic multiples occur in
the actual next complementary equation space. The separate
[genus-one quadric section](../../arguments/normal-geometry/genus_one_missing_section.md)
explains the two-plane rank jump and factors the determinant into
ruling torsion and finite residual excess, even on singular integral
members. These are tests of the same hypothetical pair, not new
degree exclusions.

For every generically curvilinear actual sole-support pair, the [unified first-symbol and defect analysis](../../arguments/carriers/normal_carrier_divisor_geometry.md#the-global-moving-root-theorem-the-larger-normal-carrier-has-index-m) decomposes the general larger carrier's first-symbol divisor into the fixed common gcd \(B_{\rm np}\) and disjoint reduced moving zeros. There may be no moving zeros. Each moving zero has local Cartier index \(m\), but zero top defect. Even without any moving zeros, the actual top defect has support exactly \(B_{\rm np}\), by the pointwise Frobenius and monomial-lattice equalities. This connects the normal-carrier index theorem to the full saturated filtration of the same CI. The [uniform reduced-gcd test](../../arguments/carriers/normal_carrier_divisor_geometry.md#reduced-common-first-normal-divisor-a-uniform-marked-ade-and-rank-test) gives actual filtration coefficients \(\lfloor i/r_P\rfloor\) at a simple fixed point; it is not an identification of arbitrary nonreduced defects by their lengths. In particular, the all-degree congruence for \(m\) with prime factors \(1\bmod4\) shows why even very high index strata can require multiple common roots. The combined scoped correctness review of November 23, 2026 reconstructed MV7's defect-support argument and RG1's local filtration, ADE rank and congruence deductions at the linked proof owner, retaining the stated sole-support and reduced-gcd hypotheses and the inherited local power–socle and primitive-triple inputs.

It does **not** identify
the actual special-point
defect structures from
their support alone:
their higher jets,
homogeneous source maps,
and conormal gluing
remain necessary.

For actual curvilinear full primaries inside a Gorenstein intersection, [linkage replaces the sole-support socle identity](../../arguments/residuals/layerwise_attachment_and_triples.md#layerwise-attachment-duality-on-a-non-gorenstein-primary-component) with a signed top class and complementary attachment layers. [Finite modification](../../arguments/residuals/first_graph_finite_transfer.md#signed-finite-transfer-throughout-the-interior-equality-boundary) extends the graph comparison to a residual center. The [attachment equation quotient](../../arguments/local-cohomology/actual_pair_coregularity.md#actual-attachment-equation-modules-are-the-dual-annihilator-layers) has its own exact duality, not yet an identity with arbitrary filtered comparison defects.

## Exceptional geometry and components downstairs

The joint zeros of the two actual leading forms on the first exceptional
divisor give a projective residual test. On the boundary of zero
direction degree, sole support forces one constant section. Its normal
bundle on the blowup has splitting \((2,5)\) at the endpoint directions
and \((3,4)\) elsewhere in characteristic zero. This turns the embedded
quadratic transition into a bound on the next two equation orders.
[Normal directions and the second blowup](../../results/connected_normal_directions.md#statement).

Separate horizontal components over C (dominating C) from vertical components over special points of C. Study their scheme structures and behavior under successive blowups. An exceptional component does **not** by itself prove that Z has another component downstairs: it may encode higher contact, a special fiber, or excess intersection. Conversely, if another global component meets C, its formal trace can influence the exceptional scheme. Establish precise implications rather than equating these phenomena.

Generic completion over \(K\) misses distinct residual curves, including
those meeting \(C\) at special points. An additional curve downstairs requires a criterion involving exceptional schemes over all
points. See the [cycle and visibility analysis](../residual-construction/two_surfaces.md#25-actual-sources-finite-jets-and-formal-visibility).

The normal cone, strict-transform intersection, and scheme-theoretic total transform should be compared through their defining graded/Rees constructions. Keep track of whether a claimed direction or component is intrinsic to the ideal or depends on the chosen pair of surfaces.

The [vertical comparison R-0159](../../results/vertical_layer_multiplicity_bound.md) uses the next coefficient determinant and the remaining generic horizontal layers to constrain the vertical cycle multiplicities relative to their first coefficient orders. This applies to common-order division and, with the specified changes, to chosen individual strict transforms; it is not a residual-support criterion.

An [integral scheme cut](../../results/integral_exceptional_cut.md) forces equal orders and supplies the tower even at singular points. For smooth cuts, [auxiliary degree and vertical corrections](../../arguments/equations/exceptional_tower_degree.md) separate uniqueness from automatic containment.

The [smooth movement-two obstruction and strict-rank routes](../../arguments/normal-geometry/finite_determinacy_and_root_tower_comparison.md#which-roots-come-from-actual-pairs)
use different hypotheses. For each fixed smooth \((2,r)\) root family
some finite stage is empty, with no effective cutoff. For smooth
integral \((e,e)\) roots transverse to the diagonal, \(e=3v+2,\ v\ge2\),
the [finite realization argument](../../arguments/equations/exceptional_tower_degree.md#realizing-a-given-finite-tower)
realizes **existing** towers through \(v+1\) with two new forms.
The affine trace restrictions over a fixed lift leave the pooled image
over earlier choices undetermined.

## Valuations and tropical perspective

The function field K is not itself a Laurent-series field. A chosen point of C gives a completion \(k((t))\) after a local parameter choice; in characteristic zero, Puiseux-type extensions can be used in an algebraic closure of that completion. Passing instead to \(\overline K\) is a different operation. State which field and valuation are being used.

Weighted initial ideals, valuations and tropical geometry organize successive normal directions, degenerations and cancellation. Cancellation involves intrinsic initial ideals and relations. In particular, the tropicalizations of two principal equations need not determine the tropicalization of their ideal.

The key question is whether these methods yield structural criteria for allowable formal thickenings and their global realizations, and whether specializations along C force additional components or obstructions.
The [valuation and specialization questions](../../arguments/normal-geometry/formal-normal-intersection.md#5-focused-theorem-level-questions-all-open)
give more specific comparisons.

## Multiplicity two as a test

For generic intersection length two, describe the possible local
complete-intersection structures and their behavior under blowup, allowing
residual components in the global intersection. Check compatibility of the
two generic normal orders with length two. Separate the local conclusions
from the conditions for an ambient realization and for sole reduced support.

The [shared singularity theorem](../../results/shared_singularity.md)
requires sole support in this setting. It does not require both surfaces
to be singular generically. For a proper pair with residual components,
a ribbon or a triple on \(C\) need not satisfy the endpoint hypotheses.
The [embedded deletion calculation](../../arguments/normal-geometry/embedded_deletions.md)
distinguishes the square-zero triple from the two minimum-polynomial
triples and explains why the possible ribbon polynomials are unbounded.

The [BF triple and actual-pair attachment TR1--TR4](../../arguments/residuals/layerwise_attachment_and_triples.md#triples-the-full-attachment-has-only-two-independent-divisors) specializes the saturated BF filtration to generically curvilinear multiplicity-three primaries and identifies its second defect \(D_2\) with actual conormal torsion, even at non-lci points. On a proper two-surface CI the three attachment layers reduce to \((D_2+\eta,\eta,D_2+\eta)\); no further independent layer data remains in this multiplicity. The source determinant \(\eta\) still requires the **actual** two defining equations. This avoids treating BF's classical local normal form as newly derived or treating the triple simplification as general higher-multiplicity duality.

## Filtrations and comparisons

In characteristic zero, the generic transverse Hilbert function determines the **maximum**
length of the separated quadratic conductor as the missing linear
section and its quadric lift vary. Four general simple zeros attain
it. An osculating quadric concentrates the boundary at one point and
gives a smaller upper bound there. The lengths allowed by this
filtration bound already exceed the required scalar minimum; the
embedded coefficient map retains a further test.
[Local lattice and global comparison](../../results/moving_quadratic_conductors.md).

For the fixed osculating conormal quotient, the
[primitive-triple class](../../arguments/normal-geometry/osculating_ribbon_obstruction.md)
is \(2[u^{-2}]\ne0\). A finite-flat quasiprimitive flag extending that
ribbon needs defect degree at least two, and an actual generically regular
osculating CI supplies this flag. All embedded triples containing the
fixed ribbon are classified: minimum defects form a \(\mathbf P^1\),
cubic defects satisfy a determinant condition, and every divisor of
degree at least four occurs. Their non-Gorenstein defect points do not
exclude a later Gorenstein thickening. The carrier's first symbol has
degree \(4a-8\) and contains the actual defect divisor. The next gate
is therefore a higher embedded flag and its actual source fixed surfaces,
not another unrestricted defect-placement test. The fixed quotient's
algebra extends to odd characteristic; in characteristic three its plane
family is no longer singled out by osculation.

The [quadric-flag character formula](../../arguments/torus/equation_pair_rank_and_weights.md#characters-of-all-double-surface-equation-spaces)
computes every weight of the actual degree-\(d\) equations vanishing to
second order along \(C\). For \(d\ge5\) this source character is unchanged
in characteristic two, even though the conormal bundle's splitting changes.
The proof uses the flag and its induced linearizations, rather than
transporting the characteristic-zero splitting. This identifies an actual
source-space comparison across characteristics; it does not identify
higher-jet maps or transport a characteristic-zero STCI obstruction.

[From symbols to actual equations](from_symbols_to_equations.md) follows the
first saturated relation, the next quotient relation, and the remaining
global source condition. [Normal filtration boundaries](normal_filtration_boundaries.md)
explains why taking the full initial ideal and identifying the associated
graded equation module are separate operations. The
[small-length theorem](../../results/small_length_relative_equation_defect.md) gives relative vanishing through length eight for finite-free sole-support pairs with zero generic defect. A [classical cubic pencil](../../results/minimal_punctual_equation_defect.md) attains the minimum nine on a line. At common triple points the [tangent-line test](../../results/triple_point_tangent_pencil_defect.md) computes the defect whenever a tangent cubic is smooth in the marked direction. The [open comparisons](open_normal_geometry.md) record the global realization question and the extension and base-change questions beyond the [Rees page formula](../../results/normal_koszul_rees_torsion_filtration.md).
The [arithmetic framework](../arithmetic-supported-lifts/index.md) gives a
flat projective family where normal associated-graded base change fails.
The [residual construction framework](../residual-construction/index.md)
compares marked deformations and cycle transfer; a map from the full normal
cone to its marked incidence problem is still needed.


The [joint ribbon and higher-layer comparisons](../../arguments/normal-geometry/embedded_deletions.md#the-section-pairing-on-a-ribbon)
test which lower data determine actual homogeneous lifts. The
[sextic order-five isomorphism](../../arguments/equations/global_equation_jets.md#the-exact-minimum-sextic-cutoff-is-order-five)
and the [sextic singleton tests](../../arguments/carriers/sextic_pair_reduction.md)
answer different questions.

### From normal symbols to global equations

- [Generic normal forms and saturation of relations](generic_normal_forms_and_relation_saturation.md)
- [Actual equation modules and complete-intersection bridges](actual_equation_module_and_ci_bridge.md)
- [Thickening hierarchy, jet budgets, and socle movement](thickening_hierarchy_and_jet_budgets.md)
- [Characteristic-two tests and sextic lifting](characteristic_two_and_sextic_lifts.md)
- [Embedded one-step lifts and arithmetic boundaries](embedded_one_step_lifts_and_arithmetic_boundaries.md)

The first saturated normal relation, subsequent quotient relations, actual homogeneous equation sources, and embedded arithmetic lifting are distinct requirements. The [original section addresses](from_symbols_to_equations.md) remain navigable.


### Normal filtrations and exceptional boundaries

- [Normal neighborhoods and boundary repair mechanisms](normal_neighborhoods_and_boundary_repairs.md)
- [Filtered equation modules and sextic source obstructions](filtered_equation_module_and_sextic_obstruction.md)
- [Quartic ancestor restrictions and endpoint exclusions](quartic_ancestor_and_endpoint_exclusions.md)
- [Mixed-degree Fitting strata and thickening realization](mixed_degree_fitting_and_realization.md)
- [Socle budgets, source modules, and arithmetic comparisons](socle_budgets_and_arithmetic_comparisons.md)
- [Filtration calculations and exact computational sources](filtration_computational_sources.md)

The [one-block occupied-quadric residual losses](../../arguments/normal-geometry/one_block_quadric_decrease_budgets.md) refine the saturated multiplication determinant pointwise: additional losses compete for a single first-normal row gcd, and at an untangent point the local equation of the quartic shifts the actual residual ideals. The [torsion linking pairing](../../arguments/torus/occupied_quadric_residual_linkage.md) allows arbitrary block types and off-quadric components. These developments distinguish successive neighborhoods, the full filtered equation module, fixed ancestor and endpoint restrictions, and actual global realization. [Original section addresses](normal_filtration_boundaries.md) remain available.

### Actual source coverage on the equality boundary

The [marked correspondence](../../arguments/residuals/blowup_residual_geometry.md#the-marked-correspondence-on-the-whole-equality-boundary)
now covers both endpoint and interior slopes on the equality boundary
and reduces the test to irreducible factors. The conic resultant tests
common normal roots but not the absence of a contracted marked ruling
or the off-conic intersection. The next missing input is a bound on
what the actual source sections can realize there, or a realizing pair.
This does not cover positive direction degree.

The [weighted ambient-ideal connecting-map test](../../results/fivefold_weighted_trace.md)
obstructs a hypothetical singleton (4,5) pair already at the embedded
double, independently of the terminal extension equations. In arbitrary
degrees it requires failure of surjectivity of the specified top
connecting map into the weighted graded layer. It is necessary, not a
sufficient homogeneous realization test. The [triple interpolation](../../results/triple_quartic_interpolation.md)
classifies the containing-quartic space in the particular forced numerical
strata without assuming their extension to CI fivefolds.
