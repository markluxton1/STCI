# Spectral multiplication, the annihilator and the different section

**Review (November 30, 2026):** a distinct endpoint reviewer independently
reconstructed the Jacobian annihilators and weighted trace map, central
criterion, annihilator stability boundary, homogeneous pencil and paired
norms, then checked this written account. Characteristic zero over an algebraically closed
field. The norm dictionary is inherited from its linked proof owners.
The new comparisons below do not prove universal first-moment vanishing.

## 1. The actual operators and the three determinant conventions

Fix a proper homogeneous CI with entire translated cycle
\[
 A=k[z,w,x,y]/(F_a,G_b),\quad B=k[z,w],\quad e=a+b-2,\qquad
 [\operatorname{Proj}A]=\sum_i n_i[C_{[w_i:u_i:v_i]}],\quad ab=4m.
\]
Here \(A\) is finite graded free of rank \(4m\) over \(B\).
Retain homogeneous Chow factors and put
\[
 \mathcal H(U,V)=\prod_i(v_iU-u_iV)^{n_i},\quad
 h_0=\prod_i v_i^{n_i},\quad q_i=u_i/v_i,\quad
 \mathcal P(X,Y,Z)=\prod_i(w_iX+u_iY+v_iZ)^{n_i}.
\]
The polynomial \(\mathcal H\) is a binary projection of the full paired
polynomial \(\mathcal P\); it does not recover every paired factor.

Let \(M=\mu_{xy}\) and \(Z_B=zw\,\mathrm{id}\), commuting \(B\)-linear
maps of degree two on \(A\). Over \(K=k(z,w)\),
\[
 Q=Z_B^{-1}M=\mu_{xy/(zw)},\qquad
 \det(TI-Q)=\left(\frac{\mathcal H(T,1)}{h_0}\right)^4,\qquad
 \operatorname{Tr}_{A_K}(Q)=4M_1,\quad M_1=\sum_i n_iq_i.       \tag{AE1}
\]
Every translated quartic has projection degree four. This accounts for
the fourth power, separately from its actual cycle multiplicity \(n_i\).
The [joint residue tower](residue_moments_and_joint_spectrum.md#2-the-joint-residue-tower)
and [directional account](chow_spectral_directional_filtration.md#spectral-and-hilbert-scheme-interfaces)
own this norm/trace calculation, including nonreduced sources.

The endpoint construction instead has an actual rank-\(m\) algebra over
its own generic longitudinal field \(K_\epsilon\). Its \(q\)-operator has
characteristic polynomial \(\mathcal H(T,1)/h_0\), without the fourth
power. These are different finite projections of the same curve; their
algebras are not identified. The [endpoint spectral module](opposite_endpoint_moment_compatibility.md#the-actual-spectral-module-and-its-determinant)
has presentation \(TI-Q\), hence Fitting ideal \((\det(TI-Q))\).
Its annihilator is the minimal polynomial, which may be smaller and need
not commute with specialization. Repeated eigenvalues do not imply a cyclic
module; different full paired supports may also share one eigenvalue.

There is a paired operator construction on the rank-\(4m\) projection:
\[
 R=\mu_{x^4/(z^3w)},\qquad
 \det(SI+TQ+ZR)=
 \left(\frac{\mathcal P(Z,T,S)}{\mathcal P(0,0,1)}\right)^4.    \tag{AE2}
\]
The joint values are \((q_i,w_i/v_i)\), which recover the full paired
factors. The [two-operator determinant](chow_arrangement_moments.md#a-two-operator-determinant-recovers-the-full-transverse-chow-polynomial)
uses an invertible linear change of these operators; the
[joint-spectrum account](residue_moments_and_joint_spectrum.md#4-from-moments-to-the-spectral-form-and-the-full-paired-form)
gives (AE2) directly. A corresponding rank-\(m\) toric/endpoint norm
counts one longitudinal sheet per component and gives the paired product
itself. None of these cycle norms specifies the nilpotent multiplication.

For the literal classical Chow form, retain all six homogeneous dual
Plücker coordinates \(p_{01},p_{02},p_{03},p_{12},p_{13},p_{23}\) and
the [quartic factor representative](chow_section_spectral_geometry.md#homogeneous-intrinsic-invariants-and-the-classical-chow-factor)
\(\Phi_{[w:u:v]}(p)\). In the local mark frame \(v=1\),
\[
 \det\Phi_{[R:Q:1]}(p)
   =\prod_i\Phi_{[w_i/v_i:u_i/v_i:1]}(p)^{4n_i}.
\]
This is the framed full Chow form to the fourth power; the rank-\(m\)
endpoint norm gives the product itself. It is a norm of an
operator-valued polynomial, not the characteristic polynomial of \(Q\)
alone. In the frame \(v=1\), the coefficient of \(p_{03}^4\) in each
quartic factor is \(w_i/v_i\). Divide each factor by \(w_i/v_i\),
equivalently take the norm of \(R^{-1}\Phi_{[R:Q:1]}\). This gives
coefficient one at \(p_{03}^{16m}\) in the full projection norm and at
\(p_{03}^{4m}\) in the endpoint norm. Both operators are units here.
These frames only specify scalar representatives of the homogeneous marks.

These constructions are classical finite-algebra norms, not new spectral
existence theorems: [Baranovsky, §§2.2, 3.1 and 5](https://arxiv.org/pdf/0902.4763)
compares norms, traces and families of cycles.
[Vaccarino, Symmetric product as moduli space of linear representations](https://arxiv.org/pdf/math/0608655)
identifies the characteristic-zero representation quotient with the
symmetric product. That quotient records cycle invariants, not a unique
embedded cyclic realization.

## 2. A homogeneous pencil survives where the ratio does not

For every graded \(A\)-module \(N\), multiplication defines a global pencil
\[
 \mathcal P_N(U,V)=U\,zw-V\,xy:
 N(-2)\boxtimes\mathcal O_{\mathbf P^1}(-1)
 \longrightarrow N\boxtimes\mathcal O_{\mathbf P^1}.           \tag{AE3}
\]
It is defined without dividing by \(zw\). In particular it preserves the
nilradical \(D=\operatorname{Nil}(A)\), its annihilator
\(L=\operatorname{Ann}_A(D)\), their powers, and actual ideal quotients.
For the free module \(A\), (AE1) gives the global polynomial identity
\[
 \det( U\,zw\,I-V\,M)
 =(zw)^{4m}\left(\frac{\mathcal H(U,V)}{h_0}\right)^4.          \tag{AE4}
\]
It holds first over \(K\) and then over \(B\) by injectivity into \(K\).
The displayed common base factor is part of this homogeneous pencil.

The ordered residue \(\lambda:A\to B(-e)\) makes multiplication
self-adjoint. Thus (AE3) also acts compatibly on the actual residue sequence
\[
 0\to L\to A\xrightarrow{\rho}D_B^*(-e)\to
 \operatorname{Ext}^1_B(C,B)(-e)\to0,\qquad C=A/D,             \tag{AE5}
\]
where \(\rho(a)(d)=\lambda(ad)\).
Here \(D_B^*=\operatorname{Hom}_B(D,B)\); dual multiplication is
precomposition. All arrows commute with it because
\(\lambda(a u d)=\lambda(u a d)\). The
[global duality proof](self_linkage_spectral_pairing.md#1-a-global-residue-map-with-its-finite-cokernel)
retains its finite Rao-module cokernel and grading twists.
Double dualization likewise gives the \(x,y\) action on \(C^{**}_B\) and
on \(Q_Y=C^{**}_B/C\).

This does not produce a degree-zero \(q\)-action at the projection origin.
On a first Tor quotient over \(B/(z,w)\), multiplication by \(zw\) is zero,
and (AE3) becomes \(-V\,xy\); its spectral \(U\)-coordinate disappears.
An action satisfying \(zw\,Q=xy\) there would require \(xy\) to vanish,
and even then this equation would not determine \(Q\).
The finite Rao module disappears after localization to \(K\).
The regular graded pencil is therefore a compatibility structure, not
a recovery of the generic eigenvalues on the central jet or Rao modules.

## 3. The different supplies one distinguished regular spectral product

Write
\[
 J_{xy}=F_xG_y-F_yG_x\in A_e,\qquad
 J_{zw}=F_zG_w-F_wG_z\in A_e .
\]
The relative CI Jacobian is a nonzero socle generator on every generic
Artinian local factor. Consequently
\[
 J_{xy}\in L,\qquad \operatorname{Ann}_A(J_{xy})=D.           \tag{AE6}
\]
For the second equality, localize over \(K\): the annihilator of each socle
generator is the local maximal ideal. Equality extends to \(A\), since
\(A/D\) is \(B\)-torsion-free and multiplication in the free \(B\)-module
\(A\) has no base torsion. The same argument extends \(D J_{xy}=0\).

The [spectral--Jacobian theorem](spectral_jacobian_first_jet_bridge.md#2-jacobian-identity-for-any-proper-translated-cycle-ci)
uses the entire translated cycle to prove
\[
 xy\,J_{xy}=2zw\,J_{zw}.
\]
Since \(zw\) is a nonzerodivisor on \(A\), multiplication by \(D\) shows
\(J_{zw}\in L\). In the generic algebra this says
\[
                     QJ_{xy}=2J_{zw}\in L_e.                \tag{AE7}
\]
Thus one particular rational spectral multiplication is already a global
regular source section. This does not imply that \(Q\) preserves \(L\).

Moreover \(A J_{xy}\simeq C(-e)\) embeds into
\(L\simeq C_B^*(-e)\). Under residue this is the weighted trace-form map
\[
 C\longrightarrow C_B^*,\qquad
 u\longmapsto\bigl[v\longmapsto\lambda(J_{xy}uv)
                         =\operatorname{Tr}_{A/B}(uv)\bigr]. \tag{AE8}
\]
The ordinary trace kills nilpotents, so this is well-defined on \(C\).
It retains the actual lengths as weights, rather than choosing an
unweighted socle generator. The [endpoint different](chow_endpoint_different.md#weighted-trace-and-the-different)
owns the related trace-Gram saturation comparison.
The Gram inclusion can have a divisorial discriminant cokernel; this
must not be identified with the finite Rao cokernel in (AE5).

The first-jet theorem gives \(\lambda(J_{zw})=2M_1\).
In degree \(e\), residue factors through the one-dimensional top piece of
\(\bar A=A/(z,w)A=k[x,y]/(f,g)\), where it is an isomorphism. Hence
\[
 \boxed{M_1=0\ \Longleftrightarrow\
 J_{zw}\in\bigl((z,w)A\bigr)_e\
 \Longleftrightarrow\ QJ_{xy}\in\bigl((z,w)A\bigr)_e.}        \tag{AE9}
\]
This is membership in \((z,w)A\), not the potentially smaller
\((z,w)L\). The target is the zero central class of a distinguished
regular different section; its regularity alone is already proved.

## 4. Why the entire annihilator is generally not spectrally stable

There is an exact criterion:
\[
             QL\subseteq L
 \quad\Longleftrightarrow\quad \text{all spectral values \(q_i\) are equal}.
                                                                    \tag{AE10}
\]
Here \(QL\) is formed in \(L_K\). Indeed residue identifies
\(L=C_B^*(-e)\). If \(Q\) preserves \(L\), duality makes multiplication by
\(q\) preserve \(C_B^{**}\). Applying it to \(1\) puts
\(q\in(C_B^{**})_0=H^0(Y,\mathcal O_Y)\).
The reduced projective support \(Y\) is connected: all its translated
components pass through the same two endpoints. Since it is reduced and
proper over the algebraically closed field, this space is \(k\). Thus
all its branch values agree. Conversely, when they all equal \(q_0\),
\(q-q_0\in D_K\) annihilates \(L_K\), so \(Q\) acts as \(q_0I\) on \(L\).

On the translated interior \(q_0\ne0\), so such stability would give
\(M_1=mq_0\ne0\) in characteristic zero. This is a conditional
consequence, not an assertion that a stable actual source exists. It
explains why global stability of the annihilator cannot be adopted as a
sufficient vanishing mechanism.

One can enlarge \(L\) to the finite graded \(B\)-module
\[
 L^{\mathrm{sp}}=\sum_{j=0}^{s-1}Q^jL\subset L_K,\qquad
 s=\#\{\text{distinct }q_i\}.
\]
The squarefree polynomial \(\prod_q(T-q)\) annihilates \(Q\) on \(L_K\);
it proves finiteness and stability of this sum. This changes the lattice.
Its generic characteristic polynomial still has only four copies of each
full paired support value, rather than \(4n_i\). A spectral completion of
the annihilator therefore does not recover the original weighted source
characteristic polynomial or preserve its central marked maps automatically.

## 5. The row adjustment is equality of actual multiplication maps

The representation
\[
 A\longrightarrow\operatorname{End}_B(D),\qquad u\longmapsto\mu_u|_D
\]
has kernel exactly \(L\); it is faithful on \(A/L\).
Thus the [actual generator adjustment](higher_nilpotent_marked_pairing.md#3-actual-generator-adjustment-into-the-annihilator)
is equivalently the global operator equation
\[
 \mu_{G_{\mathrm{op}}}|_D
       =\mu_K\,\mu_{F_{\mathrm{op}}}|_D,\qquad K\in S_{b-a}.  \tag{AE11}
\]
The involution and sign in the allowed row change are absorbed by its
bijection of the ambient multiplier space. Equation (AE11) commutes with
the spectral pencil (AE3), but requires equality of multiplication maps,
not equality of their spectra. It retains one actual homogeneous \(K\).
By contrast \(J_{zw}\in L\) already acts as zero on \(D\), without forcing
\(\lambda(J_{zw})=0\). Faithfulness on \(A/L\) does not detect the central
residue of this distinguished element in its kernel.

The difference of the two operators in (AE11) is multiplication by a
nilpotent element. It and all its powers have zero ordinary trace even when the
operator is nonzero. More generally ordinary multiplication trace kills
\(D_K\), including \(D_K^2\), after multiplying by any element of \(A_K\).
Its trace pairing has radical exactly \(D_K\): on the reduced algebra it
is the nondegenerate separable trace weighted by the nonzero integers \(n_i\).
Therefore characteristic/norm information cannot replace the critical
residue functional on products of marked nilpotents. The Frobenius residue
itself need not annihilate those products.

The [higher-nilpotent pairing](higher_nilpotent_marked_pairing.md) owns those
critical product contractions and the subsequent head--socle evaluation.
The [general whole-cycle comparison](whole_cycle_cofactor_transfer.md)
identifies their canonical functional on the marked cofactor defect.
For a generically regular integral carrier it also supplies generic
divisibility, the two-stage extension test and uniqueness of the fixed-cycle
mate line. The earlier [cofactor-jet comparison](two_support_quartic_source_reduction.md#the-remaining-row-change-is-global-interpolation-of-a-cofactor-jet)
is its explicit common-cubic instance.
The spectral determinant retains their eigenvalue weights; (AE11) retains
the nilpotent action those weights do not specify. Proving (AE11), or an
alternative source identity forcing the marked central class in (AE9) to
vanish, remains additional mathematical work.
