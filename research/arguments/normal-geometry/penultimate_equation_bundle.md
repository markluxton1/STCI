# The equations of the penultimate multiple curve

Let \(C=[s^4:s^3t:st^3:t^4]\subset\mathbf P^3\) over an algebraically
closed field. Write \(I=\mathcal I_C\), \(E=I/I^2\), and fix \(a,b\ge4\)
with \(m=ab/4\) integral. Put \(e=a+b-4\) and
\[
 H=\mathcal O_C(-a)\oplus\mathcal O_C(-b),\qquad
 T=\omega_C(-e)=\det H\otimes(\det E)^{-1}.
\]
The determinant identity follows by adjunction for the regular embedding
of \(C\). The arguments apply in arbitrary characteristic.

The [December 24–28 predecessor and equation notes](../../investigations/proof-audit/dec28-source-reconciliation/equations/README.md) compare the adjunction quotient, extension conics, multiplication divisors, partition constraints and actual homogeneous sources. The [moment-minima note](../../investigations/proof-audit/dec28-source-reconciliation/moments/STCI-moment-splitting-minima.md) proposes an arbitrary-rank recovery of the two lowest torsion-free predecessor-generator degrees. The [predecessor comparison](../equations/predecessor_residue_comparison.md)
verifies recovery from the full algebra and the two regular lattices,
and separates that test from rank with a global residue. The
[relative module](../../results/moving_predecessor_and_attachment.md)
tracks the last quotient in an incoming family. The remaining
proposals retain their individual review scope.

## Detecting the last step on a fixed embedded curve

Fix a locally Cohen–Macaulay curve \(Y\) with reduced support \(C\) and
generic length \(m-1\). Set \(J=\mathcal I_Y\) and \(M_Y=J/IJ\), a coherent
sheaf on \(C\). Then \(Y\) is the residual \(Z:C\) of a proper
degree-\((a,b)\) complete intersection \(Z\) supported solely on \(C\)
if and only if both conditions hold.

1. \(\operatorname{Hom}_C(M_Y,T)\ne0\).
2. There are coprime homogeneous forms \(F\in H^0(J(a))\) and
   \(G\in H^0(J(b))\).

Given such a pair and a nonzero map \(q:M_Y\to T\), both forms map to
zero because \(T(a)=\mathcal O_{\mathbf P^1}(14-4b)\) and
\(T(b)=\mathcal O_{\mathbf P^1}(14-4a)\) have no sections. The map is
nonzero at the generic point since \(T\) is torsion-free. There
\((F,G)\) is strictly contained in \(J\), so the intersection length
is at least \(m\). Properness and Bézout force equality and exhaust its
degree. Hence \(Z=V(F,G)\) has sole support \(C\). Its transverse Artin
Gorenstein algebra has a unique ideal of length one, its socle. This is
the ideal of \(Y\) in \(Z\) generically and is also the ideal of \(Z:C\)
there. Both curves are locally Cohen–Macaulay, the latter by linkage.
With the same sole support, each defining ideal is the contraction of
its localization at the generic point of \(C\). Thus \(Y=Z:C\).

Conversely, linkage in the given complete intersection identifies
\(J/\mathcal I_Z=\operatorname{Ann}_{\mathcal O_Z}(I\mathcal O_Z)
\simeq T\). The resulting quotient \(M_Y\twoheadrightarrow T\) and the
two defining equations give conditions 1 and 2. These duality and purity
statements allow common components. [Franco–Kleiman–Lascu, Propositions
2.1 and 2.3](https://arxiv.org/pdf/math/0003075#page=3)

The criterion uses the actual embedded \(Y\) and its global sections.
It applies to every generic transverse algebra. The
[curvilinear one-step criterion](../one_step_boundary_repair.md#full-one-step-gorenstein-criterion-for-a-fixed-lower-y)
additionally tests an embedded Gorenstein extension with prescribed
multiplication, before any pair of homogeneous equations is known.

## The adjugate sequence for an actual last step

For an actual \(Z=V(F,G)\) as above, let \(\phi:H\to E\) take the
first normal symbols of the two equations. There is an exact sequence
\[
 E\otimes T\xrightarrow{\operatorname{adj}(\phi)}H
 \longrightarrow M_Y\xrightarrow{q}T\longrightarrow0. \tag{1}
\]
Here the twisted adjugate is the natural cofactor map of two rank-two
bundles. The middle arrow sends the two generators to their classes in
\(J/IJ\).

Indeed, choose local generators \(I=(x,y)\) and write
\(F=\alpha x+\beta y\), \(G=\gamma x+\delta y\). For
\(\Delta=\alpha\delta-\beta\gamma\), comparison of the two Koszul
complexes sends their top exterior generators by \(\Delta\). Under
linkage this identifies the local frame of \(T\) with the class of
\(\Delta\) in \(J/(F,G)\). Thus \(J=(F,G,\Delta)\). Its Hilbert–Burch
matrix, with rows corresponding to those three generators, is
\[
 \begin{pmatrix}
 \delta&-\gamma\\ -\beta&\alpha\\ -x&-y
 \end{pmatrix}.
\]
Its maximal minors generate the height-two ideal \(J\). Reducing this
presentation modulo \(I\) gives the adjugate of the symbol matrix in
the first two rows and zeros in the third. Under a change of frames the
adjugate sends \(E\otimes\det H\otimes(\det E)^{-1}\) to \(H\). This
proves (1) globally. The [once-linkage account](../residuals/residual_liaison.md#2-the-residual-uniquely-remembers-the-complete-intersection)
recovers the ambient ideal \((F,G)\) from the low homogeneous pieces
of \(J\).

Put \(K=\operatorname{coker}(\operatorname{adj}(\phi))\). The quotient
\(H\twoheadrightarrow K\) and the vanishing of
\[
 H^1(H\otimes T^{-1})=
 H^1(\mathcal O_{\mathbf P^1}(4b-14)\oplus
     \mathcal O_{\mathbf P^1}(4a-14))=0
\]
give \(H^1(K\otimes T^{-1})=0\), since \(C\) has dimension one.
Therefore \(0\to K\to M_Y\to T\to0\) splits noncanonically. Every map
\(M_Y\to T\) kills the image of \(H\), by the same section vanishings
as above. Hence \(\operatorname{Hom}_C(M_Y,T)=kq\). In particular,
once the proper pair exists, every nonzero map in condition 1 is
surjective and its kernel in \(J\) is \(\mathcal I_Z\).

## Simultaneous singularities and torsion

Reverse linkage gives \(\omega_Y(-e)\simeq I/\mathcal I_Z\), hence
\(\omega_Y(-e)|_C\simeq\operatorname{coker}\phi\). More precisely the
transpose Hilbert–Burch matrix presents the canonical module locally,
up to an invertible twist. Thus \(\operatorname{Fitt}_1(\omega_Y)\)
is generated in \(\mathcal O_Y\) by \(x,y,\alpha,\beta,\gamma,\delta\).
It defines on \(C\) exactly the common zero scheme of the first symbols.
At each of these points \(Y\) has Cohen–Macaulay type two. At every
other point of \(Y\) the matrix has a unit entry and rank one on the
residue field, so the type is one. The first symbols record both surface
differentials on \(C\), since the tangent derivatives vanish there.

The generic rank of \(\phi\) is at most one since \(Z\) has generic
length \(m>1\). If that rank is one, write \(B\) for the common zero
divisor. Locally on \(C\) the symbol matrix has Smith form
\(\operatorname{diag}(h,0)\) with \((h)=\mathcal I_B\). Thus
\(\operatorname{im}(\operatorname{adj}\phi)=(\ker\phi)(-B)\), and
\[
 \operatorname{tors}(M_Y)\simeq(\ker\phi)|_B,\qquad
 M_Y/\operatorname{tors}(M_Y)\simeq\operatorname{im}\phi\oplus T.
\]
The second isomorphism uses the splitting. If both surfaces are
generically singular along \(C\), then \(\phi=0\) on the integral
curve. In this case \(M_Y\simeq H\oplus T\) is a rank-three vector
bundle, and \(\operatorname{Fitt}_1(\omega_Y)\) cuts out the entire
reduced \(C\) in \(Y\).

Compare the [least degree, whole bundle and prescribed quotient tests](../equations/predecessor_residue_comparison.md#which-embedded-input-is-given)
and [deletion of a marked copy](embedded_deletions.md#recovering-a-top-from-deletions).
For a family the [three spaces of equations](source_specialization_and_linkage.md#three-spaces-of-equations)
separate special generators from their lifts.

## A local multiplicity test at each shared singularity

Choose any local parameter whose restriction to \(C\) is a
uniformizer at a closed point. It is regular on \(Z,Y,T\), so taking
the transverse slice preserves the one-dimensional kernel. The slice
lengths are \(m,m-1\), by finite freeness over the completed parameter
ring. Let \(J'\) be the lower ideal in the resulting two-dimensional
regular local ring and \(N=\ell(R/J')\).

At a point of type two, \(J'\) has three minimal generators by
Hilbert–Burch. Its Hilbert–Samuel multiplicity must satisfy
\(e(J')=N+1\). Indeed a minimal reduction of \(J'\) has two
generators and colength \(e(J')\). It is strictly contained in
\(J'\), so \(e(J')\ge N+1\). The two actual sliced equations form a
parameter ideal contained in \(J'\) of colength \(N+1\), forcing the
opposite inequality by monotonicity of multiplicity. Conversely,
\(e(J')=N+1\) supplies a colength-one local complete-intersection
cover by taking a minimal reduction. This tests individual slices.
It applies at the generic point as well, over \(k(C)\).
[Huneke–Swanson, Proposition 11.2.2](https://www.math.purdue.edu/~iswanso/book/SwansonHuneke.pdf#page=240).

For example \(J'=(u^3,u^2v,v^3)\) has colength seven and multiplicity
nine. The middle monomial is integral over \((u^3,v^3)\), whose
colength is nine. Thus this type-two slice cannot gain just one unit
in a transverse complete intersection. At a type-one point of an
actual predecessor, at least one surface is smooth and the transverse
slice is curvilinear.

## Recovering the degrees and testing the minimum quotient

For an actual last step,
\[
 p_a(Y)=2(m-2)(a+b-4),\qquad ab=4m.
\]
Indeed subtract \(\chi(T)=15-4(a+b)\) from
\(\chi(\mathcal O_Z)=-2m(a+b-4)\). Thus the Hilbert polynomial
determines the unordered degrees even in a flat family of such predecessors.
Moreover every map to a line of degree at most \(\deg T\) kills the
image of \(H\) in (1). Hence the least summand of the torsion-free
quotient of \(M_Y\) is simple and is \(T\). Its projection recovers
\(\mathcal I_Z\) as kernel in \(J\). For a candidate with this minimum,
the kernel \(J'\) always gives a pure extension, since its structure
sheaf is an extension of \(\mathcal O_Y\) by \(T\).

Consider the rank-three bundle case \(M_Y\simeq H\oplus T\), necessary
when both first symbols vanish by (1). Put \(U=\ker q\simeq H\).
Restriction of \(0\to J'\to J\to T\to0\) gives
\[
 R=\operatorname{Tor}_1(J,\mathcal O_C)
 \xrightarrow{\delta_q} E\otimes T\longrightarrow J'/IJ'
 \longrightarrow U\longrightarrow0 .
\]
Restrict a locally free resolution of length one of the perfect
height-two ideal \(J\). Its determinant is trivial since \(J\) is the
unit ideal off codimension two. Thus \(R\) has rank two and
\(\det R=\det M_Y=\det(E\otimes T)\). The determinant of \(\delta_q\)
is constant on \(C\). The minimal number of generators at a point is
two plus the fiber corank, by local splitting over \(U\) and Nakayama.
So one invertible fiber detects the local complete intersection property
everywhere. In a flat family over a smooth curve with the displayed
bundles commuting with base change, write the quotient as \(T\otimes N\)
and \(\det U=\det H\otimes P\), suppressing pullbacks of base lines.
The same determinant descends to a section of \(N\otimes P^{-1}\).
Its zero divisor measures failure when the section is generically nonzero.

For global realization take the images of \(H^0(J(a)),H^0(J(b))\)
in the corresponding twists of \(U\). The test is whether two images
have nonzero wedge in \(H^0(\det U(a+b))=k\). Necessity follows from
(1). Sufficiency requires the invertible local determinant above.
Then the lifts generate \(J'\) along \(C\) by Nakayama. Any common
surface factor would meet \(C\), contradicting local height two.
Bézout exhausts the degree, and purity gives equality of ideals.
Thus a local determinant alone cannot certify homogeneous generation.

In this split bundle situation, once the local determinant is nonzero,
[one nonzero degree-\(a\) generator class](../../results/one_equation_realization.md)
forces a mate by equality of the Cartier intersections on all components.
The [moving moment pairs](../equations/predecessor_residue_comparison.md#what-an-existing-moving-moment-space-supplies)
recover the minimum from the actual algebra and test generic cyclicity.
With a quotient and generically Gorenstein kernel one can also use the
two least-degree tests there, even outside the split bundle situation.
