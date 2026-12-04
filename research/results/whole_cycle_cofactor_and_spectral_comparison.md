---
id: STCI-R-0088
type: result
title: Whole-cycle cofactors, critical products and spectral annihilator maps
scope: "#scope"
statement: "#statement"
proofs:
  - name: marked row functional and global cofactor extension
    at: "research/arguments/torus/whole_cycle_cofactor_transfer.md#2-a-canonical-functional-on-the-marked-row-obstruction"
    using: [STCI-R-0083, STCI-R-0103, STCI-R-0107]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: spectral multiplication and the distinguished different section
    at: "research/arguments/torus/annihilator_spectral_endomorphisms.md#3-the-different-supplies-one-distinguished-regular-spectral-product"
    using: [STCI-R-0108]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---
# Whole-cycle cofactors and spectral annihilator maps

## Scope

Characteristic zero over an algebraically closed field. An actual proper
homogeneous CI \(J=(F_a,G_b)\), \(a\le b\), has entire cycle
\(\sum n_i[C_{[w_i:u_i:v_i]}]\). Put
\(A=S/J\), \(B=k[z,w]\), \(\mathfrak m=(z,w)\),
\(e=a+b-2\), \(D=\operatorname{Nil}(A)\), \(L=\operatorname{Ann}_A D\),
and \(\alpha=F_{\rm op}\), \(\gamma=G_{\rm op}\).
The geometric cofactor statements additionally require an integral carrier
\(F\) regular at the generic point of every supported component.

## Statement

### The cofactor defect has a critical functional

Let \(V_d=(D\cap\mathfrak mA)_d\) and \(c=b-a\). If
\(\alpha\in\mathfrak mD\), the marked determinant canonically factors as
\[
 \bar\ell_\alpha:
 \frac{V_b}{(L\cap V_b)+S_c\alpha}\longrightarrow k,
 \qquad \bar\ell_\alpha([\gamma])=2M_1.
\]
For \(\alpha=z d_0+w d_1\), it evaluates the restricted critical
products as \([w]\lambda(d_0\gamma)-[z]\lambda(d_1\gamma)\), in
degree \(a+b-1\). The restriction is canonical even when its extension
to the full row quotient depends on the chosen decomposition. The weaker
hypothesis that the marked \(\alpha\) class dies under the natural Rao
socle-to-head map also gives this factorization.

Full ambient cofactor interpolation kills the obstruction class and
hence its value under the critical functional. In
[R-0089](quartic_quintic_nonzero_first_moment.md) the cubics \(H_U,H_h\)
vanish on both supports, so \(\alpha=zH_U-wH_h\in\mathfrak mD\).
The functional applies to \(\gamma=ywH_U+zxH_h\) and has value \(2\).
Thus both the class and its critical value can survive for an actual
entire translated-cycle pair. For arbitrary \(\alpha\),
the functional descends through the mate's Tor quotient exactly when
\(\lambda(\alpha D_{b-1})=0\), equivalently
\(\alpha D\subseteq\mathfrak m^2A\). This is one-sided scalar descent;
it does not by itself annihilate the surviving marked Tor class. These
are actual product maps, not ordinary multiplication traces.

### What the whole-cycle mate condition supplies

By [R-0107](whole_cycle_cofactor_extension.md), under the additional carrier hypotheses, \(\tau G\) is generically
divisible by \(\tau F\) in the actual CI algebra. On the once-residual
curve with ideal \(I_R=J:I_Y\), its global extension has two exact stages:

1. The particular section class of \(\tau G\) in
   \(\mathcal O_R/(\tau F)\), supported at finitely many singular points
   of the conjugate carrier \(\tau F\), must vanish.
2. Once it does, a connecting class in
   \(H^1(\widetilde K(b-a))\), \(K=J:(I_Y\tau F)\), must vanish
   for a single ambient polynomial cofactor to exist.

The colon is \(K/J=\operatorname{Ann}_A(D\alpha)\). If \(\alpha\)
has generic parameter order one on every component of multiplicity at
least three, then \(K=J:I_Y^2\). Liaison identifies the lifting group
with \(H^1(\mathcal I_T(2a-4))^\vee\) for \(T=V(J:K)\). Under the
order-one hypothesis \(T\) is the actual pure truncation with generic
lengths \(\min(n_i,2)\).
An [actual balanced \((12,16)\) source](../arguments/torus/whole_cycle_cofactor_transfer.md#a-balanced-actual-source-with-a-local-cofactor-defect)
has a nonzero first-stage defect even though the marked functional applies.

R-0089 has a first-stage defect too. Work on \(C_+\) in the chart
\(z=1\) at a point \(P\) with \(x^5=-1\), \(y=x^3\), \(w=x^4\).
On this chart the coefficients of \(H_U,H_h\) in the witness identity
\(xF=a_0H_U+b_0H_h\) restrict to \(x(1-x^5),1-x^5\) on \(C_+\).
They are units at \(P\), so \(F\) is smooth there and \(h=H_h|_{V(F)}\)
cuts \(C_+\) locally. Since its multiplicity is three, the once-residual
curve is cut by \(h^2\) on this smooth carrier. Both coefficients vanish
at \(\tau P\), so \(\tau F\) is singular at \(P\). Its class in
\(\mathcal O_R\) is a multiple of \(h\) with coefficient vanishing at \(P\).
Meanwhile \(\tau G=2\gamma\) on \(R\), and the coefficient of \(h\) in
\(\gamma=ywH_U+zxH_h\) has value
\[
 \bigl(zx-yw\,b_0/a_0\bigr)(P)=x(1-x^5)(P)=2x(P)\ne0 .
\]
Thus \(\tau G\) is not divisible by \(\tau F\) on \(R\) at \(P\).
The obstruction occurs at the singular point of the conjugate carrier.

By [R-0103](fixed_whole_cycle_mate_uniqueness.md), for a fixed carrier
and fixed entire multiplicity cycle, the exact mate-order kernel inside \(S_b/FS_{b-a}\) has dimension zero or one.
Thus the mate, if it exists, is unique up to scaling and allowed row changes;
there is no independent mate freedom with which to repair these defects.

### The spectral endomorphism and its regular marked section

On \(A_{k(z,w)}\), multiplication by \(q=xy/(zw)\) has eigenvalues
\(q_i=u_i/v_i\) and characteristic polynomial
\[
 \det(TI-\mu_q)=
 \left(\frac{\prod_i(v_iT-u_i)^{n_i}}{\prod_i v_i^{n_i}}\right)^4.
\]
The fourth power is the quartic projection degree; the actual rank-\(m\)
endpoint projection gives the normalized binary spectral polynomial itself.
The full paired Chow polynomial requires the commuting second operator
\(\mu_{x^4/(z^3w)}\) and its determinant pencil. These norm formulas
retain multiplicities but do not recover embedded nilpotent multiplication.
Substituting the commuting operators into the classical quartic Chow
factor, with all six dual Plücker coordinates retained, and taking its
norm likewise gives the full framed classical Chow product (to the
fourth power for the rank-\(4m\) projection).

Globally \(Uzw-Vxy\) is a graded pencil on \(A,D,L\) and the residue
sequence. By [R-0108](spectral_annihilator_stability.md), a degree-zero \(\mu_q\) preserves \(L\) **if and only if all
\(q_i\) agree**. Nevertheless, with \(J_{xy}=F_xG_y-F_yG_x\) and
\(J_{zw}=F_zG_w-F_wG_z\), the whole-cycle identity gives
\[
 J_{xy},J_{zw}\in L,\quad \operatorname{Ann}_A J_{xy}=D,
 \qquad qJ_{xy}=2J_{zw}\in A_e,
 \qquad M_1=0\iff J_{zw}\in(\mathfrak mA)_e.
\]
The inclusion \(AJ_{xy}\simeq(A/D)(-e)\hookrightarrow L\) is the
weighted trace-form map. Ordinary traces annihilate \(D\) and its
critical products; the Frobenius residue can detect them. Also \(J_{zw}\)
already acts as zero on \(D\), so that operator equality alone cannot
force its central residue to vanish.

## Limitations

These maps connect whole-cycle realization, cofactor extension, higher
residual layers and spectral trace. R-0089 disproves automatic
annihilation and ambient cofactor interpolation, even though its
integral quartic carrier is regular at the generic points of both
supported curves. Generic divisibility and mate uniqueness retain
these carrier hypotheses. The operator and different-section identities
hold under the entire-cycle hypothesis alone. The fixed-quartic
single-support assertion remains open.

## Review

On November 30, 2026 distinct source and geometry investigators developed
the cofactor comparisons; an independent extension reviewer reconstructed
the critical functional, restricted products, generic divisibility,
two-stage sheaf lifting, colon identification and fixed-profile uniqueness,
then checked the written cofactor owner.
The same reviewer independently checked the ideal-containment formulation
of one-sided scalar descent obtained during synthesis.
A distinct endpoint reviewer independently reconstructed and checked the
written spectral owner, including the homogeneous pencil, paired norm,
weighted trace-form inclusion, central different criterion and exact
annihilator stability boundary. The linked norm, residue and first-jet
theorems retain their inherited review scopes.
A separate synthesis reviewer checked the integrated mathematical state,
generality, next-task comparison and retrieval structure.
On December 1, independent reviews reconstructed the geometric
localization, fixed-twist liaison comparison and balanced control.
