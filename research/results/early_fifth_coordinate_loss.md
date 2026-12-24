---
id: STCI-R-0170
type: result
title: Graph quadrics and early loss of the omitted quartic coordinate
scope: "#scope"
statement: "#statement"
proofs:
  - name: "quadratic graph relation and plane descent"
    at: "#graph-quadrics-at-a-controlled-stage"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "saturated degree bounds and early elimination"
    at: "#the-third-stage-in-degrees-66-and-58"
    using: [STCI-R-0020]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "ribbon directions and the projected triple control"
    at: "#which-ribbons-retain-the-coordinate"
    using: [STCI-R-0020]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---
# Graph quadrics and early loss of the omitted quartic coordinate

## Scope

Over an algebraically closed field of characteristic zero let
\(C=[s^4:s^3t:st^3:t^4]\subset\mathbf P^3\) and \(X=V(F_a,G_b)\)
be a hypothetical proper complete intersection with reduced support \(C\),
\(5\le a\le b\), \(m=ab/4\). Write \(H=\mathcal O_{\mathbf P^3}(1)\),
\(S=k[x_0,x_1,x_2,x_3]\), \(J=\mathcal I_{C/X}\).
Let \(\mathcal F_i\) be the saturation of \(J^i\) in \(\mathcal O_X\):
the kernel of the map from \(\mathcal O_X\) to the quotient of
\(\mathcal O_X/J^i\) by its maximal punctual subsheaf. In particular
\(X_i=V_X(\mathcal F_i)\) is the pure truncation, \(\mathcal F_1=J\), and
\(\mathcal F_i=0\) for \(i\ge m\). Generically \(\mathcal F_i=J^i\);
purity gives \(\mathcal F_i\mathcal F_j\subset\mathcal F_{i+j}\).
Put \(h=s^2t^2\) and \(V=\langle s^4,s^3t,st^3,t^4\rangle\).
A section \(u\) lifting \(h\) to \(X_i\) gives its graph in
\(\mathbf P^4\setminus\{p\}=\operatorname{Tot}(H)\), with fifth coordinate
\(z\) and center \(p=[0:0:1:0:0]\) in the coordinate order
\([x_0:x_1:z:x_2:x_3]\). Its reduction is the rational normal quartic \(R\).
Projection is an isomorphism on the graph, which is closed in \(\mathbf P^4\)
by properness, without a smooth-carrier hypothesis.

## Statement

1. Set \(r=\lceil a/2\rceil\), \(j=\lceil b/2\rceil\). If \(h\) lifts
   on \(X_j\) to \(w\), then \((A,L)\mapsto A+Lw\) on \(S_2\oplus S_1\)
   is injective. Thus the graph has at most one independent quadric,
   which, if it exists, avoids \(p\). The proof works at any integer
   \(j\ge1\) with \(rj>m\), or \(rj=m\) and \(a\) even.
2. For either \((a,b)=(6,6)\) or \((5,8)\),
   \(H^0(X_3,H)\to H^0(C,H)\) has image exactly \(V\). In the generically
   curvilinear case \(h^0(X_3,H)=4\); no assertion of this dimension is
   needed in the generic embedding-dimension-two case. The four ambient
   sections always lift, and they span a codimension-one subspace of
   \(H^0(C,H)\) complementary to \(kh\).
3. In the generically curvilinear cases of item 2, write the double's
   conormal quotient as \(q:\mathcal O_{\mathbf P^1}(-7)^2\twoheadrightarrow
   \mathcal O_{\mathbf P^1}(-\ell)\). Necessarily \(5\le\ell\le7\).
   The double lifts \(h\) if \(\ell=5\), never if \(\ell=7\), and exactly
   for nonidentity involutions in the degree-one direction case \(\ell=6\),
   using the coordinate identification below. There is a pure triple on
   this quartic with layer degrees \((6,11)\) retaining \(h\); it cannot
   be the pure third stage of either hypothetical pair.

The geometric mechanism is to test the fourteen quadratic candidates
(ten ambient products and four mixed products with the omitted coordinate)
on the same truncated scheme. Plane descent forces their independence at
the controlled stage. In the shorter (5,8) truncation, two graph relations
instead yield an actual cubic or quartic on the full hypothetical CI.

The first two statements are conditional constraints on actual homogeneous
equations, not exclusions of the two whole bidegrees. The
[last-layer result R-0151](penultimate_coordinate_sections.md) uses a
different (once-linked) stage; the [first ordinary neighborhood
obstruction](../arguments/normal-geometry/section_defects_and_exceptional_cover_controls.md#the-specified-missing-coordinate-and-the-graph-normal-extension)
does not by itself bound this earlier curvilinear stage. The ordinary
truncation surjects onto the pure one with finite-support kernel, so
vanishing of its first cohomology after any twist makes their images
of sections on \(C\) identical (not necessarily their section spaces).

## Graph quadrics at a controlled stage

Put \(T=X_j\), \(K=\mathcal I_{T/\mathbf P^3}\) and \(I=\mathcal I_{C/\mathbf P^3}\).
At the generic point of \(C\), with maximal ideal \(\mathfrak n\) in the
ambient regular local ring, \(K_\eta=\mathfrak n^j+\mathcal I_{X,\eta}\)
and \(\mathfrak n^m\subset\mathcal I_{X,\eta}\) by the Artin length \(m\).
Thus \(K^r\subset\mathcal I_X\) globally: any generically zero image in
the pure curve \(\mathcal O_X\) is zero. If \(rj>m\), all terms of the
generic power lie in \(\mathfrak n\mathcal I_{X,\eta}\) (for mixed terms,
\(K\subset I\) and \(r\ge2\)). The module
\(\mathcal I_X/(I\mathcal I_X)=\mathcal O_C(-a)\oplus\mathcal O_C(-b)\)
is locally free by the regular sequence presentation. Its generic
vanishing gives the stronger \(K^r\subset I\mathcal I_X\).

Suppose \(A+Lw=0\), with \((A,L)\ne(0,0)\). Write \(Q_0=x_0x_3-x_1x_2\).
If \(L=0\), \(A\) is a scalar multiple of the unique quadric \(Q_0\).
Then \(A^r\in (F,G)\) by saturation. In the strict case coefficients
have degrees at most one (negative degree means zero), and the stronger
inclusion makes their restrictions to \(C\) zero. No nonzero such
coefficient vanishes on \(C\). In the equality case allowed here,
\(2r=a\); constant coefficient change makes \(A^r\) the degree-\(a\)
generator, with the other generator of degree \(b\) coprime to it.
That other form would cut on the smooth quadric a divisor of class
\((b,b)\) supported on the curve of class \((1,3)\), impossible.

If \(L\ne0\), let bars denote restriction to \(\Pi=V(L)\). The plane
is a regular cut on both \(X\) and \(T\), because their pure support is
not contained in any plane. Hence \(\bar A\ne0\): otherwise \(L\)
cancels on \(T\) and \(w\) is an ambient linear section, contrary to
its reduction. \(X\cap\Pi\) is a finite complete intersection with
saturated homogeneous ideal \((\bar F,\bar G)\).
Local ambient lifts \(u\) of \(w\) give \((A+Lu)^r\in\mathcal I_X\).
Consequently \(\bar A^r=M\bar F+N\bar G\) with coefficients of
degrees at most one.

In the strict case the stronger inclusion gives local coefficients
in \(I\), hence they vanish on the entire scheme \(C\cap\Pi\).
After restriction to the plane the difference from \(M,N\) is a
Koszul relation for the regular sequence \(\bar F,\bar G\);
its coefficients vanish on \(C\cap\Pi\) too. Thus \(M,N\) vanish there
scheme-theoretically. No nonzero plane linear form vanishes on this
scheme: on \(C\) the divisor of \(L\) has degree four, and sections of
\(H|_C(-\operatorname{div}L)\) are constants. Together with injectivity
of the four ambient linear sections on \(C\), this says the only
ambient linear forms vanishing there are multiples of \(L\). The same
conclusion for constants is immediate. This contradicts \(\bar A\ne0\).

In the equality case \(2r=a\), change the generators (constants in
the degree-\(a\) part) to write \(F=A^r+LB\); this is possible also if
\(a=b\), preserving the plane regular sequence. On \(X\), for each
local lift \(u\) of \(w\), expand
\[
 0=(A+Lu)^r\equiv -LB+rLA^{r-1}u\pmod{L^2}.
\]
Cancel \(L\), a nonzerodivisor on \(X\), and restrict to the plane.
Thus \(\bar B=r\bar A^{r-1}u\) on \(X\cap\Pi\). In particular
\(\bar B\) vanishes on the smaller saturated plane complete
intersection \((\bar A^{r-1},\bar G)\). Its degree \(2r-1<b\)
gives \(\bar B=\lambda\bar A^{r-1}\) with \(\lambda\) linear.
The colon \((\bar A^r,\bar G):\bar A^{r-1}=(\bar A,\bar G)\)
follows from coprimality. Consequently \(ru=\lambda\) on \(V_\Pi(\bar A,\bar G)\), which
contains \(C\cap\Pi\) scheme-theoretically
(\(A+Lw\) vanishes on \(C\)). It follows that
\(rh-\lambda\) is a multiple of \(L|_C\), impossible in characteristic
zero. This proves injectivity, including tangent plane cuts with
nonreduced support intersections. Any two-dimensional space of
graph quadrics has a nonzero member through \(p\); exactly such
quadrics have the form \(A+Lz\). For the original \(j=\lceil b/2\rceil\)
one has \(rj\ge m\), with equality only if both degrees are even.

## The third stage in degrees (6,6) and (5,8)

If the generic transverse embedding dimension is two, both generic
first normal symbols vanish and hence vanish everywhere on \(C\).
Thus the ordinary second truncation is exactly \(V(I^2)\), which
is already pure; hence \(X_2=V(I^2)\). The existing graph-normal
extension obstruction forbids \(h\) there, and therefore on \(X_3\).
In this branch the first loss is at stage two.

Otherwise the generic algebra is curvilinear of length \(m\). The
[saturated perfect complementary pairing](../arguments/normal-geometry/curvilinear_genus_and_defects.md#2-direct-proof-of-the-saturated-duality-and-effective-defects)
gives line bundles \(E_i=\mathcal F_i/\mathcal F_{i+1}=\mathcal O_{\mathbf P^1}(-n_i)\)
for \(0\le i\le N=m-1\), with \(n_0=0,n_1=\ell\) and
\[
 n_{i+j}\le n_i+n_j,\qquad n_i+n_{N-i}=n_N=4(a+b-4)+2.
\]
Multiplication proves the inequality; the top bundle is
\(\omega_C\otimes(\omega_X|_C)^{-1}\). This is saturated duality,
not a claim about ordinary powers. The conormal surjects onto
\(E_1\), so \(\ell\le7\) by [R-0020](quartic_conormal_characteristic_jump.md).

For \((6,6)\) we have \(N=8,n_8=34\), so \(\ell\ge5,n_2\ge9\).
For \((5,8)\), \(N=9,n_9=38\), giving \(\ell\ge5\) and
\(4n_2+\ell\ge38\), so \(n_2\ge8\) and \(n_2\ge9\) if \(\ell=5\).
The three section spaces in twist two therefore bound
\[
 h^0(X_3,H^2)\le9+\max(9-\ell,0)+\max(9-n_2,0)\le13.
\]
Both nilpotent layers in twist one have negative degree, so
\(H^0(X_3,H)\to H^0(C,H)\) is injective.
For \((6,6)\), \(j=3\) and the preceding graph test would require
fourteen independent sections if \(h\) lifted; contradiction.

For \((5,8)\) the graph test by itself applies at \(j=4\).
Suppose \(h\) lifts on \(X_3\). The graph on \(X_2\) gives a
surjective conormal quotient \(\mathcal O(-6)^3\twoheadrightarrow E_1\)
by the rational normal quartic, so \(\ell\le6\).
Subadditivity and complementary duality imply
\[
 3n_3\ge38,\qquad 2n_4+\ell\ge38,\qquad
 n_5=38-n_4\ge38-4\ell,
\]
hence \(n_3\ge13,n_4\ge16,n_5\ge14\). For \(6\le i\le9\),
\(n_i=38-n_{9-i}\ge38-3\ell\ge20\).
Filtering gives
\[
 H^0((\mathcal F_3/\mathcal F_6)(3))=0,\qquad
 H^0(\mathcal F_6(4))=0.
\]
No nonzero downstairs quadric vanishes on \(X_3\), since these
same bounds give \(H^0(\mathcal F_3(2))=0\) and the full \(X\)
has no equation below degree five.

The fifteen graph quadrics map to at most thirteen sections.
Choose two independent kernel members, with \(P=Lz+A\) in the kernel
of evaluation at the projection center, and the other denoted \(Q\). Both are
irreducible because their zero sets contain the nondegenerate integral
rational normal quartic, and both depend on \(z\) since downstairs
quadrics were excluded; in particular \(L\ne0\).
For local lifts \(u\) of the section to \(X\), \(P(u),Q(u)\in
\mathcal F_3(2)\). The expression
\[
 W(u)=P(u)Q_z(u)-Q(u)P_z(u)
\]
lies in \(\mathcal F_3(3)\) and is independent of \(u\) modulo
\(\mathcal F_6(3)\): changing \(u\) by \(\epsilon\in\mathcal F_3(1)\)
changes the first-order term by \(\epsilon(PQ_{zz}-QP_{zz})\),
and the remaining terms contain \(\epsilon^2\). All lie in
\(\mathcal F_6(3)\) by multiplication. Thus \(W\) glues modulo the
sixth stage, and the first vanishing forces \(W(u)\in\mathcal F_6(3)\).

If \(Q=Kz+B\), \(W=KA-LB\) is a nonzero cubic by independence
and irreducibility. If \(Q=z^2+Dz+E\) after rescaling,
\[
 A^2-DLA+EL^2=P(u)^2-LW(u)
\]
is the nonzero resultant quartic, again by irreducibility and
independence: the two primitive polynomials in \(z\) cannot share
an irreducible factor over \(\operatorname{Frac}S\) by Gauss's lemma. In either case the stated
form lies in \(\mathcal F_6\) on \(X\); the second vanishing kills
the quartic and also the cubic after multiplying by a linear
nonzerodivisor. Hence a nonzero form of degree at most four
contains \(X\), contradiction.

More generally the same elimination argument at any stage \(i\)
uses the two vanishings with \(3,6\) replaced as filtration indices
by \(i,2i\), two independent graph quadrics, and the absence of
equations on \(X\) of degree at most four. A downstairs quadric
is impossible: the two vanishings and multiplication by a general
linear form, regular on the pure subquotients, imply
\(H^0(\mathcal F_i(2))=0\). The twists remain \(3,4\).
The comparison works with arbitrary pure truncations of the actual
CI and does not make them complete intersections.

## Which ribbons retain the coordinate

For the projection of \(R\), use the
[embedded graph-normal sequence](../arguments/normal-geometry/section_defects_and_exceptional_cover_controls.md#the-specified-missing-coordinate-and-the-graph-normal-extension)
in binary degrees
\[
0\to\mathcal O(-7)^2\to\mathcal O(-6)^3
 \xrightarrow{(s^2,-2st,t^2)}\mathcal O(-4)\to0 .
\]
The kernel basis is \((2t,s,0),(0,t,2s)\). The middle coordinates
are the consecutive shifted syzygies \((t^2,-2st,s^2)\)
in the normal bundle calculation. By Ferrand doubling, \(h\)
lifts on a ribbon if and only if the conormal quotient \(q\)
extends across the middle bundle: the graph produces the
extension; conversely the extended surjection gives an upstairs
ribbon whose projection is an isomorphism (identity on the
reduction and isomorphism on the square-zero ideal). Equivalently
this is the vanishing of the pushed-out graph extension class.

For \(\ell=7\) no map from \(\mathcal O(-6)^3\) exists; for \(\ell=5\),
\(\operatorname{Ext}^1(\mathcal O(-4),\mathcal O(-5))=H^1(\mathcal O(-1))=0\).
For \(\ell=6\) write \(q=(U,V')\) in the kernel basis, with two binary
linears without common zero. The map extends exactly when
\[
 U=2At+Bs,\qquad V'=Bt+2Cs
\]
for constants \(A,B,C\). The conormal of \(Q_0\) has middle-bundle
coordinates proportional to \((t^2,st,s^2)\), hence kernel coordinates
proportional to \((t,s)\). The quadric direction is therefore
\([s:-t]\); identify the direction map with
\([s:t]\mapsto[U:-V']\), so the quadric direction is the identity.
The extension condition is precisely that its invertible matrix
be traceless, equivalently a nonidentity involution in characteristic
zero. Its fixed points are exactly the two coincidences with the quadric
first normal direction; this does not assert their higher contact orders.
Since the third stage forbids \(h\), the double-retaining cases
lose the section at the double-to-triple transition; the others
already lose it on the double.

## A pure triple retaining the coordinate

On the full rational normal quartic change binary parameter to
\(t'=t-s\), obtaining coordinates \(z_0,\ldots,z_4\) with center
\(p'=[0:0:1:-3:6]\). On the integral Cohen–Macaulay cone over the
twisted cubic defined by the minors of
\[
 \begin{pmatrix}z_1&z_2&z_3\\z_2&z_3&z_4\end{pmatrix},
\]
cut the quartic \(z_0^3z_4-3z_0^2z_1z_3+3z_0z_1^2z_2-z_1^4\).
Off its vertex write
\((z_1,z_2,z_3,z_4)=\lambda(v^3,v^2w,vw^2,w^3)\).
The expression is \(\lambda(z_0 w-\lambda v^4)^3\). For
\(\lambda\ne0\) this is the triple of the smooth quartic on the
cone; the Cartier cut on the CM cone is pure, including at
the vertex. On \(z_0=1\), let \(x=z_1,\ y=z_2-x^2,\ q=z_3-x^3-2xy\).
Eliminating \(z_4\) by the quartic turns the three minors into
\[
 y^2=xq,\qquad yq=q^2=0.
\]
The local ring is free over the parameter \(x\) with basis \(1,y,q\).
The saturated first layer is generated by \(y\bmod q\), the second by \(q\),
and \(y^2=xq\) gives a single simple product zero at \(x=0\). Elsewhere the triple is primitive.
Off the vertex the ribbon conormal quotient is evaluation on
the cone's vertex direction; in shifted syzygy coordinates
this is proportional to \((t'^2,0,0)\). Saturation gives the
constant quotient of \(\mathcal O(-6)^3\), so \(E_1=\mathcal O(-6)\).
The single product zero gives \(E_2=E_1^2([x=0])=\mathcal O(-11)\).

Projection from \(p'\) embeds the triple. The vertex tangent
space is \(z_4=0\), which misses \(p'\). Away from the vertex the
cone tangent planes miss \(p'\): in the base \(\mathbf P^3\)
the point \([0:1:-3:6]\) is not on a tangent to the twisted cubic,
as the first coordinate forces the finite-parameter tangent
direction and then \(2t'=-3,3(t')^2=6\) are incompatible; the
tangent at infinity has first two coordinates zero. Here the
finite parameter is \(t'/s\). The projection is finite (it is
proper with finite fibers), is an isomorphism on the support,
and has injective tangent maps. For the induced finite local map
\(A\to B\), tangent injectivity gives \(\mathfrak m_B=\mathfrak m_A B+\mathfrak m_B^2\), hence
\(\mathfrak m_B=\mathfrak m_A B\) by Nakayama. The residue fields agree;
Nakayama again makes \(B\) generated over \(A\) by 1. This proves the closed immersion. Thus the original
omitted coordinate is a section on this projected pure triple.
In particular \(3(z_1z_3-z_2^2)+(z_1z_4-z_2z_3)\) is a graph
quadric through its projection center. Its first two layers
satisfy the bounds used above, but it cannot occur as \(X_3\)
of either specified pair. It is not asserted to be a truncation
of any other hypothetical pair or itself a proper ambient CI.

## Literature, scope and source

The CM filtrations and effective multiplication divisors are
classical: [Bănică–Forster, §§3.1–3.5](https://www.mathematik.uni-muenchen.de/~forster/eprints/multip_struct.pdf).
The complementary pairing is also a case of [Manolache, *Duality for
Gorenstein Multiple Structures on Smooth Algebraic Varieties*,
main theorem and Remark 2](https://imar.ro/journals/Revue_Mathematique/pdfs/2023/1-2/10.pdf),
Rev. Roumaine Math. Pures Appl. 68 (2023), 141–148: a Gorenstein
free-type CM multiple structure on smooth support has the stated duality;
in the quasiprimitive case the filtrations agree. We use the repository's
local proof of the exact pairings, not just the numerical degree.
[Notari–Ojeda–Spreafico, §2](https://arxiv.org/abs/0812.2578)
give the Ferrand quotient and rational-normal-curve conormal calculation.
[Djaljapayan, arXiv:2612.26121 §6.4](https://arxiv.org/abs/2612.26121)
studies the quadrics through a ribbon on a particular normalization;
that construction does not assert this graph descent on arbitrary
pure CI stages. The newer [December 21 preprint, Theorem 1.2](https://hexagonmath.org/pdf/2612.05475v1)
claims full quintic-carrier exclusion, which if established would make
the hypothetical (5,8) application vacuous. That external theorem
has not been reconstructed here and is not adopted as an accepted
repo result. The graph mechanism is conditional independently of it.
The previously accepted [quartic exclusion R-0001](quartic_carrier_exclusion.md)
supplies the minimum degree assumption for putative STCI pairs.

Source: December 19 pilot note STCI-fifth-coordinate.tex, version 0,
pages 1–6 (reconciled against PR #231). No priority claim; the
literature comparison locates the established filtration and ribbon
theorems, not the short-stage graph-descent conclusion. The distinct [rank-jump and complementary equation tests](first_loss_complementary_equations.md)
and [genus-one section comparison](../arguments/normal-geometry/genus_one_missing_section.md)
now reconcile the remaining three December 19 source notes.

## Limitations

These constraints on actual equations are conditional, not exclusions of
(6,6) or (5,8), or existence theorems for a CI. The ordinary and saturated
filtrations must not be interchanged in layer-degree estimates. The
proof of the graph test uses characteristic zero in the equality
cancellation (the integer r must be invertible); no mixed-characteristic
extension is asserted. The pure triple is a standalone embedded control.

## Review

Independent fresh-context review reconstructed the graph test in both
strict and equal length cases, including the refined stage condition,
regular plane cut with scheme-theoretic intersection, coefficient
comparison and colon identity. It reconstructed the complementary
degree bounds, Wronskian descent modulo the doubled filtration index,
nonzero resultant and general elimination, including the generic
embedding-dimension-two branch. It also recovered the conormal
trace-zero criterion and computed all three local cone minors and the
closed-immersion argument for the pure triple. No rank computation
is a proof dependency. The canonical graph-normal and saturated
pairing proofs and external literature hypotheses were checked.
Independent exploration, constructive development, literature and
editorial review clarified the actual-equation contribution, sharper
stage condition, ordinary/pure comparison and scope of the triple.
The claims concern hypothetical sole-support pairs and do not adopt
the unreviewed external quintic-exclusion claim.
