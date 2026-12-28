---
id: STCI-R-0148
type: result
title: A sole-support complete intersection cannot lie in a single smooth surface
scope: "#scope"
statement: "#statement"
proofs:
  - name: adjunction and the automorphisms of the surface neighborhood
    at: "#the-four-coordinate-linear-series"
    using: [STCI-R-0001]
    review:
      state: accepted
      basis: reconstructed
      at: "#algebraic-review"
  - name: the intrinsic hyperplane series and the absence of a grading action
    at: "#the-four-coordinate-linear-series"
    using: [STCI-R-0001, STCI-R-0040]
    review:
      state: accepted
      basis: reconstructed
      at: "#algebraic-review"
  - name: the two equation twists obstruct the next locally Gorenstein thickening
    at: "research/arguments/normal-geometry/complete_intersection_next_layer.md#the-conormal-of-a-primitive-complete-intersection"
    using: [STCI-R-0001]
    review:
      state: accepted
      basis: reconstructed
      at: "#the-next-layer"
  - name: the embedded smooth formal surface obstruction
    at: "#a-smooth-formal-surface-in-the-ambient-completion"
    using: [STCI-R-0001]
    review:
      state: accepted
      basis: reconstructed
      at: "#formal-review"
---
# A sole-support complete intersection cannot lie in a single smooth surface

## Scope

Let \(k\) be algebraically closed of characteristic zero. Fix
\(C=[s^4:s^3t:st^3:t^4]\subset P=\mathbf P^3\). Suppose that a proper
degree-\((a,b)\) complete intersection \(X\subset P\) has reduced scheme
\(C\). Write \(m=ab/4\) for its generic length and \(L=\mathcal O_X(1)\).
The [quartic-carrier exclusion and factor reduction](quartic_carrier_exclusion.md)
give \(a,b\ge5\).

## Statement

Every automorphism of \(X\) preserves its hyperplane bundle and induces
an automorphism of \(C\) preserving the four-coordinate linear series.
The abstract automorphism group is finite and acts faithfully on \(C\).
In particular, \(X\)
cannot be abstractly isomorphic to the scheme formed by its associated
graded nilpotent layers. The abstract scheme \(X\) admits no closed
immersion in any smooth separated algebraic surface of finite type.
In the given embedding there is no smooth closed formal surface
in \(\widehat P_C\), with scheme of definition \(C\), containing all of
\(X\). Already a pure locally Gorenstein subscheme of \(P\) supported on
\(C\) and of generic length \(m+1\) cannot contain \(X\).

## The four-coordinate linear series

Put \(n=a+b-4>0\). The kernel of
\(\operatorname{Pic}(X)\to\operatorname{Pic}(C)\) is a vector group.
Indeed, for the nilradical \(J\) the finite logarithm identifies
\(1+J\) with \(J\) additively, and constants on \(C\) lift.
Since \(\operatorname{Pic}(C)=\mathbf Z\), the Picard group of \(X\)
has no torsion. Complete-intersection adjunction gives \(\omega_X=L^n\).
Thus the intrinsic dualizing bundle determines
its \(n\)-th root \(L\) uniquely. Every automorphism of \(X\) preserves
\(L\) up to isomorphism.

By the Koszul resolution, \(H^0(X,\mathcal O_X)=k\) and the four ambient
linear forms give all of \(H^0(X,L)\). Their restriction to \(C\) has image
\(W=\langle s^4,s^3t,st^3,t^4\rangle\). It follows that the induced
automorphisms of \(C\) preserve this linear series. Its Wronskian on
\(s\ne0\) is \(72(t/s)^2\) in the usual affine frame. By reversal the
ramification divisor is \(2p_0+2p_\infty\). Its two points cannot both
be fixed by a nontrivial additive subgroup of \(\operatorname{PGL}_2\).
Equivalently, in a coordinate where
the group translates, any basepoint-free subseries of binary quartics
contains a polynomial of degree four. If invariant, it also contains its
four successive derivatives, forcing dimension five.
[Fixed quartic ramification](../arguments/curve/quartic_projection_and_special_geometry.md#2-why-the-projection-embeds-the-curve-and-selects-two-points).

In particular, the embedding is recovered up to projectivity from the
abstract scheme among complete intersections on this quartic. Its generic
length determines \(ab=4m\), and \(\deg(\omega_X|_C)\) determines
\(a+b\). The unordered degrees therefore specify the root \(L\), whose complete
series gives the original closed immersion.

A projectivity fixing every point of a spanning irreducible curve is the
identity, since the fixed locus of a nonscalar matrix is a union of proper
linear eigenspaces. Thus restriction \(\operatorname{Aut}(X)\to
\operatorname{Aut}(C)\) is injective. On
\(\operatorname{Spec}_C(\operatorname{gr}_J\mathcal O_X)\), scalar
multiplication by weight \(i\) in grade \(i\) fixes the reduction
pointwise and acts nontrivially on \(J/J^2\), since \(m>1\). This excludes an abstract
isomorphism of that scheme with \(X\), even with no chosen retraction.
The abstract automorphism group is in fact finite. It identifies with
the closed stabilizer of the embedded ideal inside the
[projective stabilizer of the quartic](../arguments/curve/quartic_projection_and_special_geometry.md#4-full-projective-automorphism-group).
The latter has identity component the torus of weights \((0,1,3,4)\).
[R-0040](invariant_supported_ci_exclusion.md) rules out invariance of
the actual ideal under this torus.

There is a section test on the successive neighborhoods inside \(X\).
For \(X_j=V_X(J^j)\), the images of
\(H^0(X_j,L|_{X_j})\to H^0(C,\mathcal O_C(4))\) decrease from
dimension five to four and contain \(W\) throughout. Thus precisely
one transition loses the missing section \(s^2t^2\) on the reduction.
If \(X\) is primitive, write \(J/J^2=\mathcal O_C(-e)\). The
obstruction to lifting from \(X_j\) to \(X_{j+1}\) lies in
\(H^1(C,\mathcal O_C(4-je))\), because the new layer is
\(J^j/J^{j+1}=\mathcal O_C(-je)\). The missing section can therefore
disappear only at an order with \(je\ge6\). Its exact order of loss
depends on the extension maps.

## The projective surface

Suppose \(X\hookrightarrow S\) with \(S\) smooth and projective, and
take the component containing \(C\). The Cohen–Macaulay curve \(X\)
is an effective Cartier divisor on this regular surface. Locally this
follows from projective dimension one for its quotient and principality
of its ideal. Its sole prime divisor and generic length identify it with
\(mC\). Put \(e=C^2\) on \(S\), and \(n=a+b-4\). The two adjunction
formulas restricted to the reduced curve give
\[
 \omega_X=L^n,\qquad
 4n=-2+(m-1)e,\qquad
 e=\frac{16a+16b-56}{ab-4}.
\]
For \(a,b\ge5\) the last expression is positive and strictly decreases
in each variable. Its maximum over that region is \(104/21<5\).
Also \((m-1)e\equiv2\pmod4\). Thus \(e=1,2\) or \(3\).

**The neighborhood of the rational curve.** The Albanese morphism of
\(S\) contracts \(C\). If it were nonconstant, the pullback of an ample
divisor would be nef, numerically nonzero, and perpendicular to \(C\).
The Hodge index theorem contradicts \(C^2>0\). Hence
\(H^1(\mathcal O_S)=0\) in characteristic zero. The divisor sequence for
\(C\) shows that \(|C|\) has \(e+2\) sections, has no base points and
induces the complete \(|\mathcal O_{\mathbf P^1}(e)|\) on \(C\).
Its morphism has a surface as image since \(C^2>0\). The degree of the
map times the degree of that nondegenerate image is \(e\). A surface in
\(\mathbf P^{e+1}\) spanning the space has degree at least \(e\), so the
map is birational onto a normal surface of minimal degree. The hyperplane
given by the section defining \(C\) pulls back exactly to \(C\).
The map is consequently quasi-finite over the image of \(C\), and is
an isomorphism on a neighborhood of it by properness and normality.
This contraction is also used in the study of rational ribbons.
[Del Pezzo–Bertini classification, Theorem 0.1](https://eisenbud.github.io/papers/pdfs/2006-002.pdf#page=2) ·
[Bayer–Eisenbud, proof of Theorem 7.1](https://www.math.columbia.edu/~bayer/papers/Ribbons_BE95.pdf).

Each resulting surface and marked hyperplane section admits an additive
group acting nontrivially on the section. For the plane it is the action
on a line. On a smooth quadric the section identifies with the diagonal,
with its simultaneous \(\operatorname{PGL}_2\) action. On a quadric or
cubic cone the smooth hyperplane section misses the vertex. Take that
section as the base of the cone and extend the binary-form action on
the rational normal curve, fixing the vertex coordinate. The remaining
degree-three surface is the smooth cubic scroll, the plane blown up at
one point, embedded by the conics through that point. Its smooth
hyperplane section comes from a smooth conic through the center.
The stabilizer of a point on a smooth conic contains translations on
the conic, which act on the plane and lift to the blowup. In every case
the action induces automorphisms of the entire Cartier multiple \(mC\).

This contradicts preservation of the four-coordinate linear series proved above.

Any smooth separated finite-type surface can be compactified and resolved
away from its smooth open part in characteristic zero. The resulting
proper regular surface is projective. A copy of the proper scheme \(X\)
in that open part would be closed in the smooth projective surface.
[Nagata compactification](https://stacks.math.columbia.edu/tag/0F41) ·
[Projectivity of regular proper surfaces](https://stacks.math.columbia.edu/tag/0C5P).

## The next layer

For the preceding step \(m-1\to m\), all four sections lift on an
actual endpoint, even when both surfaces are singular at the same
point. [The penultimate curve](penultimate_coordinate_sections.md).

There is a finite obstruction in the given embedding. If \(X\) is
locally primitive, its nilpotent conormal is
\(J/J^2=\mathcal O_C(-e)\), in degree-on-the-line notation, with
\((m-1)e=4n+2\). Set \(a\le b\). Inside the restricted equation bundle
\(\mathcal O_C(-4a)\oplus\mathcal O_C(-4b)\) the pure \(m\)-th
power of that conormal is the line \(\mathcal O_C(-me)\).
A further pure, generically curvilinear layer requires a quotient line
\(M\) of the equation bundle. The map \(\mathcal O_C(-me)\to M\)
has a zero divisor of degree at least \(4a+e-14>0\). Its zeros are
precisely the points where the enlarged structure fails to be locally
Gorenstein. The bound is sharp on the same hypothetical pair, using
the ideal \((F_a,G_b\mathcal I_C)\).
For a one-step enlargement with both schemes locally Gorenstein,
reduction by a curve parameter shows that both must be primitive
everywhere. Thus the bound rules out such an enlargement for every
hypothetical pair. A single smooth formal surface containing \(X\)
would supply the forbidden next Cartier multiple.
On any abstract primitive one-step extension of a primitive \(X\), a
lift of \(L\) has at most three global sections. Four sections would
embed that extension in the same \(P\).
[Full proof and local equations](../arguments/normal-geometry/complete_intersection_next_layer.md).

Independent reconstruction checked the restricted conormal sequence,
the sharp quotient and its local zero divisor, and the Artin socle
argument for arbitrary locally Gorenstein enlargements. The failure
occurs after the full proposed intersection has been specified. The
abstract extension calculation uses the square-zero kernel and the
cotangent spaces of the two consecutive primitive curves.

## A smooth formal surface in the ambient completion

Suppose \(\mathfrak S\subset\widehat P_C\) is a smooth closed formal
surface with scheme of definition \(C\), containing \(X\).
The same local Cartier argument gives \(X=mC\) on \(\mathfrak S\).
Write \(N=N_{C/\mathfrak S}\). With \(J\) the ideal of \(C\) in \(X\),
its annihilator in \(\mathcal O_X\) is \(J^{m-1}=N^{1-m}\).
Finite duality for \(C\hookrightarrow X\) gives
\(\omega_C=\omega_X|_C\otimes N^{1-m}\). This proves
\((m-1)\deg N=4n+2\) before any algebraization. In particular \(N\) is
ample.

Bost's geometric Theorem 3.5 applies to the embedded smooth formal
surface and its smooth connected projective curve of definition.
It gives an integral algebraic surface in \(P\) of which \(\mathfrak S\)
is a formal branch along \(C\).
[Bost, Theorem 3.5 and the normalization discussion preceding it](https://www.numdam.org/article/PMIHES_2001__93__161_0.pdf#page=27).
Normalization separates the specified regular branch. At a closed point the
surjection from the completed surface ring to the completed smooth branch
has minimal prime kernel by equality of dimensions. It contracts to zero
in the algebraic local domain by flatness. Integral elements of the
surface normalization thus map into the normal branch. The maps agree
on overlaps by uniqueness. At a closed point, excellence identifies the
selected completed normalization factor with the normalization of the
corresponding completed branch, which is regular here. Thus the induced
map of the finite-order thickening \(X\) to the normalization lands in the regular
locus. It is a closed immersion because its composite to the original
surface is one and the normalization is separated. Resolving outside that
locus supplies a smooth projective surface containing \(X\), already
excluded. [Local branch argument](../arguments/spectral/finite_root_families_and_smooth_obstructions.md#4-algebraize-the-branch-and-preserve-it-under-normalization) ·
[Stacks Project, branches of the completion](https://stacks.math.columbia.edu/tag/0C2E).

## Algebraic review

Fresh reconstruction checked the Cartier and degree arguments, the
Albanese contraction, the complete linear system near the marked curve,
all minimal-degree surface cases, and preservation of the incomplete
linear series by the intrinsic adjunction root. The Wronskian and the
translation argument give independent checks of the last step. The
faithful stabilizer and its finiteness use the complete series and
the invariant-ideal exclusion. The
[direct nine-section obstruction for a diagonal multiple](../arguments/normal-geometry/diagonal_and_transverse_contact.md#a-whole-diagonal-multiple-as-a-proposed-intersection)
also treats that particular abstract model.

## Formal review

Fresh reconstruction checked the socle computation, the hypotheses and
branch conclusion of Bost's geometric theorem, and the closed immersion
of the multiple curve after normalization. A single global smooth
formal surface in the actual ambient completion is a hypothesis of this
route. Local primitive charts and candidate finite-order lifts alone
give no such surface.

## Limitations

Primitivity requires a smooth surface locally at each point of \(C\).
For the fixed embedding in characteristic zero the
[polar proof](shared_singularity.md) now excludes such charts covering
the whole curve in any sole-support pair. Abstract primitive multiple curves
can extend by one as abstract curves. For a primitive complete
intersection the section bound above describes the cost of doing so
for its given polarization. [Ellia, definition and Corollary 16](https://arxiv.org/abs/1409.3801) ·
[Drézet, Proposition 5.1.1(4)](https://webusers.imj-prg.fr/~jean-marc.drezet/papers/param.pdf).
