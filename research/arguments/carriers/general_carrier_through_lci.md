# Cartier divisors on general carriers through an actual intersection

A complete-intersection thickening and the ordinary power of the ideal of
its reduced curve impose different conditions on a containing surface.
Keeping the actual thickening while changing the carrier preserves a Cartier
divisor on a general new carrier. Keeping an ambient mate requires its class
to remain an integral multiple of the hyperplane class, a separate condition.

## A general high-degree containing surface makes the curve Cartier

Let \(Z\subset\mathbf P^3\) be a projective locally complete-intersection
curve of codimension two over an algebraically closed field. For all
sufficiently large \(d\), \(Z\) is an effective Cartier divisor on a general
degree-\(d\) surface containing it.

Choose \(d\) so that \(\mathcal I_Z(d)\) is globally generated. At each point
of \(Z_{\mathrm{red}}\), its fiber is the two-dimensional fiber of the
conormal bundle of \(Z\), twisted by \(d\). The space of sections \(K\) whose
conormal value vanishes at that point has codimension two. The incidence of
such sections and points is closed and has dimension at most
\(h^0(\mathcal I_Z(d))-1\), since the support is a curve. Projection from
the projective support is proper, so a nonempty open set of sections has
nonzero conormal value at every point.

Locally write \(I_Z=(f,g)\) as a regular sequence. At each point on the
support, at least one coefficient of \(K=Af+Bg\) is a unit. Replacing the
corresponding generator by \(K\) makes \((K,g')\) a regular generating pair.
Thus \(Z\) is cut by the single nonzerodivisor \(g'\) on \(V(K)\) locally.
The argument uses the local generators of the scheme ideal, including when
the entire support lies in the singular locus of the containing surface.

For a global complete intersection this proves the assertion as printed
in Conjecture 5.9 of [Brevik–Nollet, *Noether–Lefschetz theory and surfaces
containing a multiple curve*](https://doi.org/10.1017/nmj.2026.10139), in
their setting over \(\mathbb C\). The incidence gives a Zariski-open condition.

## What happens to the polarization of an equation pair

Now fix an actual \(Z=V(F_a,G_b)\), with \(a\le b\). For \(d>b\) write a general
containing form as \(K=AF+BG\), with coefficient degrees \(d-a\) and \(d-b\).
Such expressions exhaust the space of forms in the CI ideal. For general
coefficients, \(W=V(A,B)\) is a proper positive-degree complete intersection
disjoint from \(Z\): having a common zero on the fixed curve is again two
conditions over a one-dimensional support. The surjective linear coefficient
map takes the nonempty open set of such pairs to a nonempty open set of
forms \(K\). On \(V(K)\) both \(Z\) and \(W\) are effective Cartier. Along
\(Z\) at least one coefficient is a unit. Along \(W\), at least one of
\(F,G\) is a unit, giving the same local argument for \(W\).

On \(V(K)\), the equality \(F/B=-G/A\) gives a rational section of
\(\mathcal O_{V(K)}(a+b-d)\). Near \(Z\) one of the two expressions uses a
unit denominator and cuts out \(Z\). Near \(W\) its reciprocal cuts out
\(W\). Elsewhere the section is a unit locally. Thus the class relation
carried by the new equations is
\[
 [Z]-[W]=(a+b-d)H.
\]
In particular at \(d=a+b\), the two disjoint divisors belong to the same
base-point-free pencil on the containing surface. For a nonempty
translated \(Z\), the disjoint \(W\) cannot have a translated cycle of its
own, since all the translates share the marked endpoints.

In any numerical relation
among \([Z]\) and \(H\), evaluating on a curve of \(W\) forces the coefficient
of \(H\) to vanish, since \(W\) is disjoint from \(Z\) and has positive
hyperplane degree. Intersecting with a hyperplane section then forces the
coefficient of \([Z]\) to vanish, since its degree is \(ab>0\). Thus the
classes are independent even numerically. Adjunction also measures the
change on \(Z\) itself. Whenever \(Z\) is Cartier on a degree-\(d\) carrier,
comparing the two expressions for its dualizing sheaf gives
\[
 \mathcal O_{V(K)}(Z)|_Z\simeq\mathcal O_Z(a+b-d),\qquad
 Z^2=ab(a+b-d).
\]
At \(d=b\), the actual replacement \(G+AF\) has the degree-\(a\) mate \(F\),
and \(Z\sim aH\). At large \(d\), the Cartier divisor can even have negative
self-intersection.

For comparison, Brevik–Nollet's Theorem 1.1 gives Picard rank one for very
general high-degree surfaces containing an ordinary neighborhood
\(V(\mathcal I_C^m)\) of a smooth connected curve, with its stated hypotheses.
If a hypothetical thick actual CI \(Z\) contains that neighborhood, the
general carriers through \(Z\) lie in the Picard-exceptional locus of the
larger linear system. This explains geometrically why a high-degree
replacement through the same actual scheme cannot import the rank-one
theorem. An argument using a family of carriers to transfer the original
mate would have to preserve the equality \([Z]=bH\) in the relevant degree,
or recover a polarized divisor by an additional construction.

## Review scope

Independent correctness review reconstructed the incidence, regular
generator changes, disjoint coefficient divisor, rational class comparison
and adjunction. Literature review checked the wording and the surrounding
scope of Brevik–Nollet's Conjecture 5.9 separately from their ordinary-power
theorem. Neither review uses Cartierness as a smoothness condition.
