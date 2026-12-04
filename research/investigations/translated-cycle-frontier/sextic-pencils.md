# Two sextics: moving singularities and arrangement incidence

Work over an algebraically closed field of characteristic zero. These
are candidate results for independent review.

## The (14,14,2) residual pencil does not lift to a singleton

Consider the exact reduced restrictions in the
[(14,14,2) example](../../arguments/carriers/sextic_cubic_compatibility.md#a-length-fourteen-fourteen-two-scheme-that-passes).
No lifts of this reduced pencil have intersection supported on \(C\).
This does not contradict the existing cubic or doubled-cut feasibility
checks, or rule out other pencils of the same numerical profile.

The residual sections on \(Q\) restrict to sections of degree 18 on
\(C\); the gcd is \(E=3O+3P+S\). For any sole-supported pair the
[quadric cut](../../arguments/carriers/sextic_pair_reduction.md#the-normal-profile-from-cuts-by-powers-of-the-occupied-quadric)
gives \(E=\Theta+B_1\), with \(\Theta\) the zero divisor of the
quadric class and \(B_1\) the gcd of the first normal symbols.
Consequently the two first normal symbols, divided by their gcd,
give the same basepoint-free curve pencil as the reduced restrictions
after dividing by \(E\). A general member has eleven simple moving zeros.
These have marked \(A_8\) models by the primitive, simple-symbol-zero
case of the [sextic analysis](../../arguments/carriers/sextic_pair_reduction.md#the-common-first-normal-divisor-must-be-nonreduced).

At \(S\), \(\Delta_1=2\) in \(\Delta_1=8\Theta+2T\) implies
\(\Theta=0\), so \(B_1\) is simple. This forces Hessian rank at least
two for the general member. At \(O,P\), the same formula gives
\(\Theta\le1\), hence \(B_1\ge2\). In the slice fixing the curve
parameter \(v\), the reduced restrictions of the two equations are
zero and a unit times \(s^6\), respectively; here \(s=u-v^3\) on \(Q\).
Thus the completed slice equations have shape
\[
  F=q(sb+qH),\qquad G=s^6\,\mathrm{unit}+qs\,d+q^2K
\]
with local series \(b,H,d,K\), since there are no first symbols at
the point. The length must be nine by freeness over the curve
parameter. The factor \(q\) contributes six. If both \(b(0)\) and
\(H(0)\) vanish, the other factor and \(G\) both have order at least
two, contributing at least four. If \(b(0)=0,\ H(0)\ne0,\ d(0)=0\),
then the other factor is a graph \(q=O(s^2)\) on which \(G\) has order
at least four. Thus either \(b(0)\ne0\) or \(d(0)\ne0\); one of the
two generators has rank-two quadratic term on the slice, and a
general pencil member has Hessian rank at least two.

The general member is normal with no singularities off \(C\). All
its fixed singularities are now Du Val, as are the moving ones. But
the eleven \(A_8\)'s already require 88 independent exceptional
classes, exceeding the [rank budget of 85](../../arguments/carriers/sextic_ade_reduction.md#the-rank-budget-and-the-surviving-row).
The same test applies to any reduced pencil with more than ten moving
zeros for which the fixed points are forced Du Val. The unrestricted
singleton question is still open.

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
The regular-initial-sequence lemma gives an invariant \((6,6)\)
realization of the same cycle, contrary to the
[invariant degree criterion](low-degree-cycles.md#invariant-degree-types).
Reversal gives the statement for \((V^2/U^3,V^3/U^4)\) at infinity.
Centered cancellation is still open on the surviving incidences.

Separately, there are at most six distinct supports. With seven or
more, the residual to the reduced support has total length at the
generic points at most two. The
[paired endpoint bound](../../arguments/torus/paired_residual_endpoint_bound.md#the-two-endpoint-costs)
implies \(H^1(\mathcal O_R(2))=0\): for two reduced residual branches
the total endpoint cost is at most eight, and for a residual double
on one branch it is at most seven. Linkage symmetry in equal degree
forces invariance. The reduced case is invariant immediately.
