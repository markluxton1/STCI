# Fixed Chow cycles, endpoint residues, and involution crosses

**Scope.** Characteristic zero, in the fixed ambient \(\mathbf P^3\).
This note preserves the December 2 discussion and tests a specific
question: can one vary crossed residual curves without changing the list
of translated quartics they can contain? The inversion-twisted example
below answers yes and detects residual support by a nonzero trace. It is
a control on the crossed geometry, not an example of nonzero moment for
an entirely translated CI.

Use \([z:x:y:w]\), the intrinsic action
\(T_\lambda=\operatorname{diag}(1,\lambda,\lambda^3,\lambda^4)\), and
\(\tau=T_{-1}\). The two marked endpoints are \(p_0=[1:0:0:0]\) and
\(p_\infty=[0:0:0:1]\). The spectral mark is the restriction of
\(q=xy/(zw)\) to a translated component. A cycle
\(Z=\sum m_i[C_i]\) has \(M_1(Z)=\sum m_i q_i\).

## 1. What the fixed fiber does and does not ask

A Hilbert–Chow fiber at \(Z\), with the Hilbert polynomial fixed,
contains the embedded schemes of cycle \(Z\). The cycle fixes the
generic lengths but not the embedded generic Artin ideals or finite
point structure. For a pure curve, the embedded generic ideals determine
the curve by contraction; no additional gluing choice remains. Fixing
only the reduced support differs: the weights can differ between
schemes, though they are locally constant in a connected flat family
with that fixed support (its degree is constant, yielding a finite set of
possible geometric cycles). See the
[full fiber](../../arguments/torus/full_chow_scheme_fibers.md)
and [CI recognition](../../arguments/torus/chow_fiber_ci_recognition.md).
The central length–socle test decides a specified pure lift, not whether
there is such a lift over a given cycle.

For every actual source over a fixed cycle, the intrinsic orbit stays
over that cycle and its Hilbert limits retain \(M_1\). We need neither
a classification of CI points nor a limit that remains a CI. An
invariant **ACM pure hull** suffices by
[parity](../../arguments/torus/chow_acm_parity_vanishing.md#4-consequences-for-full-torus-limits).
The [(20,8) control](../../arguments/torus/intrinsic_limits_linked_rao_defects.md#linked-rao-modules-and-fixed-chow-variation)
has two non-ACM pure orbit limits, but varying the shear
\((P^5+sHQ,Q^2)\) in the same actual CI fiber reaches the invariant CI
\((P^5,Q^2)\). Thus a useful representative need not be in the closure
of one orbit. Whether enough cycles admit such a representative in the
closure of their CI locus remains open.

There is a distinct question about arcs **leaving** a fixed Chow fiber
while remaining entirely translated. The
[existing (8,8) comparison](../../arguments/torus/actual_ci_chow_deformation_geometry.md#identical-chow-cycles-with-different-actual-source-differentials)
uses \(I_\mu=(P^2+\mu HQ,Q^2)\), where
\(P=x^4-z^3w,\ Q=y^4-zw^3,\ H=z^3x\). The unrestricted Chow
differentials differ along the fixed fiber, but the previously examined
distinguishing vector leaves the translated incidence.

There is also a distinction for actual translated arcs. At \(\mu=0\),
the family
\[
 (P^2,Q^2-t^2(zw^3)^2)
\]
splits each weight-four component into two weight-two translates, all
on \(P=0\). Indeed each \((P,Q\pm tzw^3)\) has cycle given by the
four roots for \(y^4=(1\mp t)zw^3\); the four translated quartics
exhaust its degree, and Cartier additivity gives the weights. The
displayed pair is a relative CI: the central sequence is regular, and
over the completed parameter the quotient is flat by the regular
sequence criterion. For \(\mu\ne0\) that same Chow arc cannot lift
through \(I_\mu\), even allowing both generators to move. At one of the
original points on \(z=w=1\), choose formal coordinates \(P,Q\)
(their respective \(x,y\) derivatives are nonzero). In any putative
lift, an equation limiting to \(P^2+\mu HQ\) exists by lifting the
degree-eight generator space. Its special \(Q\)-derivative is nonzero.
Hence it determines a single formal \(Q\) for every \(P,t\); the two
prescribed branches have the same \(P=0\) and distinct \(Q\). This
distinguishes actual liftable splittings, not values of \(M_1\) on the
fixed fiber. The exhibited moving cycle is balanced.

## 2. The sign-product square and its endpoint form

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
Compare the [norm theorem](../../arguments/torus/sign_symmetry_and_actual_sources.md#1-one-sign-eigen-equation-is-sufficient)
and [crossed parity pencil](../dec01-cuspidal-family/endpoint-framing-and-crossed-carrier.md#7-independent-parity-pencils-and-the-fixed-carrier).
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

A [framed reflection](../../arguments/torus/nilpotent_endpoint_reflections.md#the-marked-first-order-test)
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

## 3. Locate the crossed residual contribution

The mixed residue has a branch account that also works for the crossed
cut. For any proper pair disjoint from the projection center, use the
meromorphic differential on the normalizations of its reduced curves
\[
 \omega_t=\frac{x\,dy-y\,dx}{zw-txy}.
\]
The numerator and denominator scale by the same square under change
of projective frame; the derivatives of the scale cancel in the
numerator. On \(z=1\) write the generic branch coordinates as functions
of \(w\) over its separable fraction field. The
[projection-change identity](../../arguments/torus/contact_jacobians_and_hamiltonian_actions.md#the-actual-socle-and-a-projection-change-lemma)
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
in the [endpoint residue theorem](../../arguments/torus/quadric_pencil_endpoint_residues.md#exact-endpoint-responses-including-repeated-components).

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

Continue with the [inversion square and its nonzero crossed control](inversion-twisted-cross.md)
or the [moving A-type root comparison](moving-a-type-roots.md), where a
large ruling correction and zero crossed branch residue coexist.
