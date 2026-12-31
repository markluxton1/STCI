---
id: STCI-R-0208
type: result
title: One homogeneous generator can force both equations
scope: "#scope"
statement: "#statement"
proofs:
  - name: the equation bundle and equality on each surface component
    at: "#proof"
    using: [STCI-R-0151, STCI-R-0020, STCI-R-0209]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---

# One homogeneous generator can force both equations

A thickened curve can have two local equations everywhere and still
lack two global homogeneous generators. In the splitting expected of
a complete intersection, one equation of the smaller degree suffices,
provided it represents a genuine local generator. Its zero surface
can be reducible or nonreduced. This gives a way to ask the unrestricted
question using just **one lifting map**.

## Scope

Work over an algebraically closed field of characteristic zero with the
fixed smooth quartic \(C=[s^4:s^3t:st^3:t^4]\subset\mathbf P^3\).
Let \(5\le a\le b\), \(m=ab/4\) integral, and put
\[
 H=\mathcal O_C(-a)\oplus\mathcal O_C(-b),\qquad
 T=\omega_C(4-a-b).
\]
Twists are ambient. For a pure curve \(V\) supported on \(C\), write
\(M_V=\mathcal I_V/(\mathcal I_C\mathcal I_V)\). Its fiber at a point
is the vector space of local equations modulo the maximal ideal times
the equation ideal. Consider either input.

1. A pure curve \(Z\) of cycle \(m[C]\) with \(M_Z\simeq H\).
2. A pure predecessor \(Y\) of cycle \((m-1)[C]\) with
   \(M_Y\simeq H\oplus T\) as a **bundle**, including at special
   points. Let \(q:\mathcal I_Y\twoheadrightarrow T\) be the unique
   quotient to that line up to scalar, since there is no nonzero
   map from the other summands to it. Require that the
   enlargement \(Z\) defined by \(\mathcal I_Z=\ker q\) be
   generically Gorenstein.

The second input is a way to obtain the first from the
[predecessor determinant](../arguments/normal-geometry/penultimate_equation_bundle.md#recovering-the-degrees-and-testing-the-minimum-quotient).

## Statement

For the supplied \(V=Z\) or \(Y\) take the natural map
\[
     \lambda_a:H^0(\mathbf P^3,\mathcal I_V(a))
                     \longrightarrow H^0(C,M_V(a)).
\]
Then the following are equivalent.

* The image of \(\lambda_a\) is nonzero.
* \(Z\) is a homogeneous complete intersection of type \((a,b)\).
* \(\lambda_a\) is onto.

It suffices that a single form through \(V\) have nonzero class at
the **generic point** in \(M_V(a)\). Ordinary containment alone would
allow its class to vanish. In particular when \(a=b=l\) the image
has dimension **zero or two**. The same dichotomy holds for the
kernel of the boundary
\[
 \partial_l:H^0(C,M_V(l))
         \longrightarrow H^1(\mathbf P^3,\mathcal I_C\mathcal I_V(l)).
                                                                    \tag{1}
\]
A rank-one image of this boundary is impossible.

The unrestricted set-theoretic question is equivalent to the existence
of an equal-degree input with \(\ker\partial_l\ne0\), using either
description. The input is itself part of the problem.

## Proof

For a predecessor, the exact sequence defining \(Z\) makes it pure
of cycle \(m[C]\). At the generic point the two-dimensional regular
ambient local ring modulo \(\mathcal I_Z\) is Artin Gorenstein, so
its ideal has two generators by Hilbert–Burch. In the restriction
sequence
\[
 \operatorname{Tor}_1(\mathcal I_Y,\mathcal O_C)
 \longrightarrow (\mathcal I_C/\mathcal I_C^2)\otimes T
 \longrightarrow M_Z\longrightarrow H\longrightarrow0
\]
the first arrow is between rank-two bundles of identical determinant.
Indeed restriction of a length-one locally free resolution of
\(\mathcal I_Y\) gives determinant \(\det M_Y\) for the Tor term,
and for \(E=\mathcal I_C/\mathcal I_C^2\) we have
\(\det(E\otimes T)=\det E\otimes T^2=\det H\otimes T=\det M_Y\).
It is onto generically by the generator count. Its determinant is a
nonzero constant, so \(M_Z\simeq H\) everywhere. This is the local
part of [R-0151](penultimate_coordinate_sections.md#statement).
Also \(H^0(T(a))=0\), so every degree-\(a\) form through \(Y\)
is through \(Z\), with the same generator class under \(H\subset M_Y\).

For either input \(Z\) is locally a complete intersection. Indeed
its ideal has two generators at every point by Nakayama, and height
two. Suppose \(F\) has nonzero image in
\(H^0(H(a))=H^0(\mathcal O_C\oplus\mathcal O_C(a-b))\).
Then this image is nowhere zero. Hence \(F\) is part of a regular
pair of local generators all along \(C\). On the hypersurface
\(X=V(F)\), the curve \(Z\) is an effective Cartier divisor \(D\).
Restrict the ideal sequence modulo \(\mathcal I_C\) to get
\[
 \mathcal O_C(-a)\xrightarrow{F}H
          \longrightarrow\mathcal O_X(-D)|_C\longrightarrow0 .
\]
Thus \(\mathcal O_X(D)|_C\simeq\mathcal O_C(b)\).

### Equality on every component

Let \(X_j\) be the reduced integral surface components of \(X\),
of degrees \(a_j\) and multiplicities \(t_j\). Each meets \(C\)
by ampleness. Each must contain \(C\), since the restriction of \(D\)
to \(X_j\) is an effective Cartier divisor whose support is \(X_j\cap C\).
Write \(D_j=D|_{X_j}\) with cycle \(m_j[C]\), and \(H_j\) for
the hyperplane class on \(X_j\). Then
\[
 H_j^2=a_j,\qquad H_jD_j=4m_j,\qquad
 D_j^2=m_j\deg(\mathcal O_X(D)|_C)=4bm_j .
\]
Hodge index on a resolution gives \(4m_j\ge a_j b\).
By [intersection with a Cartier divisor](https://stacks.math.columbia.edu/tag/02T9)
applied to the fundamental cycle of \(X\),
\[
                \sum_j t_j4m_j=ab=\sum_j t_j a_j b .
\]
There is equality on **each** component. Thus \(D_j\equiv bH_j\)
by pulling to a resolution and using the projection formula on curves
dominating each curve downstairs. Every integral curve of \(X\) lies
on some \(X_j\), so \(\mathcal O_X(D)(-b)\) is
[numerically trivial](https://chngr.github.io/assets/theorem-of-the-base.pdf).
By [Cotner–Zavyalov, Theorem 1.1.8(iii)](https://www.cambridge.org/core/journals/compositio-mathematica/article/lefschetz-theorems-in-flat-cohomology-and-applications/8556201EDB51D7F2F76F5950A800CD64),
the numerically trivial Picard scheme of this projective hypersurface
is trivial. This holds for the whole scheme. Consequently \(D\)
is the divisor of a section of \(\mathcal O_X(b)\), which lifts to
a degree-\(b\) equation on projective space. The two equations cut
out exactly \(Z\).

Conversely in a complete intersection the degree-\(a\) generator,
or both generators when \(a=b\), supplies the whole target. The
boundary assertion is the long exact sequence defining \(M_V\).
Finally, given any sole-support pair, take powers to a common
degree \(l\) divisible by twice each original degree. This preserves
support and kills both first normal symbols. The complete intersection
has \(M_Z=\mathcal O_C(-l)^2\), and its predecessor has
\(M_Y=\mathcal O_C(-l)^2\oplus T\) by the
[adjugate sequence](../arguments/normal-geometry/penultimate_equation_bundle.md#the-adjugate-sequence-for-an-actual-last-step).
This proves coverage for existence, allowing the scheme to change.

## How far an earlier equation must fall

Write \(r\) for the generic order of \(\mathcal I_Z\) in
\(\mathcal I_C\). If the actual least surface degree \(l\) of \(Z\)
is smaller than \(a\), then
\[
                      (a-l)(b-l)\ \ge\ 4r^2 .                    \tag{2}
\]
Thus in equal degrees, as soon as a degree-\(a\) equation exists,
either it gives a complete intersection as a member of the defining
pencil, or there is already an equation of degree at most \(a-2r\).
Here ordinary containment is enough for the alternative. The
predecessor has exactly the same equations through degree \(b\).

To see this, let \(F\) be a least form. Purity of the ordinary
thickening defined by \(\mathcal I_C^r\) gives
\(\mathcal I_Z\subseteq\mathcal I_C^r\) everywhere. For \(0\le k<r\),
\[
 \mathcal I_C^k\mathcal I_Z/\mathcal I_C^{k+1}\mathcal I_Z
       \simeq \operatorname{Sym}^k(N_C^*)\otimes M_Z .
\]
Indeed the local Koszul relation between the two generators has
coefficients in \(\mathcal I_C^r\). These bundles have no sections
in twist \(l<a\) by the [conormal splitting](quartic_conormal_characteristic_jump.md).
Hence \(F\in\mathcal I_C^r\mathcal I_Z\).

At the generic point use the ambient regular local ring \(P\) with
maximal ideal \(\mathfrak n\). Write
\(F=Af+Bg\) with \(f,g\) generating \(\mathcal I_Z\), and
\(A,B\in\mathfrak n^r\). Choose \(g\) regular modulo \(F\), by
avoiding the finitely many minimal primes. In \(R=P/(F)\) put
\(I=(f,g)R\). The dual quotient \(I^\vee/R\) is generated by
\(h_0=A/g\), since \((F,g):_P f=(Af,g):_P f=(A,g)\).
The multiplier \(h\) of [R-0209](least_surface_socle_bound.md#the-length-available-for-all-these-poles)
has nonzero image in the top of this cyclic module. Thus
\(h=u h_0+v\) with \(u\) a unit, \(v\in R\), and \(R:h=I\)
by duality. In particular
\[
 R:(1/h)=hI=(uA+vg,-uB+vf).
\]
The two generators lift to elements of \(\mathfrak n^r\) generating
an ideal containing \(F\), since the first times \(f\) minus the
second times \(g\) is \(uF\). Their colength in \(P\) is at least
\(r^2\). Indeed modulo \(\mathfrak n^{2r}\) their images together
span length at most \(2\operatorname{length}(P/\mathfrak n^r)\).
Subtract this from \(\operatorname{length}(P/\mathfrak n^{2r})\).

By local complete-intersection adjunction the socle has degree
\(14-4(a+b)\), since \(M_Z=H\). In the
[identity for the gap](least_surface_socle_bound.md#separating-the-sources-of-strictness)
the left side is therefore \((a-l)(b-l)/4\). The reciprocal
colength just bounded is one of its nonnegative terms. This proves
(2). The equal-degree alternative follows from the
[least-degree criterion](least_surface_socle_bound.md#a-gap-in-the-possible-least-degrees).

## Limitations

In equal degrees a basis of the trivial rank-two bundle \(M_Z(l)\)
gives two families of local generator classes. To compute (1), lift
them to local degree-\(l\) equations and take the differences on
overlaps. The differences belong to \(\mathcal I_C\mathcal I_Z(l)\).
Any nonzero **constant** linear combination whose differences can be
removed gives both global equations by the theorem. All classes can
be tested inside the ambient ideal before transverse truncation.
A large space of equations mapping to zero, or local coefficients
chosen separately at each point, would miss the question.

[The socle comparison](socle_and_branch_variation.md) gives a different
route if the first equation defines an integral surface. It requires a
generator only at the generic point and allows other splittings.

## Review

Independent reconstruction checked the rank and determinant in the
restriction sequence, the class of the first generator, the Cartier
intersection and equality component by component with multiplicities,
the nonreduced Picard input and the powering step. The earlier-degree
estimate was checked separately through the Koszul filtration and
reciprocal colength in the actual local ring. The image
dichotomy is for individual embedded curves. No codimension in
a parameter space follows from it alone.

The exact rank dichotomy is for the specified bundle and, for a predecessor, the generically Gorenstein enlargement. It is not a rank test on an arbitrary polynomial subspace or a claim that the required input exists. Compare [R0209](least_surface_socle_bound.md), the [actual family converse](moving_predecessor_and_attachment.md#starting-with-a-family-of-primary-parts), and the [comparison of embedded inputs](../arguments/equations/predecessor_residue_comparison.md#which-embedded-input-is-given).
