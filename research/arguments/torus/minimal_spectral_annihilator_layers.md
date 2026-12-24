# Minimal spectral annihilators and the layers of an actual CI

**Independent proof review (November 30, 2026).** Reconstructed the
derivative-colon theorem, its whole-cycle CI control, the cofactor/ruling
bounds, and the integral Frobenius transfer. A written-state review also
checked the stronger pure-support scope and the complementary-torsion
identity. These give structure and necessary degree constraints.
The [quartic–quintic counterexample](../../results/quartic_quintic_nonzero_first_moment.md) has nonzero first moment on the entire translated cycle.

Work over an algebraically closed field of characteristic zero. Put
\(S=k[z,x,y,w]\), \(A=xy\), \(B=zw\). Let \(J=(F_a,G_b)\),
\(a\le b\), be a proper homogeneous CI whose entire cycle is
\[
 \sum_i n_i[C_{[w_i:u_i:v_i]}],\qquad w_i u_i v_i\ne0,
 \qquad ab=4\sum_i n_i.
\]
On the finite-projection chart write \(q_i=u_i/v_i\) and
\(M_1=\sum_i n_iq_i\). The homogeneous vanishing condition is the
first coefficient of \(\prod_i(v_iA-u_iB)^{n_i}\).
The [endpoint theorem](normal_motion_endpoint_restriction.md#the-exact-remaining-obligation-on-the-two-global-equations)
identifies the target as
\[
 M_1=0\quad\Longleftrightarrow\quad
 M_{03}:=F_zG_w-F_wG_z\in J+(B).                         \tag{L1}
\]
Here the question is what the **minimal** spectral annihilator adds to
the [Hamiltonian inclusion](spectral_hamiltonian_source_compatibility.md)
\(D_0(J)\subset(J:P_A)\), where
\(D_0=2z\partial_z+x\partial_x-y\partial_y-2w\partial_w\).

## The derivative selects an invariant top layer

For a spectral mark \([u:v]\), let \(\ell_{[u:v]}\) be the largest
nilpotence index of \(vA-uB\) in the generic transverse Artinian
algebras of components with that mark. Define
\[
 P(A,B)=\prod_{[u:v]}(vA-uB)^{\ell_{[u:v]}},\qquad
 \ell=\sum_{[u:v]}\ell_{[u:v]},\qquad h=P_A,
 \qquad K=J:h.                                         \tag{L2}
\]
Thus \(\deg_S P=2\ell\), \(\deg_S h=2\ell-2\); these are
ambient degrees, whereas \(\ell\) is the binary degree. Generic
annihilation and unmixedness give \(P\in J\). Removing any one
factor makes it fail on at least one generic block, so this is minimal
among pencil annihilators, up to nonzero scalar.

**Top-layer theorem.** The ideal \(K\) is saturated and pure, contains
the reduced pencil polynomial \(P_{\rm red}\), and is invariant under
the intrinsic quartic torus. At \(C_i\) with mark \(q\), its cycle
multiplicity is
\[
 d_i=\operatorname{length}\bigl((A-qB)^{\ell_q-1}E_i\bigr),
 \qquad E_i=\mathcal O_{Y,\eta_i}.                       \tag{L3}
\]
This is the number of Jordan blocks of the maximum size \(\ell_q\).
Components whose largest block is smaller than the maximum at that
mark disappear.

Indeed multiplication by \(h\) identifies
\[
 (S/K)(-2\ell+2)\simeq h(S/J)\subset S/J.               \tag{L4}
\]
Its associated primes are among the curve primes of the unmixed CI.
Thus \(K\) is pure and saturated. The polynomial
\(P_{\rm red}P_A\) is divisible by \(P\), so \(P_{\rm red}\in K\).
At a surviving generic component, the other pencil factors are units;
writing \(\kappa=A-qB\), we have
\(h=\text{unit}\cdot\kappa^{\ell_q-1}\) in \(E_i\).
Consequently (L4) gives (L3), and \(K_{\eta_i}\) contains
\(\kappa\). The ambient regular two-dimensional local ring modulo
\(\kappa\) is a DVR. If \(\eta\) cuts out \(C_i\) in its smooth
quadric, then
\[
                  K_{\eta_i}=(\kappa,\eta^{d_i}).      \tag{L5}
\]
The derivation \(D_0\) preserves \(\kappa\) and the reduced curve
prime, hence the DVR maximal ideal and every power. This proves
\(D_0K\subset K\) generically; purity globalizes it. Characteristic
zero then separates the eigenspaces on each homogeneous piece, giving
intrinsic-torus invariance.

This proof only requires an unmixed homogeneous curve ideal with the
specified entire support; the two-generator and CI hypotheses are not
used. In particular \(J\subset K\) and \(D_0K\subset K\) already
imply
\[
                         D_0J\subset K.               \tag{L6}
\]
Even for the minimal annihilator, this weighted Hamiltonian inclusion
is therefore a consequence of pure translated support. Its derivation
from the two equations is valid, but the inclusion alone does not retain
an additional two-equation restriction.

## An actual CI whose top layer is not balanced

The missing property is not invariance of \(K\). It is the
Cohen–Macaulay property needed by the
[invariant ACM moment theorem](chow_acm_parity_vanishing.md#1-the-finite-flat-sign-symmetry-theorem).
That property need not pass to (L4), even from an actual whole-cycle CI.

Consider the following member of the established
[quartic-carrier family](chow_realization_moment_separation.md#11-the-two-extreme-mixed-coefficients-of-the-quadric-spectrum-equation):
\[
 F=x^4-z^3w,\qquad G=y^4-4xyw^2+3zw^3.                 \tag{L7}
\]
Their restrictions to \(V(z,w)\) are \(x^4,y^4\), so the projection
is finite and the intersection is proper. On the torus their spectral
equation is
\[
 p(q)=q^4-4q+3=(q-1)^2(q^2+2q+3).
\]
Let \(\alpha,\beta\) be the two distinct roots of the quadratic.
Then \(\alpha+\beta=-2\), \(\alpha\beta=3\), and the entire cycle is
\[
 2[C_{[1:1:1]}]+[C_{[1:\alpha:1]}]+[C_{[1:\beta:1]}].    \tag{L8}
\]
To check the scheme multiplicities, \(F\) is smooth along the dense
torus and the residual local equation is \(p(q)\) times a unit.
Its root orders are \(2,1,1\), exhausting degree \(16\); there is
no residual component. The minimal annihilator is
\[
 P=A^4-4AB^3+3B^4=(A-B)^2(A^2+2AB+3B^2),
 \qquad h=4(A^3-B^3).                                  \tag{L9}
\]
Each generic algebra has one spectral Jordan block. Thus \(K=J:h\)
is the reduced three-curve union: it is pure and generically reduced,
so equals the intersection of those three curve primes. Its moment is
\[
                    1+\alpha+\beta=-1.                \tag{L10}
\]
It is invariant but not ACM, by the cited theorem. Meanwhile the original
CI has moment \(2+\alpha+\beta=0\). In the exact sequence
\[
 0\longrightarrow(S/K)(-2\ell+2)
 \xrightarrow{\cdot h}S/J
 \longrightarrow S/(J,h)\longrightarrow0,              \tag{L11}
\]
the complementary quotient has fundamental cycle \([C_{[1:1:1]}]\)
and moment \(+1\). No purity or ACM assertion is made for that quotient.
This is cancellation **between** layers. Requiring each invariant layer
to have zero moment would fail for this actual CI.

The same CI sequence identifies a precise defect in its complementary
quotient. With \(\mathfrak m=(z,x,y,w)\), depth two of \(S/J\) gives
\[
 H^0_{\mathfrak m}\bigl(S/(J,h)\bigr)
 \simeq H^1_{\mathfrak m}(S/K)(-2\ell+2).              \tag{L11a}
\]
Thus the top curve's section/Rao defect occurs as vertex torsion in the
actual quotient. In (L7) this defect is nonzero. Replacing that quotient
by a pure residual would remove part of the actual multiplication
sequence, so such a replacement cannot silently be used to balance
the layers.

## What the same two equations force on each used quadric

Minimality supplies another restriction, now genuinely using the
two-generator presentation. Write the actual homogeneous relation
\[
 P=UF+VG,\qquad \deg U=2\ell-a,\quad\deg V=2\ell-b.    \tag{L12}
\]
Fix a used smooth carrier \(Q_q\). Neither \(F_Q\) nor \(G_Q\)
is zero: a quadric factor of one generator would force a balanced
\((d,d)\) intersection cycle on it, incompatible with an entire sum
of quartics of type \((3,1)\). Use the ruling order of the
[quadric restriction account](chow_section_spectral_geometry.md#available-tool-restrictions-of-the-two-actual-surfaces-on-the-quadric-pencil);
exchanging the two rulings gives the equivalent \((1,3)\) convention.
The common divisor and residual sections satisfy
\[
 F_Q=s_{D_q}f_q,\quad G_Q=s_{D_q}g_q,\quad
 D_q\sim(3h_q,h_q),
\]
with \(f_q,g_q\) coprime and of types
\((a-3h_q,a-h_q)\), \((b-3h_q,b-h_q)\). In particular
\(3h_q\le a\).

The restrictions \(U_Q,V_Q\) cannot both vanish. Otherwise the
quadric divides both cofactors, and cancelling it in (L12) gives
\(P/Q_q\in J\), contrary to minimality. After removing \(s_{D_q}\),
the syzygy \(U_Qf_q+V_Qg_q=0\) is the Koszul syzygy of the coprime
residual sections. Thus
\[
 (U_Q,V_Q)=\eta_q(-g_q,f_q),\qquad
 0\ne\eta_q\in H^0\!\left(Q_q,
 \mathcal O(2\ell-a-b+3h_q,\;2\ell-a-b+h_q)\right).
                                                               \tag{L13}
\]
A section of this line bundle can exist only if both degrees are
nonnegative. Therefore every used carrier satisfies
\[
                 \boxed{2\ell+h_q\ge a+b.}            \tag{L14}
\]
This is a restriction of the **same two global cofactors**. It does not
choose independent equations or extensions on the quadrics.

The common-divisor order also has an exact Jordan interpretation:
\[
 h_q=\sum_{q_i=q}\operatorname{length}(E_i/\kappa_i E_i),
 \qquad \kappa_i=A-qB.                                 \tag{L15}
\]
Indeed, reducing the two local equations modulo \(\kappa_i\) leaves
a DVR quotient, whose length is their common divisor order on \(Q_q\).
This counts **all** spectral Jordan blocks, whereas \(d_i\) in (L3)
counts only the largest ones. Put \(m_q=\sum_{q_i=q}n_i\). Then
\(m_q\le\ell_qh_q\), and degree exhaustion yields
\[
 \frac{ab}{4}=\sum_qm_q
 \le\sum_q\ell_qh_q\le\frac a3\ell.
\]
Consequently
\[
 \boxed{\ell\ge\frac{3b}{4}},\qquad
 \boxed{2\ell\ge a+b-\lfloor a/3\rfloor}.              \tag{L16}
\]
These bounds distinguish maximum block length, block count and total
cycle length. The [occupied-quadric layer budget](occupied_quadric_residual_layers.md) constrains every strict break of the Jordan partition by ordinary and pure cuts; the [torsion pairing](occupied_quadric_residual_linkage.md) compares the linked residual schemes, including components off this quadric. Neither (L14) nor (L16) contains a spectral centroid
condition. In the established \((3,4)\) depressed-cubic realizations,
\(\ell=3,h_q=1\), and (L14) is an equality.

### A single full block on each used quadric in smaller degree at most five

If \(a\le5\), the ruling class gives \(h_q=1\) on every used quadric.
The nonzero divisor \(F|_{Q_q}\) has class \((a,a)\), so it contains
exactly one supported quartic \(C_i\) of class \((3,1)\) with order one
there. It cannot contain two such quartics or one with order at least two.
At the generic point of \(C_i\), \(F\) and \(xy-q_i zw\) therefore
generate the ambient normal maximal ideal. On \(F\) the quadric equation
is a uniformizer. Its multiplication on the actual generic length-\(n_i\)
algebra has one block of length \(n_i\) over \(k(C_i)\). Equivalently,
(L15) gives a one-dimensional cokernel over that field and hence a
cyclic block.

In particular \(\ell=\sum_i n_i=m\), and the derivative colon \(J:P_A\)
is exactly \(I_Y\) by (L3) and purity. The top layer is the reduced
support. For a quintic smaller generator, repeated spectral roots in
the simple/double stratum come exclusively from doubled curves, since
distinct supports cannot lie in the same used quadric. The actual
collision in (L7) still shows that the top layer and its complement
can have individually nonzero moments.

## An integral transfer that retains the full multiplicity weights

There is also a way to keep all the lengths when passing to the minimal
spectral algebra. It does not require the actual CI algebra to be flat
over that algebra. Use the established finite projection with
\[
 R=k[z,w],\quad E=S/J,\quad
 C=R[T]/P(T),\quad P(T)=\prod_q(T-qB)^{\ell_q},
 \quad T\longmapsto A.                                 \tag{L17}
\]
Here \(\deg T=2\), and the scalar normalization of (L2) makes \(P\)
monic in \(T\). Minimality over \(\operatorname{Frac}(R)\), monic
division and \(R\)-torsion-freeness show that \(C\hookrightarrow E\).
Both algebras are finite graded free over \(R\).

Let \(\lambda_C\) extract the coefficient of \(T^{\ell-1}\) in
the unique representative of degree less than \(\ell\), and let
\(\lambda_E\) be the actual relative CI residue for \(F,G\).
The perfect pairing of the monogenic Frobenius algebra \(C/R\)
defines a unique integral, \(C\)-linear transfer
\[
 \Lambda:E\longrightarrow C,\qquad
 \lambda_C(c\Lambda(e))=\lambda_E(ce)\quad(c\in C),
 \qquad \deg\Lambda=2\ell-a-b.                         \tag{L18}
\]
Existence and uniqueness follow by representing the \(R\)-linear
functional \(c\mapsto\lambda_E(ce)\) in the perfect pairing;
uniqueness proves \(C\)-linearity. The degree follows from
\(\deg\lambda_C=-2(\ell-1)\) and
\(\deg\lambda_E=-(a+b-2)\).

Write \(M_{12}=F_xG_y-F_yG_x\) and \(N_q=4m_q\), the generic
finite-projection length over the spectral mark \(q\). Then
\[
 \boxed{\Lambda(M_{12})
      =\sum_q N_q\frac{P(T)}{T-qB}},\qquad
 \boxed{\Lambda(M_{03})
      =\frac12\sum_q N_qq\frac{P(T)}{T-qB}}.            \tag{L19}
\]
For a root \(r=qB\), put \(Q_r=P(T)/(T-r)\). In \(C\),
\(TQ_r=rQ_r\) and \(\lambda_C(Q_r)=1\), so
\(\lambda_C(cQ_r)=c(r)\), including at repeated roots.
The actual Jacobian trace identity gives
\(\lambda_E(c(A)M_{12})=\operatorname{Tr}_{E/R}(c(A))\).
Over \(\operatorname{Frac}(R)\) the latter is
\(\sum_qN_qc(qB)\). For the second formula, the entire-cycle identity
\(AM_{12}=2BM_{03}\) in \(E\) gives
\[
 \lambda_E(c(A)M_{03})
 =\tfrac12\operatorname{Tr}_{E/R}(c(A)A/B)
 =\tfrac12\sum_qN_qqc(qB)
\]
over the fraction field. Perfectness proves (L19) there; the
\(R\)-freeness of \(C\) descends the identities integrally.

Thus the transfer retains the full generic lengths, including every
Jordan layer. But on the endpoint divisor it reads
\[
 \Lambda(M_{03})\equiv2M_1T^{\ell-1}\pmod B,
 \qquad
 \Lambda(M_{12})\equiv ab\,T^{\ell-1}\pmod B.           \tag{L20}
\]
The degree of the first expression is \(2\ell-2\), exactly the
degree permitted by (L18). Integrality, homogeneity and this duality
calculation leave the coefficient \(2M_1\) in place.

## What remains to kill the endpoint coefficient

The minimal derivative does force an invariant quotient, without
assuming ideal invariance. Its invariance follows already from pure
translated support, and actual CIs can give it nonzero moment. The
two-equation cofactor relation adds the effective-section constraint
(L14); the residue transfer restores the actual multiplicity weights
in (L19). Neither calculation establishes their weighted cancellation.

The remaining implication is still precisely (L1). A continuation
through these layers must use how the non-ACM invariant top module and
the complementary quotient fit inside the **same free CI algebra** to
control the sum of their moments. It cannot assume the top layer is ACM,
balance each layer separately, divide by a zero-divisor derivative, or
replace the full lengths by maximal-block counts. Alternatively, a
direct use of the cofactor sections (L13) would have to constrain their
coefficients across the pencil, beyond the effectivity proved here.
No such cancellation has been established.

The generality review separates the inputs: purity and carrier geometry
suffice for the invariant-layer theorem; the same two generators,
minimality and the \((3,1)\) ruling class give (L14)–(L16); finite-free
CI duality and the entire-cycle Jacobian identity give (L18)–(L20).
The actual example prevents strengthening the first statement to an
ACM or layerwise-balance assertion. The synthesis with the existing
endpoint and parity theorems changes the identified layer mechanism,
but does not expand proved UM1 coverage.

**Stopping point.** The transfer refines the presentation of existing
duality data and returns to the already-identified scalar condition in
the [spectral-module account](chow_endpoint_spectral_module_and_cores.md#8-research-assessment-and-stopping-point-november-30).
It supplies no new forcing mechanism, so this layer/duality route is
parked at that boundary. The
[moving-quadric specialization](quadric_common_component_specialization.md)
instead studies the actual appearance of the common quartic divisors
and their endpoint attachment; it does not continue the transfer.

The [spectral endpoint partition bounds](endpoint_spectral_partitions.md) compare the whole generic and separated-fiber Jordan partitions, not only their largest blocks. Their equal-block divisibility test uses the actual projective residue intersections on Q; it is not a separated endpoint length formula.

The [monogenic transverse graph coordinates](monogenic_transverse_ideal.md) express the full-block case by CRT and a coefficient extension test; this is a coordinate consequence, not a stronger cyclicity theorem.
