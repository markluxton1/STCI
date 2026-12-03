# Crossed signs: the endpoint residue and its residual branches

Work over an algebraically closed field of characteristic zero. Use
\([z:x:y:w]\), the intrinsic action
\(T_\lambda=\operatorname{diag}(1,\lambda,\lambda^3,\lambda^4)\),
and \(\tau=T_{-1}\). Write \(p_0=[1:0:0:0]\) and
\(p_\infty=[0:0:0:1]\). The spectral mark is the restriction of
\(xy/(zw)\) to a translated component, and \(M_1\) is the sum
of the marks weighted by their generic lengths.

The [entire-cycle residue formula](quadric_pencil_endpoint_residues.md)
reads the original moment at either endpoint. The same ordered residue
still makes sense on the sign cross, which need not consist of
translates. The norm square relates the two, and normalization locates
the crossed contribution on actual branches. A moving surface
singularity and a contribution to this residual trace are different
kinds of data.

## The sign-product square and its endpoint form

For \(Z=[V(F,G)]\) entirely translated, write
\(W_\tau=[V(F,\tau G)]\). The other corners are \(Z\) and
\(\tau W_\tau=[V(\tau F,G)]\), since every translated curve is
\(\tau\)-stable. All four pairs miss the projection center \(z=w=0\):
on it the binary restrictions are unchanged up to scalar, and the
original restrictions are coprime. Hence all pairs are proper. Cartier
divisor additivity gives
\[
\begin{aligned}
 [V(F,G\tau G)]&= Z+W_\tau,\\
 [V(F\tau F,G)]&= Z+\tau W_\tau,\\
 [V(F\tau F,G\tau G)]&=2Z+W_\tau+\tau W_\tau.
\end{aligned}
\]
The equalities are of cycles, not disjoint-union decompositions.
If \(F\) is a sign eigenform, \(W_\tau=Z\) and the first product gives
an invariant CI with cycle \(2Z\). Parity therefore gives \(M_1(Z)=0\).
This works equally if one can reach a new source with an eigen-equation
and cycle \(rZ\), \(r>0\); preserving degrees is not necessary.
Compare the [norm theorem](sign_symmetry_and_actual_sources.md#1-one-sign-eigen-equation-is-sufficient)
and [crossed parity pencil](../../investigations/dec01-cuspidal-family/endpoint-framing-and-crossed-carrier.md#7-independent-parity-pencils-and-the-fixed-carrier).
In particular the existing first-jet pairing for the crossed pair is
the negative of the original; this is not a new moment theorem for the
residual cycle.

Put \(t=zw/(xy)\) for the endpoint quadric family, distinct from the
intrinsic torus parameter. In either completed chart restrict to
\(zw=txy\); call the restricted equations \(f,g,\widetilde g\), with
\(\widetilde g\) the conjugate row. The special cuts are finite since
the four projective pairs miss the projection center. Over the
completed slice ring \(R\) there is an exact sequence
\[
 0\longrightarrow R/(f,g)\xrightarrow{\ \cdot\widetilde g\ }
 R/(f,g\widetilde g)\longrightarrow R/(f,\widetilde g)\longrightarrow0.
\]
Regularity of \(\widetilde g\) modulo \(f\) proves injectivity.
Restrict the ambient Jacobian minor \(M_{03}=F_zG_w-F_wG_z\) after
differentiating. The product rule expresses the new minor as
\(\widetilde g M_{03}(F,G)+g M_{03}(F,\tau G)\).
The ordered residue transformation law then gives the sum of the two
marked residues, with the same chart volume on each cut. Apply this in
both rows. For either fixed endpoint \(e\), using the global orientation,
\[
 R_e(F\tau F,G\tau G;t)=2R_e(F,G;t)+2R_e(F,\tau G;t).
\]
Here simultaneous conjugation preserves \(t\), \(M_{03}\) covariantly,
and \(dx\wedge dy\). The same argument at \(t=0\) uses just the Artin
cuts. It gives a local comparison even when the crossed curve is not
entirely translated.

A [framed reflection](nilpotent_endpoint_reflections.md#the-marked-first-order-test)
is different. On the actual first-order endpoint family it covers
\(t\mapsto-t\). It respects the ordered residue functional and the
ambient \(M_{12}\) class, up to the **same** sign. This forces the
response \(ab+4M_1t\bmod t^2\) in the ordinary chart frame to be even.
An involution of the special algebra alone does not constrain this
derivative. Nor does ordinary sign symmetry of a local cut force
\(R_e(M_{03};0)=0\) without the entire translated-cycle condition.

For the latter distinction, take the sign-invariant proper pair
\(F=z^2x^2+y^4,\ G=x^6+y^6+wz^3xy\).
Its binary restrictions \(y^4,x^6+y^6\) are coprime.
At \(p_0\) the special cut has ideal \((x^2+y^4,y^6)\), since
\(x^6+y^6\equiv y^6(1-y^6)\bmod(x^2+y^4)\). The unit has constant
coefficient one and does not affect the socle residue. The mixed
minor reduces to \(-2xy^5\), while the ordered Jacobian for these
generators is \(12xy^5\) and the length is 12. The residue is therefore
\(-2\). The other twelve simple points on \(w=0\) have \(y^6=1\),
\(x^2=-y^4\); at each the ratio of mixed minor to ordered transverse
Jacobian is \(1/6\), giving the compensating \(+2\). The whole plane
sum vanishes, not the marked endpoint term.

## Locate the crossed residual contribution

The mixed residue has a branch account that also works for the crossed
cut. Let the pair be proper and disjoint from the projection center.
Work formally near \(t=0\), or take a finite value of \(t\) for which
the quadric \(zw=txy\) contains no reduced component of the pair.
On the normalizations of the reduced curves, use the meromorphic differential
\[
 \omega_t=\frac{x\,dy-y\,dx}{zw-txy}.
\]
The numerator and denominator scale by the same square under change
of projective frame; the derivatives of the scale cancel in the
numerator. On \(z=1\) write the generic branch coordinates as functions
of \(w\) over its separable fraction field. The
[projection-change identity](contact_jacobians_and_hamiltonian_actions.md#the-actual-socle-and-a-projection-change-lemma)
makes \(M_{03}=(xy'-yx')M_{12}\) in the relative generic socle
(primes are \(w\)-derivatives). Ordered relative CI residue takes
\(M_{12}\) times a scalar to its trace, including the generic local
length. Residue transitivity and compatibility of residue with the
field trace now express the endpoint response as the sum of branch
residues of \(\omega_t\), weighted by generic scheme lengths. At
\(t=0\) this also applies to every point of \(w=0\) or of \(z=0\).

The sum over the **whole** plane \(w=0\) is the scalar coefficient of
\(\Omega_E=\operatorname{Tr}(dX\wedge dY)\). Indeed, by generic
triangularization the coefficient is a sum of the wedge products of
the reduced sheets' \(x,y\) differentials, with the same length
weights. On the cone, Euler's equation identifies each coefficient at
\(z=1\) with \(xy'-yx'\); the homogeneous degree-zero total is
constant. Its residue against \(dw/w\) is that constant. The \(z=0\)
plane has the negative sum in the global frame, also by reciprocity
for \(\omega_0\). A wholly translated cycle has scalar \(2M_1\), as
in the [endpoint residue theorem](quadric_pencil_endpoint_residues.md#exact-endpoint-responses-including-repeated-components).

For a one-mark original cycle of total multiplicity \(m\) and mark
\(q\ne0\), let \(b\) be the total multiplicity of the translated
components in the sign cross. There are no new translated components
in this cross: the sign action fixes each one. Its translated part
contributes \(2bq\), while its total trace is \(-2mq\). Thus the
**residual part over \(w=0\)** contributes \(-2(m+b)q\), and over
\(z=0\) the opposite. This concerns the whole plane, not necessarily
its marked endpoint.

At \(p_0\) in \(z=1\), let \(r=\operatorname{ord}x\),
\(s=\operatorname{ord}y\), \(e=\operatorname{ord}w\) on a residual
branch. If \(r+s>e\), its residue is zero; at equality the leading
coefficients \(a_x,a_y,a_w\) give \((s-r)a_xa_y/a_w\). If a coordinate
is identically zero the numerator is zero. In the sole-support case
write \(C\) locally as \(y=ax^3,\ w=bx^4\). If \(F_y(p_0)\ne0\),
on \(F=0\) one can solve
\[
 y=ax^3+(w-bx^4)A(x,w).
\]
If \(e\le4r\), the correction to \(y\) has order at least \(e\).
Its contribution to \((x\,dy-y\,dx)/w\) has order at least \(r-1\)
and has no residue. The remaining term is \(2ax^3 dx/w\). Thus
\(e<4r\) gives zero; equality gives \(2ar a_x^4/a_w\).
No such conclusion is asserted when \(e>4r\).

A separate transverse test puts all the residual contribution off the
marked endpoint. Suppose both carriers are smooth at \(p_0\) for a
sole-support source of weight \(m>1\). Their conormal lines coincide:
independence would make the intersection reduced near the point.
The conormal plane is spanned by \(dy,dw\), with signs \(-,+\).
If the common line is not a sign eigenline, the conormals of
\(F,\tau G\) are independent. The crossed cut is just the reduced
\(C\) near \(p_0\), with no residual there. The opposite chart gives
the same test with \(dx,dz\). These tests distinguish endpoint contact
from genuine off-endpoint intersections. They do not rule out the
latter or address all singular carriers.

## Moving A-type roots can be residue-silent

For a hypothetical sole-support CI of generic length \(m>1\),
assume one carrier is smooth with mixed conormal at the chosen endpoint.
At \(p_0\), work with \(z=1\) and write the standard local form of a
translate as \(y=ax^3,\ w=bx^4\), with \(a,b\ne0\). Set
\(Y=y-ax^3,\ W=w-bx^4\), so
\[
 \tau(x,Y,W)=(-x,-Y,W).
\]
The smooth carrier has a local equation \(f=Y-WA(x,W)\), with
\(A(0,0)\ne0\): this condition and the coefficient of \(Y\) being
one say that both conormal components are nonzero. The actual
global first row is a unit times \(f\) locally. Restrict the
second row \(G\) to \(f=0\). Its Cartier cycle there is \(m[C]\),
so it equals \(W^mU\), with \(U(x,W)\) a unit. Lifting back gives
\(G=W^mU+fH\).

Suppose \(H|_C\) has a simple zero at the endpoint. Then
\(f,W,H\) form a coordinate system and, after absorbing an
\(m\)-th root of the unit, the mate has model
\(uv+W^m=0\). The curve meets the end of the \(A_{m-1}\) chain,
so the numerical self-intersection correction is \((m-1)/m\).
This is the moving-root model from the
[fixed-carrier defect analysis](../carriers/normal_carrier_divisor_geometry.md#the-exact-defect-budget-is-concentrated-at-common-singularities);
the [ruling comparison](../carriers/quadric_rulings_and_nodal_carriers.md#where-the-gradient-estimate-loses-its-force)
explains why the nodal gradient bound does not absorb that correction.

On \(f=0\), the conjugate row now reads
\[
 (\tau G)|_{f=0}
 =W\left[W^{m-1}U(-x,W)
 -(A(x,W)+A(-x,W))\,(\tau H)|_{f=0}\right].
\]
The even sum is a unit. The bracket has a simple \(x\)-zero
at \(W=0,\ x=0\) and defines one smooth residual branch, with
\(W\) as parameter. The factor \(W\) contributes the reduced
\(C\) once: the bracket is not identically zero on \(W=0\).
On the residual branch \(x=O(W)\), \(y=O(W)\), and
\(w=W+O(W^4)\). Therefore the differential
\((x\,dy-y\,dx)/w\) has no pole there. The branch exists but
its contribution to the [crossed endpoint residue](#locate-the-crossed-residual-contribution)
is zero.

If \(H|_C\) instead has nonzero value at the point, the bracket is
a unit and there is no residual branch at the endpoint. Both
situations give the same endpoint residue, that of the reduced
\(C\), namely \(2a/b\) in the \(p_0\) frame. For an explicit
formal control take \(f=Y-W,\ G=W^m+xf\): the crossed residual
has \(x=-W^{m-1}/2\). These are formal local assertions, not a
construction of a global sole-support CI.

### What a mate shear preserves

If \(\deg G>\deg F\), replacing the actual row \(G\) by \(G+KF\)
allows arbitrary value and first derivative of the local addition
to \(H|_C\) at the endpoint: homogeneous forms of positive degree
separate first jets on the smooth embedded curve, and the local
unit converting \(F\) to \(f\) does not affect surjectivity.
This changes neither the CI ideal nor the original cycle. It can
therefore create or remove the above moving \(A_{m-1}\) root with
no change even in the crossed marked residue at that endpoint.
The local ruling correction on this choice of mate is **not**
a pointwise payment into the crossed-residue budget.

This does not control eigenconormals, where the even sum can
vanish, the off-endpoint intersections, or pairs singular in both
rows. The simultaneous singular locus on the support survives
generator shears: on the support \(d(G+KF)=dG+K\,dF\).
The fixed-carrier formula already distinguishes moving roots
from shared singularities. A next comparison would have to
retain that shared data and the actual source, not sum local
class indices as if they were crossed residues.
