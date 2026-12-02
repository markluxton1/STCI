# Whole-cycle mates, cofactor transfer and the critical functional

**Review scope (November 30, 2026).** The critical row functional and its
choice ambiguity, generic divisibility, the two-stage sheaf obstruction,
the marked-product colon and fixed-profile mate uniqueness were
derived by the source and geometry investigators, independently reconstructed
by a distinct extension reviewer, and checked in this written account.
On December 1, independent reviewers reconstructed the smooth-locus
argument, liaison duality, and the balanced source with nonzero local
cofactor defect below.

## 1. What multiplication and residue duality retain

Work over an algebraically closed field of characteristic zero. Fix an
actual proper homogeneous CI \(J=(F_a,G_b)\), \(a\le b\), whose entire
cycle consists of translated quartics. Put
\[
 A=k[z,w,x,y]/J,\quad B=k[z,w],\quad\mathfrak m=(z,w),\quad e=a+b-2,
 \qquad D=\operatorname{Nil}(A),\ C=A/D,\ L=\operatorname{Ann}_A(D).
\]
The algebra \(A\) and module \(D\) are finite graded free over \(B\);
\(C\) is \(B\)-torsion-free. Let \(\lambda:A\to B(-e)\) be the ordered
relative residue, and let
\[
 \rho(u)(d)=\lambda(ud),\qquad\ker\rho=L.
 \tag{WC1}
\]
These are the [actual residue-duality sequence](self_linkage_spectral_pairing.md#1-a-global-residue-map-with-its-finite-cokernel).
Multiplication gives a faithful embedding
\(A/L\hookrightarrow\operatorname{End}_B(D)\); its kernel statement is
exactly the definition of \(L\).

Set \(\alpha=F_{\rm op}\), \(\gamma=G_{\rm op}\), using the full
opposite-parity polynomials, and \(c=b-a\). They belong to
\(V_d=(D\cap\mathfrak mA)_d\) in their respective degrees. The row quotient
\[
 \mathcal R_\alpha^D
 =D_b/\bigl[(D\cap L)_b+S_c\alpha\bigr]
 \tag{WC2}
\]
therefore tests whether an actual row change puts \(G_{\rm op}\) in \(L\).
Equivalently \(m_\gamma|_D=m_Hm_\alpha|_D\) for some \(H\in S_c\), or
\(\rho(\gamma)=\rho(\alpha)\circ m_H\). An ambient polynomial \(H\)
acts by multiplication on \(D\); it cannot be pulled outside a residue
as though it were a coefficient in \(B\).

## 2. A canonical functional on the marked row obstruction

The actual first-jet determinant defines
\[
 \ell_\alpha:V_b\to k,\qquad
 \epsilon\longmapsto\operatorname{Res}_{f,g}
                          \det(j\alpha,j\epsilon).
 \tag{WC3}
\]
It kills \(S_c\alpha\), because \(j(H\alpha)=\bar H\,j(\alpha)\).
Its value on \(\gamma\) is \(2M_1\). Suppose first that
\(\alpha\in\mathfrak mD\), and choose full decompositions
\[
                   \alpha=z d_0+w d_1,\qquad d_i\in D_{a-1}.
\]
Then the [restricted product formula](higher_nilpotent_marked_pairing.md#5-the-exact-failure-for-general-marked-nilpotents)
gives
\[
 \chi_{d_0,d_1}(\epsilon)
 =[w]\lambda(d_0\epsilon)-[z]\lambda(d_1\epsilon),
 \qquad\chi_{d_0,d_1}|_{V_b}=\ell_\alpha.
 \tag{WC4}
\]
Products have degree \(e+1\), and their residues are linear forms in
\(z,w\). This functional on \(D_b\) kills \((D\cap L)_b\). It also kills
\(S_c\alpha\): expand \(H\alpha\), and the two cross coefficients are
the same residue \(\lambda(Hd_0d_1)\), with opposite signs. Thus every
chosen decomposition defines a functional on (WC2).

Its restriction to the actual marked subspace is canonical. Two
decompositions differ by \((w t,-z t)\), with \(t\in D_{a-2}\), since
the Koszul complex on \(z,w\) is exact on the free module \(D\). The
change in (WC4) is
\[
                         2\lambda(t\epsilon).
 \tag{WC5}
\]
It vanishes for \(\epsilon\in V_b\): that product lies in
\((\mathfrak mA)_e\), whose degree-zero residue is zero. On all of \(D_b\)
this ambiguity need not vanish. Hence the canonical object is
\[
 \boxed{\quad
 \bar\ell_\alpha:\mathcal R_\alpha^V
 :=\frac{V_b}{(L\cap V_b)+S_c\alpha}\longrightarrow k,
 \qquad\bar\ell_\alpha([\gamma])=2M_1.
 \quad}                                                   \tag{WC6}
\]
The quotient \(\mathcal R_\alpha^V\) embeds naturally in
\(\mathcal R_\alpha^D\). Thus full cofactor interpolation is sufficient,
but stronger than needed: the actual obstruction class need only be in
the kernel of its critical functional. This does not prove that it is.

There is a weaker hypothesis than \(\alpha\in\mathfrak mD\) for (WC6).
Let \(Q_Y=C_B^{**}/C\). The marked class
\(t_\alpha\in\operatorname{Tor}_1^B(C,k)_a
\simeq\operatorname{soc}(Q_Y)_{a-2}\) has its natural nonstandard sign.
If its image in \((Q_Y/\mathfrak mQ_Y)_{a-2}\) is zero, the
[annihilator head--socle formula](higher_nilpotent_marked_pairing.md#2-the-annihilator-cross-pairing-is-a-head--socle-map)
makes \(\ell_\alpha\) kill \(L\cap V_b\). Then (WC6) still holds.
The explicit product expression (WC4) requires the stronger decomposition.

## 3. The critical product slot and the Jacobian kernel

For general \(\alpha\in V_a\), the failure of \(\ell_\alpha\) to descend
through \((T_D)_b=V_b/(\mathfrak mD)_b\) is exactly
\[
 \ell_\alpha(z d_0+w d_1)
 =[z]\lambda(\alpha d_1)-[w]\lambda(\alpha d_0),
 \qquad d_i\in D_{b-1}.
 \tag{WC7}
\]
In particular it kills \((\mathfrak mD)_b\) if and only if
\[
                         \lambda(\alpha D_{b-1})=0\subset B_1.
 \tag{WC8}
\]
This is the degree-\((b-1)\) evaluation of \(\rho(\alpha)\), not all
products in \(D^2\). It can give degree-specific Tor descent without
\(D^2=0\); a zero mate class in \((T_D)_b\) then suffices for vanishing.
No automatic validity of (WC8) is asserted.

There is an equivalent ideal-theoretic formulation. Apply (HP12) of the
[critical-product owner](higher_nilpotent_marked_pairing.md#5-the-exact-failure-for-general-marked-nilpotents)
to the homogeneous ideal \(\alpha D\). Since
\((\alpha D)_{e+1}=\alpha D_{b-1}\),
\[
 \ell_\alpha((\mathfrak mD)_b)=0
       \quad\Longleftrightarrow\quad \alpha D\subseteq\mathfrak m^2A.
\]
The stronger condition \(D^2\subseteq\mathfrak m^2A\) implies this,
as does \(\alpha\in L\). The equivalence concerns one-sided scalar
descent, not descent of the polynomial determinant or vanishing of the
surviving marked value. This refinement was independently reconstructed
by the extension reviewer during synthesis.

The whole translated cycle also supplies a relation already in the
annihilator. Write \(J_{xy}=F_xG_y-F_yG_x\) and
\(M_{zw}=F_zG_w-F_wG_z\). The
[Jacobian radical identity](../equations/jacobian_radical_support.md#radical-recovery-for-any-proper-pair-missing-the-projection-center)
gives \(\operatorname{Ann}_A(J_{xy})=D\). The
[whole-cycle identity](spectral_jacobian_first_jet_bridge.md#2-jacobian-identity-for-any-proper-translated-cycle-ci)
is
\[
 xyJ_{xy}=2zwM_{zw},\qquad J_{xy},M_{zw}\in L,\qquad
                       \lambda(M_{zw})=2M_1.
 \tag{WC9}
\]
For the second annihilation, multiply the displayed relation by \(D\)
and cancel the nonzerodivisor \(zw\). Consequently the scalar in (WC6)
is the residue of a specific element **in the kernel** of multiplication
on \(D\) and of \(\rho\). Those kernel statements alone cannot force
its residue zero: \(J_{xy}\in L\) already has residue \(ab\ne0\).
The marked functional retains information that a kernel or an operator
trace alone would discard.
The [spectral annihilator comparison](annihilator_spectral_endomorphisms.md)
identifies the same scalar as one half of the generic multiplication trace
of \(q=xy/(zw)\), and explains why its action on \(J_{xy}\) is regular
even though it generally does not preserve the whole annihilator lattice.

## 4. What the whole-cycle mate forces generically

The following additions require that \(F\) be integral and regular at
the generic point of every supported component. Write \(I=I_Y\), and
let \(R\) be the actual once-residual curve, with saturated ideal
\(I_R=J:I\). At a component of multiplicity \(n_i\), \(\tau F\) is
also a parameter in the ambient regular local ring. The pair
\((\tau F,\tau G)\) has the same length \(n_i\), so, after completion,
\[
             \tau G=A_i\tau F+B_i t_i^{n_i},\qquad B_i\text{ a unit}.
\]
Every length-\(n_i\) Artinian quotient kills the \(n_i\)-th power of
its maximal ideal; hence that power lies in \(J\) locally. Therefore
\[
                         \tau G\in(\tau F)+J
 \tag{WC10}
\]
at every generic component. This gives local rational cofactors, not one
ambient polynomial of degree \(c\).
Generic regularity is used to make \(\tau F\) a parameter; this proof
does not extend to a singular generic carrier using cycle length alone.

The exact global gate is \(\tau G-H\tau F\in(I_R)_b\), \(H\in S_c\).
It corresponds to the actual row change \(G'=G-\tau(H)F\). Thus its
graded obstruction is \([\tau G]\in(S/(I_R,\tau F))_b\), equivalently
(WC2). The row transformation preserves the marked residue by
[triangular residue invariance](higher_nilpotent_marked_pairing.md#3-actual-generator-adjustment-into-the-annihilator).

## 5. Two stages of cofactor extension and the marked product colon

Put \(u=\tau F|_R\), \(v=\tau G|_R\), and let
\(\mathcal M=\operatorname{im}[\mathcal O_R(-a)\xrightarrow u
\mathcal O_R]\). The first obstruction is
\[
 \epsilon(v)\in H^0((\mathcal O_R/\mathcal M)(b)).
 \tag{WC11}
\]
By (WC10), the submodule generated by this particular section is
supported at finitely many projective points. The quotient sheaf itself
can still be one-dimensional. In fact
\(\operatorname{Supp}\epsilon(v)\subseteq\operatorname{Sing}(\tau F)\cap R\).
At a smooth point of \(\tau F\), its regular local surface ring is
factorial. The divisor of \(\tau G\) there is \(\sum_i n_i C_i\) over
the components through the point. Lift each local prime equation to
an ambient element of \(I_{C_i}\). Their product with the indicated
powers vanishes in \(A\) at each generic point, because a local algebra
of length \(n_i\) kills the \(n_i\)-th power of its maximal ideal.
Purity gives vanishing in the actual local algebra. The product agrees
with \(\tau G\) modulo \(\tau F\) up to a unit, proving local divisibility
even before once-linkage. This works at a meeting of supports as well.
For the [exact one-character quartic forms](two_support_quartic_source_reduction.md#canonical-quartic-forms-on-the-remaining-character-loci),
the carrier and its conjugate are smooth on the supports off the two
common endpoints. There \(H\) and \(Q_i\) have independent normal
differentials and \(Q_j\) is a unit for \(j\ne i\).

If \(\epsilon(v)=0\), view \(v\) as a section of \(\mathcal M(b)\).
For \(K=I_R:\tau F\), there is an exact sequence on \(\mathbf P^3\)
\[
 0\to\widetilde K(c)\to\mathcal O(c)
          \xrightarrow{\tau F}\mathcal M(b)\to0.
 \tag{WC12}
\]
Its connecting class \(\partial(v)\in H^1(\widetilde K(c))\) vanishes
exactly when an actual \(H\in S_c\) lifts \(v\). Saturation of \(I_R\)
then turns sheaf equality into the polynomial membership above. Since
\(H^1(\mathcal O(c))=0\), this group is the cokernel of the ambient
section map. After (WC11) vanishes, it detects the remaining vertex
obstruction; no ACM assumption on \(R\) is imposed.

The same ideal is tied to the critical products:
\[
 K=J:(I\tau F),\qquad K/J=\operatorname{Ann}_A(D\alpha).
 \tag{WC13}
\]
Indeed \(\tau F=-2(-1)^a\alpha\) in \(A\). If \(\alpha\) has generic
parameter order one on every component of multiplicity at least three,
\[
                              K=J:I^2.
 \tag{WC14}
\]
On the generic curvilinear algebra, \(D\alpha\) and \(D^2\) agree;
components of length at most two add no condition. Their annihilators
are determined by generic localizations: an annihilation holding there
holds globally by CI purity. This proves (WC14), without asserting
\(D\alpha=D^2\) globally or flatness of their powers. Thus in this
order-one situation (WC12) is interpolation on the actual second
residual layer, with twist \(b-a\).

Let \(T=\operatorname{Proj}(S/(J:K))\). The curves defined by \(K\) and
\(J:K\) are residual in the original CI, so their Rao modules are dual
with twist \(a+b-4\). For this pair the
[residue-duality argument](self_linkage_spectral_pairing.md#1-a-global-residue-map-with-its-finite-cokernel)
applies with \(K/J=\operatorname{Ann}_A(D\alpha)\) and
\((J:K)/J=\operatorname{Ann}_A(K/J)\). The colons are pure since the
corresponding quotient modules embed in finite sums of copies of \(A\).
The group containing \(\partial(v)\) is therefore
\[
 H^1(\widetilde K(b-a))\simeq H^1(\mathcal I_T(2a-4))^\vee.
\]
Under (WC14), \(T\) is the pure truncation of the actual source with
generic lengths \(\min(n_i,2)\). Generic double annihilators in the
Artinian CI give the square of the maximal ideal on the length
\(n_i\) block, and purity determines \(T\) from those blocks. This
identifies the group at a fixed twist (four for quartic carriers).
The connecting class still depends on the actual mate.

### A balanced actual source with a local cofactor defect

Take the [reduced binomial quartet](chow_realization_moment_separation.md#12-the-integral-44-binomial-pair-four-translates-versus-a-frobenius-thickening)
with \(f=x^4-z^3w\), \(g=y^4-zw^3\). Choose a sign-odd quartic \(H\)
nonzero generically on each component and a general quartic \(P\). Set
\[
 U=f^2+Hg,\qquad F=g^3+PU,\qquad G=U^2.
\]
The pair is proper with support \(V(f,g)\). The linear system spanned
by \(g^3\) and \(US_4\) has no fixed component and gives the Veronese
ratios off \(U=0\), so its general member is integral by Bertini.
Along each component \(F\) is generically smooth, \(f\) is a parameter
on it, \(g\) has order two and \(U=-g^3/P\) has order six. Thus \(G\)
has order twelve on each component. The four marks are the fourth roots
of unity with equal weight, giving \(M_1=0\).
Also \(F_{\rm op}=P_{\rm op}f^2+P_{\rm even}Hg\) lies in \(\mathfrak mD\),
so (WC6) applies.

For general \(P\) there is a point on a component in the open torus
where \(\tau P=0\) and \(PH\ne0\). Indeed the restriction of quartics
has zeros off the finite excluded set, and vanishing at both a torus
point and its distinct sign conjugate imposes two independent conditions
as that point varies in one dimension. At this point \(F\) is smooth,
\(g\) is a unit times \(f^2\) on \(F\), and \(I_R\) is given by \(f^{11}\)
on \(F\). Modulo \(F\) the leading terms of \(\tau F\) and \(\tau G\)
along the component are \(-2\tau P\,Hg\) and \(4H^2g^2\).
A local cofactor would have generic order two and thus be divisible by
\(g\) on this regular surface. Its quotient by \(g\) would restrict to
\(-2H/\tau P\) on the component, which has a pole at the chosen point.
Hence \(\epsilon(v)\) can be nonzero even when the marked functional
vanishes on the actual mate class. This control has generic marking
order two.

## 6. A fixed whole-cycle mate is one line

Keep the integral carrier and generic-regularity hypotheses. For a fixed
profile \(\sigma=\sum n_i[C_i]\), of total degree \(ab\), the kernel
\[
 S_b/FS_c\longrightarrow
 \bigoplus_i\mathcal O_F(b)_{\eta_i}/
                 \mathfrak m_{F,\eta_i}^{n_i}\mathcal O_F(b)_{\eta_i}
 \tag{WC15}
\]
has dimension zero or one. A nonzero class has at least those generic
orders; degree exhaustion leaves exactly that entire Cartier cycle.
For two such classes, their quotient is a unit at every codimension-one
point: use equal orders in the DVRs at the \(C_i\), and units elsewhere.
The integral hypersurface is \(S_2\), so this quotient and its inverse
extend across the remaining codimension-two set. Projectivity makes
them constants, proving uniqueness up to scalar modulo \(FS_c\).
Normality away from the prescribed components is not required.

This bounds the fixed-profile mate kernel, not the whole space
\(S_b/FS_c\). The original mate's existence and ambient lift do not
annihilate (WC11) or (WC12), which concern different quotient sheaves.
Row changes preserve \(J,R,K\) and these obstruction classes. Varying
the actual mate outside the fixed line changes \(J\) and can change
\(R,K\) and the obstruction classes. For example, the pairs
\((x^4-z^3w,y^4-tzw^3)\) with \(t\ne0\) cut reduced quartets whose
translated components vary with \(t\). Their once-residual curves are
empty, so both obstruction classes vanish throughout this family. The
whole-cycle condition therefore forces generic divisibility and removes
arbitrary mate freedom, but leaves a finite-point and global cofactor
extension problem. When (WC6) applies, only its critical functional on
the actual obstruction must vanish. No result here forces that final
cancellation or settles an uncovered multiplicity profile.
