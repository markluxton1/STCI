# Smoothing budgets and marked local cuts

Candidate proofs for review, in characteristic zero. The statements in
this note concern actual equations, not an arbitrary spectral divisor.

## Negative directions survive arbitrary bad fixed points

Let \(S\subset\mathbf P^3\) be a normal degree-\(b\) hypersurface with
isolated singularities. Write \(\mu_-(P)\) for the negative index of
the intersection form on the local Milnor fiber. Then
\[
 \sum_P\mu_-(P)\ \le\ B_b
 = b(b^2-4b+6)-3-2\binom{b-1}{3}.
\]
Work over \(\mathbf C\) by spreading out if necessary. In a small general
embedded smoothing choose pairwise disjoint Milnor balls; the perturbing
form can be chosen nonzero at every singular point. The local negative
subspaces have the same intersection pairings on the smooth fiber and
are mutually orthogonal. Their sum injects into the global intersection
space, since its pairing is negative definite. The negative index of a
smooth degree-\(b\) surface is \(h^{1,1}-1=B_b\). In particular the
contributions of the moving \(A_{m-1}\) points are \(m-1\) each even
if other points are not Du Val.
[Local Milnor intersection form](https://www.numdam.org/item/10.5802/wbln.14.pdf).

For a singleton with generically curvilinear algebra and quadric
class of order one, the
[reduced quadric pencil](sextic-pencils.md#from-the-reduced-quadric-pencil-to-a-global-budget)
has \(\alpha=4b-6-\deg E\) moving points. Thus
\[
       (m-1)(4b-6-\deg E)\le B_b
\]
**without any assumption on the fixed singularities**. In particular,
\(\deg E\ge8\) for \((6,6)\); on the higher diagonal the same bound
holds subject to the curvilinearity and quadric-order assumptions.

## A non-Du-Val point costs at least six negative directions

For isolated hypersurface surface singularities this follows from
two standard estimates. For local geometric genus \(p_g\ge2\),
[Enokizono, Theorem 3.1](https://arxiv.org/abs/1805.04999) gives
\(\sigma< -2p_g-r\), where \(r\ge1\) counts exceptional components
on the minimal resolution; equality is reserved for rational double
points. Thus \(\mu_-=\mu_+-\sigma\ge6\).
If \(p_g=1\), the germ is minimally elliptic. Its fundamental cycle
is anticanonical, and its grade \(d=-Z^2\) is at most three by the
[hypersurface embedding-dimension formula](https://archive.mpim-bonn.mpg.de/id/eprint/1796/1/preprint_1985_13.pdf#page=5).
The Steenbrink formula gives
\(\mu_-=10-d+r-b_1(\mathrm{link})\), with \(b_1(\mathrm{link})\le2p_g\);
again this is at least six.
[Steenbrink formulas, Theorems 4.18–4.22](https://www.numdam.org/item/10.5802/wbln.14.pdf).
A rational Gorenstein surface germ is Du Val, so these cover the
non-Du-Val cases.

Consequently \(\deg E=8\) is also impossible for a singleton sextic
pair. Its ten moving \(A_8\)'s spend 80 of 85 negative directions.
Any non-Du-Val point would spend at least six. If all points are
Du Val, the [existing ADE reduction](../../arguments/carriers/sextic_ade_reduction.md#the-rank-budget-and-the-surviving-row)
forces \(\ell=6,\ D_2=0,\ \deg T=7\). Then
\(\deg B_1=\deg E-(8-\ell)=6\), and each fixed point has \(T_P\)
at most its first-symbol order by the ADE local list with \(D_2=0\),
contradicting \(\deg T=7\). Hence **every singleton sextic pair has
\(\deg E\ge9\)**. The next case has only nine moving points and room
for thirteen fixed negative directions; these arguments do not yet
decide it.

## Two branches on one spectral quadric: parity with other marks

Suppose a proper \((6,6)\) CI with entire translated cycle has two
distinct quartics on a spectral quadric \(Q\), with at least one
quartic outside \(Q\). **At least one quartic outside \(Q\) has odd
weight.**

The parts of the
[one-mark ruling-pencil argument](../../results/sextic_single_spectral_quadric.md#the-ruling-pencil-of-the-actual-equations)
through ramification are unchanged: both sextic restrictions factor
by the two distinct branch equations with binary quartic remainders;
a common ruling root would be a line in the CI. Their degree-four
Wronskian is nonzero. The normal determinant is nonzero on at least
one branch, which is simple. Off the two endpoints an individual
translate is disjoint from all others, so the determinant has no
other zeros there. If both occupied branches are simple, the outside
weight is seven and the assertion holds immediately. Otherwise the
normal determinant vanishes on the nonsimple branch, so the same
connecting map and ramification bound
give orders \(14,14\) on the simple branch. These steps do not use
that all supports lie on \(Q\).

At the first endpoint use the same rank-two Weierstrass carrier over
\(k[[t,q]]\) and the same residual \(h=P+US\) as in the one-mark
proof. Here \(q=0\) is the occupied quadric, and \(t=x/z\) is a
parameter on every translate. The determinant order gives
\(\operatorname{ord}_t S(t,0)=14-3=11\). If the other branch on
\(Q\) has weight \(n\), the norm of \(h\) is, up to a unit,
\[
          q^{n-1}\prod_{j}(q-c_jt^4)^{n_j}.
\]
Indeed all other branches project isomorphically to graphs
\(q=c_jt^4\), with \(c_j\ne0\), and their contributions add if
graphs coincide. Suppose all \(n_j\) are even. The degree budget
gives \(n=8-\sum n_j\), even. Remove any common factors of \(P,S\)
along the outside graphs first: dividing \(h\) by such a factor
subtracts an even exponent from its norm and changes
\(\operatorname{ord}_t S(t,0)\) by a multiple of four. There is no
common factor \(q\). After removal, \(S\) has no height-one factor
in common with the norm: at a common factor \(S=0\) the norm is
\(P^2\), also zero, contrary to the removal. Modulo \(S\) the
norm is \(P^2\). Intersecting with \(S=0\) yields even length on
the square side, but odd length on the norm side because the
\(q\)-exponent and slice order are odd and every other contribution
is even. This is impossible. The argument does not preclude odd
outside weights or settle centered cancellation.

## Ordinary singularities and the exceptional Picard condition

At an ordinary point of multiplicity \(r\) of a surface hypersurface,
the point blowup resolves the surface and has exceptional smooth
plane curve \(D\) of degree \(r\) with normal bundle
\(\mathcal O_D(-1)\). Each smooth branch through the point meets
\(D\) once and transversely at its tangent direction \(P_i\).
If a weighted cycle \(\sum n_iC_i\) is Cartier there, its pullback
has integer exceptional coefficient \((\sum n_i)/r\) by intersection
with \(D\). Restriction of the pullback line bundle gives the
stronger equality
\[
 \mathcal O_D\!\left(\sum n_iP_i\right)
       \simeq\mathcal O_D(1)^{\otimes(\sum n_i)/r}.
\]
This is necessary, not a general Cartier criterion. At a shared
endpoint of the translates their tangent directions agree; this
particular test depends only on the total weight there and cannot
see centered cancellation. For an ordinary triple point on a
sole-support sextic, it gives
\(\mathcal O_D(9P)\simeq\mathcal O_D(3)\) on the exceptional
elliptic cubic.

On a characteristic-zero quintic in a \((5,8)\) pair with sole
support, an ordinary point of multiplicity \(r\ge3\) on the
support requires \(r\mid10\). Ordinary multiplicity five would
make the quintic a cone over a smooth plane quintic, which cannot
contain a nonplanar rational curve: projection from the vertex
extends from the normalization of the curve to the positive-genus
base and is constant. Thus no ordinary non-Du-Val point on the
support can supply the escape in this degree type. The same
argument applies at the common endpoints of the equal-weight
binomial pair in type \((5,8)\). Away from the endpoints, on just
one of its curves, the weight is five and even an ordinary node is
impossible. Nonordinary points and singularities off the support
remain a separate question.

### The ordinary triple point test is exact locally

For an ordinary triple point the exceptional \(D\) is elliptic, so the
displayed condition is also sufficient for local Cartierness. Let
\(L\) be the line bundle of the strict weighted divisor plus the
integral exceptional correction on the resolution over the local
surface. If \(L|_D\) is trivial, a nowhere-zero section on \(D\)
lifts through every thickening: the successive obstruction groups
are \(H^1(D,\mathcal O_D(n))=0\) for \(n>0\).
The exceptional-adic and maximal-ideal-adic filtrations are cofinal.
[Formal functions](https://stacks.math.columbia.edu/tag/02OC) gives
a completed section, and approximation by an actual section of the
finite module of sections gives one with the same nonzero
restriction to \(D\). Its vanishing locus misses the fiber and hence
misses a neighborhood of the fiber by properness. Thus \(L\) is
trivial there and the local generator gives the required Cartier
divisor by pushforward. The same proof works when the exceptional
curve is a smooth conic. For an ordinary point of multiplicity
higher than three, the obstruction groups in this argument need not
vanish.

On the tangent cubic of a putative singleton sextic, with \(P\) the
tangent of \(C\) and tangent-line cut \(2P+R\), the local condition is
\(3(R-P)=0\) in the elliptic group based at \(P\). This is an exact
small local test on actual tangent cones (and can be falsified by
good reduction over a number field). It does not supply a global
mate. The common feature with the inverse elliptic construction is
a test for descending a divisor, not an identification of the two
elliptic curves.


## Second pass: reserve negative directions before classifying the bad points

### Sextic singleton: the degree-nine residual gcd requires a fixed non-Du-Val point

In the globally Du Val sector, the existing ADE reduction gives
\(\ell=6,\ D_2=0,\ \deg T=7\). In each remaining marked ADE row the
root rank is at least \(2T_P\): this is immediate for \(k=1,2\) and
\(E_6\), and for \(k=3\) it is \(3c-1\ge2c\). At a moving simple
\(A_8\) the rank is eight and \(T_P=0\). Thus after setting aside the
moving contributions the fixed points must contribute at least fourteen:
\[
       B_6\ge 8(18-\deg E)+2\deg T=8(18-\deg E)+14.
\]
In particular \(\deg E\ge10\) in the globally Du Val sector. If
\(\deg E=9\), nine moving \(A_8\)'s leave only thirteen negative
directions, so at least one fixed point must be non-Du-Val.
There are at most two such points by the six-direction minimum.
This does not exclude the non-Du-Val degree-nine case; the unresolved
comparison is between its local socle defect and the Milnor form.

### A simple translate forces a singular shared endpoint on either carrier

For any proper entire translated \((a,b)\) cycle with \(a,b\ge5\),
a component \(C_i\) of weight one forces **each generator surface**
to be singular at at least one of the two shared endpoints.
Off those endpoints \(C_i\) is isolated in the support, and the
weight-one CM intersection there is the reduced smooth curve.
Both generators are therefore regular along that open curve.
If the degree-\(a\) carrier were smooth at both ends as well, its
adjunction self-intersection along \(C_i\) would be \(14-4a\).
Every other translate has intersection length at least three
with \(C_i\) at each endpoint, as they have identical two-jets there.
These are the ambient scheme-theoretic intersection lengths;
on a smooth carrier they equal local surface intersection numbers.
Restricting the actual degree-\(b\) divisor to \(C_i\) now gives
\[
   4b=14-4a+\sum_{j\ne i}n_j(C_i\cdot C_j)
      \ \ge\ 14-4a+6(ab/4-1)>4b .
\]
The strict excess is \(\tfrac32ab-4a-4b+8>0\) for \(a,b\ge5\).
No normality away from \(C_i\) is needed. This also applies when the
same-mark parity argument has a simple component; a rank-two norm
cannot be made into a smooth-at-both-ends argument on that carrier.

More generally, if a normal carrier is smooth at the shared endpoints
and is Du Val at the private singularities on \(C_i\), let \(\Delta_i\)
be the sum of the rational square corrections at those points. By
adjunction on a resolution the same equality becomes
\[
  n_i\Delta_i
  =4b-n_i(14-4a)-\sum_{j\ne i}n_j(C_i\cdot C_j).
\]
Indeed each \(C_i\) is \(\mathbf Q\)-Cartier (the marked Cartier
multiple supplies this at private points), and there are no
mixed exceptional corrections. On a sextic in a \((6,6)\) pair
write \(C_i\cdot C_j=6+d_{ij}\), where the two endpoint contact
orders are three or four. Then for a weight-two component
\(2\Delta_i=2-\sum_{j\ne i}n_jd_{ij}\).
For a \((3,2,2,2)\) weight profile the weight-three component
cannot share a cubic coefficient with any weight-two component
at either end. The three weight-two components cannot all share
one cubic coefficient at either end. Thus at least three cubic
coefficients occur at each end, and the previous endpoint incidence
test forces collinearity at both ends. This does not classify the
collinear rows or singular-endpoint rows.

### The balanced pair has a separate quintic rank obstruction

For \(C_{1,1}\) and \(C_{-1,1}\) in the \((U,V)\) notation
(the two opposite cubic coefficients), their contact is three
at each end. Suppose a normal quintic in type \((5,8)\) has the
entire cycle \(5[C_{1,1}]+5[C_{-1,1}]\) (here \(C_{U,V}\) is
subscripted by \(U,V\)), is smooth at both ends, and has only Du Val
singularities on the two curves. The preceding equality gives
\(\Delta_i=32/5\) separately on each curve. At a private singularity
the marked index divides five and is not one. By
[Jaffe's marked classification](https://arxiv.org/pdf/alg-geom/9410008)
this leaves \(A_{5h-1}^{h}\) or \(A_{5h-1}^{2h}\), with corrections
\(4h/5\) or \(6h/5\) and rank \(5h-1\ge4h\).
On each curve, summing \(h\) by the two kinds gives
\(2u+3v=16\); hence \(v\le4\), \(u+v\ge6\), and the rank
is at least 24. The private points of the two curves are disjoint,
so they already need 48 negative directions, more than 44 on a
smooth quintic. Any such normal quintic must have a singular
shared endpoint or a non-Du-Val private point.

### A sole-support normal quintic needs a non-Du-Val point on the quartic

Assume a normal quintic in type \((5,8)\) has only Du Val
singularities along the sole support \(C\), but make no assumption
off \(C\). The marked budgets in the
[existing quintic proof](../../arguments/carriers/quintic_octic_ade_cover_and_triple.md)
still hold: \(\sum\Delta_P=46/5\), \(\sum s_P=q+6\le13\), and
each local index divides ten. For the square correction, off-curve
exceptional components are disjoint from the marked strict transform
and hence do not affect its crepant adjunction even when the
resolution is not globally crepant. The symbol and index budgets
are independent of the type of an off-curve point.

The marked ADE table gives the direct local estimate
\[
      \rho_P\ge 10\Delta_P-4s_P.
\]
It suffices to test the five arithmetic base types in that table;
their right sides are \(1,4,4,5,9\), compared to ranks
\(1,4,4,9,9\), and every replacement preserves \(\Delta_P,s_P\)
while weakly decreasing rank. Hence the marked points alone
contribute at least \(46-4\cdot13=40\) negative directions.
An off-curve non-Du-Val point needs at least six more, against
the bound 44. If there are none, the existing globally ADE
exclusion applies. Thus **every sole-support normal quintic in
type \((5,8)\) must have a non-Du-Val singularity on \(C\)**.
Together with the ordinary-point test above, that marked point
cannot be ordinary. This is a narrower remaining lane, not a
normal-quintic exclusion or a restriction on nonnormal quintics.

### What the comparison does and does not transport

The transferable method is to reserve the negative directions
at controlled points using the actual marked multiplicities,
then compare the remaining capacity with a universal local
Milnor cost. It localizes the bad singularity in the quintic
and in the first unresolved sextic residual row. Neither
a Chow invariant nor an analogue of universal trace vanishing
enters the comparison.

A separate constructive diagnostic: on an elliptic octic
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


### Ordinary triple points cannot account for the degree-nine sextic row

This uses the actual socle divisor, not just the local Cartier index.
At an ordinary triple point on \(C\), its tangent \(P\) is a smooth
point on the exceptional plane cubic \(D\). The carrier first symbol
has order \(s_P=2\): the gradient of the leading cubic at the tangent
direction is nonzero. Choose \(z\) in the ideal of \(C\) with linear
form cutting \(D\) transversely at \(P\); equivalently its class
generates the saturated first quotient at \(P\). On the resolution let
\(t=0\) cut \(D\) and \(v=0\) cut the strict transform of \(C\).
Then \(z=t v\) up to a unit. Indeed the strict transform of \(z\)
contains that of \(C\), and its intersection with \(D\) is simple at
\(P\). A mate \(h\) cutting \(9C\) pulls back to \(t^3v^9\) up to a unit,
by the exceptional intersection calculation. So \((z^9/h)|_{C}\)
has order six. The
[power–socle identity](../../arguments/carriers/normal_index_socle_and_torsion.md#2026-10-14-generalization-normal-index-socle-theorem)
gives \(s_P+D_{8,P}=6\), hence \(D_{8,P}=4\) and \(T_P=2\).
The negative Milnor index is six: on this resolution the exceptional
elliptic curve has square \(-3\), local \(p_g=1\) by formal functions
and conormal positivity, and its link has \(b_1=2\). Thus the
ordinary triple has the same \((s_P,T_P,\mu_-)\) as marked \(E_6\).
No equality of earlier normal layers is asserted.

If \(\deg E=9\) there are nine moving \(A_8\)'s, leaving at most
thirteen fixed negative directions. Assume all fixed singularities
are Du Val or ordinary. Any ordinary non-Du-Val point must be triple
since its multiplicity divides nine and is at most six. The
[all-pair filtration](../../arguments/carriers/sextic_pair_reduction.md)
gives \(\ell\in\{5,6,7\}\), total first-symbol order \(\ell+10\)
and \(\deg T=4\ell-17\); the nine moving points each have \(s=1,T=0\).
The listed Du Val types and the ordinary triple all satisfy
\(\mu_-\ge 8(s-T)\). This excludes \(\ell=5\), with total budget
at least 96. For \(\ell=6\), the only marked row with
\(\mu_-<2T\) is the \(k=4\) row. Without it the fixed budget is
at least 14. With it, \(T=7\) permits only \(h=1\), consuming
\(s=4,T=6\) and rank eight; the remaining fixed points have
\(s=3,T=1\) and cost at least sixteen. For \(\ell=7\), the fixed
first-symbol and torsion totals would be \(s=8,T=11\). Only \(k=4\)
can have \(T>s\), with surplus \(2h\) and cost \(4h\) in first-symbol
order. One unit of \(h\) gives at most \(T=10\); two units would
already give \(T=12\). Neither is possible. Therefore a singleton
sextic with \(\deg E=9\) needs a **nonordinary non-Du-Val fixed point**.
The proof does not bound such a point's top-socle cost in terms of its
Milnor form. This is now the same local gap as on the normal quintic.


## Third pass: one marked blowup separates the surviving tangent cones

### Reduced irreducible tangent cone

Let \(S\) be a normal hypersurface surface germ of multiplicity \(r\)
and let \(D\) be its projectivized tangent cone. Suppose \(D\) is
a reduced integral plane curve. The point blowup \(X\to S\) is
normal near \(D\): it is a hypersurface and is regular at each
smooth point of \(D\), so its singularities over the point are
isolated. The exceptional Cartier divisor is exactly \(D\), with
\(\mathcal O_D(D)=\mathcal O_D(-1)\). In particular \(D^2=-r\).
For smooth marked branches \(C_i\), the intersection number
\(C_i'\cdot D=1\) on the blowup even if their tangent direction
is singular on \(D\): the pullback of the transverse parameter
defining \(D\) on the strict branch has order one. If the total
weighted cycle \(\sum n_i C_i\) is Cartier, write its pullback
as \(\sum n_i C_i'+\beta D\). Intersecting with \(D\) gives
\[
                   \beta=\frac{\sum n_i}{r}\in\mathbf Z.
\]
The integer condition needs no smoothness of the marked direction.
Intersection of the proper pushforward of the strict curve cycles
with a Cartier divisor suffices, even if an individual \(C_i'\)
is not Cartier.

For a sextic singleton with \(\deg E=9\), a non-Du-Val point
with such a tangent cone must have \(r=3\): \(r\mid9,\ r\le6\);
a reduced integral conic gives a node. If the marked tangent
\(P\) is smooth on the integral plane cubic, the
[ordinary triple socle calculation](#ordinary-triple-points-cannot-account-for-the-degree-nine-sextic-row)
uses only this local smoothness on the blowup and \(\beta=3\).
It gives \(s=2,T=2\) exactly. The negative index is at least six
by the general non-Du-Val bound, whether or not the cubic is
smooth elsewhere. The same three \(\ell\)-row contradictions
therefore apply. **At least one fixed non-Du-Val point must have
reducible or nonreduced tangent cone, or have its marked tangent
at a singular point of an integral cubic cone.**

For a sole-supported normal \((5,8)\) quintic, a marked
non-Du-Val point with reduced integral tangent cone would have
\(r\mid10,\ 3\le r\le5\), hence \(r=5\). Then the whole quintic
is a cone over that plane curve, and normality forces the plane
quintic to be smooth (a singular plane point would give a
singular generator line). Projection from the vertex precludes
the nonplanar rational quartic. Thus the already-forced marked
non-Du-Val point on a normal quintic must have **reducible or
nonreduced tangent cone**. This does not assume that the local
Cartier index of the marked curve is itself ten.

### Mixed correction at a common tangent

Suppose the shared marked tangent \(P\) is smooth on a reduced
integral tangent cone of degree \(r\). For branches with contact
\(k_{ij}\) in the ambient germ, blowing up their common direction
lowers their contact to \(k_{ij}-1\): after straightening a common
parameter, both transverse coordinate differences are divided
by this parameter. Since the blown-up surface is smooth near
the strict branches over the point, their contact there equals
that ambient length. In numerical pullback each branch picks up
\(D/r\). Indeed the strict transform meets \(D\) once, and on
resolving any points of the blowup away from \(P\) the pullback
of the Cartier divisor \(D\) is already orthogonal to the new
exceptionals. Thus the marked intersection at the old point
is \(k_{ij}-1+1/r\). The local correction in the adjunction
self-square is \(r-2+1/r\): the exceptional discrepancy of a point
blowup of a multiplicity-\(r\) hypersurface is \(2-r\) by ambient
adjunction, while the rational square correction is \(1/r\).
These formulas are numerical; they do not assert Cartierness
of individual branches. A smooth point is covered by \(r=1\).

For a simple component in an entire translated \((a,b)\) cycle,
\(a,b\ge5\), suppose a normal degree-\(a\) carrier has reduced
integral tangent cone and smooth marked direction at both ends,
including the possibility of a smooth end. Write \(m=ab/4\).
It is smooth along the simple component away from the endpoints.
Since each \(k_{ij}\ge3\), an endpoint with multiplicity \(r\)
contributes at least
\[
      (m-1)(2+1/r)+(r-2+1/r)=2(m-1)+r-2+m/r
\]
to its weighted adjunction equality. Hence
\[
 4b\ \ge\ 14-4a+4(m-1)+4\sqrt m-4.
\]
The right side minus \(4b\) is
\(6+ab-4a-4b+2\sqrt{ab}>0\) for \(a,b\ge5\):
\(ab-4a-4b=(a-4)(b-4)-16\ge-15\) and \(2\sqrt{ab}\ge10\).
Thus even this broader smooth-marked sector is impossible.
In particular a simple translate in a normal sextic carrier
needs a bad tangent cone or a singular marked direction at one
of the common endpoints. No centered-trace consequence follows.

For the balanced pair \(C_{1,1},C_{-1,1}\) on the quintic,
the equal weights are five and the contact is three at each end.
The same formulas show that a common node does not alter the
weighted equality relative to a smooth end: the \(1/2\) self
correction cancels the loss \(1/2\) in mutual contact. Thus the
private rank obstruction of 48 still applies if both shared
ends are smooth or ordinary nodes. A reduced integral tangent
cone at a more singular end is impossible by \(r\mid10\) and
normality of the quintic as above. So if all private points are
Du Val, at least one shared endpoint must have reducible or
nonreduced tangent cone.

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

### Singular integral tangent cubics retain the Picard test

For an integral tangent cubic \(D\), the same local Cartier test
as in the smooth cubic case is exact if the marked tangent
\(P\) is smooth on \(D\). The blowup is normal rather than
necessarily smooth along all of \(D\), but the strict branch
is a Cartier divisor near the exceptional fiber, since it only
meets it at the smooth point \(P\). Apply the same formal
trivialization argument to the Cartier divisor
\(m C'+(m/3)D\). The groups \(H^1(D,\mathcal O_D(n))\), \(n>0\),
still vanish by adjunction and Serre duality on the integral
plane cubic. Thus the criterion is again \(3\mid m\) and
\(\mathcal O_D(mP)=\mathcal O_D(m/3)\). In particular for \(m=9\)
it is the vanishing of \(3[R-P]\) for tangent cut \(2P+R\).
The normalization sequence for units gives
\(\operatorname{Pic}^0(D)=\mathbf G_m\) for a split nodal cubic
and \(\mathbf G_a\) for a cuspidal one (the two branch constants
or the first-order unit, respectively). In characteristic zero
the cuspidal case therefore requires \(R=P\), i.e. a flex.
This is an exact local Cartier test, not a global pair test;
it does not treat a singular marked direction or a reducible
tangent cone. Those are precisely the two mechanisms still
available in the sextic row.


### Reduced reducible tangent cone with smooth point blowup

Suppose \(D=\sum_i D_i\) is reduced, with at least two components
of degrees \(d_i\), and the point blowup is smooth along \(D\).
Let \(r=\sum_i d_i\). Assume all the marked branches through
the old point meet \(D\) at the same smooth direction on \(D_j\).
Here there is a closed formula for every exceptional coefficient.
The intersections of distinct \(D_i,D_k\) equal \(d_i d_k\)
by plane Bézout: at their meeting the blown-up hypersurface
equation has nonzero derivative in the exceptional parameter,
so their intersections on it are computed in the two plane
coordinates. From \(D\cdot D_i=-d_i\) the diagonal is
\(D_i^2=-d_i(r+1-d_i)\). If \(M\) is the intersection matrix,
\[
 -M=(r+1)\operatorname{diag}(d_i)-(d_id_k)_{ik},
 \qquad
 (-M)^{-1}=\frac{\operatorname{diag}(1/d_i)+\mathbf 1\mathbf 1^t}{r+1}.
\]
Multiplying the two matrices verifies the inverse directly.
The strict weighted cycle meets only \(D_j\), with total \(m\).
A Cartier total cycle must therefore have exceptional coefficients
\[
        \beta_i=\frac{m}{r+1}\quad(i\ne j),\qquad
        \beta_j=\frac{m}{r+1}\left(1+\frac1{d_j}\right).
\]
In particular \(r+1\mid m\) and \(d_j\mid m/(r+1)\).
This condition differs from \(r\mid m\) for integral tangent
cone and is not a claim of sufficiency: restriction of the
pullback line bundle to the whole reducible exceptional curve
can still detect gluing.

For a sextic singleton \(m=9\), or an entire translated sextic
cycle at a shared endpoint, the only such reduced reducible cone
has \(r=2\), i.e. two distinct lines. Smoothness of the blowup
at the line intersection means the cubic term is nonzero
on the rank-two kernel, so the singularity is \(A_2\).
Consequently a fixed non-Du-Val point in the degree-nine gcd
row cannot have a reduced reducible tangent cone with smooth
point blowup and smooth marked direction.
For a normal quintic of type \((5,8)\), sole support or the
equal balanced pair, \(m=10\) and the only such non-Du-Val row
has \(r=4\); the marked component is a line or a conic.
Nonreduced cones, singular marked directions and singular
point blowups require a separate analysis.


## Fourth pass: a discriminant norm and the simple elliptic cases

### A local double-plane Cartier test

Over \(\mathbf C\), write a completed normal rank-one-Hessian germ as
\(x^2=g(t,y)\), with squarefree \(g\), via the splitting lemma.
The projection of a smooth marked curve is immersive: its tangent
lies in \(x=0\). Straighten its projected equation to \(y=0\);
on the curve write \(x=a(t)\). If \(a=0\), the projected branch
is in the discriminant and \(y\) cuts \(2C\). At a singular point
\(C\) is not Cartier by embedding dimension, so its index is
exactly two. Otherwise \(y=0\) has two distinguished, different
lifts generically. If \(h=P+xQ\) cuts \(mC\), its norm is, after
rescaling \(h\) by the square root of a base unit,
\[
                      P^2-gQ^2=y^m .
\]
Consequently, for odd \(m\), **every normalized discriminant
branch meets the projected marked curve with even order**.
Reduce along that branch and compare orders in \(P^2=y^m\).
This is stronger than parity of the total order, which already
holds because \(g(t,0)=a(t)^2\).

For \(m=2k\), eligible signs on each discriminant branch are
\(P/y^k=\pm1\). If the signs agree, then the mark already admits
\(kC\) as Cartier. In fact \(P\pm y^k\) are coprime in the base:
a common prime would divide \(y\), but \(y\nmid P\) because the
divisor includes only one lift of \(y=0\). Thus the factorization
\((P-y^k)(P+y^k)=gQ^2\), with all of squarefree \(g\) in one
factor, gives \(P\pm y^k=2R^2,2gS^2\), in a suitable order
(absorbing units and possible signs). Then \(P=R^2+gS^2\) and
\(Q=\pm2RS\), so \(h\) is a square. The argument applies
automatically if \(g\) is irreducible. In particular a
nonramified mark at a rank-one point with irreducible
discriminant cannot be the source of an even local Cartier index
on the normal quintic. These statements about indices pass
from completion to the original local ring by faithful flatness
on the corresponding rank-one reflexive module.

The branchwise odd-index obstruction extends to a weighted
arrangement: each discriminant branch must see an even
\(\sum_i n_i I_i\), where \(I_i\) is the order of the projected
branch's equation on its normalization and projected coincident
branches are counted with their pushed-forward weights. This
formula assumes no projected support component lies in the
discriminant; the norm has precisely those projected weights.
For the two equal odd balanced weights, only discriminant
branches seeing *different* parities can obstruct. A smooth
discriminant branch transverse to the shared tangent sees both
orders one and provides no obstruction. Thus this test does not
recover centered trace or rule out the balanced pair in general.

### A degree-nine sextic residual gcd needs more than simple elliptic points

Use the three simple elliptic hypersurface
[normal forms](https://intlpress.com/site/pub/files/_fulltext/journals/ajm/2012/0016/0003/ajm-2012-0016-0003-a003.pdf#page=5).
The \(\widetilde E_6\) model is the ordinary triple point,
already contributing \((s,T,\mu_-)=(2,2,6)\).
For \(\widetilde E_7\) the double-plane discriminant is an ordinary
quartic with four distinct tangent lines. A smooth projected
curve is transverse to at least three and cannot have an odd
Cartier multiple by the norm test.

For \(\widetilde E_8\) use the weighted form
\(x^2=\prod_{i=1}^3(y-\lambda_i t^2)\) with distinct \(\lambda_i\).
An odd Cartier mark must project tangent to the common line
\(y=0\), by the norm test, and cannot be a ramification component.
On the degree-one simple elliptic resolution the chart
\(x=t^3X,\ y=t^2Y\) has exceptional elliptic curve
\(X^2=\prod(Y-\lambda_i)\), completed by \(P_\infty\).
This is the weighted blowup of weights \((3,2,1)\); the chart
\(t=0\) on the exceptional weighted sextic has a single point
at infinity, smooth and not an ambient quotient point.
The strict transform of \(t=0\) meets the exceptional curve
once there, so \(\mathcal O_D(-D)=\mathcal O_D(P_\infty)\).
The smooth mark is a graph over \(t\) and meets the exceptional
in its finite chart. Pullback of a Cartier \(mC\) requires
\(m(P-P_\infty)=0\) in the elliptic group. At a ramification
point \(P=(0,\lambda_i)\) the difference is a nonzero two-torsion
point, impossible for odd \(m\). Thus all three plane branch
intersection orders are exactly two, \(x|_C\) has order three,
and the first-symbol order is \(s=3\) (the normal \(x\) derivative
has order three and the \(y\) derivative at least four).
Choose \(z=y-y|_C(t)\). In the blowup chart \(z/t^2\) cuts
the marked strict transform transversely in the exceptional
direction, since the double cover is unramified there. A mate
cutting \(9C\) has exceptional order nine. Hence
\((z^9/h)|_C\) has order \(18-9=9\), giving \(T=3\).
The negative index is eight by the simple elliptic resolution
formula, with exceptional square \(-1,\ p_g=1,\ b_1=2\).

The two permitted elliptic rows obey \(T=s\),
\(\mu_-\ge2T\), and \(\mu_-\ge8(s-T)\).
Adding both rows to the previous three-\(\ell\) argument
does not alter any contradiction. Therefore **some fixed
non-Du-Val point in the degree-nine row is not simple
elliptic**. This leaves other minimally elliptic points
and higher geometric genus; the statement is not a
classification of all singularities of gluing type.

### Coincidence forces a length-one elliptic inverse meeting off ramification

Assume the residual curve \(D\) in a birational octic fiber
is smooth, the image residual curve is reduced, and that
full inverse support holds with \(\operatorname{length}(Z\cap E)=1\).
Thus \(Z=12P\) and the graph contact is at least thirteen.
The two ruling maps \(u,v\) have degrees six and two,
and their pair is birational onto the residual image.
The point \(P\) cannot lie over a graph endpoint by the
previous calculation. If it were ramified for \(v\),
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


## Fifth pass: a cubic-cone blowup accounts for both budgets

### A fixed point in the degree-nine sextic row has multiplicity at most three

For an isolated hypersurface surface singularity of multiplicity \(r\),
the three partial derivatives give \(\mu\ge(r-1)^3\) by the local
intersection multiplicity inequality. Steenbrink gives
\(\mu=\mu_-+2p_g\). For a non-Du-Val point,
[Enokizono's strict bound](https://arxiv.org/abs/1805.04999)
gives \(\mu_--\mu_+>2p_g+e\), with \(e\ge1\) the number of
exceptional components on the minimal resolution. Thus
\(\mu<2\mu_--e\). A fixed point at \(\deg E=9\) has
\(\mu_-\le13\), so \(r\ge4\) is impossible. A Du Val point
already has multiplicity two.

### The negative index after one blowup of a reduced cubic cone

Let a normal hypersurface germ of multiplicity three have reduced
projectivized tangent cone \(D\), a plane cubic, with \(c\) irreducible
components. Its point blowup \(X\) is normal near the exceptional
Cartier divisor \(D\), since it is regular away from the finite
singular directions of \(D\). Let \(R_i\) be the residual singularities
of \(X\) on \(D\). Then
\[
           \mu_-(S)=7+c-b_1(D)+\sum_i\mu_-(R_i),
\]
where \(b_1(D)\) is the topological first Betti number of the reduced
projective cubic. This compares Milnor forms of actual isolated
hypersurface germs; it is not a supported smoothing.

Indeed \(\mathcal O_D(-D)=\mathcal O_D(1)\) and positive twists
of \(\mathcal O_D\) have \(H^1=0\) by duality, even if \(D\) is reducible
(the dualizing sheaf is trivial and a negative twist has no
sections on any component). Formal functions gives
\(h^1(X,\mathcal O_X)=h^1(D,\mathcal O_D)=1\) over the local base.
Resolve \(X\) and use the Leray sequence for this resolution:
\(p_g(S)=1+\sum p_g(R_i)\), since \(H^2(X,\mathcal O_X)=0\)
(the fibers of the map to the affine local surface are at most
one-dimensional). Ambient adjunction gives \(K_{X/S}=-D\).
On the resolution its pullback has square \(-3\) and is orthogonal
to all exceptional classes of the resolution of \(X\).
The remaining squared canonical terms are exactly the local
terms for \(R_i\). The exceptional component count gains \(c\),
one for each component of \(D\). If further point blowups are
used to get normal crossings of the total exceptional curve,
each raises the component count by one and lowers the squared
canonical term by one.

Finally the first Betti number of the resolved exceptional divisor
over \(S\) is \(b_1(D)+\sum b_1(\mathrm{link}(R_i))\).
One way to see the equality is to collapse each connected
exceptional fiber over a residual point: the quotient recovers
\(D\), and each fiber contributes its own \(H_1\).
On a normal-crossings model \(H_2\) is spanned by components,
so the collapse is surjective on \(H_2\) of the quotient and
does not kill a fiber \(H_1\) in the long exact sequence.
Resolving points where \(X\) is smooth adds only trees.
The \(H_1\) of the resolved exceptional curve computes \(b_1\)
of the link, by the negative-definite intersection matrix.
Substitute these identities into the
[Steenbrink formula](https://www.numdam.org/item/10.5802/wbln.14.pdf),
\(\mu_-=10p_g+Z_K^2+\#\mathrm{exc}-b_1(\mathrm{link})\).

For a reduced **reducible** cubic, \(c\ge2\), all normalized components
are rational, and \(b_1(D)\le1\) (compute from the normalization
and \(\sum\delta= c\)). Its fixed point costs at least eight
before the residual singularities; hence all of them must
be Du Val in the degree-nine row. This does not yet compute
the marked exceptional coefficients when the cone is reducible
and those residual points are present.

### The degree-nine sextic obstruction eliminates all integral cubic cones

For an integral nodal cubic tangent cone the sole possible
residual point is smooth or Du Val: the node gives a rank-two
quadratic form in the two directions of the exceptional plane,
and the splitting lemma, together with isolation, gives an
\(A\)-type germ if it is singular. For an integral cuspidal cubic,
the formula above adds eight to any residual negative index.
If the residual point is not Du Val, the total is at least fourteen,
beyond thirteen. Thus in the surviving budget either type of
singular integral cubic has at worst Du Val residual singularities.

At a smooth marked direction the previous cubic calculation
applies. At a singular marked direction the residual point
*makes the blowup singular*: if the blowup were smooth there,
its singular exceptional curve would have equation in the square
of the maximal ideal and could not cut the smooth strict mark
with order one. Work in the blowup chart \(x=tX,\ y=tY\), with
\(t\) the smooth parameter of the original mark and both marks
straightened to their two normal coordinates zero. The genuine
mate pulls back as \(h=t^3h'\) since the cone is integral and
reduced and the total exceptional coefficient is three.
In particular \(h'\) cuts \(9C'\) in the residual germ. The
transformation of the first derivative is multiplication
by \(t^2\). A saturated first-quotient generator \(z\) can be
chosen to pull back to \(t z'\), with \(z'\) such a generator
in the residual germ; the saturated linear relation is unchanged
after removing the common derivative factor. Thus, using
the power–socle identity on both surfaces,
\[
 s=s'+2,\qquad
 \operatorname{ord}((z^9/h)|_C)=6+
             \operatorname{ord}((z'^9/h')|_{C'}),\qquad T=T'+2 .
\]
The negative index is at least \(6+\mu_-(R_i)\). In the
marked residual ADE table the sole row with \(\mu_-<2T'\)
is \(k=4\); this row costs at least eight before the blowup
addition, so it cannot occur here. Every new integral-cubic
row therefore obeys \(T\le s,\ \mu_-\ge2T,\ \mu_-\ge8(s-T)\).
These inequalities are exactly what the three original
\(\ell\)-row contradictions need. In particular if all fixed
singularities were either previously handled or integral-cubic
points, the degree-nine case would still be impossible.
There must instead be an unhandled fixed point on the
double-plane or the reducible/nonreduced-cubic boundary.
No general exclusion is claimed for those cones.


### Two reduced reducible cubic cones with a smooth mark

Suppose the reduced cubic cone is a transverse line and conic,
or a triangle of lines, and the mark meets a smooth direction
on one component. These are the reducible nodal cubics, for
which the formula above gives baseline eight and nine,
respectively, when \(b_1(D)=1\). At a node of \(D\), the residual
germ is \(UV+t^n=0\) in coordinates preserving the exceptional
parameter \(t\) (the parameterized Morse lemma in \(U,V\)); \(n=1\)
means smooth. Its two axes in \(t=0\) have numerical mutual
intersection \(1/n\), by pulling back to the two coordinate
axes of the cyclic cover of degree \(n\). Individually their
classes are opposite and have order \(n\). In the marked
smooth-direction case, Cartierness of the pullback therefore
requires \(n\mid(\beta_i-\beta_k)\) at each node between
exceptional components, since the strict mark does not pass
through those nodes.

Write \(w_{ik}\) for the sum of \(1/n\) over their common nodes.
Intersecting with each component of \(D\), using
\(D\cdot D_i=-d_i\), gives
\[
 d_i\beta_i=9\,\mathbf 1_{i=j}+
               \sum_{k\ne i}w_{ik}(\beta_k-\beta_i),
 \qquad \sum_i d_i\beta_i=9 .
\]
All \(\beta_i\) are positive integers; the equations show
that the maximum occurs on the marked component \(j\).
At the mark \(s=2,\ T=(7-\beta_j)/2\) by pulling back
the normal generator and the local mate. Integrality of \(T\)
from the all-pair filtration makes \(\beta_j\) odd.

For line plus conic, \(w=1/n_1+1/n_2\) and
\(n_1+n_2\le7\) by the residual Milnor budget
\((n_1-1)+(n_2-1)\le5\). In particular \(w\ge4/7>1/3\).
If the mark is on the conic, the maximum condition and
weighted sum force \((\beta_{\rm line},\beta_{\rm conic})=(1,4)\),
which gives \(w=1/3\) (and also fails the parity of the
marked coefficient). If it is on the line, the two candidates
are \((7,1),(5,2)\); the former again gives \(w=1/3\).
The latter gives \(w=4/3\) and \(n_1,n_2\in\{1,3\}\) by
the Cartier difference condition, so exactly one node has
a residual \(A_2\). The row gives \(s=2,T=1,\mu_-=10\).

For a triangle the marked maximum is strictly greater than
three, hence is five or seven. For seven, the two unmarked
coefficients would both be one. At each unmarked vertex the
equation forces its edge to the marked one to have \(n=6\),
already exceeding the residual rank allowance of four.
Thus \(\beta_j=5,\ s=2,\ T=1\), with \(\mu_-\ge9\).
Both reducible rows satisfy the same three inequalities as
the integral rows and do not account for the degree-nine
escape. This uses neither an assumption that the blowup is
everywhere smooth nor a classification of reducible cubics
with non-nodal crossings. Marks at crossings, non-nodal
reducible cones and nonreduced tangent cones are not treated.


## Sixth pass: the combined Cartier class at a marked node

At a node of a reduced cubic tangent cone, let the residual model
be \(UV=t^n\) with \(n\ge2\). The strict smooth marked curve \(C'\)
is a graph over \(t\), of orders \(p,q>0\) in \(U,V\), with
\(p+q=n\). Denote the two exceptional axes by
\(D_U=(U,t)\), \(D_V=(V,t)\), and their coefficients in the pullback
of the genuine mate by \(a,b\). The actual marked Cartier condition
is not that \(9C'\) be Cartier. In fact
\[
 \operatorname{div}(U-U|_{C'}(t))=C'+pD_U,\quad
 \operatorname{div}(U)=nD_U,\quad \operatorname{div}(t)=D_U+D_V .
\]
Thus the combined condition is
\(n\mid a-b-9p\). The rational intersections of \(C'\) with the axes
are \(p/n,q/n\), by restricting \(\operatorname{div}(U)\) and
\(\operatorname{div}(V)\) to \(C'\). At unmarked nodes the old
difference-divisibility and conductance \(1/n\) still hold.

After interchanging \(U,V\) if needed, take \(p\le q\), and write
\(j=(a-b-9p)/n\). The mate is a unit times
\((U-U|_{C'})^9 U^j t^b\), by the displayed divisors and normality;
the expression is in the fraction field and the divisor is
effective. The first-quotient generator downstairs pulls back as
\(z=t(U-U|_{C'})\), up to a choice of representative of its saturated
linear class. Indeed the \(U\) direction is the free one after
saturating the residual first relation, as the \(V\) coefficient
has smaller order \(p\). The coordinate changes to split the node
preserve \(t\); a residual germ function vanishing on \(C'\) has a
linear normal part along \(C'\) with coefficients in \(t\), giving
the claimed lift for this linear class. Higher-normal terms have no
effect on the quotient \(z^9/h\) restricted to \(C\) in the generic
transverse DVR. Hence
\[
                s=2+p,\qquad 2T=9-b-jp-s .
\]
Equations with \(p>q\) are read with the two axial labels reversed.
This computes the socle from the whole Cartier divisor rather than
an assumed Cartier multiple of the strict mark alone.

### Nodal reducible cubic cones are exhausted in the degree-nine row

First let the marked crossing join a line of coefficient \(a\)
and a conic of coefficient \(b\). At their other crossing
write \(k\) for the residual parameter (\(k=1\) means smooth).
The budget is \(n+k\le7\), and the equations are
\[
    a+2b=9,\qquad
    na=9p+(1+n/k)(b-a),\qquad k\mid b-a .
\]
Here the labels \(U,V\) are assigned to line, conic before
possibly reversing them for the socle formula. Positivity gives
\(1\le b\le4\). For \(b=1\), the right side is at most
\(9(n-1)-6(1+n/k)\), less than \(7n\) for \(n\le6\).
For \(b=4\), \(k\mid3\) gives
\(9p=n-3-3n/k\le0\). At \(b=2\), \(k=1\) would give
\(9p=8n+3>9(n-1)\); \(k=3\) forces \((n,p)=(4,3)\).
At \(b=3\), \(n=3p\), leaving \((n,p)=(3,1),(6,2)\).
The three possibilities give \((s,T)=(3,2),(3,3),(4,4)\)
respectively, with negative indices at least thirteen, ten
and thirteen. They all obey the three inequalities used in the
global \(\ell\)-rows.

Next let the cone be a triangle. Let \(a,b\) be the coefficients
of the two lines at the marked crossing, and \(c\) the third.
Let \(k,l\) be the parameters at its crossings with those two
lines. Then
\[
 a+b+c=9,\quad c=(a-c)/k+(b-c)/l,\quad
 n+k+l\le7.
\]
Both fractions in the second equation are integers by unmarked
Cartierness. Positivity forces \(c\le2\): if \(a,b\ge c\)
then \(c\le9-3c\); if \(a<c\) (or \(b<c\)), then
\(c<b-c<9-2c\). For \(c=1\) the two nonnegative integer
fractions must be zero and one, forcing parameters at least
\(1,6\) on those edges. For \(c=2\), the positive pairs
\(a+b=7\), up to reversal, are \((1,6),(2,5),(3,4)\);
only \((3,4)\) works, with \(k=1,l=2\).
Then \(n\le4\) and the first marked-line equation is
\(3n=9p+1-n\), which has no solution. Thus the triangle
has no marked-crossing row. Together with the preceding
smooth-mark calculation, **none of the reduced nodal
reducible cubic cones accounts for the degree-nine escape**.
The remaining cubic types have non-nodal crossings or
nonreduced cone.

### What a crossing can distinguish in a weighted arrangement

The same identities replace \(9p\) by \(\sum n_i p_i\) in the
Cartier congruence, and distribute the marked source to the two
axes according to \(\sum n_i p_i/n\) and \(\sum n_i q_i/n\).
For two strict graph branches, evaluated in the residual surface,
the local numerical intersection is
\[
 \operatorname{ord}_t(U_i-U_j)-p_ip_j/n,
\]
provided their \(U\)-graphs differ. This follows by restricting
the Cartier function \(U-U_i(t)\) to the other branch and
subtracting \(p_iD_U\). It can be used for different branch
contact orders without asserting that either branch is Cartier.

Translates at a shared endpoint already have at least
second-order contact in the two normal coordinates of this
blowup chart. Their first jets therefore agree, also after
splitting the node by changes preserving \(t\).
If \(n\le4\), the alternatives for \((p_i,q_i)\) are determined
by which of the \(U,V\) first derivatives are nonzero; for
\(n=4\) both can vanish only in the \((2,2)\) case.
Thus in those small nodes the Cartier charge still sees
only total weight, not how it is distributed among the translates.
For \(n=5,6\) the distribution can matter; if the original
contact was at least four, the second jets in the blowup also
agree, and these parameters still cannot distinguish them.
This isolates where an endpoint correction can actually
give finer information than the total, but does not turn it
into a global statement about spectral moments.


### Nonreduced cubic cones are impossible if the first blowup is normal

The cubic-cone Milnor formula holds with a nonreduced plane
cubic \(D\) whenever the first blowup is normal. In the proof,
\(c\) counts *reduced* components, \(b_1(D)\) is topological,
and \(D\) itself is the full Cartier exceptional divisor in
the adjunction and conormal computations. Even for a nonreduced
plane cubic \(H^1(\mathcal O_D(k))=0\) for \(k>0\), by the
plane hypersurface sequence. Thus the baseline is eight for
a triple line and nine for a double line plus another line.
All residual singularities in the degree-nine row are then
Du Val, with total residual ranks at most five or four.

Write the original equation as \(F_3+F_4+\cdots\), and let
\(L\) be the repeated line. Normality of the blowup requires
\(F_4|_L\not\equiv0\), since in an exceptional chart its equation
is \(F_3+tF_4+\cdots\) and the gradient otherwise vanishes
along \(L\). The four zeros of \(F_4|_L\) count multiplicity.
A simple zero gives an \(A_2\) at a triple line and an \(A_1\)
at a double line away from the other line: the quadratic
part splits \(t\) against the coordinate along the line at
that zero, leaving the transverse cube or square. For a
multiple zero, perturb \(F_4|_L\) to split its roots locally.
The sum of the Milnor numbers of the resulting isolated
points is at most the original local Milnor number, by
conservation of number for the gradient. This is a local
perturbation of the equation of the blowup; no supported
global smoothing is being claimed. Consequently the triple
line costs at least eight residual directions, impossible.

For a double line \(L\) and a line \(M\), the four roots
already cost at least four residual directions. If \(F_4\)
vanishes at \(L\cap M\), keep one of those roots there while
splitting the others in a perturbation. At the crossing
one then has the cubic \(u^2v\) on \(t=0\), and quadratic
part \(t(\alpha u+\beta v+\gamma t)\), with generic
\(\alpha,\beta\ne0\). The restriction of \(u^2v\) to the
rank-two Hessian kernel is a nonzero cube, giving \(A_2\)
instead of \(A_1\). Hence at least five residual directions
would be needed. In the only remaining case \(F_4\) is nonzero
at the crossing, so the blowup is smooth there and \(L\cdot M=1\).
Because \(D=2L+M\) and \(D\cdot L=D\cdot M=-1\), the
numerical self-squares on the normal blowup are \(-1,-3\).

A smooth strict mark cannot meet the crossing (the exceptional
parameter has order at least three there), or any smooth point
of the blowup on the repeated line away from the crossing.
If it meets \(M\) away from \(L\), its numerical intersections
with \((L,M)\) are \((0,1)\); if it meets \(L\) away from \(M\)
at a residual point, they are \((1/2,0)\), since \(t\) cuts
\(2L\) there and has order one along the mark. For the actual
Cartier pullback \(9C'+aL+bM\), the equations in the first
case are \(-a+b=0,\ a-3b+9=0\), and in the second
\(-a+b+9/2=0,\ a-3b=0\). They force \(b=9/2\) or \(9/4\),
respectively. Neither is integral. Thus the nonreduced
cubic escape, if present, needs a **nonnormal point blowup**.
This argument does not apply to a nonnormal blowup or
to a nonreduced quadric cone.


### Weighted gradient cost rules out the nonnormal blowup as well

If the degree-three tangent cone is nonreduced and the blowup
is nonnormal, \(F_4\) vanishes identically on the repeated line.
Indeed the original isolated singularity has an isomorphic
blowup off its exceptional divisor, and on that divisor the
only possible generic singular direction is along the repeated
line; the blowup is a hypersurface, hence \(S_2\).

Use coordinates \(u,v,w\) with repeated line \(u=0\) in the
exceptional plane, so \(u\) divides \(F_4\). For any choice of
positive integer weights \(w_i\), if \(\operatorname{wt}(F)\ge d\),
the isolated gradient algebra satisfies
\[
                 \mu\ \ge\ \frac{\prod_i(d-w_i)}{\prod_i w_i}
\]
when \(d>w_i\). To see this directly, make the finite flat
substitution \(x_i=X_i^{w_i}\) **in the three already-formed
partial derivatives**, so each acquires ordinary order at
least \(d-w_i\). The length of their quotient is multiplied
by \(\prod_i w_i\). The ordinary local intersection multiplicity
inequality gives the claimed bound.

For a triple line \(F_3=u^3\), use weights \((3,2,2)\) and
\(d=9\). For a double line and another line \(F_3=u^2v\),
use weights \((2,1,1)\) and \(d=5\). In the first case
\(\mu\ge 49/2\), in the second \(\mu\ge24\).
The strict signature estimate already gives \(\mu\le24\)
at a fixed point in the degree-nine row with \(\mu_-\le13\).
Even \(\mu=24\) is impossible: \(\mu-\mu_-=2p_g\)
would make \(\mu_-\) even and hence at most twelve,
contradicting \(\mu<2\mu_- -e\).
Together with the normal-blowup argument this **eliminates
all nonreduced cubic tangent cones at the fixed points in
the degree-nine row**. Reduced non-nodal reducible cubics
and the remaining double planes are outside this argument.


## Seventh pass: finish the multiplicity-three boundary

The two remaining reduced cubic cones are a line tangent to a
conic and three concurrent lines. The Milnor blowup identity
gives baselines nine and ten, respectively, so the residual
singularity at the unique crossing must be Du Val of rank at most
four or three. If the blowup is smooth at the crossing, a smooth
strict mark cannot pass through the singular exceptional divisor
there; for a mark elsewhere the smooth-blowup divisibility
\(4\mid9\) already fails. We therefore keep the actual residual
intersection matrices and do not replace the mixed Cartier class
by a separately Cartier marked branch.

### Three concurrent lines

The residual quadratic form vanishes on the plane \(t=0\), so its
rank is at most two. Rank one or zero gives Milnor number at least
four by the splitting lemma and the gradient bound, beyond the
residual budget. Thus the point has type \(A_{n-1}\), \(n=3,4\).
Choose \(XY=z^n\) with linear term of \(X\) proportional to \(t\).
The other linear factor is \(Y\), and the kernel is their common
line in the exceptional plane. For \(n=3\) the kernel is not one
of the three reduced lines: the cubic restricted to it is nonzero.
For \(n=4\) exactly one line is the kernel. Choose the linear
part of \(z\) generically off the finitely many tangents; this
can be done by shifts by \(X,Y\) and compensation in the other
factor of \(XY=z^n\), without changing their linear factors.

The lines not in the kernel have \(Y\)-order one and
\(X\)-order \(n-1\). Write them as \(z=f_i(Y)\).
The divisor of \(z-f_i(Y)\) is \(D_i+(Y,z)\);
the axis \((Y,z)\) has numerical intersection
\(\operatorname{ord}_C(Y)/n\) with any nonaxial \(C\).
For two of these lines the order of the difference of
graphs is one, giving mutual intersection \(1-1/n\).
For \(n=4\) the kernel line has orders \(2,2\), giving
mutual intersection \(1/2\) with each other line. A mark at
the crossing has \(X\)-order one, \(Y\)-order \(n-1\)
with the generic choice of \(z\). Its intersection with
each nonkernel line is \(1/n\); in the \(n=4\) case it
intersects the kernel line with number \(1/2\), since
the sum against all three lines is \(\operatorname{ord}_C(t)=1\).

Write \(M\) for the numerical intersection matrix of
the exceptional lines. The row sums of \(-M\) are one
because \(D\cdot D_i=-1\); its off-diagonal entries are
minus the mutual intersections just computed.
For \(n=3\) it is \(3I-\tfrac23J\), with \(J\) the all-ones
matrix. At a smooth marked direction the coefficient vector
is \((5,2,2)\) up to permutation and gives \((s,T)=(2,1)\).
At the crossing the input to the system is \((3,3,3)\),
so all coefficients are three. Dividing the actual mate
by \(t^3\) gives a Cartier \(9C'\) on \(A_2\), with
\(s'=T'=1\); thus \(s=T=3\) at the original point.
Both rows cost twelve and meet the three existing inequalities.

For \(n=4\), let \(c\) be the kernel-line coefficient and
\(a,b\) the other two. If the mark is at the crossing,
symmetry gives \(a=b\); the equations are
\(3a/2-c/2=9/4,\ 2c-a=9/2\), so \(c=18/5\).
At a smooth direction on the kernel line the equations give
\(c=27/5\). At a smooth direction on another line the
kernel equation gives \(a+b=4c\), and the sum of all
coefficients is nine, so \(c=9/5\).
None of these is integral. This exhausts the concurrent cone
in the fixed budget.

### A tangent line and conic

On the exceptional plane the crossing is an ordinary tacnode,
locally \(u^2-v^4=0\) after analytic coordinates in that plane.
The residual Du Val possibilities and the mutual numerical
intersection \(w\) of the line and conic are as follows.

- For \(A_1\), its ordinary point blowup resolves it. The two
  tangent branches meet the same exceptional conic direction,
  with strict-transform contact one, down from two. The
  fractional correction is \(1/2\), so \(w=3/2\). A mark at
  the crossing has tangent direction distinct from theirs
  (its \(t\)-derivative is nonzero), so each of its two axial
  intersections is \(1/2\).
- For rank two, the Hessian kernel is the common tangent
  (the \(v\)-direction). Split in the other two directions
  with parameter \(z=v\), to obtain \(XY=z^n\). The two axial
  branches are graphs over \(z\). Their \(X,Y\) orders are at
  least two, so \(n=4\) or \(5\). Their difference of graphs
  has order two in either coordinate: the linear factors of
  the nondegenerate rank-two quadratic are both nonzero in
  the \(u\)-direction, as the quadratic restricts to \(u^2\)
  on \(t=0\). If their \(X\)-orders are \(p_1,p_2\), restricting
  \(X-X_i(z)\) to the other branch gives
  \(w=2-p_1p_2/n\); the same expression with \(n-p_i\)
  implies \(p_1+p_2=n\). Hence \(w=1\) for \(n=4\) and
  \(w=4/5\) for \(n=5\). At a crossing mark, one of \(X,Y\)
  has order one because \(t\) does. Restricting its difference
  of graphs with each exceptional branch shows that the
  source fraction at either component is \(1/2\) for \(n=4\),
  or \(2/5,3/5\) for \(n=5\).
- The only rank-one row in budget is \(D_4\).
  Write it as a double plane by splitting the \(u\)-square,
  keeping \(t,v\) as parameters. Its discriminant has an
  ordinary triple point, and the line \(t=0\) has contact
  orders \(2,1,1\), because the discriminant restricted to it
  has order four. On the first blowup of \(D_4\), the
  exceptional double line has one residual \(A_1\) over
  each of the three discriminant tangents: in a chart the
  equation is \(U^2=\tau(g_3+\tau g_4+\cdots)\) with
  \(g_3\) having a simple root at each such direction.
  Resolving the three nodes gives the central curve and three
  arms of the \(D_4\) diagram. The two strict lifts of \(t=0\)
  meet the same arm at two distinct points (their \(U\)-slopes
  are opposite nonzero slopes at that node). Thus their
  mutual intersection is the diagonal entry \(1\) of the
  inverse \(D_4\) Cartan matrix, with no strict intersection.
  A mark with \(t\)-derivative nonzero cannot use this arm.
  It must use one of the two other arms, as at other
  directions the exceptional parameter cuts the reduced
  central curve twice. The off-diagonal arm correction is
  \(1/2\), giving source fraction \(1/2\) to either component.

Let \(a,b\) be the exceptional coefficients of the line and
conic. The numerical system is always
\(a+2b=9,\ a+w(a-b)=9u\), where \(u\) is the source fraction
at the line, including \(u=0,1\) for smooth directions.
For \(w=3/2\) it gives \(45-13b=18u\), with
\(u=0,1,1/2\). For \(w=1\) it gives \(18-5b=9u\) with
the same fractions. For \(w=4/5\) it gives
\(81-22b=45u\) with \(u=0,1,2/5,3/5\).
None gives integer \(b\), so the tacnodal cone is impossible.

The preceding sections now cover every multiplicity-three
fixed point in the degree-nine sextic row. Cubic points may
occur individually among the admissible rows, but they
cannot supply the missing local contribution. Therefore
**some fixed point must be a multiplicity-two non-Du-Val
double plane beyond the simple elliptic cases**. This does not
claim that there are no cubic points on the pencil member.


### What the last two cubic shapes see in an arrangement

The source columns computed here apply to each smooth strict
branch. At common tangent endpoints the strict translates have
the same first jet after one blowup. Consequently in the
concurrent \(A_2,A_3\) and tacnodal \(A_1,A_3,D_4\) residual
models, the source into the exceptional intersection system
is a fixed vector times total weight. In the tacnodal \(A_4\)
model there are two source columns, but they are distinguished
by which linear isotropic factor of the residual Hessian has
nonzero derivative. The common first jet chooses the same
column for all translates. Hence these particular mixed
Cartier budgets do not detect a balanced partition or the
weighted center. A difference would have to enter through
strict mutual contact or through another residual cone, not
through these source columns.

For the remaining rank-one double plane in the singleton,
the norm also directly expresses the top socle. After
straightening \(C\) to \(y=0,\ x=a(t)\), write a normalized
mate \(h=P+xQ\) with norm \(y^9\).
Let \(A=\operatorname{ord}_t(a)\), \(B=\operatorname{ord}_t(g_y(t,0))\)
and \(L=\operatorname{ord}_t(Q(t,0))\), allowing \(B=\infty\).
The first symbol is \(s=\min(A,B)\). On the generic smooth
transverse germ, \(y^9/h=h^\iota\), whose value on the marked
curve is \(-2aQ\). If \(B<A\), the quotient of the \(x-a\)
first class by the \(y\) first class is \(g_y/(2a)\);
otherwise \(y\) itself generates the saturated quotient.
The power–socle identity therefore gives
\[
                 2T=A+L+9\min(0,B-A)-s.
\]
This is an exact reformulation of the marked invariant in a
rank-two norm equation; it is not yet a bound on \(L\).
The branchwise parity condition alone does not bound \(T\).


## Eighth pass: the remaining double plane has a cubic discriminant

Let \(x^2=g(t,y)\) be the fixed double plane, and let
\(\nu=\operatorname{mult}_0(g)\). Blow up the **plane base**
at its origin, with exceptional line \(E_b\) and strict
discriminant \(g'\), then take the normalized double cover
\(X\) over this blowup. In a chart with exceptional parameter
\(t\), write \(x=t^k X_1\), \(k=\lfloor\nu/2\rfloor\).
The new equation is \(X_1^2=t^\epsilon g'\),
\(\epsilon=\nu-2k\), so the blowup cover is normal.
Write \(D=\eta^*E_b\) for the full exceptional Cartier divisor
and \(D_{\mathrm{red}}\) for its underlying curve.
This is not the ordinary point blowup of the surface.

Here the same Milnor-form calculation works with an explicit
genus term. The trace decomposition of the new double cover
over the plane blowup \(B\) is
\(\eta_*\mathcal O_X=\mathcal O_B\oplus\mathcal O_B(kE_b)\).
For \(k=2\) the second summand has \(H^1\) of dimension one
(use the two exceptional quotients \(\mathcal O_{\mathbf P^1}(-1)\)
and \(\mathcal O_{\mathbf P^1}(-2)\)); the first has no \(H^1\).
Thus the old \(p_g\) is one plus the residual genera.
The relative canonical divisor is \((1-k)D\), either by
the double-cover branch formula or by pulling back the
residue \(dt\wedge dy/(2x)\) in a blowup chart.
Since \(D^2=-2\), its square for \(k=2\) is \(-2\).
Resolving any residual singularities adds their local
canonical terms orthogonally, and the link Betti-number
difference is \(b_1(D_{\mathrm{red}})\) by the same collapse
argument as for a cubic cone. Hence for \(\nu=4,5\),
\[
   \mu_-(S)=8+c-b_1(D_{\mathrm{red}})
                   +\sum_R\mu_-(R),
\]
where \(c\) counts reduced exceptional components and \(R\)
the residual points of the normalized plane blowup.

The degree-nine fixed budget first gives \(\nu\le5\) from
\(\mu(g)=\mu(S)\le23\) and \(\mu(g)\ge(\nu-1)^2\).
The double plane is Du Val for \(\nu\le2\), so consider
\(\nu=5,4\).

### Multiplicity five is too expensive

The exceptional curve of the cover is a double rational
line, so the baseline is nine and the residual budget
at most four. In particular every residual point is Du Val.
At a root of multiplicity \(j\) of the initial quintic
on \(E_b\), the local plane branch curve of the residual
double plane is \(t g'=0\), with
\(I(t,g')=j\). The plane Milnor addition formula gives
\(\mu(tg')=\mu(g')+2j-1\ge2j-1\), allowing \(\mu(g')=0\)
at a smooth point. Over all roots this consumes at least
\(10-\#\mathrm{roots}\ge5\) residual directions, contrary
to the budget.

### Multiplicity four violates the mixed Cartier condition

By the odd norm test, any discriminant branch transverse in
direction to the projected smooth mark must have even
multiplicity (its intersection with that mark is its
multiplicity). Thus the total quartic tangent multiplicity
is even in every direction other than the marked direction,
and it is even there as well because the total is four.
The initial quartic is a square. The new exceptional divisor
is the sum of two rational sections \(D_++D_-\) meeting over
its root directions. Each has \(D\cdot D_i=-1\).
There are either two doubled directions (baseline nine,
residual budget four), or one quadruple direction (baseline
ten, residual budget three). All residual points are Du Val.

Write \(w=D_+\cdot D_-\), and let \(u\) be the intersection
of the strict mark with \(D_+\). If \(a,b\) are the
exceptional coefficients in the genuine Cartier pullback,
\[
              a+b=9,\qquad a+w(a-b)=9u.
\]
Here the strict mark meets the full exceptional Cartier divisor
once because its projection is smooth over the parameter of
the plane blowup. In a smooth direction of \(D\), \(u=0\) or
\(1\). In the two-direction case the residual parameters
are \(n,k\) (model \(UV=t^n\) or \(t^k\) preserving \(t\)),
with \(n+k\le6\) and \(w=1/n+1/k\). If the mark is smooth
on \(D\), label it on the positive section. Then
\(1\le b\le4\) and \(w=b/(9-2b)\); in the range
\(2/3\le w\le2\) only \(b=3,w=1\) is possible.
It would have \(n=k=2\), but the unmarked crossing
congruence fails for \(a-b=3\).

At a marked crossing of this two-direction case, the source
is \(u=p/n\), \(0<p<n\), and at the other crossing
\(k\mid d=a-b\). The odd integer \(d\), with \(|d|\le7\),
satisfies
\[
             (nk+2k+2n)d=9k(2p-n).
\]
Consequently \(k\) is odd, hence one or three.
For \(k=1\), \(n=2,3,4,5\) gives respectively
\(3n+2=8,11,14,17\), none dividing a nonzero admissible
\(9(2p-n)\). For \(k=3\), the choices \(n=2,3\) give
zero or \(\pm9\) on the right after dividing by \(k\),
while \(d\ne0\) and the left coefficient is at least sixteen.
Thus no two-direction case survives.

At the unique quadruple direction the exceptional section
is tacnodal. The preceding tacnode calculation with
residual budget three gives \(A_1\) or \(A_3\), with
\(w=3/2\) or \(1\) respectively. A marked crossing has
\(u=1/2\) in either case, forcing \(a=b=9/2\).
At a smooth direction, only \(w=1,\ b=3\) is numerically
possible as before. In \(A_3\) the two axial branches each
have class of order two (their axial orders are \(2,2\)),
so unmarked Cartierness requires \(a-b\) even, contrary
to \(a-b=3\).

We conclude that the required multiplicity-two fixed point
in the degree-nine sextic row is a double plane with
**multiplicity-three discriminant**. Branchwise parity
further limits the tangent directions to a triple
direction at the mark or a simple direction at the
mark and a doubled direction elsewhere. It does not
yet decide either cubic-discriminant case.


### A simple marked direction of the cubic discriminant is also impossible

In the multiplicity-three case use \(x=tX_1\) over the plane
blowup, so the equation is \(X_1^2=tg'\) and the full
exceptional fiber is \(2L\). The reduced \(L\) is rational,
\(L^2=-1/2\) numerically, and the strict mark meets \(L\)
with number \(1/2\) since the exceptional parameter on the
smooth mark has order one. Therefore the genuine mate pulls
back with divisor \(9C'+9L\).

If the marked direction is a simple root of the cubic, then
\(g'_Y\) is a unit there (where \(Y=y/t\)); the residual
point is \(A_1\) with coordinates \((t,g',X_1)\).
Write \(a'(t)=a(t)/t\); it has order at least one by
branchwise parity (the contact with a tangent smooth
discriminant branch is even and at least four for the
total cubic). In the residual local ring
\(X_1-a'(t)\) cuts \(C'+L\): on \(t\ne0\) use
\(g'_Y\) a unit, and at generic \(L\) the exceptional
orders of \(X_1,t\) are one and two.
The pulled-back mate is therefore a unit times
\((X_1-a')^9\) at the mark. Downstairs \(g_y|_C\) has
order two (this is the simple-root condition), and
\(a\) has order at least two. Thus the first-symbol
order is \(s=2\), and \(x-a(t)\) generates the
saturated first quotient. Its pullback is
\(t(X_1-a')\). The order of the power–socle ratio
is nine, so \(2T=9-2=7\), impossible for the actual
integral divisor \(T\). The argument uses the mixed
Cartier divisor, not Cartierness of \(9C'\) separately.
Consequently the remaining cubic discriminant has one
**triple tangent direction, the marked tangent**.


## Ninth pass: the remaining double plane also fits the old inequalities

The sole double-plane discriminant still unaccounted for has
multiplicity three and unique (marked) tangent. By Weierstrass
preparation, absorbing the unit into \(x^2\), and by a shift in
\(y\), write
\[
         x^2=y^3+b(t)y+c(t),
 \qquad \operatorname{ord} b\ge3,\quad \operatorname{ord} c\ge4 .
\]
The projected mark is now a graph \(y=f(t)\) of order at least
two. If \(\operatorname{ord}c=4\), the weighted leading
form is \(E_6\). If \(\operatorname{ord}b=3\) and
\(\operatorname{ord}c\ge5\), it is \(E_7\). In the remaining
case \(\operatorname{ord}c=5,\ \operatorname{ord}b\ge4\),
it is \(E_8\). In each case the omitted terms have strictly
larger weights in the corresponding simple hypersurface
normal form, hence do not change its Du Val type. Thus an
unhandled point has \(\operatorname{ord}b\ge4\), \(\operatorname{ord}c\ge6\).

Now take the weighted blowup of weights \((3,2,1)\) on
\((x,y,t)\). On the chart containing the strict mark set
\(x=t^3X,\ y=t^2Y\). The exceptional weighted curve is the
integral Weierstrass cubic
\[
              D:\quad X^2=Y^3+b_4Y+c_6
\]
completed by a single smooth point \(P_\infty\). The ambient
weighted quotient points are off \(D\): at infinity \(X,Y\)
are both nonzero and their weights are coprime. The curve
is smooth at infinity, and the weight-one coordinate \(t\)
cuts it simply at \(P_\infty\). Hence the exceptional
conormal is \(\mathcal O_D(P_\infty)\), with \(D^2=-1\).
The transform is normal near \(D\) since it is a hypersurface
there and is smooth at all smooth points of \(D\). In the
displayed chart the canonical residue \(dt\,dy/(2x)\)
acquires factor \(t^{-1}\), so the relative canonical
divisor is \(-D\).

The earlier blowup calculation now gives
\(\mu_-(S)=10-b_1(D)+\sum_R\mu_-(R)\): the added geometric
genus is one by formal functions (positive degree twists
on the integral genus-one curve have \(H^1=0\)); the relative
canonical square is \(-1\); and the component count gains one.
The topological Betti-number difference is \(b_1(D)\) as
before. If \(D\) is smooth the point is simple elliptic.
If \(D\) is nodal, the sole possible residual point has at
most four negative directions and is Du Val; its quadratic
form has rank at least two, from the node in \(X,Y\).
If \(D\) is cuspidal it has at most three negative directions,
also Du Val. In either case the residual points are \(A\)-type.

The strict mark meets \(D\) once in the finite chart, with
\(t\) still its parameter. The pullback divisor of the
actual mate is \(9C'+9D\). Locally at the mark \(h/t^9\)
therefore cuts \(9C'\). If the mark meets a smooth point
\(P\) on \(D\), it cannot have \(X(P)=0\):
such a point is a smooth Weierstrass ramification point,
with \(2(P-P_\infty)\sim0\) by the function \(Y-Y(P)\).
The class is nonzero (a function with the sole simple pole
\(P_\infty\) would make the integral arithmetic-genus-one
cubic isomorphic to \(\mathbf P^1\)). But \(9C\) Cartier
requires \(9(P-P_\infty)\sim0\) by restriction of the
pullback to \(D\). This works also for the singular integral
cubic. Thus at a smooth mark \(X(P)\ne0\), the first symbol
has order three, and \(y-f(t)\) lifts as \(t^2\) times a
first-quotient generator upstairs. The ratio
\(((y-f(t))^9/h)|_C\) then has order \(18-9=9\).
This gives \((s,T)=(3,3)\).

If the mark is at the singular point of \(D\), the transform
is singular there (a smooth surface cannot cut its singular
exceptional divisor to order one on a smooth strict branch).
The residual marked index divides nine, because \(h/t^9\)
really cuts \(9C'\). The low-rank \(A\)-type list consequently
leaves only \(A_2\), whose marked values are \(s'=T'=1\).
It matters that this row is seen in the \(Y\) first-quotient
slot, as the two normal coordinates have different weights.

- At a **node** of \(D\), use the parameterized Morse lemma
  in \(Y\) to write the residual model \(X^2-V^2=t^3\)
  up to a unit on the right, with \(\partial V/\partial Y\)
  a unit. On the strict mark both \(X,V\) have order one:
  the two factors have orders one and two. Thus the
  first derivative in \(X\) has minimal order and the
  \(Y\) class generates the saturated quotient.
- At a **cusp** of \(D\), the rank-two Hessian of \(A_2\)
  consists of the \(X^2\) term and a nonzero \(t^2\) term
  (a \(tY\) term would give rank three, and there is no
  \(Y^2\) on \(D\)). Along the strict mark \(X\) has order
  one, whereas the \(Y\) derivative has order at least two.
  Again the \(Y\) class is the required generator.

Consequently the old first symbol has order \(3+s'=4\)
(the \(X\) derivative has the factor \(t^3\), the \(Y\)
derivative \(t^4\)). The old quotient generator \(y-f(t)\)
lifts to \(t^2(Y-f(t)/t^2)\), and the exponent in \(h\)
is nine. Thus the order of the old power–socle ratio is
\(18-9+s'+2T'=12\), giving \((s,T)=(4,4)\).
The negative index is at least eleven in the nodal case
and twelve in the cuspidal one.

All new rows have \(T=s\), \(\mu_-\ge2T\), and
\(\mu_-\ge8(s-T)\). They therefore do not provide the
missing contribution in any of the three original
\(\ell\)-row contradictions. Combined with the ordinary
cubic, simple elliptic, reduced and nonreduced cone,
and discriminant analyses above, this removes the
degree-nine gcd row altogether. In particular, for a
hypothetical **characteristic-zero singleton \((6,6)\) pair
on the fixed quartic, \(\deg E\ge10\)** without making a
Du Val assumption on the pencil. This is a bound on the
quadric residual gcd of actual equations, not a proof of
nonexistence of the remaining degree-ten-or-higher cases.
