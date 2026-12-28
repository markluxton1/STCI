# Research disposition and retained mathematical questions

This record states the disposition of the former research objective and
routes to comparisons that retain independent mathematical value. The
[open-items index](open-items.md) organizes the remaining questions.
Linked result, argument and framework owners give the hypotheses, proofs
and review scope.

## Current choice and reassessment

**Unrestricted STCI.** The [roadmap](unrestricted-roadmap.md)
recommends studying how two polynomials of prescribed degrees
can move the embedded primary curve and the residual together
at shared singularities. We can already [move the positions](../../results/moving_prescribed_singularities.md)
in high degree. Use the [two attachment lengths](../../results/canonical_degree_and_attachment.md)
to see what changes intrinsically and [subtract the fixed trace](../../results/trace_and_residual_motion.md)
to follow a smooth residual. When both equations are singular
along the curve, [first-order variations](../../results/normal_order_and_first_trace.md)
can lower their order. The [first rescaling](../../results/rescaling_and_descent_of_normal_forms.md)
forces several lower degrees to work together for general leading
forms of equal order. Ask first which choices descend to the
function field of the quartic and then which lift simultaneously
in actual homogeneous equations. The
[change in the last quotient](../../results/moving_predecessor_and_attachment.md)
gives a target for a one-unit transition. Existence of such
incoming families is open.

In parallel, compare changes of carrier at [new contacts](../../results/special_multipliers_and_residual_contact.md)
and [old singularities](../../arguments/carriers/changes_at_old_fibers.md).
This direction covers unrestricted existence even if a defining
pair has no deformation of the proposed kind. Use the
[optimum on a fixed surface](../../results/optimizing_the_socle.md)
and the [product test on the full attachment](../../results/factoring_on_the_full_attachment.md)
to distinguish gain from changing the description of the residual.
See the [evidence and gaps](unrestricted-review.md). This is a
recommendation for the single quartic. The broader inquiry into
realized arrangements below retains its own objectives.

**Translated cycles.**
**UM1 is false in characteristic zero.** [STCI-R-0089](../../results/quartic_quintic_nonzero_first_moment.md)
gives a proper quartic–quintic complete intersection with entire cycle
\(3[C_{1,1}]+2[C_{1,-1}]\) and \(M_1=1\). The proof uses both actual
homogeneous equations and accounts for the entire degree twenty. It
settles the former implication from actual CI to first-moment vanishing.
Universal inclusion in the same-degree reduced or invariant CI spectral
closure also fails. The counterexample's spectrum is unbalanced, whereas
the translated interior of that closure is balanced. Powers of the
quintic mate give further counterexamples in every bidegree \((4,5j)\)
for \(j\ge1\). On the displayed quartic these powers, up to scalar and
addition of a multiple of the carrier, are all the entire translated
mates. [Fixed-carrier classification](../../results/quartic_quintic_nonzero_first_moment.md#all-mate-degrees-on-this-quartic) · [Spectral degree tests](../../arguments/torus/spectral_closure_degree_tests.md#the-quarticquintic-counterexample-also-defeats-spectral-inclusion)

Allowing arbitrary residual curves on the displayed quartic still gives
exact maximum \(\lfloor3b/5\rfloor\) in mate degree \(b\). A quartic with
the identical first normal equation and quadric restriction can have a
strictly smaller contact bound. [Carrier pencil and five singularities](../../results/quartic_pencil_contact_slopes.md).
For the singleton question, one smooth surface model along the whole
curve is excluded, including a smooth formal surface in the given ambient
completion. The [full polar argument](../../results/shared_singularity.md)
now rules out an everywhere primitive intersection, even allowing the
local surface to vary. The [smooth surface obstruction](../../results/smooth_surface_model_obstruction.md)
retains its separate abstract and formal mechanisms.

The [December 21 preprint comparison](../../literature/quintic_preprint_comparison.md)
reports the claimed all-quintic exclusion and compares its section and
symbolic-defect mechanisms with our fixed-embedding proof. The complete
external proof remains unverified here; future independent quintic
exclusion work should first compare that argument. This does not change
the selected actual-source/translated-cycle question.

The original question remains open. Is the fixed quartic
\(C=[s^4:s^3t:st^3:t^4]\) a set-theoretic complete intersection in
characteristic zero? A proper pair of degrees \(a,b\) containing \(C\)
has \(ab=4m_C+\deg R\), where \(R\) is the sum of the remaining cycle
components. The integer equations of R-0089 give a flat family in which the two distinct
generic translates on different spectral quadrics coalesce to \(5[C]\)
in characteristic two. The same family explains both the special
sole-support fiber and the positive-degree residual in characteristic zero.
For entire translated intersections containing the fixed \(C\), it
would suffice to prove \(M_1\ne m\), where \(m=ab/4\). Sole support
would force \(m\) copies of its spectral mark \(1\). The \((4,5)\)
example satisfies this weaker inequality with \(M_1=1,\ m=5\), and it
holds for every actual pair with a generator of degree at most four.
In the first open degree type \((6,6)\), the equations already force a
cycle over a single spectral mark to have just one supporting quartic.
The proof uses ramification on its quadric and a local norm. A formal
three-mark divisor can have the same cusp class as \(9[1]\).
Whether two sextics realize such cancellation is open. Within the
translated-cycle question compare restrictions on a spectral fiber
with those surviving cusp addition.
[Feasibility and an explicit residual control](../../arguments/torus/marked_first_moment_feasibility.md) · [Sextic one-mark theorem](../../results/sextic_single_spectral_quadric.md)

For a sextic singleton the [exceptional support must have vertical fibers](../../results/integral_exceptional_cut.md#proof) alongside its section. Their total cycle multiplicity is constrained, but their attachment and compatibility with one pencil remain open.
The [vertical comparison R-0159](../../results/vertical_layer_multiplicity_bound.md)
now bounds each vertical multiplicity relative to common symbol vanishing
and constrains the next normal coefficients. The [singleton extremal
rank bound R-0157](../../results/singleton_extremal_loewy_bounds.md)
gives Loewy index at least six for \((6,6)\) and eight for \((6,8)\).
The [paired-cut R-0160](../../results/singleton_determinant_cut_defect.md)
identifies the singleton's unique determinant discrepancy via the same
apolar pairing. This does not settle the remaining histories or change the
current strategic selection.

For the sextic singleton, the
[first four powers of the fixed quadric](../../arguments/carriers/sextic_pair_reduction.md#the-normal-profile-from-cuts-by-powers-of-the-occupied-quadric)
recover the full saturated normal divisor profile from the pointwise
punctual lengths of the cuts. The first cut rules out the scalar control
with length fifteen at each endpoint. The next comparison is whether
the quadric sections and their higher normal coefficients from one
sextic pencil can give an admissible profile simultaneously. The first
two cuts distinguish the three conormal-degree rows.
The [first-normal comparison on the doubled quadric](../../arguments/torus/marked_first_moment_feasibility.md#an-even-residual-scheme-excluded-by-the-first-normal-symbols)
uses the common zero divisor on the quartic as well as the two length
lists. It excludes an explicit restriction datum of lengths twelve,
six, six, six even when proper lifts match both numerical cut profiles.
The [general two-cut screen](../../arguments/carriers/sextic_residual_two_cuts.md)
gives at most seven tangency allocations over a fixed residual scheme
and determines the two punctual pieces, with the action of the quadric
equation between them. The [arbitrary-multiplicity one-block continuation](../../arguments/normal-geometry/one_block_quadric_decrease_budgets.md) bounds successive extra losses and at untangent points constrains multiplication on the actual first residual; the [dual residual ideals](../../arguments/torus/occupied_quadric_residual_linkage.md) must be linked by the same initial finite CI. These are additional screens for the simultaneous profile, not a replacement for the next cubic/slice test or a change to the strategic choice. A family passes the screen with one point of
multiple common first-normal vanishing. One variant matches the full
doubled-cut germ at all six simple points with the same pencil. At its
multiple point the [transverse slice and generic-branch comparison](../../arguments/carriers/sextic_residual_two_cuts.md#the-length-eighteen-point-forbids-a-local-length-nine-completion)
excludes a formal length-nine CI completion for every choice of
doubled-quadric coefficients. Length nine on the slice forces a nonzero
cubic coefficient along the generic branch. This gives a local test on
the higher-order extensions of the two-cut data. The
[general cubic and slice criterion](../../arguments/carriers/sextic_cubic_compatibility.md)
expresses generic quadratic and cubic cancellation as divisibility
conditions on the doubled cut, including compatibility with a fixed
transverse slice. The residual scheme of lengths \(14,14,2\) passes
these local tests on one doubled-quadric pencil. It has gcd degree
seven, so the [moving-symbol bound](../../arguments/carriers/sextic_pencil_ramification.md#retired-lift-example-and-redundant-moving-bound)
rules out a sole-support lift of that pencil. The example remains a
control for the local tests.

**Arrangement inquiry.** Which weighted arrangements occur as the entire
intersection of two surfaces, and how much of one can we recover from
its spectral divisor? Start with a carrier that actually contains the
curves. Its mate cuts a divisor of the prescribed degree. The geometry
of that restriction can constrain the positions of the marks, their
multiplicities, or both.

- The full paired Chow form recovers all components and cycle weights by
  factorization. Projection gives the divisor of marked quadrics. Moving
  the divisor to the smooth locus of the spectral cusp keeps every mark.
  Passing to its additive class gives the weighted sum. Transverse
  coefficients of the Chow form recover the positions over each mark,
  with a degree bound supplied by the two equations. [Recovery and a
  repeated-mark example](../../arguments/torus/residue_moments_and_joint_spectrum.md#a-degree-bound-for-recovering-paired-marks-from-chow-polars)
- In type \((4,5)\) the reduced marks are inverses for cusp addition.
  The equations force the paired support to be \([w:u:v],[w:u:-v]\).
  The entire \((3,2)\) orbit occurs. Its cusp sum recovers the heavier
  mark and hence the spectrum, leaving one common scale in the full cycle.
  The earlier partition bound also allowed \((4,1)\), and
  [R-0118](../../results/quartic_quintic_cycle_image.md) excludes
  it. The [fixed full-cycle fiber](../../results/quartic_quintic_ideal_fiber.md)
  of CI ideals is a smooth \(\mathbf G_m\) in characteristic zero. [Actual orbits
  and their closures](../../arguments/torus/chow_quintic_mate_partitions.md#4-recovering-the-paired-arrangement-from-the-spectrum)
  The [ordinary quadric-pencil fibers](../../arguments/torus/two_support_overlap_quadric_residual.md#the-graph-fibers-distinguish-the-two-marks)
  distinguish the heavier mark of the explicit pair by punctual
  nilpotent multiplication. The chosen quintic presents the same residual
  contact through ramification on a moving cubic. This gives a way to
  compare what the projections retain at the level of the actual equations.
  The [paired endpoint section test](../../arguments/torus/actual_pair_to_chow_transfers.md#matching-sections-before-taking-residues)
  distinguishes reduced arrangements at the same spectrum. The
  [intrinsic torus limit of the explicit pair](../../arguments/torus/two_support_overlap_quadric_residual.md#moving-the-contacts-to-an-endpoint)
  moves the contacts to an endpoint and simplifies the marked torus
  fibers, while the full projective limit loses its two-equation presentation.
- For \((4,b)\), \(b\ge6\), with at least three distinct marks, the
  carrier supplies a plane curve with the spectral cusp as a partial
  normalization. The full descent condition decides the actual spectral
  and paired images. A generic realized spectrum determines the oriented
  carrier parameter, leaving the common scale and coordinate reversal.
  This uses a proper invariant limit preserving the entire cycle. Its
  application to a noninvariant ideal concerns that ideal's cycle.
  [Inverse theorem and scope](../../arguments/torus/invariant_quartic_spectral_image.md)
- In characteristic different from two, the pencil \(G_\kappa\) has
  entire translated mates only at \(\kappa=\pm1\). These two quintics contain the same
  marked curves and realize opposite weight ratios, \(3:2\) and \(2:3\).
  The residual twisted cubics on the two spectral quadrics give the
  exclusion at every other parameter. [Fixed-quintic cubic proof](../../arguments/torus/quintic_mate_plane_cubic.md)
  · [Pencil classification](../../arguments/torus/quintic_mate_family.md)

**The quintic generator family.** In characteristic different from two,
every quintic generator \(G+LF\) of the original ideal has only the
\((3,2)\) weight ray. Its entire translated mates are precisely the
powers of \(F\), up to scalar and a multiple of the carrier equation.
A second weight direction would give a mate supported on one quartic.
Its restriction to the other quartic would require more vanishing at
the two shared endpoints than its degree allows. Two blowups give this
bound on the larger family \(G_\kappa+LF\), so each carrier admitting
an entire translated mate has a unique weight ray. In characteristic zero
a quartic mate occurs precisely for \(\kappa=1\) with arbitrary \(L\),
or \((\kappa,L)=(-1,0)\). On the remaining special members with \(L\ne0\),
the possible first mate degrees are \(8,12,\ldots\).
[Endpoint contact proof](../../arguments/torus/quintic_endpoint_contact.md)
· [Quartic mates in the mixed family](../../arguments/torus/quintic_mate_family.md#quartic-mates-in-the-mixed-family)

**Where to take the comparison.** [R-0118](../../results/quartic_quintic_cycle_image.md)
identifies the entire quartic–quintic cycle image with the
realized \((3,2)\) orbit. [R-0147](../../results/quartic_quintic_ideal_fiber.md)
recovers every realizing ideal up to the torus action. Its all-degree
mate systems now follow for every choice of either generator. Other
special mixed quintics could still have a first mate in degree at
least eight, but endpoint contact already excludes a singleton on
these carriers. As a bounded comparison, the \((6,6)\) one-mark
locus relates spectrum to actual realization. There the equations force one
support, and the residual gcd must have degree at least ten. It remains
to realize an admissible profile with the same two global sextics.
[One-mark theorem](../../results/sextic_single_spectral_quadric.md) · [Gcd bound](../../results/singleton_sextic_residual_gcd_ten.md)

In characteristic different from two, endpoint contact confines
quintics through the two marked curves admitting a singleton mate to
four codimension-five linear subspaces. The generic plane restriction
gives a further singleton test through divisor classes and the
hyperplane polarization. [Endpoint contact and linear subspaces](../../arguments/torus/quintic_endpoint_contact.md)
· [General plane restriction](../../arguments/torus/actual_pair_to_chow_transfers.md#the-generic-plane-through-the-two-endpoints)
· [Single-support proof routes](../../arguments/torus/problem_framing_and_proof_routes.md)

**Quartic–quintic scope.** The counterexample realizes partition \((3,2)\)
on the common-\(U,h\) overlap. The conic and line comparisons exclude
the exact one-character form in this bidegree. The known retained
exceptional \((4,4)\) carriers have only balanced mates, in degrees
divisible by four. On the overlap the residual quartics on the spectral
quadrics give a contact bound, including the exclusion of endpoint-free
residuals with smooth contacts on the heavier support. The explicit
\((3,2)\) example realizes its whole arrangement orbit. Every realizing
quartic in characteristic zero has the five singular torus contacts
of the explicit quartic on its heavier branch.
[Partition coverage](../../arguments/torus/chow_quintic_mate_partitions.md#3-the-characteristic-zero-frontier) · [Residual conics](../../arguments/torus/two_support_residual_conics.md) · [Overlap residual quartics](../../arguments/torus/two_support_overlap_quadric_residual.md)

## Retained research problems

The stable KG identifiers preserve the earlier research vocabulary. The
current inquiry draws on the Chow and carrier work from KG02, whose
original universal conclusion is false. KG01 and KG03–KG10 retain their
earlier scopes.

### KG01. Projective limits on deep generic normal contact

The same quadratic conductor has a global postulation lower bound and
two actual endpoint-lattice capacities. Every integral carrier of degree
greater than two is nonsplit for a general member of the auxiliary cover
pencil in characteristic different from two. The cover choice can change
endpoint divisibilities and Smith capacities. Weighted endpoint tests
exclude all mate degrees on specified integral families. The scalar
comparison is exhausted on a dense smooth-source open for every allowed
nonsplit cover. A deficit in that smooth setting requires tangency at
both endpoints, leaving at most one candidate cover in degrees at least
six and at most two in degree five. Singular lattices and higher
coefficients at those candidates retain their own scope. [Cover choice](../../arguments/linkage/quadratic_cover_choice.md) · [Endpoint capacities](../../arguments/linkage/endpoint_lattice_capacity.md) · [Smooth carriers](../../arguments/linkage/conductor_on_a_smooth_carrier.md)

For the fixed cover, all two-lift integral split sextics are excluded.
A surviving one-lift signed cubic must be generically regular along its
lift and non-Du-Val somewhere on it. The moving one-point conductor's
exact length on a generically regular smaller carrier already exceeds
the scalar lower bound. An obstruction there would require an
additional homogeneous kernel section. [Fixed-cover cases](../../frameworks/carrier-normalization/index.md#quadratic-cover-exclusions-and-the-remaining-one-lift-sector) · [Moving conductor](../../results/moving_quadratic_conductors.md)

The simultaneous toric graph comparison retains the embedded corrections
\(\alpha_i,\beta_i\) of both the base and the graph:
\(\delta_i^{\mathrm{pure}}=\delta_i+\alpha_i-\beta_i\). Controls allow
both signs, and the moving-cover endpoint control attains pure conductor
zero. What global equations force on the two corrections remains open.
The first-graph and marked-line results constrain primitivity in their
stated range. The \((6,8)\) case still has a mixed row with positive
marked defect and an endpoint row. Primitive and opposite smooth
image-carrier controls give different completed ideals and local
indices. The nonprimitive resultant stratum requires its own image
smoothness and layer data. [Toric graph comparison](../../arguments/linkage/toric_limit_conductor_comparison.md) · [Moving-cover graph](../../arguments/linkage/moving_quadratic_covers.md#the-flat-graph-at-the-endpoint) · [First-graph transfer](../../arguments/residuals/first_graph_finite_transfer.md) · [Marked-line comparison](../../arguments/residuals/marked_line_local_geometry.md) · [Smooth image carrier](../../arguments/residuals/smooth_marked_image_geometry.md)

### KG02. Actual Chow arrangements, collisions and full torus limits

The scoped vanishing results remain intact. Invariant and reduced CIs,
actual pairs with a sign-eigen generator, and the other covered classes
still satisfy the proved trace or residue conditions. Reduced translated
CIs cannot coalesce to a sole-supported cycle in Chow space, even if
the limiting scheme ceases to be CI. The toric quartic classification
describes all mates on its fixed actual equation. The separate
\((4,4)\) classification includes exceptional non-invariant pencils and
the all-degree balanced-mate theorem on retained carriers. [Vanishing coverage](../../arguments/torus/universal_first_moment_proof_boundary.md) · [Toric carrier](../../arguments/torus/fixed_carrier_chow_arrangements.md) · [Quartic pencils](../../results/quartic_chow_pencil_classification.md)

The clean common-quadric boundary theorem excludes a specified
fixed-degree sole-support degeneration, using a balanced effective
quadric subcycle under its cofactor and first-cancellation hypotheses.
The squared-center model covers ruling gcd class \((h_1,0)\), including
higher-contact arcs. The \(h_2>0\) infinitesimal structure, zero cofactor
restrictions and common ambient factors remain separate cases. The
[signed cut](../../arguments/equations/common_quadric_higher_cancellation.md)
constrains positive-gcd cancellation at all orders with coprime ambient
cofactors and nonzero restrictions; in particular it excludes a singleton
cycle if \(ab/4<a+b-2\). This covers the sextic common-quadric stratum,
not all full sextic limits.
[Common-quadric boundary](../../arguments/equations/common_quadric_chow_boundary.md)

Opposite completed ends measure raw parameter torsion. Actual sources
with the same cycle and CI Hilbert polynomial can have classes missed
at both ends. The two-parameter sextic pilot distinguishes the dense
missed-length-one locus from its detection divisor. End-adapted raw
ideals give intrinsic comparisons, while the two optimized end
representatives can differ. A joint bound on the missed kernel in an
actual family with residual line multiplicity \(e_L\) would give a
residual-degree restriction. [Endpoint equation torsion](../../results/endpoint_equation_torsion.md) · [Matched equation layers](../../arguments/torus/chow_matched_equation_layers.md)

On the symmetric sextic locus with regularity at both generic support
points, the involution–Bézout inequality excludes \((5,4)\).
The possible unequal positive partitions \((6,3),(7,2),(8,1)\) would
produce sole-support mates of degrees \(6,30,42\), respectively.
Each requires at least one shared endpoint beyond the smooth or Du Val
cases. This reduction depends on a symmetry of the carrier absent
from the quartic–quintic example. [Symmetric carrier and endpoint frontier](../../arguments/torus/fixed_surface_restriction_lifts.md#the-sextic-symmetric-arrangement-must-escape-ade-at-an-endpoint)

### KG03. Globalizing a marked absorption step

The [first project](unrestricted-roadmap.md#first-project--moving-the-shared-singularities)
starts on actual pairs with a smooth residual. Compare
[infinitesimal changes](../../arguments/residuals/moving_quartic_tangent.md)
of the full primary part and its residual with the
[limiting attachment and multiplication](../../results/limiting_attachment_and_top_multiplication.md)
if a last collision is possible. In the generically curvilinear
case [canonical degree](../../results/canonical_degree_and_attachment.md)
separates inherited shared singularities from new contributions
at the limit.

The [lower bound on marked attachment](../../results/residual_attachment_and_socle.md)
offers a second goal for an actual family on integral surfaces.
Equality lets us factor off the residual on the carrier. For the
last step with prescribed degrees, compare the
[product of relative ideals](../../results/carrier_predecessor.md)
and the [least-degree tests](../../arguments/equations/predecessor_residue_comparison.md#the-two-degree-tests)
as the predecessor changes. The first needs a specified integral
carrier and the second an embedded quotient with the indicated
generic socle.

A flat fixed-quartic partial collision absorbs a translated component
and reduces the residual degree from twelve to eight, the sharp floor
on that fixed carrier in bidegree \((4,4)\). In the sextic absorption
family a moving quartic is absorbed while a twelvefold residual line
persists. The line can move on its fixed carrier without reducing its
degree. A construction reaching sole support would require deforming
the actual equation pair while maintaining marked lifting and
properness and tracking the full residual cycle. A nonzero obstruction
space does not determine the lift. [Quartic partial collision](../../arguments/torus/fixed_carrier_chow_arrangements.md#an-actual-partial-collision-in-characteristic-zero) · [Sextic absorption](../../results/sextic_residual_absorption.md) · [Marked deformation](../../arguments/residuals/marked_deformation_and_absorption.md#7-partial-absorption-and-the-missing-passage-to-sole-support)

For the last unit at a fixed bidegree, the primary component of a pair
with residual degree four cannot be reused as the endpoint's predecessor.
In a family over a discrete valuation ring the generic residual must
be a smooth geometrically rational quartic with special fiber exactly
\(C_0\). Existence of such an actual family remains open.
[Fixed predecessor](../../results/penultimate_coordinate_sections.md) ·
[Specialization of the last quartic](../../arguments/residuals/residual_liaison.md#specializing-the-last-residual-quartic).

### KG04. Residual capacity outside the ordinary open

The weighted negative-curve argument gives the sharp half-contact
bound on actual lifting opens for the specified effective fixed
quadric residuals, including repeated components, tangencies and
shared attachments. For normal carriers with quadric section C+R, a>=5, [the fixed-section growth theorem](../../results/fixed_quadric_symbolic_growth.md) and [weighted Jacobian exclusion](../../results/fixed_quadric_residual_jacobian.md) now exclude all normal lifts over a dense open of R. In this sector the exceptional locus is narrowed to special R and realized weighted index tuples, with exact visible-contact bounds; higher quadric multiplicity and nonnormal lifts are separate. A distinct positive boundary valuation controls
the fixed sextic loss. The exceptional complement still needs actual
normalized divisors and local pullback data. The first-blowup
dictionary and two-branch cluster test distinguish Hodge imbalance
from failure of principalization. The degree-seven crossing pilot
is within the established scope. [Weighted capacity](../../arguments/curve/normalization_residual_capacity.md) · [Fixed sextic loss](../../results/ci_fixed_sextic_jet_rigidity.md) · [Normalized pullback](../../arguments/carriers/numerical_surface_pullback.md)

### KG05. Full inverse support and descent for the elliptic family

The five-parameter elliptic double-inverse family has an exact
length-twelve residual scheme on its smooth basepoint-free birational
open. Full support is the nilpotence locus inside a proper norm divisor.
A meeting fiber that fails support bounds that locus by dimension
three, and the specified characteristic-zero line is excluded.
Full support across the remaining open and descent of a pure power
through the actual four projection sections are distinct conditions.
Contact strata \(g=1,2,3,4\) remain relevant. The four spectral
arithmetic rows require a saturated relation kernel, and torsion on
the elliptic normalization leaves conductor gluing at singular roots
unresolved. [Support criterion](../../results/elliptic_inverse_support.md) · [Inverse family and descent](../../arguments/carriers/elliptic_double_inverse_construction.md) · [Contact and spectral comparison](../../arguments/carriers/elliptic_contact_and_spectral_comparison.md)

### KG06. The nonnormal quintic gap

Toric normalizations and the nonnormal Gorenstein-normalization
route are excluded. The non-toric, non-Gorenstein nonnormal case
remains outside the repository's independent proofs, with normal quintics
a separate case. **Comparison gate:** the [December 21 preprint](../../literature/quintic_preprint_comparison.md)
claims all-quintic exclusion. Before pursuing a further exclusion here,
reconstruct the corresponding preprint descent argument and identify a
genuine uncovered mechanism. Retain the questions below as independent
geometric comparisons, not as cases known to be unaddressed by the paper. The moving
scalar conductor test cannot exclude an integral quintic. The
marked Cartier-index defect bounds the sum of direction and
differential rank-drop degrees by three in the sole-support lane.
A surviving model must meet the full marked inverse and conductor
tests and descend an actual section. [Open carrier cases](../../frameworks/carrier-normalization/open_carrier_cases.md#non-toric-non-gorenstein-quintic-normalizations) · [Quintic conormal defect](../../arguments/carriers/quintic_conormal_and_factor_geometry.md#the-conormal-defect-of-a-marked-cartier-multiple)

For normalized sectional genus five, the [rank-two conductor over its reduced line](../../arguments/carriers/quintic_genus_five_conductor.md#a-marked-zero-of-the-quadratic-symbol-is-necessary) forces a marked common zero of the quadratic normal symbol for a sole-support quintic–octic mate. In particular, squarefree discriminant cannot realize such a mate. The unresolved test in this lane is the local marked Cartier index at those common zeros; the unmarked and other-genus cases are not settled by this comparison.

The [marked conductor comparison and denominator screen](../exceptional-endpoint-realization/index.md#what-still-needs-to-be-understood) excludes the all-ordinary marked-contact case in the stated genus-five quintic lane. The ramified or more complicated cases still require actual coefficient jets and descent.

### KG07. The genuine sextic frontier

The three surviving primitive triple orbits under the general-pencil
ADE hypothesis have proper cubic-contact sextic pencils. With dependent
quadric restrictions and a first-order member the sharp length is five,
whereas the target is nine. The intrinsic source and determinant
calculation controls the stated full sources but leaves the higher
normal-contact restriction on decomposable proper pencils with
independent quadric restrictions. [R-0124](../../results/singleton_sextic_residual_gcd_nine.md)
gives \(\deg E\ge9\) via the moving \(A_8\) budget.
[R-0130](../../results/singleton_sextic_residual_gcd_ten.md) strengthens
this to \(\deg E\ge10\) via the fixed-point classification. The singleton
question remains open, including special-fiber compatibility in the
degree-ten row. The conditional \((6,16)\) incidence
is separate from the equal-degree case. [ADE contact gate](../../arguments/carriers/sextic_ade_reduction.md) · [Intrinsic source and determinant](../../arguments/carriers/sextic_triple_intrinsic_contact.md) · [Actual sextic incidence](../supported-generator-incidence/index.md#reconciled-fixed-degree-decision-target)

The [mixed-order exceptional analysis](../../arguments/carriers/sextic_exceptional_order_histories.md) is a different bounded lane from the general-pencil ADE primitive case. It forces a marked ruling and singularity in both remaining mixed defect degrees, and rules out the degree-three mixed case with a quadruple marked ruling. The [next comparison](../exceptional-endpoint-realization/index.md#what-still-needs-to-be-understood) starts with the same five-dimensional degree-three source in both the reduced exceptional and original quadric cuts. The other mixed cases and the genuinely two-order-one history remain.

### KG08. The entire quadratic-root obstruction locus

First and second obstructions impose different lifting conditions.
The sparse dual pairing excludes a specified seed, leaving the rest
of the smooth first-compatible locus and rank-drop strata open.
A locally compatible root must still meet cubic source compatibility,
full-root torsion and properness. A positive octic control retains
residual degree 32. The nonsaturated moving relation has its own
divisor twist. [Second obstruction](../../arguments/spectral/quadratic_root_second_obstruction.md) · [Root-lift frontier](../../frameworks/spectral-roots/open_root_lifts.md) · [Actual octic control](../../arguments/spectral/actual_octic_root_lift_comparison.md)

### KG09. A degree-uniform common-ancestor obstruction

The quartic two-target reduction leaves linear directions on a line
or degree-twelve curve. A separator there would still need persistence
through the full direct system and a corresponding incidence bridge.
Existing duality gives the exact excess-intersection condition when
actual sources change. The separated conductor quotient kills the two
fixed target socle classes, so the actual multiplication images and
first quadric shift matter. [Finite remainder](../../frameworks/local-cohomology/open_quartic_ancestors.md) · [Dual persistence](../../arguments/local-cohomology/polynomial_duals_and_affine_pencils.md#what-persistence-of-a-two-target-dual-actually-requires) · [Conductor limitation](../../arguments/linkage/endpoint_lattice_capacity.md#fixed-local-cohomology-targets-and-what-they-cannot-see)

### KG10. Arithmetic tests that survive changing the equations

Supported examples exist in every positive characteristic. Exact
nonlifting results concern specified sources or traits, including the
non-eigen \((16,p)\) first-jet obstruction for unramified lifting when
\(p\ge43\). Ramified and powered sources remain separate. Compatible
actual endpoint lattices give a lower bound on generic conductor
length. A contradiction would require an upper bound or a different
comparison, and a presentation-independent obstruction also needs
coverage of reductions of hypothetical characteristic-zero pairs.
[Arithmetic lifting](../../frameworks/arithmetic-supported-lifts/index.md) · [Effective transfer](../../arguments/arithmetic/effective_characteristic_transfer.md) · [First-jet product](../../results/integral_first_jet_lifting.md)

## General geometric program and useful examples within KG02

This heading preserves the earlier address for the Chow-coordinate
comparisons. The homogeneous Chow form remains primary. Its paired
factors \([w_i:u_i:v_i]\), with simultaneous ambient symmetries,
recover the full cycle. The projected binary spectral polynomial
\(\mathcal H_\sigma=\prod_i(v_iA-u_iB)^{n_i}\) retains the spectral
marks \([u_i:v_i]\), and \(M_1=-h_1/h_0\) measures its first
coefficient on the translated interior. These are invariants of
both actual balanced and unbalanced sources. The cycle product
identifies the full cycle base with a symmetric power in characteristic
zero. Marked deletion, unmarked subcycle correspondences and collision
fibers retain different data from actual CI pencils and embedded
multiplication. [Chow section geometry](../../arguments/torus/chow_section_spectral_geometry.md) · [Marked Chow boundary](../../arguments/torus/marked_chow_configuration_boundary.md) · [Forgetful geometry](../../arguments/torus/marked_arrangement_forgetful_geometry.md)

The individual [single-orbit multigraded Hilbert lift](../../arguments/torus/single_orbit_hilbert_surface.md) now resolves all occupied weight evaluations on the ten-ray surface and retains graded flat boundary ideals that the cycle can forget. The [free-mark chain tower](../../arguments/torus/free_mark_chain_tower.md) extends auxiliary relative positions and block deletion, while the all-subsets Hilbert configuration model retains collision schemes of marks. Neither identifies a flat embedded union across collisions or a closure of the actual two-equation incidence. This supplies a concrete individual-equation bundle model for the source-rank comparisons below, not a reranking of the remaining STCI strategies.

**Marked test curves and common equations.** The fixed-pencil
construction now gives stable test curves, including compactifications
of explicit auxiliary opens over a hübsch base. The relative residue
character and the Jacobian-span compression record the cycle, and the
weighted residual plane test and shared mate restriction give additional
source-side conditions. The reduced sextic--octic smoothing removes
large collision groups, so one cannot demand them as a necessary
realization stratum. A useful continuation would compare source incidence
or rank constraints at general marks rather than repeat free-moduli
zero counting. The intrinsic joint boundary and actual CI locus remain
open; the log geometry does not independently exclude a singleton.
[Paired marks](../../arguments/torus/marked_pencil_test_curves.md) ·
[Stable pullback](../../arguments/torus/stable_marked_test_curve_pullback.md) ·
[Character and residual tests](../../arguments/torus/marked_character_and_residual_tests.md) ·
[Collision restriction](../../arguments/torus/framed_collision_restrictions.md) ·
[Actual smoothing](../../arguments/torus/actual_collision_smoothing.md).

**Three closure comparisons.** The balanced non-invariant \((8,8)\)
sources cannot be smoothed from reduced translates in the fixed ambient
space, though their Chow cycle has an explicit reduced \((8,8)\) approach.
The exceptional \((4,4)\) cycle fails full Chow inclusion while its
spectrum is a same-degree reduced spectral limit. The unbalanced
\((4,5)\) example fails inclusion even after spectral projection. The
invariant degree tests still distinguish the spectral closure from the
ambient balanced hypersurface, including the strict resultant restriction
in type \((4,b)\) for \(b>4\). Whether other actual balanced sources lie
outside that closure is a narrower realization question. [Embedded and Chow comparisons](../../arguments/torus/actual_ci_chow_deformation_geometry.md) · [Spectral degree tests](../../arguments/torus/spectral_closure_degree_tests.md)

**Actual parameter spaces.** Different actual CI ideals over the same
Chow point can have different CI-to-Chow differentials. The known
distinguishing direction exits the exact translated incidence.
Actual collision families exhibit Tor loss of nilradical jet classes
and an additional layer on reducing the special support. Complete
moving source families at fixed Chow have separate consequences for
the base of the smaller equations and for mates on a pencil.
[Deformation comparison](../../arguments/torus/actual_ci_chow_deformation_geometry.md) · [Relative collision](../../arguments/torus/relative_chow_collision_control.md) · [Complete families](../../arguments/torus/chow_source_parameter_geometry.md)

**Cusps and actual endpoint sections.** The marked cusp detects the
weighted spectral class, and balance is exactly its degree-normalized
triviality. The ordinary source-derived norm exists for actual pairs
and its first jet reads the moment, which can be nonzero.
Fixed-carrier sections, ramification in framed norm coalescence and
actual cuts with their two endpoint frames remain distinct comparisons.
In the \((4,5)\) elliptic-line family a framed transverse third jet
records the correction from the residual cycle \(8L\). Two arcs with
the same moment and canonical special cusp ideal have different defect
lengths five and three on their actual once-linked pieces. These
examples describe what source information a descent retains. [Spectral cusp](../../arguments/torus/spectral_cusp_pole_and_addition.md) · [Source norm](../../arguments/torus/spectral_boundary_modulus.md) · [Cusp and plane sections](../../literature/cuspidal_periods_relative_classes.md) · [Elliptic-line restriction](../../arguments/torus/elliptic_line_carrier_restriction.md) · [Actual residual specializations](../../arguments/torus/elliptic_line_residual_specialization.md)

### Retained complementary source comparisons

- **Whole-cycle sections and linkage.** On an integral carrier regular
  at the supported generic points the fixed-cycle mate kernel is at most
  a line. Generic cofactor divisibility leaves local and global lifting
  conditions. An actual once-link supplies canonical colons, and the
  linked section on a strict graph still needs the conductor correction.
  Actual fixed-carrier examples have punctual errors on their flat
  canonical images. The marked row-transfer criterion is sufficient
  within its hypotheses. [Whole-cycle cofactor](../../results/whole_cycle_cofactor_and_spectral_comparison.md) · [Actual-pair transfers](../../arguments/torus/actual_pair_to_chow_transfers.md)
- **Full limits and marked data.** Invariant limits of the full actual
  ideal preserve the weighted cycle when the stated hypotheses hold.
  Actual sources can have two non-ACM pure hulls with mixed-sign section
  defect. A finite flat transform recovers the trace two-form, and the
  marked-duality comparison distinguishes losing a presentation from
  losing the actual central CI algebra. [Pure-hull controls](../../arguments/torus/intrinsic_limits_linked_rao_defects.md) · [Flat transform](../../arguments/torus/chow_hilbert_source_geometry.md#5-a-flat-transform-retaining-the-actual-degeneration) · [Marked duality](../../arguments/torus/chow_flat_transform_marked_duality.md)
- **Finite data and embedded multiplication.** Actual containing pairs
  can match finite toric boundary and low trace data while having
  residual components outside the translated family. Higher mixed
  moments recover the paired cycle. Embedded multiplication and endpoint
  cyclicity can still vary over that cycle. [Finite-depth controls](../../results/fixed_depth_determinant_incidence.md) · [Paired recovery](../../arguments/torus/residue_moments_and_joint_spectrum.md) · [Embedded source comparison](../../arguments/torus/residue_cycle_and_scheme.md)
- **Attachment and source compatibility.** The tripled-component
  comparison relates intrinsic multiplication, primary conormal torsion
  and thick attachment through two divisors. At multiplicity four,
  nontrivial multiplication divisors can coexist with zero conormal
  torsion. An all-order comparison needs independent multiplication
  and syzygy/Fitting information. [Layerwise attachment](../../arguments/residuals/layerwise_attachment_and_triples.md) · [Actual-pair attachment](../../arguments/local-cohomology/actual_pair_coregularity.md#actual-attachment-equation-modules-are-the-dual-annihilator-layers) · [Residual-corrected filtration](../../arguments/normal-geometry/actual_equation_filtration.md#residual-corrected-r0019-and-the-actual-equation-source)

The [homogeneous endpoint coverage map](../../arguments/torus/chow_homogeneous_endpoint_conversation_coverage.md)
and [literature comparison](../../literature/chow_realization_connections.md)
retain the individual incidence, conductor, framed descent and
compactification results with their hypotheses. Their independent
scope survives the false universal conclusion.
