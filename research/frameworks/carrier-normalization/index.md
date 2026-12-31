---
id: STCI-F-0005
type: framework
title: Carrier normalization, projection, and conductor descent
status: in_use
scope: "#scope"
bridges: "#bridges"
relations:
  - kind: uses
    from: [STCI-R-0200, STCI-R-0202, STCI-R-0203, STCI-R-0204, STCI-R-0205, STCI-R-0206, STCI-R-0207, STCI-R-0212, STCI-R-0214, STCI-R-0215, STCI-R-0216, STCI-R-0218, STCI-R-0219, STCI-R-0220, STCI-R-0224]
    to: [STCI-F-0005]
    at: "#varying-the-carrier-and-the-cut"
  - kind: uses
    from: [STCI-R-0075, STCI-R-0076, STCI-R-0114]
    to: [STCI-F-0005]
    at: "#projection-polarization-and-low-degree-scopes"
  - kind: uses
    from: [STCI-R-0089, STCI-R-0147]
    to: [STCI-F-0005]
    at: "#normalization-and-full-inverse-support"
aliases:
  STCI-Q-0001: "#projection-and-conductor-descent-for-the-three-cartier-singleton-models"
---
# Carrier normalization, projection, and conductor descent

## Scope

This framework studies a fixed integral carrier \(S\subset\mathbf P^3\)
containing the embedded rational quartic
\(C_0=[s^4:s^3t:st^3:t^4]\), and asks whether a second homogeneous
surface cuts out \(C_0\) set-theoretically on it. The decisive data live on
the normalization: the **full reduced inverse support**, its divisor classes,
the actual polarization, and descent across the full conductor. A numerical
class relation upstairs is necessary, but need not descend to an equation on
the nonnormal carrier.

The [fixed embedding and actual-pair test](../../arguments/curve/fixed_quartic_geometry.md#from-the-embedding-to-an-actual-pair)
explain why passing to a factor preserves the existence question and why
equality of cycles alone does not identify a prescribed scheme. Distinguish
a fixed carrier, replacement of that carrier, and a prescribed embedded cut.

The companion developments [carrier descent](carrier_descent.md),
[degree exclusions](degree_exclusions.md), [technical proof interfaces](quartic_proof_interfaces.md),
[normalization and phase comparisons](normalization_conductor_projection.md), and
[open carrier cases](open_carrier_cases.md) collect the geometric orientation,
scoped low-degree exclusions, and remaining interfaces. Proofs remain in
their cited sources. The full-inverse-support and descent questions below remain open outside their covered cases.

## Varying the carrier and the cut

Over an algebraically closed field of characteristic zero,
[R-0204](../../results/unrestricted_pencil_test.md#statement) and
[R-0212](../../results/optimizing_the_socle.md#statement) give an
**equivalence for unrestricted existence**. It suffices and is necessary
to find **one** integral degree-\(a\) carrier smooth off \(C_0\), with
\(H^1(T,\mathcal O_T)=0\) on a smooth projective resolution of its
normalization, satisfying the following test. For all prime curves
\(\Gamma_i\) above \(C_0\), let \(M_i\) be their numerical pullbacks to
\(T\), \(f_i\) their degrees over \(C_0\), \(e_i=v_i(I_{C_0})\) and
\(p=\sum_i f_i e_i\). Require \(a\ge4p\) and
\[
 K\cap\ker L\ne\varnothing,\qquad
 K=\{x_i\ge e_i:\textstyle\sum_i f_i x_i=a/4\},\qquad
 L_{ij}=16 f_i f_j/a-M_i\cdot M_j .
\]
There is no generic regularity assumption on \(C_0\). Starting with an
integral factor \(F\) and opposite equation \(G\), the
[replacement](../../arguments/carriers/general_surfaces_and_deep_jets.md#retaining-a-mate)
\(G^N+DF\) for large \(N\) and general \(D\) changes the scheme and
places the normalized orders of \(F\) in this simplex. In reverse, a
rational kernel ray [gives a mate after scaling](../../results/branch_leading_coefficients.md#recovering-the-equation).
No such surface is known here.

Equivalently, for **every** [auxiliary pencil](../../results/branch_pencil_variation.md#scope)
of independent degree-\(j\) restrictions with matching positive branch
orders \(s_i\), let \(u_i\) count poles of their leading ratio on the
smooth branch model. Put \(\Delta=aj-4\sum f_i s_i\). Require
\[
 V=\sum_i e_i u_i+(a/4-p)\min_i(u_i/f_i)-\Delta\le0.
\]
The [branch bound](../../results/branch_pencil_variation.md#statement)
\(u_i-4f_i\Delta/a\le(Ls)_i\) allows common leading zeros.
Simultaneous approximation on all branches and compact minimization
give one violating pencil if \(K\) misses the kernel. This excludes
these proportions on this carrier. Other proportions may survive.
The [divided first symbol](../../results/normal_symbol_pencil.md)
is a particular pencil, with poles from uncovered fiber zeros.

The [optimization identity](../../results/optimizing_the_socle.md#scope)
already holds with normality off \(C_0\), before imposing irregularity
zero. Independently of the pencil take a nonzero degree-\(d\) restriction
with orders \(n\), \(n/r\in K\) for an integer \(r>0\),
\(\sum f_i n_i\ge2\). Let \(A\) be the length of the intersection of
the reduced quartic with the actual linked residual, of degree \(a(d-r)\).
Then
\[
 \inf_{r,G}\frac{A-4(d-r)}r
 =\min_{x\in K}\max_i\frac{(Lx)_i}{f_i}
 =\sup_{P,Q}\frac{V}{\sum_i f_i s_i}\ge0 .
\]
Positive residual degree may be required. Zero is equivalent to the kernel
test and is attained on the left under the stated vanishing of \(H^1\).
An infimum of zero across different carriers or finitely many successful
pencils does not give existence. Neither argument bounds the witness degrees.

Under [deep changes](../../results/high_order_surface_intersections.md)
of surface, compare the [location of the zeros](../../results/special_multipliers_and_residual_contact.md)
with the [normal derivative on repeated components](../../results/repeated_residual_and_normal_derivative.md).
The [full product condition](../../results/factoring_on_the_full_attachment.md)
has an [interpretation at transverse attachments](../../results/contact_and_the_first_neighborhood.md).
[Successive replacements](../../results/two_successive_surface_replacements.md)
can concentrate contact on a moving curve. Compare changes at
[old singular fibers](../../arguments/carriers/changes_at_old_fibers.md)
and the [family with prescribed singularities](../../results/moving_prescribed_singularities.md).

For a **given pure** \(Z\subset X\) of cycle \(m[C_0]\),
\(m=ab/4\ge2\), Cartier at the generic mark on an integral carrier,
[R-0207](../../results/socle_and_branch_variation.md#statement) needs
neither normality off \(C_0\) nor vanishing irregularity. The socle line
\(S\) and the generic equation's branch orders \(n\) obey
\[
 \deg S-[14-4(a+b)]\ge\max_i(Ln)_i/f_i\ge n^\top Ln/m\ge0.
\]
Zero excess is equivalent to a degree-\(b\) cut on that carrier. It
excludes isolated inverse points as well. Compare the
[least-degree test on a given embedded multiple](../../results/least_surface_socle_bound.md),
which varies the carrier, and the [actual attachment formula](../../results/residual_attachment_and_socle.md).
Given the predecessor on the
surface, use the [product of ideals](../../results/carrier_predecessor.md)
or, when the predecessor ideal is invertible over the relevant
algebra, the [partial normalization and double curve](../../results/partial_normalization_predecessor.md).
The [generic quadric pencil](../../arguments/carriers/branch_conductor_and_pencil.md)
retains the marked local ring and off-curve descent for questions in
a prescribed degree. The proposed [one rational mark variant](../../arguments/carriers/branch_conductor_and_pencil.md#one-rational-mark-and-seven-deleted-points)
changes the pencil and retains the full field \(k(C_0)\).

## Normalization and full inverse support

Let \(\nu:X\to S\) be the finite normalization and put
\(H=\nu^*\mathcal O_S(1)\). The reduced inverse image
\(W=(\nu^{-1}C_0)_{\rm red}\) can have several curve components, components
mapping with degree greater than one, and isolated points. If a mate exists,
its pullback has support exactly \(W\); an isolated point away from those
curves already obstructs it. For curve components \(\Gamma_i\), the pulled
back divisor has the form \(\sum_i n_i\Gamma_i\), with every \(n_i>0\),
and is linearly equivalent to \(bH\). This full-support requirement must
precede any reduction to a preferred branch.

For a fixed carrier, the exact criterion combines positive divisor relations
in \(\mathrm{Cl}(X)\) with the torsion behavior of the section's **full
conductor-unit classes** away from \(C_0\). In particular, nilpotent
conductor structure can impose descent conditions invisible on the reduced
double locus. A class-group relation alone is not a mate. See the
[fixed-carrier conductor criterion](../../results/fixed_carrier_conductor_criterion.md)
and [descent algebra](../../arguments/carriers/conductor_descent_algebra.md).

[Hartshorne–Polini, Proposition 7.1](https://arxiv.org/pdf/1301.3222)
uses an integral surface meeting the marked integral curve in its
singular locus at only finitely many points. A positive multiple of the
curve equals a positive hyperplane multiple in the almost-Cartier class
group exactly when a mate exists. This formulation does not cover a
surface singular along the entire mark. With a mate and generic regularity
along a smooth sole support in characteristic zero, [R-0133](../../results/normalized_sectional_genus_adjunction.md)
identifies the **reduced** inverse mark with that support. It leaves
the full inverse scheme distinct. For this quartic the numerical square
minus the strict square minus the relative canonical intersection is
\(8(g+1)/a-2\ge0\) on the minimal resolution, for normalized sectional
genus \(g\). No Gorenstein normalization is needed.

The [normalized Hodge matrix and local almost-Cartier test R-0114](../../results/normalized_hodge_almost_cartier_monoid.md) now unify fixed-carrier existence whenever the marked generic points are regular. Conductor geometry remains essential to computing the downstairs relations from the normalization; the entirely-thick generic case is outside the almost-Cartier test. The [actual local power–socle theorem](../../arguments/carriers/normal_carrier_symbolic_torsion.md#normality-is-unnecessary-the-actual-almost-cartier-power-theorem) removes normality from the characteristic-zero local defect bounds and all-index-at-most-four exclusion, independently reconstructed on November 23, 2026 at the scope recorded in the linked proof owners. For specified
normal hypersurfaces in arbitrary characteristic, the [normal singleton corollary R-0113](../../results/normal_carrier_hodge_and_exact_index.md) is a Q-Cartier and self-intersection test; realizing its numerical equality on an
actual carrier is separate. For nonnormal surfaces, the full conductor and
normalization map govern descent. Smooth-normalization/full-conductor
comparisons have their own hypotheses and controls in
[carrier conductor–differential comparison](../../arguments/carriers/carrier_conductor_differential_comparison.md).
These statements do not transfer automatically between normal, smooth
normalization, and singular normalization regimes.

For normal carriers over the complex numbers whose entire quadric section is C+R, [the fixed-section comparison R-0168](../../results/fixed_quadric_symbolic_growth.md) computes the sharp maximal symbolic slope at prescribed first layer and the exact reduced-attachment indices. [R-0169](../../results/fixed_quadric_residual_jacobian.md) excludes every normal lift over a dense open of residuals for a>=5 by a finite weighted Jacobian condition. The exceptional special residuals and their simultaneous index realization, not the generic lift, are the remaining issue in this sector.

In characteristic different from two, on a sign-preserved carrier the
[one-sign-eigen-generator norm argument](../../arguments/torus/sign_symmetry_and_actual_sources.md)
puts every entire translated mate vector in the first-moment kernel,
including entirely-thick generic support. In characteristic zero, every
actual translated-cycle pair also supplies an
[ordinary product of norms](../../arguments/torus/spectral_boundary_modulus.md#2-an-actual-carrier-relation-supplies-an-ordinary-norm)
with divisor \(4(D_\sigma-m[0])\). Normalization of hyperplane curves
handles nonnormal carriers, and row replacement avoids the pencil
base lines. The aggregate first jet is \(-4M_1=-2\Theta(F,G)\).
[STCI-R-0089](../../results/quartic_quintic_nonzero_first_moment.md)
has an integral quartic carrier regular at the generic support points
and first norm jet \(-4\). Ordinary principality therefore holds even
when the actual source has a nonzero marked cusp class. On this specific
carrier the entire translated mate monoid is the ray of multiples of
\((3,2)\). The residual quartic in the negative spectral quadric intersects the
lighter support at ten simple smooth carrier points. Restricting a
degree-\(b\) mate to that residual gives \(4b=10s\), with \(s\) the
lighter multiplicity.
[All mate degrees on the quartic](../../results/quartic_quintic_nonzero_first_moment.md#all-mate-degrees-on-this-quartic)

On the displayed quintic \(G\), the Picard group of a smooth cubic in
the endpoint plane pencil forces the weight ratio \(3:2\) in characteristic
zero. On every quintic generator \(G+LF\) of that ideal in characteristic
different from two, contact at the shared endpoints excludes a singleton
mate. Section division then gives all entire translated mates as powers of
\(F\) up to scalar and a multiple of the quintic.
[Plane cubic proof](../../arguments/torus/quintic_mate_plane_cubic.md)
· [Endpoint contact and section division](../../arguments/torus/quintic_mate_family.md#varying-the-quintic-generator-of-the-same-complete-intersection)

In characteristic zero every proper \((4,5)\) CI with entire translated
cycle is a simultaneous diagonal translate of this ideal. Thus every
realizing quartic has precisely the degree-\(5j\) restrictions \(cG^j\),
and every quintic generator has precisely the degree-\(4j\) restrictions
\(cF^j\), in the transported coordinates, with \(j\ge1,\ c\ne0\).
For the fixed opposite pair \(C_\pm=[s^4:s^3t:st^3:\pm t^4]\), the quintics through both curves
admitting a quartic mate with entire translated cycle are exactly
\(cG_\lambda^\varepsilon+LF_\lambda^\varepsilon\), where \(\lambda,c\ne0\),
\(L\) is linear, and \(\varepsilon=\pm1\) acts by \(w\mapsto\varepsilon w\)
to choose the heavier curve.
Indeed every transported quintic generator contains just its two marked
curves among the translates. [Classification of both generators](../../results/quartic_quintic_ideal_fiber.md#statement)
· [The translates on each generator](../../arguments/torus/quintic_mate_family.md#two-opposite-realizations-in-one-pencil)

In the pencil \(G_\kappa\) through the opposite pair, exactly
\(\kappa=\pm1\) admit entire translated mates in characteristic different
from two. In the mixed family \(G_\kappa+LF\) in characteristic zero,
the quartic-mate locus is \(\kappa=1\) with arbitrary \(L\), together with
\((\kappa,L)=(-1,0)\). On the remaining special members with \(L\ne0\)
the first possible mate degree is eight and existence is open.
[Mixed quintic family](../../arguments/torus/quintic_mate_family.md#quartic-mates-in-the-mixed-family)

## Projection, polarization, and low-degree scopes

A normalized model only becomes a carrier after choosing four sections of
its polarization that restrict to the prescribed embedded \(C_0\). They must
produce a basepoint-free finite birational map onto an integral hypersurface,
and the full reduced inverse support must be the intended curve or curves.
Even then, an upstairs divisor needs actual conductor descent. Thus projection
admissibility, inverse-support control, and conductor descent are separate
stages. The [Cartier singleton models](#projection-and-conductor-descent-for-the-three-cartier-singleton-models)
are a restricted necessary classification, not existence results.

For **sole support on \(C_0\)** in characteristic zero, the integral
quartic-carrier exclusion holds in every mate degree. In degrees five
and six there are exclusions in every mate degree on specified families
and separate results for particular bidegrees, including \((5,8)\) and
\((6,6)\). A special-projection certificate can give a second proof for
carriers already covered by a normalization theorem. The general sextic case remains open. The general quintic case is not
independently closed by these repository proofs, although a December 21
preprint claims its complete exclusion. [Carrier-degree and mate-degree coverage](degree_exclusions.md)

**All-degree normal replacement (independently reconstructed on November 23, 2026 at the scope recorded in the linked proof owner).**
Over an algebraically closed field of characteristic zero, for any actual sole-supported pair of degrees \(a\le b\), the [normal-replacement theorem](../../arguments/carriers/normal_carrier_divisor_geometry.md#47-unequal-degree-pairs-can-acquire-an-actual-normal-carrier) gives a general normal integral \(K_b\in kG_b+F_aH^0(\mathcal O(b-a))\) defining the same CI with \(F_a\) exactly when the generic transverse embedding dimension is at most one. Equal degrees are included without a degree restriction. All hypothetical \((5,b)\) pairs satisfy the condition, even with a nonnormal quintic. The moving-root analysis gives \(R=m=ab/4\) and minimal mate degree \(a\) whenever the moving first-symbol divisor is nonempty; this is automatic for \(a<b\) with a nonzero smaller symbol, or for an equal-degree pencil with linearly independent symbols. Thus all general \((5,4n)\) replacements have \(R=5n\). These often automatic indices cannot be used alone to exclude the pair. In equal degrees a rank-one symbol pencil has a unique entirely order-at-least-two member and still has normal general members. Both originally thick is the precise case outside the replacement theorem for the fixed CI.

The stronger [complete-intersection Picard saturation](../../arguments/carriers/normal_carrier_divisor_geometry.md#3-exact-exponent-and-minimal-mate-once-the-boundary-is-reached) gives minimal mate multiplicity `R`, least mate degree `eR/a`, and `a | eR`, including in positive characteristic for fixed normal carriers. Thus on every normal degree-`4n` carrier with a quintic mate one already has `R=5n`; the moving-root theorem adds attainment at individual simple roots, and minimality for arbitrary degrees when they occur. Flat Lefschetz does not assert absence of Weil torsion.

The [fixed-defect theorem](../../arguments/carriers/normal_carrier_divisor_geometry.md#the-exact-defect-budget-is-concentrated-at-common-singularities) identifies the support of the actual top-socle divisor with the common first-symbol divisor, independent of moving-root existence. The [reduced-gcd test RG1](../../arguments/carriers/normal_carrier_divisor_geometry.md#reduced-common-first-normal-divisor-a-uniform-marked-ade-and-rank-test) extracts the universal local ADE and global duality/rank mechanism from the sextic proof, and gives the RG2 congruence \(\gcd_{\varpi\mid m}(\varpi-1)\mid4(a+b)-14\), with the gcd over prime divisors. It forces a nonreduced common first-normal divisor in the hypothetical generically curvilinear \((14,14)\) case as well as the prime-\(1\bmod4\) cases. The fixed-defect and RG1 extensions are covered by the scoped independent reconstruction recorded in their proof owner. The precise scopes, remaining strata and arithmetic factor thresholds are in the [degree-exclusion synthesis](degree_exclusions.md#normal-carrier-replacement-across-unequal-defining-degrees).

**Shared singularities.** [Ellia's primitive theorem](../../literature/README.md#ellia)
restricts the degrees of an everywhere primitive rational-quartic
intersection. For the fixed embedding in characteristic zero,
[the polar cut including its finite correction](../../results/shared_singularity.md)
rules out that possibility in all degrees. If some first symbol is
nonzero, the two equations have a finite nonempty common singular
locus on the quartic. The normal replacement above retains the
underlying ideal in this case. If both first symbols vanish identically,
one can instead change the scheme by the
[power construction](../../arguments/carriers/general_surfaces_and_deep_jets.md#retaining-a-mate).

For degree five, the [December 21 preprint](../../literature/quintic_preprint_comparison.md)
claims all-mate exclusion for every integral quintic. The following
coverage concerns the repository's independently established proofs, not
the absence of a broader external claim. Full preprint verification
remains outstanding.
[Gorenstein-normalized nonnormal quintics](../../arguments/carriers/quintic_gorenstein_normalizations.md)
are excluded in **every mate degree**. For toric normalizations the
[combined route R-0075](../../results/toric_quintic_carrier_exclusion.md#review)
claims the same scope, with review pending. The single-center computation
and specialized identities have narrower coverage.
The normal [globally ADE quintic theorem](../../arguments/carriers/quintic_octic_ade_cover_and_triple.md)
excludes the specified \((5,8)\) case,
not every normal quintic mate.
The [all-degree normal-carrier index/Hodge criterion](../../arguments/carriers/normal_carrier_divisor_geometry.md)
gives necessary exact-index spectra for **any**
mate degree on a normal quintic; it is not
a classification of all normal quintics.
Non-Gorenstein, non-toric quintic normalizations
remain among the [open cases](open_carrier_cases.md).

For degree six, the [two-lift norm theorem](../../arguments/linkage/two_lift_sextic_exclusion.md)
and eligible [one-lift conormal theorem](../../arguments/linkage/one_lift_sextic_conormal_exclusion.md)
exclude **all mate degrees in their carrier sectors**;
the [split-cone conductor and thick-sextic constraints](../../arguments/carriers/split_sextic_conductor_and_contact.md)
and [fixed-sextic all-mate valuation theorem](../../results/ci_fixed_sextic_jet_rigidity.md)
cover further sectors. Separately, **every hypothetical
\((6,6)\) pair** admits the [normal general-pencil
reduction](../../arguments/carriers/sextic_pair_reduction.md),
with an index-nine cyclic cover and strong
ADE/higher-contact restrictions. This does
not yield a general normal sextic for a
fixed \((6,b)\) pair with \(b\ne6\).
The [remaining sextic strata](open_carrier_cases.md)
are not retired by the pair-specific theorem.

The elliptic double-inverse construction supplies actual quadratic sections
and a finite birational octic example. A length-twelve zero
scheme tests full support on every smooth basepoint-free fiber of the
five-parameter construction. The characteristic-zero search excludes one
entire parameter line at this support test. For the rest of the family, a
birational fiber with full inverse support and an actual descending power
are still needed to produce a mate. See the
[elliptic carrier case and power test](open_carrier_cases.md#full-inverse-support-in-the-elliptic-construction).
The [actual contact and spectral comparison](../../arguments/carriers/elliptic_contact_and_spectral_comparison.md)
retains every \(g=\operatorname{length}(Z\cap E)\in\{0,\ldots,4\}\):
the vertical divisor has degree \(12+g\), while the horizontal trace
conductor has degree \(4-g\). Only under saturation of the **actual**
first relation kernel do four necessary mate degrees follow. The fixed
elliptic marking prevents target sign symmetry throughout the birational
locus, so the sign-preserved-carrier argument does not exclude this
family. Full support, full-conductor descent and actual homogeneous
source membership remain separate requirements.
The [conjugate octic sources](../../arguments/carriers/elliptic_conjugate_sources.md)
give an actual \((8,8)\) comparison with generic multiplicity four
and residual degree \(48\). Their primary closure need not equal
the saturation of the sum with a hypothetical mate. In the saturated
sector the equation-source coefficients have degrees \(12+g\) and
\(4b-20+g\), with exact cancellation poles along \(V\).
Since \(Q_0^b\) is a global normalized section for every degree,
a valuation bound depending only on that normalization and polarization
cannot exclude the family; the actual subalgebra or conductor must enter.

Two reviewed tools are the [Milnor negative-index budget](../../arguments/carriers/milnor_negative_index_budget.md), which charges certified moving singularities even in the presence of non-Du-Val points, and the [ordinary multiple-point Cartier test](../../arguments/carriers/ordinary_point_cartier_picard_test.md), which is exact locally for smooth exceptional conics and cubics. The former bounds available singularities, while the latter tests an actual marked divisor class. Neither supplies a global mate.

For the transferred nonnormal sextic frontier, the [normalized sectional-genus adjunction identity](../../results/normalized_sectional_genus_adjunction.md) controls the marked discrepancy and square gap, and the [normalization adjunction argument](../../arguments/carriers/normalization_sectional_genus_adjunction.md) gives the genus-one del Pezzo, genus-two conic, and genus-three adjoint-map reductions. The [actual ramification divisibility](../../results/normalized_cartier_pencil_ramification.md), [residual inverse-support length](../../results/anticanonical_residual_inverse_support.md), and [off-diagonal coincidence bound](../../results/off_diagonal_coincidence_bound.md) give reusable local and geometric tests. The nonnormal special-fiber problem remains open; the remaining genus-three lanes are not classified.

## Boundary valuations as a mate-degree obstruction

The [fixed-sextic rigidity theorem](../../results/ci_fixed_sextic_jet_rigidity.md) provides a different necessary test from divisor-class and conductor descent. On an affine normalization chart, the restriction of a degree-\(b\) mate factors as \(g=Q^nP\), with \(Q\) defining the marked preimage and \(P\) regular. Boundary divisorial valuations constrain the pole budget of \(g\); when no nonzero regular \(P\) can have positive order at every selected boundary, they bound \(n\) linearly in \(b\). A separate generic-local calculation converts that bound into a lower bound for residual degree.

For the **displayed sextic only**, three boundary valuations give \(n\le\lfloor b/2\rfloor\) for every mate degree and hence positive residual degree for every proper mate containing \(C_0\). The [conditional criterion](../../results/ci_fixed_sextic_jet_rigidity.md#conditional-interface-for-other-carriers) is not known for other carriers. Unlike a conductor descent obstruction, it can exclude mates before testing whether a putative upstairs section descends. It does **not** replace the full inverse-support, polarization, or descent tests for a construction. The next generalization question is whether a geometrically defined carrier class admits the required global divisibility, pole budgets, and boundary nonpositivity; see [open cases](open_carrier_cases.md#boundary-valuation-generalization).

## Quadratic-cover exclusions and the remaining one-lift sector

In characteristic zero, use the fixed smooth cover
\(X:z^2=r=2x_1x_2-x_0x_3\). Splitting of an integral carrier in this
cover forces an even degree and a norm expression \(F=P^2-rQ^2\).
The [split-carrier conductor calculation](../../arguments/linkage/split_carrier_norm_and_conductor.md#split-carrier-the-conductor-is-an-actual-complete-intersection)
identifies the conductor scheme with \((P,Q,G)\) **in the one-lift case
\(Q|_{C_0}\ne0\)**; the conjugate-branch intersection is then
\((P,zQ,G)\). The latter includes the extra endpoint attachment and is
not the conductor scheme. In the two-lift case these equations do not
present the finite separated-branch conductor; the general attachment
formula on the branch is \(I_{W\cap W',W}=z\mathfrak c\).

For an integral sextic with \(\deg P=3\), \(\deg Q=2\) and
\(P|_{C_0}=Q|_{C_0}=0\), the signed cubic contains both reduced lifts.
The [two-lift exclusion](../../arguments/linkage/two_lift_sextic_residual_rulings.md#normalizing-the-doubled-marked-ruling)
rules out every mate degree, without normality of the signed surface.
The proof uses its polarized intersection geometry and exhausts the two
residual ruling fibers, including their doubled and nonnormal cases.

If the signed cubic contains just one lift \(D\), the
[conormal budget](../../arguments/linkage/one_lift_sextic_conormal_exclusion.md#one-lift-sextics-the-conormal-zero-budget)
excludes every mate when it is smooth or Du Val along \(D\).
The [unique generically singular signed cubic](../../arguments/linkage/signed_cubic_normalization_and_cartier_defect.md)
has normalization \(\mathbb F_2\), hyperplane class \(E+4f\), and two
full inverse sections of class \(E+2f\); their classes exclude every
mate as well. The surviving one-lift surface is therefore generically
regular along \(D\) and non-Du-Val somewhere on it. The symbolic-layer
proof requires an actual proper sole-support mate and Cohen–Macaulayness,
which the signed hypersurface supplies; it needs no normality along \(D\).
Every such survivor has common-derivative-zero length
\(g\in\{5,6,8\}\), with total intrinsic defect respectively
\(1/3,4/3,10/3\). A nonzero degree-six derivative gives \(g=5\) or
\(6\); if it vanishes identically, generic regularity forces \(g=8\).
Some local least-principal-symbolic-power index is divisible by three.
These are necessary strata, not exclusions of those strata.

These closures concern a fixed auxiliary cover. The
[cover-choice theorem](../../arguments/linkage/quadratic_cover_choice.md)
makes every integral carrier of degree greater than two nonsplit in a
general cover of the specified pencil. This theorem and the unique
singular-cubic normalization exclusion hold in every characteristic
different from two; the Du Val/K3 exclusions above remain characteristic
zero. In the characteristic-zero conductor application, both the moment
and all-minors bounds apply in the chosen cover. At a smooth-transverse
endpoint the capacity is already fixed at \(n(n-1)\) for all allowed
covers, where \(n=ab/4\); even one such endpoint defeats the displayed
scalar postulation comparison. If the smaller carrier is smooth at both
endpoints, the [conormal slopes](../../arguments/linkage/conductor_on_a_smooth_carrier.md#the-two-fixed-endpoints-leave-at-most-one-common-parameter)
isolate at most one candidate for a scalar deficit in degree at least
six and at most two in degree five. Higher jets at those choices, or
the full lattice at a singular endpoint, can still affect the outcome. The
[local/global interface](../global-equation-realization/projection_and_liaison.md#embedded-conductor-and-ambient-equations)
records this remaining gap. No general sextic exclusion or stronger
minimum defining degree follows.

For the distinct [one-point osculating cover](../../arguments/linkage/conductor_on_a_smooth_carrier.md#exact-length-at-the-moving-osculating-point),
the exact scalar comparison fails on every generically regular smaller
carrier, including every integral quintic. Its surviving test concerns
the kernel on actual homogeneous forms; this does not close the
fixed-endpoint candidates, singular lattices or normalization-descent
questions just described.

## First-graph geometry of the normalization branches

The [singularity and exceptional-cut comparison](../../arguments/carriers/singularities_and_exceptional_cuts.md)
separates the accepted shared-point result from the proposed local period
and strict-transform tests. Two routes to the latter use either an
integral **whole scheme cut** or a coprime full generic ordinary initial
CI with an actual first kernel line subbundle. Their common rank argument
does not extend all the additional integral-cut conclusions.

The [normalized branch matrix and principalization theorem](../../arguments/carriers/numerical_surface_pullback.md#branch-valuations-and-the-actual-first-blowup) supplies a common first test of generically thick carriers: decompose the marked-ideal Hodge gap into branch imbalance and exceptional energy. No-vertical singleton or single-root carriers are excluded in every degree; exactly two no-vertical inverse branches force numerical intersection and normalization-index restrictions. The [ruling cluster divisibility](../../arguments/carriers/numerical_surface_pullback.md#cartier-test-divisors-and-the-degree-three-per-order-boundary) extends both split-sextic rows to every degree-three-per-order boundary with two degree-one inverse branches, excluding Cartier low branches and forcing the same two partition patterns scaled by the order. At an arbitrary vertical point, the branchwise excess must supply the actual exceptional correction. These new deductions connect the normalization relation lattice to the reduced-support first graph; they do not identify it with the full-ideal Rees data or eliminate off-support conductor descent. The scoped correctness reconstruction of November 23, 2026 is recorded at the linked proof owners.

The [strict-carrier and finite-graph comparisons](../residual-construction/index.md#strict-carrier-compression-and-marked-finite-transfer)
retain the exact hypotheses and consequences of ample Picard compression,
the pointwise resultant and marked modification, and SC6. For carrier
normalization, the key distinction is between local Cartier index on the
image, actual conormal modification on the graph, and descent of an
image mate to the original projective equations. The five necessary
primitive graph order pairs are not a classification of primitive
structures on the original quartic.

## Distinct sextic directions

The [sextic incidence comparison](../../arguments/carriers/sextic_incidence.md)
distinguishes the accepted residual gcd bound, provisional direction
reductions and exceptional rank conditions from tests on a single carrier
or a fixed limit. The older sextic investigation concerns a **split first normal cone**:
two distinct first-normal sections, rather than splitting in the auxiliary
quadratic cover. Its fixed ramified specimen is excluded, while a different
one-parameter line remains for normalization and conductor analysis.
No equivalence with quadratic-cover splitting has been proved, so the
new two-lift exclusion does not close this frontier. Keep the explicit
[first-normal-cone question](open_carrier_cases.md#sextic-carriers-with-split-first-normal-cone)
and the ADE quintic-octic problem separate.

## Connections to other frameworks

The [spectral partial normalization](../../arguments/torus/spectral_carrier_genus_and_limits.md#the-relative-image-and-its-exact-base-change-defect) keeps only the first gap of the toric quartic carrier and makes its family correction explicit. This tests the weighted Chow representative, not the full inverse-support or conductor conditions for a mate on its original carrier. See the [restriction comparison](../../arguments/torus/actual_pair_to_chow_transfers.md) for when these uses of descent connect.

This normalization lens interfaces with
[formal normal geometry](../formal-normal-geometry/index.md), which records
infinitesimal and simultaneous-realization constraints along \(C_0\), and
[spectral roots](../spectral-roots/index.md), which organizes genus-one
pushforward and Picard-torsion constructions. Formal compatibility, spectral
sections, and normalized divisor data can each be present without producing
an actual ambient mate: projection, full inverse support, and conductor
descent still have to be checked.

## Bridges

- For a specified carrier, compute the full inverse support, its positive
  divisor-relation lattice, and the conductor-unit map; establish descent of
  an actual section, not only a numerical or reduced-support condition.
- For each proposed normalized source, verify the chosen polarization,
  four-coordinate projection, integral hypersurface image, and full inverse
  support before applying a mate criterion.
- For the three Cartier singleton models, determine whether any admissible
  projection survives both full inverse-support and actual conductor-unit
  descent. The exact open question is preserved below as STCI-Q-0001.
- Keep the toric quintic, elliptic, ADE, first-normal-cone and quadratic-cover interfaces separate
  unless a proved map identifies their normalization and conductor data.

## Projection and conductor descent for the three Cartier singleton models

**Question.** For the fixed \(C_0\), can any of the three necessary normalization/polarization models in [STCI-R-0002](../../results/cartier_singleton_lift.md) occur as an actual integral carrier with **full singleton inverse support** and a set-theoretic mate?

The remaining necessary work includes admissible four-coordinate projections, full inverse-image support, and actual conductor-unit descent. A model's appearance in the classification is **not** an existence result. The question is restricted to the Cartier, singleton, degree-one lift hypotheses; other lifts remain outside this classification.

[STCI-R-0004](../../results/projection_phase_reduction.md) reduces these admissible families to constructible phase images and torsion-coset questions, but does not compute those images or cosets.

The [singular-normalization and cone polarization argument](https://github.com/markluxton1/STCI/blob/a69956b9a4d4c0c1a7a5c23ce6442885e6fcef2d/research/notes/2026-10-14-generalization-cartier-lift-independent-audit.md) retains the minimal-degree classification proof, cone Picard calculation and downstairs Cartier consequence. The proposed projection and descent decision procedures have not been executed on these families.

## Literature

Use the shared accounts of [carrier surfaces and divisor classes](../../literature/README.md#carrier-surfaces-divisor-classes-and-blowups)
and [known exclusions for the smooth rational quartic](../../literature/README.md#the-smooth-rational-quartic-and-its-known-exclusions)
for exact external hypotheses and source boundaries.


### Quartic-carrier proof interfaces by mechanism

- [Quartic carrier lanes and genus-one algebra](quartic_carrier_six_lanes_and_genus_one.md)
- [Trisecant contradictions and alternative proof routes](quartic_carrier_trisecant_and_proof_routes.md)
- [Veronese projections and genus-zero normalization](quartic_carrier_veronese_and_genus_zero.md)
- [Genus-one ribbon nets and normalization restrictions](quartic_carrier_genus_one_and_ribbon_nets.md)
- [Genus-two bisections and conductor geometry](quartic_carrier_genus_two_conductor.md)
- [Trisecant carrier ideals and discriminant boundary](quartic_carrier_trisecant_discriminant.md)

These are distinct proof mechanisms, not interchangeable exclusions. The [original technical section addresses](quartic_proof_interfaces.md) remain available for older citations; consult the focused developments for their exact hypotheses and full arguments.


### Normalization and conductor topics

- [Fixed carriers, Cartier models, and admissible projections](fixed_carrier_and_cartier_projection.md)
- [Projection pairings and conductor descent failures](projection_pairings_and_conductor_failures.md)
- [Cubic and conic conductor schemes](cubic_and_conic_conductor_schemes.md)
- [Quintic carrier support and A4 conductor contact](quintic_carriers_and_a4_contact.md)
- [Cartier indices, normal socles, and sextic applications](cartier_indices_and_sextic_applications.md)

Projection admissibility, full inverse support, and conductor-unit descent are separate tests. The [original normalization section addresses](normalization_conductor_projection.md) remain navigable.

### Contact tests on actual marked normalizations

The [Cartier-index comparison](../../arguments/carriers/quintic_conormal_and_factor_geometry.md#the-conormal-defect-of-a-marked-cartier-multiple) bounds the degree of the conormal direction plus its rank-drop divisor, without assuming a smooth normalization along the marked curve. The residual gap is to compute those quantities on surviving actual carriers, rather than infer them from the polarization. On the [endpoint V5 correspondence](../../arguments/residuals/blowup_residual_geometry.md#a-conductor-requirement-on-the-endpoint-carriers), a generically regular integral component with smooth inverse normalization needs specified excess from nonsmooth conductor contacts. That requirement does not decide those contacts or cover interior equality slopes with a common conic.
