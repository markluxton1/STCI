# Self-linkage, spectral duality and the marked pairing

**Review scope (November 30, 2026).** A distinct reviewer reconstructed the
written global residue sequence and shifts, all-double self-duality,
same-eigenvalue spectral comparison, and symmetric-presentation application,
checking the cited primary statements. Characteristic zero over an algebraically closed
field. These comparisons retain actual equations and add no unrestricted UM1
coverage. The [marked Rao-socle pairing](marked_pairing_rao_socle.md) owns the
square-zero descent and its vanishing criteria.

## 1. A global residue map with its finite cokernel

Fix an actual proper homogeneous CI \(J=(F_a,G_b)\), \(a\le b\), whose entire
cycle is a sum of translated quartics. Put
\[
 B=k[z,w],\quad A=k[z,w,x,y]/J,\quad e=a+b-2,\quad
 D=\operatorname{Nil}(A),\quad C=A/D,\quad S_D=\operatorname{Ann}_A(D).
\]
Here \(A\) is finite graded free over \(B\). Write \(M^{*_B}\) for
\(\operatorname{Hom}_B(M,B)\), and \(M^{\vee_k}\) for the graded \(k\)-dual,
with \((M^{\vee_k})_j=\operatorname{Hom}_k(M_{-j},k)\).

Every reduced support component dominates the projection base, so \(C\) is
\(B\)-torsion-free. The kernel \(D\) of \(A\to C\) has depth two by the depth
lemma; on the regular surface \(\operatorname{Spec}B\) it is reflexive, hence
locally free and graded free. The same holds for \(C^{**_B}\). Consequently
\[
 Q=C^{**_B}/C
\]
has finite length at \((z,w)\). The projection center misses the support, so
the section-hull identification makes \(Q\) the reduced support's Rao module
\(\bigoplus_jH^1(\mathbf P^3,\mathcal I_Y(j))\), where \(Y=\operatorname{Proj}C\).

The ordered relative CI residue has degree \(-e\) and identifies
\(A^{*_B}\simeq A(e)\). Dualizing \(0\to D\to A\to C\to0\) therefore gives
\[
 0\longrightarrow S_D\longrightarrow A
 \xrightarrow{\rho}D^{*_B}(-e)
 \longrightarrow\operatorname{Ext}^1_B(C,B)(-e)\longrightarrow0,
 \qquad \rho(a)(d)=\operatorname{Res}(ad).                 \tag{SD1}
\]
Indeed the kernel consists exactly of elements annihilating \(D\): if
\(\operatorname{Res}(ad)=0\) for every \(d\in D\), then the same holds for
every product \(a d u\), since \(du\in D\); perfection forces \(ad=0\).
This also identifies \(C^{*_B}(-e)\) with \(S_D\).

Dualizing \(0\to C\to C^{**_B}\to Q\to0\), then using graded local duality
with \(\omega_B=B(-2)\), gives
\[
 \operatorname{Ext}^1_B(C,B)
 \simeq\operatorname{Ext}^2_B(Q,B)
 \simeq Q^{\vee_k}(2).                                  \tag{SD2}
\]
Thus \(A/S_D\) embeds in the residue dual of the nilradical, with finite
cokernel \(Q^{\vee_k}(2-e)\). This is a map of actual embedded modules,
not an uncorrected assertion that the residual algebra is its section hull.
Sheafifying recovers the [Noether linkage sequence](https://arxiv.org/pdf/math/0003075),
Proposition 2.3: \(\widetilde D\simeq\omega_R(4-a-b)\) for the residual
\(R=V(J:I_Y)\). The finite-duality input is [Stacks, §49.15](https://stacks.math.columbia.edu/tag/0DWM).

## 2. Generic duality preserves the spectral value

Only after passing to \(K=k(z,w)\) is \(q=xy/(zw)\) a regular operator on
\(A_K\). Multiplication by \(q\) is self-adjoint for the symmetric product
pairing \(\operatorname{Res}(uv)\). With duals now taken over \(K\),
\[
 (S_D)_K\simeq(C_K)^\vee,\qquad
 D_K\simeq(A_K/(S_D)_K)^\vee                              \tag{SD3}
\]
as \(q\)-modules. In particular dual pieces have the **same** characteristic
polynomials; duality supplies neither \(q\mapsto-q\) nor \(q\mapsto q^{-1}\).

At a full paired component of multiplicity \(n_i\), the reduced and socle
pieces each contribute four copies of \(q_i=u_i/v_i\), while \(D_K\) and the
once-residual quotient each contribute \(4(n_i-1)\) copies. Thus
\[
 \operatorname{Tr}_{A_K}(q)
 =\operatorname{Tr}_{D_K}(q)+\operatorname{Tr}_{C_K}(q)
 =4\sum_i n_iq_i.                                      \tag{SD4}
\]
Different full paired components may have the same \(q_i\); their lengths
must still be added. The [Fitting determinant](opposite_endpoint_moment_compatibility.md#the-actual-spectral-module-and-its-determinant)
retains those lengths. The trace element in a residue frame lies in the
socle and retains the length weights; replacing it by the socle module
alone does not cancel them. Locally, \(K[\epsilon,\eta]/(\epsilon^n,\eta)\)
with \(q=q_0+\epsilon\) has unchanged Frobenius/annihilator structure as
the nonzero scalar \(q_0\) varies, but trace \(nq_0\). This is a local
duality control, not a homogeneous translated-cycle realization.

The [spectral annihilator comparison](annihilator_spectral_endomorphisms.md)
determines the precise global boundary: \(q\) preserves the annihilator
lattice if and only if all spectral values agree. The homogeneous
degree-two pencil is always defined, and the source-selected product
\(qJ_{xy}=2J_{zw}\) is always regular. The residue of \(J_{zw}\) is
the marked scalar \(2M_1\); regularity does not imply its vanishing.

## 3. All-double sources and their support module

If every actual component has multiplicity two, then \(D^2=0\) and
\(D=S_D\). Both are saturated \(B\)-submodules of \(A\), and their generic
equality on each length-two local factor extends globally. Hence
\[
 D\simeq C^{*_B}(-e),\qquad
 Q\simeq\operatorname{Ext}^1_B(C,B)(-e)
 \simeq Q^{\vee_k}(2-e)=Q^{\vee_k}(4-a-b).                \tag{SD5}
\]
For the middle isomorphism, identify \(D^{*_B}(-e)\) with \(C^{**_B}\) in
(SD1); its map from \(A\) factors as \(A\to C\hookrightarrow C^{**_B}\).
This is the usual self-linkage symmetry with its graded shift retained.
It need not respect the support involution \(\tau\): the actual CI source
and its residue frame have not been assumed \(\tau\)-equivariant.

For multiplicities at most two, the marked pairing owner proves descent
through
\[
 T=\operatorname{Tor}_1^B(C,k)
 \simeq\operatorname{Tor}_2^B(Q,k),\qquad
 T_j\simeq\operatorname{soc}_B(Q)_{j-2}\otimes\det(B_1).   \tag{SD6}
\]
The relevant degrees are \(a,b\). Self-duality (SD5) alone does not force
either indicated socle piece to vanish or their source-dependent alternating
pairing to be zero. It relates socle and head in complementary degrees;
the actual marked map remains essential. No \(q\)-action on this central
Tor module is inferred from the rational generic-projection operator.

The [annihilator comparison](higher_nilpotent_marked_pairing.md#2-the-annihilator-cross-pairing-is-a-head--socle-map)
now identifies that marked scalar with a natural socle-to-head evaluation.
In the square-zero range a relevant signed socle lying in \(\mathfrak mQ\)
forces vanishing; in equal degrees rank at most one of the signed head
map suffices. These use the actual residue sequence, beyond abstract
self-duality, and do not require an equivariant source residue frame.
The remaining nonsplit presentation question concerns marked classes
surviving these tests.

## 4. What the symmetric self-linkage presentation retains

For the all-double source, \(Y\) is self-linked by the **actual** pair
\(f=F_a,g=G_b\). [Casnati--Catanese, Quadratic sheaves and self-linkage](https://arxiv.org/pdf/math/0106104),
Theorem 2.4, gives a vector bundle \(\mathcal E\), a symmetric map
\(\alpha:\mathcal E^\vee(-a-b)\to\mathcal E\), and
\[
 0\to\mathcal E^\vee(-a-b)
 \xrightarrow{({}^t\lambda,\alpha)}
 \mathcal O(-b)\oplus\mathcal E\to\mathcal I_Y\to0,
 \qquad
 0\to\mathcal E^\vee(-a-b)\xrightarrow\alpha\mathcal E
 \to\mathcal F_G\to0,                                  \tag{SD7}
\]
where \(\mathcal F_G=\mathcal I_Y/g\mathcal O(-b)\).
Here \(\vee\) denotes the sheaf dual. The theorem assumes pure codimension
two and characteristic different from two; its extra parity hypothesis
in dimensions \(n\equiv1\pmod4\) is absent in \(\mathbf P^3\).

Proposition 2.3 retains the original equations, up to consistent scalar
frames, as
\[
 g=\det\alpha,\qquad
 f=\det M,\quad M=
 \begin{pmatrix}\gamma&{}^t\lambda\\\lambda&\alpha\end{pmatrix},
 \qquad\gamma\in H^0(\mathcal O(a-b)).                    \tag{SD8}
\]
For \(a<b\), \(\gamma=0\). For \(a=b\), it is a constant, and replacing
\(f\) by \(f-\gamma g\) gives the zero-border formula without changing the
CI ideal. One must distinguish this allowed generator change from an
assertion that the original marked \(f\) has zero border.

By Remark 0.4 the presentation is split symmetric exactly when
\(\mathcal F_G\) is ACM. On \(\mathbf P^3\),
\(H^1_*(\mathcal F_G)=H^1_*(\mathcal I_Y)=Q\), using
\(0\to\mathcal O(-b)\to\mathcal I_Y\to\mathcal F_G\to0\).
Thus a split symmetric presentation forces \(Q=0\), hence \(T=0\) and
the marked pairing vanishes. A general vector bundle in (SD7) is not split;
replacing it by a matrix of homogeneous polynomial entries would discard
precisely this cohomological possibility.

For a nonsplit presentation the concrete pending comparison is its border
and normal-jet data. In compatible local frames along the disjoint line,
write \(M_0,\alpha_0\) for restrictions and \(M_z,M_w,\alpha_z,\alpha_w\)
for first normal coefficients. Determinant differentiation gives
\[
 f_z=\operatorname{tr}(\operatorname{adj}M_0\,M_z),\quad
 g_z=\operatorname{tr}(\operatorname{adj}\alpha_0\,\alpha_z),
\]
and similarly for \(w\). The required marked scalar is still
\(\operatorname{Res}_{f_0,g_0}(f_zg_w-f_wg_z)\).
Symmetry of these matrices does not itself identify this alternating
expression with zero. A useful bridge must relate (SD7), its border and
its first normal extension to the actual marked classes in \(T_a,T_b\),
or derive an identity annihilating their pairing. The cited presentation
theorem does not assert that identity. It describes arbitrary self-linkage;
the entire translated cycle and its simultaneous ambient symmetries remain
additional source conditions, not consequences of a symmetric presentation.
