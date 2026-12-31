# Actual sources under specialization: sections, linkage and attachment

The section defect of an invariant pure hull, the failure of a colon to
commute with specialization, and the normal-equation comparison defect
are different constructions. The exact sequences below retain their
actual family sources. They do not identify those defects or force any
one of them to be nonzero. The specialization sequences and the local
colon control were independently reconstructed during the November 23,
2026 synthesis; the linked comparison and attachment results retain
their own stated review scopes.

The later [relative Chow-source first-jet comparison](../torus/relative_chow_source_jets.md)
separates flat generic-support specialization from special reduction,
and uses sign symmetry to control the first projection-normal image.
Its Tor terms are not the section or colon/Ext terms below. The
[actual collision control](../torus/relative_chow_collision_control.md)
has compatible once-linkage and an actual new reduced-support jet,
while the marked source residue specializes without correction.

There is a fixed-support Quot description for the full intrinsic limits
of an actual simple/double source. Write \(J_t\) for the ideal in the
flat Hilbert orbit closure and \(I_Y\) for the fixed reduced support.
The generic containment \(I_Y^2\subseteq J_t\subseteq I_Y\) persists
by the closed Hilbert incidence of the two fixed schemes. Then
\(\mathcal I_Y/\mathcal J_t\) is flat over the orbit-closure base,
as the kernel of \(\mathcal O_{Z_t}\to\mathcal O_Y\) between flat
families. It is an actual quotient of the fixed conormal sheaf
\(\mathcal I_Y/\mathcal I_Y^2\), including at both limits. This
retains the embedded endpoint corrections. It does not give
freeness over the projection base or cancellation of the marked
residue. The [sign-linkage argument in the wide-mate range](../torus/marked_pairing_rao_socle.md#a-residual-cut-by-the-projection-line-forces-a-cyclic-pair)
uses the original equations and a different auxiliary residual.

## Three spaces of equations

Take a flat embedded projective curve family \(\mathcal X\subset
\mathbf P^3_V\) over a DVR \(V\) with uniformizer \(\pi\) and
residue field \(\kappa\). Let \(P\subset\mathcal O_{X_0}\) be the
maximal point subsheaf. In any fixed ambient degree \(d\) the
[comparison on the whole family](https://github.com/markluxton1/STCI/blob/646f41ff9af9ca408aa710eaff3a64c74e193280/research/investigations/proof-audit/dec31-source-reconciliation/reviews/STCI-linked-research-plan.md#gap-3-which-special-equations-actually-lift-in-families)
is
\[
 \underbrace{H^0(\mathcal I_{\mathcal X}(d))\otimes_V\kappa}_{L_d}
 \ \subseteq\ \underbrace{H^0(\mathcal I_{X_0}(d))}_{S_d}
 \ \subseteq\ \underbrace{H^0(\mathcal I_{X_0^{\rm pure}}(d))}_{U_d}.
\]

* Flatness identifies \(\mathcal I_{\mathcal X}/\pi\mathcal I_{\mathcal X}\)
  with the special ideal. The multiplication-by-\(\pi\) sequence gives
  \(S_d/L_d=H^1(\mathcal I_{\mathcal X}(d))[\pi]\).
* The ideal quotient sheaf \(\mathcal I_{X_0^{\rm pure}}/\mathcal I_{X_0}\)
  equals \(P\). Hence \(U_d/S_d\) is the **image** of \(U_d\) in
  \(H^0(P(d))\). The image need not fill that space.

Both differences vanish for the full intersection of a family remaining
a proper CI of fixed type, by Koszul and purity. This argument does
not automatically pass to a predecessor, a deletion or a limit losing
the presentation. The [last-quartic converse](../residuals/primary_specialization.md#the-incoming-family-and-its-converse)
gives an affirmative lift for a specified family. Its equation module
along \(C\), the [missing union of deletions](../torus/marked_embedded_deletions.md#recovery-of-a-given-top-and-the-correction-in-a-family)
and the graded section-hull correction below use different modules.
For [opposite limits](../torus/chow_matched_equation_layers.md#opposite-limits-do-not-recover-actual-contact)
even the two full ideals can miss generic contact on the actual
residual examples. These two degeneration directions differ from the
two points of the quartic used in endpoint calculations.

## Sections after the pure-hull correction

Let \(V\) be a DVR with uniformizer \(t\) and residue field \(k\).
Put \(B_V=V[z,w]\), \(B=k[z,w]\) and \(\mathfrak m=(z,w)\).
Let \(A\) be a finite graded \(B_V\)-algebra, flat over \(V\),
and write \(A_0=A/tA\). Suppose
\[
0\longrightarrow T\longrightarrow A_0\longrightarrow E\longrightarrow0
\tag{SS1}
\]
is the actual pure-hull quotient: \(E\) is the saturated coordinate
algebra of a pure projective curve whose projection center is disjoint
from its support. Thus \(E\) is finite and torsion-free over \(B\),
and \(\dim_B T\le1\). The kernel includes any removed projective
embedded points and any cone-vertex torsion; it need not have finite
length over \(B\).

For the finite free section hull \(N=E_B^{**}\), the
[section-hull argument](../torus/chow_section_parity_defect.md#1-the-finite-free-section-hull)
identifies
\[
D=N/E=H^1_{\mathfrak m}(E).
\]
This \(D\), unlike \(T\), has finite length. Flatness of \(A\) gives
the exact sequence
\[
0\longrightarrow
P:=H^1_{\mathfrak m}(A)/tH^1_{\mathfrak m}(A)
\longrightarrow H^1_{\mathfrak m}(A_0)
\longrightarrow R:=H^2_{\mathfrak m}(A)[t]
\longrightarrow0.                                      \tag{SS2}
\]
Here \(M[t]=\ker(t:M\to M)\). This is the long exact local-cohomology
sequence of \(0\to A\xrightarrow{t}A\to A_0\to0\);
no base-change isomorphism for local cohomology is assumed.

Since \(H^0_{\mathfrak m}(E)=0\) and
\(H^2_{\mathfrak m}(T)=0\), (SS1) gives
\[
0\longrightarrow W:=H^1_{\mathfrak m}(T)
\longrightarrow H^1_{\mathfrak m}(A_0)
\longrightarrow D\longrightarrow0.                    \tag{SS3}
\]
It also gives \(H^0_{\mathfrak m}(T)=H^0_{\mathfrak m}(A_0)\).
Regard \(P,W\) as submodules of the middle term of (SS2). Taking
its quotient by \(W\) yields the canonical comparison
\[
0\longrightarrow P/(P\cap W)
\longrightarrow D
\longrightarrow R/\operatorname{im}(W\to R)
\longrightarrow0.                                      \tag{SS4}
\]
In particular, there is no uncorrected map \(D\to R\) supplied by
these sequences unless the image of \(W\) in \(R\) is zero.

For the equivariant statements take \(V=k[[t]]\) or \(k[t]_{(t)}\)
and a \(k\)-linear action. The sequences respect an involution fixing
\(t,z,w\). More generally, if a weighted family has
\(g(t)=\chi(g)t\), multiplication by \(t\) is equivariant as
\(A\otimes_k k_\chi\to A\). The right term of (SS2)
is then \(R\otimes k_\chi\), with the same character twist in
(SS4). This twist must be retained for parity statements; an intrinsic
torus involution can send \(t\) to \(-t\). In characteristic different
from two, the resulting involution eigenspace sequences are exact.

For a sign-invariant pure-hull ideal with entire translated cycle and
nonzero first moment, the
[parity theorem](../torus/chow_section_parity_defect.md#2-opposite-signs-in-the-same-degree)
requires a nonstandard-sign class in \(D/\mathfrak mD\).
Equations (SS2)--(SS4) locate its possible sources in the actual family
after the embedded correction. They do not show that such a class
cannot survive, and a nonstandard head class is not a converse to
nonzero moment. This comparison retains CI origin when \(A\) is an
actual CI degeneration; replacing \(E\) by an arbitrary free algebra
would discard it.

### The section-defect head survives endpoint removal

The actual specialization maps give a sharper comparison after taking
the \(B\)-head. Under the hypotheses of (SS1),
\[
 \frac{H^1_{\mathfrak m}(A_0)}{\mathfrak mH^1_{\mathfrak m}(A_0)}
       \ \simeq\ \frac{D}{\mathfrak mD}.                 \tag{SS5}
\]
This is canonical, graded, equivariant and compatible with the actual
coordinate multiplication. Indeed, choose a homogeneous filter-regular
parameter \(\ell\in\mathfrak m\) of degree \(e>0\) for the finite
graded module \(T\), of dimension at most one. Its kernel and cokernel
have finite length, so the local-cohomology sequence makes
\(\ell:H^1_{\mathfrak m}(T)(-e)\to
H^1_{\mathfrak m}(T)\) surjective. Thus \(W=\mathfrak mW\),
and (SS3) induces (SS5). These local-cohomology modules need not be
finitely generated; \(W=\mathfrak mW\) does not imply \(W=0\).

Suppose additionally that \(A[1/t]\) is the finite free projection
algebra of the actual generic CI and the **full graded** \(A_0\) is
saturated. Finiteness over \(B\) and absence of the projection center
identify its irrelevant radical with \(\sqrt{\mathfrak m A_0}\),
so \(H^0_{\mathfrak m}(A_0)=0\). The specialization sequence makes
\(t\) injective on \(H^1_{\mathfrak m}(A)\). Čech localization
and generic freeness give \(H^1_{\mathfrak m}(A)[1/t]=0\), so every
element is killed by a power of \(t\). Hence
\(H^1_{\mathfrak m}(A)=0\), and (SS2), including its character,
gives
\[
 \frac{D}{\mathfrak mD}\ \simeq
 \frac{H^2_{\mathfrak m}(A)[t]\otimes k_\chi}
 {\mathfrak m(H^2_{\mathfrak m}(A)[t]\otimes k_\chi)}.    \tag{SS6}
\]
Here \(g(t)=\chi(g)t\), and \(t\) has ordinary degree zero.
Saturation of the pure quotient alone does not justify (SS6).
Nor does (SS6) identify the entire \(D\) with parameter torsion:
the endpoint correction disappears only on these heads.

When the pure-hull ideal is invariant under
\(\tau(z,w,x,y)=(z,w,-x,-y)\) and its entire cycle is translated,
standard sign
\((-1)^d\) in each ordinary degree of the **twisted** torsion head
is therefore sufficient for \(M_1=0\). It does not require \(D=0\).
If \(\tau(t)=-t\), the corresponding untwisted sign is
\((-1)^{d+1}\). No argument here forces this parity automatically.
For a nonsaturated full graded fiber retain both sources in (SS2);
standard parity in the heads of both \(P\) and \(R\otimes k_\chi\)
is sufficient, but the simplification (SS6) is unavailable.

All the specialization maps are \(S\)-linear, but they filter \(D\),
not the free section hull \(N\) by operator-stable free summands.
The [single-quartic control](../torus/chow_section_parity_defect.md#3-the-single-quartic-control-and-the-remaining-question)
has \(xD=yD=zD=wD=0\) and still a nonzero moment: the contribution
uses coefficients linear in \(z,w\) between lifts in \(N\), which
the head does not record. The
[filtered parity criterion](../torus/chow_section_parity_defect.md#4-a-multiplication-filtration-is-sufficient)
specifies additional multiplication structure that would suffice.
Generic CI duality alone does not supply such a filtration or a perfect
specialized pairing on \(N\).

Independent review on November 30 reconstructed (SS5)--(SS6), including
the non-finite-generation issue, saturation hypothesis, character twist
and the precise sufficient parity test.

### Why lifting the Rao filtration cannot give a free flag

Retain the actual SS4 maps and character. Set
\(D_1=\operatorname{im}(P\to D)\) and
\(Q_{\rm src}=D/D_1\), and take the preimage \(N_1\) of
\(D_1\) under \(N\to D\). This is a canonical submodule stable
under the actual coordinate multiplication, with
\[
 N_1/E=D_1,\qquad
 0\to N_1\to N\to Q_{\rm src}\to0.                    \tag{SS7}
\]
But \(Q_{\rm src}\) has finite length and \(N\) is free. Thus
\[
 N_1^{**}=N,\qquad
 \operatorname{Ext}^1_B(N_1,\omega_B)
 \simeq\operatorname{Ext}^2_B(Q_{\rm src},\omega_B)
 \simeq Q_{\rm src}^{\vee}.                             \tag{SS8}
\]
Here \(\omega_B=B\,dz\wedge dw\), with generator degree two
and intrinsic weight four; the last dual carries the contragredient
action, including the source character. The first equality follows
by agreement off the vertex; the others are the dual exact sequence
and graded local duality. Consequently \(N_1\) is free precisely
when \(Q_{\rm src}=0\), when \(N_1=N\).

The same argument applies to the preimage of any stage of a finite
Rao filtration. Every proper stage has full rank and is nonfree;
reflexive saturation erases it. In the full-saturated case \(P=0\),
this construction is just \(E\subset N\), and requiring its
freeness returns to ACMness. Thus this proposed route to the free
multiplication flag is unavailable whenever it is nontrivial.
The [first-order comparison](../torus/chow_section_parity_defect.md#5-only-the-first-order-pairing-needs-to-vanish)
gives a sufficient scalar criterion for balance on individual sources.
A free flag forcing cancellation cannot exist for every actual pair:
the [quartic–quintic witness](../../results/quartic_quintic_nonzero_first_moment.md)
has nonzero marked residue.
The source-preserving construction and duality in (SS7)--(SS8) were
independently reconstructed on November 30.

## Once linkage and the special colon

Let \(\mathcal R\) be a Noetherian \(V\)-algebra, let \(I\subset\mathcal R\)
be the ideal of the fixed mark, and let \(A\) be a finite
\(\mathcal R\)-algebra flat over \(V\). Set
\[
P_C=\operatorname{Ann}_A(I)
   =\operatorname{Hom}_{\mathcal R}(\mathcal R/I,A).
\]
Applying this Hom functor to multiplication by \(t\) gives
\[
0\longrightarrow P_C/tP_C
\longrightarrow\operatorname{Ann}_{A_0}(I)
\longrightarrow
\operatorname{Ext}^1_{\mathcal R}(\mathcal R/I,A)[t]
\longrightarrow0.                                      \tag{SL1}
\]
If \(ta\in P_C\), then \(tIa=0\), and regularity of \(t\) on \(A\)
implies \(Ia=0\). Hence \(P_C\) is \(t\)-saturated in \(A\), so
\(A/P_C\) is torsion-free, and therefore flat, over the DVR. Its
special fiber maps onto the actual special colon quotient, with
\[
0\longrightarrow
\operatorname{Ext}^1_{\mathcal R}(\mathcal R/I,A)[t]
\longrightarrow (A/P_C)\otimes_V k
\longrightarrow A_0/\operatorname{Ann}_{A_0}(I)
\longrightarrow0.                                      \tag{SL2}
\]
These are also statements about sheaf Hom and sheaf Ext, checked
stalkwise on a projective family. For an equivariant \(k\)-linear
family with parameter character \(\chi\), the Ext terms in
(SL1)--(SL2) carry the factor \(k_\chi\), as in (SS2).

If the generic fiber is a proper CI containing \(C\), then
\(A/P_C\) is the flat closure of its once-linked curve, locally over
this trait. Its special fiber equals the special colon precisely when
the displayed Ext torsion vanishes. The
[relative proper-CI theorem](../residuals/residual_liaison.md#21-the-once-linked-curve-is-flat-through-multiplicity-jumps)
proves this compatibility when every fiber remains a proper CI. It
cannot be applied to a full Hilbert limit merely because the generic
fiber is a CI. Neither (SL1) nor (SL2) identifies a full-primary
component through an absorption jump.

### A flat local control with unequal special colons

The [existing marked-family control](../residuals/marked_deformation_and_absorption.md#11-the-full-primary-component-is-not-a-flat-witness-at-absorption)
has the completed local form
\[
\mathcal R=V[[s,x,y]],\qquad
A=\mathcal R/(x^2-ty,xy,y^2),\qquad I=(x,y).
\]
It is free on \(1,x,y\) over \(V[[s]]\): the reductions
\(x^2=ty,xy=y^2=0\) define commuting multiplication operators and
give that basis. For \(a+bx+cy\), annihilation by \(y\) first gives
\(a=0\), and annihilation by \(x\) then gives \(tb=0\). Thus
\[
P_C=V[[s]]y,\qquad
\operatorname{Ann}_{A_0}(x,y)=k[[s]]x\oplus k[[s]]y.
\]
The generic ideal is the CI \((x^2-ty,x^3)\) after inverting \(t\).
The special ideal is \((x,y)^2\), which is not Gorenstein.
The flat once-link limit is
\(A_0/(y)=k[[s,x]]/(x^2)\), whereas the actual special colon quotient
is \(A_0/(x,y)=k[[s]]\). The Ext torsion in (SL1) is exactly
\(k[[s]]x\). It is supported along the marked curve, not a finite
section/Rao defect at a cone vertex. This local control constructs no
global pair for the rational quartic.

The [spectral subcycle calculation](../torus/spectral_subcycle_linkage.md#the-embedded-cusp-point-changes-the-special-residual)
gives a projective comparison with one punctual Ext class at the cusp,
rather than a class along the marked curve. Its total special fiber has
an embedded point. A [fixed-carrier family](../torus/spectral_subcycle_linkage.md#the-discrepancy-can-occur-over-a-family-of-actual-proper-pairs)
separates the two effects: the actual CI and its pure linked pieces
specialize compatibly, but the flat canonical images of those pieces
do not. In contrast, [pure strict graph formation](../torus/spectral_subcycle_linkage.md#what-the-actual-strict-graph-preserves)
preserves actual residual colons before specialization and places the
dualizing-frame condition in the finite conductor.

## Normal cancellation is not actual residual attachment

For a proper CI with ideal \(L\), full \(C\)-primary ideal \(J\),
and \(I=I_C\), the actual first attachment quotient is
\[
Q_1=J/(L+IJ).
\]
The [attachment theorem](../residuals/residual_capacity_and_constructions.md#full-primary-equation-module-and-exact-attachment-divisor)
and [local duality](../local-cohomology/actual_pair_coregularity.md#actual-attachment-equation-modules-are-the-dual-annihilator-layers)
concern this actual source cokernel. In contrast, R-0030's \(\Delta\)
compares the full normal initials of the CI ideal \(L\) with its
filtered actual equation module. Two local controls in a smooth
threefold separate their vanishing conditions.

First take \(\mathcal R=k[[s,x,y]]\), \(I=(x,y)\), and
\(L=(x^a+y^b,xy)\), \(2\le a<b\). This is a sole-supported CI,
so its full primary is \(J=L\) and \(Q_1=0\). Nevertheless the
[full Rees calculation](rees_equation_persistence.md#6-the-torsion-duration-refines-delta-an-exact-family)
gives a nonzero free \(k[[s]]\)-summand of \(\Delta\), in normal
degree \(b+1\), and parameter-torsion duration \(b-a\).

Conversely let \(L=(x,sy)\) with the same mark. Then
\[
L=(x,y)\cap(x,s),\qquad J=(x,y),\qquad
Q_1\simeq k[[s]]/(s).
\]
The first carrier is smooth, so \(\Delta=0\) by the
[smooth-carrier comparison](../../results/local_filtration_comparison_defect.md#statement).
Thus neither vanishing implication holds in general local smooth
threefold geometry. These controls leave open comparisons subject to
additional actual homogeneous-source hypotheses for the fixed quartic.

## Section parity and relative coregularity have different supports

The finite module \(D=H^1_{(z,w)}(E)\) in (SS3) measures failure of
global sections at the cone vertex. The relative module
\(H_{I_C}^1(S/(f,g))\) measures extension from the residual complement;
under the stated first-coregularity and ambient vanishing hypotheses
it is the shifted second-coregularity defect. The
[actual-pair proof](../local-cohomology/actual_pair_coregularity.md)
retains those hypotheses and its projective annihilator-layer comparison.

The reduced quartic already has finite section defect \(kh\ne0\),
as computed in the [section-parity control](../torus/chow_section_parity_defect.md#3-the-single-quartic-control-and-the-remaining-question),
but \(H_{I_C}^1(S/I_C)=0\), since \(I_C\) annihilates \(S/I_C\).
In the other direction, an actual projective CI has zero Rao module,
while a genuine residual meeting \(C\) gives nonzero relative local
cohomology at an attachment. Locally the model \((x,sy)\) above has
\[
H_{(x,y)}^1(k[[s,y]]/(sy))
   =k((y))/k[[y]]\ne0.
\]
Neither a finite Rao defect nor \(\Delta\) can therefore be substituted
for the actual attachment annihilator layers. Equations (SS1)--(SL2)
provide actual-family comparisons without asserting such a substitution
or a universal obstruction to sole support.
