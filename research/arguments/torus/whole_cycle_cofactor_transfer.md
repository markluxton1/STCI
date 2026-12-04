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

Use [R-0107](../../results/whole_cycle_cofactor_extension.md#generic-and-smooth-locus-divisibility), with the same integral, generically regular carrier hypotheses. Put \(I=I_Y,\ I_R=J:I\); then \(\tau G\in(\tau F)+J\) at each generic component (WC10), and the divisibility holds at every smooth point of \(\tau F\). The global gate remains \(\tau G-H\tau F\in(I_R)_b\), \(H\in S_c\), equivalently (WC2), realized by the actual row change \(G'=G-\tau(H)F\).

## 5. Two stages of cofactor extension and the marked product colon

The [two-stage extension proof of R-0107](../../results/whole_cycle_cofactor_extension.md#two-stage-extension-and-the-residual-colon) identifies the following obstructions. For \(u=\tau F|_R,\ v=\tau G|_R\), let \(\mathcal M=\operatorname{im}(\mathcal O_R(-a)\xrightarrow u\mathcal O_R)\). First the section
\[
 \epsilon(v)\in H^0((\mathcal O_R/\mathcal M)(b))                 \tag{WC11}
\]
must vanish. Its support lies on \(\operatorname{Sing}(\tau F)\cap R\); the quotient sheaf itself need not have finite support. Then the connecting class of \(v\) in the sequence
\[
 0\to\widetilde K(c)\to\mathcal O(c)\xrightarrow{\tau F}\mathcal M(b)\to0
 \tag{WC12}
\]
must vanish, where
\[
 K=J:(I\tau F),\qquad K/J=\operatorname{Ann}_A(D\alpha).         \tag{WC13}
\]
Under generic order one of \(\alpha\) on components of weight at least three,
\[
 K=J:I^2.                                                       \tag{WC14}
\]
The lifting group \(H^1(\widetilde K(c))\) is dual by liaison to \(H^1(\mathcal I_T(2a-4))\), with \(T=\operatorname{Proj}(S/(J:K))\); under (WC14), \(T\) is the pure truncation of generic lengths \(\min(n_i,2)\). The connecting class still depends on the actual mate. These tests do not kill either obstruction; the following example illustrates the first stage.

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

Apply [R-0103](../../results/fixed_whole_cycle_mate_uniqueness.md#proof) to the fixed profile and integral carrier regular at its supported generic points. Its mate-order kernel (WC15) inside \(S_b/FS_c\) has dimension zero or one. Degree exhaustion fixes the entire cycle, and the S2 extension property then forces the ratio of two candidate sections to be a constant. This conclusion does not require normality away from the supported generic points.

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
