# Transferring the mixed Jacobian between nested complete intersections

The degree-\((20,24)\) pair with no endpoint involutions has a
direct cancellation on both full endpoint algebras. Its defining
equations transfer the mixed Jacobian from the smaller binomial
complete intersection. This gives its entire framed residue
response without computing spectral roots.

## The determinant transfer for successive powers

Work in characteristic zero. For an ordered pair \(U,W\), write
\(M_{ij}(U,W)=U_iW_j-U_jW_i\), using the ambient derivatives before
restriction. Suppose a proper pair is built from another proper
pair \(f,g\) by
\[
 V=g^r+Kf,\qquad F=f^d+LV,\qquad G=V^s,\qquad
 \Delta=f^{d-1}V^{s-1}g^{r-1},
\]
with positive integers \(d,r,s\). In the homogeneous case all
equations have the indicated compatible degrees. The inclusion
\((F,G)\subseteq(f,g)\) is expressed by the row matrix
\[
 C=\begin{pmatrix} f^{d-1}+LK& Lg^{r-1}\\
                   KV^{s-1}&V^{s-1}g^{r-1}\end{pmatrix},
 \qquad\det C=\Delta.
\]
In the coordinate ring of the actual thick intersection,
\[
              dF\wedge dG=drs\,\Delta\,df\wedge dg .
\]
Indeed the product rule gives \(ds f^{d-1}V^{s-1}df\wedge dV\)
and a multiple of \(V^s\). Substituting \(dV\) gives the displayed
term and a multiple of \(f^dV^{s-1}=(F-LV)V^{s-1}=0\).
This proves the relation for each ambient minor on the full
thickening.

On a finite flat local pencil cut of \(f,g\),
the same inclusion and determinant give
\[
 \operatorname{Res}_{F,G}(\Delta u)=\operatorname{Res}_{f,g}(u).
\]
Use the same local chart volume and ordered rows on both sides.
The residue transformation law and the ambient wedge identity
together transfer the minor response with scalar \(drs\).
The transfer is a map on residue pairings of nested Artin
algebras, independent of any automorphism of either one.
[Cattani–Dickenstein–Sturmfels, transformation and trace formulas](https://arxiv.org/abs/alg-geom/9404011)

## The two actual endpoint algebras

For the [degree-\((20,24)\) control](nilpotent_endpoint_reflections.md#an-actual-pair-that-obstructs-the-lift-at-both-ends),
\((d,r,s)=(5,3,2)\) and \(f=x^4-z^3w,\ g=y^4-zw^3\).
Direct ambient differentiation gives
\[
 M_{03}(f,g)=8(zw)^3,\qquad
 M_{03}(F,G)=240\,\Delta(zw)^3 \pmod{(F,G)} .
\]
In particular the mixed class is zero as an element of each
full special endpoint algebra. This already gives \(M_1=0\)
by the [endpoint residue identity](quadric_pencil_endpoint_residues.md#exact-endpoint-responses-including-repeated-components).

One can also compute the framed response to all orders. On
\(zw=txy\), the \(z=1\) chart restricts the inner pair to
\(x^4-txy,\ y^4-t^3x^3y^3\). Write \(S=(xy)^3\).
Its intrinsic Jacobian is \(16S-12t^3x^6y^2-4ty^4\),
which reduces to \(16(1-t^4)S\). At \(w=1\), the restrictions
are \(x^4-t^3x^3y^3,\ y^4-txy\); the Jacobian reduces to
the same class. Both complete local algebras are finite flat over
\(k[[t]]\), since the two rows and \(t\) are a system of
parameters. Their special fiber \(k[x,y]/(x^4,y^4)\) gives rank \(16\).
The Jacobian residue is the rank, so the residue of \(S\)
is \(1/(1-t^4)\) in each ordinary chart orientation.
Consequently the globally oriented actual responses are
\[
       R_0(t)=\frac{240t^3}{1-t^4},\qquad
       R_\infty(t)=-\frac{240t^3}{1-t^4}.
\]
In particular each response separately vanishes through order
two. The formula also gives the normalized spectral function
\(h(t)=(1-t^4)^{30}\) by integrating
\(-h'/h=R_0/2\) with \(h(0)=1\).

## What general nesting retains

There is a transfer for two nested proper homogeneous curve
complete intersections \(I=(F,G)\subseteq J=(f,g)\) with the
same reduced support. Suppose both entire cycles are translated
quartics, and choose a homogeneous row matrix \(C\) with
\((F,G)^{\mathsf T}=C(f,g)^{\mathsf T}\). Put
\(\Delta=\det C\).

Use the generic fiber of the common finite flat projection
\([z:w]\). Let \(A\to D\) be the quotient of its two Artinian
algebras. If the ratio of the two generic block lengths is the
same scalar \(N\) on every branch, then
\(\operatorname{Tr}_A(u)=N\operatorname{Tr}_D(\bar u)\).
The relative residue–Jacobian trace identities and the same
determinant transformation give
\[
 \lambda_A\big((M_{12}(F,G)-N\Delta M_{12}(f,g))u\big)=0
 \qquad (u\in A).
\]
Perfection of the residue pairing gives the equality of the
two marked classes in \(A\). The other ambient minors follow
from the [generic mixed-minor coefficients](quadric_pencil_endpoint_residues.md#exact-endpoint-responses-including-repeated-components):
for both pairs, they multiply the relative Jacobian by the
same function of the reduced branch. The adjugate identity
shows that multiplication by \(\Delta\) factors through \(D\).
The same comparison
holds for all six minors. The full curve is torsion-free over
the longitudinal projection base. Thus the generic identities
extend on both charts before taking any endpoint cuts.

For varying ratios, the dual of the quotient \(A\to D\) is
still the determinant inclusion in the chosen residue frames.
It gives the annihilator of the kernel of the quotient. The
trace comparison on a generic branch now uses its own ratio
of lengths. The ambient minors annihilate the nilradical by
the generic mixed-minor identities and torsion-freeness over
the longitudinal base. Each therefore has a unique preimage
under the determinant inclusion, whose generic value is the
inner minor multiplied by the corresponding branch ratio.
This gives a regular reweighted numerator in the inner
algebra even when the ratios themselves do not glue.
A single scalar for the relative Jacobian exists
exactly when those ratios are constant, by testing the
generic block idempotents. After restriction to a full local pencil
cut, the intrinsic Jacobian of that cut always transfers with
the ratio of the local ranks, since its multiplication trace
is the rank times evaluation at the single endpoint. The
ambient minor \(M_{03}\) needs its own comparison. More generally
a transferred mixed numerator must have independently controlled residue.
The existence of a determinant inclusion alone supplies no
such condition. [Finite flat duality](https://stacks.math.columbia.edu/tag/0BVI)
The algebraic relative Jacobian trace and determinant
transformation are also given by
[Nayak–Sastry, Theorem 9.1.8 and §10.1](https://arxiv.org/abs/1903.01783).

Independent review checked the wedge identity, determinant
transfer, both local residue signs, and the scope of the
extension to equal-ratio nested pairs.
