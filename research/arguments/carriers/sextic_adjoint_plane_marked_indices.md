# Adjoint-plane normalization and marked Cartier indices

**Reviewed scoped adjoint-plane index reductions; the remaining cases below are open.** The birational adjoint-plane lane of the [sectional-genus-three reduction](normalization_sectional_genus_adjunction.md#sectional-genus-three-rationality-and-the-possible-adjoint-maps). The mark is a line or a conic; the remaining larger line-only and adjoint double-plane cases are open.

Source: [commit-pinned frontier proof](https://github.com/markluxton1/STCI/blob/5709f6a6e7d8ac1661ddff16b124b95905780d27/research/investigations/translated-cycle-frontier/sextic-pencils.md). The original proof and unresolved cases are retained. See the [PR #214 independent review](https://github.com/markluxton1/STCI/pull/214#pullrequestreview-6200821431) and the linked Result records for the exact reconstructed proof scopes.

### In the adjoint-plane lane, a line mark also has index three

A smooth marked branch intersects the reduced exceptional
divisor of its resolution at a single smooth point
transversely. For this elementary observation, its strict
transform is isomorphic to the original smooth branch.
A local function on the normal surface restricting to a
uniformizer of the branch pulls back into the ideal of the
reduced exceptional divisor. The order of that divisor's
local equation on the strict branch is therefore at most
one, proving the assertion. In particular distinct
exceptional components met by the mark lie in distinct
exceptional blocks.

Now use the birational adjoint-plane model of normalized
sectional genus three, and suppose \(C'\) maps to a line,
so its class is \(P\). Then every \(\pi\)-exceptional curve
with positive plane degree has \(P\cdot E=C'\cdot E=1\),
by this observation. It maps to a distinct plane line;
its class is a line through four of the ten successive
base centers, by \(L\cdot E=0\). Such lines are in distinct
exceptional blocks, so all their plane pair intersections
must be blown up.

Over any proper plane basepoint, the successive blowups
form a single chain of free points. Indeed every exceptional
curve of the plane blowup has \(P\)-degree zero, and
\(L=-K_Y+P\) is nef, so each such curve has square at least
\(-2\). It can be blown up at most once after creation,
and a blowup at a crossing of two plane exceptional
components would make an older \((-2)\)-curve square
\(-3\). Thus every chain is free, with a \((-1)\) tip and
the other members \((-2)\)-curves. In an extended cluster
any projected exceptional lines through its initial point
separate after the first blowup. At most one can follow the
subsequent centers. If two lines had already left the
chain before its tip, they would meet the same connected
\((-2)\)-block, contrary to their distinct images in \(X\).
Consequently an extended cluster can contain at most two
exceptional lines, and when there are two, one follows
all the centers and the other only the first.

Write \(c_i>0\) for the multiplicity of each exceptional
line in the integral correction \(9Z_C\).
The plane divisor of this correction has degree fifteen,
since \(9Z_C\sim6L-9P=15P-6\sum e_i\).
Over any cluster with \(k\) centers, summing its
exceptional coefficients in the total-transform basis
gives the rule: the weighted number of centers traversed
by the lines is \(6k\). The other exceptional corrections
in that cluster are differences of successive total
exceptionals and cancel in this sum. In particular no
center cluster is unused. A private cluster forces
\(c_i\ge6\); an extended pair cluster with chased line
\(i\) and other line \(j\) gives \(kc_i+c_j=6k\).

Let \(N\) be the number of exceptional lines.
As each line traverses four centers and the only sharing
is at the first center over a plane intersection of lines,
\[
            4N-10=\sum_{p}(\#\text{lines at }p-1).
\]
The sum runs over the line intersections, so \(4N\ge10\)
and \(N\ge3\). For the upper bound the exceptional lines
\(E_i\) are pairwise disjoint on \(Y\), with \(E_i^2=-3\),
\(P\cdot E_i=1\) and \(L\cdot E_i=0\). The self-intersection
follows by adjunction from \(K_Y=P-L\). Set
\(W=P+\frac13\sum_i E_i\). Then \(W^2=1+N/3\) and
\(W\cdot L=4\). Hodge index gives
\[
1+N/3\le \frac{(W\cdot L)^2}{L^2}=\frac{16}{6},
\]
so \(N\le5\).
For \(N=3\), the lines must concur and their common
cluster cannot be extended. The rule there gives
\(\sum c_i=6\), contrary to fifteen.
For \(N=5\), all ten pair intersections are distinct and
are the only centers, giving \(c_i+c_j=6\) for every pair,
so every \(c_i=3\).
For \(N=4\), there are six distinct pair intersections
and each line uses exactly one additional center.
Any extended pair cluster thus has length two.
If no \(c_i\ge6\), no line uses a private center;
every line must chase its own extra center along a pair
cluster, forcing \(c_i\ge4\) from the pair rule.
This contradicts their total fifteen.
If a line has \(c_i\ge6\), it cannot be chased in a pair
cluster, and every intersection with the other lines
must be extended. Its own extra center is private,
so \(c_i=6\). The three other lines chase those three
pair clusters, and the pair rule gives each coefficient
three.

All noncontracted plane-line coefficients in \(9Z_C\)
are therefore divisible by three. The remaining
exceptional coefficients are also divisible by three:
after subtracting the line classes, an integral
total-transform vector of sum zero in each cluster is
an integral combination of the successive differences.
Apply this to one third of \(9Z_C\), using the integral
class \(5P-2\sum e_i\). This gives integral numerical
\(3C\); its actual Cartierness follows from the [numerical-to-actual Cartier promotion](exceptional_tree_torsion_cartier.md#numerical-to-actual-cartier-promotion) on the exceptional rational trees.
Indeed each block met by \(C'\) here consists of one
line and the free chains that attach to it. Thus this
genus-three adjoint-plane **line** subcase also cannot
absorb clean simple ramification. The conic-mark subcase
and the adjoint double-plane subcase remain separate.


### The conic mark on the adjoint plane: a restriction on exceptional conics

In the birational adjoint-plane lane with conic mark \(C'\),
\(P=K_Y+L\), \(P^2=1\), \(P\cdot L=4\). If an exceptional
curve \(E\) has positive plane degree \(d=P\cdot E\),
then \(K_Y\cdot E=d\) and \(-E^2\le d+2\) by adjunction.
Hodge index on the orthogonal complement of \(L\), using
\((P-2L/3)^2=-5/3\), gives \(d^2\le(5/3)(d+2)\).
Thus \(d\le2\); the plane images are lines or irreducible
conics, both smooth, traversing four or eight respectively
of the ten successive base centers. The conic mark itself
traverses four of the centers. As in the line-mark lane,
the basepoint clusters are free chains.

There can be at most one exceptional plane conic: two
conics would have at least six common centers, exceeding
their plane intersection number. If an exceptional conic
exists, any exceptional line must share exactly two centers
with it, and together the two traverse all ten. Hence there
can be at most one exceptional line: each such line would
pass through the same two centers omitted by the conic,
and distinct lines cannot share two successive centers.

The plane image of \(9Z_C\) has degree six, since
\(9Z_C\sim6L-9C'\). If it includes the exceptional conic
with coefficient \(b\), its possible exceptional line
coefficient is \(c=6-2b\).
We show \(3\mid b\). The only case to check is that
there is an exceptional line and \(b=1\) or \(2\).
For any cluster of length \(k\), traversed \(m\) times
by the marked conic, summing total-transform coefficients
gives weighted traversals \(6k-9m\) from the exceptional
plane curves. As \(c\equiv b\not\equiv0\bmod3\), the
sum of their two unweighted traversals is zero modulo
three. A cluster containing only the exceptional
conic would give \((6-b)k=9m\), so \(9\mid k\);
a cluster of only the line similarly gives \(9\mid k\).
Neither is possible under their degrees and shared
centers. Every cluster is therefore above a common
point of the line and exceptional conic.
If the two intersections are transverse, each cluster
has one shared center and can then follow only one
of the curves. To distribute the two line-only
and six conic-only centers requires cluster lengths
three and seven, contrary to \(k+1\equiv0\bmod3\)
at either cluster. If they are tangent, the sole
free chain follows at most one of them after their two
shared centers, again contradicting the two exclusive
counts. This proves \(b=3\), with no exceptional line
in the conic-bearing case.

In that case \(9Z_C\) has plane coefficients divisible
by three, and the same total-transform difference
argument makes \(3Z_C\) integral. The exceptional
blocks met by the mark are rational trees: the single
exceptional plane conic is smooth and any chains attach
at just one point (two attachments from a free chain
to a smooth plane branch would require it to split).
The [same Cartier promotion](exceptional_tree_torsion_cartier.md#numerical-to-actual-cartier-promotion) gives Cartier \(3C\).
Thus the conic-mark adjoint plane case can support
index nine **only if every positive plane-degree
exceptional image is a line**. No claim is made here
about that line-only subcase, or about the adjoint
double plane.


### Two exceptional plane lines would make an index-nine conic mark cuspidal

Continue in the conic-mark adjoint-plane lane, now with
exactly two positive-plane-degree exceptional curves,
both lines. Their coefficients in \(9Z_C\) are positive
and sum to six. If they are not both multiples of three,
neither is. A private cluster of one line has its traversal
count divisible by three, from the cluster coefficient
rule modulo three. As each line traverses four centers,
the two lines must share a center. They share only their
first center at their plane intersection, since their
tangent directions there are different. Their respective
traversals at this common cluster are \(1\bmod3\), so
either both traverse it once or one traverses it four times.

A cluster with no exceptional line traversals would satisfy
\(6k=9m\), hence have length at least three. In the following
two-line configurations this cannot supply any omitted
marked centers: if one line uses all four traversals in the
common cluster, that cluster and the other line's private
traversal-three cluster already occupy at least seven
centers, and the private coefficient constraints below raise
the occupied count to at least eight. If both lines use
private traversal-three clusters, their allowable lengths
below use all ten centers. A private cluster of traversal three has length \(k\ge3\),
and the marked conic traverses it \(m\le2\) times: otherwise
the mark meets that plane line with multiplicity at least
three, contrary to Bézout. Its rule is \(c=2k-3m\) for
the line coefficient \(c\). In particular coefficient
one is impossible in such a cluster; coefficients-two
and four clusters require respectively \((k,m)=(4,2)\)
and \((5,2)\) (for four, \(m=0\) would give \(k<3\)).
Coefficient five requires \((4,1)\).
If one line traversed the shared cluster four times,
the other would have its private traversal-three cluster.
Coefficient pair \((1,5)\) is then impossible because
the mark has four total centers, at most two at the
shared cluster and only one at the private one.
For pair \((2,4)\) the mark would traverse both clusters
twice. The private line would then meet the marked conic
at least twice at its own cluster and once at the shared
intersection, also impossible.

Thus the only non-divisible configuration is
coefficients \(2,4\), with two private clusters of
length four and five, and one shared simple center.
The marked conic is tangent to both lines at their
private clusters and passes the first two centers of
each. Choose coordinates with lines \(x=0,\ y=0\),
shared point \([0:0:1]\), and mark \(xy=z^2\).
At the length-five cluster, take plane chart \(x=1\)
with transverse coordinate \(y=w\) and parameter \(z=t\).
The first three centers follow the line \(w=0\),
then the fourth diverges; the five-point condition
is ordinary jet vanishing under
\(w=c t^3+d t^4+\cdots\) to order five, with \(c\ne0\).
The length-four cluster has the corresponding three
centers following its own line. Quartics through the
clusters have on \(y=0\) only the monomial \(xz^3\)
(the first three vanishings and the shared point
remove the other terms). At \(x=1\), their terms of
order three and four under the substituted jet are
therefore
\[
         \alpha+c\beta=0,\qquad d\beta+c\gamma=0,
\]
where \(\alpha,\beta,\gamma\) are the coefficients
of \(xz^3,x^3y,x^2yz\), respectively. On the marked
conic \(w=t^2\), after removing the prescribed two
base orders, the constant and linear terms are
\(\beta\) and \(\alpha+\gamma\).
The displayed constraints make both proportional
to \(\beta\) for every quartic section. Thus the
restricted full linear system has only one-dimensional
first-jet image at this marked point; no four-section
subsystem can map it immersively to the given smooth
quartic. This contradicts the actual normalization
projection along \(C\).

Hence if the conic-mark adjoint-plane lane has at most
two positive-plane-degree exceptional images, the
marked index is three. In the lines-only case with
more components the above argument does not supply a
classification. The point of the two-line calculation
is that the numerical exceptional graph alone would
permit index nine; the actual projected quartic jet
rules it out.
