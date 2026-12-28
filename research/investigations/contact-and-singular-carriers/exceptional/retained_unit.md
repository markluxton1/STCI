# Negative cycles retained away from the smaller multiplier

Provisional proof, 24 December 2026. This supplements the
[meromorphic splitting](meromorphic-splitting.md)
and [collar signature](collar-signature.md)
proofs. Its local estimate and its use in the global comparison are
separated below. The estimate uses only a published Durfee-type
inequality for isolated hypersurface surfaces.

## 1. Setting and conclusion

Work over an algebraically closed field of characteristic zero.
Assume an actual proper pair of homogeneous equations \(F,G\) with
degrees \(a\le b\) and sole support the fixed smooth rational quartic
\(C\). Both orders are at least two. Suppose the whole scheme cut
on the exceptional divisor \(E\) by the two individual strict
transforms \(F',G'\) on \(U=\operatorname{Bl}_C\mathbf P^3\) is
integral. Use the notation of
[strict adjunction, §1](strict_adjunction.md#1-scope-and-notation),
including the inputs R-0077 and R-0153 there. Thus on the exceptional
product the strict equations have restrictions \(PD,QD\) for the
integral cut \(D\in|(d,e)|\) and coprime binary multipliers \(P,Q\).
Both orders equal \(e\ge2\), \(a,b\ge3e\),
\[
 n=\frac{ab}{4e}-e\ge3,\qquad
 c=\deg P=4a-7e-d,\qquad
 k=b-a,\qquad K=a^2-\frac72ae+4e^2,\qquad enc=bK.
\]
Use the available negative rank
\[
 R=\frac23(a^3-12ae^2+14e^3)-2a^2+4ae+e^2+
                  \frac{19a-31e}3-2,
 \qquad J=aK-ec-R
\]
from the [strict rank argument](strict_rank.md).
The meromorphic comparison already forces \(k>0\), so assume it here.
For topology, descend the finite algebraic data to a finitely
generated field of characteristic zero and embed in \(\mathbf C\).

Let \(Z\) run over the irreducible singular curves of \(F=0\)
other than \(C\), with strict transforms \(Z'\). On a general
transverse section write \(\mu_Z\) for the plane Milnor number
and \(r_Z\) for the geometric branch count. Put
\[
 M=\sum_Z\mu_Z\deg Z,\qquad M_*=(a-1)(a-2)-4e(e-1),
 \qquad M_E=\sum_Z\mu_Z EZ' .
\]
For \(p\in D\) write \(l_{Z,p}\) for the sum of vanishing orders of
\(G'|_{Z'}\) over \(p\) on the normalization of \(Z'\), and
\(t_{Z,p}\) for the analogous sum for a local equation \(t\) of \(E\).
Define
\[
 B_\mu^P=\sum_{Z,\ p\in D:\ P(p)=0}\mu_Z l_{Z,p},\qquad
 U_\mu=\sum_{Z,\ p\in D:\ P(p)\ne0}\mu_Z t_{Z,p}.
\]
These sums involve the actual strict mate, with no vertical singular
curves included. Where \(P(p)\ne0\) one has \(l_{Z,p}=nt_{Z,p}\).

**Retained cycles.** In the meromorphic comparison, in addition to
the \(ec(n-1)\) negative squares from splitting the roots of \(P\),
one can use at least
\[
 T_{\rm unit}=
   \sum_{Z,\ p\in D:\ P(p)\ne0}
       t_{Z,p}\left\lceil\frac{(2n-3)\mu_Z+r_Z}{3}\right\rceil
                                                                  \tag{1}
\]
negative squares. Hence
\[
 kK+J+T_{\rm unit}\le kM .                                   \tag{2}
\]
With the separate collar signature comparison the right side can
be reduced to \(kM-\sum_Z\sum_{x\in Z\cap L}p_{Z,x}(k)\), using the
actual plane intersections in that comparison.

**Nonunit contact is necessary.** Put
\(q=\max\{0,(4-2(a-3e))/3\}\). Then
\[
 \boxed{
 \left(\frac23-\frac1n\right) B_\mu^P
    \ge k(K-M_*/3)+J-qM_* >0.}                               \tag{3}
\]
Thus some nonvertical singular curve must meet \(D\) itself at a
root of the smaller multiplier. Merely having such a curve attached
to a vertical singular fiber away from \(D\) does not suffice.
The conclusion still allows singular \(D\), multiple roots of \(P\),
and nonnormal strict equations.

## 2. A bound for the suspension of a transverse section

Let \(f(u,v)=0\) be a reduced singular plane curve germ with Milnor
number \(\mu\) and \(r\) branches. Let \(\widetilde\mu_\pm\)
and \(\widetilde\mu_0\) be the positive and negative indices and
the nullity of the Milnor intersection form for the isolated
surface hypersurface
\[
 f(u,v)+z^n=0 .
\]
Then \(\widetilde\mu=(n-1)\mu\) by the Jacobian algebra, and
\[
 \widetilde\mu_0\le\mu+1-r,\qquad
 \boxed{\widetilde\mu_-\ge
                  \left\lceil((2n-3)\mu+r)/3\right\rceil .}     \tag{4}
\]

Here are the topological details. The boundary of the Milnor fiber
is diffeomorphic to the link. The fiber has the homotopy type of
a bouquet of two-spheres by the isolated hypersurface Milnor theorem.
The homology sequence of the pair and Poincaré–Lefschetz duality
therefore identify the nullity with the first Betti number of the
link. That link is the cyclic \(n\)-fold cover of the three-sphere
branched over the link of \(f\). See
[Kauffman, cyclic suspension and Theorem 3.2(v)](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/kaufsign.pdf#page=8).
The unbranched part is the degree-\(n\) base change of the plane
Milnor fibration \(f/|f|\), since the cyclic character sends each
positive meridian to one. The plane Milnor fiber is connected with
first Betti number \(\mu\). See also
[Wall, *Singular Points of Plane Curves*, Chapter 6](https://www.cambridge.org/core/books/abs/singular-points-of-plane-curves/milnor-fibration/84331E7595410E1D532C558E86EF3351).
Thus the covered exterior is a mapping torus with first Betti number
at most \(\mu+1\). The branched filling kills \(r\) independent
meridians. Indeed each projects to \(n\) times the respective
meridian in the downstairs exterior, where the \(r\) meridians
are a basis of first homology over \(\mathbf R\). Inclusion of
the exterior into the filled manifold is surjective on first
homology, by moving loops off the cores. This proves the nullity bound.

For an isolated singular hypersurface surface, the embedding
dimension is three. In that dimension
[Enokizono, Theorem 0.1](https://arxiv.org/pdf/1805.04999#page=1),
published in [Duke Mathematical Journal 170 (2021)](https://doi.org/10.1215/00127094-2020-0047),
gives
\[
 \widetilde\mu_+-\widetilde\mu_-\le-2p_g-s,
 \qquad 2p_g=\widetilde\mu_++\widetilde\mu_0 .
\]
Here \(s\ge1\) is the number of irreducible components of the
exceptional set of the minimal resolution. The second identity
is Durfee's equality, recalled in
[the proof of Enokizono's theorem](https://arxiv.org/pdf/1805.04999#page=15).
Eliminating \(p_g,\widetilde\mu_+\) gives
\(3\widetilde\mu_-\ge2\widetilde\mu-\widetilde\mu_0+s\).
Substitute the nullity bound and \(s\ge1\) to obtain (4).
No strong Durfee conjecture input is needed.


## 3. Isolated singularities that survive the multiplier motion

Use the meromorphic family on the complement of a general plane \(L\)
\[
 F'+\epsilon G'/L^k+\eta U_0=0,
\]
as in the [meromorphic comparison](meromorphic-splitting.md).
Here \(U_0\) is a general section of \(aH-eE\).
Require in addition that \(L\) avoid the images of the finitely many
singular points of \(D\) and that \(U_0\) be nonzero there on the
blowup. These are open conditions compatible with those already
imposed, since the smaller strict system is basepoint free.

Fix \(p\in D\) with \(P(p)\ne0\) through which a singular curve
\(Z'\) passes. Then \(p\) is a singular point of \(D\), because
\(F'|_E\) cuts out \(D\) locally and \(dF'(p)=0\). In particular
there are only finitely many such points. By R-0153 one has
\[
 G'=A F'+t^n B
\]
locally, where \(B\) is a unit. This proves \(l_{Z,p}=nt_{Z,p}\).
The fiber \(\eta=0\) with a sufficiently small general
\(\epsilon\ne0\) has local equation, after division by a unit,
\[
 \phi=f_\epsilon+\epsilon t^n,\qquad
 f_\epsilon=\frac{L^k+\epsilon A}{B} F'.                       \tag{5}
\]
The factor multiplying \(F'\) is a unit. The singularity of
\(\phi=0\) at \(p\) is isolated. Indeed a general member of
the pencil \(F'+\epsilon G'/L^k\) is smooth off the base \(D\)
in this open threefold by Bertini. Its restriction to \(E\)
cuts out \(D\) times a unit near \(p\), so it is smooth along
the nearby smooth points of \(D\). The differential vanishes
at \(p\) by (5). A singular point can be chosen in this way
simultaneously at every point under consideration.

Fix this \(\epsilon\). Choose disjoint Milnor balls at the points
just found, away from the newly split multiplier zeros. They may
be taken in the interior of the compact region used on the
moving-multiplier side of the comparison. Inside one such ball
replace (5) by
\[
 f_\epsilon+\epsilon(t-\lambda)^n,                             \tag{6}
\]
where \(\lambda\) is sufficiently small and general. This is a
local deformation used to estimate the Milnor form of (5). It
does not have to be defined as a global change of the two equations.

On each reduced analytic branch of \(Z'\) at \(p\), the equation
\(t=\lambda\) has as many simple solutions near \(p\) as the
vanishing order of \(t\) on that branch. These orders are finite
because \(Z'\) is nonvertical. The solutions are smooth points of
their singular curves away from the finitely many exceptional
points for transverse slicing. After shrinking and choosing
\(\lambda\) general, distinct branches give disjoint solutions.

## 4. Inserting a transverse suspension

At one of those solutions take local coordinates \(s,u,v\) with
\(s=t-\lambda\) and the singular curve \(u=v=0\).
Write \(f=f_\epsilon\) in these coordinates. Then \(f(s,0,0)=0\),
and the simultaneous zeros of \(f_u,f_v\) have support the axis
\(u=v=0\). Moreover \(f(0,u,v)\) cuts out a reduced isolated plane
singularity of Milnor number \(\mu_Z\) and branch number \(r_Z\).
One can use the transverse slice argument of
[the meromorphic comparison](meromorphic-splitting.md#a-generic-transverse-slice).
For completeness, principalizing \(f\) and its gradient gives the
generic tangent condition as follows. At a generic point of a
divisor over the singular curve, with parameter \(w\), write
\(m\) for the order of \(f\) and \(j\) for the minimum order of
its partials. Differentiation normally gives \(j\le m-1\),
whereas differentiating along the divisor gives order at least
\(m\). Hence the limiting projective differential annihilates
the tangent to the curve by generic smoothness. This condition is
closed on each such divisor over the smooth part of the curve, and
the other divisors affect only finitely many points. One may
principalize the curve ideal as well so that the inverse curve is
covered by divisors. Thus an additional branch of \(f_u=f_v=0\)
off the critical set cannot approach the chosen point, since it
would have limiting differential proportional to \(ds\). The
critical set itself is the singular curve there. This argument is
unchanged by a unit multiple of \(F'\). The branch and Milnor counts can be
checked by finite normalization. At general points on the singular
curve the normalization is smooth, its inverse reduced curves
are smooth and étale over the given curve, and the finite
normalization quotient module is flat over the local parameter
along the curve. For the last point one may discard the finitely
many embedded or torsion points and use that the support is the
curve locally. A transverse section therefore has smooth
normalization given by this slice upstairs. It maps finitely
and birationally onto the downstairs slice, which is generically
reduced by the transverse derivative condition and is a plane
hypersurface, hence reduced. The number of inverse points is the
branch count. The delta invariant is the length of the sliced
normalization quotient, the generic length along the curve since
the transverse parameter has order one. This last assertion
also follows by a prime filtration and the parameter multiplicity
formula on a one-dimensional Cohen–Macaulay module. Thus both
counts agree with a general plane slice by the plane Milnor
formula \(\mu=2\delta-r+1\).

The local equation (6) is \(f(s,u,v)+\epsilon s^n\).
It contains the negative cycles of the transverse suspension on a
nearby regular level. Here is an explicit comparison that does
not require a topological triviality theorem for families of
surface singularities. Consider
\[
 f(\tau s,u,v)+\epsilon s^n=\zeta,\qquad 0\le\tau\le1.           \tag{7}
\]
Take a small Milnor ball in \(u,v\) for \(f(0,u,v)\), then a
sufficiently small disk \(|s|\le R_0\), and finally
\(0<|\zeta|\ll|\epsilon|R_0^n\). The product can be chosen inside
the original ball at \(p\), disjoint from the products used at the
other solutions. At the sphere face in \(u,v\), every nearby slice
at the indicated levels is transverse, by compactness and the
initial transverse Milnor sphere. In the interior, the two
transverse derivative equations force \(u=v=0\). On that axis the
\(s\)-derivative is \(n\epsilon s^{n-1}\), which cannot vanish on
the nonzero level. At \(|s|=R_0\) a point on the axis cannot occur
because \(|\zeta|<|\epsilon|R_0^n\). This gives transversality to
the disk face. The transverse sphere condition handles the corners
as well.

Integrating a lifted interval vector field tangent to every boundary
face identifies the oriented fibers of (7). At \(\tau=0\) a smaller
ordinary Milnor ball of the suspension lies inside the product,
and its regular level for sufficiently small \(\zeta\) carries the
negative subspace from (4). Its interior cycles keep their
intersection pairings in the product. Transport to \(\tau=1\)
therefore supplies the same negative subspace for (6) at each
solution. The disjoint products give mutually orthogonal subspaces.


## 5. Returning to the global comparison

The level \(\zeta\) can be chosen regular for the entire original
ball at \(p\), at all the indicated solutions simultaneously.
For fixed \(\epsilon\), (5) has an isolated singularity. A small
change of parameters from (5) to (6) on the original ball, with
the level allowed to vary, preserves transversality at its boundary
for all sufficiently small parameters. The critical incidence in
the ball stays away from that boundary, so its projection to the
parameter space is proper locally and has analytic image. This
image is proper since ordinary nearby levels of (5) are regular.
The complement in a small complex parameter ball is path
connected. Including the parameter of the global smoothing
\(\eta U_0\), expressed after the same unit division, identifies
the regular fiber just used with the nearby smoothed moving member
on that ball. The local smoothing is valid because \(U_0\)
is nonzero at \(p\), so it gives an ordinary nearby level after
division by a unit. The same applies on every split multiplier
ball.

More explicitly, keep \(\epsilon\) fixed first and take
\(\lambda\) and the regular level as small as needed for the local
estimates. The finitely many regular-fiber comparisons take place
in disjoint balls. One can then use one sufficiently small general
nonzero \(\eta\) relative to \(\epsilon\) for the global member on
the moving-multiplier side of the meromorphic comparison. All the
resulting negative cycles are in contractible ambient balls,
so they are trivial in ambient homology. Their intersection matrix
is negative definite, with the blocks from the two kinds of points
orthogonal by disjointness. This proves the asserted *additional*
count (1). The transport and codimension estimate in the
[meromorphic comparison](meromorphic-splitting.md#transferring-a-negative-subspace)
now apply verbatim to the enlarged negative subspace. They use
only negative definiteness and vanishing of the ambient image.
Thus
\[
 ec(n-1)+T_{\rm unit}\le R+kM .
\]
Since \(enc=bK\), this proves (2). The same enlarged space works
with the orthogonal projection off the positive subspace in the
[collar signature comparison](collar-signature.md).
The positive-index subtraction there is a sum over actual plane
intersections, allowing the notation \(p_{Z,x}(k)\) at
\(x\in Z\cap L\).

## 6. The unavoidable contact over \(P=0\)

The whole strict mate divisor on \(Z'\) is supported on \(D\).
Indeed off \(E\) a zero would contradict sole support, and on
\(E\) the strict intersection has support \(D\). Since its class
is \(bH-eE\),
\[
 bM=e M_E+nU_\mu+B_\mu^P,\qquad M_E\le3M,\qquad M\le M_* .
                                                                  \tag{8}
\]
The second inequality follows from nefness of \(3H-E\), generated
by the cubics through \(C\). The last follows from the plane
genus formula as in the meromorphic comparison. In particular
\(M\) ignores every vertical singular curve.

Set \(\theta=2/3-1/n>0\). By (1),
\(T_{\rm unit}\ge n\theta U_\mu\). Inserting (8) in (2) gives
\[
 kK+J\le
 \left[k-\theta(b-3e)\right]M+\theta B_\mu^P .
\]
The coefficient of \(M\) satisfies
\[
 k-\theta(b-3e)
  =\frac k3-\frac23(a-3e)+\frac{b-3e}{n}
  \le\frac k3+q
\]
because \(n\ge3b/4-e\) and \((b-3e)/n<4/3\). The nonnegative
upper bound \(k/3+q\) and \(0\le M\le M_*\) imply (3) up to
its strict sign.

Here is the sign check. The expression \(K-M_*/3\) is increasing
for \(a\ge3e\) and its value at \(3e\) is
\(5e^2/6+5e/3-2/3>0\). The elementary polynomial bound in
[the strict rank argument](strict_rank.md#the-strict-numerical-contradiction)
gives \(J\ge4e^3-26e/3+2>0\) for all \(e\ge2\).
When \(a\ge3e+2\) one has \(q=0\). For \(a=3e\) and \(3e+1\)
respectively, the pairs \((q,M_*)\) are
\[
 (4/3,5e^2-5e+2),\qquad (2/3,5e^2+e).
\]
In those cases \(3(J-qM_*)\) is at least
\[
 12e^3-20e^2-6e-2,\qquad
 12e^3-10e^2-28e+6
\]
respectively. These polynomials are positive at \(e=2\) and
increasing afterward. This proves (3).

**Scope.** The suspension estimate uses the smaller multiplier
being a unit at each selected point. At its roots, the motion
itself replaces a generator of the local ideal and the shifted
equation (6) need not have the claimed form. Formula (3)
therefore concentrates the necessary singular-curve contact
on those roots. It does not remove them from the analysis.
