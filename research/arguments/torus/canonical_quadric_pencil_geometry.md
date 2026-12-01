# Canonical quadrics: fixed incidence and first-moment geometry

Work over an algebraically closed field of characteristic zero. For a
translated quartic use its homogeneous residual Chow factor
\[
 P_i=[w_i:u_i:v_i],\qquad
 C_i=[w_i s^4:w_i s^3t:u_i st^3:v_i t^4],\qquad w_i u_i v_i\ne0.
\]
Its unique quadric is
\[
 Q_{[u_i:v_i]}=V(v_iA-u_iB),\qquad A=x_1x_2,\quad B=x_0x_3.
\]
For the effective cycle \(Z=\sum_i n_i[C_i]\), set \(m=\sum_i n_i\) and
\[
 \mathcal H_Z(A,B)=\prod_i(v_iA-u_iB)^{n_i}
 =h_0A^m+h_1A^{m-1}B+\cdots+h_mB^m.
\]
The [classical Chow restriction](chow_section_spectral_geometry.md#from-the-classical-chow-form-to-the-spectral-polynomial)
produces this binary form. On the translated interior \(h_0\ne0\), and
the familiar scalar is \(M_1=-h_1/h_0=\sum_i n_i u_i/v_i\).
The geometric interpretations below apply to **every** such cycle;
their relation to actual CI equations is considered separately.

**Review (November 30, 2026).** Independent proof reconstruction checked
the fixed incidence, singular graph, polar and doubled-boundary criteria,
projective second fundamental forms, ruling bound and its recovery and
restriction-rank corollaries, residue comparison and unchanged-quadrics
example. The smooth-member scope was clarified.
The synthesis below compares these with the existing modulus, symplectic,
source-restriction and cycle-recovery accounts; universal vanishing
remains at the existing proof boundary.

## What every pair of quadrics already shares

The two singular pencil members are
\[
 Q_0=V(A)=V(x_1)\cup V(x_2),\qquad
 Q_\infty=V(B)=V(x_0)\cup V(x_3).
\]
If \([u:v]\ne[u':v']\), their two equations span \(A,B\), so
\[
 Q_{[u:v]}\cap Q_{[u':v']}=V(A,B)
 =L_{01}\cup L_{02}\cup L_{13}\cup L_{23}
\]
scheme-theoretically, where \(L_{ij}=\langle e_i,e_j\rangle\).
The ideal \((x_1x_2,x_0x_3)\) is the reduced squarefree monomial
ideal of this quadrilateral. On any smooth member, opposite lines
belong to the same ruling. Distinct smooth members meet transversely at a
general point of a base line and have the same tangent plane at
each vertex:
\[
 T_{e_0}Q=V(x_3),\quad T_{e_1}Q=V(x_2),\quad
 T_{e_2}Q=V(x_1),\quad T_{e_3}Q=V(x_0).
\]
These assertions follow directly by differentiating \(vA-uB\).
Thus common lines, vertex tangencies and their ordinary pairwise
intersection schemes do not distinguish balance.

At a general point of a base line, \(A,B\), in a common local
trivialization, are regular normal parameters. The normal cone of
the weighted quadric union has equation \(\mathcal H_Z(A,B)\):
the spectral marks are precisely its weighted normal directions.
The graph \(vA-uB=0\) in \(\mathbf P^3\times\mathbf P^1\)
is the blowup of the regular-sequence ideal \((A,B)\); it separates
the quadric strict transforms into fibers and records those
directions in its exceptional locus. This graph need not be replaced
by a smooth model: it has four ordinary threefold nodes, at
\((e_0,Q_0),(e_3,Q_0),(e_1,Q_\infty),(e_2,Q_\infty)\).
For example its local equation at the first is \(yz-ut=0\).

## A mean quadric and an infinitesimal intersection criterion

Repeated polarization at the marked pencil point \([A:B]=[1:0]\)
gives
\[
 \partial_A^{m-1}\mathcal H_Z
  =(m-1)!\big(mh_0A+h_1B\big).
\]
It therefore defines a pencil member
\[
 \overline Q_Z=Q_{[-h_1:mh_0]}.
\]
This definition is homogeneous in every Chow-factor representative.
In the usual scalar comparison its parameter is \(M_1/m\), the
multiplicity-weighted mean. The ordered pair \(Q_0,Q_\infty\)
matters: simultaneous rescaling of the spectral parameter preserves
balance, whereas arbitrary projective reparametrization need not.
In particular
\[
 \boxed{h_1=0\quad\Longleftrightarrow\quad\overline Q_Z=Q_0.}
\]
The mean quadric is then the distinguished reducible member even
though every component quadric is smooth. This is a polar of the
**binary spectral form**, followed by substitution of \(A,B\);
it is not an iterated ambient polar of the degree-\(2m\) hypersurface.
Classical homogeneous polarization is discussed in Dolgachev,
[*Classical Algebraic Geometry*, §1.1.1](https://sites.lsa.umich.edu/idolga/wp-content/uploads/sites/1334/2024/08/CAG.21.pdf).
For two equally weighted members, balance says that their marks
are harmonic with respect to \(Q_0,Q_\infty\). For larger
configurations it is a collective polar condition, not pairwise
harmonicity.

There is a scheme-theoretic version of the same geometry. Put
\(D_Z=V(\mathcal H_Z(A,B))\), the weighted union of the quadrics,
and use the normalized equation
\(\bar\ell=A+h_1B/(mh_0)\) for \(\overline Q_Z\). Then
\[
 \mathcal H_Z(A,B)\equiv h_0\bar\ell^m\pmod{B^2}.
\]
Consequently
\[
 D_Z\cap 2Q_\infty=(m\overline Q_Z)\cap2Q_\infty,
 \qquad
 \boxed{h_1=0\ \Longleftrightarrow\
 D_Z\cap2Q_\infty=(mQ_0)\cap2Q_\infty.}
\]
Here intersections and repeated hypersurfaces are schemes. For the
converse, localize at a generic base line. The class
\(A^{m-1}B\) is nonzero modulo \((A^m,B^2)\), so equality of
the ideals forces \(h_1=0\). The same calculation proves uniqueness
of the mean member among pencil members with this property.
This strengthens the ordinary identity
\(D_Z\cap Q_\infty=(mQ_0)\cap Q_\infty\), which holds for every
arrangement. It is an intersection statement on the doubled boundary,
not tangency of hypersurfaces at points where neither is present.

This is also an ambient realization of the existing
[generalized-Jacobian modulus condition](spectral_boundary_modulus.md#1-depression-is-a-first-order-boundary-trivialization).
On the spectral chart at infinity, with local parameter \(z=B/A\),
\(\mathcal H_Z/(h_0A^m)=1-M_1z+O(z^2)\).
Thus the coefficient condition, the modulus-\(2\infty\) trivialization
and the doubled-quadric intersection are the same first-order datum.
The ambient intersection is supported on the base quadrilateral.
On the graph of the pencil, the separated spectral fibers do not meet
the infinity fiber; one must retain the normalized rational function,
not merely intersections of strict transforms, to retain this datum.

## Second fundamental forms at the two avoided vertices

At \(e_1\), use the local chart \(x_1=1\) and coordinates
\((z,y,t)=(x_0,x_2,x_3)\). Each smooth quadric is exactly
\[
 y=(u_i/v_i)zt.
\]
All have tangent plane \(y=0\). Their quadratic graph terms,
or second fundamental forms in the common tangent and normal spaces,
are \((u_i/v_i)zt\). Thus
\[
 \boxed{h_1=0\quad\Longleftrightarrow\quad
        \sum_i n_i\,\mathrm{II}_{e_1}(Q_i)=0.}
\]
The convention for a factor of two in \(\mathrm{II}\) does not affect
vanishing. The same statement holds at \(e_2\), with \(x_2=1\).
The second fundamental form of \(\overline Q_Z\) at either vertex
is the weighted average. This is projective differential geometry,
not an assertion about Euclidean curvature: the common tangent plane
and normal line identify the targets of the forms. A projective
change of coordinates transforms all of them by the same tensor map.
The local component of \(Q_0\) is the tangent plane itself and has
zero second fundamental form.

In contrast, at \(e_0\) the local equation is
\(x_3=(v_i/u_i)x_1x_2\), and at \(e_3\) it is
\(x_0=(v_i/u_i)x_1x_2\). Those averages involve
\(\sum_i n_i v_i/u_i\), which need not vanish for an actual CI.
The [established asymmetric example](chow_realization_moment_separation.md#11-the-two-extreme-mixed-coefficients-of-the-quadric-spectrum-equation)
has spectrum \(A^4-AB^3+B^4\): its first moment is zero and its
reciprocal moment is one. Its roots have no opposite pair.
Balance therefore means neither reciprocal balance nor pairing
the quadrics into opposites.

The location is significant: all translated quartics pass through
\(e_0,e_3\), while the line \(L_{12}\), including \(e_1,e_2\),
misses every quartic. These are exactly the centers appearing in
the [finite projection and actual first-jet formula](spectral_jacobian_first_jet_bridge.md#4-the-first-moment-is-a-perfect-residue-pairing-of-first-jets).

## What the same two CI equations add

Suppose now \(Y=V(F_a,G_b)\) is proper with entire cycle \(Z\),
so \(ab=4m\). The existing quadric-pencil interface gives:

* **Scheme containment.** \(\mathcal H_Z(A,B)\in(F,G)\), by
  the generic Artinian length bound and CI unmixedness.
* **Unused quadrics.** On a smooth nonspectral member the same
  restrictions \(F|_Q,G|_Q\), of types \((a,a),(b,b)\), meet
  only at \(e_0,e_3\), each of length \(ab\).
* **Used quadrics.** Their common curve divisor consists of the
  supported quartics on that member. Its order in the restrictions
  need not equal the generic length in the three-dimensional ambient
  intersection. Residual divisors and normal layers must be retained.

The [restriction and extension account](chow_section_spectral_geometry.md#available-tool-restrictions-of-the-two-actual-surfaces-on-the-quadric-pencil)
proves these statements and the exact gluing sequence when a quadric
is added, including repeated members. On a new distinct member,
degree-\(d\) extensions after \(r\) previous members differ by a
multiple of \(B^r\) times a section of \(\mathcal O_Q(d-2r)\).
Thus the restrictions cannot be independently chosen on each quadric.

The [common-component specialization](quadric_common_component_specialization.md)
now describes how a shared quartic divisor disappears when the quadric
moves while the surfaces stay fixed. If \(F_Q=df,G_Q=dg\), their
actual first cancellation \(\sigma=f\dot G-g\dot F\) restricts to
\(B\nu\) on the common divisor, where \(\nu\) is the ambient
conormal determinant. The factor \(B\) forces fourth-order vanishing
at both quartic endpoints. When this section cuts the common divisor
properly, the full limiting ideal is \((df,dg,\sigma)\), including
residual basepoints, and its effective endpoint contributions are
determined separately. The exact condition is that the common-divisor
order equals the ambient generic multiplicity on this member; thickness
normal to the quadric can instead make the component persist to higher
order under pencil motion.
The [higher-order calculation](quadric_higher_order_attachment.md)
retains its full vertical scheme and attachment to the horizontal
endpoint families. This attachment may live in a thick parameter fiber
and have unequal endpoint lengths, even though the ordinary horizontal
fiber has length \(ab\) at each endpoint. The actual power family
\((F,G^r)\) gives exact ideals and lengths through every order.

The elementary divisor picture already gives a useful constraint.
No smooth pencil member divides either actual generator: otherwise
its intersection with the other generator is an effective subcycle
of \(Z\), of balanced ruling class \((b,b)\) or \((a,a)\).
Every supported translate on that member instead has class \((1,3)\)
in one consistent ruling order, making equality impossible.
When \(a=b=d\), it follows that the actual equation two-plane
\(\langle F,G\rangle\to H^0(Q,\mathcal O_Q(d,d))\) restricts
injectively on every smooth member: any nonzero kernel element can
be completed to another basis of the same CI ideal, contradicting
the no-quadric-factor statement. A used member acquires a common
curve divisor; the restricted equation two-plane does not collapse.
If \(r\) distinct support quartics share a member, its nonzero
degree-\(d\) restriction contains their sum, leaving effective class
\((d-r,d-3r)\). Hence
\[
 3r\le\min(a,b).
\]
This counts distinct curves, not their ambient generic lengths.
The same argument bounds the common-divisor order after restriction;
it gives no analogous bound on \(\sum n_i\) without control of
the normal direction.

In particular, if \(\min(a,b)\le5\), distinct supported quartics
have distinct spectral marks, even when their generic multiplicities
are larger than one. The [paired spectral interpolation theorem](spectral_interpolation_and_polar_saturation.md#2-kh-is-a-partial-fraction-interpolation-function)
therefore recovers the full paired cycle from its \((H,K)\) data
throughout this degree range. Distinct curves sharing one quadric
can occur only when both generator degrees are at least six.
This sharpens the scope of cycle recovery, not recovery of the
embedded CI scheme or first-moment vanishing.

On the normalization of each curve, the universal pencil equation
has the particularly simple pullback
\[
 (\beta A-\alpha B)|_{C_i}
 =w_i(\beta u_i-\alpha v_i)s^4t^4.
\]
Its divisor on \(\mathbf P^1_{[s:t]}\times\mathbf P^1_{[\alpha:\beta]}\)
is the two horizontal endpoint sections with multiplicity four,
plus the vertical fiber over \([u_i:v_i]\). Weighting by \(n_i\)
explains both the spectral divisor and the lengths \(ab\) at each
endpoint. This cycle-level degeneration occurs for every arrangement;
the actual CI content is compatibility of the same two global
sections and their embedded structures.

Finally the first-jet theorem identifies the mean bending with
actual equation data. Expand along \(L_{12}\):
\[
 F=f_0+x_0p+x_3q+O((x_0,x_3)^2),\qquad
 G=g_0+x_0r+x_3s+O((x_0,x_3)^2).
\]
Then
\[
 \sum_i n_i\,\mathrm{II}_{e_1}(Q_i)
 =\tfrac12\operatorname{Res}_{f_0,g_0}(ps-qr)\,zt.
\]
This is the established first-jet identity expressed through the
canonical quadrics. The residue is known to vanish on the
[proved CI classes](universal_first_moment_proof_boundary.md#target-and-proved-coverage),
including every reduced translated CI. Its vanishing for arbitrary
repeated actual CIs is precisely the remaining UM1 implication.

The [existing symplectic picture](chow_section_spectral_geometry.md#geometric-meaning-of-the-existing-symplectic-identity)
uses the same quadric equation in each finite-projection fiber:
\(x_1x_2=(u_i/v_i)x_0x_3\) is a Hamiltonian level. Its quartet of
points contributes \(2(u_i/v_i)\,dx_0\wedge dx_3\) to the pulled-back
Hilbert-scheme form. Thus the summed second fundamental forms, the
Hamiltonian trace and the first-jet alternating pairing measure the
same coefficient. The geometric reinterpretation supplies no
additional isotropy condition.

## Identical balanced quadrics can carry different realization behavior

Let \(\mathrm i^2=-1\). The four factors \([1:q:1]\), for
\(q\in\{1,-1,\mathrm i,-\mathrm i\}\), form the reduced CI
\[
 x_1^4-x_0^3x_3=0,\qquad x_2^4-x_0x_3^3=0.
\]
Their quadric spectrum is \(A^4-B^4\). Replace only the last
factor by \([2:-\mathrm i:1]\). Every quadric, its multiplicity,
and all their intersection and polar geometry remain identical,
but the resulting reduced union is not a CI.

Here is a direct check. Its degree is sixteen; nonplanarity and
the distinct unique quadrics leave only CI degrees \((4,4)\).
For any quartic containing the four curves, its intrinsic weight-four
part is
\(d x_1^4+b x_0^2x_1x_2+e x_0^3x_3\).
Restriction to a curve contributes
\(w^3(dw+bu+ev)s^{12}t^4\); other weights have different binary
exponents and cannot cancel it. The first two factors force
\(b=0,e=-d\), and the changed last factor forces \(d=0\).
Thus every containing quartic vanishes at \(e_1\), which lies on
none of the four curves. Two such quartics cannot give exactly the
desired pure CI. This is the elementary vertex version of the
[existing carrier-line criterion](marked_arrangement_forgetful_geometry.md#1-general-configuration-incidence).

The example isolates the information lost by the quadric projection:
the homogeneous coordinate \(w_i\) still specifies the quartic
within its quadric, and repetitions additionally require embedded
normal data. It does not affect the necessary direction of UM1.

## Scope and resulting question

The ordinary meeting pattern is fixed. Balance has an exact elementary
meaning in the **collective second-order geometry**: its polar mean is
\(Q_0\), its second fundamental forms cancel at the avoided vertices,
and its weighted union has the specified intersection with
\(2Q_\infty\). These are equivalent presentations of the same
Chow coefficient, not extra independent equations.

The fixed-incidence and doubled-boundary ideal calculations use no
characteristic-zero assumption. Averaging requires \(m\) invertible,
and the displayed ordinary repeated derivative is used in characteristic
zero. The ruling bound also needs no characteristic-zero hypothesis;
the cycle-recovery corollary uses the characteristic-zero interpolation
theorem. The quartics' common ruling class and the requirement of the
entire translated cycle are essential to that bound.

The [same-pair restriction probe](quadric_pencil_endpoint_residues.md)
now calculates all six mixed-minor endpoint residues on the entire
unused quadric pencil, including repeated components. It identifies
\(M_1\) with the first-order response of the ambient Jacobian
residue; the intrinsic Jacobian has a compensating term that keeps
the local intersection length fixed. Global reciprocity cancels the
opposite endpoint responses and does not force either to vanish.
The critical-degree separator condition has now been identified with
\(M_1=0\) by the [normal-motion calculation](normal_motion_endpoint_restriction.md).
In the balanced case the prescribed endpoint class is already zero.
Its plane-gluing condition on the reducible infinite quadric is the
existing first-jet cofactor class, so it is a completed equivalence
rather than a separate auxiliary lifting problem still to solve.

The [attachment-position comparison](quadric_attachment_positions.md)
answers a different geometric question. Full local attachments,
including persistence in the pencil direction, permit arbitrary used
quadric positions in an explicit relative family. For the actual
fixed-carrier pairs, the same ambient mate cannot contain the first
longitudinal term of their product; this forces the weighted mean
position to vanish. The latter is the established fixed-carrier
descent proof, now compared directly with the full attachments.
The [residual-section characterization](quadric_residual_cartier_geometry.md)
realizes balance for an arbitrary arrangement as effective Cartierness
of the weighted residual representatives on a fixed partial normalization
of that quartic carrier. It isolates the first missing coefficient;
full descent to the original carrier would impose additional conditions
that actual CIs need not satisfy. Both global equations are retained in
the finite graph comparison, but universal effective Cartier descent
at the cusp is not proved.
Its [geometric development](spectral_carrier_genus_and_limits.md)
identifies a one-unit genus jump on the balanced locus and a single
embedded cusp point in the flat limit of unbalanced representatives.
All pure representatives remain ACM in their new \(\mathbf P^4\)
embedding; their effective Cartier and complete-intersection structure,
rather than ACMness alone, distinguish balance.

The synthesis with the modulus, Hamiltonian, residue, normal-structure,
carrier and interpolation accounts yields the recovery and restriction-rank
corollaries above but no further vanishing implication. Further manipulation
of the spectral polars retains only the unchanged quadric data in the
explicit CI/non-CI comparison. Progress beyond this bounded comparison
therefore needs new information from actual sources, rather than another
reexpression of the same coefficient; no new proof program is selected here.
