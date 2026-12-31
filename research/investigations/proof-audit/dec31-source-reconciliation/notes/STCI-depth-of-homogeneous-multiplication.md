# How many multiplication layers detect a homogeneous pure power?

29 December 2026 · A uniform criterion and a sharp family with unbounded depth

**Result.** The simultaneous ribbon measurements can all vanish for a tensor that has no homogeneous lift, even when the entire extension on the layer sampled by the ribbons is split. For a family of actual complete intersections of degrees \(p,2k\) supported on a line, the first layer detecting any failed lift in a specified direction is exactly \(2k-2\), after separating point torsion. Both degrees can grow. This is a statement about the information in the filtration. It gives no such lower bound for a hypothetical rational-quartic endpoint.

## 1. Universal setup and test

Work in characteristic zero. Write \(C\) for the smooth support, \(I=I_C\), \(X=V(F_a,G_b)\) for a proper complete intersection of sole support \(C\), \(J=I_X\), \(K=J:I\), \(s=a+b-4\). Use sheaf ideals and ambient twists. Set
\[
 T=K/J=\omega_C(-s),\quad B=J/JK,\quad
 U=(I^q+JK)/JK,\quad M=B/U,
\]
where \(r=\max\{i:I^i\mathcal O_X\ne0\}<q\), so \(I^q\subset J\). The predecessor is \(Y=V(K)\). The previous divided multiplication calculation prescribes
\[
 \mu:I^q\longrightarrow\operatorname{Sym}^q N^\vee
       \xrightarrow{\,v^{\otimes q}/\delta_0\,}T\hookrightarrow\mathcal O_X.
\]
Assume the quotient is regular. Fix all lower equation coefficients through order \(d-1\), on which the power vanishes. Choose any reference lift through \(C\) to order \(d\) and write \(u\) for its divided value. The correction is \(\theta=\mu-u\), with \(u=0\) available for stationary lower jets. The following test concerns that one order. Additional requirements on a prescribed moving predecessor or higher-order residual graph are separate.

First \(\theta\) must kill \(I^q\cap JK\). Denote its induced map on \(U\) by the same letter. Define
\[
 P_\theta(w)=\operatorname{Tr}_X\big(H^1(\theta(s))\,\partial w\big),
 \qquad w\in H^0(M(s)),
\]
where \(\partial\) comes from \(0\to U\to B\to M\to0\). Homogeneous corrections through \(C\) exist if and only if \(P_\theta=0\). Indeed, changing the order-\(d\) coefficients changes the divided value on \(AF_a+BG_b\) by the corresponding linear combination of the corrections modulo \(J\), up to sign. Koszul and double linkage give
\[
 B=\mathcal O_Y(-a)\oplus\mathcal O_Y(-b),\quad
 \operatorname{Hom}_X(B,\mathcal O_X)=H^0((I/J)(a))\oplus H^0((I/J)(b)).
\]
Every such section lifts to a homogeneous form since \(H^1(J(t))=0\). Thus \(\theta\) must extend from \(U\) to \(B\), which is exactly the boundary test by functorial duality with \(\omega_X=\mathcal O_X(s)\). A different reference adds a map already extending to \(B\).

This paragraph recalls the earlier homogeneous test. Its ingredients are the [marked Artin-step calculation](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/arguments/residuals/marked_deformation_and_absorption.md) and [duality on proper curves, Lemma 53.4.1](https://stacks.math.columbia.edu/tag/0E31). The open comparison was how much of this test survives on the ribbons.

## 2. The depth of a failed lift

Let \(\tau\) be the maximal finite-length subsheaf of \(M\), \(\bar M=M/\tau\). First test \(H^0(\tau(s))\). This checks local extension across point torsion. Indeed after enlarging \(U\) by the inverse image of \(\tau\), the new quotient is maximal Cohen–Macaulay wherever nonzero and has vanishing local \(\mathcal Ext^1(-,\mathcal O_X)\) by one-dimensional Gorenstein duality. The boundary criterion for the enlargement is local as its quotient is finite.

Assume this test passes. Then \(P_\theta\) descends to \(H^0(\bar M(s))\), since \(H^1(\tau(s))=0\). Put
\[
 D_j=0:_{\bar M} I^j,\quad
 \mathcal H=\mathcal Hom_X(\bar M,\mathcal O_X).
\]
Call the least \(j\ge1\) with nonzero restriction to \(H^0(D_j(s))\) the detection depth. Set it to infinity for a liftable coefficient. Equivalently one can take the inverse image of \(D_j\) in \(M\). The use of \(\bar M\) is essential to the precise convention here. It allows multiplication to vanish modulo point torsion.

There is a simple dual description. Let \(o_\theta\in H^1(\mathcal H)\) be the class corresponding to the descended functional. Then
\[
 \boxed{\quad P_\theta|_{H^0(D_j(s))}=0
 \ \Longleftrightarrow\
 o_\theta\in\operatorname{im}\big[H^1(I^j\mathcal H)\to H^1(\mathcal H)\big].\quad}   \tag{1}
\]
To prove this, dualize the map in (1) by Serre duality. The pure module \(\bar M\) is reflexive over the Gorenstein curve \(X\). Thus the dual map restricts evaluation on \(\mathcal H\) to \(I^j\mathcal H\), with twist \(s\). Its kernel is exactly \(H^0(D_j(s))\), by biduality and \(\mathcal O_X\)-linearity. This proves the claim. The class can also be read from differences of local extensions of \(\theta\). They vanish on \(U\), hence factor through \(\bar M\). Since \(I^r\subset K\), \(I^rB=0\), and the test is complete by \(j=r\).

The annihilator filtration has a classical analogue in [Drézet, Coherent sheaves on primitive multiple schemes, §1](https://webusers.imj-prg.fr/~jean-marc.drezet/papers/Var_M6.pdf). Formula (1) uses no primitive hypothesis. The order \(d\) of the deformation and the index \(j\) of normal multiplication have different meanings.

For a target landing in \(T\) the preceding ribbon construction samples products of sections of \((0:_M I)(s-1)\) with sections of \(\mathcal O_C(1)\). These fall within the first test. They need not exhaust even that layer. We now see that even keeping the full extension there can miss the answer.

## 3. An actual family in unbounded degrees

Use the line \(C=(x=y=0)\) with base coordinates \(z,t\). Choose \(p\ge3,\ k\ge4\) and relatively prime nonzero binary forms \(A,B_0\) of degrees \(2k-2,k-1\). Take
\[
 F=x^p,\qquad G=y^{2k}-B_0xy^k-Ax^2,\qquad q=(p+1)k.
\]
Give \(x,y\) normal weights \(k,1\) and \(z,t\) weight zero. This is a proper homogeneous intersection with sole support the line. Projection to \([z:t]\) is finite on the schemes in the calculation, so pushing forward and taking weights is exact. In the proof subscripts on modules are weights. Ordinary polynomial degrees determine twists on the line.

Put \(u=y^k\) for this example only, and use
\[
 (1-B_0w-Aw^2)^{-1}=\sum h_i w^i,\qquad
 (1-B_0w-Aw^2)^{-2}=\sum c_i w^i,
\]
with negative indices zero. The monic relations give a basis \(x^i y^j\), \(i<p,\ j<2k\). The predecessor drops the top monomial \(S=x^{p-1}y^{2k-1}\), of weight \(q-1\). Indeed \(S\) generates the transverse socle everywhere. We have \(I^q\mathcal O_X=0\) and \(y^{q-1}=h_{p-1} S\) generically nonzero, so \(r=q-1\).

For \(f\in k[z,t]_m,\ m=(p-1)(k-1)+1\), prescribe
\[
 \mu_f(y^q)=fS,\qquad \mu_f(x^i y^{q-i})=0\quad (i>0).
\]
For \(f=\ell^m\) with \(\ell\) linear these are the pure powers \(v=(0,\ell)\), \(\delta_0=\ell^{p+2k-2}\). We work at \(d=1\). The earlier homogeneous image calculation is
\[
 \mu_f\text{ lifts}\ \Longleftrightarrow\
 f\in c_{p-1}k[z,t]_1+c_{p-2}k[z,t]_k.                               \tag{2}
\]
For clarity, the identity behind (2) is
\[
 y^q=(h_pu+Ah_{p-1}x)F+\Big(\sum_{i=0}^{p-1} h_i x^i u^{p-1-i}\Big)G.
\]
Only corrections of weights \(pk-1,2k-1\) respectively can contribute to \(S\). Degree \(p\) supplies none of the former. The latter are \(P_1y^{2k-1}+P_kxy^{k-1}\), with binary coefficients of the indicated degrees. Reduction gives (2) by convolution. These corrections give zero on all mixed generators by weight. The \(c_i\) satisfy \(i c_i=(i+1)B_0c_{i-1}+(i+2)Ac_{i-2}\). Consecutive terms have no common zero, by descent to \(c_0=1\) where \(A\ne0\), and by \(c_i=(i+1)B_0^i\) where \(A=0\). Thus every \(f\) is locally attainable, so descent and the point test hold. The global image has dimension at most \(k+3<m+1\). Pure powers span the target, so a general pure power fails.

**Depth theorem for this family.** The entire restricted functional is zero through \(j=2k-3\) for every \(f\). At \(j=2k-2\) its restriction already determines the full answer (2). In particular the first detection of every failed lift is exactly \(2k-2\). Moreover the ambient extension pushed out to \(T\) is split on the raw submodule \(0:_M I^{k-2}\), before removing point torsion. Thus even the labeled mapped ribbons and their gluing classes are identical for all \(f\).

## 4. Proof of the depth theorem

Only weight \(q\) in \(M\) contributes to \(P_{\mu_f}\), since the boundary respects weights and \(\mu_f\) uses only \(y^q\). For \(i=0,1,2\) let \(v_i\in B_q\) be the class of \(x^i u^{p+1-i}\). These monomials belong to \(J\) by weight. Use component coordinates for \(B_q\) from multiples of \(F,G\), respectively:
\[
  (u,x)\quad\text{and}\quad (x^{p-1},x^{p-2}u).
\]
The \(F\)-components of \(v_i\) are \(h_{p-i}u+Ah_{p-1-i}x\), by the recurrence. The \(G\)-component is the reduction of
\(\sum_{a=0}^{p-1-i} h_a x^{a+i}u^{p-1-i-a}\). We have \(U_q=\langle v_0\rangle\).

**A subbundle used below.** In \(B_q\) let \(w_0\) denote the pure \(G\)-component \(x^{p-2}u-B_0x^{p-1}\). The three columns \(v_0,v_1,w_0\) are independent at every point of the base. Where \(A\ne0\) the determinant of the first two \(F\)-components is \(\pm A^p\) by recurrence. Where \(A=0\), \(B_0\ne0\), their \(u\)-coordinates are \(B_0^p,B_0^{p-1}\). Multiplying their \(G\)-components by \(u\) and taking the coefficient of \(x^{p-1}u\) gives \(c_{p-1},c_{p-2}\), which there equal \(pB_0^{p-1},(p-1)B_0^{p-2}\). The resulting two rows are independent, and \(w_0\) maps to zero in both. This proves the subbundle assertion. In particular \(M_q\) is locally free and equals \(\bar M_q\).

**Why the first \(2k-3\) tests vanish.** Work first at the generic point. Write \(j=2k-3\). In weight \(q+j\) the image of \(I^q\) is spanned by \(y^jv_0,y^jv_1\). Indeed a monomial with \(i\) factors \(x\) there has ordinary normal degree \(q+j-(k-1)i\). Thus \(i\le1\) is necessary and sufficient. On \(B_q\), multiplication by \(y^j=y^{k-3}u\) has kernel \(\langle w_0\rangle\). On the \(F\)-component multiplication by \(u\) takes \(u,x\) to \(B_0xu+Ax^2,xu\), independent generically. On the \(G\)-component it has exactly the displayed kernel. The remaining \(y^{k-3}\) does not hit a relation or the deleted top monomial.

Consequently \((D_j)_q\) lies in the span of \(v_1,w_0\) modulo \(v_0\). Since this is a subbundle with locally free quotient, the inclusion holds on the entire line. With \(s=p+2k-4\), the two generators give line bundles of degrees
\[
 s-\deg(xu^p)=p+2k-5-pk<0,\qquad
 s-\deg(Gx^{p-2}u)=-k-2<0 .
\]
Thus \(H^0(D_j(s))_q=0\). The same holds at all earlier steps.

**Why the next test is complete.** Take \(j=2k-2\). It suffices to prove \(I^jM_q=0\) generically, since \(D_j\) is computed after removing torsion. For \(y^j\) the three vectors \(y^jv_i\), \(0\le i\le2\), all come from \(I^q\). They span \(y^jB_q\) generically. Indeed multiplication by \(u\) has rank three as above. The first two \(F\)-components remain independent, and
\[
 u(v_0-B_0v_1-Av_2)=u^pG
\]
has pure \(G\)-component \(h_{p-1}x^{p-1}u\ne0\) generically. Multiplication by \(y^{k-2}\) keeps this component since its \(y\)-exponent becomes \(2k-2\).

For any mixed monomial \(x^a y^{j-a}\), \(a\ge1\), the \(G\)-component is killed by weight in the predecessor. Its weight there is at least \((p-1)k+j+(k-1)>q-1\). The \(F\)-component can be removed generically using \(v_0,v_1\), whose products by the monomial are in \(I^q\). Hence \((D_j)_q=\bar M_q\), as required. There is no other weight to test.

**Why the raw ribbon extensions are split.** Put \(l=k-2\) and take the preimage \(B'\) of \(0:_M I^l\) in \(B\). Its weight \(q\) piece is exactly \(U_q\) because multiplication by \(y^l\) identifies \(B_q\) with \(B_{q+l}\) and \(U_q\) with \(U_{q+l}\). Its pieces of weights \(q-k\) and \(q-1\) are zero. At \(q-k\) multiplication by \(y^l\) is injective and the target lies below weight \(q\). At \(q-1\) the \(F\)-component is spanned by \(y^{k-1}\). After multiplication by \(y^l\) its image has no \(xy^{l-1}\) term, whereas the generator \(y^{l-1}v_0\) of the target \(U\)-piece has generically nonzero such term in that component. The \(G\)-component has basis \(x^{p-2}y^{k-1},x^{p-3}y^{2k-1}\). Their multiples by \(y\) are independent where \(A\ne0\) by the defining relation, and \(y^{l-1}\) preserves independence. Generic vanishing of these pieces of \(B'\) suffices since \(B\) is free over the line locally.

Project \(B'\) to weight \(q\) and apply \(\mu_f\). This is an ambient module map to \(T\). It is linear on the base, and no product by \(x\) or \(y\) enters weight \(q\), since the two possible source pieces vanished. It extends \(\mu_f\) from \(U\), giving the asserted splitting. In particular both normal and gluing data vanish for every ribbon section, not merely their sum.

## 5. One fixed endpoint with two answers

For \(p=3,\ A=\tfrac32t^{2k-2},\ B_0=z^{k-1}\), the image in (2) equals
\[
 (3t^{2k-2}+3z^{2k-2})k[z,t]_1+2z^{k-1}k[z,t]_k .
\]
The pure power \(t^{2k-1}\) is realized by \(P_1=t/3,\ P_k=-B_0t/2\). The pure power \((t+z)^{2k-1}\) fails because the coefficient of \(z^2t^{2k-3}\) must vanish. The two proposals use different displacements. For \(k=4\) the first distinguishing index is six, at deformation order one.

As a check independent of the subbundle argument, direct reduction of monomials at \(A=5,B_0=3\) for \(3\le p\le10,\ 4\le k\le9\) gave dimensions \(0,1,2,3\) for the weight-\(q\) annihilators at indices \(k-2,k-1,2k-3,2k-2\) in all 48 tests. These are fiber dimensions. The global section vanishing requires the negative degrees proved above.

**Scope and comparison.** The result beyond the previous homogeneous image calculation is the strict failure of ribbon recovery and the exact detection depth. The line model has actual bounded-degree sources, without any prescribed upper bound common to the family. The theorem concerns one coefficient. It does not claim that the positive example integrates to a residual collision, or that either behavior occurs on the rational quartic. In the latter problem (1) supplies a uniform way to compare the section layers and the same two equations. The remaining geometric question is where the class of a specified quartic tensor lies in that filtration. This is separate from any claim that arbitrary set-theoretic complete intersections arise by collision.
