# Connecting Chow geometry to the same homogeneous CI source

Characteristic zero over an algebraically closed field. The proposed
universal implication actual proper homogeneous CI with entire translated
cycle \(\Longrightarrow h_1=0\) is false by the
[quartic–quintic counterexample R-0089](../../results/quartic_quintic_nonzero_first_moment.md),
whose two-support cycle has \(M_1=1\). It does not settle the
original sole-support STCI question. The comparisons below join the configuration,
Hilbert, residue, linkage, endpoint-module and boundary-modulus formulations.
They supply precise maps and scoped vanishing criteria. The subsequent
marked-pairing investigation also proves new sufficient vanishing criteria
and the quartic three-support theorem below. The [geometric synthesis](geometry_of_translated_intersections.md)
explains what the projections, carrier sections and endpoint cuts
retain. This account develops their actual source maps. The linked
proof owners record the independent reconstruction scopes.

## The configuration and source must move together

For \(ab=4m\), let \(S_{a,b}^{\circ}\) be an actual proper-CI source chart
avoiding the projection line, with Chow map \(\chi\). For a multiplicity
vector \(\mathbf n=(n_1,\ldots,n_r)\), let \(C_{\mathbf n}\) be the marked
configuration space of distinct full factors \([w_i:u_i:v_i]\), with
\(w_iu_iv_i\ne0\), and let
\(c_{\mathbf n}(\mathbf p)=\prod_i R_{C_{\mathbf p_i}}^{n_i}\).
The exact comparison is
\[
 Z_{\mathbf n}=S_{a,b}^{\circ}\times_{\operatorname{Chow}}C_{\mathbf n},
 \qquad X_{\mathbf n}=(Z_{\mathbf n})_{\mathrm{red}}.
\]
Configuration forgetfulness operates on one factor; equation deformation
operates on the other. Their fiber product requires both descriptions to
refer to the same source and cycle. Its tangent space is
\[
 T Z_{\mathbf n}=\ker(d\chi-dc_{\mathbf n}),\qquad
 T X_{\mathbf n}\subseteq T Z_{\mathbf n}.
\]
The inclusion can be strict, and tangent vectors need not integrate.
Every actual incidence component has a generic multiplicity partition, so
these strata can organize generic coverage without assuming smoothing to
reduced CIs. At a special source, adjacent support-splitting strata must
also be retained.

The [source differential](actual_ci_chow_deformation_geometry.md) makes
this map explicit on a generic finite projection slice. For an allowed
homogeneous variation \((U,V)\) and every ambient polynomial \(h\),
\[
 d\operatorname{Tr}(h)(U,V)
 =\operatorname{Res}_{F,G}(-U\{h,G\}+V\{h,F\}).
\]
On a fixed weighted quartet stratum it must equal
\(\sum_{i,\zeta}n_i\,dh(P_{i,\zeta})(\delta P_{i,\zeta})\), where the four
velocities for each factor arise from one paired Chow-factor motion.
Baranovsky's [norm/trace cotangent description](../../literature/chow_realization_connections.md#norm-families-repeated-chow-factors-and-actual-spectral-modules)
identifies the cotangent at \(n[P]\) with
\(\mathfrak m_P/\mathfrak m_P^{n+1}\). The fixed-multiplicity moving-support
diagonal has conormal \(\mathfrak m_P^2/\mathfrak m_P^{n+1}\): its derivative
evaluates \(h\) as \(n\,dh(P)\). These higher trace covectors therefore
express no-splitting conditions on the source differential. This is a
finite-slice comparison, not a replacement for full homogeneous incidence.

For example, the [full coefficient/cofactor/norm presentation](full_transverse_chow_pullback_envelope.md)
has equations \(E_\alpha(\sigma)=A_\alpha F+B_\alpha G\). Their linearization
modulo \(I=(F,G)\) is
\[
 dE_\alpha(\delta\sigma)-A_\alpha U-B_\alpha V=0
 \quad\text{in }(S/I)_{\deg E_\alpha}.
\]
Include the differentiated spectral--Jacobian membership and the full norm
identity: containment alone does not fix actual multiplicities. Opposite
chains become equivalent under the established saturation hypotheses, so
they are not independent rows of a stronger condition. Solving raw linear
equations still leaves reduction and higher-order integrability.

## The first coefficient is a Hamiltonian on paired Chow configurations

Use the regular interior ratios \(\alpha_i=w_i/v_i\), \(q_i=u_i/v_i\),
without fixing homogeneous representatives. The [quartet and Hilbert
comparison](chow_hilbert_symplectic_form.md) gives the weighted configuration
form
\[
 \theta_{\mathbf n}=\sum_i n_i\,d\log\alpha_i\wedge dq_i,
 \qquad M_1=\sum_i n_iq_i.
\]
For simultaneous paired scaling \(V=\sum\alpha_i\partial_{\alpha_i}\)
and spectral scaling \(W=\sum q_i\partial_{q_i}\),
\[
 \iota_V\theta_{\mathbf n}=dM_1,\qquad
 \theta_{\mathbf n}(V,W)=M_1.
\]
Both come from simultaneous ambient actions. On a reduced actual-image
component, balance is therefore equivalent to \(V\) being null for the
restricted form generically. Full isotropy or a Lagrangian description of
that component is stronger. This identifies the specific covector
annihilated on balanced components; R-0089 shows that actual
source/configuration compatibility does not force that nullity in general.

On a spectral collision block \(B\), set \(q_i=q_B\),
\(N_B=\sum_{i\in B}n_i\), \(A_B=\prod_{i\in B}\alpha_i^{n_i}\). Then
\[
 \theta|_{\rm coll}=\sum_B d\log A_B\wedge dq_B,
 \qquad M_1=\sum_BN_Bq_B.
\]
Internal paired motions preserving these weighted products are precisely
the characteristic directions. Thus collision geometry and multiplicities
already interact in the form; arbitrary coefficient ratios cannot replace
the actual weights. The proof owner retains primitive-character/finite
quotient qualifications. A spectral collision is not necessarily a collision
of full paired supports, and deleting a block changes the moment.

## Extension and linkage explain what the cycle forgets

Every translated cycle admits a standard-homogeneous cyclic Hilbert lift
on the punctured projection base. The [explicit construction and Hartogs
comparison](chow_hilbert_symplectic_form.md) locate the remaining extension
conditions at the origin: the retained ambient coordinates must generate
the free algebra hull, and the central fiber must be binary Gorenstein
(with the specified Hilbert series for a fixed degree pair). Once those
conditions hold, the existing graded converse gives the global CI.
Resolving a rational lift or observing isotropy on an exceptional curve
does not force the moment: the pulled-back base two-form already vanishes
along that curve for every scalar coefficient.

For an actual source \(A=S/J\), the [filtered linkage comparison](sign_symmetry_and_actual_sources.md)
identifies a second, concrete aspect of this lost information. Put
\[
 D=I_Y/J=\operatorname{Nil}(A),\qquad
 P=(J+\tau J)/J\subset D,
\]
where \(Y\) is the entire reduced support. The same marked inclusion gives
\[
 D_d\simeq H^1(\mathcal O_R(a+b-4-d))^\vee,
 \qquad U=H^0_{(z,w)}(D/P).
\]
Here \(R\) is residual to \(Y\), while \(U\otimes\mathrm{sgn}\) is the
sign-symmetrized union's section defect. The nilradical \(D\) and that
union defect \(U\otimes\mathrm{sgn}\) are not the same module.
The canonical first-filtered map from \(D\cap(z,w)A\) sends the marked
opposite-parity parts of \(F,G\) to their effective first jets. Their
residue determinant is \(2M_1\).

Residual cohomology and parity defects therefore meet the symplectic
detector through an actual map, not merely similar dimensions. The
remaining question concerns this marked image. A cohomology dimension,
torsion length, or abstract module alone forgets its embedding and pairing.
The [relative first-jet comparison](relative_chow_source_jets.md) now
extends the embedded comparison across proper-CI traits. Sign symmetry
makes the first layer of the flat support quotient commute with arbitrary
coefficient base change. The induced linkage-module jet image can lose
classes through a Tor kernel, but acquires no new images until one passes
to the special fiber's own reduced support. The additional quotient is
the induced first layer of the collision nilpotents. Marked equation
classes lift through the family and their residue has no correction term.
This does not assert arbitrary base change for linkage, saturation or
residual cohomology themselves.

## Square-zero sources reduce the marked pairing to a smaller module

When every multiplicity is at most two, \(D^2=0\). The
[marked determinant](marked_pairing_rao_socle.md) descends before residue:
\[
 T=\operatorname{Tor}_1^{k[z,w]}(S/I_Y,k)
   =\operatorname{soc}_{(z,w)}(Q_Y)(-2),\qquad
 \beta:\bigwedge^2_{\bar A}T\longrightarrow\bar A,
 \qquad 2M_1=\operatorname{Res}_{f,g}\beta(t_F,t_G).
\]
This \(T\) belongs to the entire reduced support, and differs from the
sign-union defect \(U\) above. Its signed marked pieces have degrees
\(a,b\); either being zero, or both markings lying in one cyclic
submodule, forces vanishing. Residual cohomology may remain nonzero.
Since the marked determinant lies in the one-dimensional binary socle,
its vanishing is equivalent to the moment condition. Nullity of the
whole map is stronger than required.

The [annihilator comparison](higher_nilpotent_marked_pairing.md) identifies
the scalar more precisely with the natural Rao socle-to-head evaluation.
In the square-zero range, a relevant signed socle contained in
\(\mathfrak mQ_Y\) suffices; equal-degree head-map rank at most one
also suffices. At higher nilpotence the cross-pairing still descends on
\(T_{\operatorname{Ann}D}\times T_D\). The missing input is an actual
ambient row adjustment into that annihilator, or vanishing of the
specified critical-degree product contractions, not an abstract
opposite-eigenvalue cancellation in spectral duality.

The [jet-degree filter](marked_jet_degree_constraints.md) combines actual
nilpotence with the central binary roots and describes the individual
first jets. The [sign-linked projection-line comparison](marked_pairing_rao_socle.md#a-residual-cut-by-the-projection-line-forces-a-cyclic-pair)
now proves vanishing for the entire simple/double range \(b\ge2a-2\).
It explains the critical degree geometrically: the two planes
through the line cut exactly the same divisor on the auxiliary
residual, giving a ratio that controls both marked socle classes.
The [spectral duality comparison](self_linkage_spectral_pairing.md)
retains the actual weighted determinant but preserves each eigenvalue;
it supplies no cancellation by opposite values. For all-double sources,
the literature's symmetric bundle presentation retains the Rao module,
actual equation border and normal derivatives needed to study the
remaining marked map.

The first small probe produced a broader geometric conclusion. The
[quartic equation-space theorem](quartic_three_support_vanishing.md)
gives a proper invariant full limit of the same degree and cycle for
every \((4,b)\), \(b\ge4\), source with at least three supports, with
arbitrary multiplicities. Hence every
quartic source of multiplicity at most two is covered. The proposed
\((4,6)\) three-double socle calculation is no longer an open vanishing
task; its support equations already force a covered actual generator.
The cubic and quartic conclusions together with the wide-mate
theorem cover every simple/double source of smaller degree at most
five. Remaining simple/double questions have \(a\ge6\) and
\(b<2a-2\). Quartic sources outside these vanishing classes have
exactly two supports and higher multiplicity on at least one component;
R-0089 now realizes such a source with nonzero moment.

The [two-support continuation](two_support_quartic_source_reduction.md)
reduces potential nonzero-moment quartic sources in every mate degree to
common-cubic loci with explicit carrier forms. Generic curvilinearity
then turns the row-transfer test, on exact one-character loci, into one
ambient polynomial interpolating cofactor jets. For \(b=5\) the
[residual plane cuts](two_support_residual_conics.md) exclude every such
one-character carrier. The overlap with common \(U,h\) is nonempty:
R-0089 realizes the unequal weights \((3,2)\) on the opposite pair
and refutes UM1. There the quartic Tor class is zero and the general
cofactor quotient tests the actual mate. Thus vanishing of that Tor
class is not a universal first-moment criterion.

The [general mate comparison](whole_cycle_cofactor_transfer.md) now makes
the link explicit. On an integral carrier regular at each supported
generic point, the fixed-cycle mate kernel is a line if nonempty, and the
cofactor exists generically. Its first extension obstruction is confined
to the singular locus of the conjugate carrier and can occur on an actual
balanced source. Its second group is dual by liaison to a Rao group at
the fixed twist \(2a-4\). When the marking has generic order one, the
linked scheme is the pure actual truncation to lengths at most two.
Under the zero-head-image hypothesis the critical scalar is a functional
on the actual graded defect. A functional on the separate local image
would first have to descend through its cohomological kernel.
One-sided scalar descent through the mate's Tor quotient is equivalently
\(F_{\rm op}D\subseteq(z,w)^2A\); this targeted product condition
does not itself annihilate the surviving marked value.

## Endpoint weights and boundary trivialization are one determinant problem

The [annihilator/spectral comparison](annihilator_spectral_endomorphisms.md)
also retains a global homogeneous multiplication pencil. A degree-zero
\(q\)-operator generally exists only after localization; it preserves
the whole annihilator lattice exactly when all \(q_i\) agree. Yet its
action on the actual trace element is regular:
\(qJ_{xy}=2J_{zw}\). The central class of \(J_{zw}\) is exactly the
marked pairing, with residue \(2M_1\). This joins the source cofactor
functional to the characteristic determinant without replacing nilpotent
extension data by ordinary traces, which annihilate those products.

For the actual endpoint algebra \(E\) with operator \(Q=m_q\), the
[spectral module presentation](opposite_endpoint_moment_compatibility.md)
\(TI-Q\) gives its Fitting divisor with precisely the actual weighted
spectral polynomial. Its normalized determinant is
\[
 s_E(t)=\det(1-tQ)=1-M_1t+O(t^2).
\]
Fitting ideals commute with base change; the annihilator/minimal polynomial
can lose multiplicities and does not have that specialization property.
The [actual carrier norm](spectral_boundary_modulus.md) is \(s_E^4\).
Its modulus-\(2\infty\) class and the first-jet Serre residue thus measure
the same rigidified determinant coefficient, with the known factors four
and two. Ordinary principality puts the carrier relation in the boundary
kernel of a generalized Jacobian; it does not annihilate that class.

Exact \(q\)-stable filtrations multiply these determinants and add their
boundary classes. Thus source-derived traceless subquotients would suffice
without cyclicity or proportionality to one smaller divisor. An arbitrary
module decomposition supplies neither those traces nor cancellation.
Across collisions, a block quotient should be retained as an actual
algebra/ideal correspondence with its full coordinate-algebra quotient and
retained cyclic generator; this does not require cyclicity as a \(K[q]\)-module. Deletion of
cycle factors alone does not preserve homogeneous CI realization.

<a id="the-combined-gap-and-research-use"></a>

## The combined comparison and its limits

The same global cyclic homogeneous extension does not force the
distinguished Hamiltonian covector to annihilate the actual paired-Chow
image: R-0089 is an explicit counterexample. Linkage exposes the marked
first jets carrying that covector; spectral Fitting modules carry its
weights; boundary norms express its rigidification. These are comparisons
of the same source and remain useful for distinguishing balanced
components from actual nonzero-moment ones.

The [completed relative collision comparison](relative_chow_collision_control.md)
retains these objects in one actual family. The homogeneous source and
its Hilbert extension remain free; reduction loses a nilpotent layer
identified by linkage and the branch-map Tor kernel. That layer restores
exactly the spectral weight discarded by reduction. It also supplies a
nonzero quintic first jet, while the actual quartic equation jets remain
zero. Thus new special support jets do not supply a new term in the marked
residue. Generic nullity holds only under additional hypotheses; the
nonzero-moment source rules out a universal statement on all actual
components and inclusion in the closure of balanced sources.

The known \((8,8)\) square/shear sources remain controls with the same
cycle but different embedded differentials. Their displayed family already
has an eigen-generator and keeps its balanced cycle fixed. Studying
transverse directions requires the exact translated incidence.
At zero first jets, the residue quadratic
is only the first possible test, and its vanishing is not a higher-order or
all-component theorem. Generic component analysis can use weighted strata;
local analysis must include their possible splitting branches.

The [exact crossed-parity incidence](sign_source_controls.md#exact-translated-cycle-incidence-in-the-parity-family)
tests reduced directions in a different slice of the actual equations.
Translated members have fixed reduced support there. At nonzero
moment a positive-dimensional component gives a fixed-Chow hyperbola,
which forces an actual balanced subcycle. In the absence of a balanced
subcycle the slice gives no moving reduced translated source.

The [literature comparison](../../literature/chow_realization_connections.md)
supplies compatible norm functors, symplectic Hilbert geometry and a
boundary-restriction model retaining Tor and ideal maps. It does not
identify our intrinsic endpoints with an anticanonical boundary, or provide
a universal extension theorem. That boundary restriction is zero for
schemes inside the original affine plane; it becomes informative only
when a specified compactification meets the boundary. The [strategic queue](../../investigations/proof-audit/knowledge-gain-priorities.md#current-choice-and-reassessment)
owns task selection; no example, complete classification or smoothing
program is made a prerequisite by this synthesis.
