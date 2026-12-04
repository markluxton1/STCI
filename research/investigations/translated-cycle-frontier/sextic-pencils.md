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

## A transverse-cut test and a general rank bound

Let an actual characteristic-zero CI have sole smooth support \(C\)
and generic multiplicity \(m\). At a common singular point choose a
transverse parameter \(t\) on \(C\), and let \(q=0\) be a smooth
surface containing \(C\) there. Write \(e\) for the length after first
cutting by \(t=0\) and then by \(q=0\). The transverse Artin CI has
length \(m\): the completed curve algebra is finite free over
\(k[[t]]\) by pure dimension one and transversality.

Assume \(e\ge4\). On the transverse slice choose generators \(F,G\)
with \(q\mid F\) and \(G\bmod q\) of order \(e\). This is row
reduction in \(k[[s]]\), where \(s\) is the parameter on the line
\(q=t=0\); it changes the span of quadratic parts only by constant
row operations, since both equations are singular. If the ambient
quadratic pencil has no rank-two or rank-three member, it is either
zero or spanned by a square. This follows since two independent
squares span a rank-two form. The linear form of that square kills
the tangent to \(C\) and, since \(e\ge4\), vanishes on \(q=t=0\).
Thus the square is proportional to \(dq^2\).

Write \(F=qH\) on the slice. If \(H\) has no linear term,
\(i(H,G)\ge4\) by plane local intersection multiplicity. Otherwise
\(H=0\) is a graph \(q=O(s^2)\) on which \(G\) has order at least
four: the only allowed quadratic is a multiple of \(q^2\), and
\(G(s,0)\) starts in degree at least four. As \(i(q,G)=e\), the
pencil without a rank-two or rank-three quadratic has \(m\ge e+4\).
In particular \(e\ge m-3\) forces a quadratic of rank at least two,
hence a Du Val point on a general normal carrier. If the entire
quadratic pencil is zero, then \(i(H,G)\ge2\cdot3=6\), so
\(m\ge e+6\). These are slice bounds, not adequate conditions for
the existence of a CI. The length-nine slice
\((q(q-s^2),q^2+s^5)\) has \(e=5\) and only a square quadratic.

### A cubic test for odd multiplicity

Suppose \(m\) is odd and \(e\ge\max(4,m-5)\). A non-Du-Val
fixed point on the general normal carrier would now require a
nonzero square \(dq^2\). If some reduced restriction to \(q=0\)
has a nonzero cubic term, the general member has one too.
This binary cubic is divisible by the equation \(s\) of the tangent
of \(C\) on \(q=0\); it is zero on \(t=0\) by \(e\ge4\). It
cannot be a cube, since the only cube divisible by \(s\) is
proportional to \(s^3\). Splitting off the nondegenerate square
leaves the same cubic on its kernel. A non-cube binary cubic gives
a \(D\)-type singularity in this rank-one situation: split off
its simple tangent branch \(y=0\) from the residual plane series,
apply Weierstrass preparation to the second factor, and complete
the square to obtain \(q'^2+y(x'^2+h(y))\), with
\(2\le\operatorname{ord}h<\infty\) by isolatedness. But the
\(D\)-type local class group is 2-primary, so the Cartier multiple
\(mC\) would force \(C\) Cartier there. The quotient of a singular
surface local ring by a single equation cannot be a smooth curve.
Thus this cubic also excludes the non-Du-Val case.
[Marked ADE classes](../../arguments/carriers/sextic_ade_reduction.md#marked-local-models-and-exact-defects).

### From the reduced quadric pencil to a global budget

For a sole-support \((a,b)\) pair, \(a\le b\), assume the generic
algebra is curvilinear and the containing quadric \(q\) has
generic normal order one. Let \(E\) be the gcd on \(C\) of the
two reduced residual restrictions \(A|_C,B|_C\) after dividing
the equations on \(Q\) by the equation of \(C\). Then
\(E=B_1+\Theta\), with \(B_1\) the first-symbol gcd and \(\Theta\)
the zero divisor of the quadric class. Indeed projection of the
saturated common first-symbol line to the normal within \(Q\)
vanishes exactly at \(\Theta\). The general degree-\(b\) replacement
has \(4b-6-\deg E\) moving simple zeros: the residual restriction
has degree \(4b-6\), and after removing the fixed part the system
is basepoint free by global generation of the row multipliers.
At each moving zero the primitive local CI is \((u,v^m)\), and the
carrier can be written locally as \(Au+Bv^m\) with \(B\) a unit and
\(A|_C\) simply zero. Taking \(A/B\) as the curve coordinate gives
\(A_{m-1}\).
[General moving-symbol mechanism](../../arguments/carriers/normal_carrier_divisor_geometry.md#reduced-common-first-normal-divisor-a-uniform-marked-ade-and-rank-test).

If the fixed points are also Du Val, these moving points alone force
\[
 (m-1)(4b-6-\deg E)
 \ \le\ b(b^2-4b+6)-3-2\binom{b-1}{3}.
\]
In particular \(\deg E\ge8\) for two sextics, and the analogous
bounds for \((8,8)\) and \((10,10)\) in this sector are 11 and 14.
The slice tests certify the Du Val hypothesis at some multiple
fixed zeros, beyond the reduced-gcd regime.

For sextics with \(\deg E\le7\), a putative singleton must therefore
have a non-Du-Val fixed point where **every** transverse slice has
\(e\le5\). If one such slice has \(e\ge4\), both restrictions on \(Q\)
have zero cubic term there. The screen does not exclude these
remaining local data, or the sector \(\deg E\ge8\).


## The degree-ten row: fixed ADE types and a ramification test

For \(\deg E=10\), the first-symbol pencil has degree eight
after removing its fixed divisor. There are eight moving
primitive \(A_8\)'s; their negative rank is 64. A general
carrier still has 21 negative directions available at fixed
points. The degree-nine classification does not transfer
to this larger allowance.

### Two configurations in the globally Du Val sector

In the [ADE table](../../arguments/carriers/sextic_ade_reduction.md#the-rank-budget-and-the-surviving-row)
only \(\ell=6,D_2=0\) survives, with
\(U+V=9,\ V+W+2N_{E_6}=7\). The eight moving primitive
points contribute eight to \(U\), hence \(V=0\) or \(1\).
If \(V=0\), the additional primitive term in \(U\) is one
fixed \(A_8\), using eight directions, and the index-three
rows must provide \(T=7\), using at least \(2T=14\)
more. This exceeds 21. If \(V=1\), there is exactly
one fixed marked \(A_8\) of type \(k=2\), using eight
directions and one unit of \(T\). The additional
index-three rows must supply \(T=6\). Their total root
rank is \(18-N_A\), with \(N_A\) the number of their
\(A\)-type points (each such rank is \(3T_P-1\), and the
\(E_6\) rank is \(3T_P\)). Hence \(N_A\ge5\).
The only configurations are
\[
 \begin{array}{c|c|c}
 \text{fixed index-three points}&\text{fixed rank including the marked }A_8
             &\text{total rank}\\ \hline
 6A_2 &20&84\\
 4A_2+A_5 &21&85 .
 \end{array}
\]
These are necessary profiles for the globally Du Val general
carrier, not actual pencils. The non-Du-Val sector is separate.

### A collision at a primitive point adds negative directions

Let a surface pencil have an actual sole smooth base branch
and generic transverse multiplicity \(m>1\), and consider a
point where one generator is smooth. In completed coordinates
choose that generator \(u\). Its intersection with the other
generator in \(u=0\) is the divisor \(mC\), so after a unit
root change of \(v\) the special member has equation
\[
               F=uA(t,u,v)+v^m .
\]
If the reduced first-symbol pencil has ramification here,
write \(e=\operatorname{ord}_t A(t,0,0)\ge2\) for the
resulting multiplicity of the moving zero. This is a **clean**
collision: the point lies outside the fixed-symbol divisor.
Assume that the singularity of the special member at this
point is isolated. Then
\[
                         \mu_-(F)\ \ge\ me-1.
\]

To prove it, deform this single germ by adding \(\epsilon uv\);
this preserves \(A(t,0,0)\) and makes \(A_v(0)\ne0\) for a
general arbitrarily small \(\epsilon\). In that germ the
Hessian has rank two. Solving \(F_u=F_v=0\) gives
\(\operatorname{ord}_t v(t)=e\) and
\(\operatorname{ord}_t u(t)=(m-1)e\): first solve
\(uA_v=-mv^{m-1}\), then solve \(A+uA_u=0\) for \(v\).
For \(m=2\) the rank-two quadratic in \((u,v)\) is still
nondegenerate after a generic \(\epsilon\), and the same
order conclusion follows from the two-variable implicit
system (or one can restrict this statement to \(m\ge3\)).
Along the resulting critical curve, \(A_t\) has order
\(e-1\) since \(u,v\) have order at least \(e\). The remaining
derivative \(F_t=uA_t\) therefore has order \(me-1\).
With the rank-two Hessian this is an \(A_{me-1}\)
singularity. The negative Milnor space of that nearby
germ embeds in the local Milnor fiber of \(F\), by
smoothing in a small ball and preserving the intersection
pairing. The argument is local; the auxiliary perturbation
need not preserve the pencil or the marked curve globally.

For \((6,6)\), \(e\) simple moving points use \(8e\)
directions but an isolated clean collision requires
\(9e-1\), an extra \(e-1\). The same local smoothing
inequality shows that persisting or colliding singularities
at other isolated points cannot decrease the *combined*
negative budget relative to the nearby general member.
Thus for the globally Du Val profile of total rank 85,
**there is no clean ramification over a normal pencil
member**. For the rank-84 profile, each normal member
allows at most one unit of clean ramification in total.
This also applies to a primitive moving point on one
branch of an arrangement, away from the other supports.
It says nothing at a fixed-symbol collision or at a
nonisolated special point. Riemann--Hurwitz gives total
ramification fourteen, but does not say how much falls in
these clean normal fibers, so it cannot by itself exclude
either profile.
