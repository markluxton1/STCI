# Cartier classes at ordinary surface multiple points

Reviewed Cartier criterion (R-0123 and R-0126), reconstructed from the
[frontier ordinary-point argument](https://github.com/markluxton1/STCI/blob/research/translated-cycle-frontier-review/research/investigations/translated-cycle-frontier/milnor-budgets-and-marked-cuts.md#ordinary-singularities-and-the-exceptional-picard-condition).
This is a local application of numerical pullback and formal functions,
not a criterion for global mate existence.

## Necessary exceptional line-bundle equality

Let \(X\) be a surface hypersurface with an ordinary point \(p\)
of multiplicity \(r\ge2\) over an algebraically closed field of
characteristic zero. Here ordinary means its projectivized tangent
cone is a smooth plane curve \(D\) of degree \(r\). The point blowup
\(\pi:\widetilde X\to X\) is a resolution near the fiber, with
exceptional curve \(D\) and normal bundle \(\mathcal O_D(-1)\).
These assertions follow from the smoothness of the leading
homogeneous equation in the blowup charts. The maximal ideal of
\(p\) pulls back to \(\mathcal O_{\widetilde X}(-D)\).

Let \(C_i\) be distinct smooth curve germs through \(p\), with
strict transforms \(\widetilde C_i\) and tangent directions \(P_i\in D\).
Each strict transform meets \(D\) transversely with multiplicity
one: the maximal ideal restricts to the maximal ideal of the
smooth curve germ. The \(P_i\) need not be distinct.
Write \(A=\sum_i n_i C_i\), with integral weights.
If \(A\) is Cartier near \(p\), then
\[
 \pi^*A=\sum_i n_i\widetilde C_i+kD,\qquad
 k=\frac{\sum_i n_i}{r}\in\mathbf Z .
\]
Indeed its line bundle restricts trivially on the contracted
curve, so its intersection with \(D\) is zero, and \(D^2=-r\).
Restricting the entire line bundle gives the stronger condition
\[
 \mathcal O_D\left(\sum_i n_i P_i\right)
       \simeq\mathcal O_D(1)^{\otimes k}.
\]
This is the actual Picard equality rather than numerical degree
alone. It retains the tangent directions, including coinciding
ones. It is necessary for every ordinary multiplicity.

## Sufficiency at multiplicities two and three

For \(r=2\) or \(3\), the equality with integral \(k\) is also
sufficient for \(A\) to be Cartier at \(p\).
Work on the resolution over \(\operatorname{Spec}\mathcal O_{X,p}\).
Put
\[
 M=\mathcal O_{\widetilde X}\left(\sum_i n_i\widetilde C_i+kD\right).
\]
By assumption \(M|_D\) is trivial. The ideal of \(D\) is
invertible and \(I_D^j/I_D^{j+1}=\mathcal O_D(j)\).
A nowhere-zero section on \(D\) therefore lifts successively
to compatible sections of \(M\) on all infinitesimal thickenings
of \(D\): the obstruction at each stage is in
\(H^1(D,\mathcal O_D(j))\) for \(j>0\).
These groups vanish on the conic and the smooth elliptic cubic
by Serre duality and positive degree.

The exceptional-adic system is the pullback of the
maximal-ideal-adic system. The [theorem on formal functions](https://stacks.math.columbia.edu/tag/02OC)
identifies the compatible sections with a section of the
completion of the finite module \(H^0(\widetilde X,M)\)
over \(\mathcal O_{X,p}\). Its restriction to \(D\) can be
matched by an actual section: reduction modulo the maximal
ideal of a finite module agrees with reduction of its completion.
The actual section is nowhere zero on \(D\); by properness
its zero locus misses the inverse image of a neighborhood of \(p\).
Hence \(M\) is trivial on that neighborhood of the resolution.
The Cartier divisor defining \(M\) is principal there, and
pushing down its principal divisor gives \(A\), using the
birational identification of function fields and normality of
\(X\) near its isolated ordinary point.

For \(r>3\) the obstruction groups need not vanish.
This proof then gives necessity only, not sufficiency.

## Integral tangent cones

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

### Picard criterion for singular integral tangent cubics

The preceding numerical correction is valid at every marked tangent
on a reduced integral tangent cone, including singular directions.
If all marked directions \(P_i\) are smooth on the integral curve
\(D\), their strict transforms are Cartier near the exceptional fiber.
Restricting the total Cartier pullback therefore gives the same
exceptional Picard equality as for an ordinary point.

For an integral plane cubic \(D\), even when nodal or cuspidal,
\(H^1(D,\mathcal O_D(j))=0\) for \(j>0\) by plane adjunction
and Serre duality. The proof by formal functions in
[sufficiency at multiplicities two and three](#sufficiency-at-multiplicities-two-and-three)
applies without change: the point blowup is normal, and the strict
weighted divisor plus the integral exceptional correction is Cartier
along the entire exceptional curve. Thus for marks at smooth
directions of an integral tangent cubic, Cartierness is equivalent to
\[
 3\mid m=\sum_i n_i,\qquad
 \mathcal O_D\left(\sum_i n_i P_i\right)\simeq\mathcal O_D(m/3).
\]
For one mark \(P\) of weight nine and tangent-line divisor \(2P+R\)
this is \(3[R-P]=0\) in \(\operatorname{Pic}^0(D)\).
The normalization sequence for units gives \(\operatorname{Pic}^0(D)
=\mathbf G_m\) for a nodal cubic and \(\mathbf G_a\) for a cuspidal cubic.
In characteristic zero the latter has no nonzero torsion, so \(P\)
must be a flex. This is an exact local Cartier criterion, not a
criterion for a global mate. The sufficiency argument does not cover
a singular marked direction or a reducible tangent cone.


## Marked quartic applications

At the common endpoint of the translated quartics the tangent
directions all agree. Consequently the ordinary-point criterion
depends there only on the sum of the weights, not on their
spectral cancellation.

For a sole-support sextic pair, an ordinary triple point would
have the Cartier multiple \(9C\), requiring
\(\mathcal O_D(9P)\simeq\mathcal O_D(3)\).
If the tangent line of the smooth plane cubic \(D\) cuts
\(2P+R\) (allowing a flex, \(R=P\)), this is precisely
\(3(R-P)=0\) in its elliptic Picard group.
This is a necessary and sufficient local test at such a point,
not existence of an ambient mate or a global divisor condition.

At a common triple point of an actual sole-supported sextic pair, the
same Picard class determines whether the local Cartier index on this
carrier is three or nine. The two cases have different earlier saturated
layers and different relative equation defects. [Tangent-line calculation](../../results/triple_point_tangent_pencil_defect.md#cartier-index-and-saturated-layers)

For a sole-support \((5,8)\) pair on a quintic carrier, an
ordinary non-Du-Val point on the support would have \(3\le r\le5\)
and \(r\mid10\). Thus \(r=5\), making the quintic a cone over a
smooth plane quintic. The projection of a nonplanar rational
curve from the vertex cannot have nonconstant image in that
positive-genus base: the induced rational map extends on its
smooth normalization, hence is constant by Riemann--Hurwitz.
A constant projection confines the curve to a ruling line.
This excludes such an ordinary point. For the equal-weight
opposite-U pair in type \((5,8)\) the same argument applies at a
common endpoint; at a private point of weight five even an
ordinary node fails the divisibility test.
Nonordinary points and singularities away from the support
are not excluded by this criterion.
