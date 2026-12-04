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
