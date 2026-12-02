# The two rulings and actual carriers smooth or nodal along the support

Work over an algebraically closed field of characteristic zero. Let distinct
smooth integral curves \(C_1,\ldots,C_r\) lie on one smooth quadric \(Q\), all of
bidegree \((u,v)\) in the same ruling order, with \(0<u<v\). Suppose an
integral degree-\(a\) surface \(S=V(F)\) has a proper degree-\(b\) mate whose
entire cycle is \(D=\sum_i n_i C_i\), with all \(n_i>0\).

- If \(S\) is smooth along the support of \(D\), there is no such pair.
- If \(S\) is smooth or has ordinary double points along that support and
  \(v\ge3u\), there is no such pair either.

There is no restriction on singularities away from the support. In particular,
one integral smooth-or-nodal carrier excludes a whole translated quartic cycle
on a single smooth spectral quadric, even with several distinct translates
and arbitrary multiplicities. On such a quadric, in ruling coordinates
\(x/z,y/z\), a translate is the graph of a degree-three map, so all have the
same ordered bidegree. The [previous local-index proof for sole
support](normal_carrier_symbolic_torsion.md#ordinary-nodes-along-c0) uses that a
multiple of one curve is Cartier. Here the weighted sum is Cartier, and its
individual curves can have different local classes.

## Ruling capacity and the Cartier intersection

Set \(e=u+v\) and \(m=\sum_i n_i\). If \(S=Q\), a mate would cut a class
\((b,b)\) on \(Q\) equal to \((mu,mv)\), which is impossible. Otherwise
\(F|_Q\) cuts a divisor of type \((a,a)\) containing every \(C_i\). The residual
divisor has nonnegative degrees in both rulings, so \(a\ge rv\). Also
\(em=ab\) by Bézout. On \(S\) the actual mate makes \(D\) Cartier of class
\(bH\), where \(H\) is the hyperplane class. In particular its intersection
with each \(C_i\) is \(be\).

The following numerical intersections on \(S\) can be computed near the
support. Normalize and resolve \(S\), using the ordinary blowup at each
node on the support. The surface was already normal there. At a node on
\(C_i\), its smooth strict transform \(\widetilde C_i\) meets the exceptional
conic \(E\) once. Indeed the ideal of the center restricts to the parameter
ideal of the smooth curve. Since \(E^2=-2\), the numerical pullback adds
\(E/2\) to the strict transform. The exceptional correction makes its
intersection with \(E\) zero. The pullback of the Cartier divisor \(D\) is
the weighted sum of these numerical pullbacks, since both have the same
strict transform and zero exceptional intersections. The calculation is
unchanged by resolving away from the curves. This is the numerical
intersection on a normal surface defined by
[Mumford](https://www.numdam.org/articles/10.1007/BF02698717/).

A node has zero canonical discrepancy: the ambient point blowup adds twice
the exceptional divisor to the canonical class and the surface has
multiplicity two at the point. Adjunction on the resolution, with
\(K_S=(a-4)H\) and \(2g(C_i)-2=2uv-2e\) by adjunction on \(Q\), gives
\[
 C_i^2=2uv+(2-a)e+\frac{N_i}{2},
\]
where \(N_i\) is the number of nodes on \(C_i\). For \(i\ne j\), one has
\(C_i\cdot C_j\le2uv\). Away from nodes the intersection length is the same
on \(S\) and \(Q\): adjoining the two ambient curve ideals computes the
length on either surface. At a common node, different tangent lines separate
after blowup and the old local length was one. With a common tangent, write
the two smooth branches as graphs over a common tangent coordinate. In the
blowup chart the differences of the graph functions are divided by this
coordinate, lowering the intersection length by one. The exceptional
correction to the intersection of their strict transforms is only \(1/2\) at
each common node. The intersection on \(Q\) was \(2uv\).

## The number of available nodes

The section given by the first normal derivative of \(F\) on each \(C_i\)
is generically nonzero, since \(S\) is smooth there. It vanishes at all
\(N_i\) nodes. The conormal sequence for \(C_i\subset Q\subset\mathbf P^3\),
twisted by \(aH\), is an extension of two line bundles of degrees
\((a-2)e\) and \(ae-2uv\), with the former as subbundle. If the derivative
has a nonzero image in the quotient, bound its zeros there. Otherwise bound
the zeros in the subbundle. In both cases
\[
 N_i\le ae-2\min(e,uv).
\]

Now intersect the weighted Cartier sum with each curve:
\[
 be=\sum_j n_j(C_i\cdot C_j)\le 2uvm +n_i\big((2-a)e+N_i/2\big).
\]
Summing over \(i\), using \(em=ab\) and the node bound, yields
\[
 r(2uv-e^2/a)
 \ge ae/2+\min(e,uv)-2e.
\]
For \(v\ge3u\) the coefficient of \(r\) is positive, since \(a\ge v\) and
\(e\le4v/3\). The ruling capacity bounds the left side by
\(2ua-e^2/v\). The right side exceeds that upper bound by
\[
 (v-3u)a/2 + \min(e,uv)-2e+e^2/v>0.
\]
The constant part is \(1/v\) for \(u=1\) and \(eu/v\) for \(u\ge2\).
For the quartic, the two bounds read \(2a-16/3\) and \(2a-5\).

If the carrier is smooth along the support, use \(N_i=0\). The right side
is then \((a-2)e\). A nonpositive coefficient on the left is impossible
for \(a>2\). At \(a=2\) the only unbalanced type with \(a\ge rv\) is
\((1,2)\), and the coefficient is strictly negative. For a positive
coefficient the same ruling upper bound applies and the difference is
\((v-u)(a-e/v)>0\).

## Consequence for actual equation families

The ruling inequality limits how many distinct curves can sit on each
carrier. The Cartier intersection measures how much their self-intersections
and pairwise intersections would have to contribute. Each node supplies
one half to a self-intersection, consumes a gradient zero, and decreases
the contribution from a pair of curves passing through it. These three
comparisons give the contradiction together.

For a hypothetical single-mark quartic cycle, every integral member usable
as an actual generator must have some worse singularity on the support.
This condition survives the minimal-degree reduction to irreducible
generators. On a carrier normal near the support, there is an exact target
for extending the calculation. Measure the departures \(\delta_{ij}\) of the
numerical intersections from the quadric values, using \(6+4(2-a)\) on the
diagonal and \(6\) off the diagonal. Then \(D\sim bH\) forces
\[
 \frac{1}{m}\sum_{i,j}n_j\delta_{ij}
   =4(a-2)-r(6-16/a)\ \ge\ 2a-\frac83.
\]
The nodal calculation caps the weighted correction on the left at
\(2a-3\). For a single curve the exact required correction is
\(4a-14+16/a\), leaving a larger gap to the nodal bound in higher degrees.
Thus in a higher-singularity calculation the many-curve case can require
stronger estimates than the original single-curve question.

## Where the gradient estimate loses its force

The [moving-root theorem](normal_carrier_divisor_geometry.md#the-global-moving-root-theorem-the-larger-normal-carrier-has-index-m)
gives local index \(m\) at a simple moving first-symbol zero of an actual
curvilinear sole-support pair of length \(m\). The new carrier has equation
\(tx+z^m=0\) and mate \(x=0\) in completed
coordinates. The ideal is \((x,z^m)\). The fixed smooth quadric is compatible
with this local model: choose \(z\) as its equation, with the curve given
by \((x,z)\). The carrier cuts \(xt=0\) there, so the residual ruling
divisor can meet the curve transversely at the same point. This uses the
model locally. The choice of \(z\) as the quadric coordinate is possible
where the smooth mate and quadric have independent normals.

The restrictions of the two equations to the fixed quadric in this
model are \(x\) and \(tx\), irrespective of \(m\). After removing the
common factor they are \(1,t\). For any fixed \(N\), the equations agree
modulo \(z^N\) for all \(m\ge N\), while their numerical correction varies
with \(m\). This local comparison exhibits the normal information lost
by the residual equations and by any fixed depth of normal restriction.

The normal derivative costs one zero there. The curve meets the end of
the \(A_{m-1}\) exceptional chain once. The coefficients making its
numerical pullback orthogonal to the chain are \((m-i)/m\) on the
components numbered from the marked end, by the chain intersection
equations. The resulting self-intersection correction is \((m-1)/m\),
approaching one per zero. For a singleton on a degree-\(d\) carrier with
degree-\(c\) mate, the gradient bound from the quadric allows \(4d-6\)
zeros. At this local rate it allows \((4d-6)(1-1/m)\), with \(m=dc/4\).
This upper estimate exceeds the required \(4d-14+16/d\) for \(d,c\ge5\):
the difference is \(8-16/d-16/c+24/(dc)>0\). The same comparison
has slack with the sharper \(4d-7\) bound from the balanced conormal
splitting of the fixed rational quartic. These are limits of the
gradient estimate. The global distribution of these roots is additional
data of the actual pair.

For an actual curvilinear sole-support CI with a normal generator, the
[common first-symbol and top multiplication identities](normal_carrier_divisor_geometry.md#the-exact-defect-budget-is-concentrated-at-common-singularities)
already account for moving roots. In the notation of that argument,
\((A_P+D_{r_P,P})/r_P=(A_P+D_{\rm top,P})/m\) at each point. The degrees
\(\deg A=4d-14+\ell\) and
\(\deg D_{\rm top}=(m-1)\ell-4(c+d)+14\) give the exact fixed-carrier
equality \(\sum_P(A_P+D_{r_P,P})/r_P=\ell-16/d\). Reusing this
accounting on members of the same generator system recovers that
equality. A degree-uniform improvement needs an independent constraint
on the actual pair and its global contact, beyond permission for
individual local types. The entirely-thick case also lies beyond the
normal-near-support calculation.

The [crossed endpoint comparison](../torus/crossed_endpoint_residue_geometry.md#moving-a-type-roots-can-be-residue-silent)
tests a different proposed payment: at a fixed endpoint where the
other carrier has mixed conormal, a simple moving (A_{m-1}) root
produces a genuine crossed branch with zero residue. Its exceptional
correction is still ((m-1)/m). A generator shear can create that
root without changing the CI or the crossed residue at that point.
This rules out a pointwise identification with the marked residue,
not a global comparison retaining the two actual equations.

## Review scope

Independent reconstruction checked the resolution and conormal comparisons,
the weighted summation and both ruling thresholds. The comparison with
full translated support and the existing normal-replacement theorem was
reviewed separately in the [proof-route reassessment](../torus/problem_framing_and_proof_routes.md).
The feasibility review separately checked the marked-chain correction and
its agreement with the exact sole-support normal-symbol identities.
