# Anticanonical residual inverse support and projection descent

**Review candidate.** Finite birational anticanonical projection, with the fixed marked curve generically regular and quadric order one where specified. Keep the residual-support test separate from actual conductor descent.

Source: [commit-pinned frontier proof](https://github.com/markluxton1/STCI/blob/5709f6a6e7d8ac1661ddff16b124b95905780d27/research/investigations/translated-cycle-frontier/sextic-pencils.md). The original proof and unresolved cases are retained; this transfer does not assert independent verification.

### The genus-one del Pezzo projection has its own length-twelve inverse test

Retain the anticanonical degree-six normalization \(X\) of
a hypothetical nonnormal pencil member in the sectional-genus-one
lane. More generally the following calculation applies to a
finite birational projection of such an \(X\) to a sextic,
generically regular along the marked quartic, for which its
quadric has order one along that mark. Let \(Y=X\cap f^*Q\)
denote the full inverse divisor of the marked target quadric
(so \(Y\sim2H\)), and write \(Y=C+R\) for its actual
Cohen--Macaulay residual curves. The mark \(C\) maps
isomorphically onto the quartic. Denote the two pulled-back
ruling bundles by \(A,B\), with conventions chosen so
the mark has degrees \((1,3)\). Then \(\deg_R(A,B)=(5,3)\),
since the total ruling degrees are \((6,6)\).
No component of \(R\) can map onto \(C\): this also follows
from generic regularity at \(C\) and the order-one cut.

Adjunction gives \(\omega_Y=\mathcal O_Y(H)\) and \(p_a(Y)=7\).
The two residual ideal sheaves on this Gorenstein curve are
\[
       \mathcal I_{C/Y}=\omega_R(-H),\qquad
       \mathcal I_{R/Y}=\omega_C(-H).
\]
For example \(\operatorname{Hom}_Y(\mathcal O_R,\omega_Y)\)
is the canonical module of \(R\), and the annihilator of
\(\mathcal I_{R/Y}\) is precisely \(\mathcal I_{C/Y}\).
This only uses that the two curves exhaust the generic
components with their multiplicities and have no embedded
points. From the first sequence
\(\chi(\mathcal O_Y)=\chi(\mathcal O_C)+\chi(\omega_R(-H))\),
using \(H\cdot R=8\), we get \(p_a(R)=2\).
The second residual ideal restricts injectively to \(C\)
and cuts the intersection \(C\cap R\), of length six
(\(-\deg\omega_C(-H)=6\)).

The target graph equation has bundle \(A^3B\).
It vanishes on the marked component, so its divided
section on \(R\) is intrinsically a section of
\[
                \mathcal I_{C/Y}\otimes A^3B
                        =\omega_R\otimes A^2 ,
\]
using \(AB=H|_Y\). This expression is valid whether or not
the mark is Cartier at the \(A_2\) point; no division by
a fictitious Cartier equation of the mark is needed.
It is nonzero at every associated point of \(R\):
outside \(C\) a generic point of a residual component
does not map into the target graph. It therefore embeds
\(\mathcal O_R\) in \(\omega_R\otimes A^2\) with a
finite cokernel of length
\[
 \chi(\omega_R\otimes A^2)-\chi(\mathcal O_R)
      =2p_a(R)-2+2\deg_R A=12.
\]
Call the support of this cokernel the residual inverse support.
Off \(C\) the residual ideal is the unit ideal in \(Y\),
so this is exactly the inverse cut of the graph there.
Thus full inverse support is equivalent to all twelve
residual lengths being supported at the at-most-six
points of \(C\cap R\). If \(R\) is smooth the cokernel
is the zero divisor of an ordinary line-bundle section,
so a length-one underlying meeting forces
\(K_R+2A\sim12P\) at that point.

This parallels the
[elliptic inverse octic](../../arguments/carriers/elliptic_double_inverse_construction.md#fiberwise-support-and-actual-descending-equations):
both reduce full inverse support to a length-twelve section
on a quadric residual curve, but here the source residual has
arithmetic genus two, and its second ruling has degree three,
rather than two. In particular the earlier double-cover
ramification argument does not simply transfer. The
calculation gives a geometric support test *before* the
cube-root conductor check. It neither produces a projection
passing the support test nor excludes all such projections.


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
bound twelve. In the smooth genus-two del Pezzo
residual lane, with reduced residual image, a length-one
meeting at a **nonendpoint** has contact at least
thirteen. Here \(d=5,n=3\), so at a totally ramified
point the bound permits at most ten. This excludes
total ramification there even when the degree-three map
is not Galois. It does not exclude simple ramification,
endpoints, or meetings at several points.


The same residual calculation applies to an anticanonically
polarized Gorenstein normalization of degree \(a\), under
the same generically regular, order-one, finite birational
projection and ruling conditions. The formulas are
\[
  p_a(R)=a-4,\qquad \deg_R(A,B)=(a-1,a-3),\qquad
  \operatorname{length}(C\cap R)=6,\qquad
  \operatorname{length}(\operatorname{coker}s')=4a-12 .
\]
In particular the
[genus-one quintic del Pezzo lane](../../arguments/carriers/quintic_conormal_and_factor_geometry.md#6-sectional-genus-one-forces-a-single-a4-normalization)
has residual length eight and ruling degrees \((4,2)\).
Its quadric order is one: a quintic cut on the quadric
could not contain \(2C\), by bidegrees. In the smooth
residual lane with reduced image, a sole underlying
meeting has graph contact at least nine. An endpoint is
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

The transferable method is to reserve the negative directions
at controlled points using the actual marked multiplicities,
then compare the remaining capacity with a universal local
Milnor cost. It localizes the bad singularity in the quintic
and in the first unresolved sextic residual row. Neither
a Chow invariant nor an analogue of universal trace vanishing
enters the comparison.

## Elliptic residual meeting: torsion diagnostic

 on an elliptic octic
fiber whose residual curve \(D\) is smooth, if \(Z\) has full
inverse support and \(G=Z\cap E\) has length one at \(P\), then
\(Z=12P\) on \(D\). The
[divided graph section](../../arguments/carriers/elliptic_double_inverse_construction.md#fiberwise-support-and-actual-descending-equations)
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

Assume the residual curve \(D\) in a birational octic fiber
is smooth, the image residual curve is reduced, and that
full inverse support holds with \(\operatorname{length}(Z\cap E)=1\).
Thus \(Z=12P\) and the graph contact is at least thirteen.
The two ruling maps \(u,v\) have degrees six and two,
and their pair is birational onto the residual image.
The point \(P\) cannot lie over a graph endpoint by the
[endpoint contact bound](#the-elliptic-inverse-needs-nonendpoint-contact). If it were ramified for \(v\),
the deck involution \(i\) would fix it. Subtracting the graph
equation \(v-u^3\) from its transform by \(i\) shows
\(u^3-(u\circ i)^3\) has order at least thirteen at \(P\).
As \(u(P)\) is finite nonzero, \(u-u\circ i\) has the same
order. But the coincidence divisor of two distinct degree-six
maps to \(\mathbf P^1\) has degree twelve, by pullback of the
diagonal. So \(u=u\circ i\), contradicting birationality of
\((u,v)\). This filters the ramified part of the length-one
locus, excluding it geometrically rather than through a
descent-power enumeration. It does not address an unramified
meeting or split residual curves.
