# What transfers from the actual pair to Chow space

This synthesis compares the older proof mechanisms with the current
Chow realization question in characteristic zero. The
[proof boundary](universal_first_moment_proof_boundary.md#target-and-proved-coverage)
records exact coverage; the [framework audit](universal_first_moment_corpus_review.md)
retains the evidence and literature behind the comparisons.

The [quartic–quintic pair R-0089](../../results/quartic_quintic_nonzero_first_moment.md)
has entire cycle \(3[C_{1,1}]+2[C_{1,-1}]\) and \(M_1=1\).
Thus the universal vanishing assertion UM1 is false. The comparisons
below retain exact identities and sufficient vanishing hypotheses;
they cannot supply a uniform vanishing transfer for every actual
translated-cycle source. The original sole-support problem remains open.

## Natural projections of the same arrangement

The projection from the disjoint line \(V(z,w)\) gives the actual finite
flat map \([z:w]\) of degree twenty. On each normalized quartic it is
\([s^4:\pm t^4]\), totally ramified over the two endpoints. Its finite
algebra carries multiplication by \(q=xy/(zw)\) away from the endpoint
fibers. The characteristic polynomial there is the fourth power of the
weighted spectral polynomial, with the exponent four supplied by the
degree of the longitudinal map on each quartic.
[Spectral multiplication on the finite projection](resolved_spectral_endomorphism.md)

Projection from either endpoint gives a plane cusp. From \([1:0:0:0]\)
the images of both \(C_+,C_-\) are the same reduced cusp \(xw^2=y^3\),
and from \([0:0:0:1]\) they are the same reduced cusp \(z^2y=x^3\).
The two maps together record the relative normalization parameters.
On the torus their respective parameters are \(w/y\) and \(x/z\), and
their ratio \((x/z)/(w/y)\) is \(q\). For a general translate the two
projected cusps have coefficients \(U^3/V^2\) and \(U\) respectively,
using the coordinates of the next section. Keeping the two parameters
paired on the source distinguishes even the sign ambiguity of this example.

The quadric pencil sends each reduced quartic to its constant spectral
mark. The [ordinary scheme fibers of the actual graph](two_support_overlap_quadric_residual.md#the-graph-fibers-distinguish-the-two-marks)
retain the contact of the residual quadric sections after the common
quartic is factored out. In this example the heavier mark has punctual
nilradical with nonzero square. This feature is defined on the graph of
the embedded CI and persists across changes of quintic generator.

Projection from the line \(V(x,y)\) **through** the two endpoints gives
the planes \(y=\tau x\). Restricting the chosen quintic to this pencil
produces a moving curve mapping to the spectral cusp. Its ramification
point sweeps out the doubled residual component on \(Q_+\). The graph
detects where this component meets the other equation, while the cubic
also supplies a Picard relation on the chosen carrier.

## The product of the two point projections

Keep the two plane images of the same point together. With coordinates
\([X:Y:W]\) and \([Z:X':Y']\) on the target planes, the product is
\[
 [z:x:y:w]\longmapsto ([x:y:w],[z:x:y]),\qquad XY'=YX'.
\]
Away from the line \(V(x,y)\) this is an isomorphism onto the open of
the incidence hypersurface where \((X,Y)\) and \((X',Y')\) are both
nonzero. For example, on \(X,X'\ne0\) one rescales both to one and
reassembles the point as \([Z:1:Y:W]\). Thus the product retains the
actual embedded intersection, including its transverse structure,
away from the endpoints. Keeping the two separate plane images as
subschemes would lose the correspondence between them.

Purity then recovers the entire original embedded intersection by
closure in \(\mathbf P^3\). For an arbitrary scheme on this support the
[inverse and endpoint algebra calculation](endpoint_projection_product_recovery.md)
identifies the invisible quotients at the two endpoints, gives an exact
CI test for the recovered curve, and explains how the endpoint rings
change under the finite modification. The [paired conductor
restriction](paired_endpoint_conductor_duality.md#4-compatibility-across-the-two-endpoints)
uses actual CI adjunction to compare the two local discrepancies in
complementary degrees; the [joining-line test](paired_endpoint_conductor_line.md#3-what-the-same-equations-must-do)
can recover orders of a homogeneous generator after one global shear,
provided the relevant truncated conductor condition holds.

On the two reduced curves \(C_\varepsilon\), the normalization
parameters of the projected cusps are \((w/y,x/z)=(\varepsilon r,r)\)
with \(r=x/z\). The resulting two graphs in the product of the
normalized cusp targets meet transversely at \((0,0)\) and
\((\infty,\infty)\). This description uses the reduced curves and
the normalization of the separate targets.

The literal plane product has a different contact at the ends. Take
the scheme-theoretic closure in the product of the image of
\(Z\setminus V(x,y)\). At the image of \([1:0:0:0]\) the two reduced
branches are in the chart \(X=Z=1\) of the incidence hypersurface.
Its coordinates are \(r=x/z\), \(Y=y/x\), and \(W=w/x\), and the
branches are \(Y=r^2, W=\varepsilon r^3\). Their intersection has
length three, one less than the original contact of the branches
\(y=r^3,w=\varepsilon r^4\) in \(z=1\). At \([0:0:0:1]\), use
\(r'=y/w\), \(X'=x/y\), and \(Z'=z/y\). The equations there are
\(X'=r'^2, Z'=\varepsilon r'^3\), with the same contact length.

For the actual \((4,5)\) pair the product closure has completed local
ring at the first endpoint image
\[
 k[[r,W]]/\big((W-r^3)^3(W+r^3)^2\big).
\]
Indeed in \(z=1\) substitute \(x=r,y=rY,w=rW\) into \(F\). After
division by \(r\), its reduction at \(r=0\) is \(Y\), so the strict
carrier is smooth there with parameters \(r,W\). The two strict
branches are \(W=\pm r^3\). On this smooth surface the pullback of
the mate has these two divisors with their generic orders, and can
also have a divisor along \(r=0\). Saturating by \(r\) removes that
divisor and gives the closure from \(r\ne0\). The opposite chart in
\(w=1\) gives the same presentation with \((r',Z')\).
[Blowup charts and schematic closure](https://stacks.math.columbia.edu/tag/01OF)

The product therefore keeps both multiplicities at each end while
reducing the contact length by one. The ratio \(q\) still takes the
two different limits on the two branches at each common point.
The moving-quadric residue compares contributions of those same
branches with opposite endpoint orientation. Its identity uses cuts
by unused quadrics.
[Endpoint reciprocity](quadric_pencil_endpoint_residues.md#what-global-reciprocity-establishes)

On a reduced branch with a different mark \(q_i\ne\varepsilon\), the
equation of \(Q_\varepsilon\) restricts to \((q_i-\varepsilon)zw\). Its
divisor is four times each shared endpoint. The punctual nilpotents in
the torus fiber instead lie on the branch contained in \(Q_\varepsilon\).
On that smooth quadric one removes the common reduced quartic as a
Cartier factor of each restricted equation. In the example the residual
divisors have classes \((3,1)\) and \((4,2)\), so their intersection
has length ten. The actual residual ideal and its inclusion in the
full scheme fiber determine the support and multiplication of that
length. This subtraction takes place on the quadric sections.
[Residual intersections on the used quadrics](two_support_overlap_quadric_residual.md#the-graph-fibers-distinguish-the-two-marks)

### Matching sections before taking residues

The two charts of the product specify how to compare the equations
before extracting a scalar. In the notation above, the transition on
the coordinate torus is
\[
 r'=Y/W,\qquad X'=1/Y,\qquad Z'=1/(rY),\qquad w/z=rW.
\]
For a homogeneous form of degree \(d\), let \(f_0\) and \(f_\infty\)
be its raw representatives with \(z=1\) and \(w=1\). They satisfy
\(f_0=(rW)^d f_\infty\) after substitution on the overlap. For strict
equations one first restores the powers removed along the exceptional
divisors. Thus both ends must come from the same degree-\(d\) section
with the same coefficients. A pair of local ideals, each with the
desired curve multiplicities, supplies only part of this requirement.

For a prescribed reduced arrangement the two endpoint interpolation
spaces compute the global section space by their intersection after
this transition. A complete intersection must have the required
degree-by-degree spaces from ambient forms. For a specified thickening
the corresponding map imposes both endpoint conditions on one space
of sections. Its kernel is the space of sections downstairs.
[Global section gluing](transverse_chow_quadric_graph_gluing.md#global-section-gluing-from-the-hilbert-polynomial-to-the-actual-graded-maps)

For example, keep the four distinct marks \(q_i^4=1\) in type \((4,4)\).
The points \((U_i,V_i)=(q_i,1)\) give the binomial complete intersection.
The points \((q_i/(1-2q_i),1/(1-2q_i))\) have the same spectrum but lie
on \(V=1+2U\). On a line \(V=A+BU\), the homogeneous quartic sections
require \(e_2-B e_3+B^2e_4=0\), with \(e_j\) the elementary symmetric
functions of the \(q_i\). Here this value is \(-4\). Thus the second
arrangement fails realization in that bidegree despite having the
same entire spectral polynomial and the same spectral residues.
This uses the reduced quartic classification. For general repeated
supports the paired endpoint charts specify the matching problem, and
the realizable embedded structures still have to be determined.
[Reduced quartic section equations](marked_arrangement_forgetful_geometry.md#2-the-full-ordered-reduced-44-model-including-constant-v-carriers)

### Tracing the extra length in the paired endpoint chart

Take the intrinsic torus degeneration of the explicit pair toward
\(P=[0:0:0:1]\), and use \(t=\lambda^5\) as the parameter for the
equations. In \(w=1\) put \(b=x-y^3\). Let \(C_\varepsilon\) be the
algebra of the cut of the full flat family by \(z=\varepsilon xy\).
The quotient by its \(t\)-torsion is the flat closure of the cuts
from \(t\ne0\). Tensoring that exact sequence with \(k[t]/(t)\) shows
that the kernel in the special fiber is the special fiber of the
torsion module. This is the length-four difference in the
[ordinary ambient cuts](two_support_overlap_quadric_residual.md#cutting-after-taking-the-limit).

For \(\varepsilon=1\) the torsion in \(C_+\) is generated by
\(g_+=b(y^5+\tfrac32 b y^2+t)\); for \(\varepsilon=-1\) use
\(g_-=b^2\). On either quadric its annihilator is \((t,b,y^4)\).
Thus the four classes in the special fiber are \(g,yg,y^2g,y^3g\).
The action on the parameter is already zero over \(k[t]\), and after
base change to the orbit parameter it is killed by \(\lambda^5\).

Form the paired image of the moving scheme first, then take its flat
closure in the endpoint chart. At \(P\) put \(X=x/y\), \(Z=z/y\) and
\(B=X-y^2\), so \(b=yB\). This closure is given by pulling back the
moving equations and saturating by \(ty\). The strict quadric is
\(Z=\varepsilon yX\). After that cut the torsion is generated by
\[
 \widetilde g_+=B(y^5+\tfrac32 B y^3+t),\qquad
 \widetilde g_-=B^2,
\]
with annihilator \((t,B,y^3)\) in either case. Equivalently, the
flat closures of these cuts again have residual length ten, and
the ordinary cuts of the central paired image have residual length
thirteen. The ambient-to-paired map on the torsion is substitution:
\[
       g_+\longmapsto y\widetilde g_+,
       \qquad g_-\longmapsto y^2\widetilde g_-.
\]
It has image of length two on the plus quadric and length one on the
minus quadric. The two different powers of \(y\) come from the order in
the transverse coordinate \(b\) in the displayed generators.

These assertions about the moving families can be checked by
saturating the two cut ideals by \(t\). In each case saturation adds
the indicated generator, and the colon by that generator gives the
annihilator. The highest-weight parts of a Gröbner basis of the
original paired image also give the two central cut ideals
\((B^3,B^2y^5,By^8)\) and \((B^3,B^2y^3,By^{10})\).
Run `Singular -q` on the [exact saturation and colon calculation](actual_pair_to_chow_transfers.support/endpoint_cut_comparison.sing).

At the other end, \(z=1\), the limiting carrier equation is
\(y-x^3\); together with either used quadric it already gives the
reduced quartic there. In the paired chart the corresponding
equation is \(Y-r^2\), with \(r=x/z\) and \(Y=y/x\). The above
comparison disappears on the overlap because \(y\) is invertible
there. If one instead takes the strict paired images of the *already
specialized cuts*, both torsion modules disappear too: that closure
starts with the common reduced cut off the endpoint. Thus the
nonzero comparison belongs to how each family fills in the
destination endpoint. [Strict transform and exceptional support](https://stacks.math.columbia.edu/tag/080C)

## The generic plane through the two endpoints

A plane in the pencil \(y=\tau x\) reads both coordinates of a
translate. Write its homogeneous Chow mark as \([w_i:u_i:v_i]\) and,
on the interior, put \(U_i=u_i/w_i,\ V_i=v_i/w_i\). In the generic
plane over \(k(\tau)\), the two points of the translate away from the
fixed line \(L=V(x,y)\) form the divisor
\[
 \Delta_i:\qquad x^2=(\tau/U_i)z^2,\qquad
 w=(V_i/U_i^2)\tau^2z .
\]
Indeed \(y/x=U_i(t/s)^2\) on its parametrization. The spectral mark
alone would give only the ratio \(U_i/V_i\).

Let an integral degree-\(a\) carrier contain the distinct marked
curves and be regular at their generic points. Remove the fixed line
with its full multiplicity \(e\) from its generic plane section.
Assume the residual curve is geometrically integral and reduced. On
its normalization \(B\) over \(\overline{k(\tau)}\), write \(H\) for
the pullback of the plane hyperplane class. A degree-\(b\) mate with
entire cycle \(\sum n_i[C_i]\) restricts to an effective divisor
\[
             bH\ \sim\ \sum_i n_i\Delta_i+\sum_P\alpha_P P,
             \qquad \alpha_P\ge0 ,
\]
where the last sum runs over points of \(B\) mapping to the physical
endpoints. Away from \(L\), the plane is the generic fiber of \(y/x\).
The carrier is smooth along the generic part of each marked curve,
and \(y/x\) is separable of degree two there. Thus the section cuts
each of the two points transversely to the reduced curve, with the
mate order \(n_i\). All further zeros must lie over the endpoints
because the mate has the stated entire support. Since
\(\deg H=a-e\) and \(ab=4\sum n_i\), the endpoint orders total
\(b(a/2-e)\). In particular, modulo the classes of points over the
endpoints one obtains the necessary relation
\[
                  \sum_i n_i\bigl(a[\Delta_i]-4[H]\bigr)=0 .
\]

The coefficient of \(H\) is fixed by the ambient degree. On the
[explicit quintic](quintic_mate_plane_cubic.md), the residual section
is a smooth cubic. Its marked divisor classes, including the endpoints,
force the unique weight ratio in every mate degree. The
[moving-carrier comparison](quintic_mate_family.md) gives opposite
weights at \(\kappa=\pm1\) and excludes entire translated mates at all
other parameters of that pencil in characteristic different from two. Within the
family \(G+LF\) of the original ideal, a [direct contact bound at the
shared endpoints](quintic_endpoint_contact.md) forces the original ratio
on every generator in characteristic different from two. In general
a relation on the generic plane leaves open effectivity with the actual
endpoint orders, vertical divisors on the surface, and extension to a
global mate section. Reducible generic sections and carriers singular
along the generic marked curves need their own branch data.

## Follow the same pair through the forgetful maps

Start with the actual \((a,b)\) ideal, not a choice of abstract generic
Artin algebra or its cycle. There are two maps out of this source:
the homogeneous Chow form records its **weighted** cycle; the finite
projection retains its quotient algebra with the original coordinate
multiplications. Specializing the full ideal, passing to the normalization
of a fixed carrier, cutting a residual, and taking an endpoint graph
are different operations on the second side. Some have the same
effect on the first side, but their scheme errors do not agree.

The organizing comparison is
\[
  (F,G)\quad\longmapsto\quad
  \text{embedded CI ideal}\quad\longmapsto\quad
  \text{full paired Chow cycle}\quad\longmapsto\quad
  \mathcal H(A,B)\quad\longmapsto\quad h_1 .
\]
The first arrow forgets changes of generators (including higher
equation shears), the second forgets embedded transverse structure,
and the third forgets positions within each smooth spectral quadric.
The fiber of each arrow is a different object. The last coefficient
can also be read *before* forgetting: the binary CI residue is
\(\Theta=2M_1=-2h_1/h_0\), the Hilbert pullback is
\(\Theta\,dz\wedge dw\), and the trace of \(y\) on the longitudinal cusp
graph is \(sM_1\). On the cycle side, the degree-one boundary class of
the normalized norm and effective Cartier descent on \(X^\dagger\)
give the same test. These are equivalent readouts, not independent
equations on the image. See the [first-jet theorem](residue_cycle_and_scheme.md),
[Hilbert projection](chow_hilbert_symplectic_form.md), [actual order](marked_cusp_trace_modules.md),
and [Cartier test](quadric_residual_cartier_geometry.md).

All these forgetful steps are explicit for an entire translated \((4,5)\)
intersection. Fixing the spectrum \(3[q]+2[-q]\) leaves a common scale
for its two Chow factors. Fixing those factors leaves one parameter for
the ideal. Fixing the ideal fixes its quartic line and specifies its
quintic up to scalar and addition of a linear multiple of the quartic.
The two free parameters above \(q\) vary independently over the reduced
realized Chow orbit. [Classification and product](../../results/quartic_quintic_ideal_fiber.md#geometry-of-the-fiber)

| Operation on the source | What the older work transfers | Where the transfer stops |
|---|---|---|
| **Restrict a mate to its carrier** (carrier normalization, spectral roots, global equations) | For an actual fixed carrier, a mate gives one polarized Cartier equation with its full inverse support. The [toric quartic](fixed_carrier_chow_arrangements.md#exact-realization-by-a-mate-on-x) forces the three gaps \(1,2,5\). The [intermediate carrier](quadric_residual_cartier_geometry.md#a-surface-that-retains-exactly-the-first-gap) retains precisely gap \(1\); unlike the original quartic's conductor, it tests exactly \(h_1=0\) for any spectrum. The [elliptic root comparison](../carriers/elliptic_contact_and_spectral_comparison.md) shows where a full Picard class, actual kernel saturation and ambient source lift are separate. | An actual mate on its own carrier does not uniformly transfer to a section cutting the weighted representative on \(X^\dagger\): R-0089 has a non-Cartier spectral representative. A factorization after normalization or torsion of an unrelated class does not furnish this section. |
| **Take the full intrinsic limit at fixed Chow cycle** (torus limits, embedded quotients, normal geometry) | The moment is constant. An invariant ACM pure hull, or an operator-stable free filtration satisfying the parity criterion, then suffices. The [full-ideal comparison](../normal-geometry/source_specialization_and_linkage.md) identifies the section-defect head with actual-family torsion under its hypotheses; the [flat transform](chow_hilbert_source_geometry.md#5-a-flat-transform-retaining-the-actual-degeneration) retains the original multiplication operators. | Both opposite pure hulls of an actual balanced CI can be non-ACM. A normal initial ideal along \(C\), graded section hull, and finite endpoint quotient retain different filtrations; neither the known Rao head nor flatness of a modified base cancels the marked pairing. |
| **Remove a layer or link to a proper residual** (residual construction, local cohomology, normal geometry) | The [actual attachment identity](../local-cohomology/actual_pair_coregularity.md#actual-attachment-equation-modules-are-the-dual-annihilator-layers) identifies attachment equation modules with linked dual-annihilator layers. The [square-zero two-link calculation](marked_pairing_rao_socle.md) identifies the marked Rao classes by *the same divisor cut by both planes* in the covered range. It is an example of getting the section comparison before taking a trace. | Every split has [an actual link inside a specified CI](spectral_subcycle_linkage.md#deletion-inside-a-specified-actual-complete-intersection) after choosing pure generic ideals. Chow factors alone give neither those ideals nor the second auxiliary CI and its marked pairing. At higher nilpotent order the [actual annihilator/cofactor comparison](higher_nilpotent_marked_pairing.md) needs ambient interpolation and the actual marked lifts. |
| **Cross the carriers by an involution** (embedded quotients, carrier geometry, residues) | Product and link identities are additive on weighted cycles whenever the cuts are proper. A single sign-eigen equation makes the norm cut invariant without importing a new component. In general the [sign-cross residue](crossed_endpoint_residue_geometry.md) counts all branches over the relevant plane, including nontranslated ones. The one-quadric [ruling calculation](../carriers/quadric_rulings_and_nodal_carriers.md) independently excludes smooth/nodal actual carriers along that support. | Simple moving singularities can change the ruling correction without a crossed residue. The [inversion trace](inversion_twisted_crosses.md) can change even under an allowed generator shear of a fixed ideal. The raw trace therefore cannot be a function on the source-ideal space; seeking an invariant comparison must precede averaging. |
| **Specialize a family through the balanced locus** (Chow forgetful geometry, conductor, arithmetic) | The [relative spectral image](spectral_carrier_genus_and_limits.md#the-relative-image-and-its-exact-base-change-defect) computes the precise Tor term behind its one embedded cusp point. The formula includes root collisions without choosing their labels. On actual integral characteristic-zero source bases the jumping parameter is the marked residue. [Integral first jets](../../results/integral_first_jet_lifting.md) separately control that source scalar on mixed-characteristic traits. | The weighted image and the actual graph are different: the ring generated by the actual endpoint operator sees a minimal polynomial, while the weighted representative sees the characteristic polynomial. Even when they agree generically, the [cyclic order comparison](strict_cusp_graph_gap.md#comparing-the-actual-and-canonical-orders-when-the-spectrum-is-cyclic) shows their integral indices can vary at fixed cycle and fixed strict cusp gap length. In positive characteristic a multiplicity divisible by \(p\) kills the first coefficient while deeper fixed-carrier gaps can remain; neither this cancellation nor the Tor calculation lifts the equations. |

### What to use together

For a proposed boundary or factor-deletion argument, name the
**actual embedded family**, which limit or colon is taken, and which
map carries the residue frame or the polarized section across it.
Test that map against the
[fixed-cycle sources with different liftable translated arcs](actual_ci_chow_deformation_geometry.md#the-fixed-chow-point-does-not-determine-liftable-translated-splittings),
the [both-non-ACM limit control](intrinsic_limits_linked_rao_defects.md),
and the [generator-change control](inversion_twisted_crosses.md).
Together these distinguish losing the embedded ideal, losing flat
sections, and failing to descend through generator changes. None can be
repaired by just retaining more coefficients of the same cycle.

The first positive model to reuse is the proper two-link comparison: it
produces a common divisor before reading either endpoint residue. [Pure strict graph formation
preserves the first link's colons](spectral_subcycle_linkage.md#what-the-actual-strict-graph-preserves).
It identifies the exact submodule of a linked dualizing module that
comes from the graph: intersect its actual residual ideal with the
conductor. This does not transport the second link's two plane sections.
Also, [flat special fibers can change the colon](spectral_subcycle_linkage.md#the-embedded-cusp-point-changes-the-special-residual),
on the canonical spectral surface. This happens [even in a family
of proper actual CIs whose original linked pieces specialize purely](spectral_subcycle_linkage.md#the-discrepancy-can-occur-over-a-family-of-actual-proper-pairs):
the error is the embedded cusp point of the relative *image* of each
factor. Recomputing pure representatives hides that discrepancy.

Two actual restrictions give further comparisons. On the
[reversed quartic family](elliptic_line_carrier_restriction.md)
a plane section receives a map from the marked cusp. It yields the
divisor relation for any entire mate; the Weierstrass quintics with
residual \(8L\) instead have a measurable Cartier correction there.
The two [flat actual links](elliptic_line_residual_specialization.md)
can carry different punctual modules at a common defect length.
For an entire quartic–quintic pair the same global mate must also cut
the prescribed divisors on each [residual quadric section](two_support_residual_conics.md).
Their degrees and endpoint contact exclude the one-character carrier.
On the two-character overlap those conditions are compatible with
the actual nonzero-moment source R-0089; they do not exclude that locus.

The conductor criterion tells whether a specified section transfers;
it does not produce a new section from the equations. Keep it as a
resource if a relation on actual sources calls for that transfer. The
[strategic owner](../../investigations/proof-audit/knowledge-gain-priorities.md#current-choice-and-reassessment)
selects further work in light of the failed universal vanishing claim.
These transfer criteria remain resources for specified balanced classes
and for the original sole-support question, rather than a general
mechanism forcing every translated cycle to be balanced.
