# Cartier classes at ordinary surface multiple points

Candidate reconstruction from the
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
