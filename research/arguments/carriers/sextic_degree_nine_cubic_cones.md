# Degree-nine sextic: cubic tangent cones

**Reviewed local analysis for R-0130.** Local case analysis for a singleton sextic pair with residual gcd of degree nine. The fixed negative-index budget is at most thirteen. Read the [global reduction](sextic_degree_nine_gcd.md) for the meaning of s, T and the required inequalities. The [ordinary-point criterion](ordinary_point_cartier_picard_test.md) and [Milnor budget](milnor_negative_index_budget.md) supply the prior inputs. The independent reconstruction on PR #214 checked the local analytic coordinates and divisor pullbacks, including the final concurrent-line and tacnodal cases.

Source: [frontier development](https://github.com/markluxton1/STCI/blob/research/translated-cycle-frontier-review/research/investigations/translated-cycle-frontier/milnor-budgets-and-marked-cuts.md). The original branch is retained.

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
[power–socle identity](../../arguments/carriers/normal_index_socle_and_torsion.md#local-power-socle-theorem-and-bounded-index-exclusion)
gives \(s_P+D_{8,P}=6\), hence \(D_{8,P}=4\) and \(T_P=2\).
The negative Milnor index is six: on this resolution the exceptional
elliptic curve has square \(-3\), local \(p_g=1\) by formal functions
and conormal positivity, and its link has \(b_1=2\). Thus the
ordinary triple has the same \((s_P,T_P,\mu_-)\) as marked \(E_6\).
At a common triple point of the pair, tangent-line contact distinguishes the
earlier saturated layers. Contact two gives \((D_{2,P},D_{3,P})=(1,1)\),
and a flex gives \((0,2)\). Both have the socle cost computed above.
[Tangent-pencil comparison](../../results/triple_point_tangent_pencil_defect.md#cartier-index-and-saturated-layers)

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
The sections below bound the top-socle cost at the remaining cubic
points. The companion [double-plane analysis](sextic_degree_nine_double_planes.md)
handles multiplicity-two fixed points.

### Reduced irreducible tangent cone

Use the [integral tangent cone Cartier criterion](ordinary_point_cartier_picard_test.md#integral-tangent-cones). If the total marked multiplicity is nine, the integral exceptional correction is \(9/r\), irrespective of whether the marked direction is singular.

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

### Reduced reducible tangent cone with smooth point blowup

Use the [exceptional matrix and Cartier coefficient formula](marked_surface_modification_lemmas.md#reduced-reducible-tangent-cone-with-smooth-point-blowup): for a total marked weight \(m\) at a smooth direction of the component of degree \(d_j\), necessarily \(r+1\mid m\) and \(d_j\mid m/(r+1)\).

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

### The negative index after one blowup of a reduced cubic cone

Use the [cubic blowup Milnor formula](marked_surface_modification_lemmas.md#the-negative-index-after-one-blowup-of-a-reduced-cubic-cone): for a reduced cubic cone with \(c\) irreducible components,
\[
 \mu_-(S)=7+c-b_1(D)+\sum_i\mu_-(R_i).
\]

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
This leaves double planes and reducible or nonreduced cubic cones.
The following sections handle the remaining cubic cones.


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

## The combined Cartier class at a marked node

Use the [mixed Cartier class calculation](marked_surface_modification_lemmas.md#the-combined-cartier-class-at-a-marked-node) for the local class congruence and socle formula. This retains the entire mixed Cartier divisor, not a separately Cartier strict mark.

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
The three possibilities for the marked parameters (allowing any unmarked parameter within the budget when a=b) give \((s,T)=(3,2),(3,3),(4,4)\)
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
The remaining sections treat nonreduced cones and reduced cones
with non-nodal crossings.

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
At a simple zero, take local coordinates \(u,v\) in the
exceptional plane with \(u=0\) the repeated line and \(v\)
a parameter along it. Away from another component the
exceptional equation is a unit times \(u^j\), \(j=2,3\).
The full equation has the additional term
\(t(\alpha v+\beta u+\gamma t+\cdots)\), with
\(\alpha\ne0\). For \(j=2\) its Hessian has rank three.
For \(j=3\) the Hessian has rank two with kernel in
\(t=0\), and the cubic restricted to that kernel is a
nonzero cube (its \(u\)-coordinate is nonzero).
The splitting lemma gives \(A_1\) and \(A_2\), respectively.
For a multiple zero, perturb the local coefficient of \(t\)
so its restriction to the repeated line has distinct simple
roots near that zero. The resulting critical points lie on
\(t=u=0\), hence on the zero fiber. The sum of their Milnor
numbers is bounded by the original local gradient length,
by conservation of number in a sufficiently small Milnor
neighborhood. This is a local
perturbation of the equation of the blowup; no supported
global smoothing is being claimed. Consequently the triple
line costs at least eight residual directions, impossible.

For a double line \(L\) and a line \(M\), the four roots
already cost at least four residual directions. If \(F_4\)
vanishes at \(L\cap M\), keep one of those roots there while
splitting the others in a perturbation. At the crossing
one then has the cubic \(u^2v\) on \(t=0\), and quadratic
part \(t(\alpha u+\beta v+\gamma t)\), with generic
\(\alpha,\beta\ne0\). One can fix the zero at this point
while making both first derivatives nonzero, by perturbing
the local coefficient of \(t\) by linear functions in
\(u,v\) and higher terms. The Hessian kernel is then the
line \(t=0,\ \alpha u+\beta v=0\). The restriction of \(u^2v\) to the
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
exceptional plane, so \(u\) divides \(F_4\). Apply the [weighted gradient lower bound](marked_surface_modification_lemmas.md#weighted-gradient-lower-bound) to the already formed partial derivatives.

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


## Finish the multiplicity-three boundary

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
For \(n=4\) exactly one line is the kernel. This is the
restriction of the cubic term to the Hessian kernel in the
splitting lemma. The reduced cubic on \(t=0\) has three
distinct linear factors, so a zero on this kernel is precisely
one of the three directions. Choose the linear part of \(z\)
generically off the finitely many tangents of these lines and,
when present, the mark. For example the change
\[
 z'=z+\lambda X,\quad X'=X,\quad
 Y'=Y+\frac{(z+\lambda X)^n-z^n}{X}
\]
is analytic, invertible, and preserves \(X'Y'=(z')^n\);
the analogous change using \(Y\) gives the other shift.
Since \(n\ge3\), these shifts leave both linear factors
unchanged.

The lines not in the kernel have \(Y\)-order one and
\(X\)-order \(n-1\). Write them as \(z=f_i(Y)\).
Here \(f_i(Y)\) has order one. Substitution in \(XY=z^n\)
gives \(Y(X-f_i(Y)^n/Y)=0\). Both branches of this
divisor have multiplicity one, so the divisor of
\(z-f_i(Y)\) is \(D_i+(Y,z)\).
The axis \((Y,z)\) has numerical intersection
\(\operatorname{ord}_C(Y)/n\) with any nonaxial \(C\).
For two of these lines the order of the difference of
graphs is one, giving mutual intersection \(1-1/n\).
For \(n=4\) the kernel line has orders \(2,2\), giving
mutual intersection \(1/2\) with each other line. A mark at
the crossing has \(X\)-order one, \(Y\)-order \(n-1\)
with the generic choice of \(z\). The difference
\(z-f_i(Y)\) has order one on the mark, since its \(Y\)
has order \(n-1\). Subtract the axial correction
\((n-1)/n\): its intersection with each nonkernel line is
\(1/n\); in the \(n=4\) case it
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
  has order one because \(t\) does. If it is \(X\), restrict
  \(X-X_i(z)\) to the mark: its order is one, and its
  divisor includes \(p_i\) times the \(X\)-axis divisor
  \((X,z)\), which intersects the mark with number \(1/n\).
  Thus the source fraction is \(1-p_i/n\). If instead it
  is \(Y\), exchange the two factors. This gives \(1/2\)
  for \(n=4\), or \(2/5,3/5\) for \(n=5\). The formula
  does not require \(z\) to be a parameter of the mark.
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
  arms of the \(D_4\) diagram. For the direction of \(t=0\) use \(v=\tau,\ t=\tau T\)
  and write the split square coordinate as \(u=\tau U\).
  On \(T=0\) the discriminant has order four in \(v\),
  so \(U=\pm\tau\) times a unit with nonzero constant.
  At the residual node these are distinct tangent directions
  on its resolving conic. Hence the two strict lifts meet
  the same arm at distinct points. Thus their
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
