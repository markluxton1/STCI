# Mathematical approaches and their interfaces

## Central problem and research selection

For the fixed rational quartic \(C_0\subset\mathbf P^3\) in characteristic zero, the unrestricted question concerns **actual homogeneous pairs** \(F\in I_{C_0}(a)\), \(G\in I_{C_0}(b)\) forming a proper intersection. Its effective cycle is \([V(F,G)]=m_{C_0}[C_0]+R\), where \(ab=4m_{C_0}+\deg R\). Thus maximal generic multiplicity \(m_{C_0}=ab/4\) is equivalent to sole support. This is classical degree exhaustion and a reformulation of STCI, **not** a new obstruction or a reason to assume a degree-independent bound exists.

The [quartic–quintic counterexample](results/quartic_quintic_nonzero_first_moment.md) resolves the universal first-moment question. Its two opposite marks carry unequal multiplicities, giving \(M_1=1\). The [Chow realization framework](frameworks/chow-realization/index.md#current-research-direction) compares the embedded source with the cycle and its projection. The [geometric synthesis](arguments/torus/geometry_of_translated_intersections.md) records which restrictions on an actual mate still force balance.

The [least-surface socle criterion](results/least_surface_socle_bound.md)
is an intrinsic recognition theorem for a supplied pure embedded thickening;
the [unrestricted pencil criterion](results/unrestricted_pencil_test.md) is
a separate exact existential equivalence allowing carrier replacement.
Neither constructs the required input. The [earlier roadmap](investigations/proof-audit/unrestricted-roadmap.md) records the prior strategic choice. The
[moving predecessor](results/moving_predecessor_and_attachment.md)
connects it to the actual equations and multiplication. The
[attachment discrepancy](results/residual_attachment_and_socle.md),
[canonical-degree jump](results/canonical_degree_and_attachment.md)
and [factorization test](results/factoring_on_the_full_attachment.md)
are specific residual comparisons. The
[auxiliary-pencil optimum](results/optimizing_the_socle.md) measures
the same normalized Hodge condition as the established carrier matrix,
not a separate obstruction.


Use the [research index](INDEX.md) for exact proof routes and the
[unresolved interfaces](investigations/proof-audit/open-items.md#unresolved-mathematical-interfaces) for open questions.
This map routes to mathematical owners without ranking their research potential; the earlier queue has not been reassessed.
The [quartic inverse theorem](arguments/torus/invariant_quartic_spectral_image.md) describes the actual cycle image with at least three marks in type \((4,b)\), \(b\ge6\). On the [explicit quintic](arguments/torus/quintic_mate_plane_cubic.md), restriction to a smooth cubic determines the mate weights in every degree. The [shared-endpoint contact proof](arguments/torus/quintic_endpoint_contact.md) gives the same weights on every quintic generator \(G+LF\) in characteristic different from two. Start with the [source-to-cycle synthesis](arguments/torus/actual_pair_to_chow_transfers.md) to see which constructions combine, which forget different data, and which section comparison remains open.

| Framework | Mechanism and connection to other approaches |
| --- | --- |
| [Carrier normalization](frameworks/carrier-normalization/index.md) | Actual projections, full inverse support and descent through the conductor. Connect local normal geometry to the global divisor problem only after fixing the carrier, polarization and all inverse branches. |
| [Formal normal geometry](frameworks/formal-normal-geometry/index.md) | A [cubic pencil on a line](results/minimal_punctual_equation_defect.md) attains the least transverse length for a punctual equation defect in a finite-free sole-support pair with zero generic defect, namely nine. [Tangent-line contact](results/triple_point_tangent_pencil_defect.md) detects that defect at common triple points with a tangent cubic smooth in the marked direction. Its occurrence for sextics supported on the fixed quartic remains open. |
| [Global equation realization](frameworks/global-equation-realization/index.md) | Actual source spaces, lifting quotients, Sylvester bundles and the complement. Projection and liaison supply constructive sources; missing ambient sections can destroy ACMness after projection. |
| [Residual construction](frameworks/residual-construction/index.md) | Generic length, projective residual cycles, attachment and marked absorption. Local transfer must persist in an actual proper pair before degree exhaustion can be applied. |
| [Spectral roots](frameworks/spectral-roots/index.md) | Genus-one Picard torsion produces graded equations. Actual embedded sextic and octic lifts have different source conditions; a positive octic lift can still leave a residual curve. |
| [Chow realization](frameworks/chow-realization/index.md) | Full coefficient chains and a norm characterize the exact translated cycle of a proper pair under the boundary condition. A quartic–quintic CI has nonzero first moment. General repeated-cycle realization and sole support remain open. |
| [Full torus boundaries](frameworks/torus-supported-boundaries/index.md) | Opposite limits of the full ideal preserve Hilbert data and can gain generators. A supported deformation needs a test of the actual moving ideal. |
| [Embedded torus quotients](frameworks/embedded-torus-quotients/index.md) | Embedded finite algebras and endpoint images recover more than the abstract quotient. Pure limit components and embedded lengths are known separately; comparing the full opposite endpoints in one family is further work. |
| [Arithmetic supported lifts](frameworks/arithmetic-supported-lifts/index.md) | Positive-characteristic equations, normal specialization and obstruction to prescribed lifts. Endpoint root defects have no proved identification with spectral Picard torsion or carrier Weil classes. |
| [Local cohomology](frameworks/local-cohomology/index.md) | Simultaneous ancestors in actual homogeneous multiplication spaces. The quartic two-target reduction gives a bounded problem; higher multiplier degrees belong to the full-module question. |

For scoped retrieval of this account, choose the relevant topic: [Chow cycle and embedded fibers](#chow-cycle-and-embedded-fibers); [Actual translated realization and source comparisons](#actual-translated-realization-and-source-comparisons); [Marked linkage and repeated sources](#marked-linkage-and-repeated-sources); [Source jets and sole-support recognition](#source-jets-and-sole-support-recognition); [Mixed residues and actual-source deformation](#mixed-residues-and-actual-source-deformation); [Fixed-depth determinant incidence and residual controls](#fixed-depth-determinant-incidence-and-residual-controls).

## Eleven perspectives on the same equations

These perspectives reflect the independently stabilized mathematical account
at [the December 31 input revision](https://github.com/markluxton1/STCI/tree/a03393a3130be1f71086e5944cc26db929f4ac7a).
They are not eleven strategies to rank or eleven disjoint databases.
Several give exact recognition with distinct inputs; others measure what a
forgetful map or specialization loses. **The same actual equations must
realize every comparison used simultaneously.** The Frameworks and Arguments
own the detailed mathematics; the table identifies the interface.

| Perspective | What it explains and what it does not |
| --- | --- |
| T1. [Embedding and actual support](arguments/curve/fixed_quartic_geometry.md#from-the-embedding-to-an-actual-pair) | Fixed quadric, balanced normal bundle, Rao defect and marked geometry; [purity and degree exhaustion](results/pure_curve_degree_exhaustion.md) characterize support for an actual proper pair, not for a projected cycle. |
| T2. [Fixed-carrier geometry and descent](frameworks/carrier-normalization/index.md) | Downstairs divisor class and full conductor descent differ from upstairs numerical equality. [R0204](results/unrestricted_pencil_test.md) and [R0212](results/optimizing_the_socle.md) are unrestricted existential equivalences permitting replacement, not tests for the existence of a suitable carrier. |
| T3. [Singularities, contact and exceptional carriers](investigations/contact-and-singular-carriers/synthesis.md) | [Shared singularity](results/shared_singularity.md) rules out everywhere-primitive CIs. Integral full cuts with both orders at least two, and full ordinary initial CIs of coprime binary forms of degrees \(2\le e<s\) with actual first-kernel line subbundles, have separate [provisional strict-rank arguments](arguments/carriers/singularities_and_exceptional_cuts.md#two-hypotheses-for-the-strict-rank-argument); neither covers arbitrary exceptional cuts. Retain the different [degree exclusions](frameworks/carrier-normalization/degree_exclusions.md) and independent sextic branches. |
| T4. [Embedded formal neighborhoods, orders and roots](frameworks/formal-normal-geometry/index.md) | Ordinary, saturated, weighted and full initial filtrations retain different information. Fully compatible global polarized formal sections can algebraize; a finite transverse germ need not. [Root and tower constraints](frameworks/spectral-roots/index.md) distinguish a fixed lift, varying earlier lifts, and terminal contact. |
| T5. [Socle and homogeneous generation](results/least_surface_socle_bound.md) | Largest socle splitting at least \(14-4a-16m/a\) for a pure embedded length-\(m\ge2\) thickening with least degree \(a\); equality iff CI. [One-generator test](results/one_equation_realization.md) uses a specified full generator bundle. Neither produces a candidate. |
| T6. [Residual attachment, linkage and motion](frameworks/residual-construction/index.md) | Reduced and full attachment, canonical degree, fixed predecessors and rank-changing socles. [R0217](results/moving_predecessor_and_attachment.md#starting-with-a-family-of-primary-parts) gives actual lifted pairs on a supplied family with the stated conditions; it does not establish adjacency of all singleton candidates. |
| T7. [Actual homogeneous equations](frameworks/global-equation-realization/index.md), [arithmetic](frameworks/arithmetic-supported-lifts/index.md), [local cohomology](frameworks/local-cohomology/index.md) | Source incidence and ordered coregularity are exact under their actual-input conditions. Positive-characteristic examples are actual STCIs; prescribed nonlifting is not an unrestricted characteristic-zero exclusion. |
| T8. [Chow and spectral geometry](frameworks/chow-realization/index.md) | Full Chow and the full paired polynomial recover a translated cycle on that family by factorization; embedded-to-cycle passage and binary projection (spectra/moments) lose information; the actual (4,5) family gives [nonzero first moment](results/quartic_quintic_nonzero_first_moment.md). |
| T9. [Torus-equivariant limits](frameworks/torus-supported-boundaries/index.md) and [embedded quotients](frameworks/embedded-torus-quotients/index.md) | Full opposite Hilbert limits and quotient images are not merely longitudinal endpoint charts. Degeneration may lose two-generator presentation. Even both full limits need not determine middle contact. |
| T10. [Marked configuration and forgetting](arguments/torus/marked_embedded_deletions.md) | A common frame and bounded embedded Hilbert polynomials matter; FM screens and valuations need not distinguish embedded signed collisions. Two distinct pure one-copy deletions of the same pure top determine it by their union, not existence of a common flat extension. |
| T11. [Paired endpoint and ruled-pencil geometry](arguments/torus/joint_endpoint_projection.md), [residual realization](frameworks/residual-construction/index.md) | Joint base schemes, attached off-diagonal branches, endpoint lattices and actual homogeneous images are complementary. Contractions, gluing and lower normal layers can change projected measurements. |

## Transfers and losses between perspectives

E = equivalence with specified inputs, D = implication, G = generalization,
C = complementary information, P = provisional interface. The distinction
matters: an exact recognition equivalence may leave the whole existence
question open.

| Interface | Type and precise scope | What is not transferred |
| --- | --- | --- |
| T1 → T8 | E in proper actual-pair space by [purity](results/pure_curve_degree_exhaustion.md); \(ab=4m\) iff sole support | No inverse realizing a prescribed cycle |
| T2 ↔ T7 | E for the appropriate [fixed-carrier descent and Cartier model](arguments/carriers/fixed_carrier_descent_and_cartier_models.md) with full conductor, polarization and APic hypotheses | Normalization or numerical class alone misses nilpotent and branch descent |
| T2 ↔ T1 | E after [carrier replacement](results/unrestricted_pencil_test.md): integral \(X\) smooth off \(C\), resolved-normalization \(H^1=0\), \(a\ge4p\), \(K\cap\ker L\ne\varnothing\); [optimum](results/optimizing_the_socle.md) zero on some such carrier | No criterion of convergence of infima on different carriers, no fixed-presentation classification |
| T3 → T2, T4 | C/D on actual carriers: local indices, class corrections, Milnor rank, conductor, and [provisional strict-rank strata](arguments/carriers/singularities_and_exceptional_cuts.md#two-hypotheses-for-the-strict-rank-argument) with integral full cut OR coprime generic ordinary initial CI and actual kernel subbundle | Auxiliary signature, derivative and isolation assumptions cannot be combined indiscriminately |
| T4 → T7 | D for actual twist and globally compatible formal sections, or precise finite-degree symbol range. [Finite tower](arguments/equations/exceptional_tower_degree.md#realizing-a-given-finite-tower) with given compatible Cartier divisors and both forms freshly chosen | No continuation to terminal depth, coherent choice in families, or existence of tower |
| T4 ↔ T5 | E at [socle equality](results/least_surface_socle_bound.md), C otherwise; embedded pure scheme and full least-degree and splitting inputs | Formal generators alone do not algebraize; attainable embedded structures still unknown |
| T5 ↔ T6 | E conditionally, C generally; [predecessor criterion](results/moving_predecessor_and_attachment.md#starting-with-a-family-of-primary-parts) on supplied flat pure family with genuine generic pair and smooth geometrically rational residual quartic | No adjacency theorem; rank jump changes attachment invariants |
| T6 → T4 | G for a fixed \(J\supset (F,G)\) and regular sequence [rectangular powers: determinant–colon identity](arguments/linkage/rectangular_powers.md) | Moving entire primary components and geometric linkage purity remain separate |
| T6 ↔ T9,T10 | C via [flat ideal limit, all special equations, and pure-quotient equations](arguments/normal-geometry/source_specialization_and_linkage.md#three-spaces-of-equations); \(H^1[\pi]\), finite point torsion and deletion Tor | Flatness alone does not identify the three spaces or give all compatible deletions |
| T7 ↔ T1 | E for actual ordered [coregularity](frameworks/local-cohomology/index.md); C for [positive characteristic and lifting](frameworks/arithmetic-supported-lifts/index.md) | Independent surjectivity, finite ancestor tests, and prescribed nonlifting do not imply unrestricted exclusion |
| T8 → T8 projected invariants | D with loss: [source-to-cycle](arguments/torus/actual_pair_to_chow_transfers.md) then the full paired polynomial (recovering the cycle in the translated family), binary projection/spectrum and moments | Binary projections and collisions can lose pairing; cycle data lose embedded multiplication |
| T8 ↔ T2,T3,T9 | C: actual [quartic–quintic two-support example](results/quartic_quintic_ideal_fiber.md), linkage and characteristic comparisons | No conflict with singleton exclusion and no characteristic-zero singleton by taking a limit |
| T9 → T7 | D for invariant **ideal**, minimal weight generators, coprime pair and exhaustion | Invariant cycle or arbitrary full limit need not be an invariant CI |
| T9 ↔ T11 | C: two limits in deformation space versus two spatial endpoint lattices of one arrangement | Generic contact may be lost even with both full limits |
| T10 ↔ T4,T8 | C for bounded embedded flags in common frame, actual quotients and deletion compatibility | FM screens, tropical valuation and Chow forget gluing; no automatic purity or flatness |
| T11 ↔ T6,T7 | P/C for [joint actual pencils, off-diagonal attached branches](arguments/torus/joint_endpoint_projection.md) and common coefficient image | Isolated degrees and local divided syzygies are not simultaneous homogeneous lifts |
| T11 ↔ T5 | P/C for specific trace/joint endpoint formulas in embedded marked structures | Finite moments and withdrawn exact shear tables do not determine socle splitting or equation spaces |

The [unresolved interfaces](investigations/proof-audit/open-items.md#unresolved-mathematical-interfaces)
describe the corresponding missing mathematics without ranking them.

## Current mathematical interfaces

The diagonal, the formal neighborhoods on the two surfaces, and the
ambient equation spaces meet in the calculation of
[transverse contact along the quartic](arguments/normal-geometry/diagonal_and_transverse_contact.md).
A sole-support complete intersection would recover the four coordinate
sections intrinsically. Every abstract primitive extension by one
layer would lose at least one of them, and every embedded locally
Gorenstein extension of that length is excluded.
[Statement and hypotheses](results/smooth_surface_model_obstruction.md).

In the preceding step all four sections lift. The once-link recovers
the original equations in their generating degrees. Its common
singular scheme records where the predecessor has type two. A fixed
primary part from a pair one unit short cannot be the predecessor in
any bidegree. A family making this jump has to move that primary part
and specialize a smooth geometrically rational quartic to \(C\).
[Incoming section and source theorems](results/penultimate_coordinate_sections.md).
The [earlier coordinate loss](results/first_loss_complementary_equations.md)
has an exact cubic/Tor criterion, general stage bound and a five-dimensional
complementary leading system on the actual equations; the
[genus-one section probe](arguments/normal-geometry/genus_one_missing_section.md)
separates ruling torsion from finite excess.

### Carriers, divisor classes, and normal replacement

The [fixed order-one quadric section](results/fixed_quadric_symbolic_growth.md) relates saturated defects to the Hodge target on specified normal carriers, and [weighted residual Jacobian exclusion](results/fixed_quadric_residual_jacobian.md) narrows their source locus to special residuals for degree a>=5.

The [carrier-degree account](frameworks/carrier-normalization/degree_exclusions.md)
separates all-mate exclusions on fixed carriers from pair-specific reductions.
The arbitrary-mate quartic-carrier theorem remains the independent base case;
neither the quintic nor sextic landscape is completely excluded.

For an integral carrier regular at the generic points of the supported curves,
the [normalized Hodge matrix and actual downstairs almost-Cartier relations](arguments/carriers/fixed_carrier_descent_and_cartier_models.md#the-normalized-hodge-matrix-and-downstairs-almost-cartier-indices)
give distinct numerical and integral conditions. In the singleton case,
finite downstairs index plus normalized Hodge equality is the exact mate test.
Upstairs normalization index alone omits conductor descent. On a fixed normal
carrier the minimal multiplicity equals the Cartier index; Picard saturation
is a classical input, not a new characteristic-zero theorem.

The [actual normal-replacement argument](arguments/carriers/normal_carrier_divisor_geometry.md#47-all-degree-actual-normal-carrier-replacement)
applies to the generically curvilinear branch of an actual pair, preserving
its CI ideal. It does not replace an entirely-thick pair by a normal one.
Moving high-index points of a general replacement must be distinguished from
the fixed nonprimitive defect divisor. The same owner gives the reduced-gcd
ADE/rank test and its precise scope; large indices alone are not obstructions.
The [branch valuation and principalization comparison](arguments/carriers/numerical_surface_pullback.md)
retains individual inverse branches, exceptional energy and actual first-blowup
coefficients in the entirely-thick branch.

The [branch-energy generality](arguments/carriers/branch_energy_generality.md)
needs only \(4d+2g-2<2d\sqrt d\), covering smooth rational curves of
degree at least three; it excludes the specified no-vertical singleton or
proportional-branch carrier locus, not all carriers. Actual Cartier relations
also localize denominator corrections beyond branch coefficients to shared
points. In the generically curvilinear quartic branch, RG2's stronger
prime-divisor gcd test forces, for example, a hypothetical \((14,14)\)
pair to have nonreduced common first-normal divisor. It leaves that stratum
and the entirely-thick branch open.

### Residual attachment and marked finite transfer

The [embedded triple interpolation](results/triple_quartic_interpolation.md)
classifies all containing quartics in the quadric-parameter chart and
the precisely specified fivefold numerical strata. The [early weighted
connecting map](results/fivefold_weighted_trace.md) supplies an independent
embedded-double obstruction and an arbitrary-degree necessary top-layer
test. Neither replaces the established quartic-carrier exclusion.

The [two-blowup dictionary](arguments/residuals/blowup_residual_geometry.md)
identifies actual homogeneous sources with sections having prescribed conic
vanishing and compares their residual cycles. Its marked \(V_5\) equation
correspondence, nef bounds and equality strata require the actual lifting and
contact conditions in that proof. They are not arbitrary-carrier exclusions.

The [layerwise attachment theorem](arguments/residuals/layerwise_attachment_and_triples.md#layerwise-attachment-duality-on-a-non-gorenstein-primary-component)
and [actual attachment/local-cohomology comparison](arguments/local-cohomology/actual_pair_coregularity.md#actual-attachment-equation-modules-are-the-dual-annihilator-layers)
connect saturated defects, genuine residual attachment and actual equation
quotients. For a proper pair through \(C\), the first quotient \(Q_1\)
vanishes exactly for sole support. Universal nonvanishing would therefore
already be the desired non-STCI theorem; local duality supplies a detector,
not independent positivity. The BF triple calculation is a useful calibration,
while the lci quadruple prevents extrapolating its torsion identity to every
multiplicity. A characteristic-zero candidate has multiplicity at least nine,
so triples are not a direct candidate stratum.

The marked finite-transfer and border-product calculations retain the actual
image algebra beyond its index. Their primitive marked-edge hypotheses are
essential. They do not identify a graph modification index with a torus-endpoint
Sylvester index or resolve the nonprimitive source incidence.

### Chow cycles, actual equations, and finite source depth

#### Chow cycle and embedded fibers

The characteristic-zero [product Chow isomorphism](arguments/torus/marked_chow_configuration_boundary.md#the-product-chow-image-is-the-symmetric-power)
identifies the product image with the symmetric power of the single-orbit
Chow surface, including repeated and toric boundary factors. The
[spectral degree tests](arguments/torus/spectral_closure_degree_tests.md)
place every reduced or invariant translated CI in the first-coefficient hyperplane. The [actual \((4,5)\) spectrum](results/quartic_quintic_nonzero_first_moment.md) lies outside it. For balanced actual cycles the embedded, full Chow and spectral closure questions can still have different answers. In particular, the sheared \((8,8)\) example and the powered exceptional \((4,4n)\) examples give explicit comparisons.
The [subcycle linkage comparison](arguments/torus/spectral_subcycle_linkage.md) connects those fibers with residual duality. A split lifts within a specified actual CI; strict graphs preserve the colons and the conductor controls transfer of the frame. Flat specialization of the canonical spectral colons can lose a punctual class. For the [Weierstrass line section](arguments/torus/elliptic_line_residual_specialization.md), the actual linked pieces acquire identical defect lengths on each trait, while the two punctual modules can have different coordinate actions.

The [full finite-fiber criterion](arguments/torus/full_finite_fiber_descent.md) extracts the largest embedded inverse image for a specified finite map, by Fitting ideals and relative residue. [Noncyclic projection controls](arguments/torus/last_power_projection_control.md) show that even balanced actual CIs with a full graph fiber can have no balanced divisor in the quadric-line scheme image.

The [middle-cubic directional bound](arguments/torus/middle_cubic_bound_and_full_fibers.md) forces balance at equality and gives full embedded fiber criteria with a nonzero-moment wrong-map control. [Grouped residue classes](arguments/torus/grouped_residue_balanced_factors.md) and additive compounds detect balanced subcycles of specified sizes within an actual CI, not a universal existence theorem.

The [bounded mark recovery and generic local ranks](results/bounded_support_and_generic_colength.md) give separate exact tests for reduced support and actual weighted cycle of a proper pair.

For the December 22–23 continuation of the quotient and endpoint-parameter arguments, see [common ambient translations of marked configurations](arguments/torus/marked_ambient_quotient_fans.md) (relative lattices, two-label coarse fans) and [longitudinal parameter and one-sided covers](arguments/torus/longitudinal_parameter_and_one_sided_covers.md) (embedded parameter fields and conditional singleton ramification tests). The [recurrence and sheet-descent test](arguments/torus/longitudinal_recurrence_and_sheet_descent.md) addresses the minimal extra-ramification cover, and [low-degree plane recovery](arguments/torus/singleton_degree_reduction_and_plane_units.md) separates the determined smaller plane equation from the possible mate units. None identifies the actual realization locus from the cycle or proves a general degree-ratio reduction.

The [single-orbit toric Hilbert resolution](arguments/torus/single_orbit_hilbert_surface.md) identifies the ten-ray fan with compatible quotient ideals and gives arbitrary-degree split equation bundles over the quadric pencil. Its middle cubic distinguishes explicit flat ideals over either of two Chow points. The [four-label chain tower](arguments/torus/free_mark_chain_tower.md) compactifies freely marked configurations modulo only common intrinsic scaling and admits block deletion, without claiming a universal embedded CI family.

The [intermediate quadric carrier](arguments/torus/quadric_residual_cartier_geometry.md)
gives a finite correspondence from every actual source to a model that
retains the first cusp gap. Its pure weighted representative is effective
Cartier exactly at zero moment. The [actual graph trace](arguments/torus/marked_cusp_trace_modules.md#the-marked-trace-at-one-endpoint)
uses the full source multiplication, including nonfree graph orders.
The [relative spectral image](arguments/torus/spectral_carrier_genus_and_limits.md#the-relative-image-and-its-exact-base-change-defect) computes the exact cusp correction under base change. Even when the generic spectrum is cyclic, [comparison of orders](arguments/torus/strict_cusp_graph_gap.md#comparing-the-actual-and-canonical-orders-when-the-spectrum-is-cyclic) shows that the actual indices can differ at fixed cycle and fixed strict cusp gap length. On the quartic–quintic graph the trace of multiplication by \(y\) is \(sM_1=s\), outside \(k[[s^2,s^3]]\).

The [full-Chow scheme fibers](arguments/torus/full_chow_scheme_fibers.md)
are classified pointwise by embedded generic ideals and finite point defects;
pure doubles of the smooth quartic have explicit conormal-quotient spaces.
The [spectral cycle fibers](arguments/torus/spectral_chow_fibers.md) have
rational reductions of dimension equal to total multiplicity, but acquire
coinvariant nilpotents at repeated spectral roots. This separates
ramification of the configuration map from nonreduced embedded curves.
The [central-length and binary-socle criterion](arguments/torus/chow_fiber_ci_recognition.md)
connects these lifts to actual equations, separating failure of ACMness
from failure of two-generation. The [complete low-degree CI fibers](arguments/torus/low_degree_ci_chow_fibers.md)
include a distinct ramification phenomenon: the invariant quartic source
has a double-cover branch even over simple-root spectra, and simultaneous
coordinate reversal exchanges its generic sheets. For degree product twenty
the [quartic–quintic family](results/quartic_quintic_ideal_fiber.md#geometry-of-the-fiber)
over the reduced realized Chow orbit is \(\mathbf G_m^3\) in characteristic
zero. Forgetting the ideal removes one parameter. Forgetting the common
scale of the paired factors removes another and leaves the heavier spectral mark.

The [fixed-mark apolar realization locus](arguments/torus/marked_apolar_realization.md)
connects the central binary duality test to actual embedded ideals before
choosing a lift: generic local rank caps and a full central catalecticant
force degree exhaustion and two global generators. The residue vector
then determines a log hyperplane. Its high-multiplicity nonlinear rank
conditions are not visible from the Chow form alone.

The [literature discovery synthesis](literature/chow_realization_connections.md) connects character-layer compactifications, multigraded reconstruction, actual CI parameter spaces and limiting sectional discriminants. The [equal-degree Chow morphism](arguments/torus/chow_source_parameter_geometry.md#source-parameter-space-and-equal-degree-chow-fibers) is affine on the proper-pencil locus. A nonconstant complete fixed-Chow curve must leave that locus. For a nonconstant complete fixed-Chow curve in unequal degrees, the mates vanish on the base of the lower equations. When those equations span a pencil, this forces \(b=ka\) and every ideal is \((F,H^k)\) for an independent pencil member \(H\). A nonconstant complete all-double family in type \((a,2a-2)\), \(a\ge5\), forces \((F,T^2)\) at each integral lower member, with \((F,T)\) cutting out the reduced support. [Moving pencils and square extraction](arguments/torus/chow_source_parameter_geometry.md#what-a-complete-moving-pencil-forces-on-every-mate)

#### Actual translated realization and source comparisons

The [Chow realization framework](frameworks/chow-realization/index.md)
starts with the full translated-cycle incidence. It routes to exact reduced
and quartic realization, the full coefficient chains and norm, and the
separate first-moment and endpoint tests for repeated cycles. The
[quartic exception](arguments/torus/quartic_hilbert_chow_limits.md)
distinguishes the full Hilbert boundary from the cycle. The
[arrangement strata](results/arrangement_strata_and_orders.md)
and [relative blowup models](arguments/torus/relative_arrangement_blowup_family.md)
describe where marked incidence and individual section orders persist.

For a proposed list of orbit marks, [the two endpoint schemes](arguments/torus/orbit_endpoint_interpolation.md)
recover the actual multiplicities by interpolation. Under entire support
their multiplication pencil even recovers the homogeneous ideal. The
[extreme factors and the homogeneous source](arguments/torus/orbit_resultant_bounds.md)
can force more multiplicity outside the list without first identifying
the remaining marks. Concentration on one orbit is still open.

The [simultaneous endpoint contact budgets and survival tests](results/endpoint_contact_budgets_and_root_survival.md) refine the weight/degree comparison by a conditional moving-tangent bound, and recover generic lengths by subtracting two local cuts of the raw orbit family. Identical raw extreme rows can give different entire translated cycles.

The [smooth endpoint and fixed-quartic coefficient tests](results/smooth_endpoint_coefficient_roots.md) force survival of whole translates already on one equation under a joint degree bound and identify restricted test-quartic lengths by coefficient gcds; they do not assert extra marks exist.

The [linked horizontal quadric trace](results/horizontal_quadric_trace_lattices.md)
recovers the two endpoint ideal lattices inside one constant
quadric trace, their finite residual extension, and the actual
homogeneous weight-space normal jet ranks. The extra-boundary
diagnostic illustrates the remaining full-degree exhaustion gap.

The [horizontal-end rescaling identity](results/horizontal_end_rescaling.md) measures the difference between raw residual contact and projective quadric intersection at each end. Two horizontal ends of an actual singleton must have strict contact excess. A residual-support control fixes the two saturated endpoint fibers while moving interior residual contacts; the full attachments are not claimed fixed.

The [whole-arrangement weighted conductor cutoff](results/weighted_endpoint_conductor_cutoffs.md) bounds individual mark lengths and splitting degrees from both saturated endpoints. A regular weighted initial pair gives an exact local conductor power, and regular pairs at both ends give branchwise splitting symmetry; the fixed-curve total-contact test is not generic in a moving curve/mark family. The [endpoint spectral partition constraints](results/endpoint_spectral_partitions.md) retain a common extreme factor through a degree threshold and force a jump of the quadric section. Equal generic blocks impose local residual-length divisibility on the actual projective CI, not on arbitrary separated endpoint fibers.

The [constant-direction vertical cost](results/normal_direction_vertical_cost.md) constrains actual exceptional fibers using the saturated primary flag; the [moving orbit resultant](results/moving_orbit_resultant_recovery.md) recovers the paired cycle by separating endpoint factors and the pole correction. Equal scalar determinants and first rows at one mark do not determine the whole cycle. Neither result gives a singleton exclusion.

The [paired-secant endpoint comparison](results/paired_secant_resultant_comparison.md) removes all actual vertical weights in the comparison with the quadric residual resultant for singleton support and nonzero residual resultants, with a local correction at the two normalized cubic endpoints. The [two-contact graph reconstruction](results/paired_contact_graph_reconstruction.md) keeps nodal scalar and branch-label ambiguity visible; it enumerates possible graphs, not complete intersections.

The [coefficient-ideal upper bound](results/positive_summand_upper_bound.md) complements the lower movement theorem using actual plane multiplicities and both endpoint attachments. The [tangent reconstruction](results/tangent_attachment_reconstruction.md) identifies a unique negative section of the first-order relation bundle in the generically curvilinear case; fifteen coefficients of the longer directional jet suffice for a nonconstant tangent. These constrain actual singleton pairs conditionally, not their existence.

The [paired first-point-blowup conductor](arguments/torus/paired_endpoint_conductor_duality.md)
separates the first endpoint defects from the full transverse modification.
Its complementary restriction and [joining-line test](arguments/torus/paired_endpoint_conductor_line.md)
show how joint section deficiencies, not merely the two local lengths,
can constrain one homogeneous generator after a change of generators.
The constraint requires an actual CI and does not itself force a
nonzero deficiency for a singleton.


The provisional [cycle-first geometric account](arguments/torus/transverse_coefficient_realization_synthesis.md) compares the paired cycle with moving transverse neighborhoods, conormal maps and the same global equations in complementary product models. The [plane-family criterion](arguments/torus/plane_pencil_equation_bundles.md) distinguishes completion to a full fixed-type plane CI from triviality of the minimal generator bundles. The [marked configuration boundary](arguments/torus/marked_chow_configuration_boundary.md) and [opposite endpoint incidence](arguments/torus/marked_chow_endpoint_incidence.md) distinguish stable extension across collisions from actual embedded CI limits. The explicit nonzero source satisfies the necessary boundary and scalar identities.

The [sharp arrangement generator theorem](results/sharp_arrangement_generator_bounds.md) identifies exact first and last degrees for general reduced and specified logarithmic-jet arrangements. The [monogenic graph extension](results/monogenic_transverse_graph_extension.md) requires the actual spectral generator and retains a fixed fourth-layer control with residual line. The [five-mark carrier test](results/five_mark_carrier_and_saturated_ideal.md) gives reduced common-factor and saturated-ideal recovery without claiming arbitrary prescribed thickening or a proper projective CI.

The [actual paired marking pencils](arguments/torus/marked_pencil_test_curves.md)
construct stable test curves over fixed arrangements, and the
[relative log canonical pullback](arguments/torus/stable_marked_test_curve_pullback.md)
supplies auxiliary hübsch bases without imposing a compactification
of the realization locus. The [Jacobian character test and residual comparison](arguments/torus/marked_character_and_residual_tests.md)
read the geometric zero sections through actual trace adjoints.
The [embedded Jacobian endpoint cuts](results/embedded_jacobian_endpoint_cuts.md)
retain the actual fixed socle line, active-branch torsion filtration
and conditional recovery of the homogeneous CI from its embedded cut.
The [complete Laurent determinant gluing](results/laurent_determinant_gluing.md)
gives the full two-chart pole tests and exact residual separator on
a simple label, not merely a scalar zero count or a general
singleton exclusion.

The [homogeneous logarithmic adjoints](results/homogeneous_logarithmic_adjoints.md)
give conditional contact and gradient tests, actual opposite-pair
determinants, the occupied-direction lift and the joint polynomial
identity on the quadric pencil. The [stable logarithmic zero scheme](results/logarithmic_zero_scheme_duality.md)
carries a perfect residue pairing and a distinct trace discriminant
in the square of the universal log canonical line; the simple-zero
critical-value coframe applies on the universal moduli. The latter
geometry is automatic for positive weights and is not a CI
realization criterion.

The [simultaneous collision restrictions](arguments/torus/framed_collision_restrictions.md)
test a common mate on detected carrier factors rather than isolated
marked groups. The [actual collision smoothing](arguments/torus/actual_collision_smoothing.md)
shows that these special factor loci are not necessary for reduced CI
realization; the surviving chord equation is framed, and simple cut
lengths do not determine repeated scheme structure.

The [five-contact last-layer test](results/five_contact_last_layer.md)
has the additional fixed generic curvilinear direction of the
quartic–quintic example. It gives a nonzero-shear hidden quintic
from the actual embedded truncation, not from the cycle alone.
The [relative-linkage scheme-fiber proof](arguments/torus/quartic_quintic_relative_chow_tangent.md)
and [cubic-socle geometric-point proof](arguments/torus/cubic_socle_contact_recovery.md)
give characteristic-zero alternatives to the existing full Chow
minor and return-link classification.

The [conjugate-pair section hull](results/sign_symmetrized_source_defect.md),
[actual-family specialization maps](arguments/normal-geometry/source_specialization_and_linkage.md)
and [integral first-jet product](results/integral_first_jet_lifting.md)
compare different constraints on actual equation sources. The
[cross-framework synthesis](arguments/torus/universal_first_moment_corpus_review.md)
tracks their implications for moment vanishing. The
[exact crossed-parity incidence](arguments/torus/sign_source_controls.md#exact-translated-cycle-incidence-in-the-parity-family)
is finite on the reduced parameter torus for a cycle without a
nonempty balanced subcycle. A moving probe for such sources needs
equation changes beyond parity rescaling.

The [crossed endpoint calculation](arguments/torus/crossed_endpoint_residue_geometry.md)
turns that residual support into a signed branch budget on each
plane, but the moving-root control separates it from the ruling
correction. The [inversion and shear calculation](arguments/torus/inversion_twisted_crosses.md)
records how a crossed cycle and its trace vary for a fixed original
CI ideal. Use the [geometric synthesis](arguments/torus/geometry_of_translated_intersections.md#crossed-residue-is-not-a-carrier-correction)
to compare the two constructions without treating either as a
cycle-level vanishing criterion.

#### Marked linkage and repeated sources

The [paired determinant and Rao comparison R-0158](results/paired_log_adjoint_compatibility.md)
uses one common homogeneous quotient to distinguish ambient-lift and
log-adjoint-lift conditions at all finite endpoint orders. Its extra
shared mark measurements are reduced-support Rao weight pieces; the
residual supplies their complementary-degree dual. The [singleton
two-cut discrepancy R-0160](results/singleton_determinant_cut_defect.md)
recovers the middle determinant via the apolar pairing despite the
vanishing balanced singleton log space.

For generically repeated sources, the
[square-zero marked pairing](arguments/torus/marked_pairing_rao_socle.md)
joins residual cohomology to signed reduced-support Rao socles and their
actual determinant map. Every simple/double source satisfies UM1 for
\(a\le b\) with \(b\ge2a-2\), and the lower-degree results cover all such
sources with \(a\le5\). At the critical bidegree, the auxiliary residual
for coprime \(F,\tau F\) meets the projection line in its entire degree.
Two general planes through the line therefore cut the same divisor, and
their ratio puts the two marked classes in one cyclic module or kills
the smaller class. [Residual cut and square-zero coverage](arguments/torus/marked_pairing_rao_socle.md#a-residual-cut-by-the-projection-line-forces-a-cyclic-pair)

The [jet-degree filter](arguments/torus/marked_jet_degree_constraints.md)
and [symmetric self-linkage comparison](arguments/torus/self_linkage_spectral_pairing.md)
retain complementary source conditions. Their first equation-space probe
led to the [all-degree quartic three-support theorem](results/quartic_three_support_vanishing.md).
An actual quartic source with at least three supports has a proper
invariant full limit with the same cycle. This covers every quartic
source with multiplicities at most two for \(b\ge5\). For \(b=4\)
the \((4,4)\) theorem supplies coverage. Every quartic source with nonzero first moment has exactly two supports. The explicit quartic realizes multiplicities \((3j,2j)\) for every \(j\ge1\).
The [two-support continuation](arguments/torus/two_support_quartic_source_reduction.md)
reduces possible nonzero-moment sources in every mate degree to common-cubic
carrier forms. The [annihilator comparison](arguments/torus/higher_nilpotent_marked_pairing.md)
joins higher nilpotent layers to the Rao socle-to-head map and an actual
ambient cofactor-jet interpolation question. In \((4,5)\), comparing the
mate on the two residual conics excludes the exact one-character case.
Every actual quartic–quintic source has two opposite marks and unequal
weights. The \((3,2)\) example has five singular contacts on its heavier
component. The simple-contact calculation excludes \((4,1)\) when all ten
torus contacts are simple. [R-0118](results/quartic_quintic_cycle_image.md)
excludes the remaining boundary and identifies the exact cycle image
with the realized \((3,2)\) orbit. Over each full cycle in that orbit
the [embedded CI fiber](results/quartic_quintic_ideal_fiber.md) is a
smooth \(\mathbf G_m\). Linking the reduced support retains a single
line bundle on the heavier component, which determines the quartic system.
[Residual sections](arguments/torus/two_support_residual_conics.md) and [two-character contact calculation](arguments/torus/two_support_overlap_quadric_residual.md)
The [general cofactor/spectral theorem](results/whole_cycle_cofactor_and_spectral_comparison.md)
supplies generic cofactor divisibility, fixed-mate uniqueness and the
critical functional on the extension defect under its stated hypotheses.
The local defect lies in the singular locus of the conjugate carrier
and can occur at zero moment. On the nonzero quartic–quintic source, local cofactor division fails at five points of the heavier translate. Liaison identifies the ambient lifting
group at a fixed twist on the actual second truncation in the order-one case.
Its spectral pencil acts on the residue sequence; the regular different
section links the same functional to the weighted characteristic polynomial.

The [elliptic contact/spectral comparison](arguments/carriers/elliptic_contact_and_spectral_comparison.md)
keeps all contact strata, full root-conductor gluing, actual-kernel
saturation and ambient descent separate. Its birational carriers break sign
symmetry, preserving this constructive alternative. None of these results
settles arbitrary repeated arrangements or unrestricted STCI.

The [two-product Jacobian criterion](results/jacobian_radical_support.md)
recognizes sole support in characteristic zero by two actual polynomial
memberships of degrees \(a+b\) and \(a+b+1\). It globalizes the classical
Artinian Jacobian-socle mechanism and supplies a compact exact source
incidence, without forcing nonvanishing.

#### Source jets and sole-support recognition

The [actual singleton inverse-system bound R-0157](results/singleton_extremal_loewy_bounds.md)
specializes the fixed-mark apolar criterion to the two exponent-lattice
triangles. The extreme ranks strengthen the conormal Loewy bound
(\((6,6)\) needs index at least six; \((6,8)\) at least eight). The
[vertical layer comparison R-0159](results/vertical_layer_multiplicity_bound.md)
bounds exceptional-fiber multiplicities relative to common first
symbol order. Neither is a classification of all higher-index sources.

The [first-jet source condition](arguments/torus/first_jet_source_compatibility.md)
works in the equations-to-residue direction: at a monomial binary center,
the leading translated-cycle Jacobian identity imposes explicit quadratic
first-layer constraints that higher corrections cannot repair. Its
single-overlap sector forces zero moment; a two-overlap global source control
shows why the leading condition does not force vanishing in general.
The [second-layer response](arguments/torus/second_layer_source_compatibility.md)
has rank equal to three minus the central ideal's \(\mathfrak{sl}_2\)
stabilizer dimension: rank two at powers of independent linear forms,
rank three otherwise. Uniformly over every regular binary center in degrees
at least five, suitable actual containing equations realize arbitrary source
residue while meeting the five linear/quadratic trace values and the
equivalent leading Jacobian class. In degrees at least six their whole
intersection can be reduced with residual curves; both carriers can be normal
and integral, smooth along all of \(C\), and generically transverse there.
This closes that low-test vanishing attempt, not the full translated-source
incidence; \(\Theta=2M_1\) still requires the latter hypothesis.
The [two-slot toric-boundary control](arguments/torus/spectral_toric_boundary_jet_control.md#matching-all-five-low-trace-values-at-arbitrary-boundary-depth)
additionally fixes both block-action boundary jets through arbitrary prescribed
finite depth, in a degree growing with that depth, while meeting the same
low trace targets with arbitrary source residue. Its nontranslated residual
support remains essential.

The [full residue criterion](arguments/torus/sole_support_first_jet_gate.md#full-exact-stci-jet-criterion-ideal-powers-and-the-perfect-residue-pairing)
is a finite exact sole-support system in each bidegree. Explicit actual pairs
with residual curves pass its two leading tests. The full
[opposite Chow envelopes](arguments/torus/full_transverse_chow_pullback_envelope.md)
and [quadric/cubic polarizations](arguments/torus/weighted_chow_quadric_cubic_polarizations.md)
give exact same-generator incidences. The Chow coefficient-chain test
uses the norm to recover exact component multiplicities. The [saturation and interpolation theorem](arguments/torus/spectral_interpolation_and_polar_saturation.md)
shows that the opposite coefficient chains impose equivalent membership on
coordinate-saturated ideals, including full-translated-support CIs. A second
polarization adds boundary coverage, not an independent cofactor obstruction.
On the stratum of distinct spectral values, \((H,K)\) recovers the full
paired Chow configuration, even with repeated multiplicities; collisions
need higher polars or the mixed-residue tower below. This parameter compression does not replace full-chain membership or
the norm condition by the two first polars.

The [minimal constant transverse envelope](arguments/torus/minimal_constant_envelope.md)
is recovered as the annihilator of the full endpoint interpolation
module. It is smaller than or equal to the canonical cycle envelope
and carries the actual CI Koszul extension and eigenform-degree test.
The [pooled coefficient gap certificates](arguments/torus/pooled_equation_gap_certificates.md)
range over all homogeneous equation choices, but the uniform powered
quartic–quintic test shows the limitation of fiber-only and terminal-only
bounds in that family, without excluding independently certified
intermediate levels.

An [integral full exceptional cut](results/integral_exceptional_cut.md) gives an embedded tower. The [finite interpolation controls](results/marked_tower_interpolation.md) distinguish early tangent freedom from terminal realization. [Auxiliary degree bounds](arguments/equations/exceptional_tower_degree.md) explain why uniqueness of continuation alone does not give a lower-degree equation following the tower.

#### Mixed residues and actual-source deformation

The [Chow framework's source-fiber comparison](frameworks/chow-realization/index.md#mixed-residues-and-fixed-cycle-source-deformation)
owns the detailed account of paired-cycle recovery, nilpotent multiplication,
endpoint cyclicity, source differentials, closure and relative jets. These
distinguish the cycle from its embedded realizations: recovering the full
paired Chow form does not recover the source or the deformations available
to it.

The [selected-block limits](arguments/torus/intrinsic_limits_linked_rao_defects.md)
have explicit full initial ideals. Opposite limits can share a non-ACM
pure hull and a nonstandard-parity Rao head at zero moment while the
finite endpoint corrections have different lengths. The
[common translation graph](arguments/torus/spectral_translation_projection_graph.md)
reads the spectral marks as tangent directions and locates the
projection defect for the [shifted binomial quartet](arguments/torus/spectral_translation_quartet_projection.md)
at one endpoint. The
[marked cusp trace](arguments/torus/marked_cusp_trace_modules.md) and
[resolved block limit](arguments/torus/resolved_spectral_endomorphism.md)
track which source data survive those constructions. The
[semigroup comparison](arguments/torus/semigroup_descent_projection_resultants.md),
[Newton defect](arguments/torus/toric_residue_newton_defect.md), and
[relative plane section](literature/cuspidal_periods_relative_classes.md#transferable-argument-2-relative-koszul-classes)
identify the first jet in three source constructions. The two global equations of R-0089 let this jet survive.

#### Fixed-depth determinant incidence and residual controls

The [paired source determinant](arguments/torus/chow_arrangement_moments.md#a-two-operator-determinant-recovers-the-full-transverse-chow-polynomial)
recovers the full transverse Chow polynomial on the translated locus and
detects sole support under its finite-pencil hypotheses. Its coefficient of
order \(j\) uses only source depth \(4j\). With varying binary leading
forms these coefficients are regular on the resultant-nonzero source open;
polynomial dependence requires fixing leading forms or clearing denominators.
The [fixed-depth incidence and residual-control theorem](results/fixed_depth_determinant_incidence.md)
strengthens the center-jet image statement. Over any field, for
\(a,b\ge4r+3\), imposing containment of \(C\) changes every incidence
on \(\Delta_1,\ldots,\Delta_r\) only by an affine-space factor; this
includes its nilpotent scheme structure. In characteristic zero, explicit
actual residual pairs through \(C\) cancel every bounded family of
characteristic tests from fixed containing surfaces. In the larger degree
range these pairs can be reduced intersections of normal integral carriers,
smooth and generically transverse along \(C\). Thus pure truncated
targets really occur on residual pairs; the roots-of-unity cycle controls
remain distinct statements about translated cycles. These controls compare
containing pairs with residual support; they do not preserve the full
translated-cycle incidence or a prescribed high multiplicity on \(C\).
A vanishing argument using those coefficients needs additional information.
Fixed-rank full
support tests, including the elliptic rank-twelve algebra, are unaffected.

The [sharp center-jet calculation](arguments/torus/chow_matched_equation_layers.md#sharpness-and-the-last-missing-center-layer)
has cokernel dimension \(N+1\) at degree \(N+1\), and vanishes in degrees
at least \(N+2\). Sharpness of that source map does not establish sharpness
of the determinant-image threshold. The [canonical projection order](arguments/carriers/tame_projection_sections.md#the-canonical-projection-order)
packages both endpoint failures in one rank-four algebra with rational
normalization and genus \(1\le\delta\le6(m-1)\), under its tame
sole-support hypotheses. It has no proved comparison forcing residual support.

### Arrangement families and their boundaries

The [arrangement investigation](investigations/chow-quotient-arrangement-bridge/index.md)
connects the quotient fan, endpoint Hilbert data, equation incidence and blowups.
The [endpoint evaluation ranks](arguments/torus/arrangement_endpoint_delta.md)
compute reduced-union Hilbert polynomials. In the
[relative construction](arguments/torus/relative_arrangement_blowup_family.md),
the union must be formed anew on a suitable reduced stratum (constant
Hilbert polynomial suffices): restriction of the universal
scheme union can acquire an embedded nilpotent. Correct Rees specialization
requires control of ideal powers as well as the reduced union. The separate
smooth model blows up disjoint lifted curves and recovers containing-section
spaces; it is not an identification with the direct singular blowup.
The [arrangement-strata refinement](results/arrangement_strata_and_orders.md)
shows that constant Hilbert polynomial already suffices locally for flat
re-formed reduced unions. Reduced CI arrangements with at least five
components must be nonplanar at an endpoint, locating a genuine coverage
boundary of the dual-planar Rees models. The separated-model section
dictionary also retains every prescribed individual vanishing order;
joint pair lengths and residual support remain additional conditions.
Collision strata, general two-equation realization and complementary
contractions retain their separate missing steps.

## Questions and active work

The [historical strategic queue](investigations/proof-audit/knowledge-gain-priorities.md#current-choice-and-reassessment)
records the negative resolution of UM1 and the open single-quartic question. Its ranking has not been reassessed; see the [unresolved interfaces](investigations/proof-audit/open-items.md#unresolved-mathematical-interfaces). The results and examples below remain available for comparing the hypotheses under which an actual CI restricts its Chow cycle.

For entire translated cycles in characteristic zero, the
[sextic one-mark theorem](results/sextic_single_spectral_quadric.md)
recovers single-quartic support from the spectral divisor in type \((6,6)\).
The [marked feasibility analysis](arguments/torus/marked_first_moment_feasibility.md)
tracks what survives passage to the cusp class. Sextic singleton existence
and cancellation across three or more marks remain open in this degree.

The [common-quadric boundary theorem](arguments/equations/common_quadric_chow_boundary.md)
and [resultant blowup calculation](arguments/equations/common_quadric_resultant_blowup.md)
exclude the stated clean strata and the \(h_2=0\) center, including higher
contact arcs in that scope. For positive-\(h_2\), the [signed higher cut and two slices](arguments/equations/common_quadric_higher_cancellation.md)
and [marked pole interpolation](arguments/equations/common_quadric_pole_interpolation.md)
give component disappearance budgets and specific simultaneous-lift obstructions;
the full graph, zero restrictions and common ambient cofactors remain open. The [occupied-quadric residual layer identity](arguments/torus/occupied_quadric_residual_layers.md) instead studies actual pairs with a supported quadric (not an improper limiting pair). Its [one-block drop budget](arguments/normal-geometry/one_block_quadric_decrease_budgets.md) and [residual linkage](arguments/torus/occupied_quadric_residual_linkage.md) constrain the same successive colons by lengths, common first normal rows and actual ideal structure, without settling simultaneous homogeneous realization.

The [quadratic-conductor account](results/moving_quadratic_conductors.md)
compares global postulation with actual local lattices on one object.
Its scalar length test cannot obstruct a generically regular smaller carrier;
the remaining questions concern actual homogeneous kernels and embedded graph
corrections. The [full toric conductor comparison](arguments/linkage/toric_limit_conductor_comparison.md)
retains both endpoint corrections, with no general sign inequality.

The [full-limit comparison](investigations/quotient-hilbert-comparison/index.md)
remains an available mathematical comparison. The [supported-generator incidence test](investigations/supported-generator-incidence/index.md)
now excludes the entire pure fixed sextic-polynomial locus and computes
actual one-sided attracting families there; candidate full sextic limits
must have finite embedded corrections. See the [paired endpoint weights](arguments/torus/supported_endpoint_weights.md)
and [actual orbits](arguments/torus/supported_actual_attracting_points.md).
The corresponding incidence on impure full limits remains open.
The [contact-boundary map](arguments/torus_hilbert_boundary.md#involutivity-persists-through-the-full-torus-boundary)
depends on actual embedded endpoint corrections, not just their lengths.
Pure involutive constant-orbit controls can even have the CI Hilbert polynomial
without two homogeneous generators.

The remaining frameworks retain their own exact gaps:
[actual spectral-root lifts](frameworks/spectral-roots/open_root_lifts.md),
[arithmetic specialization](frameworks/arithmetic-supported-lifts/index.md),
[normal realization](frameworks/formal-normal-geometry/open_normal_geometry.md),
[carrier cases](frameworks/carrier-normalization/open_carrier_cases.md),
[marked absorption](frameworks/residual-construction/index.md), and
[actual local-cohomology ancestors](frameworks/local-cohomology/open_quartic_ancestors.md).
No numerical similarity identifies their defect modules or supplies a missing
comparison map. The unrestricted characteristic-zero STCI question remains open.
