# Universal first moment across the research frameworks and literature

**Universal first-moment vanishing (UM1) is false in characteristic zero.** Over such a field the
[actual quartic–quintic CI](../../results/quartic_quintic_nonzero_first_moment.md)
has entire cycle \(3[C_+]+2[C_-]\) with marks \(q=\pm1\). Thus
\(M_1=\sum_i n_i q_i=1\) and the homogeneous first coefficient satisfies
\(h_1/h_0=-1\). Its two supports are distinct. The unrestricted
characteristic-zero question whether an actual CI has sole support
\(C_+\) remains open.

The [geometric synthesis](geometry_of_translated_intersections.md)
explains how carrier and endpoint proofs get a section from the two
equations on specific source loci, and what projection loses when
curves meet. This account connects the positive results and the
counterexample to the other frameworks. The
[exact proof boundary](universal_first_moment_proof_boundary.md#target-and-proved-coverage)
records their precise hypotheses. The
[retired historical Result crosswalk](universal_first_moment_result_crosswalk.md)
links to the immutable pre-counterexample classification. Use the current
[catalog](../../CATALOG.md) to locate statements and proof routes.

For targeted retrieval, start with the [framework assessment](#ii-framework-by-framework-assessment), [literature and applicability](#iii-relevant-literature-strongest-applicable-statements-and-non-implications), or [upward mathematical comparisons](#iv-upward-iteration-what-newly-changes). The detailed source discussion separates [residue and deformation](#source-fibers-residues-and-deformation), [linkage and graph comparisons](#actual-linkage-endpoint-and-graph-comparisons), [spectral collisions](#spectral-collision-coverage-and-remaining-source-incidence), and [Chow fibers](#chow-fibers-and-the-all-cases-cusp-comparison). For the conclusions, use [quartic mates and the marked cusp](#quartic-mates-and-the-marked-cusp), [balance hypotheses](#balance-and-actual-source-hypotheses), [embedded information](#embedded-realization-information), or [sole support and arithmetic](#remaining-sole-support-question-and-arithmetic-specialization). The [six-perspective review record](#disposition-of-the-six-perspectives) is separate from those mathematical conclusions.

## I. What the geometric arguments explain

The [source-to-Chow transfer comparison](actual_pair_to_chow_transfers.md)
follows one actual pair through its carrier, residual and boundary
constructions. The [geometric synthesis](geometry_of_translated_intersections.md)
owns the explanation of the actual-source mechanisms. The comparisons
below retain the different proof scopes and review history.

## II. Framework-by-Framework assessment

The table compares all ten frameworks. The source/residue statements retain the independent review scopes at their owners; later geometric comparisons retain their own stated review status.

| Framework | Revised role and exact remaining question |
|---|---|
| [F-0001 Torus boundaries](../../frameworks/torus-supported-boundaries/index.md) | In the simple/double range both full limits retain a flat quotient of the fixed conormal sheaf. The two non-ACM pure-hull controls show why the actual quotient and endpoint corrections matter. The new vanishing proof uses a different residual in a proper auxiliary CI. |
| [F-0002 Embedded quotients](../../frameworks/embedded-torus-quotients/index.md) | Mixed residues recover the paired cycle, while embedded multiplication can still vary over it. On each used quadric in smaller degree at most five there is one generic spectral block per supported curve. The reduced top layer still can have a nonzero moment. |
| [F-0003 Formal normal geometry](../../frameworks/formal-normal-geometry/index.md) | At a doubled component one transverse intersection survives the first blowup. It specifies the generic ribbon direction. The disjoint-line jets instead give the marked pairing, and simultaneous extension of those directions at shared endpoints is a separate condition. |
| [F-0004 Arithmetic](../../frameworks/arithmetic-supported-lifts/index.md) | Integral first jets constrain non-eigen unramified sources; conductor-group depth, polarized descent and strong-root precision remain distinct. |
| [F-0005 Carrier normalization](../../frameworks/carrier-normalization/index.md) | Exact downstairs mate monoids persist; ordinary source-derived norm relations exist for all actual pairs, and their boundary trace is the same source residue; fixed-carrier Hodge/APic criteria remain independent. |
| [F-0006 Global realization](../../frameworks/global-equation-realization/index.md) | Complete fixed-Chow lower pencils force the higher generator to be a power on the fiber. At the critical all-double degree a wider complete family can also force a square at an integral carrier. The full realization locus has other sources, including ones without a complete orbit. |
| [F-0007 Residual construction](../../frameworks/residual-construction/index.md) | Linking the reduced support of a \((4,5)\) source recovers its quartic system from a line bundle on the heavier component. The return link determines the ideal. In the simple/double balance theorem a different auxiliary link retains the marked Rao module and a fixed divisor. |
| [F-0008 Spectral roots](../../frameworks/spectral-roots/index.md) | Full-root Picard torsion includes conductor gluing and still needs ambient source lifts; elliptic contact strata separate these conditions and saturation. |
| [F-0009 Local cohomology](../../frameworks/local-cohomology/index.md) | The marked Tor comparison uses the reduced-support Rao socle. For the separate quartic ancestor problem, invariant pencils can have a translated \((3,1)\) cycle, but their first-normal direction is excluded for a common ancestor of the two fixed targets. Its degree-four residual would leave the translated locus. |
| [F-0010 Chow realization](../../frameworks/chow-realization/index.md) | Generic ideals and finite quotients describe all embedded lifts pointwise. In \((4,5)\) the proper-CI scheme fiber over each realized full cycle is a smooth torus of dimension one in characteristic zero. The general degree-specific image remains open. |

## III. Relevant literature, strongest applicable statements and non-implications

**Direct primary algebra for the proposed proof.**

* Cattani–Dickenstein–Sturmfels,
  [*Computing Multidimensional Residues*](https://arxiv.org/abs/alg-geom/9404011),
  gives a rational global-residue expression for traces of
  finite-dimensional complete intersections. It applies to the
  zero-dimensional fibers of the finite cover when the leading
  fiber forms remain a regular sequence. It **calculates** (T), but
  Euler–Jacobi vanishing on lower residue numerators does not imply
  vanishing of the **trace**, whose numerator includes the Jacobian.
* D'Andrea–Jeronimo,
  [*Rational Formulas for Traces in Zero-Dimensional Algebras*](https://arxiv.org/abs/math/0503721),
  expresses the trace of a multiplication map via generalized Chow
  forms, including sparse resultant formulas for suitable torus CIs
  over characteristic zero. This verifies the trace/Chow
  coefficient dictionary; it does not make its value zero.
* Eisenbud–Ulrich,
  [*Duality and Socle*](https://www.math.purdue.edu/~bulrich/papers/Duality-and-Socle-180119.pdf),
  Theorems 8.1, 8.3 in the referenced manuscript, relate
  the relative CI different and trace duality for finite-free
  presentations. PR #171 uses them for endpoint different lengths.
  They constrain **trace lattices**, not the particular mixed
  trace without a source identity.
* Eisenbud–Schreyer,
  [*Resultants and Chow Forms via Exterior Syzygies*](https://arxiv.org/abs/math/0111040),
  produces the cycle Chow form from a determinant of a Chow complex.
  The proper two-surface pair supplies the Sylvester resultant.
  Factorization or a perfect-power Chow target still requires an
  actual pair and does not establish a vanishing coefficient.
* Vaccarino,
  [*The ring of multisymmetric functions*](https://www.numdam.org/articles/10.5802/aif.2111/),
  controls the coefficient algebra of the full transverse
  Chow product, in characteristic zero especially through mixed
  power sums. It yields an invariant-theory dictionary, not
  additional necessary CI relations.

**Strong geometric and arithmetic input.**

* Hartshorne–Polini,
  [*Quasi-cyclic modules and coregular sequences*](https://arxiv.org/abs/1907.05472),
  Theorem 3.1 under its regular-sequence and higher-local-cohomology
  hypotheses, gives an equivalent local-cohomology criterion for
  a set-theoretic complete intersection. It is the strongest
  **abstract all-degree criterion** in the corpus, but there is no
  established map from its simultaneous coregularity defect to M1.
  Their [*Divisor class groups of singular surfaces*](https://arxiv.org/abs/1301.3222)
  supplies a fixed-carrier almost-Cartier criterion when the
  marked curve meets the singular locus only finitely; not when
  it is generically singular along the carrier.
* Česnavičius–Scholze,
  [*Purity for flat cohomology*](https://annals.math.princeton.edu/2024/199-1/p02),
  Corollary 7.2.3, and Cotner–Zavyalov,
  [*Lefschetz theorems in flat cohomology and applications*](https://www.cambridge.org/core/journals/compositio-mathematica/article/lefschetz-theorems-in-flat-cohomology-and-applications/8556201EDB51D7F2F76F5950A800CD64),
  Theorem 1.1.8, supply strong Picard-saturation and
  numerical-Picard triviality for projective complete intersections
  under their stated hypotheses. PR #172 uses these to sharpen
  **fixed-carrier** divisor-class realizability; neither provides
  a class-group functional whose values are the torus positions.
* Bănică–Forster, [*Multiplicity Structures on Space Curves*](https://www.mathematik.uni-muenchen.de/~forster/eprints/multip_struct.pdf),
  and Ferrand's doubling construction give the primitive and
  quasiprimitive extension framework. Their hypotheses concern
  specified conormal quotients, not all finite-free CI trace algebras.
  Goto–Heinzer–Kim's
  [leading-ideal theory](https://www.sciencedirect.com/science/article/pii/S0021869307001202)
  classifies local initial-form phenomena for height-two regular
  parameter ideals; the global homogeneous lift remains a separate
  problem.
* Kapranov–Sturmfels–Zelevinsky, *Quotients of toric varieties*
  (Math. Ann. 290 (1991)), gives the normalized toric Chow quotient
  and fiber-polytope fan. PR #173 computes its special four-ray
  fan. Chow quotient geometry controls **cycles and limit strata**,
  not proper-CI preservation.
* Benoist, [*The resultant divisor is negative*](https://arxiv.org/abs/2601.11474)
  (2026), gives a tower of blowups for gcd strata of **binary**
  forms and identifies a normal cancellation map in its setup.
  This is a promising algebraic template for the pair restricted to
  \(L\), but its theorem is not an all-dimensional blowup of the
  \(\mathbf P^3\) equation-source incidence.
* Brevik–Nollet,
  [*Noether–Lefschetz theory and surfaces containing a multiple curve*](https://doi.org/10.1017/nmj.2026.10139)
  (published 19 October 2026), Theorem 1.1: over \(\mathbb C\),
  for a smooth projective threefold \(X\) with \(H^1(O_X)=0\),
  smooth connected \(C\subset X\), \(m\ge2\), and very general
  sufficiently high-degree surface \(Y\) containing the **ordinary
  infinitesimal neighborhood** \(I_C^m\),
  \(\operatorname{Pic}(X)\to\operatorname{Pic}(Y)\) is an isomorphism.
  In particular very general such thick surfaces in \(\mathbf P^3\)
  have Picard generated by \(O(1)\). This is relevant to the
  *entirely-thick* carrier locus, but neither controls **special
  carriers** chosen by a mate nor identifies the generally
  non-Cartier class of \(C\) with an invertible sheaf.
  The comparison applies on its stated loci.
* Ferrand–Szpiro/Forster's affine lci STCI theorems do
  not preserve the projective boundary or split the projective
  bundle into two prescribed homogeneous equations. The
  characteristic-positive binomial construction (Barile–Morales–Thoma)
  relies on Frobenius and concerns positive characteristic.

**Literature status.** Craighero–Gattazzo's classical \((4,4)\)
and cubic-carrier exclusions, together with Eisenbud–Harris (2024)
and Murayama's April 2026 notes, still leave the unrestricted
characteristic-zero rational-quartic STCI problem unresolved on the
checked sources. The quartic–quintic counterexample separates that
open question from universal balance on multi-support arrangements.

## IV. Upward iteration: what newly changes

**The cycle base is known more precisely than the realization image.**
The [product Chow isomorphism](marked_chow_configuration_boundary.md#the-product-chow-image-is-the-symmetric-power)
identifies the reduced product image with \(\operatorname{Sym}^m S\) in
characteristic zero, including repeated and toric boundary factors. It
resolves the normalization-only question for this cycle space. Ordered
deletion and unordered subcycle correspondences can therefore be compared
on the cycle base itself. Their compatibility with actual CI source spaces
is a further question: recovery of factors supplies no embedded lift.
The [spectral closure degree tests](spectral_closure_degree_tests.md)
(independently reconstructed at their stated scope) distinguish the full balanced
spectral locus from the reduced/invariant \((4,b)\) image closure for
\(b>4\), whereas the known \((4,4)\) image fills the balanced locus.
The comparison concerns balanced spectra and the fixed invariant image.
The actual quartic–quintic witness gives nonclosure already by its nonzero
first coefficient. Determining the balanced actual image is a separate
question. The [full-fiber descent criterion](full_finite_fiber_descent.md) extracts embedded inverse images for a specified finite map; [noncyclic actual controls](last_power_projection_control.md) separate these from balanced divisors of the projected scheme image. Those controls have zero total moment and do not settle the nonzero-moment balanced-subcycle question.

The [middle-cubic equality criterion](middle_cubic_bound_and_full_fibers.md) forces balance in its sharp range, not for every actual pair. An unbounded-degree nonzero-moment control shows failure of a specified pure-power selection. The [grouped pairing and additive-compound detection](grouped_residue_balanced_factors.md) tests exact balanced subcycle existence in a given actual CI without forcing a successful size.

**Three kinds of source and limit data must remain distinct.** First jets
at the disjoint projection line compute the scalar \(\Theta\), and
suitable two-jets at every regular binary center pass the specified low
trace/Jacobian tests with arbitrary \(\Theta\). Characteristic coefficients
from containing surfaces have a separate coefficient-weight filtration and
fixed-depth residual controls. Finite jets of an opposite block-action
degeneration are jets in its parameter, with degrees growing with the
prescribed depth; they are not the normal layers along \(C\). None of
these comparisons identifies the full, source-dependent translated-support
incidence with its truncation, and fixed-rank whole-support tests retain
their stated scope. The independently reconstructed
[two-slot control](spectral_toric_boundary_jet_control.md#matching-all-five-low-trace-values-at-arbitrary-boundary-depth)
shows that the low trace/Jacobian targets and arbitrarily deep opposite
block-action jets can hold simultaneously with arbitrary \(\Theta\): for
each \(N\), use \(D=4(2N+4)\). Thus adding those tests to each other
does not determine the residue uniformly in degree. The remaining cycle has
nontranslated residual components; this comparison says nothing against exact
bidegree-dependent support tests.

**Endpoint reconstruction and carrier descent answer different questions.**
The [homogeneous endpoint coverage map](chow_homogeneous_endpoint_conversation_coverage.md)
routes to the actual Sylvester quotient, liaison filtrations and ideal-core
criteria for recovering homogeneous generator spaces. The endpoint core
criterion is not conductor descent for a mate on a normalized carrier.
Likewise, the nilpotent quotient flag on a blown-up projection base is not
the conormal filtration along \(C\). The final endpoint dualizing-frame
comparison is adjunction, and its logarithmic scalar criterion is again
\(h_1=0\). The November 30 decision parked further endpoint and
corner-conductor calculations that reproduce this criterion. Quotient flags
and isotrivial limit calculations are also parked as independent programs.
Their source information remains available for a specified realization or
collision. The [cusp comparison](#chow-fibers-and-the-all-cases-cusp-comparison)
explains the distinction between recovering the coefficient and proving
balance on a source locus.

**Embedded structure changes the source map, but its moment can be critical.**
The [actual CI deformation calculation](actual_ci_chow_deformation_geometry.md)
strengthens the fixed-cycle comparison: the square and sheared sources
have different full Chow differential images, detected by an actual
homogeneous degree-eight perturbation. Thus even the source-map germ is
not recovered by the paired cycle. The displayed perturbation violates
the full translated-cycle
trace identity, and all these sources have zero first normal layers.
The first-moment residue has zero differential there and an explicit
quadratic leading term. This derivative in equation parameters is distinct
from the derivative in the projection parameters in the Hilbert-symplectic
identity. That identity and the central-CI converse supply no missing
restriction on the new source tangent. The earlier arbitrary-residue
containing-pair controls likewise preclude a vanishing argument based only
on the unrestricted quadratic form; exact whole-cycle incidence is essential.

**The endpoint rank test loses a specific factor.** The
[missing-coefficient determinant](opposite_endpoint_moment_compatibility.md)
is \(M_1\) times the cyclicity determinant. The actual fixed-cycle family
has evaluation ranks twelve and fifteen, so this identifies the source
of extra rank loss in the old endpoint-slope comparison. Replacing the
characteristic polynomial by the minimal polynomial instead loses the
generic lengths in general. The [quartic–quintic counterexample](opposite_endpoint_moment_compatibility.md#the-quarticquintic-counterexample-has-full-evaluation-rank)
has full evaluation rank at both generic endpoints, so even the determinant
that permits extra vanishing fails as a universal CI condition. Proportional root lengths transfer balance from an
independently depressed polynomial; uniform finite flatness is sufficient
but unnecessarily strong for the numerical implication. Neither the
joint-recovery liaison map nor opposite-chain equivalence constructs that
polynomial or its multiplicity comparison. This closes the proposed use
of raw rank loss as evidence for balance, while preserving the full
embedded endpoint systems as resources for a specified source map.

**Generation is the common issue, not a common defect module.** A free hull,
a quotient second relation, a divisor class, and an upstairs section can all
exist while the marked ambient coordinates fail to realize them. The exact
fiber-product, specialization and conductor maps explain different instances
of this phenomenon. They cannot be identified by matching lengths or names.
Even \(D(C_{u,v})\simeq k(-1)\) with its sign is unchanged as \(u/v\)
varies; it does not recover the value of the moment. The embedding and
extended multiplication must be retained.

**Finite sign symmetry is more relevant than full torus symmetry, but
asymmetry is also easy to manufacture.** The exceptional quartic family is
already sign invariant. Its ramified equation thickenings give genuine
sign-breaking repeated CIs with zero moment, including a degree-sixteen
pencil transverse to both parity spaces. In the sector \(K^{\rm sat}=I_C\),
even the signed generator profile of the free hull is already forced by
the CI degrees. Along the parity homotopy, the full parity-part quotient
algebra is fixed away from zero while the source differential varies. A useful new constraint must
survive such sources and the known projected-image defects. It cannot stop
at noninvariance or nonsaturation. Nor does merely escaping all sign-eigen
members of a source plane suffice: the explicit degree-sixteen control
does so with zero moment.

**The new identities change old tests.** The first-jet differential has an
integral product-of-source-ideals constraint and rejects a known ramified
trace-matching residual control. It also reaches a specified non-eigen
unramified source family. Conversely fixed-depth residual controls still
prevent promoting these necessary conditions to complete support criteria.
Endpoint cohomology supplies restrictions before any unknown Rees map,
while actual source specialization now has explicit correction modules.

**The carrier and entirely thick routes retain independent force.**
The factor reduction makes every generator of a minimal-degree-product
counterexample integral. The actual quartic–quintic witness is generically
curvilinear, so even the normal-carrier replacement criterion permits an
actual source of nonzero moment.
The [elliptic comparison](../carriers/elliptic_contact_and_spectral_comparison.md)
retains every contact/conductor stratum and the nonsaturated normal-relation
alternative. Its [conjugate-carrier intersection](../carriers/elliptic_conjugate_sources.md)
is an actual generic normal CI of type \((2,2)\), with marked length four
and residual degree 48. Actual source cancellation has prescribed poles on
the vertical divisor; normalized global sections already exist in every
degree and cannot alone settle descent. Its birational carriers break the relevant sign symmetry,
so the norm exclusion does not dispose of this constructive family.

## V. Bounded source questions and geometric alternatives

### Source fibers, residues and deformation

The equations-to-residue comparisons describe source fibers and the
data that Chow and spectral projection forget. For balance they retain
source hypotheses that can now be checked against the nonzero-moment
quartic–quintic witness. The
[monomial-center source gate](first_jet_source_compatibility.md) gives
quadratic first-jet conditions unaffected by higher layers. The
[second-layer response](second_layer_source_compatibility.md) identifies
their rigidity with the central ideal's linear symmetries: the quadratic
response has rank two at powers of independent linear forms and rank three
elsewhere, whereas the distinguished \(xy\)-response vanishes only for
ambient-axis powers. For every regular center and \(a,b\ge5\), compatible
choices of first and second layers yield actual global containing equations
with arbitrary \(\Theta\), all five specified linear/quadratic trace values,
and the equivalent leading Jacobian class. Choosing \(\Theta=ab/2\)
does not change that conclusion. For \(a,b\ge6\), the reviewed affine-coset
Bertini argument gives reduced complete intersections with residual curves
and normal integral carriers, smooth along \(C\). Full translated support
is not imposed; at nonzero \(\Theta\), these reduced controls cannot have it.
They do not have the generic multiplicity required for sole support. They delimit this finite set of source tests. Nonzero values of the actual
translated moment now occur independently by scaling the quartic–quintic
example.

The [residue/cycle comparison](residue_cycle_and_scheme.md) and
[joint residue tower](residue_moments_and_joint_spectrum.md) sharpen which
information a source test retains. The reduced whole-cycle case forces zero
skew residue; the identity \(\Theta=2M_1\) itself extends to odd
characteristic. In characteristic zero, mixed residues recover the full
paired cycle, including spectral collisions. Separate marginal spectra
lose pairing even among actual reduced quartic CIs. Yet an actual flat
\((8,8)\) family has constant entire cycle and central binary CI while its
generic nilpotent algebra changes. The weighted residue forms have precisely
the nilradical as radical; the unweighted residue pairing is perfect.
Even a perfect bilinear form alone does not determine multiplication, as
the explicit local constant-Gram family shows. Thus the actual Frobenius
algebra or full ambient-marked residue functional must be distinguished
from its scalar and spectral probes. The same actual family also crosses
the [endpoint slope-cyclicity condition](residue_cycle_and_scheme.md#endpoint-slope-cyclicity-can-change-in-the-same-fixed-cycle-family):
the minimal polynomial changes from \((T^4-1)^3\) to \((T^4-1)^4\),
while the characteristic polynomial remains \((T^4-1)^4\). Its degree
is therefore twelve at the noncyclic fiber and sixteen at the cyclic fibers.
Full paired-cycle recovery determines neither slope cyclicity nor the
local source algebra.

The new [differential-image comparison](actual_ci_chow_deformation_geometry.md)
answers the retained request for an informative globally homogeneous
deformation of this fixed-cycle source: its embedded dependence affects
the full Chow map. The separate [endpoint factorization](opposite_endpoint_moment_compatibility.md)
explains the associated evaluation-rank change. The control distinguishes
integrable directions in reduced exact translated incidence from
unrestricted CI tangents. At zero-first-layer sources, the residue quadratic tests such
directions. The sheared family exhibits distinct embedded sources
with a shared cycle: the non-invariant members lie outside the
closed sign fixed locus, although their cycle has a reduced CI Chow
approach through \(I_0\). Passage to generically curvilinear structure
does not supply an embedded smoothing.

This does not weaken the existing
[full unweighted perfect-residue support criterion](sole_support_first_jet_gate.md#full-exact-stci-jet-criterion-ideal-powers-and-the-perfect-residue-pairing):
that criterion tests actual products against the full algebra. The
[fixed-depth characteristic-coefficient theorem](../../results/fixed_depth_determinant_incidence.md)
compares tests of total coefficient weight at most \(L\) once
\(a,b\ge L+3\); its reduced normal-carrier controls require even
\(a\ge L+4\) and \(b\ge L+4\). The low-trace theorem above instead
fixes an arbitrary binary center and the specified two-jet targets. These
are different finite-test limitations. Neither imposes the entire translated
cycle or a prescribed higher multiplicity on \(C\), and neither rules
out source-dependent, growing-depth support criteria. The full residue
tower gives a way to study source fibers and collisions.

### Actual linkage, endpoint and graph comparisons

The [source comparison](chow_source_compatibility_synthesis.md) retains
the original presentation of \(J\), \(\tau J\), their sum and intersection
and both Koszul maps, including the induced multiplication and first
normal coincidence loci. Known sign-breaking zero-moment thickenings
show why saturation torsion, nonstandard parity and free replacement
alone fail to characterize the nonzero-moment locus. The explicit
quartic–quintic source gives a contrasting test with nonzero residue.

The [endpoint cohomology profile](boundary_section_cohomology.md)
excludes the diagonal length-nine and length-ten examples using the
two-lattice interpolation and embedded multiplication. The
[elliptic comparison](../carriers/elliptic_contact_and_spectral_comparison.md)
keeps root gluing, saturation and actual section descent separate. For
the marked absorption controls, the normal-flat generic-CI comparison
is established; the absence of normal flatness and global source
lifting impose separate conditions.

The [cycle-first geometric synthesis](transverse_coefficient_realization_synthesis.md),
[focused endpoint coordinate geometry](chow_endpoint_coordinate_geometry.md)
and [literature discovery comparison](../../literature/chow_realization_connections.md)
provide different ways to study these maps: the full plane-CI family and its
generator bundles, conormal and marked-boundary geometry, wonderful models
of character incidence, and source-sensitive limiting sectional discriminants.
The cyclic section hull, a plane-family completion, stable extension of
markings and an embedded CI limit retain different data and hypotheses.

The [selected-block actual CI family](intrinsic_limits_linked_rao_defects.md)
gives balanced sources with the same non-ACM pure hull in both intrinsic
directions and a nonstandard-parity Rao head. The full initial ideals
make the difference in the finite endpoint corrections explicit. Thus
neither the Chow cycle, the source Hilbert function, nor the shared
pure hull determines their distribution. The intrinsic action preserves
the entire cycle and its moment. The unresolved comparison concerns
the restrictions the original equations impose on marked multiplication
in the full degeneration. The
[minimal degree-product reduction](universal_first_moment_proof_boundary.md#minimal-degree-product-and-irreducible-generators)
shows why these examples, with a reducible generator, do not test the
narrower minimal-counterexample class.

The [common projection graph](spectral_translation_projection_graph.md)
puts the marked tangent directions and the exceptional line at the
spectral origin in the same pencil. The binomial quartet shows directly
that the spectral shear changes how branches are glued at one endpoint.
The generic algebra, its commuting operators, and the numerical
exceptional cycle leave the projected genus undetermined.

The [connected source/Chow synthesis](chow_source_compatibility_synthesis.md)
reconciles the completed probes with the Hilbert, linkage and boundary
descriptions. The weighted configuration form expresses balance as nullity
of one Hamiltonian direction on the actual image. The filtered linkage map
identifies the marked jets carrying the same scalar. Punctured cyclic lifts
and their free hulls locate the remaining extension conditions at the
projection origin. Spectral Fitting modules and boundary norms retain the
same determinant with its actual multiplicities. Source-derived traceless
subquotients suffice without proportionality to one smaller divisor.
These are connected parts of one source-compatibility question.
The [relative first-jet theorem](relative_chow_source_jets.md) and
[actual quartic collision](relative_chow_collision_control.md) now carry
that comparison through specialization. They distinguish a Tor kernel
from the additional special-reduction layer; the latter has a nonzero
quintic jet and exactly the spectral weight lost by reduction. The marked
equation residue and actual Hilbert extension remain compatible.

### Spectral-collision coverage and remaining source incidence

[Paired cycle recognition](paired_cycle_recognition.md) separates actual
counterexamples, cut lengths and masses, and the stronger provisional
relative closedness claims. The [sign comparison](orbit_positive_summand_bound.md#the-provisional-sign-comparison)
is conditional on overlap and remains outside accepted coverage.

The [marked collision comparison](framed_collision_restrictions.md#7-same-spectrum-different-realizability)
gives two reduced arrangements with the same spectrum and the same
ordinary and exceptional \(S=0\) logarithmic differentials.
Only the original has a homogeneous CI realization: the interchanged
groups fail the common-mate test in every possible reduced bidegree.
This is a full paired-cycle distinction, not an exclusion of the
spectral polynomial. The [actual sextic--octic smoothing](actual_collision_smoothing.md)
removes triple collision groups of the moving marks on a **reduced**
CI; it is not a smoothing of a nonreduced embedded or Chow point.
The [weighted Jacobian character incidence](marked_character_and_residual_tests.md)
and R-0155 distinguish the prescribed cycle from actual embedded
realization. None changes the UM1 counterexample or the singleton gap.


The [orbit endpoint comparison](orbit_endpoint_interpolation.md) works
directly with both equation expansions. The contracted end schemes
recover generic lengths even for coincident spectral values. Their
[homogeneous bounds](orbit_resultant_bounds.md) force at least two
copies elsewhere from the data at either mark of the displayed
quartic–quintic pair. That numerical test can give zero on a
[powered and sheared source](orbit_endpoint_examples.md#a-change-of-thickening-with-fixed-cycle).
Neither a general balanced selection nor the exclusion of a singleton
follows from the interpolation formula alone.
The [simultaneous contact budgets and two-cut test](../../results/endpoint_contact_budgets_and_root_survival.md) recover individual generic lengths from two local cuts of the full raw pair. Identical extreme rows and arbitrarily deep generator-wise raw coefficient agreements can produce different entire translated cycles; the conditional tangent bound does not establish survival of a second mark, and the balanced-pencil examples preserve only specified complete fibers.
The [smooth-endpoint coefficient-scheme criterion](../../results/smooth_endpoint_coefficient_roots.md) forces all the marks of one surface (including its constant coefficient nilpotents) into the mate under a strict two-end degree bound. Fixed quartic coefficient gcds give the restricted local lengths, not the full moving length. This does not force an additional mark on the first surface, nor a general balanced subcycle.

The [sextic–octic controls](translated_quadric_collision_controls.md#3-two-exact-sexticoctic-controls) give clean quadric-label and tangential ribbon collisions in different actual source families. They add higher-degree realization controls, not a moment theorem or singleton existence.

Spectral collision excess zero is balanced. The
[paired endpoint bound](paired_residual_endpoint_bound.md)
covers spectral collision excess at most three for \(b\ge8\).
The [paired conormal refinement](paired_conormal_endpoint_separation.md)
gives the sufficient bound \(4b\ge7e+8\) for spectral collision excess
at most \(e\), including excess at most four for \(b\ge9\). The
[low-degree simple/double reduction](chow_realization_moment_separation.md#multiple-supports-in-every-mate-degree)
retains its separate hypotheses. The known symmetric-power base and degree-specific spectral images do not determine
the remaining source incidence. The [equal-degree Chow morphism](chow_source_parameter_geometry.md#source-parameter-space-and-equal-degree-chow-fibers)
is affine on the proper-pencil locus. A nonconstant map from a connected
reduced complete curve at fixed Chow must leave that locus. The
[exceptional \((4,4)\) example](chow_source_parameter_geometry.md#the-equivariant-restriction-is-the-relevant-intermediate-generality)
and the [classified \((4,5)\) fiber](../../results/quartic_quintic_ideal_fiber.md)
have no intrinsic-torus-fixed proper CI in the indicated fibers. Which
other fibers contain a fixed CI remains open. Universal
embedded smoothing from reduced translates in the fixed ambient space
is [false](actual_ci_chow_deformation_geometry.md#embedded-smoothing-from-reduced-translated-arrangements-is-closed),
although the sheared \((8,8)\) sources share a cycle with an explicit
reduced CI Chow approach through \(I_0\). Universal inclusion in the
full fixed-degree reduced-CI Chow closure is also false for the
[exceptional \((4,4)\) cycle](quartic_hilbert_chow_limits.md#chow-closure-and-full-opposite-limits).
Even after spectral projection, every reduced translated CI has
\(h_1=0\), so the closed homogeneous hyperplane excludes the explicit
actual \((4,5)\) spectrum and its powered versions. This gives nonclosure
even in \((4,10)\), where a reduced source exists by the
[fixed quartic carrier theorem](fixed_carrier_chow_arrangements.md#parameter-space-and-characteristic-dependence).
Further comparison of balanced spectra and full Chow fibers belongs
to the degree-specific realization question.

### Chow fibers and the all-cases cusp comparison

The actual embedded CI, its full Chow form and its spectral polynomial
determine successively less. The
[full-Chow classification](full_chow_scheme_fibers.md) is at the level
of geometric points and retains generic embedded ideals and finite
quotients. The [spectral fiber](spectral_chow_fibers.md) is a scheme
fiber of the symmetric-power projection. Its nilpotents can occur with
distinct full Chow factors. The
[central length and socle criterion](chow_fiber_ci_recognition.md)
recognizes a specified pure lift as a homogeneous CI. It can identify
actual sources for testing a proposed mechanism, but the criterion gives
no additional constraint on their moment. The spectral polynomial already
fixes \(h_1\), so comparisons within a fixed spectral fiber only test what
source data the proposed mechanism retains. In characteristic zero every
realized \((4,5)\) spectrum is \(3[q]+2[-q]\) with \(q\ne0\), hence has
\(M_1=q\). Over the reduced orbit of these full cycles the proper-CI
family is \(\mathbf G_m^3\). Forgetting the ideal leaves two parameters
for the paired Chow factors. Keeping only the spectrum leaves \(q\).
Thus a fixed full cycle has a smooth one-dimensional CI fiber, while
a fixed spectrum has a two-dimensional CI fiber within this family.
[Cycle image](../../results/quartic_quintic_cycle_image.md) · [Both forgetful maps](../../results/quartic_quintic_ideal_fiber.md#geometry-of-the-fiber)

The [finite correspondence to the intermediate carrier](quadric_residual_cartier_geometry.md#retaining-both-actual-equations-in-the-comparison)
adds an actual-source model for comparing balance with cusp descent. The
[normalized cusp period](../../literature/cuspidal_periods_relative_classes.md#the-spectral-cusp-and-its-boundary-class)
and the local Cartier equation detect the same first gap. The original
CI gives a finite graph, whose [whole-order multiplication trace](marked_cusp_trace_modules.md#the-marked-trace-at-one-endpoint)
descends exactly at zero moment. A power family shows that descent
can hold on a nonflat graph. The [genus comparison](spectral_carrier_genus_and_limits.md)
shows on the pure representative that the first gap changes arithmetic
genus by one. The actual quartic–quintic spectrum has a nonzero cusp class, so
neither trace descent nor Cartier descent holds on the entire actual
source image.

The [normalization torsion calculation](marked_cusp_trace_modules.md#ordinary-normalization-pullback-cancels-the-marked-first-jet)
shows that the first jet cancels on ordinary normalization pullback
because the removed torsion has the opposite marked action. The
[first gap of the strict order](strict_cusp_graph_gap.md) varies within
a single \((8,8)\) Chow fiber. In one of those sources its length stays
constant under spectral shears although the trace changes. This retains
the distinction between the marked operator and the size of the quotient.

The [normal-motion image calculation](normal_motion_endpoint_restriction.md)
is exact but image membership for the prescribed class already amounts
to zero moment. The [higher-order attachment calculation](quadric_higher_order_attachment.md)
retains the way the same equations restrict at used quadrics, including
when first-order departure is insufficient.
[Local attachment types allow arbitrary positions](quadric_attachment_positions.md#the-ambient-source-imposes-the-positional-relation)
until an ambient equation condition is imposed. A map from those
restrictions to the cusp trace would have to retain the generic
weights and allow the nonzero trace of the quartic–quintic source. The
[plane Poisson control](residual_plane_poisson_boundary.md)
also shows why retaining data on a single cut cannot substitute for
coupling across the actual equation pencil. The
[marked residual complex](marked_residual_complex_comparison.md)
exhibits the source-dependent correction lost in an unmarked central
homotopy. These comparisons distinguish the retained source data
from the first coefficient they can recover on a specified family.

### Synthesis coverage and stopping judgment

#### Quartic mates and the marked cusp

**Actual quartic mates.** Three or more distinct translates force a
balanced cycle in every quartic mate degree, by a full invariant limit
of the same degree type. In \((4,5)\) the one-character strata are
excluded by restriction to the residual conics. The two-character
overlap realizes the \((3,2)\) profile. [R-0118](../../results/quartic_quintic_cycle_image.md)
excludes the remaining \((4,1)\) profile. In characteristic zero,
on the displayed integral quartic the residual
\(K_-\) meets \(C_-\) at ten simple smooth torus contacts and misses
\(C_+\). Restriction of any entire translated mate to \(K_-\) gives
\(4b=10s\), with \(s\) the multiplicity at \(C_-\). The only mates on
this carrier are therefore scalar powers of the quintic modulo the
quartic, by codimension-one extension and projectivity. Every entire
translated \((4,5)\) ideal in characteristic zero is a diagonal
translate of this ideal. On **each realizing quartic** the entire mates
therefore have degrees \(5j\) and are quintic powers modulo the quartic,
up to scalar. On **each quintic generator**, including every linear
shear by the quartic, the corresponding mates have degrees \(4j\) and
are quartic powers modulo that quintic, up to scalar, for \(j\ge1\).
[Ideal classification](../../results/quartic_quintic_ideal_fiber.md) · [Mates on a quintic generator](quintic_mate_family.md#varying-the-quintic-generator-of-the-same-complete-intersection)
[Three supports](quartic_three_support_vanishing.md)
· [Two-support reduction](two_support_quartic_source_reduction.md)
· [Conic exclusion](two_support_residual_conics.md)
· [All mate degrees on the displayed quartic](../../results/quartic_quintic_nonzero_first_moment.md#all-mate-degrees-on-this-quartic)

**The marked cusp.** Every actual pair with entire translated cycle
gives an ordinary norm on the normalization. Its first jet reads the
marked cusp class. The quartic–quintic norm has a linear term, so
universal descent fails. In the fixed cubic and reversed quartic
families the actual mate gives a section regular at the cusp. The
relative invariant quartic chart gives more, a Picard-zero incidence
that keeps the carrier-dependent conductor equations and their
nonreduced parameter directions. The relative Koszul class on a
resolved conic pencil recovers the framed norm, and a plane CI alone
can have nonzero period even with the weighted section of a single
translate.
[Boundary norm](spectral_boundary_modulus.md)
· [Relative Koszul calculation](../../literature/cuspidal_periods_relative_classes.md#transferable-argument-2-relative-koszul-classes)
· [Reversed quartic](elliptic_line_carrier_restriction.md#restricting-an-actual-mate-to-the-spectral-cusp)
· [Picard-zero mate chart](../../investigations/dec01-cuspidal-family/relative-conductor-realization-audit.md#4-actual-quartic-carrier-why-the-relative-zero-is-the-mate-fiber)
· [Cartier limits in that chart](../../literature/cuspidal_periods_relative_classes.md#cartier-limits-in-the-invariant-mate-chart)

The cusp coefficient reappears as a pole residue and as the divided
difference under coalescence. In the framed two-moving-mark problem,
a non-diagonal equal-norm branch detects ramification of the actual
norm at infinity. Pointwise descent on ramified slices and aggregate
norm descent concern different data. The fixed-cut norm is invariant
under carrier row replacement, while an unframed pencil shift can
preserve the longitudinal cuts and change the framed norm. Even
contraction of the two endpoints can give a different period from
the weighted Chow divisor.
[Coalescing modulus](spectral_cusp_pole_and_addition.md)
· [Framed torsion](framed_norm_torsion_coalescence.md)
· [Moving and fixed cuts](spectral_cusp_pencil_descent.md)
· [Row invariance](ramified_slice_norm_and_endpoint_divisors.md)
· [Longitudinal cuts](separated_longitudinal_cusp_cut.md)
· [Endpoint contraction](spectral_cusp_endpoint_contraction.md)

#### Balance and actual-source hypotheses

**Endpoint and residual hypotheses for balance.** The embedded cuts
determine the framed jet. A suitable one-end scaling, joint endpoint
exchange, or framed local reflection forces vanishing on the stated
source locus. Thicker cuts determine higher moments, and the
intrinsic eigen-cut determinant sharpens this precision. Other
balanced sources require a mixed-Jacobian transfer and need no
first-order reflection. The single-factor shear shows why abstract
plane-cut data need the actual deformation.
[Embedded cuts](two_endpoint_cut_frames.md)
· [Joint exchange](matched_endpoint_exchange.md)
· [Middle-coordinate reflection](framed_cusp_middle_reflection.md)
· [Nilpotent lifts](nilpotent_endpoint_reflections.md)
· [Jacobian transfer](endpoint_jacobian_transfer.md)
· [Eigen-cut precision](intrinsic_eigen_cut_precision.md)
· [Single-factor shear](factorable_frame_shear.md)

In the simple/double range the marked jets factor through the signed
Rao socle. The critical sign-link uses two liaison identifications
and equality of the auxiliary residual degree with the projection-line
intersection length. Higher nilpotence introduces restricted products.
In the seven-support \((6,8)\) case the paired conormal bound gives
balance when neither end has four collinear doubled marks. On the
other configurations the auxiliary cut can be non-Cartier. The
even socle-to-head image, the actual mate's effect on a surviving
class, and realization there remain open.
[Marked residual complex](marked_residual_complex_comparison.md#central-specialization-is-not-recomputation-of-the-cycle-module)
· [Critical sign-link](marked_pairing_rao_socle.md#a-residual-cut-by-the-projection-line-forces-a-cyclic-pair)
· [Higher products](higher_nilpotent_marked_pairing.md#5-the-exact-failure-for-general-marked-nilpotents)
· [Tilted endpoint jets](tilted_endpoint_conormal_jets.md)
· [Seven-support bound](paired_conormal_endpoint_separation.md#five-reduced-residual-branches-in-type-68)
· [Auxiliary plane cuts](marked_pairing_rao_socle.md#the-auxiliary-plane-cut-dichotomy)

#### Embedded realization information

**What the source comparisons retain.** On the Weierstrass traits
the framed residual line jet determines the same moment, while the
actual linked curves have arc-dependent punctual modules. Canonical
colon specialization, the actual cofactor obstruction, and the
divisorial Fitting ideal of the weighted spectrum measure different
extensions. In particular a balanced source can have a nonzero local
cofactor defect. Complete fixed-Chow lower pencils force power mates
under their completeness and pencil hypotheses. The quintic support
cap excludes the simple/double locus at smaller degree five, and the
exact parity family gives its own fixed-Chow incidence bound. These
source results do not characterize the general degree-specific
realization image or embedded lifts across collisions. In the classified
\((4,5)\) fiber a quotient of the conormal of the **reduced union** gives
\(\mathcal O_{\mathbf P^1}(-11)\) on the heavier branch. Its kernel and
the return link recover both equations up to generator changes. In
characteristic zero the closure of this fixed-cycle CI orbit in the
Hilbert scheme is a reduced \(\mathbf P^1\) with two distinct non-CI
ends. The description of the whole Hilbert–Chow fiber remains pointwise.
[Reconstruction](../../results/quartic_quintic_ideal_fiber.md#the-extra-layer-of-the-link) · [Closure of the orbit](../../results/quartic_quintic_ideal_fiber.md#geometry-of-the-fiber)

Projection of the normalized pair gives a rank-twenty finite-flat cyclic
family in the Hilbert scheme of points of the plane. Its central fiber is
a binary complete intersection and its pulled-back symplectic form is
\(2\,dz\wedge dw\). This supplies a lift with nonzero form and two
supporting quartics. Existence for a cycle supported solely on the
fixed quartic remains open.
[The actual Hilbert lift](chow_hilbert_symplectic_form.md#3-the-additional-full-support-condition)

[Actual linked limits](elliptic_line_residual_specialization.md)
· [Canonical colon](spectral_subcycle_linkage.md#the-embedded-cusp-point-changes-the-special-residual)
· [Cofactor comparison](whole_cycle_cofactor_transfer.md)
· [Spectral Fitting ideal](../../literature/chow_realization_connections.md#the-actual-cusp-graph-and-its-divisorial-fitting-ideal)
· [Complete-pencil theorem](chow_source_parameter_geometry.md#what-a-complete-moving-pencil-forces-on-every-mate)
· [Quintic support cap](chow_source_parameter_geometry.md#a-quintic-generator-can-contain-at-most-four-supports)
· [Crossed-parity incidence](sign_source_controls.md#exact-translated-cycle-incidence-in-the-parity-family)

#### Remaining sole-support question and arithmetic specialization

**Sole support.** The quartic–quintic witness has two distinct
spectral marks. On the one-mark stratum, the ruling comparison
excludes the stated sources with one integral actual carrier smooth
or nodal along the support. Acquiring a normal carrier by replacement
does not give those singularity hypotheses or transfer the
polarization. Exclusion of the unrestricted Chow diagonal \(m[C_0]\)
remains open. Carrier/APic, inverse-root support, arithmetic and
ancestor questions remain governed by their own hypotheses.
The [unrestricted roadmap](../../investigations/proof-audit/unrestricted-roadmap.md)
uses the [residual attachment on an integral carrier](../../results/residual_attachment_and_socle.md)
and the [least equation through an embedded curve](../../results/least_surface_socle_bound.md).
They test the part of an actual intersection supported on the quartic.
Neither requires moment balance on an arrangement with several supports.
[Sole-support framing](problem_framing_and_proof_routes.md)
· [Moving-root limit of the ruling comparison](../carriers/quadric_rulings_and_nodal_carriers.md#where-the-gradient-estimate-loses-its-force)
· [Current research questions](../../investigations/proof-audit/knowledge-gain-priorities.md#current-choice-and-reassessment)

The same integral pair connects the Chow comparison to the arithmetic
question. Its two generic support curves coincide in characteristic
two, producing a flat special fiber with cycle \(5[C_0]\). The
characteristic-zero fiber keeps both supports. The odd special
multiplicity also distinguishes this example from the balanced
quartic–quartic collisions. In characteristic three the two supports
stay distinct. Two infinitesimal shears give the fixed-cycle CI fiber
tangent dimension at least three over its one-dimensional reduction.
[Characteristic-three calculation](../../results/quartic_quintic_ideal_fiber.md#the-tangent-space-to-the-chow-fiber)
[Integral equations and special fiber](../../results/quartic_quintic_nonzero_first_moment.md#arithmetic-specialization)

The comparison across the ten frameworks changes the interpretation of
degree product twenty. Both the cycle image and the proper ideals over it
are classified. This closes the fixed-cycle reconstruction question and
determines the mates on every generator in that family. The mixed-quintic
question still concerns a first mate in higher degree. For sole support,
the sextic one-mark theorem makes realization by the same two sextics
the more direct test. The formal normal, arithmetic, inverse-support and
ancestor results retain their separate hypotheses. The scope of this
pass was their current statements and consequential proof dependencies,
with independent checks of the corrected ancestor and symmetry arguments.
The comparison yields no transfer from the two-support classification
to the existence of a singleton.
[Current choice and competing questions](../../investigations/proof-audit/knowledge-gain-priorities.md#current-choice-and-reassessment)

### Disposition of the six perspectives

- **Correctness** reconstructed the actual overlap pair, its generic
  local lengths and Bézout exhaustion. The independent binary residue
  gives \(2M_1=2\) in the fixed coordinates. The owner's exact replay
  separates the two primary supports.
  [Actual pair and verification](../../results/quartic_quintic_nonzero_first_moment.md)
- **Journal editorial** located the positive classes by their actual
  hypotheses and reconciled three statements about closure. Embedded
  smoothing is a condition on the original ideal, full Chow closure
  forgets that ideal, and spectral closure forgets further markings.
  [Embedded smoothing and the fixed-Chow approach](actual_ci_chow_deformation_geometry.md#embedded-smoothing-from-reduced-translated-arrangements-is-closed)
- **Creative explorer** developed the mate restriction on the reversed
  quartic carrier and tested the two residual cuts in the low-degree
  overlap. The one-character residual conics rule out that stratum. On
  the overlap the residual quartic allows the different contact orders
  realized by one common mate.
  [Cusp restriction](elliptic_line_carrier_restriction.md)
  · [Overlap analysis](two_support_overlap_quadric_residual.md)
- **Constructive advocate** propagated the construction by Cartier
  powers to types \((4r,5s)\) with \(r,s\ge1\), which include \((8,5)\).
  A diagonal change of the \(y\)-coordinate scales all spectral marks,
  giving every nonzero moment already in type \((4,5)\).
  The residual \(K_-\) gives a direct restriction proof of the
  all-degree mate classification on the displayed quartic. The
  independent quartic-carrier exclusion retains its original scope.
  The exact line residual jet records the cusp coefficient
  in the fixed elliptic comparison. Relative linkage gives equal
  punctual lengths \(5,3\) in the complementary pieces, with dual
  modules on the nodal trait and different coordinate actions on the
  collinearity trait.
  [Consequences](../../results/quartic_quintic_nonzero_first_moment.md#consequences)
  · [Fixed-carrier mate classification](../../results/quartic_quintic_nonzero_first_moment.md#all-mate-degrees-on-this-quartic)
  · [Actual colon and local module calculation](elliptic_line_residual_specialization.md)
- **Relevant literature** compared the marked generalized Jacobian
  with the normalization norm and the actual Cartier relation. The
  first jet detects the same additive class on both carrier routes
  under their hypotheses. The primary comparison uses the ordinary
  cusp conductor. The secondary specialization comparison retains the
  separate canonical length-one colon defect at the other endpoint.
  [Marked cusp and boundary class](../../literature/cuspidal_periods_relative_classes.md#the-spectral-cusp-and-its-boundary-class)
  · [Canonical spectral colon](spectral_subcycle_linkage.md#the-embedded-cusp-point-changes-the-special-residual)
- **Mathematical critic** checked that the witness meets the exact
  translated-support identities but misses the eigen-equation,
  square-zero, three-support and nodal one-mark hypotheses. It disproves
  universal trace isotropy, cusp descent and spectral reduced-image
  closure, including nonvacuous powered cases. The one-mark and
  sole-support questions retain their independent force.
  [Proof boundary](universal_first_moment_proof_boundary.md#target-and-proved-coverage)
