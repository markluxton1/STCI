# Universal first moment: exact proof boundary

**Status.** Universal first-moment vanishing (UM1) is false in
characteristic zero. An [actual quartic–quintic CI](../../results/quartic_quintic_nonzero_first_moment.md)
has entire cycle \(3[C_+]+2[C_-]\) at spectral marks \(1,-1\) and \(M_1=1\).
The positive results below keep their stated source hypotheses.
The unrestricted sole-support STCI problem remains open.
The [proposed sign interpolation](orbit_positive_summand_bound.md#the-provisional-sign-comparison)
has local overlap hypotheses and remains provisional. See also the
[comparison of actual cycles and projected tests](paired_cycle_recognition.md).

The independently reviewed November 23 polar comparison remains a
source-recovery result. On spectrally separated support the paired
data \(H=\prod_i(A-\xi_iB)^{n_i}\) and
\(K=\sum_i(n_i/u_i)H/(A-\xi_iB)\) recover the full marks and weights
from the simple-pole residues of \(K/H\). With a shared spectral mark
they retain only the summed reciprocal coefficient and need higher
polar data. The first opposite-polar syzygy is Euler's identity.
Under full source support, localization and CM saturation give the
opposite polar chain from the plus chain and spectral membership.
The counterexample therefore satisfies the polar compatibility.
[Paired polar comparison](spectral_interpolation_and_polar_saturation.md)

For scoped retrieval of this account, choose the relevant topic: [The target and single-support question](#the-target-and-single-support-question); [Established balance mechanisms](#established-balance-mechanisms); [Residual quartic and marked Rao-socle coverage](#residual-quartic-and-marked-rao-socle-coverage); [Chow fiber and full-support recognition](#chow-fiber-and-full-support-recognition).

## Target and proved coverage

### The target and single-support question

For a proper homogeneous pair \(F_a,G_b\) with entire fundamental cycle
\[
 [V(F,G)]=\sum_i n_i[C_{u_i,v_i}],\qquad
 C_{u,v}=[s^4:s^3t:ust^3:vt^4],\qquad
 4\sum_i n_i=ab,
\]
write \(\sigma=\sum_i n_i[(u_i,v_i)]\in\operatorname{Sym}^{ab/4}T\)
and \(M_1(\sigma)=\sum_i n_i u_i/v_i\). The disproved assertion was
\[
       R_{a,b}\subseteq V(M_1)\quad\text{for every }a,b.
       \tag{UM1}
\]
The inclusion fails for \((a,b)=(4,5)\). A hypothetical sole-supported
CI would still have \(M_1(m[C_{u,v}])=m u/v\ne0\). Exclusion on the
one-mark locus or the full Chow diagonal would have separate force.

For the fixed \(C_0=C_{1,1}\), a weaker sufficient target is
\(M_1\ne m\) for every actual entire translated CI **containing
\(C_0\)**, where \(m=ab/4\) is the total weight. Indeed sole support
would give the divisor \(m[1]\). The equality \(M_1=m\) says that the
[mean quadric](canonical_quadric_pencil_geometry.md#a-mean-quadric-and-an-infinitesimal-intersection-criterion)
is the marked curve's quadric. For a distinguished component
with mark \(q_*=u_*/v_*\), the equality to exclude is \(M_1=mq_*\),
or \(v_*h_1+m u_*h_0=0\) in homogeneous Chow coordinates.
With two distinct spectral marks the difference is the total weight
on the other mark times its difference from \(q_*\), hence nonzero
in characteristic zero. With three or more marks cancellation is
possible for a formal divisor, so an exclusion would need input from
the actual equations. The [marked feasibility analysis](marked_first_moment_feasibility.md)
gives complete coverage with a generator of degree at most four. In
type \((6,6)\) the [one-mark result](../../results/sextic_single_spectral_quadric.md)
excludes two distinct supports sharing the sole mark. Singleton
existence and multiquadric cancellation remain open in this degree.
Without the containment requirement, scaling the marks of
the \((3,2)\) example to \(5,-5\) gives an actual cycle with \(M_1=m=5\).

### Established balance mechanisms

The [reviewed first-moment theorem](chow_arrangement_moments.md)
proves balance when the ideal is torus-invariant, when an actual generator
is an eigenform, or when the specified pair of coordinate congruences
holds. The whole reduced CI arrangement is invariant, hence covered.
The [middle-cubic directional equality criterion](../../results/middle_cubic_fibers_and_balanced_detection.md) forces whole-cycle balance when the degree of the middle-character minimal polynomial satisfies 2ℓ=b. Its sufficient two-level test instead yields an embedded balanced fiber and need not balance the entire cycle.
The [PR #173 cycle-first argument](chow_realization_moment_separation.md)
gives further \((3,4)\) and \((4,4)\) coverage at the scope of its
recorded independent reconstruction, retaining the declared inherited inputs. The \((4,4)\) diagonal is separately excluded by R-0022.
The [residual criterion](chow_moment_residual_speciality.md) adds the
classes of exactly one doubled or exactly one tripled component with all
other components simple, in every degree in characteristic zero, plus
explicit conductor bounds for several doubles. The [paired endpoint extension](paired_residual_endpoint_bound.md)
handles mixed residual multiplicities, including spectral collision
excess at most three when \(b\ge8\), by forcing an original eigen-equation.
The [paired conormal refinement](paired_conormal_endpoint_separation.md)
gives the uniform sufficient condition \(4b\ge7e+8\) for spectral
collision excess at most \(e\), including \(e=4\) when \(b\ge9\).
In the [\((6,8)\) seven-support simple/double case](paired_conormal_endpoint_separation.md#five-reduced-residual-branches-in-type-68),
two joining lines at each end separate each doubled curve at total
order sixteen if neither endpoint has four collinear doubled marks.
The original residual then has \(H^1(\mathcal O_R(4))=0\),
forcing \(M_1=0\) on that locus.
The [tilted endpoint jets](tilted_endpoint_conormal_jets.md)
give additional \(b=8\) coverage for \((4,2)\) and \((3,3)\)
with simple companions and distinct endpoint cubic parameters,
subject to the stated jet-rank or equal-degree condition.
The [embedded endpoint frames](two_endpoint_cut_frames.md)
also give vanishing when one cut is invariant under a nontrivial
scaling of its endpoint coordinate, with the opposite cut fixed.
The [joint endpoint exchange](matched_endpoint_exchange.md) gives
vanishing through thickness \(\ell\) when exchanging \(z,w\) fixes the
embedded cut by \((zw)^\ell\). It applies to actual examples beyond the
residual bound with trivial diagonal stabilizers on both plane cuts.
An [arbitrary middle-coordinate action](framed_cusp_middle_reflection.md)
with diagonal longitudinal action suffices at thickness one if
it preserves the embedded cut and acts on the binary residue by
a determinant ratio different from one. The reflection example
has no endpoint exchange and no block-monomial stabilizer.
The [local reflection criterion](nilpotent_endpoint_reflections.md)
only requires a first-order algebra involution at one endpoint
with compatible residue and minor frames. One actual pair admits
such lifts at both ends through the first-order pencil. Another
balanced actual pair excludes even bare first-order involutions
at both ends. On that control the [mixed Jacobian transfer](endpoint_jacobian_transfer.md)
gives a separate source relation. The mixed minor is divisible
by \((zw)^3\) modulo the actual equations, so its restriction
vanishes on each full special endpoint algebra.
The [exact crossed-parity incidence](sign_source_controls.md#exact-translated-cycle-incidence-in-the-parity-family)
forces a hypothetical sole-support source of type \((a,b)\) to
have at most \(a+b\) sole-supported parameters in its independent
parity family, all on \(st=1\). The bound controls deformations in
this slice of the original equations.
The [sign-symmetry theorem](chow_acm_parity_vanishing.md)
proves vanishing for every sign-invariant ACM translated arrangement,
regardless of Hilbert numerator. Both invariant pure hulls of a hypothetical
sole-supported CI must be non-ACM and have the
[section-parity defect](chow_section_parity_defect.md). The [selected-block actual CI family](intrinsic_limits_linked_rao_defects.md) exhibits both features at zero moment. The
[quartic–quintic partition analysis](chow_quintic_mate_partitions.md)
leaves only \((4,1)\) and \((3,2)\) as possible partitions of a
nonzero moment in that bidegree. [R-0118](../../results/quartic_quintic_cycle_image.md)
excludes \((4,1)\) and gives the exact cycle image. The
[quartic three-support theorem](quartic_three_support_vanishing.md)
gives a proper invariant full limit of the same degree type and cycle
for every \((4,b)\), \(b\ge4\), with at least three distinct supports
and arbitrary multiplicities. In particular all quartic-generator
sources of multiplicities at most two are balanced. After the
sole-support exclusion, nonzero moments for quartic generators require
exactly two supports with distinct spectral marks. The
[two-support reduction](two_support_quartic_source_reduction.md)
restricts them to the common-\(U\), common-\(h\) or common-\(\eta\) loci.
The [residual conics](two_support_residual_conics.md) exclude the exact
one-character locus in \((4,5)\). The [actual \((3,2)\) realization](../../results/quartic_quintic_nonzero_first_moment.md)
lies on the common-\(U,h\) overlap and has opposite spectral marks.
On this displayed quartic the entire translated mates in every
degree are the powers of the exhibited quintic, up to nonzero
scalar and multiples of the carrier. The direct proof restricts a
mate of degree \(b\) to the residual quartic \(K_-\), whose ten simple
contacts with \(C_-\) give \(4b=10s\) for the multiplicity \(s\) at
\(C_-\). Alternatively, for multiplicities \(r,s\) at \(C_+,C_-\),
the section \(T_b^2/G^s\) or its inverse would, if \(2r-3s\ne0\),
extend by \(S_2\) and lift to an ambient form cutting only \(C_+\).
The [quartic-carrier exclusion](../../results/quartic_carrier_exclusion.md)
rules out that alternative.
[Fixed-carrier mate classification](../../results/quartic_quintic_nonzero_first_moment.md#all-mate-degrees-on-this-quartic)

### Residual quartic and marked Rao-socle coverage

The residual quartic boundary supplies the earlier contact restrictions
on \((4,1)\). [R-0118](../../results/quartic_quintic_cycle_image.md)
extends the exclusion to the entire boundary. Every \((3,2)\) source
has residual speciality \(h^1(\mathcal O_R(1))=8\). Indeed the
[resolution of the reduced support](../../results/quartic_quintic_ideal_fiber.md#the-extra-layer-of-the-link)
gives \(\dim(I_Y)_4=9\), and the actual CI has one quartic generator.
The [linkage identity](chow_moment_residual_speciality.md#1-a-low-degree-symmetry-criterion-from-linkage)
gives their difference.
The [degree-independent cubic continuation](chow_realization_moment_separation.md#multiple-supports-in-every-mate-degree)
also proves balance for every \((3,b)\) source with at least two supports.
For sources with every multiplicity at most two, the
[residual cut by the projection line](marked_pairing_rao_socle.md#a-residual-cut-by-the-projection-line-forces-a-cyclic-pair)
proves balance whenever \(a\le b\) and \(b\ge2a-2\). Combined with the
[smaller-degree cases](marked_pairing_rao_socle.md#consequence-in-smaller-degree-five),
this covers every such source with \(a\le4\). The [quintic support cap](chow_source_parameter_geometry.md#a-quintic-generator-can-contain-at-most-four-supports)
excludes the simple/double locus at \(a=5\). Thus only
\(6\le a\le b<2a-2\) can remain in this multiplicity range,
subject to the other vanishing criteria.

The [marked Rao-socle theorem](marked_pairing_rao_socle.md) supplies further
source criteria for every degree pair with multiplicities at most two.
The determinant descends to an alternating module map on
\(T=\operatorname{Tor}_1^{k[z,w]}(S/I_Y,k)\), identified with the shifted
socle of the entire reduced support's Rao module. Vanishing of either
specified signed piece, a one-dimensional piece in equal degrees, or
membership of the marked classes in one cyclic submodule forces balance.
The [annihilator comparison](higher_nilpotent_marked_pairing.md)
strengthens this to vanishing of the corresponding signed socle-to-head
map, or rank at most one in equal degrees. For higher nilpotence it
provides an exact ambient row-transfer test into \(\operatorname{Ann}D\)
and then the same head-map evaluation. Neither that transfer nor the
alternative restricted-product vanishing is automatic for actual sources.
The [general cofactor theorem](whole_cycle_cofactor_transfer.md) gives
generic divisibility and fixed-mate uniqueness on integral carriers regular
at the supported generic points, followed by exact local and cohomological
extension tests. Under the zero-head-image hypothesis the marked scalar
factors through the cofactor defect, so complete interpolation is stronger
than needed. A [balanced actual source](whole_cycle_cofactor_transfer.md#a-balanced-actual-source-with-a-local-cofactor-defect)
even has a local failure at a singular point of the conjugate carrier.
Thus a proof by forcing a regular cofactor everywhere would impose a
condition violated by an actual source with zero marked scalar.
The [spectral annihilator theorem](annihilator_spectral_endomorphisms.md)
identifies the same scalar with the central class of \(J_{zw}\), where
\(qJ_{xy}=2J_{zw}\) is already regular. None of these comparisons forces
that central class to vanish on every actual component.
The [nilpotence/degree criterion](marked_jet_degree_constraints.md)
retains restrictions on the central binary roots. The residual-cut proof
gives vanishing throughout its square-zero degree range independently
of those root restrictions.
For CI realization, these conclusions concern the **entire actual cycle**;
arbitrary reduced support, a containing surface or an uncontrolled flat
Hilbert limit does not supply the stated hypotheses.

### Chow fiber and full-support recognition

The equation \(M_1=0\) is a regular hypersurface equation on the interior
\(\operatorname{Sym}^m T\). More strongly, the linear Chow coefficient
\(A_{yz}=-4A_0M_1\), with \(A_0\ne0\) there, vanishes on the projective
Chow closure of each covered locus. No closure argument can recover
points outside those closures.

The [central length and socle criterion](chow_fiber_ci_recognition.md#arbitrary-multiplicity-and-the-first-moment-question)
recognizes actual CIs among all pure lifts in a Chow fiber. Therefore
the length and socle conditions also hold for the counterexample.
Within that locus, balance imposes the additional vanishing of the
actual first-jet class in the central socle.
The [conditional Hilbert-image analysis](chow_hilbert_source_geometry.md#4-why-a-hypothetical-lift-need-not-be-a-symplectic-resolution)
likewise supplies no new vanishing class: a hypothetical sole-support
source would give a locally closed affine-plane Hilbert image mapping
with generic degree two to its cycle surface, with a ramified boundary
on a proper model, rather than a birational symplectic resolution.

The [generic local colength criterion](../../results/bounded_support_and_generic_colength.md) specifies full paired weighted support for an actual proper pair by truncated rank bounds and degree exhaustion, without asserting existence.
The [full-support compatibility refinement](full_translated_support_compatibility.md)
compresses support recognition to \(K_s(xy,zw)M_{12}\in(F,G)\)
and \(xyM_{12}-2zwM_{03}\in(F,G)\), where \(K_s\) lists allowed
distinct spectral marks. These are exact full memberships, testable
through base order \(a+b+2s-2\); they do not prescribe multiplicities.
On a one-mark stratum they force a hypothetical source's first-jet class
to be nonzero. Emptiness of that incidence would still rule out sole
support independently of the two-mark counterexample.
The same account gives a full-support \((8,8)\) example where even
zero Tor classes in the required degrees and signs admit representatives
with nonzero determinant residue. This older balanced control and the
actual nonzero-moment source both require the equation markings to
interpret the pairing.

The [subsequent literature comparison](../../literature/full_support_compatibility_review.md)
removes the auxiliary cofactors by complete remainder sections and finds
an exact residual-approximation complex retaining the actual equations.
The [explicit marked comparison](marked_residual_complex_comparison.md)
constructs the natural support homotopy, but its central conclusion is
\(K_0P=0\), automatic in top socle degree. The central Tor correction
and mixed derivative identity locate the remaining actual-source gap;
no unrestricted vanishing follows. On the
geometric route, a [constant-boundary plane-CI control](residual_plane_poisson_boundary.md)
shows that one plane's derived boundary data is insufficient; the coupling
through the whole global equation pencil is still needed. These advances retain source markings in tests for balance on specified
classes and in the separate sole-support question.

### Stronger first-jet refinement from the intrinsic geometry (November 22)

The reviewed [source-deformation refinement](actual_ci_chow_deformation_geometry.md)
distinguishes the full CI-to-Chow differential from its first-moment
projection: actual fixed-cycle sources have different differential images,
while the first moment is stationary on translated arcs through sources
with zero first normal layers. Its leading possible term is a quadratic
residue, whose restriction to the exact translated incidence remains open.
The [endpoint determinant refinement](opposite_endpoint_moment_compatibility.md)
factors the missing-coefficient test as \(D_1=M_1D_0\), with \(D_0\)
the cyclicity determinant. Noncyclic algebras therefore give automatic rank
loss. The [quartic–quintic calculation](opposite_endpoint_moment_compatibility.md#the-quarticquintic-counterexample-has-full-evaluation-rank)
gives \(D_1=D_0\ne0\) at both generic endpoints, so rank loss itself fails
as a necessary CI condition. Balance transfers from an independently derived depressed divisor
with proportional actual root lengths. The quartic–quintic spectrum
precludes such a transfer to a depressed divisor on all sources.

The [spectral–Jacobian/Serre-duality argument](spectral_jacobian_first_jet_bridge.md)
makes the earlier six-layer trace formula **strictly sharper under full
translated-cycle support**. Set \(A=x_1x_2,B=x_0x_3\),
\(M_{ij}=F_iG_j-F_jG_i\). Every such CI satisfies
\[
 A M_{12}-2B M_{03}\in(F,G).
\]
This follows from the **actual** Artinian Jacobian socle and the
tangent Plücker coordinates of each translated component, not
invariance. If \(f_0,g_0\) are the restrictions of \(F,G\) to
\(L=V(x_0,x_3)\), and \(p,q,r,s\) their four first normal
coefficients, then
\[
 \boxed{2M_1=\operatorname{Res}_{f_0,g_0}(ps-qr)
 =\operatorname{Tr}_L\partial_{f_0,g_0}(ps-qr).}
\]
The last equality identifies the residue with the connecting class
for the **Koszul sequence on** \(L\simeq\mathbf P^1\),
whose target is \(H^1(L,\omega_L)\simeq k\).
The moment is half a nondegenerate alternating pairing of two
first normal equation jets. Its critical symplectic space has
dimension \(2\min(a,b)\). The six-layer formula still applies to
**arbitrary** finite-free CI pairs, while this refinement requires
the *entire translated cycle*.

The same argument proves an equation-level **support recognition
criterion**: among proper pairs avoiding \(L\), all reduced
components are translated quartics exactly when the ideal contains
some product of nonzero-parameter quadric-pencil members
and the displayed Jacobian relation. The second quotient
character \(\eta=x_0x_2^2/(x_1^2x_3)\) is encoded by the cubic
pencil \(R_\eta\), with
\(Q_\xi\cap R_\eta=C_{\eta/\xi,\eta/\xi^2}+L_{01}+L_{23}\).
The scoped independent reconstruction covers the exact bridge
and pairing. First-jet isotropy cuts out the balanced sublocus.
For the quartic–quintic counterexample the center is
\((x^2y^2,y^5-x^5)\). The two first normal rows are
\((-x^3,-y^3)\) and \((xy^3,-x^3y)\). Their determinant is
\(x^6y+xy^6\), one tenth of the ordered binary Jacobian. Its
residue is \(20/10=2\), hence \(M_1=1\).

The [joint spectral Hamiltonian calculation](spectral_hamiltonian_source_compatibility.md)
now gives \(P_A D_0(J)\subset J\) for every actual homogeneous pencil
annihilator \(P\in J\). If \(P_A\) is a nonzerodivisor, this recognizes
an actual intrinsic-invariant ideal and invokes existing vanishing coverage.
For the canonical spectrum, the derivative annihilates the generic
reduced-support ideal, and iterating the Hamiltonian retains its powers.
The [minimal-annihilator refinement](minimal_spectral_annihilator_layers.md)
identifies an invariant pure colon, but its moment can be nonzero even
for an actual whole-cycle CI. That inclusion follows already from pure
support; the same-pair cofactor bound and integral transfer add source
information without yet forcing the endpoint scalar to vanish. The
[Hilbert-image surface comparison](hilbert_cycle_surface_cover.md) separately
shows that a hypothetical nonzero-moment lift must separate the finite
cycle deck group; the correct proper surface is over the resulting finite
cover, and need not remain symplectic along its added boundary. These
calculations distinguish retaining the full multiplicities from proving
their weighted sum is zero. The smaller equation restricts nontrivially
on every used quadric: a quadric factor would have a mate of balanced
bidegree there, whereas the supported quartics all have class \((3,1)\).
For smaller degree at most five, the ruling degree therefore allows
just one supported quartic with order one on each used quadric. The
quadric equation is then a uniformizer on the carrier at the generic
point of that quartic. The spectral operator has a single block
of the full component length there, and its derivative colon is the ideal
of the reduced support. [Single full block](minimal_spectral_annihilator_layers.md#a-single-full-block-on-each-used-quadric-in-smaller-degree-at-most-five)

Here the needed vanishing is the particular **marked pair**. In the
square-zero formulation it is exactly \(\beta(t_F,t_G)=0\), since the
residue is an isomorphism on the binary socle. Nullity of \(\beta\) on
all of \(\bigwedge^2T\) requires more than vanishing on the actual marked
pair. For all-double sources,
the [symmetric self-linkage presentation](self_linkage_spectral_pairing.md)
retains the relevant nonsplit bundle and equation border; duality alone
preserves spectral values. At \(b=2a-2\) the auxiliary \((F,\tau F)\)
link gives additional geometry when the carriers are coprime. Its
residual has degree \(a\) and meets the projection line in
length \(a\), so any two general planes through that line cut the same
divisor on the residual. The ratio of the plane sections produces
cyclicity of the marked pair or vanishing of the smaller
socle class. Factor additivity handles reducible smaller generators.
This proof needs no moving family. On the narrower locus of a
nonconstant complete fixed-Chow family of all-double sources in type
\((a,2a-2)\), \(a\ge5\), an integral lower member actually has a
[square mate](chow_source_parameter_geometry.md#extracting-a-square-from-a-complete-all-double-family).
Here \(J=(F,T^2)\) and \((F,T)\) cuts the reduced support. More generally a
complete unequal-degree family whose lower equations span a pencil
has \(b=ka\) and \(J=(F,H^k)\) for any independent pencil member \(H\).

The [first-jet source gate](first_jet_source_compatibility.md) and
[second-layer response theorem](second_layer_source_compatibility.md)
now distinguish this full-incidence question from its low trace tests.
At an ambient monomial binary center, prescribed first jets satisfy an
odd-weight quadratic condition that higher layers cannot repair. The
simultaneous second-layer response is controlled by the central ideal's
\(\mathfrak{sl}_2\) stabilizer. Nonetheless, for every regular binary
center in degrees at least five, suitable actual containing equations
realize arbitrary \(\Theta\) with zero linear and square traces and
\(\operatorname{Tr}(xy)=2x_0x_3\Theta\), equivalently the leading class
of the general translated-cycle Jacobian identity. Even fixing
\(\Theta=ab/2\) leaves those tests compatible; in degrees at least six
the same data can occur on reduced residual intersections of normal integral
carriers. This does not impose full Jacobian or spectral membership, or
the high generic multiplicity of sole support. The full translated-cycle
incidence itself contains a nonisotropic quartic–quintic point.

### Full spectral-power compatibility: the same Serre line at a later order

The [sole-support first-jet gate](sole_support_first_jet_gate.md)
now compares *both* necessary actual-equation
identities. Sole support imposes
\(\Omega(v_0,v_3)=ab/2\ne0\) in
\(H^1(L,\omega_L)\), but also the
spectral membership \(Q^m\in(F,G)\),
\(m=ab/4\). The latter is automatically
satisfied to normal order
\(r_*=(a-2)(b-2)/2\) near the disjoint
line; its first possible obstruction is the
canonical **degree-\(r_*\) binary form**
\[
 [Q^m]_{r_*}\in H^1(L,\omega_L)\otimes
 \operatorname{Sym}^{r_*}\langle x_0,x_3\rangle .
\]
Thus the low and first high compatibility
conditions land in the **same Serre line**
but at distinct normal degrees, providing
a precise global-jet bridge target.
For any translated-cycle CI, a canonical
linear map from the **full homogeneous
quadric-spectrum space** to this first
obstruction space annihilates the realized
spectral form. The relevant map is not
claimed to be injective or to force
its first coefficient zero.

The two requirements conflict for a
concrete restricted \((4,4)\) family
(\(\lambda\mu=8\) versus \(4\));
the calculation does not cover unrestricted
quartic coefficients or higher degrees.
No general transgression/compatibility
theorem between the Serre pairing and the
higher spectral class is established.

### Exact low-order control of the common-residue bridge

The [global \((4,4)\) example](sole_support_first_jet_gate.md#a-stronger-negative-control-both-leading-stci-conditions-can-hold)
chooses first normal jets
\(p=x_1^3,q=x_2^3,r=-2x_1^3,s=6x_2^3\)
and lifts them to two **actual homogeneous
equations containing** \(C\).
It satisfies the hypothetical-STCI
first-jet residue \(8\) **and** vanishing
first spectral-power residue
\(\mathcal R_{F,G}(Q^4)=0\),
yet has a degree-twelve residual curve.
The full Poisson identity fails at
normal order one; full \(Q^4\)-membership
fails at order three. Thus the same
Serre-line and first spectral leading-class
comparison cannot be a complete exclusion.
The earlier restricted \((4,4)\) mismatch
is a special first-jet pattern, not
an all-quartic argument. The quartic–quintic witness satisfies the entire ideal identities with
nonzero marked residue. Extra hypotheses are needed for vanishing.

The [simultaneous Jacobian control](../../investigations/trace-residue-projection-geometry/first_order_wedge_control.md)
tests a different proposed shortcut. Its six minors come from one proper
quartic pair and satisfy the displayed relations modulo the square of
the projection center ideal. The central residue equals two. The tested
truncation kills the support relation's (zw) term, so a global argument
must supply compatibility beyond this first neighborhood.

## Upward synthesis: the smallest exact common algebraic target

**All-degree finite-cover trace.** Every such proper pair avoids the line
\(L=V(x_0,x_3)\). The graded CI algebra
\(E=k[x_0,x_1,x_2,x_3]/(F,G)\) is finite free of rank \(ab\)
over \(A=k[x_0,x_3]\); its associated cover of \(\mathbf P^1\)
has the fixed graded module splitting, independently of normal form.
By trace additivity over the reduced generic components,
\[
 \operatorname{Tr}_{E/A}(x_1x_2)
  =4x_0x_3\sum_i n_i\,u_i/v_i.
  \tag{T}
\]
This identity requires no torus-invariance assumption on \(E\).
This trace vanishes exactly on the balanced part of the
Chow-matched proper-pair incidence. At the quartic–quintic witness
it equals \(4zw\).

**Only three source layers enter the trace.** Write
\(F=\sum f_j,\ G=\sum g_j\), where \(f_j,g_j\) have degree \(j\)
in \(x_0,x_3\). The [existing degree-two trace/residue theorem
in PR #171](https://github.com/markluxton1/STCI/blob/f6fc360da20168c91071ed3044adf4f289f0fd8a/research/arguments/torus/fixed_surface_and_endpoint_algebras.md#7-the-first-trace-depends-only-on-two-lower-fiber-degree-layers)
determines (T) **entirely** from
\((f_0,f_1,f_2,g_0,g_1,g_2)\), by a universal finite-free
trace calculation or a Grothendieck-residue formula. This is an
established all-degree reduction of the *value* of \(M_1\), not a proof
that it is zero. Classical residue/trace formulas supply the underlying
algebraic mechanism (Cattani--Dickenstein--Sturmfels,
*Computing Multidimensional Residues*; D'Andrea--Jeronimo,
*Rational Formulas for Traces in Zero-Dimensional Algebras*).
The extra hypothesis that the **whole** cycle is translated remains
global and cannot be replaced by the first two source jets.

**Equivalent resultant coefficient.** The
[homogeneous transverse Chow norm in PR #172](https://github.com/markluxton1/STCI/blob/e5f97d3b23c7023e6940b752d7fa4112e5706f78/research/arguments/torus/chow_arrangement_moments.md#the-homogeneous-transverse-chow-form-as-a-section-norm)
identifies the plane-section resultant of \(F,G\) with a norm
\(\mathcal N_\sigma\), and its first mixed coefficient with \(4M_1\).
Thus the trace formulation and the coefficient vanishing in the
actual resultant image are the **same test**, not independent
obstructions. The full norm is needed to specify the translated
cycle; its perfect-power specialization for sole support is a
restatement of the original realization problem, not a vanishing proof.

## An all-mate non-invariant positive control

The [PR #172 fixed exceptional-quartic carrier theorem](https://github.com/markluxton1/STCI/blob/e5f97d3b23c7023e6940b752d7fa4112e5706f78/research/arguments/torus/quartic_exceptional_carrier_geometry.md#all-mate-degrees-on-a-retained-exceptional-carrier)
has an immediate first-moment consequence beyond the \((4,4)\)
classification. On any fixed nonzero member \(T\) of the exceptional
quartic pencil, every proper mate whose entire fundamental cycle is a
sum of translated quartics has degree \(4j\) and cycle
\(2j[C_{1,1}]+2j[C_{1,-1}]\), after the stated normalization.
Hence \(M_1=2j(1-1)=0\) for **every \(j\ge1\)**, even though
the carrier need not be an eigenform. The proof uses the actual
fixed-carrier multiplicity lattice, \(S_2\) extension and the
all-mate singleton quartic exclusion; for the distinguished nodal
member the Hodge matrix and Cartier parity independently recover
that lattice. It does not extend to arbitrary moving carriers.
This is a concrete all-mate mechanism additional to direct
finite-free trace or proper invariant degeneration.

## Downward controls: why apparent shortcuts fail

1. **No universal invariant-CI degeneration.** The
   [exceptional quartic pencils in PR #171](https://github.com/markluxton1/STCI/blob/f6fc360da20168c91071ed3044adf4f289f0fd8a/research/arguments/torus/quartic_hilbert_chow_limits.md#chow-closure-and-full-opposite-limits)
   satisfy \(M_1=0\) yet their cycles are outside the Chow closure
   of invariant quartic CI realizations. Their flat limits can have
   extra generators. A Chow-fixed cycle or invariant radical does not
   guarantee a proper invariant initial pair. The
   [rank-two descent counterexample on main](equivariant_set_theoretic_descent.md#a-rank-two-counterexample-with-a-complete-intersection-origin)
   independently prevents a general equivariant two-generation claim.
   This does not prevent deformation to an invariant ideal: the full
   invariant Hilbert limits exist and retain the Chow point. An
   [ACM pure hull suffices](chow_source_parameter_geometry.md#deforming-to-an-invariant-boundary-and-preserving-the-coefficient)
   for vanishing, as in the exceptional quartic and the full
   \((8,8)\) degeneration with length-128 embedded correction.
   The [specialization head comparison and free multiplication criterion](chow_source_parameter_geometry.md#deforming-to-an-invariant-boundary-and-preserving-the-coefficient)
   give sufficient tests beyond ACMness. The torsion-head identification
   uses a saturated full graded special fiber and a free generic projection
   algebra. Neither intrinsic limit of the normalized \((4,5)\) example
   admits the sufficient multiplication filtration, since its moment is one.
   The
   [direct Rao-filtration lift](../normal-geometry/source_specialization_and_linkage.md#why-lifting-the-rao-filtration-cannot-give-a-free-flag)
   cannot give a nontrivial free flag. Balance requires scalar
   cancellation of the first-order pairing, and that cancellation
   fails for the [quartic–quintic source](../../results/quartic_quintic_nonzero_first_moment.md#independent-binary-residue-check).
   The [actual flat transform](chow_hilbert_source_geometry.md#5-a-flat-transform-retaining-the-actual-degeneration)
   preserves the full source and cyclicity on a modified base without
   ACMness, but its unchanged two-form is not automatically zero.
   The [marked-duality control](chow_flat_transform_marked_duality.md)
   shows an exact residue pole/Jacobian-zero cancellation on an actual
   balanced quartic family, even where the flat algebra remains CI.
   Demanding an extra numerator order or a zero weighted functional
   fails already on that balanced family.
   The pure non-ACM strictness control is not an actual CI boundary.
2. **The trace is not constrained by endpoint concentration alone.**
   The [explicit quartic control](https://github.com/markluxton1/STCI/blob/f6fc360da20168c91071ed3044adf4f289f0fd8a/research/arguments/torus/fixed_surface_and_endpoint_algebras.md#8-all-three-boundary-supports-are-compatible-with-zero-first-trace)
   has the prescribed endpoint and quadric restrictions but residual
   sheets; a specialization has zero first trace without sole support.
   No inference from the endpoint polynomial, fixed-quadric
   restriction, or a scalar trace can discard those sheets.
3. **Fixed-depth jets of a single containing equation are too free.**
   The [PR #172 center-jet surjectivity theorem](https://github.com/markluxton1/STCI/blob/e5f97d3b23c7023e6940b752d7fa4112e5706f78/research/arguments/torus/chow_matched_equation_layers.md#a-fixed-depth-center-jet-limitation)
   gives \(H^0(I_C(d))\twoheadrightarrow(S/I(L)^N)_d\)
   for \(d\ge N+2\). The all-degree one-sided cone-jet trace
   tests from PR #171 therefore do not imply that an arbitrary
   high-degree containing equation has the requisite special jet.
   The missing constraint must involve **both equations and their
   actual complete intersection cycle**.
4. **Extreme coefficients and determinants lose equation relations.**
   The [PR #172 canonical end-adaptation and counterexamples](https://github.com/markluxton1/STCI/blob/e5f97d3b23c7023e6940b752d7fa4112e5706f78/research/arguments/torus/chow_matched_equation_layers.md)
   distinguish the two opposite adapted presentations, higher
   cancellation layers, and the full flat limits. Even two coprime
   end pairs need not recover actual generic contact. A proof using
   toric quotient endpoint sections must retain the same actual
   degree-labelled equation spaces and their relation maps.
5. **Chow and numerical carrier tests do not themselves see the
   first additive moment.** The exact reduced-union endpoint Hilbert
   strata in PR #173, and the
   [normal-carrier Hodge/Cartier monoid in PR #172](https://github.com/markluxton1/STCI/blob/e5f97d3b23c7023e6940b752d7fa4112e5706f78/research/arguments/torus/fixed_surface_restriction_lifts.md#normal-carriers-a-complete-geometric-description-of-the-arrangement-monoid),
   are strong actual-realization filters. Neither supplies an
   all-degree coefficient identity \(M_1=0\); numerical intersection
   data cannot be silently identified with the additive \(u_i/v_i\)
   coordinates.

**Three different filtrations.** The jet filtration at the **disjoint
projection line** \(L=V(x_0,x_3)\), the two **opposite intrinsic
weight** filtrations of an actual generator system, and the local
normalization filtrations at the **contracted curve endpoints**
\(p_0,p_\infty\) are not interchangeable. The six-layer trace
functional belongs to the first, whereas the global endpoint sections
in PR #173 describe the second, and the delta/Hilbert strata describe
the third. An all-degree implication between them must be proved using
the same actual source equations; numerical coincidences are insufficient.

## A weaker target sufficient for STCI and its two regimes

Excluding every actual cycle on **one smooth spectral quadric** would
already suffice for the fixed quartic. It would exclude more than the full
Chow diagonal \(m[C]\). The nonzero-moment quartic–quintic example has
two distinct spectral marks and lies outside the one-mark stratum.
The [ruling proof](../carriers/quadric_rulings_and_nodal_carriers.md)
excludes the single-mark stratum whenever one integral actual carrier
is smooth or nodal along the entire support. The two rulings constrain
the Cartier sum independently of the value of its first moment.

The [sign-cross residue budget](crossed_endpoint_residue_geometry.md#locate-the-crossed-residual-contribution)
adds a constraint on the residual intersection over each *whole*
endpoint plane, not a new exclusion for the original pair. Its
[moving-root comparison](crossed_endpoint_residue_geometry.md#moving-a-type-roots-can-be-residue-silent)
shows why a local numerical correction need not appear in that
budget at the corresponding point. The
[inversion controls](inversion_twisted_crosses.md#higher-degrees-and-an-exact-generator-change-test)
vary the residual cycle with fixed translated part and detect a
presentation-dependent scalar. They do not force balance or
replace the simultaneous source condition.

The [all-degree normal-replacement theorem NR1](../carriers/normal_carrier_divisor_geometry.md#47-unequal-degree-pairs-can-acquire-an-actual-normal-carrier)
uses classical Bertini and \(R_1+S_2\) for sole support. The same
argument applies componentwise to a translated arrangement. A general
member of \(kG_b+F_aH^0(\mathcal O_{\mathbf P^3}(b-a))\) is normal
integral exactly when the generic transverse embedding dimension is
at most one at every component. At a component of embedding dimension
two, both first normal symbols vanish and every member is singular
there. A general replacement in the admissible regime preserves the
original CI ideal. The quartic–quintic witness is generically
curvilinear along both supports, so normal replacement permits its
nonzero moment. The proof owner records independent reconstruction
of NR1.

### Minimal degree product and irreducible generators

Cartier intersection splits a full translated cycle when a generator
factors. If \(F=F_1F_2\) with both factors of positive degree, properness
of \((F,G)\) makes each \((F_i,G)\) proper. On \(V(G)\), cutting by the
product adds the two effective intersection cycles, with their generic
lengths. For example at a generic support point, multiplication by
\(F_2\) embeds the quotient by \(F_1\) into the quotient by \(F_1F_2\),
with cokernel the quotient by \(F_2\). Any component of either subcycle
therefore already occurs in the original translated cycle. In the finite
spectral chart \(M_1\) adds under this splitting, with each component
weighted by its own subcycle length.

A counterexample to UM1 of minimal degree product consequently has
irreducible generators in every homogeneous regular sequence
generating its ideal. Every such sequence has the same degree product,
the degree of the curve. Thus a reducible member that can serve as a
generator would give a smaller counterexample. In particular, the
[selected-block limit family](intrinsic_limits_linked_rao_defects.md) shows
what can happen for actual sources in general, while its generator
\(G^2\) places it outside this minimal-counterexample class. The same argument rules out a minimal counterexample on a complete
unequal-degree fixed-Chow curve whose lower equations span a pencil:
the [moving-pencil theorem](chow_source_parameter_geometry.md#what-a-complete-moving-pencil-forces-on-every-mate)
gives a generator \(H^k\) with \(k=b/a>1\). Completeness is used to
force divisibility of the mate on the total family. This leaves open
the behavior of incomplete curves and larger lower spans.

The quartic–quintic witness has the smallest possible degree product
for nonzero moment. A degree-one carrier cannot contain the quartic.
A quadratic carrier containing any translate must be its unique smooth
spectral quadric. All its translates have the same ruling class
\((1,3)\) in the fixed ruling convention, so their weighted sum cannot
be the restriction of an ambient hypersurface of class \((b,b)\).
With both degrees at least three, a positive product divisible by
four and smaller than twenty can only give \((3,4)\) or \((4,4)\), up
to reordering. The proved coverage above excludes a nonzero moment in
both types.

The same splitting preserves sole support and recovers the
[previous minimal sole-support reduction](https://github.com/markluxton1/STCI/blob/e5f97d3b23c7023e6940b752d7fa4112e5706f78/research/arguments/carriers/normal_carrier_divisor_geometry.md#equal-degree-pencils-below-degree-ten-the-sextic-proof-extends-to-octics).
Excluding minimal degree-product sole-support pairs would settle the STCI
question. The normal-carrier replacement above still requires
its generic embedding-dimension hypothesis.

## Grassmannian reformulation (provisional)

The [direct sum-pencil and conormal comparison](grassmannian_sum_and_conormal_compatibility.md) expresses the first coefficient as a resolved homogeneous Plücker pencil on a product of relative Grassmannians. Its finite ambient fibers are integral by the graph-chart quadric calculation. The compatible weighted q-form follows from actual spectral membership by the conormal map and Euler identity, so it adds no independent first-moment vanishing condition. For nilpotent Jacobian data, the cycle supplies the scalar lift; the graph equation alone does not determine it at the exceptional boundary. The binary first-normal-jet pairing tests balance on each actual source. The companion construction interprets realization through the orbit quotient, moving transverse neighborhoods, conormal incidence and global extension.

## Research decision and stopping condition

The [quartic–quintic example](../../results/quartic_quintic_nonzero_first_moment.md)
ends the universal vanishing program. Its normalized spectral polynomial
\((1-t)^3(1+t)^2=1-t+O(t^2)\) and its fourth power both fail descent to the
ordinary spectral cusp. The ordinary norm from the actual pair still
exists. The [coalescing modulus](spectral_cusp_pole_and_addition.md)
identifies its boundary term with the cusp class, and the
[framed torsion comparison](framed_norm_torsion_coalescence.md) keeps its
ramification hypotheses. On the covered balanced loci the binary
residue, cusp class and first coefficient of the weighted Chow spectrum
vanish with the corresponding normalizations.

The power pair \((F,G^2)\) has type \((4,10)\) and \(M_1=2\), so its
spectrum lies outside the closed hyperplane \(h_1=0\) containing the
reduced spectral image. That degree has reduced translated CIs,
for example \((y^4-zw^3,x^{10}+z^7y^2w)\). On the fixed quartic
normalization, \(h^3=z^2y\) and \(h^4=z^3w\), so this mate gives the
squarefree polynomial \(T^{10}+1\).
[Fixed-carrier realization and the squarefree locus](fixed_carrier_chow_arrangements.md#parameter-space-and-characteristic-dependence)

The [connected source/Chow synthesis](chow_source_compatibility_synthesis.md)
and [relative first-jet theorem](relative_chow_source_jets.md) retain the
marked classes in the actual equation and Hilbert comparisons. They
distinguish specialization of the marked family from the extra layer
introduced by [special reduction](relative_chow_collision_control.md).
The [cohomology profile](boundary_section_cohomology.md) still excludes
the stated diagonal models. The remaining sole-support question and all
degree-specific directions are governed by the [current research account](../../investigations/proof-audit/knowledge-gain-priorities.md#current-choice-and-reassessment).

## Marked Chow boundary interpretation (provisional)

The [marked configuration and log-boundary construction](marked_chow_configuration_boundary.md) distinguishes the vertical log-map gluing of a single orbit from the horizontal contraction of the marked family. The [endpoint incidence analysis](marked_chow_endpoint_incidence.md) recovers the cusp modulus from the opposite plane map in the reduced three- and four-marking tests and distinguishes equal-rank common-quadric configurations from actual quartic CIs by incidence with a toric vertex. These give geometric reasons for the known reduced moment vanishing; they do not supply a descent mechanism for the uncentered trace form on an arbitrary actual CI. The full marked-pair discriminant, extension over coincident points and comparison with actual source equations remain open. No change to proved coverage.
