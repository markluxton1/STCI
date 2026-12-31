---
id: STCI-F-0006
type: framework
title: Global equation realization for supported intersections
status: proposed
scope: "#scope"
bridges: "#bridges"
relations:
  - kind: uses
    from: [STCI-R-0151, STCI-R-0205, STCI-R-0208, STCI-R-0209, STCI-R-0217, STCI-R-0218, STCI-R-0222]
    to: [STCI-F-0006]
    at: "#scope"
  - kind: uses
    from: [STCI-R-0076, STCI-R-0077, STCI-R-0078, STCI-R-0080, STCI-R-0081, STCI-R-0083, STCI-R-0084, STCI-R-0086]
    to: [STCI-F-0006]
    at: "#bridges"
---
# Global equation realization for supported intersections

## Scope

For the fixed embedded quartic \(C_0=[s^4:s^3t:st^3:t^4]\subset\mathbf P^3\), organize what it takes for two *actual homogeneous forms* to have a prescribed supported intersection. The characteristic-zero STCI question remains open in unrestricted degree. A local multiple structure, normal symbol, cycle, Chow equation, complement pencil, or abstract bundle section retains only part of a global pair. The [global equations account](../../arguments/equations/global_equations_and_constructions.md) gives the geometric mechanisms; the [actual equation-jet filtration](../../arguments/equations/global_equation_jets.md) tracks their source maps.

For a proper pair of degrees \((a,b)\), the cycle identity \(ab=4m_{C_0}+\deg R\) makes \(m_{C_0}=ab/4\) equivalent to sole support. This is an exact existence reformulation, not an independent multiplicity bound. A viable obstruction must supply a structural restriction on **arbitrary actual pairs**, beyond the classical intersection formula or a change of parameter space.

For two **given** nonzero forms through the curve with integral
\(m=ab/4\), [generic length \(m\) modulo the \((m+1)\)-st normal power](../../arguments/residuals/finite_normal_jets.md#2-integral-curve-certificate)
already forces properness and sole support. Known proper pairs need
only the \(m\)-th power. [Polarized sections and finite tests](../../arguments/equations/polarized_sections.md)
explain which local inputs give genuine forms, including the difference
between geometric lowering of normal orders, descent over \(k(C)\)
and the original homogeneous images over \(k\).

For a pure thickening the [socle and the least degree](../../results/least_surface_socle_bound.md)
together recognize a complete intersection. With the expected split
equation bundle, [one generator class](../../results/one_equation_realization.md)
of the smaller degree suffices. With an embedded predecessor one can
start instead from a [specified integral carrier](../../results/carrier_predecessor.md)
or a [quotient to the last line](../../arguments/equations/predecessor_residue_comparison.md).
The latter account separates the degree tests, general-line rank and
simultaneous lift on all planes. Compare the [marked-plane and
compatible-jet descriptions](../../arguments/equations/branch_jet_comparison.md)
of the same ambient equations. For a moving cut use [the product test](../../results/factoring_on_the_full_attachment.md), [trace subtraction](../../results/trace_and_residual_motion.md) and [the last quotient in families](../../results/moving_predecessor_and_attachment.md).

On a carrier smooth along all of the curve, the restriction of actual
ambient ideal powers computes the mate sections whenever the mate degree
is no larger than the carrier degree, and also in high enough contact
order for larger degrees. For a carrier of degree \(a\ge3\) the half-degree
maximum is sharp for \(2\le b\le2a-2\), and for every \(b\ge2\) if the carrier is smooth
along its full quadric section. [Section isomorphism and a missing
quintic multiplier](../../arguments/normal-geometry/smooth_carrier_equation_sections.md) ·
[All-degree quadric-section bound](../../arguments/curve/normalization_residual_capacity.md#every-carrier-smooth-along-its-entire-quadric-section).

For a pure embedded curve \(Y\) supported on \(C_0\) with generic length
\(ab/4-1\), there is a test using just its equations. In the surviving
degrees, a proper pair through \(Y\) reaches \(ab/4\) exactly when the
full degree-\(b\) source fails to span the generic minimal generators of
its ideal, for \(a\le b\). A proper pair exists precisely when both
source spaces are nonzero and have no common fixed surface. Both tests apply
when the preceding thickening is non-Gorenstein.
[The complete homogeneous source](../../results/penultimate_coordinate_sections.md#testing-a-fixed-predecessor).

The fundamental object is the labelled map
\(\mathcal O_{\mathbf P^3}(-a)\oplus\mathcal O_{\mathbf P^3}(-b)\to I_{C_0}\)
whose components are the equations. Its image must define a proper complete intersection and have no residual support if the goal is STCI. The [Sylvester Hom identity](../../arguments/equations/chow_bundle_maps.md#the-prescribed-sylvester-bundles-already-retain-the-equations) recovers forms directly from a map of the prescribed bundles; the required nonzero Chow-power determinant is still an existence condition. The [complement calculation](../../arguments/equations/complement_section_obstructions.md) distinguishes the checked continuous and primary algebraic conditions from actual homogeneous section realization. The [Chow/bundle and complement criteria](../../arguments/equations/global_equations_and_constructions.md#geometric-orientation-the-locus-of-globally-presented-multiple-curves) are equivalent formulations or necessary shadows only when their stated hypotheses hold; a cycle identity or a section on the complement does not by itself provide homogeneous lifts with the required base locus.

An equally exact source formulation is a **homogeneous Hilbert lift of the
entire quartet-cycle map**, with a central binary CI of degrees \((a,b)\).
The [central-CI converse](../../arguments/torus/chow_hilbert_symplectic_form.md#a-central-binary-ci-gives-the-global-two-equation-source)
recovers the actual two generators by flat base change and graded Nakayama.
There is no further generator-lifting gate after this actual cyclic quotient
and its central CI have been constructed. An abstract free algebra or free
section hull need not be generated by the original coordinates and does
not meet those hypotheses. The source problem is which full Hilbert--Chow
lifts exist, rather than a separate unexplained realization step on every
parameter space.

## Two growing-degree Jacobian memberships give exact support

In characteristic zero, the [relative Jacobian criterion](../../results/jacobian_radical_support.md)
gives \(J:D=\sqrt J\) for every proper pair missing the fixed projection
center, with \(D=F_{x_1}G_{x_2}-F_{x_2}G_{x_1}\). For equations through the
quartic, sole support is exactly the two memberships \(QD,UD\in J\),
where \(Q=x_0x_3-x_1x_2\) and \(U=x_0^2x_2-x_1^3\). Their cofactor
identities have degrees \(a+b\) and \(a+b+1\). This is an economical
actual-source formulation; an obstruction still needs information forcing
one of these two classes to survive. The source-dependent Jacobian grows
with both equations, so this criterion is outside a fixed finite-jet test.

## Interfaces

Choose the relevant source comparison: [jets](#source-jet-and-finite-depth-compatibility), [embedded fibers](#embedded-source-fibers-and-differential-images), [sign and norm descent](#sign-projection-and-marked-norm-descent), or [fixed carriers](#fixed-carriers-and-actual-generator-replacement). The detailed statements are in the sections below.

### Source-jet and finite-depth compatibility

[Different embedded inputs](../../arguments/equations/predecessor_residue_comparison.md#which-embedded-input-is-given)
lead to exact recognition tests. The inequality for the largest socle
splitting degree uses the **true least degree**, whereas the generator
test needs the whole prescribed equation bundle. For a supplied
incoming family [R-0217](../../arguments/residuals/primary_specialization.md#the-incoming-family-and-its-converse)
recovers actual lifts. In general the [three equation spaces](../../arguments/normal-geometry/source_specialization_and_linkage.md#three-spaces-of-equations)
can differ. The [finite exceptional tower argument](../../arguments/equations/exceptional_tower_degree.md#realizing-a-given-finite-tower)
allows both equations to be chosen afresh.

The [first-jet source gate](../../arguments/torus/first_jet_source_compatibility.md)
and [second-layer response](../../arguments/torus/second_layer_source_compatibility.md)
give an equations-to-residue boundary. Prescribed monomial-center first
jets can force zero residue independently of every higher correction.
But for every regular central presentation in degrees at least five,
suitable first and second jets lift to actual containing equations with
arbitrary source residue and all five specified linear/quadratic trace
values. In degrees at least six the same data can occur on reduced complete
intersections with residual curves and normal integral carriers. Full
translated-cycle realization and the high-multiplicity sole-support stratum
are not imposed. The full
same-source spectral and Jacobian memberships remain essential.

The [two-slot boundary control](../../arguments/torus/spectral_toric_boundary_jet_control.md#matching-all-five-low-trace-values-at-arbitrary-boundary-depth)
strengthens the comparison simultaneously: for any finite opposite block-action
boundary depth \(N\), suitable actual proper containing pairs in degree
\(D=4(2N+4)\) match a reduced translated CI at both boundaries and have
arbitrary \(\Theta\) while satisfying all five low trace targets and the
leading Jacobian class. Their residual components remain outside the translated
family. The degree grows with \(N\); exact growing-depth support criteria
and fixed-rank whole-support tests retain their scope.

The [residual-linkage source identity](../../results/chow_moment_residual_speciality.md)
identifies \(h^1(\mathcal O_R(b-4))\) with
\(\dim(I_{Z_{\rm red}})_a-\dim J_a\): vanishing exhausts the reduced
support's smallest equation space and forces an actual eigenform or invariant
ideal. More generally, nonzero moment makes its \(r\)-dimensional smallest
source space transverse to both sign eigenspaces, forcing each ambient
parity space to have dimension at least \(r\) and the same residual
cohomology to have dimension at least \(r\). Here \(r=1\) in unequal
degrees and \(r=2\) in equal degrees. Conormal and endpoint-conductor
bounds yield repeated-cycle classes; the identity alone does not constrain
arbitrary high multiplicity.
The [commuting-matrix differential](../../results/chow_acm_parity_vanishing.md)
equals \(2M_1\,dx_0\wedge dx_3\) and vanishes on actual sign-invariant
ACM sources, without a CI numerator. One actual sign-eigen generator
already suffices by the norm pair \((F,G\tau G)\), including nonreduced
\(F\). For invariant non-ACM pure hulls the possible nonzero terms are
[equal-degree opposite-sign section generators](../../arguments/torus/chow_section_parity_defect.md).
The [actual sign-symmetrized source](../../results/sign_symmetrized_source_defect.md)
now supplies a direct comparison: for \(A=S/J\), \(A'=S/\tau J\),
\(Q=S/(J+\tau J)\), the union is \(A\times_Q A'\), and its free
section hull is \(A\times_{Q/T}A'\), where
\(T=(J+\tau J)^{\rm sat}/(J+\tau J)\). Its section defect is this
actual saturation torsion, with a sign twist. For sole support it is
nonzero; nonsaturation alone can already follow from low-degree support
equations and is not a new exclusion. In the sector \(K^{\rm sat}=I_C\),
even the signed free-generator profile is determined by the CI degrees.
Along parity homotopy away from \(\lambda=0\), the parity-part ideal,
quotient algebra, torsion and head stay fixed while the actual differential varies. Thus the marked
factors and maps, extended multiplication and full-support incidence must
remain; torsion existence, head parity or that signed profile are not
independent discriminators in these controls.

### Embedded source fibers and differential images

The [Hilbert-form control](../../arguments/torus/chow_hilbert_symplectic_form.md)
and the [cycle/scheme residue comparison](../../arguments/torus/residue_cycle_and_scheme.md)
distinguish scalar residues, trace-derived spectra and the actual
multiplication algebra. The mixed residue tower recovers the full paired
transverse cycle, including spectral collisions. Actual reduced quartic
CIs can have equal coordinate marginals but different mixed moments;
actual flat degree-eight source families can keep that entire cycle and
central residue algebra fixed while changing generic nilpotent shape.
The Jacobian-weighted pairing has the nilradical as its radical in
characteristic zero.

The [endpoint-slope calculation](../../arguments/torus/residue_cycle_and_scheme.md#endpoint-slope-cyclicity-can-change-in-the-same-fixed-cycle-family)
sharpens this distinction: in that fixed-cycle \((8,8)\) family the slope's
minimal-polynomial degree changes from twelve to the full rank sixteen,
while its characteristic polynomial, central binary CI and first residue
stay fixed. Thus the endpoint cyclicity hypothesis is genuine embedded
source data even when the entire paired Chow cycle has been recovered.

The [source differential calculation](../../arguments/torus/actual_ci_chow_deformation_geometry.md)
strengthens this to different full CI-to-Chow differential images over that
same cycle, with an actual degree-eight perturbation. The perturbation
leaves the translated incidence; the source first-moment residue is instead
critical to first order wherever all first normal layers vanish. Its
quadratic term must be tested on directions integrating inside the exact
whole-cycle incidence, not on unrestricted source tangents. The
[endpoint factorization](../../arguments/torus/opposite_endpoint_moment_compatibility.md)
likewise shows why missing-coefficient rank loss alone does not recover
weighted balance when the spectral element fails to generate the actual
algebra. The [quartic–quintic pair](../../arguments/torus/opposite_endpoint_moment_compatibility.md#the-quarticquintic-counterexample-has-full-evaluation-rank)
is cyclic and has full evaluation rank at both ends, so even an actual
entire-translated CI need not have rank loss.

### Sign projection and marked norm descent

The [Hilbert-form control](../../arguments/torus/chow_hilbert_symplectic_form.md)
shows why axis collapse and a Gorenstein center do not force isotropy.
For a hypothetical sole-support source in characteristic zero, parity
projection gives a sign-invariant CI with the same central binary CI
and residual support. Actual sign-breaking repeated translated sources
can have zero or nonzero moment. The
[zero-moment controls](../../arguments/torus/sign_source_controls.md)
include a degree-sixteen pencil with no sign-eigen member.
[STCI-R-0089](../../results/quartic_quintic_nonzero_first_moment.md)
has both rows mixed and \(M_1=1\) on its entire translated cycle. The
[focused source account](../../arguments/torus/sign_symmetry_and_actual_sources.md)
compares these controls with the concrete marked-boundary norm route.
The [elliptic conjugate-carrier intersection](../../arguments/carriers/elliptic_conjugate_sources.md)
gives a named entirely thick sector, with actual residual degree 48. Its
source-denominator problem and the rank-twelve inverse-support problem
remain distinct concrete tasks. Every actual translated-cycle pair gives
an ordinary norm relation. Its aggregate jet equals \(-4M_1\), which is
\(-4\) for R-0089. The normalized norm in that case fails descent
through the marked cusp.

### Fixed carriers and actual generator replacement

[Formal normal geometry](../formal-normal-geometry/index.md) concerns local
compatibility; [carrier normalization](../carrier-normalization/index.md)
requires full inverse support and conductor descent; and
[residual construction](../residual-construction/index.md) tracks residual
cycles. None alone supplies a proper homogeneous pair with sole support.
[Projection and liaison](projection_and_liaison.md) studies supported ACM
sources and section defects.

**A complete fixed-carrier realization theorem takes precedence over the generic lifting discussion.** For an integral carrier \(X\subset\mathbf P^3\) regular at the generic point of the smooth curve \(C\), the [normalized Hodge/APic criterion](../../arguments/carriers/fixed_carrier_descent_and_cartier_models.md#the-normalized-hodge-matrix-and-downstairs-almost-cartier-indices) states that a sole-support mate exists exactly when the actual downstairs almost-Cartier index \(R_X\) is finite and the normalized strict transform has numerical square \(e^2/a\) (\(e=\deg C,a=\deg X\)). This includes nonnormal carriers and arbitrary characteristic. The exact minimum mate degree is \(eR_X/a\); all multiples occur by taking powers. The [normal-carrier extremal-ray theorem](../../arguments/carriers/normal_carrier_divisor_geometry.md#1-a-mate-is-equivalent-to-hodge-index-equality-on-a-normal-hypersurface) is its specialization. There is no separate homogeneous lifting gate once both conditions hold: the Cartier class is a hyperplane multiple and its section lifts. The broader deduction was independently reconstructed on November 23, 2026, at the scope recorded in its linked AC1–AC3 owner. A prescribed pair degree still has to satisfy the exact semigroup. For the rational quartic the fixed-carrier ratio target is exactly \(R_X\le a^2\). The [large-degree plane recovery](../../arguments/torus/singleton_degree_reduction_and_plane_units.md) is a separate statement about relations on the original transverse thickening, not an estimate on this Cartier index or an actual global degree reduction.

For the specified normal order-one quadric section C+R, [fixed-section symbolic growth](../../results/fixed_quadric_symbolic_growth.md) and [the residual Jacobian obstruction](../../results/fixed_quadric_residual_jacobian.md) narrow the actual source problem: over a dense open of R for a>=5 no normal lift has a mate, whereas special R still needs a realized index tuple with the Hodge equality. The weighted class test is forced by the equality for actual lifts, not a second homogeneous lifting gate.

**Normality is a property of the actual generator system.** For a sole-supported pair \((a,b)\), \(a\le b\), the [all-degree Bertini--Serre replacement](../../arguments/carriers/normal_carrier_divisor_geometry.md#47-unequal-degree-pairs-can-acquire-an-actual-normal-carrier) gives a general normal integral \(K_b=\lambda G_b+F_aL_{b-a}\), \(\lambda\ne0\), defining precisely the same ideal together with \(F_a\) if and only if at least one generator has generic order one. In equal degrees both general generators can be chosen normal. This is an actual homogeneous source statement, not a claim that formal structures lift. On the resulting **fixed** normal carrier the Hodge-index equality is sufficient for a mate; do not impose a second independent global lifting test there. Finding a carrier reaching equality with the required defects is the realization problem. For genuinely thick generic CI algebras, no such degree-compatible normal replacement exists, and the full two-generator source test remains essential. The theorem is degree independent and independently reconstructed on November 23, 2026 at the scope recorded in the linked proof owner.

For **upstairs-only** nonnormal data, finite normalization indices
and divisor relations do not establish finite downstairs almost-Cartier
index. Conductor gluing and full inverse support remain essential
computations of the missing condition. For generically thick carriers
the full supported-section descent problem remains separate.
The [extended all-index-at-most-four exclusion](../../arguments/carriers/normal_carrier_symbolic_torsion.md#normality-is-unnecessary-the-actual-almost-cartier-power-theorem)
works before fixed-degree source computations on every generically regular
integral carrier in characteristic zero, independently reconstructed on November 23, 2026 at the scope recorded in the linked proof owner.
The relevant index is downstairs, not upstairs.

Two distinct equation questions survive passage to a thickening. The
[radical-power lemma](../../arguments/torus/equivariant_set_theoretic_descent.md)
preserves the least number of set-theoretic homogeneous equations inside
any same-radical ideal, while it gives no bound on their degrees and does
not generate that ideal. For an unequal-degree search, the
[actual pair quotient](../../arguments/torus/equation_pair_rank_and_weights.md)
removes the redundant replacement \(G\mapsto G+HF\). Its bundle dimension
and weight data describe available equations; properness, higher contact
and terminal support remain conditions on those equations.

## Available mathematics and controls

The [minimum quotient](../../arguments/normal-geometry/penultimate_equation_bundle.md#recovering-the-degrees-and-testing-the-minimum-quotient) separates local and homogeneous generation. For an exceptional tower, [one-step continuation](../../arguments/equations/quadric_continuation.md) tests the actual correction space on the cubic ruling. The [sextic symbol kernel](../../arguments/normal-geometry/diagonal_and_transverse_contact.md#two-restricted-symbols-and-the-sextic-kernel) concerns an already excluded row.

### Cycle rigidity and source controls

The [full Chow-polytope rigidity theorem](../../arguments/equations/chow_polytope_rigidity.md) classifies effective one-cycles whose full, unshifted column-weight polytope equals a multiple of that of the fixed quartic, in every characteristic: they are sums of diagonal translates of the quartic. This controls cycle support types only. It neither forces those translates to coincide nor constructs a scheme or a pair with the prescribed Sylvester determinant. The
[quartic realization theorem](../../results/quartic_chow_pencil_classification.md)
adds genuine **non-invariant** equation-pair fibers over fixed Chow
cycles and full flat limits whose endpoint embedded structure is
not recorded by Chow. Its
[Hilbert--Burch first-normal criterion](../../arguments/torus/quartic_chow_pencils.md#hilbert--burch-and-first-normal-interpretation)
keeps actual source data. The
[canonical self-linkage quotient](../../arguments/torus/quartic_chow_pencils.md#self-linkage-and-the-canonical-conormal-quotient)
identifies \(I_Y/I_Z\simeq\omega_Y(-4)\), with the
degree-three source map an isomorphism and the
degree-four kernel the defining pencil. A general Ferrand doubling need not have
two quartic generators. **For this fixed union**, however,
[linkage and canonical-module rigidity](../../arguments/torus/quartic_chow_pencils.md#proof-route)
combine the actual equation space with the canonical
module relations and a residual-line restriction
to prove that all proper quartic pencils on this union are the
exceptional \(\lambda\)-family.

In characteristic zero, the mate vectors supported on two projective
translates on a fixed integral quartic span a lattice of rank at most one.
Restriction to each translate's unique quadric gives generic normal order
one, so two independent vectors would produce a forbidden singleton mate
on that carrier. If a cyclic group of prime order preserves the carrier
and acts transitively on the supported translates, all their weights are
equal. In the \((4,5)\) example, \(w\mapsto-w\) exchanges the two curves
and changes the quartic carrier, allowing the weights \(3,2\).
[Fixed-carrier lattice](../../arguments/torus/fixed_surface_restriction_lifts.md#reverse-application-single-curve-exclusions-constrain-multi-curve-chow-cycles)
· [Quartic generators](../../results/quartic_quintic_ideal_fiber.md#statement)

For a proper \((6,6)\) pair on the same opposite translates with a
carrier preserved by \(w\mapsto-w\), the involution–Bézout bound excludes
\((5,4)\) and its reversal. If this carrier has only ordinary nodes,
the nodal obstruction excludes the remaining unequal partitions.
[Sextic bounds](../../arguments/torus/fixed_surface_restriction_lifts.md#involution--bezout-bound-and-the-remaining-sextic-locus)

Conditional ADE classes and an exceptional-lattice budget refine
the geometry; none covers arbitrary higher-degree equations.

- Restriction of an actual orbit presentation to the two completed endpoints preserves the parameter-annihilation order of each homogeneous torsion class. A class can nevertheless become divisible by the parameter there. This explains how endpoint computations can miss global equation relations even with the correct degree and parameter. [Endpoint detection and its first-layer kernel](../../results/endpoint_equation_torsion.md).
- For a characteristic-zero sole-support pair of degrees \(a\le b\), every nonzero weight component of the smaller equation has surviving powers through \(\lfloor b/a\rfloor\). Their multiplication ranks bound the splitting of the moving quotient. This tests the degrees of actual homogeneous generators even when a proposed image has the prescribed CI polynomial. [Power and splitting bounds](../../results/torus_quotient_movement_bounds.md#proof).
- Actual source spaces at fixed degree and normal order and their successive lifting quotients are computed in [global equation jets](../../arguments/equations/global_equation_jets.md). They show why independently selected sections of \(\mathrm{Sym}^r(I/I^2)\) need not come from equations. Finite compatible-jet existence is not an effective bound on all degrees: no general all-degree cutoff is established from a rank plateau or a finite truncation.
- The [octic/root comparison](../../arguments/spectral/actual_octic_root_lift_comparison.md) has an actual source map and a proper pair of transverse length eight with residual degree 32. This illustrates compatibility without sole support, not a solution to the unrestricted question.
- [Projected thickenings](../../arguments/linkage/projected_thickening_section_defects.md) distinguish an ACM source upstairs from its image in \(\mathbf P^3\): the displayed power and binary-mixture images fail ACM when the positive degree product is nonzero. In characteristic zero their sign symmetry gives a structural explanation, while the explicit Rao classes retain finer graded information. Any successful homogeneous ACM source with sole support must break that symmetry; other projected sources remain open.

### Spectral–Jacobian first-jet gate (combined scoped review, November 23, 2026)

For any **actual proper pair** with whole translated quartic cycle,
[spectral–Jacobian duality](../../arguments/torus/spectral_jacobian_first_jet_bridge.md)
proves \(A M_{12}-2B M_{03}\in(F,G)\), where
\(A=x_1x_2\), \(B=x_0x_3\). Together with the canonical spectral
membership \(H(A,B)\in(F,G)\), this gives a **converse recognition test**
for translated reduced support, provided the pair misses the
canonically disjoint line \(V(x_0,x_3)\).
Its first moment is \(M_1=\tfrac12\operatorname{Res}_{f_0,g_0}(ps-qr)\),
an alternating perfect Gorenstein pairing of the actual first normal
jets of the equations along that line. The **joint complete spectral–
Jacobian equation incidence** admits nonisotropic jets. R-0089 is a
proper \((4,5)\) entire translated CI with pairing \(2\).

### Sole-support jet requirement and why it does not suffice

For a hypothetical characteristic-zero STCI,
[the accepted Poisson identity restricted to the disjoint line](../../arguments/torus/sole_support_first_jet_gate.md)
forces the first normal jets to have **nonzero**
Macaulay/Serre symplectic pairing \(\Omega=ab/2\).
This congruence occupies the one-dimensional socle
of \(k[x_1,x_2]/(f_0,g_0)\). An explicit family of
proper global containing pairs realizes that pairing
for every \(a,b\ge4\) and has a residual curve,
so the scalar by itself cannot exclude STCI.

The scheme-theoretic power condition \(Q^m\in(F,G)\)
is tautological after truncation by the disjoint
line's \(r_*=(a-2)(b-2)/2\)-th ideal power,
by the graded free fiber-basis bound. In bidegree
\((6,6)\), the first potentially restrictive
normal coefficient is order eight, not order one
or two. Higher-order global compatibility can still
constrain the first jets indirectly; no complete
jet realization criterion is claimed.

### First power obstruction as a homogeneous spectral coefficient map

The [STCI jet gate](../../arguments/torus/sole_support_first_jet_gate.md)
identifies a canonical leading obstruction to
\(Q^m\in(F,G)\) for a hypothetical sole-support
pair: a binary form
\(\mathfrak o_{r_*}\) in
\(H^1(L,\omega_L)\otimes
\operatorname{Sym}^{r_*}\langle x_0,x_3\rangle\),
where \(r_*=(a-2)(b-2)/2\) and
\(L=V(x_0,x_3)\).
It is the first nonautomatic normal-degree
part of the class \([Q^m]\) in the actual
CI algebra. The same construction gives a
**linear map on every full homogeneous
spectral form** \(H(A,B)\) of degree \(m\);
realized translated arrangements must put
their spectrum in its kernel.
For the restricted quartic test family
the first power class requires
\(\lambda\mu=4\), incompatible with the
sole-support Poisson requirement
\(\lambda\mu=8\). This locates a real
interaction between the two equations
without promoting the family check
into a general low-degree exclusion.

### Complete residue detection of set-theoretic support

The [exact power/residue criterion](../../arguments/torus/sole_support_first_jet_gate.md#full-exact-stci-jet-criterion-ideal-powers-and-the-perfect-residue-pairing)
uses the accepted
\(I_C^m\subset(F,G)\) bound
for an actual supported CI.
For a proper pair \(F,G\in I_C\),
the converse holds, so STCI
is equivalent to this ideal-power
membership. The ideal
\(I_C=(Q,U,W,V)\) has one
quadric and three cubic
generators. Its \(m\)th ordinary
power has explicit monomial
generators; perfect finite flat
Gorenstein duality reduces their
membership to finitely many
relative residue vanishings
\(\mathcal R_{F,G}(g e)=0\),
for every generator \(g\)
and every element \(e\) of a
graded \(k[x_0,x_3]\)-basis
of the **actual** CI algebra.
This gives a precise necessary
**and sufficient** coefficient
gate for each bidegree, without
selecting a carrier.
The scalar first-jet condition,
the first spectral-power
residue and the first
normal-jet pairing are
only partial rows of this
full perfect pairing; explicit
quartics pass them and have
residual support.
The algebraic elimination of
actual equation coefficients
to obtain an all-degree
contradiction remains open.

### Two opposite full-Chow coefficient systems as actual equation constraints

The [canonical full-Chow pullback envelope](../../arguments/torus/full_transverse_chow_pullback_envelope.md)
takes the *entire paired* transverse Chow
form \(\mathcal C_\sigma\), not just its
ratio-spectrum. The degree-four
weight-four torus-quotient sections
\((D,P,R)=(x_1^4,x_0^2x_1x_2,
x_0^3x_3)\), and their reversed
weight-twelve counterparts, yield
\(2(m+1)\) explicit degree-\(4m\)
polynomials **in every proper
CI ideal realizing** \(\sigma\).
Their two coefficient ideals coincide
with \(\cap_i I_{C_i}^{n_i}\)
on the dense torus; their sum has
radical the exact union of translated
quartics, with no extra coordinate
curve. The inclusion is a **necessary
all-degree source condition** retaining
the full pairing of transverse
parameters; for reduced cycles and
\(ab=4m\), it is also sufficient
for degree exhaustion. For repeated
cycles the full local lengths
\(n_i\) remain essential.

The coefficient algebra is the
constant normal-fat-point ring
of length
\(N=\sum_i\binom{n_i+1}{2}\).
Every actual CI selects a moving
flat quotient of rank \(m\),
with kernel rank
\(\delta=\sum_i\binom{n_i}{2}\).
The norm of \(X+uY+vZ\) in that
quotient is exactly
\(\mathcal C_\sigma\), and the
trace of \(u/v\) is \(M_1\).
This accounts for the already
proved invariant reduced case
(\(\delta=0\)), and isolates the
nonreduced moving-quotient and
two-endpoint gluing gap.
R-0089 realizes a nonreduced quotient
with nonzero trace. The general
recognition problem still asks when
the source inclusions admit a proper
two-generator quotient.

### Sharper full-paired Chow constraints from quadratic and cubic surfaces

The [opposite (2,3) Chow polarizations](../../arguments/torus/weighted_chow_quadric_cubic_polarizations.md) replace the earlier raw degree-\(ab=4m\) full-Chow equations by **\(2m+1\) homogeneous equation constraints in degrees \(2m\) through \(3m\)**. The shared lowest term is the actual quadric-spectrum polynomial \(H_\sigma\); the two opposite chains come from cubic carriers with residual divisors \(2L_{01}\) and \(2L_{23}\) on the respective smooth quadrics. Their combined coefficient ideal has exactly the prescribed translated reduced support, and recovers the same canonical fat-point envelope on the dense torus.

The first normalized polars satisfy
\[
 x_2^2E_++x_0^2E_-+
 x_1H_\sigma(m x_1x_2+M_1x_0x_3)=0.
\]
This identity holds for every abstract cycle and reduces to Euler's identity.
For a coordinate-saturated ideal, opposite-chain membership follows from
plus-chain membership. It supplies no independent global cofactor constraint.
The remaining question is actual single-chain two-generator realization with
the prescribed norm and no coordinate-boundary components. No universal
vanishing, proper-pair degree bound, or nonexistence theorem is asserted.

### Saturation review of the opposite-polar realization proposal

The [Hermite-interpolation and opposite-polar saturation theorem](../../arguments/torus/spectral_interpolation_and_polar_saturation.md)
corrects the significance of the
earlier \(M_1\) syzygy. On every
proper CI with entire translated
support, \(x_0\) is regular modulo
the ideal and the first opposite
polar is a consequence of the
plus polar and the spectral power.
Both **full** polar ideals agree
after localization to the dense
ambient torus, so the opposite
chain contributes no independent
global cofactor condition when
the original CI has no boundary
components. Their sum remains
convenient for **set-theoretic
support recognition without an
a priori boundary condition**.

For spectrally separated
translated supports, the full
paired configuration—including
cycle multiplicities—is
already recovered from the
binary spectrum \(H\) and
the simple-pole rational function
\(K/H\), with
\(K=\sum_i(n_i/u_i)H/(A-\xi_iB)\).
A support collision at fixed
quadric parameter loses the
individual reciprocal cubic
parameters and requires higher
polar coefficients. The true
remaining equation-source
problem at this interface is
**single-chain moving quotient
and projective endpoint descent**,
not a
formal independent compatibility
between opposite first polars.

The provisional [plane-pencil generator-bundle comparison](../../arguments/torus/plane_pencil_equation_bundles.md) gives a complementary source presentation: for a full finite flat plane-CI family of fixed type, trivial minimal equation bundles give the two homogeneous forms. Completing the moving transverse part by the endpoint-supported family remains open. The first-normal cofactor torsor is a different, framed invariant; ordinary generator triviality does not force its vanishing. See the [Chow realization framework](../chow-realization/index.md#bridges) for the paired configuration and marked geometry.

## Bridges

For focused retrieval, choose [actual source spaces](#actual-source-spaces-and-bounded-realization), [Chow realization](#chow-cycle-realizations-and-fixed-carrier-mates), [boundary lifting](#boundary-lifting-and-finite-index-source-conditions), or [equality-boundary geometry](#what-the-equality-boundary-correspondence-leaves-to-realization). Current priorities remain in the [strategic queue](../../investigations/proof-audit/knowledge-gain-priorities.md#current-choice-and-reassessment).

### Actual source spaces and bounded realization

The [source-parameter argument](../../arguments/torus/chow_source_parameter_geometry.md)
distinguishes framed equations from CI ideals and gives affine
equal-degree Chow fibers. In unequal degrees, the negative mate-line
degree of a complete fixed-cycle family identifies the fixed base of
the lower system. For a lower pencil, division by the exceptional
Cartier divisor recovers the actual mate as a power. On the stated
critical all-double families, the higher equation is a square even
when the lower span is larger. These results constrain complete
families of sources. The [literature discovery review](../../literature/chow_realization_connections.md)
also identifies the Busé–Nonkané factorization as a way to compare
the same global generators and their Jacobian minors under a declared
smoothing, with its own hypotheses.

An osculating quadric puts the entire quadratic conductor at one general
point. Its principal parts map takes actual degree-\(d\) polynomials
to a finite transverse jet space and computes their boundary kernel.
For a proposed pair this kernel must consist of multiples of the
smaller integral equation when \(2d+2<b\).
[One-point homogeneous test](../../results/moving_quadratic_conductors.md).

For degrees \((3p,4q)\) and exact normal orders \((p,q)\), connectedness
reduces the characteristic-zero equation question to either of two
marked rational quintics on \(V_5\). A proper pair of divisors of
classes \(pM,2qM\) must have the prescribed conic orders, meet on the
chosen quintic alone, and retain a nonzero order-\(q\) symbol at its
one conic contact. These conditions, with the exact-order hypotheses
in the proof, also recover a defining pair in \(\mathbf P^3\).
[Section and conic-fiber criterion](../../arguments/residuals/blowup_residual_geometry.md#actual-equations-on-the-zero-direction-edge).

For the explicit elliptic double-cover family, a candidate consists of
a smooth basepoint-free fiber mapping birationally onto an octic.
First, its length-twelve residual zero scheme must be supported on the
marked elliptic curve. Then, for some \(b>0\), one must express
\(Q_0^b\) as a degree-\(b\) polynomial in the four projection sections
in the coordinate ring of that fiber. The polynomial and the implicit
octic would cut out the fixed quartic set-theoretically. The completed
characteristic-zero line fails at the support step. [Support theorem](../../results/elliptic_inverse_support.md) ·
[Descent equation (8)](../../arguments/carriers/elliptic_double_inverse_construction.md#5-fiberwise-support-and-actual-descending-equations) ·
[Tested line](../../investigations/stci-equation-search/index.md#findings)

Compatible local or normalized data still need their stated ambient source,
base-point and support conditions. Complete fixed-carrier criteria and the
central-CI Hilbert converse above already recover equations when all their
hypotheses hold; do not add a second lifting requirement there. Other
approaches must construct those hypotheses or derive an incompatible
restriction from actual pairs. A universal obstruction must cover all
equation degrees; fixed-degree calculations and individual source jets do
not supply an effective all-degree bound.

For witness bounds and fixed-degree tests, see [exact finite certificates](../../arguments/equations/bounded_equation_certificates.md). A separate question asks how an actual equation obstruction changes as the [embedding varies](bounded_equation_search.md). Use [projection and liaison](projection_and_liaison.md) for the companion construction interface. The shared literature records the hypotheses for
[Chow and determinantal representations](../../literature/README.md#chow-forms-and-global-determinant-representations)
and for [affine results and the projective gap](../../literature/README.md#affine-lci-theorems-and-the-projective-gap).

### Chow cycle realizations and fixed-carrier mates

The canonical [R-0074](../../results/chow_polytope_rigidity.md) classifies **all** effective cycles in this rigid Chow-polytope fiber; invariance is deduced, not assumed. Its [proper-pair reformulation](../../arguments/equations/chow_polytope_rigidity.md#proper-surface-pairs-and-the-remaining-equation-question) is a classical resultant coefficient condition, not a criterion in the Newton polytopes of the equations alone. The [R-0050 integration](../../arguments/equations/chow_polytope_rigidity.md#eigenpairs-and-transverse-finite-quotients) keeps boundary exclusion and binomial-only subgroup structure explicit.

The [H16 cycle parameterization](../../arguments/equations/chow_polytope_rigidity.md#set-level-symmetric-power-fiber-h16) is set-theoretic and supplies neither homogeneous equations nor scheme structure. The [proof-dependency inventory](../../investigations/proof-audit/README.md) separates essential computations from evidence, and records the geometric R-0024 rank replacement.

[R-0079](../../results/quartic_chow_pencil_classification.md) gives
actual defining equations for every geometric pencil in the
\((4,4)\) Chow-polytope fiber **in characteristic zero**.
The characteristic-two specialization gives a separate construction.
In type \((4,5)\), every characteristic-zero proper CI ideal with an
entire translated cycle is a diagonal translate of the explicit ideal.
Fixing the full cycle leaves a smooth \(\mathbf G_m\) of ideals.
Each has a unique quartic line \(kF\) and a unique quintic line in
\(S_5/FS_1\). [Cycle image](../../results/quartic_quintic_cycle_image.md)
· [Ideal fiber](../../results/quartic_quintic_ideal_fiber.md)

In every degree the
[trace tower](../../arguments/torus/chow_trace_cone_jets.md#a-sole-support-test-at-an-arbitrary-disjoint-line)
excludes sole support if just one actual generator has a cone jet
through degree four along a disjoint line. The coverage question is
whether further equation constraints force this or another usable
trace identity without a cone hypothesis.

On a fixed, generically regular carrier, the
[multiplicity comparison](../../arguments/torus/fixed_surface_restriction_lifts.md#comparing-multiplicities-on-one-fixed-carrier)
realizes nonnegative integer combinations of actual supported section
cycles by clearing their codimension-one denominators. The two-support
sextic criterion identifies one family in which the carrier symmetry
would supply the needed sections.

### Boundary lifting and finite-index source conditions

The [clean common-quadric boundary](../../arguments/equations/common_quadric_chow_boundary.md)
determines the full special scheme in every degree \(a,b\ge3\), for
any smooth \((1,3)\) curve and in every characteristic, under coprime
cofactors and nonzero first cancellation on \(Q\). Regular
cofactor restrictions give a residual source of dimension
\(a(a-2)+b(b-2)\). More generally, write nonzero restrictions as
\(\alpha=h\alpha'\), \(\beta=h\beta'\), with the common divisor
\(h\) of class \((h_1,h_2)\), and put \(Z'=V_Q(\alpha',\beta')\).
The [normal cancellation calculation](../../arguments/equations/common_quadric_chow_boundary.md#normal-cancellation-at-restriction-rank-drops)
gives kernel dimension \((h_1+2)h_2\) and exact image
\[
 h\,H^0\!\left(Q,\mathcal I_{Z'/Q}
            (a+b-3-h_1,a+b-5-h_2)\right).
\]
For \(h_2=0\), including regular restrictions and common trisecant
ruling factors, the
[ordinary-blowup theorem](../../arguments/equations/common_quadric_resultant_blowup.md)
identifies the coefficient base ideal as the square of the center ideal,
and the whole local graph as the ordinary blowup. These center points are
outside the closure of fixed-degree sole-support pairs, even for arcs with
higher contact with the center. If \(h_2>0\), the coefficient ideal
is not that square; the full higher-order graph remains unresolved.
Zero restrictions, common ambient cofactors and other global resultant
strata also remain outside this graph classification.
The balanced effective quadric subcycle rules out constant sole support
throughout the broader special-ideal scope, including restriction rank
drops. For the fixed monomial quartic it also rules out exact
Chow-polytope membership. This does not decide the closure of varying
translate arrangements.

The [signed higher cut and two-slice bounds](../../arguments/equations/common_quadric_higher_cancellation.md) now constrain disappearance of individual cofactor components, while the [full-pole and fixed-jet tests](../../arguments/equations/common_quadric_pole_interpolation.md) constrain simultaneous lifts on specified strata. Homogeneous controls show that disappearance itself is possible; these are not a complete graph description. For proper whole-cycle pairs the [occupied-quadric layer identity](../../arguments/torus/occupied_quadric_residual_layers.md) and [same-flag linkage](../../arguments/torus/occupied_quadric_residual_linkage.md) constrain successive actual cuts rather than boundary arcs. The [one-block common-row budget](../../arguments/normal-geometry/one_block_quadric_decrease_budgets.md) adds a pointwise screen and a scheme condition, not a global lifting theorem.

[H17](../../arguments/torus/boundary_reconstruction_and_defects.md) gives a linear obstruction and torsor for lifting labeled boundary equations through C, a separate torus-support defect, and bounded-degree embedded CI reconstruction. Compatibility of lifts is not sole-support realization; the finite-order counterexample does not apply to all marked filtrations or fixed-degree full formal data.

The [H17 fixed-degree realization criterion](../../arguments/torus/boundary_reconstruction_and_defects.md#exact-fixed-degree-realization-of-embedded-facet-schemes) reduces a specified compatible embedded facet diagram to finite homogeneous polynomial feasibility using an ordinary power of I_C. It is an exact criterion, not a proof of automatic existence or an efficient all-degree search.

The [translate and fixed-surface interface](../../arguments/torus/fixed_surface_restriction_lifts.md)
expresses containment by arbitrary forms as coefficient evaluation at the
chosen \((u,v)\), with joint transverse lengths retaining multiplicities.
Restricted syzygies recover the abstract first annihilator of the surface
equation; its embedded normal extensions remain necessary. On the toric
quartic, a hypothetical characteristic-zero sole-support \(C_0\) pair of degrees \(a\le b\)
can contain a power \(A^N\) only with \(4N>b\). No upper bound meeting
that threshold, or automatic extension of scalar semigroup descent to
the relation module, is established.

The [marked finite-index multiplication gate MJ1--MJ4](../../arguments/residuals/marked_line_local_geometry.md#finite-index-rigidity-of-higher-marked-jets)
adds a necessary local test for the primitive-at-marked-point
edge: the prescribed colength must be attained by an
**algebra**, not just a rank-\(c\) lattice. Multiplication
closure reduces to \(q+h\) border products, and for
\(q\ge3\) forces the first base-direction jet to be
linear in the normal parameter modulo its \(q\)-th
power. The endpoint test line yields a specific
second-base-jet coefficient when \(q\ge4\).
These are testable in the *actual* \(V_5\)
section spaces. They do not identify the
remaining nonprimitive mixed or endpoint
realization loci.

### What the equality-boundary correspondence leaves to realization

The [actual marked section spaces](../../arguments/residuals/blowup_residual_geometry.md#the-marked-correspondence-on-the-whole-equality-boundary)
on (V_5) give a fixed geometric incidence question in each allowed
bidegree. An appropriate conic resultant is necessary but does not
realize a proper pair: the common support off the conic and absence
of a whole marked fiber must still be tested in the *same* section
spaces. Neither a formal contact lift nor a separate choice of
boundary data supplies that pair. An endpoint and an interior slope
are distinct tests; a result on either should say which realization
condition it actually decides.

The [residual-corrected transfer](../../arguments/residuals/first_graph_finite_transfer.md#signed-finite-transfer-throughout-the-interior-equality-boundary) identifies the signed top defect on the image quintic even when the actual image intersection includes the conic. Its [local canonical ideal formulation](../../arguments/residuals/first_graph_finite_transfer.md#local-canonical-ideal-version-and-several-marked-points) identifies a colon ideal, not merely a genus correction. Neither substitutes for actual common-support realization in the section spaces.

## Coregularity and actual equation filtrations

The [local-cohomology interface](../local-cohomology/index.md#simultaneous-coregularity-versus-geometric-defects)
asks whether full actual equation filtrations detect failure of the
second-element coregularity condition. The pairwise cokernel is
\(H_I^1(S/(f,g))(\deg f)\) under the stated first-coregularity and
vanishing hypotheses. The [actual full-primary attachment quotient comparison](../../arguments/local-cohomology/actual_pair_coregularity.md#actual-attachment-equation-modules-are-the-dual-annihilator-layers) gives its local annihilator layers by canonical duality. The open step is to force their nonvanishing from actual homogeneous equations, or identify a specific filtered lifting obstruction with an attachment quotient. A finite conductor module already supported on \(C\) has zero higher local cohomology and cannot alone supply that argument.


## Transverse Chow norm as a finite source interface

The [Chow realization framework](../chow-realization/index.md) connects
this norm condition with the full translated-cycle incidence and the
first-moment question.

The [homogeneous transverse Chow/norm comparison](../../arguments/torus/chow_arrangement_moments.md#the-homogeneous-transverse-chow-form-as-a-section-norm)
compresses the global Chow-resultant condition after Chow-polytope rigidity
has placed the cycle in the translated-quartic family. The homogeneous
transverse form \({\cal C}_Z\) determines a norm polynomial
\({\cal N}_Z\) through an explicit bihomogeneous quartic kernel. For an
actual pair, the same \({\cal N}_Z\) is the projective resultant of the two
restricted homogeneous sources and a moving line in \(x_3=x_0\). On this
translated fiber the fixed-plane section is set-theoretically injective, so
this compression loses no arrangement-cycle information. Outside that
fiber, one plane section is not a global support criterion.

Classical border-basis theory supplies the complementary algebra gate:
formal multiplication data with the expected vector-space basis must satisfy
the commuting-matrix/border-reduction equations. The marked MJ1 test is a
specialized instance. This separates three levels that must not be
identified: transverse roots/Chow coefficients, a genuine finite algebra
with those roots, and a finite algebra arising from the prescribed
homogeneous source spaces.

The attachment quotient \(Q_1\) is not the next computable invariant to
force. For an actual proper pair,
[LC-A1 and the support criterion](../../arguments/local-cohomology/actual_pair_coregularity.md#actual-attachment-equation-modules-are-the-dual-annihilator-layers)
give \(Q_1=0\) exactly when the reduced support is the fixed curve.
Universal nonvanishing of \(Q_1\) is therefore essentially the terminal
STCI nonexistence statement. Intermediate questions include restrictions
on the resultant/norm image or its tangent and border-algebra strata,
existence of a cyclic homogeneous Hilbert lift with the central CI, and
the actual symmetrized-source torsion above. Each needs information beyond
the numerical budget or an equivalent terminal support criterion.


### Five-row radical test on the translated Chow fiber

The [trace-rank refinement](../../arguments/torus/chow_arrangement_moments.md#a-five-row-trace-rank-gate-for-one-translate-versus-residual-translates)
uses the characteristic-zero equality between the nilradical and the radical
of the regular trace pairing.  For the finite section algebra \(B\), the
full trace rank is four times the number of distinct translated components.
More sharply, the five homogeneous degree-four sections
\[
 x_0^4,\ x_0^3x_1,\ x_0^2x_1^2,\ x_0x_1^3,\
 x_1^4+x_0^3x_2
\]
already distinguish one translate from two or more: their restricted trace
map to \(B^\vee\) has rank four versus five.  Thus the rank-four locus is
given on each finite source chart by \(5\times5\) minors of a
\(5\times ab\) trace matrix.

This is the first concrete lower-complexity predecessor to the terminal
\(Q_1\) condition produced by the transverse-norm synthesis.  On a
Chow-matched pair containing \(C_0\), it is equivalent to sole support; the
point is computational form, not a logically stronger criterion.  Before
the translated-family reduction it is only a fixed-section test.


### The Rao defect is a terminal transverse source condition

The [first-loss theorem](../../results/first_loss_complementary_equations.md)
locates an earlier section failure by a complementary residual test and
a prescribed Jacobian class. At the first jump, five quartic multiples
of one leading section are in the actual next equation space, while
that section is absent in the preceding degree. This is an embedded
source-space restriction, not a characterization of all sole-support
pairs.

The
[all-degree hyperplane-jet calculation](../../arguments/equations/global_equation_jets.md#a-terminal-hyperplane-jet-defect-in-every-degree)
puts the rational quartic's classical one-dimensional Rao module into the
same transverse flag as the Chow norm.  For \(L=x_3-x_0\), restriction of a
degree-\(d\) equation through \(C\) to \(V(L^e)\) is surjective for
\(e\le d-2\).  The next restriction, to \(V(L^{d-1})\), has one-dimensional
cokernel generated by
\[
L^{d-2}(x_1^2-x_2^2).
\]
Thus the first source deficit on this flag occurs at normal order \(d-2\),
not at the reduced plane section.

In particular, for \(d\ge3\) every individual degree-\(d\) plane equation
through \(C\cap V(L)\) lifts to an ambient equation through \(C\).  The
fixed-plane norm and five-row trace tests are therefore useful cycle/support
compressions, but their reduced restriction spaces alone cannot supply an
all-degree homogeneous-source obstruction.  A next test must couple the
resultant to transverse plane variation through the terminal Rao order, or
use a different simultaneous global constraint.


### Fixed-depth individual source restrictions disappear in large degrees

The
[terminal hyperplane-jet theorem](../../arguments/equations/global_equation_jets.md#a-terminal-hyperplane-jet-defect-in-every-degree)
and the earlier fixed-center theorem give a uniform limitation on jet
strategies.  For any hyperplane \(\ell=0\) not containing \(C\), restriction
of degree-\(d\) equations through \(C\) to \(V(\ell^e)\) is surjective for
\(e\le d-2\) and first fails by one dimension at \(e=d-1\).  Independently,
any fixed center depth \(N\) is eventually source-surjective once
\(d\ge N+2\).

Therefore restrictions obtained solely from membership in the individual
equation source disappear at fixed depth.  This does not remove further
joint CI or global support conditions.  More precisely, the
[determinant truncation-image consequence](../../arguments/equations/global_equation_jets.md#fixed-determinant-truncations-forget-containment-of-the-quartic-in-large-degrees)
shows that for \(a,b\ge4r+3\), the attainable tuples
\((\Delta_1,\ldots,\Delta_r)\) are the same for pairs through \(C\) as
for arbitrary proper pairs avoiding the disjoint center line. The
[scheme-level refinement and actual residual controls](../../results/fixed_depth_determinant_incidence.md)
show more: imposing containment changes every such incidence only by an
affine factor, and in characteristic zero pure truncated targets occur on
actual residual pairs for every fixed order. This extends simultaneously
to bounded characteristic tests from any fixed containing surfaces, even
on reduced intersections of normal integral carriers in the stated larger
degree range. The controls have generic multiplicity one along \(C\);
they do not meet a prescribed higher-multiplicity candidate stratum. A
uniform support obstruction therefore needs deeper data or another joint
global condition.  On the symmetric hyperplane the unique
terminal class is represented by
\[
 (x_3-x_0)^{d-2}(x_1^2-x_2^2).
\]
The reduced fixed-plane Chow norm and trace-rank tests remain useful support
compressions, but their individual restriction spaces are already saturated
in every relevant degree.
