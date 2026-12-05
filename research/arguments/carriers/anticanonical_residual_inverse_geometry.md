# Anticanonical residual inverse support and projection descent

**Reviewed residual-support and coincidence lemmas (R-0134, R-0135); the conductor and existence questions retain their stated scope.** Finite birational anticanonical projection, with the fixed marked curve generically regular and quadric order one where specified. Keep the residual-support test separate from actual conductor descent.

Source: [commit-pinned frontier proof](https://github.com/markluxton1/STCI/blob/5709f6a6e7d8ac1661ddff16b124b95905780d27/research/investigations/translated-cycle-frontier/sextic-pencils.md). The original proof and unresolved cases are retained. See the [PR #214 independent review](https://github.com/markluxton1/STCI/pull/214#pullrequestreview-6200821431) and the linked Result records for the exact reconstructed proof scopes.

## Residual inverse support in arbitrary degree

Let \(f:X\to S\subset\mathbf P^3\) be a finite birational projection
of a Gorenstein normal surface with \(H=-K_X\), \(H^2=a\), and
\(f^*\mathcal O_S(1)=H\). Suppose \(S\) is generically regular along
the marked quartic and the marked quadric \(Q\) cuts it to order one
there. Write the inverse Cartier divisor \(Y=f^*Q\sim2H\) as the mark
\(C\) and its Cohen–Macaulay residual \(R\). The mark maps isomorphically
to the quartic. The pulled-back ruling bundles \(A,B\) have degrees
\((1,3)\) on \(C\). Since \(f_*Y=S\cap Q\) as cycles by the
projection formula, their total degrees on \(Y\) are \((a,a)\), so
\(\deg_R(A,B)=(a-1,a-3)\) and \(H\cdot R=2a-4\). Generic regularity
and the order-one cut ensure that no component of \(R\) maps onto \(C\).

Adjunction gives \(\omega_Y=\mathcal O_Y(H)\) and \(p_a(Y)=a+1\).
On the Gorenstein curve \(Y\), residual duality gives
\[
       \mathcal I_{C/Y}=\omega_R(-H),\qquad
       \mathcal I_{R/Y}=\omega_C(-H).
\]
For example, \(\operatorname{Hom}_Y(\mathcal O_R,\omega_Y)\)
is the dualizing sheaf of \(R\), and the annihilator of
\(\mathcal I_{R/Y}\) is \(\mathcal I_{C/Y}\). Taking Euler
characteristics in the restriction sequence to \(C\) gives
\[
  -a=\chi(\mathcal O_Y)
     =1+p_a(R)-1-(2a-4),
  \qquad p_a(R)=a-4 .
\]
The ideal \(\mathcal I_{R/Y}\) restricts injectively to \(C\) and
cuts \(C\cap R\) there. Its degree on \(C\) is
\(\deg\omega_C(-H)=-6\), so the intersection has length six.

The target graph equation has bundle \(A^3B\) and vanishes on \(C\).
It gives a section \(s'\) of
\(\mathcal I_{C/Y}\otimes A^3B=\omega_R\otimes A^2\),
using \(AB=H|_Y\). The residual ideal gives this section even when
the mark fails to be Cartier on \(X\). The section is nonzero at
each associated point of \(R\), since no component maps into the
graph. Its cokernel has length
\[
  \chi(\omega_R\otimes A^2)-\chi(\mathcal O_R)
      =2p_a(R)-2+2\deg_R A=4a-12 .
\]
Away from \(C\), the residual ideal is the unit ideal in \(Y\), so
the cokernel there measures the inverse cut of the graph. Full
inverse support holds exactly when the cokernel is supported on
\(C\cap R\).

When \(R\) is smooth, let \(Z\) be the zero divisor of \(s'\) on
\(R\). The inclusion of \(\mathcal I_{C/Y}\) in \(\mathcal O_R\)
is the ideal of \(C\cap R\) on \(R\), so the undivided graph section
on \(R\) has zero divisor \(Z+(C\cap R)\). If \(Z\) is supported
at one point \(P\) of \(C\cap R\), then \(Z=(4a-12)P\), and the
undivided graph section has order at least \(4a-11\) there. This
one-point condition concerns \(Z\). The whole scheme \(C\cap R\)
always has length six.

### The genus-one del Pezzo projection has its own length-twelve inverse test

For the degree-six normalization of the sectional-genus-one sextic,
the residual calculation gives \(p_a(R)=2\), ruling degrees \((5,3)\)
and cokernel length twelve. If \(R\) is smooth and \(Z\) is supported
at one meeting point \(P\), then \(K_R+2A\sim12P\). The
[elliptic inverse octic](../../arguments/carriers/elliptic_double_inverse_construction.md#5-fiberwise-support-and-actual-descending-equations)
also has residual length twelve, with a degree-two second ruling.
For the degree-three ruling, use the off-diagonal coincidence
calculation below. Full inverse support precedes the separate
cube-root conductor test.

### A coincidence bound without a global deck involution

Let \(R\) be a smooth projective curve, with ruling maps
\(u,v\) of degrees \(d,n\), such that the pair \((u,v)\)
is birational onto its image. At a point \(P\) with
\(u(P)\notin\{0,\infty\}\), let \(v\) have ramification index
\(r\), and suppose the finite graph equation \(v-u^k\)
has vanishing order \(M\) at \(P\). Then
\[
                         (r-1)M\le 2d(n-1).
\]
Normalize the closure of the off-diagonal part of
\(R\times_{\mathbf P^1_v}R\). Each projection from this
correspondence has total degree \(n-1\). The coincidence
divisor of the two \(u\)-maps has degree \(2d(n-1)\)
by pullback of the diagonal; it is defined on every
component because the pair is birational onto its image.
Near \((P,P)\) there are \(r-1\) normalized off-diagonal
branches, from the analytic form \(v-v(P)=z^r\) in
a local parameter. Along each branch the two graph
values agree to order at least \(M\); subtract these
values and use \(u(P)\ne0,\infty\) to get order at
least \(M\) for the coincidence itself. Summing gives
the bound.

For the elliptic inverse octic it recovers the exclusion
of a length-one meeting at a ramification point of the
degree-two ruling: contact at least thirteen against
bound twelve. In the del Pezzo case, suppose \(R\) is smooth, its image
is reduced, and \(Z\) is supported at a single **nonendpoint**
\(P\in C\cap R\). The graph contact is at least thirteen. Here \(d=5,n=3\), so at a totally ramified
point the bound permits at most ten. This excludes
total ramification there even when the degree-three map
is not Galois. It does not exclude simple ramification,
endpoints, or meetings at several points.


### The genus-one quintic application

The
[genus-one quintic del Pezzo lane](../../arguments/carriers/quintic_conormal_and_factor_geometry.md#6-sectional-genus-one-forces-a-single-a4-normalization)
has residual length eight and ruling degrees \((4,2)\).
Its quadric order is one: a quintic cut on the quadric
could not contain \(2C\), by bidegrees. If \(R\) is smooth
with reduced image and \(Z\) is supported at a single point of
\(C\cap R\), the graph contact there is at least nine. An endpoint is
impossible, since the degree-two ruling has order at most
two there whereas the cube of the other ruling has order
at least three. At a nonendpoint the coincidence bound is
eight for a ramification point, so there the meeting must
be unramified. Thus two of the filters on the elliptic
octic have a direct quintic analogue, while neither
establishes full inverse support or any descent.


### What the cube-root ratio requires of the actual double locus

In the genus-one sextic lane the full conductor on the del
Pezzo normalization is the invertible ideal
\(\mathcal O_X(-3H)\), by finite duality, since
\(\omega_X=\mathcal O_X(-H)\) and
\(\omega_S=\mathcal O_S(2H)\).
Thus the upstairs conductor is a Cartier divisor of degree
eighteen. The downstairs conductor ideal is the same
ideal pushed forward. Subtracting its Hilbert polynomial
\(3n^2-15n+19=\chi(\mathcal O_X((n-3)H))\) from that of
the sextic gives \(9n-8\): the actual downstairs conductor
scheme has degree nine and arithmetic genus nine. These
are scheme identities, not an assertion that a reduced
degree-nine curve is covered by a flat double cover.

For a curve in the closure of the ordered distinct pairs
\((p,q)\) on \(X\) over the same generic conductor component,
compare \(e(p)/e(q)\) in their common pulled-back frame
of \(\mathcal O_S(2H)\). This ratio is a constant cube
root because \(e^3\) descends. If that ordered-pair curve
is invariant under swapping, its ratio equals its inverse,
and hence is one. Also a nontrivial-ratio curve cannot meet
the diagonal above a point outside \(C\): near such a point
choose a common frame with both section values units, and
at coincidence their ratio specializes to one. Therefore
the required nontrivial ratio must occur on an ordered-pair
curve exchanged with a different one, with no diagonal
limit outside \(C\). In particular a generic pinch there
would rule out that curve as the source of the cube-root
gluing. This is a condition on projection centers and the
actual conductor, not on abstract normalizations.


### Plane model and a bounded identity for the del Pezzo projection

There is an explicit plane model for the genus-one sextic
normalization and its marked curve. Use the standard
[weak del Pezzo blowup marking](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/163120858B5311F1781BC26A3A4EF524/S001309150900039Xa.pdf/log_canonical_thresholds_on_gorenstein_canonical_del_pezzo_surfaces.pdf#page=4)
in degree six, with plane class \(l\), total exceptional
classes \(e_1,e_2,e_3\), and \(H=3l-e_1-e_2-e_3\).
The square-minus-two roots orthogonal to \(H\) are
\(e_i-e_j\) and \(\pm(l-e_1-e_2-e_3)\); the latter root
is orthogonal to all the differences. Thus an \(A_2\)
block is the chain \(E_1=e_1-e_2,\ E_2=e_2-e_3\) after
labeling the length-three infinitely near cluster.
The marked curve meets the second vertex: the alternative
would require \(2H-2E_1-E_2\) to be divisible by three
in the plane lattice, which it is not. This gives
\[
           3C'=2H-E_1-2E_2,\qquad C'=2l-e_1-e_2 .
\]
The extra orthogonal \(A_1\) root, if effective, is
disjoint from this strict mark.

Choose plane coordinates \([z:x:y]\) so its conic is
\(D=yz-x^2=0\), with parameterization
\([s^2:st:t^2]\). The cluster is at \((x,y)=(0,0)\)
in \(z=1\), with tangent \(y=0\), and third parameter
\(y/x^2=c\ne1\). This parameter is finite: the point
infinitely near in the intersection of the two prior
exceptional curves would make the older exceptional
curve have square \(-3\), prohibited by nefness of
the anticanonical class. The condition \(c\ne1\)
is exactly that the marked conic has no third assigned
multiplicity. A basis of the anticanonical sections
as plane cubics is
\[
     yz^2-cx^2z,\quad xyz,\quad y^2z,\quad
     x^3,\quad x^2y,\quad xy^2,\quad y^3 .
\]
Indeed their first three cluster conditions are vanishing
of the constant and the \(x\)-linear term, and the relation
between the \(x^2\) and \(y\) coefficients exposed by
substituting \(y=x^2(c+\cdots)\). On the conic, divide
by \(t^2\) for the first two base multiplicities.
The images span all binary quartics, and the kernel
is the two-dimensional space \(\langle xD,yD\rangle\).
The section \(e\) of \(2H\) cutting \(3C\) is represented
on the plane by \(D^3\); its strict divisor differs
by \(E_1+2E_2\) on the resolution as above.

An actual projection to the fixed quartic is therefore
four cubics \(F_0,F_1,F_2,F_3\): choose an identification
\(\phi\) of the source conic parameter with the specified
quartic parameter, lift each of its four degree-four
sections using the displayed basis, then add arbitrary
multiples of \(xD,yD\) to each lift. The identification
\(\phi\) must not silently be set to the identity:
the marked \(A_2\) point need not land at a torus
endpoint of the fixed quartic. The four sections
must still give a basepoint-free birational projection
on \(X\), generically regular along the mark. For such
a projection the actual descent of \(e^3\) is exactly
the bounded identity
\[
     G(F_0,F_1,F_2,F_3)=\lambda D^9,
        \qquad G\text{ homogeneous of degree six},\
               \lambda\ne0 .
\]
This is an identity of plane forms, not a congruence
on the conic and not an unbounded search over mate
degrees. It retains every possible off-conic inverse
point through the identity. Failure of the identity
would exclude the genus-one special member, not
special members of higher normalized sectional genus.

An equivalent chart useful for the cube-root obstruction
is the affine smooth quadric \(D=1\) in the three plane
coordinates before projectivizing. A successful identity
would give \(G(F)=\lambda\) there. If two lifted points
project to the same point in the image, their four
cubics differ by a scalar \(\xi\) with \(\xi^6=1\).
In the common downstairs frame the ratio of \(e\)
is then \(\xi^{\pm2}\); a nontrivial ratio is one of
the two primitive cube-root values. This gives a
finite polynomial interpretation of the ordered-pair
condition, without assuming that the conductor is
connected or has a single transposition monodromy.

## Elliptic residual meeting: torsion diagnostic

On an elliptic octic
fiber whose residual curve \(D\) is smooth, if \(Z\) has full
inverse support and \(G=Z\cap E\) has length one at \(P\), then
\(Z=12P\) on \(D\). The
[divided graph section](../../arguments/carriers/elliptic_double_inverse_construction.md#5-fiberwise-support-and-actual-descending-equations)
has bundle \(A^2|_D\), with \(A\) the pulled-back first ruling of
degree six. Thus \(A|_D(-6P)\in\operatorname{Pic}^0(D)[2]\).
This can reject a full-support candidate with length-one meeting
before the actual section's zero divisor or the conductor is tested.
The torsion condition is not sufficient. This \(D\) is not the
exceptional tangent cubic of an ordinary point.

### The elliptic inverse needs nonendpoint contact

In the octic construction suppose the residual curve \(D\) is
integral. Pass to its normalization, where the second ruling
\(v\) has degree two. Over either marked parameter \(0\) or
\(\infty\) on the target graph, use the corresponding local
ruling coordinates \(u,v\). The graph equation is \(v-u^3\).
At every inverse branch of that endpoint, \(v\) has order at
most two and \(u^3\) has order at least three. The pulled-back
graph equation thus has order exactly that of \(v\), and the
total order over the endpoint is at most two. Where the branch
also lies above \(E\cap D\), dividing by the equation of \(E\)
subtracts at least one. In a full inverse-support fiber the
entire contribution of \(Z\) over either endpoint therefore
has length at most one. The zero-divisor degree of the divided
section is read on the normalization, also when \(D\) is
singular: intersection multiplicities with a Cartier section
sum its orders on normalized branches. So at least ten of the
twelve residual lengths must be away from the endpoints, and
a length-one marked meeting cannot be above either endpoint.
This does not exclude full inverse support or cover reducible
or doubled residual curves.

### Coincidence forces a length-one elliptic inverse meeting off ramification

Assume a birational octic fiber has smooth residual curve \(D\),
reduced residual image, full inverse support, and length-one
meeting of \(Z\) and the mark \(E\) at \(P\). Then \(Z=12P\)
and the graph contact is at least thirteen. The
[endpoint contact bound](#the-elliptic-inverse-needs-nonendpoint-contact)
rules out graph endpoints. Apply the
[coincidence bound](#a-coincidence-bound-without-a-global-deck-involution)
with ruling degrees \((d,n)=(6,2)\). At a ramification point
the bound is twelve, so the meeting is unramified. This is a
geometric filter before actual descent, not existence of the
fiber; split residual curves and multiple meeting points are not covered.
