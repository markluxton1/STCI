# Open carrier, projection, and conductor cases

## Exceptional fixed quadric residuals

For a>=5, [R-0169](../../results/fixed_quadric_residual_jacobian.md) excludes every normal lift over a dense open of smooth transverse R in quadric cuts C+R. The remaining problem in this normal order-one sector is whether a **special** residual with a permitted weighted divisor class has an actual lift attaining the Hodge target. [R-0168](../../results/fixed_quadric_symbolic_growth.md) excludes some first-layer strata via visible smooth contacts and shows that finite low-order prefixes cannot determine the slope uniformly in degree. Singular residuals, higher quadric multiplicity and nonnormal lifts require separate arguments; no all-degree carrier exclusion follows.

## Boundary-valuation generalization

The [fixed-sextic all-degree theorem](../../results/ci_fixed_sextic_jet_rigidity.md) proves a positive residual-degree bound on one explicit integral sextic by working on an affine chart of its normalization. The open question is **not** to repeat its degree-by-degree jet calculations on more specimens. It is to identify a geometrically defined class of carriers for which the [conditional boundary criterion](../../results/ci_fixed_sextic_jet_rigidity.md#conditional-interface-for-other-carriers) can be checked uniformly: (i) a globally principal marked preimage and actual factorization \(g=Q^nP\), (ii) boundary valuations with controlled degree-dependent poles, and (iii) no nonzero regular \(P\) with strictly positive order at all selected boundaries. The generic intersection multiplicity and residual-degree inequality must then be established separately.

**Decision gate:** first determine whether a proposed carrier class satisfies these hypotheses, or identify a structural counterexample. Only then pursue mate-degree computations. This is a proposed investigation, not an assertion that the split-sextic, ADE, quintic, or elliptic cases satisfy the criterion. Keep conductor descent and full inverse support as independent requirements.

## Sextic carriers with split first normal cone

Fix \(C_0\) over an algebraically closed field of characteristic zero.
Here splitting means splitting of the first normal cone; no equivalence
with splitting in the [fixed quadratic cover](index.md#quadratic-cover-exclusions-and-the-remaining-one-lift-sector)
is established. That cover's exclusions do not retire this question.
Consider an integral sextic of exact normal order two whose first exceptional
divisor is the reduced sum of two distinct integral, content-free sections
with no vertical component. A hypothetical sole-support mate must pass the
[split numerical and first-normal reductions](../../arguments/carriers/split_sextic_conductor_and_contact.md#p-041-torsion-corrected-sharpening-of-the-surviving-split-sextics).
Keep the \([4]\) and \([2,2]\) strata separate. The [all-order branch/first-graph theorem](../../arguments/carriers/numerical_surface_pullback.md#cartier-test-divisors-and-the-degree-three-per-order-boundary) now explains why these are the two low-slope classes on the entire degree-\(3p\) no-vertical two-degree-one-branch boundary. A single horizontal root without vertical content is excluded in every degree, and for arbitrary vertical fibers the branchwise excess must pay for the exceptional correction. Review these general deductions before applying them to a surviving sextic source; non-Cartier corrections and full descent are still necessary. No additional exclusion of the specified one-parameter line is claimed.
The [fixed ramified first-normal specimen](../../arguments/residuals/quasiprimitive_residual_cycles.md#proved-the-fixed-p-041-boundary-normal-form-has-no-stci-carrier)
has an all-mate exclusion from higher jets. In the \(d=1,[2,2]\) family
with both residual ruling roots totally ramified and the two low evaluation
zeros at their preimages, the [full higher-jet reduction](../../arguments/carriers/split_sextic_two_ramified_roots.md#result-and-scope)
leaves a necessary one-parameter line. The remaining [normalization and conductor comparison](../../arguments/carriers/split_sextic_two_ramified_roots.md#surviving-line-and-continuation-requirements)
requires numerical branch intersections, including exceptional parameter values. Integrality, mate
descent and sole support still require separate checks. The
[nonramified charts for partition 4](../../arguments/residuals/quasiprimitive_residual_cycles.md#2026-10-05-split4-nonramified)
and [a further chart for partition 2,2](../../arguments/residuals/quasiprimitive_residual_cycles.md#an-additional-22-chart-for-continuation)
retain their own higher-order lifting and conductor tests.

The [mixed-order singleton analysis](../../arguments/carriers/sextic_exceptional_order_histories.md) applies without normality, but only to exact orders \((1,2)\) in type \((6,6)\). The residual ruling through the mixed agreement point forces a singularity on the order-one carrier; in the degree-three defect row it is doubled. This is not the same as imposing the general-pencil ADE hypothesis below.

## Higher contact in the ADE (6,6) triple orbits

Use the [complete triple classification and actual sextic spaces](../../arguments/carriers/sextic_ade_reduction.md#three-remaining-primitive-triple-orbits),
retaining all 27 dimensions, including the seven directions beyond
quartic-source multiples. Proper cubic-contact pencils exist for all
three triples. Their source dimensions and first determinant images now
have an [intrinsic proof](../../arguments/carriers/sextic_triple_intrinsic_contact.md),
including the source dimensions in every degree at least four and full
determinant images for \(a,b\ge5\) with \(a+b\ge11\). These statements
do not impose the later contact equations. The [uniform fourth-coefficient
test](../../arguments/carriers/sextic_ade_reduction.md#sharp-length-five-for-pencils-with-a-quadric-divisible-member)
gives a sharp length bound of five for proper pencils with a first-order
member and dependent quadric restrictions. Continue the length-nine test
on pencils with independent quadric restrictions. For a proper pair,
length nine exhausts degree 36. The triple reduction uses the general-pencil
ADE hypothesis. The [singularity and cover comparison](#compatibility-of-the-normal-sextic-cyclic-cover)
applies to the general normal carrier.

<a id="the-remaining-toric-quintic-m-locus"></a>

## Non-toric, non-Gorenstein quintic normalizations

The [December 21 preprint](../../literature/quintic_preprint_comparison.md)
claims complete exclusion of quintic carriers, including these remaining
independent-proof sectors. The question below retains its value as a
comparison of conductor and inverse-support mechanisms, not a claim of
an unaddressed case in the preprint; check its proof before pursuing a
duplicate exclusion.

The [toric center proof](../../arguments/carriers/quintic_toric_center_incidence.md)
excludes all toric normalizations of quintic carriers for the fixed quartic
in characteristic zero. The repository’s independent inverse-support proof does not yet cover
non-toric, non-Gorenstein normalizations.

## Full inverse support in the elliptic construction

Use the
[five-parameter quadratic sections](../../arguments/carriers/elliptic_double_inverse_construction.md).
On every smooth basepoint-free fiber, a Cartier zero scheme of length twelve
on the residual divisor tests full inverse support. All of it must lie
set-theoretically on the marked elliptic curve. Equivalently the augmented
matrix in the [support criterion](../../arguments/carriers/elliptic_double_inverse_construction.md#a-length-twelve-scheme-testing-every-basepoint-free-fiber)
must have rank 613. The original member has all twelve units of length off
the elliptic curve.

On the characteristic-zero line with \(\mu=2\) and
\(\rho_0=\rho_1=\rho_3=0\), meeting the marked elliptic curve restricts
the length-twelve scheme to six geometric parameter values. Each is
basepoint-free and has an extra inverse point, which excludes every mate
degree on this line. The remaining question is whether a smooth
basepoint-free birational fiber elsewhere in the family passes the support
test and has a pure power descending to an actual homogeneous equation.
[Equation-search investigation](../../investigations/stci-equation-search/index.md#findings).

## Compatibility of the normal sextic cyclic cover

Start with a hypothetical characteristic-zero sextic pair having sole reduced
support C0. The [selected sextic checkpoint](../../arguments/carriers/sextic_pair_reduction.md) already
constructs the normal order-three cover and computes its necessary invariants,
including \(K_Y^2=72\) and profile-dependent Euler characteristic and lower
irregularity bounds. An additional compatibility remains to be established with the index-nine local classes, polarization and
three defect profiles, or construct such data. Under the additional general-pencil
ADE hypothesis, use the [three surviving primitive-triple orbits](../../arguments/carriers/sextic_ade_reduction.md#sextic-pairs-with-an-ade-pencil-carrier)
and the [remaining higher-contact locus](#higher-contact-in-the-ade-66-triple-orbits).
Distinguish the normal covering surface from a resolution when applying
smooth-surface inequalities. No contradictory upper bound is currently
proved.
