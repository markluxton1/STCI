# Endpoint incidence and mixed contact for translated arrangements

**Reviewed marked intersection identity (R-0138) and scoped endpoint applications; centered cancellation remains open.** Characteristic zero; actual proper entire translated cycles. The main mechanisms are the invariant degree restriction, linkage and marked numerical intersection, not a universal trace identity.

Source: [commit-pinned frontier proof](https://github.com/markluxton1/STCI/blob/5709f6a6e7d8ac1661ddff16b124b95905780d27/research/investigations/translated-cycle-frontier/sextic-pencils.md). The original proof and unresolved cases are retained. See the [PR #214 independent review](https://github.com/markluxton1/STCI/pull/214#pullrequestreview-6200821431) and the linked Result records for the exact reconstructed proof scopes.

## An endpoint incidence restriction for several marks

At each endpoint of an entire translated \((6,6)\) cycle, either the
paired marks are collinear or their cubic coefficient takes at most
two distinct values. In \(z=1\) use \(x=t,y=Ut^3,w=Vt^4\).
When \(1,U,V\) are independent as evaluations on the supports, all
sextic weights below six vanish (their evaluation spans use only
\(1,U,V\), with no dependencies). One generator has its \(x^6\)
coefficient nonzero, since the pair misses the \(x\)-vertex. Its
weight-six form is
\[
 ax^6+bz^2x^3y+cz^3x^2w+dz^4y^2.
\]
Here \(d\ne0\) by independence and \(c\ne0\) if there are at least
three distinct \(U\)'s, since a nonzero quadratic in \(U\) cannot
vanish at all of them. The form is linear in \(w\) with coprime
coefficient and constant term (\(a,d\ne0\)), so it is prime.
After a constant row operation if necessary the second sextic
has an initial form not proportional to this prime sextic.
The two initial forms are a regular sequence (a second
homogeneous sextic divisible by the prime would be proportional).
The [cycle-preserving regular-initial-sequence lemma](chow_realization_moment_separation.md#3-cycle-preserving-regular-initial-sequences)
gives an invariant \((6,6)\) realization of the same cycle, contrary to the
[invariant degree criterion](../../results/invariant_translated_cycle_degree_types.md).
Reversal gives the statement for \((V^2/U^3,V^3/U^4)\) at infinity.
Centered cancellation is still open on the surviving incidences.

Separately, there are at most six distinct supports. With seven or
more, the residual to the reduced support has total length at the
generic points at most two. The
[paired endpoint bound](../../arguments/torus/paired_residual_endpoint_bound.md#the-two-endpoint-costs)
implies \(H^1(\mathcal O_R(2))=0\): for two reduced residual branches
the total endpoint cost is at most eight, and for a residual double
on one branch it is at most seven. The relevant sufficient inequality is \(8\ge
\alpha_i+\beta_i+7(d_i-1)-1\) on each residual component.
For two reduced components the right side is at most seven;
for a single double it is at most six. The
[linkage symmetry criterion](chow_moment_residual_speciality.md#1-a-low-degree-symmetry-criterion-from-linkage)
then identifies the actual sextic generator space with the
invariant space of sextics vanishing on the reduced support.
This contradicts R-0117. The empty residual case is invariant
immediately and is excluded by the same criterion.

## Two branches on one spectral quadric: parity with other marks

Suppose a proper \((6,6)\) CI with entire translated cycle has two
distinct quartics on a spectral quadric \(Q\), with at least one
quartic outside \(Q\). **At least one quartic outside \(Q\) has odd
weight.**

Neither restriction to \(Q\) is zero: if a generator
contained \(Q\), its mate would cut a divisor of class
\((6,6)\) there, supported on the two ruling-class
\((1,3)\) curves. Outside supports meet \(Q\) only in
points and cannot contribute to that divisor. The two
ruling degrees would then be unequal, a contradiction.
The parts of the
[one-mark ruling-pencil argument](../../results/sextic_single_spectral_quadric.md#the-ruling-pencil-of-the-actual-equations)
through ramification are unchanged: both sextic restrictions factor
by the two distinct branch equations with binary quartic remainders;
a common ruling root would be a line in the CI. The Wronskian
of the degree-four pencil is a nonzero binary sextic. The normal determinant is nonzero on at least
one branch, which is simple. Off the two endpoints an individual
translate is disjoint from all others, so the determinant has no
other zeros there. If both occupied branches are simple, the outside
weight is seven and the assertion holds immediately. Otherwise the
normal determinant vanishes on the nonsimple branch, so the same
connecting map and ramification bound
give orders \(14,14\) on the simple branch. These steps do not use
that all supports lie on \(Q\).

Apply the [single-spectral-quadric norm proof R-0091](../../results/sextic_single_spectral_quadric.md). At the first endpoint use the same rank-two Weierstrass carrier over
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

Combining this necessary marked non-Du-Val point with the
[integral tangent-cone divisibility](../../results/reduced_tangent_cone_cartier_correction.md)
forces its tangent cone to be reducible or nonreduced. Indeed a reduced
integral cone would have multiplicity \(r\mid10\), \(3\le r\le5\);
hence \(r=5\), making the quintic a cone over a plane quintic.
Normality forces that plane curve to be smooth (otherwise the
corresponding generator line is singular), and projection from the
vertex would map the rational quartic to a positive-genus curve.
Riemann--Hurwitz forces constant image, putting the mark in one line,
a contradiction. This is a restriction on a normal sole-support
quintic, not its exclusion.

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

### What a crossing can distinguish in a weighted arrangement

The [mixed nodal Cartier class calculation R-0127](../../results/mixed_cartier_nodal_class.md) replaces \(9p\) by \(\sum n_i p_i\) in the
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

### What the last two cubic shapes see in an arrangement

The [source columns in the concurrent and tacnodal residual models](../carriers/sextic_degree_nine_cubic_cones.md#three-concurrent-lines) apply to each smooth strict branch. At common tangent endpoints the strict translates have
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

The [smooth-endpoint coefficient scheme test](plane_root_survival.md#scheme-theoretic-forcing-from-smooth-endpoints) uses local factorization and both homogeneous degree budgets to retain whole translates, including infinitesimal constant marks. This is not a new unconditional root existence or singleton theorem.
