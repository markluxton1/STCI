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


### Ramification at a fixed index-three point also costs extra

The fixed marked \(A_2\) and \(A_5\) types have a common
local presentation. Write the general carrier and mark as
\[
       UV+t^{3d}=0,\qquad (U,V)=(-t^{2d},t^d),
       \qquad d=1,2 .
\]
The actual local function cutting \(3C\) is
\((V-t^d)^3/V\). On the carrier expand it as
\(u=U+V^2-3t^dV+3t^{2d}\), and put \(v=V-t^d\).
It follows that a pair presenting \(9C\) has local
generators \(F=(t^d+v)u-v^3\) and \(K F+\eta u^3\),
where \(\eta\) is a unit. The common first-symbol factor
is \(t^d\); the reduced pencil map is locally the ratio
\(K|_C\). The special member through that value, up to
a unit, therefore has equation
\[
       H=u^3+A(t,u,v)\big((t^d+v)u-v^3\big),
       \qquad \operatorname{ord}_t A(t,0,0)=e .
\]
Here \(e\) is the local degree of the reduced pencil map,
including \(e=1\) if unramified. The unit quotient used
to obtain \(A\) does not change \(e\).

Assume the special germ is isolated. Perturb \(A\) by
small linear combinations of \(u,v\); this leaves \(e\)
unchanged. We can bound the old negative index below by
that of such a perturbed isolated germ, by the same
local smoothing argument as for clean collisions.
In the following calculations write \(A_1=\alpha t+\beta u+\gamma v\)
with \(\gamma\ne0\); \(\alpha\ne0\) exactly when \(e=1\).
Use the
[reduced cubic Milnor formula](milnor-budgets-and-marked-cuts.md#the-negative-index-after-one-blowup-of-a-reduced-cubic-cone).

**Fixed \(A_2\) (\(d=1\)).** The tangent cone is the
line \(u=0\) and the smooth conic \(u^2+(t+v)A_1=0\)
in two transverse crossings (choose \(\gamma\ne\alpha\)).
At \(t+v=0,u=0\), the blown-up surface is smooth
because the degree-four term \(-A_1v^3\) is nonzero there.
At the other crossing use \(t=s,u=sU,v=sV\)
and put \(B=A(s,sU,sV)/s\); \(V\) can be solved
as a function of \(s,U,B\) because \(\gamma\ne0\).
The residual equation is
\[
                      U^3+B((1+V)U-sV^3).
\]
Under the small perturbation, \(1+V(0,0,0)\ne0\).
The coordinate \(W=(1+V)U-sV^3\) may replace \(U\).
Along \(B=W=0\), one has
\(\operatorname{ord}_s V=e-1\) and
\(\operatorname{ord}_s U=3e-2\). Indeed \(B=0\)
determines \(V(s,0,0)\) with order \(e-1\)
in the original \(U,B\) chart, and the correction
\(U=sV^3/(1+V)\) cannot change this leading term.
For an equation \(BW+U(s,B,W)^3\) with nondegenerate
quadratic part \(BW\), if \(U(s,0,0)\) has order \(r>0\),
the one-variable critical value has order \(3r\):
the critical \(B,W\) have orders at least \(2r\), so
their product and the change in the cube have orders
at least \(4r\). This also proves isolation.
Thus the residual is \(A_{9e-7}\).
The baseline is eight, giving
\(\mu_-(H)\ge9e+1\) compared with the general
contribution \(2+8e\). This is an extra \(e-1\), and
an unramified collision can realize equality locally.

**Fixed \(A_5\) (\(d=2\)).** For \(e=1\), the tangent
cone is again a line and transverse conic, now
\(u(u^2+vA_1)=0\). At the crossing \(v=u=0\)
the residual equation in the \(t=s\) chart is
\(U^3+B[(s+V)U-sV^3]\) with \(B\) a unit. Its quadratic
part splits \(U,V+s\), and the critical value has order
four (the leading term is \(-sB(-s)^3\)).
The other crossing has \(B=0,V\ne0\), and replacing \(U\)
by \((s+V)U-sV^3\) gives residual \(A_2\) by the critical
value computation above, with \(r=1\).
Thus the perturbed index is \(8+3+2=13\), equal
to the general contribution \(5+8\).

For \(e\ge2\) choose the linear perturbation so that
\(u(u^2+\beta uv+\gamma v^2)\) is three distinct
concurrent lines. The first blowup has baseline ten.
At their one crossing its equation in the same chart
is \(U^3+B[(s+V)U-sV^3]\), now with \(V(0,0,0)=0\).
Make a second point blowup; in the \(s\)-chart write
\(U=sU_2,\ B=sB_2,\ V=sV_2\), where \(V_2\) is
holomorphic since \(V\) was solved in terms of \(s,U,B\).
The equation becomes
\[
              U_2^3+B_2[(1+V_2)U_2-s^2V_2^3].
\]
At \(s=0\), \(V_2=c+\beta' U_2+\gamma' B_2\)
with \(\gamma'\ne0,\ c\ne-1\) after perturbation.
The second tangent cone is therefore a line and
transverse conic, with both crossings in this chart.
At \(U_2=0,\ V_2=-1\), \(B_2\ne0\), the Hessian has
rank three: a split pair from \(U_2(1+V_2)\) and a
nonzero \(s^2\) term. At \(U_2=B_2=0\), replace
\(U_2\) by \((1+V_2)U_2-s^2V_2^3\). On the locus
where that coordinate and \(B_2\) vanish,
\(V_2\) has order \(e-2\) and \(U_2\) has order
\(3e-4\), using \(c\ne-1\) (and \(c\ne0\) when
\(e=2\)). The same critical value calculation gives
\(A_{9e-13}\). The second blowup therefore contributes
\(8+1+(9e-13)\) directions, and the first adds ten.
In all, \(\mu_-(H)\ge9e+6\), an extra \(e+1\) over
the general contribution \(5+8e\).

These bounds compare isolated germs; they do not
exclude a nonnormal special sextic member. But they
yield one projective consequence for the degree-ten
**rank-85 Du Val profile**. Ramification at a clean
point, a fixed \(A_2\), or the fixed \(A_5\) cannot lie
over a normal pencil member, since there is no spare
negative direction. Only the single marked fixed
\(A_8\) of type \(k=2\) is untested. It can absorb
at most seven ramification units of a degree-eight
map, whereas the total is fourteen. Therefore
**the rank-85 profile requires at least one nonnormal
pencil member**. This is a necessary condition, not
an exclusion of rank 85. Proving or disproving this
nonnormal escape is separate from refining the
negative-direction count on normal fibers.


## Sectional genus of a nonnormal member: an adjunction test on its normalization

Let \(S\) be an integral degree-\(a\) hypersurface in
\(\mathbf P^3\), generically regular along the fixed smooth
rational quartic \(C\), with an actual mate of sole support
\(C\). Let \(X\to S\) be its finite normalization, \(H\) the
pulled-back hyperplane class, and \(g\) the genus of a general
hyperplane section on \(X\). The pullback of the mate has
no extra inverse curves and no isolated points in its
support (it is a Cartier divisor on a normal surface).
The reduced inverse curve maps finitely and birationally
onto the smooth \(C\), so it is isomorphic to \(C\). Denote
it again by \(C\). In particular, over every point of \(C\)
there is exactly one normalization preimage. A nonnormal
member therefore cannot use a generically split local
model with two distinct normalization preimages at a
marked point.

Write \(B\) for the divisorial conductor on \(X\).
By finite duality for the normalization of the Gorenstein
hypersurface,
\(K_X=(a-4)H-B\) as Weil classes. The general hyperplane
avoids the singularities of \(X\), and adjunction gives
\[
                B\cdot H=a(a-3)+2-2g .
\]
The actual pullback relation \(mC\sim bH\), with
\(4m=ab\), gives \(C^2=16/a\) and \(C\equiv4H/a\).

Let \(\pi:Y\to X\) be the minimal resolution, \(C'\) the
strict mark, \(\Delta=C^2-(C')^2\), and
\(K_{\rm rel}=K_Y-\pi^*K_X\), using
[Mumford's numerical pullback for Weil divisors](https://msp.org/pjm/2023/324-1/pjm-v324-n1-p03-s.pdf#page=26)
if necessary. The exceptional intersection matrix is
negative definite, so \(\Delta\ge0\), strictly positive
if \(C'\) meets the exceptional set. Also \(K_{\rm rel}\)
has nonpositive coefficients: \(K_Y\cdot E_i\ge0\)
for each exceptional component on a minimal resolution
by adjunction, and the inverse exceptional matrix has
nonpositive entries. This sign requires no
\(\mathbf Q\)-Gorenstein assumption on \(X\).
Since \(C'\cong C\) is rational, smooth-curve adjunction
on \(Y\) gives the exact equality
\[
 \boxed{\quad \Delta-K_{\rm rel}\cdot C'
       =\frac{8(g+1)}{a}-2\ .\quad}
\]
In particular \(g\ge a/4-1\), with strict inequality
when the mark hits a singularity of the normalization.
Thus **no generically regular nonnormal carrier of
degree at least five and normalized sectional genus
zero can occur**. This applies beyond the sextic
rank-85 sector and is independent of local Milnor
bounds, including when the original nonnormal
surface has singular curves.

The same identity is not quartic-specific. For sole smooth support
of degree \(d\) and genus \(g_C\), kept generically regular on the
carrier, replace its right side by
\[
                 \frac{d(d-2+2g)}{a}-d-2g_C+2 .
\]
This follows from \(C^2=d^2/a\), \(C\equiv dH/a\),
and adjunction on its strict transform. For the rational quartic,
integrality of \((C')^2\) strengthens the lower bound on the
sectional genus to \(8g\ge2a+8-a\lfloor16/a\rfloor\)
when \(16/a\) is not integral, since then
\(\Delta\ge 16/a-\lfloor16/a\rfloor\).


### Normalized sectional genus one for a sextic

For a nonnormal member of a hypothetical sole-supported
\((6,6)\) pencil, if \(g=1\) the right side is \(2/3\).
Since \(C^2=8/3\), the square gap \(\Delta\) lies in
\(2/3+\mathbf Z\); nonnegativity makes \(\Delta=2/3\)
and gives \(K_{\rm rel}\cdot C'=0\). On each connected
exceptional block met by \(C'\), the inverse matrix has
strictly negative entries. Hence \(K_Y\cdot E_i=0\)
there for every component, so these blocks are configurations
of smooth rational \((-2)\)-curves and are Du Val.
The index of \(C\) at all such points divides nine.
In the marked ADE list the smallest possible correction
is \(2/3\), attained only by a single marked \(A_2^1\)
(type \(A_{r-1}^c\) contributes \(c(r-c)/r\); the only
other odd-index type is \(E_6\), of larger correction).
Thus there is exactly one singular point of \(X\) on the
mark and \(3C\) is Cartier on \(X\).

Moreover \(Y\) is rational. Its canonical divisor has
negative intersection with the nef pullback of \(H\)
(since \(K_X\cdot H=-6\)), so all positive plurigenera
vanish. An Albanese map would contract the rational
\(C'\), which has square two. The pullback of an
ample class under a nonconstant Albanese map is a
nonzero nef class orthogonal to \(C'\), contrary to the
Hodge index theorem. Thus \(q(Y)=0\) and Castelnuovo's
criterion applies. The Picard group of \(X\) injects
into the torsion-free Picard group of \(Y\).
Since \(9C\sim6H\), this forces \(3C\sim2H\) on \(X\).

Consequently an upstairs section \(e\) of \(2H\)
cutting \(3C\) has \(e^3\) descending (up to scalar)
to the actual sextic mate. The
[single-power conductor argument](conductor-power-test.md#the-local-test)
shows that at least one off-marked conductor point must
have a primitive cube-root ratio of geometric residues:
otherwise the ratio exponents are all one, the local
principal-unit test puts \(e\) downstairs, and \(S_2\)
extends it. A downstairs section of \(2H\) lifts to
an actual quadric, contrary to the established low-degree
carrier exclusion. In particular, the genus-one escape
cannot consist solely of conductor components having
one normalized branch of residue degree at most two
at their generic points. This does not classify the
allowed conductor or exclude genus at least two.


In fact the genus-one normalization is a degree-six Du Val
del Pezzo surface with \(H\sim-K_X\). On the rational
resolution \(Y\), use
\[
 0\longrightarrow \mathcal O_Y(K_Y)
  \longrightarrow \mathcal O_Y(K_Y+\pi^*H)
  \longrightarrow \mathcal O_{D}(K_D)\longrightarrow 0
\]
for a smooth general genus-one hyperplane section \(D\).
Since \(p_g(Y)=q(Y)=0\), the nonzero constant on \(D\)
lifts to the unique adjoint section. Its effective
divisor misses a general hyperplane (its restriction
there is nowhere zero), so it is exceptional.
Pushing it forward gives \(K_X+H\sim0\). Its exceptional
divisor is then the relative canonical divisor up to
linear equivalence; the coefficients are identified
numerically by the invertible exceptional intersection
matrix. Minimal-resolution discrepancies are
nonpositive, while the divisor is effective, so
it is zero. Thus all singularities of \(X\), not just
the on-mark \(A_2\), are Du Val. The special fiber in
this genus-one lane must be a linear image of an
anticanonically polarized degree-six Du Val del Pezzo
surface together with the actual conductor descent
above. This makes the lane a concrete projection and
gluing problem rather than arbitrary nonnormal sextics.


### The genus-one del Pezzo projection has its own length-twelve inverse test

Retain the anticanonical degree-six normalization \(X\) of
a hypothetical nonnormal pencil member in the sectional-genus-one
lane. More generally the following calculation applies to a
finite birational projection of such an \(X\) to a sextic,
generically regular along the marked quartic, for which its
quadric has order one along that mark. Let \(Y=X\cap f^*Q\)
denote the full inverse divisor of the marked target quadric
(so \(Y\sim2H\)), and write \(Y=C+R\) for its actual
Cohen--Macaulay residual curves. The mark \(C\) maps
isomorphically onto the quartic. Denote the two pulled-back
ruling bundles by \(A,B\), with conventions chosen so
the mark has degrees \((1,3)\). Then \(\deg_R(A,B)=(5,3)\),
since the total ruling degrees are \((6,6)\).
No component of \(R\) can map onto \(C\): this also follows
from generic regularity at \(C\) and the order-one cut.

Adjunction gives \(\omega_Y=\mathcal O_Y(H)\) and \(p_a(Y)=7\).
The two residual ideal sheaves on this Gorenstein curve are
\[
       \mathcal I_{C/Y}=\omega_R(-H),\qquad
       \mathcal I_{R/Y}=\omega_C(-H).
\]
For example \(\operatorname{Hom}_Y(\mathcal O_R,\omega_Y)\)
is the canonical module of \(R\), and the annihilator of
\(\mathcal I_{R/Y}\) is precisely \(\mathcal I_{C/Y}\).
This only uses that the two curves exhaust the generic
components with their multiplicities and have no embedded
points. From the first sequence
\(\chi(\mathcal O_Y)=\chi(\mathcal O_C)+\chi(\omega_R(-H))\),
using \(H\cdot R=8\), we get \(p_a(R)=2\).
The second residual ideal restricts injectively to \(C\)
and cuts the intersection \(C\cap R\), of length six
(\(-\deg\omega_C(-H)=6\)).

The target graph equation has bundle \(A^3B\).
It vanishes on the marked component, so its divided
section on \(R\) is intrinsically a section of
\[
                \mathcal I_{C/Y}\otimes A^3B
                        =\omega_R\otimes A^2 ,
\]
using \(AB=H|_Y\). This expression is valid whether or not
the mark is Cartier at the \(A_2\) point; no division by
a fictitious Cartier equation of the mark is needed.
It is nonzero at every associated point of \(R\):
outside \(C\) a generic point of a residual component
does not map into the target graph. It therefore embeds
\(\mathcal O_R\) in \(\omega_R\otimes A^2\) with a
finite cokernel of length
\[
 \chi(\omega_R\otimes A^2)-\chi(\mathcal O_R)
      =2p_a(R)-2+2\deg_R A=12.
\]
Call the support of this cokernel the residual inverse support.
Off \(C\) the residual ideal is the unit ideal in \(Y\),
so this is exactly the inverse cut of the graph there.
Thus full inverse support is equivalent to all twelve
residual lengths being supported at the at-most-six
points of \(C\cap R\). If \(R\) is smooth the cokernel
is the zero divisor of an ordinary line-bundle section,
so a length-one underlying meeting forces
\(K_R+2A\sim12P\) at that point.

This parallels the
[elliptic inverse octic](../../arguments/carriers/elliptic_double_inverse_construction.md#fiberwise-support-and-actual-descending-equations):
both reduce full inverse support to a length-twelve section
on a quadric residual curve, but here the source residual has
arithmetic genus two, and its second ruling has degree three,
rather than two. In particular the earlier double-cover
ramification argument does not simply transfer. The
calculation gives a geometric support test *before* the
cube-root conductor check. It neither produces a projection
passing the support test nor excludes all such projections.


### A coincidence bound without a global deck involution

Let \(R\) be a smooth projective curve, with ruling maps
\(u,v\) of degrees \(d,n\), such that the pair \((u,v)\)
is birational onto its image. At a point \(P\) with
\(u(P)\notin\{0,\infty\}\), let \(v\) have ramification index
\(r\), and suppose the finite graph equation \(v-u^k\)
has vanishing order \(M\) at \(P\). Then
\[
                         (r-1)M\le 2d(n-1).
\]
Normalize the closure of the off-diagonal part of
\(R\times_{\mathbf P^1_v}R\). Each projection from this
correspondence has total degree \(n-1\). The coincidence
divisor of the two \(u\)-maps has degree \(2d(n-1)\)
by pullback of the diagonal; it is defined on every
component because the pair is birational onto its image.
Near \((P,P)\) there are \(r-1\) normalized off-diagonal
branches, from the analytic form \(v-v(P)=z^r\) in
a local parameter. Along each branch the two graph
values agree to order at least \(M\); subtract these
values and use \(u(P)\ne0,\infty\) to get order at
least \(M\) for the coincidence itself. Summing gives
the bound.

For the elliptic inverse octic it recovers the exclusion
of a length-one meeting at a ramification point of the
degree-two ruling: contact at least thirteen against
bound twelve. In the smooth genus-two del Pezzo
residual lane, with reduced residual image, a length-one
meeting at a **nonendpoint** has contact at least
thirteen. Here \(d=5,n=3\), so at a totally ramified
point the bound permits at most ten. This excludes
total ramification there even when the degree-three map
is not Galois. It does not exclude simple ramification,
endpoints, or meetings at several points.


The same residual calculation applies to an anticanonically
polarized Gorenstein normalization of degree \(a\), under
the same generically regular, order-one, finite birational
projection and ruling conditions. The formulas are
\[
  p_a(R)=a-4,\qquad \deg_R(A,B)=(a-1,a-3),\qquad
  \operatorname{length}(C\cap R)=6,\qquad
  \operatorname{length}(\operatorname{coker}s')=4a-12 .
\]
In particular the
[genus-one quintic del Pezzo lane](../../arguments/carriers/quintic_conormal_and_factor_geometry.md#6-sectional-genus-one-forces-a-single-a4-normalization)
has residual length eight and ruling degrees \((4,2)\).
Its quadric order is one: a quintic cut on the quadric
could not contain \(2C\), by bidegrees. In the smooth
residual lane with reduced image, a sole underlying
meeting has graph contact at least nine. An endpoint is
impossible, since the degree-two ruling has order at most
two there whereas the cube of the other ruling has order
at least three. At a nonendpoint the coincidence bound is
eight for a ramification point, so there the meeting must
be unramified. Thus two of the filters on the elliptic
octic have a direct quintic analogue, while neither
establishes full inverse support or any descent.


### What the cube-root ratio requires of the actual double locus

In the genus-one sextic lane the full conductor on the del
Pezzo normalization is the invertible ideal
\(\mathcal O_X(-3H)\), by finite duality, since
\(\omega_X=\mathcal O_X(-H)\) and
\(\omega_S=\mathcal O_S(2H)\).
Thus the upstairs conductor is a Cartier divisor of degree
eighteen. The downstairs conductor ideal is the same
ideal pushed forward. Subtracting its Hilbert polynomial
\(3n^2-15n+19=\chi(\mathcal O_X((n-3)H))\) from that of
the sextic gives \(9n-8\): the actual downstairs conductor
scheme has degree nine and arithmetic genus nine. These
are scheme identities, not an assertion that a reduced
degree-nine curve is covered by a flat double cover.

For a curve in the closure of the ordered distinct pairs
\((p,q)\) on \(X\) over the same generic conductor component,
compare \(e(p)/e(q)\) in their common pulled-back frame
of \(\mathcal O_S(2H)\). This ratio is a constant cube
root because \(e^3\) descends. If that ordered-pair curve
is invariant under swapping, its ratio equals its inverse,
and hence is one. Also a nontrivial-ratio curve cannot meet
the diagonal above a point outside \(C\): near such a point
choose a common frame with both section values units, and
at coincidence their ratio specializes to one. Therefore
the required nontrivial ratio must occur on an ordered-pair
curve exchanged with a different one, with no diagonal
limit outside \(C\). In particular a generic pinch there
would rule out that curve as the source of the cube-root
gluing. This is a condition on projection centers and the
actual conductor, not on abstract normalizations.


### Plane model and a bounded identity for the del Pezzo projection

There is an explicit plane model for the genus-one sextic
normalization and its marked curve. Use the standard
[weak del Pezzo blowup marking](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/163120858B5311F1781BC26A3A4EF524/S001309150900039Xa.pdf/log_canonical_thresholds_on_gorenstein_canonical_del_pezzo_surfaces.pdf#page=4)
in degree six, with plane class \(l\), total exceptional
classes \(e_1,e_2,e_3\), and \(H=3l-e_1-e_2-e_3\).
The square-minus-two roots orthogonal to \(H\) are
\(e_i-e_j\) and \(\pm(l-e_1-e_2-e_3)\); the latter root
is orthogonal to all the differences. Thus an \(A_2\)
block is the chain \(E_1=e_1-e_2,\ E_2=e_2-e_3\) after
labeling the length-three infinitely near cluster.
The marked curve meets the second vertex: the alternative
would require \(2H-2E_1-E_2\) to be divisible by three
in the plane lattice, which it is not. This gives
\[
           3C'=2H-E_1-2E_2,\qquad C'=2l-e_1-e_2 .
\]
The extra orthogonal \(A_1\) root, if effective, is
disjoint from this strict mark.

Choose plane coordinates \([z:x:y]\) so its conic is
\(D=yz-x^2=0\), with parameterization
\([s^2:st:t^2]\). The cluster is at \((x,y)=(0,0)\)
in \(z=1\), with tangent \(y=0\), and third parameter
\(y/x^2=c\ne1\). This parameter is finite: the point
infinitely near in the intersection of the two prior
exceptional curves would make the older exceptional
curve have square \(-3\), prohibited by nefness of
the anticanonical class. The condition \(c\ne1\)
is exactly that the marked conic has no third assigned
multiplicity. A basis of the anticanonical sections
as plane cubics is
\[
     yz^2-cx^2z,\quad xyz,\quad y^2z,\quad
     x^3,\quad x^2y,\quad xy^2,\quad y^3 .
\]
Indeed their first three cluster conditions are vanishing
of the constant and the \(x\)-linear term, and the relation
between the \(x^2\) and \(y\) coefficients exposed by
substituting \(y=x^2(c+\cdots)\). On the conic, divide
by \(t^2\) for the first two base multiplicities.
The images span all binary quartics, and the kernel
is the two-dimensional space \(\langle xD,yD\rangle\).
The section \(e\) of \(2H\) cutting \(3C\) is represented
on the plane by \(D^3\); its strict divisor differs
by \(E_1+2E_2\) on the resolution as above.

An actual projection to the fixed quartic is therefore
four cubics \(F_0,F_1,F_2,F_3\): choose an identification
\(\phi\) of the source conic parameter with the specified
quartic parameter, lift each of its four degree-four
sections using the displayed basis, then add arbitrary
multiples of \(xD,yD\) to each lift. The identification
\(\phi\) must not silently be set to the identity:
the marked \(A_2\) point need not land at a torus
endpoint of the fixed quartic. The four sections
must still give a basepoint-free birational projection
on \(X\), generically regular along the mark. For such
a projection the actual descent of \(e^3\) is exactly
the bounded identity
\[
     G(F_0,F_1,F_2,F_3)=\lambda D^9,
        \qquad G\text{ homogeneous of degree six},\
               \lambda\ne0 .
\]
This is an identity of plane forms, not a congruence
on the conic and not an unbounded search over mate
degrees. It retains every possible off-conic inverse
point through the identity. Failure of the identity
would exclude the genus-one special member, not
special members of higher normalized sectional genus.

An equivalent chart useful for the cube-root obstruction
is the affine smooth quadric \(D=1\) in the three plane
coordinates before projectivizing. A successful identity
would give \(G(F)=\lambda\) there. If two lifted points
project to the same point in the image, their four
cubics differ by a scalar \(\xi\) with \(\xi^6=1\).
In the common downstairs frame the ratio of \(e\)
is then \(\xi^{\pm2}\); a nontrivial ratio is one of
the two primitive cube-root values. This gives a
finite polynomial interpretation of the ordered-pair
condition, without assuming that the conductor is
connected or has a single transposition monodromy.


### Cartier indices on a nonnormal fiber constrain the reduced pencil ramification

There is a local divisibility test which applies even when
the special member is nonnormal. Suppose a normal general
carrier has marked local Cartier index \(s\mid m\), and
one writes its actual special pencil member as
\[
                  H=u^{m/s}+AF ,
\]
up to a unit, where \(u\) cuts \(sC\) on the normal
carrier \(F=0\), and \(F\) cuts \(mC\) on \(H=0\).
This is precisely the presentation at the fixed \(A_2,A_5\)
above, and at a clean primitive point use \(s=1\) and
\(u=v\) in the earlier notation. Let the normalized
mark on the special member have local Cartier index
\(r\mid m\) over the point considered. Write \(w\)
for a function cutting \(rC\) on the normalization.
If \(e=\operatorname{ord}_C A\) is finite (the order
on the smooth marked curve, hence the local degree of
the reduced first-symbol pencil in these presentations),
then
\[
                       \frac{m}{\operatorname{lcm}(r,s)}
                                 \ \bigm|\ e .
\]
Indeed the normalized \(F\) is \(w^{m/r}\) times a unit.
The relation \(u^{m/s}=-AF\) has \(A\) nonzero at the
generic point of the mark, so \(u\) has order \(s\) there.
Let \(g=\gcd(r,s)\). On the normal special fiber
\(u^{r/g}/w^{s/g}\) is regular: the two orders along
the marked prime cancel, and the denominator has no
other local divisor. Raising this quotient to
\(m/\operatorname{lcm}(r,s)\) gives \(A\) times a unit.
Restrict to the smooth mark and compare orders.
This uses the actual Cartier equations and their units;
numerical indices of an arbitrarily chosen limit
surface would not imply the divisibility.

In the genus-one sextic normalization \(r=1\) away
from its unique on-mark \(A_2\), and \(r=3\) there.
At a clean point \(s=1\), so \(e\le8\) forces it to be
at that \(A_2\) and \(e=3\) or \(6\). Thus no genus-one
nonnormal member can absorb a clean simple ramification
point (\(e=2\)), or a clean collision at a smooth
point of the normalization. At an original fixed
\(A_2\) or \(A_5\) we have \(s=3\), so the genus-one
nonnormal member again requires \(3\mid e\), regardless
of which point on the normalization it hits. In
particular the unramified fixed collision cannot
specialize to a genus-one nonnormal member. These
are restrictions on *where* low-genus fibers can
carry the ramification, not an exclusion of higher
genus nonnormal members or of the marked fixed
\(A_8\) case.


### Sectional genus two leads to an adjoint conic pencil

Let a nonnormal sextic pencil member have normalized sectional
genus two. Keep \(L=\pi^*H\) on the minimal resolution \(Y\)
and \(C'\) for the strict mark. Normalization adjunction gives
\(\Delta-K_{\rm rel}\cdot C'=2\), so
\((C')^2\) is either one or two. Also \(K_Y\cdot L=-4\),
by hyperplane adjunction. Thus all plurigenera vanish,
and the Albanese map would contract the rational \(C'\) of
positive square, which is impossible by the Hodge index
theorem. As in the genus-one argument, \(Y\) is rational.

A smooth general hyperplane section has genus two. Its
canonical pencil lifts by adjunction, since \(p_g(Y)=q(Y)=0\),
to the complete pencil \(|K_Y+L|\). Write \(P+Z\) for its
moving and fixed parts. Restriction to a general hyperplane
is the basepoint-free canonical pencil of that section,
so \(L\cdot Z=0,\ L\cdot P=2\); \(Z\) is exceptional
for \(\pi\). Two different members of the moving pencil
have no common curve and give \(P^2\ge0\), whereas Hodge
index gives \(P^2\le4/6<1\). Thus \(P^2=0\) and the
moving pencil has no base points. Its fibers are connected:
otherwise its Stein factor has rational base, since \(Y\)
is rational, and \(P\) is pulled back from a line bundle
of degree at least two on that rational base. This would
give at least three sections, contrary to \(h^0(P)=2\).

The general fiber maps birationally to its image under
the composite \(Y\to X\to S\), as it meets the open set
where that map is an isomorphism. Its \(L\)-degree is two,
so its image is a smooth plane conic and the fiber is
rational. By adjunction \(K_Y\cdot P=-2\), whence
\(P\cdot Z=0\) and \(K_Y\cdot Z=Z^2\). On a minimal
resolution the left side is nonnegative for effective
exceptional \(Z\). Negative definiteness now gives
\(Z=0\). In particular
\[
       P=K_Y+L,\qquad K_Y^2=2,\qquad
       P\cdot C'=2-(C')^2 .
\]
Since \(C'\) has positive square it cannot be contained
in a fiber. Consequently it is a section of this conic
pencil, \((C')^2=1\), \(\Delta=5/3\), and
\[
                     -K_{\rm rel}\cdot C'=\tfrac13 .
\]
Thus unlike the genus-one del Pezzo lane, genus two
requires a **noncanonical point on the normalized mark**.
This is a conclusion about the normalization, not about
the already nonnormal original fiber.

There is further structure without classifying the conic
bundles. An exceptional curve horizontal for \(P\)
has \(P\)-degree one, and at most one such curve lies
over a given point of \(X\): otherwise a general conic
fiber, mapping isomorphically to a smooth plane conic,
would identify two points. A horizontal exceptional curve
is therefore a rational section, with \(K_Y\cdot E=1\)
and \(E^2=-3\). The other exceptional curves have
\(K_Y\cdot E=0\) and are vertical \((-2)\)-curves.
There are at most two distinct horizontal exceptional
images in \(\mathbf P^3\): all image conics go through
them; if three were noncollinear they would fix the
plane of every conic, and if collinear they contradict
the line--conic intersection bound. Writing the numerical
pullback of the mark as \(C'+Z_C\), the total coefficient
of \(Z_C\) on these horizontal exceptional curves is
\[
             Z_C\cdot P=\tfrac23 L\cdot P-1=\tfrac13 .
\]
The normalized local indices divide nine, so the positive
horizontal coefficients are either one \(1/3\), or
\(1/9\) and \(2/9\) at two points. This reduces the
genus-two lane to a conic family with a section, and
explicitly localizes the noncanonical behavior. It
does not yet decide which divisors descend through
the actual conductor.


### Two vertices force only index-three points on the normalized mark

In the genus-two conic lane, suppose there are two horizontal
exceptional sections \(E_1,E_2\). They are disjoint, since a
general fiber embeds in its conic and their two fixed image
vertices are distinct. The vertical numerical class
\(V=L-E_1-E_2\) satisfies \(V^2=6-3-3=0\). On the
orthogonal complement of the nef isotropic fiber \(P\),
the intersection form is negative semidefinite with
radical \(\mathbf R P\). Hence \(V\) is proportional
to \(P\), and intersection with either section gives
\[
                       L\sim E_1+E_2+3P
\]
(using rationality to pass from numerical to linear
equivalence). Intersecting with \(C'\) now gives
\(C'\cdot(E_1+E_2)=1\).

For the exceptional block containing the horizontal
curve met by \(C'\), the diagonal entry of the inverse
positive exceptional matrix is at least \(1/3\),
with strict inequality if that \((-3)\)-curve is
attached to any other vertex; this is the Schur
complement of the rest of the matrix.
Since the total horizontal coefficient of \(Z_C\)
is exactly \(1/3\), this block is an isolated
\((-3)\)-curve and the other horizontal block does
not meet the mark, even indirectly through its
vertical exceptional curves. The mark's local
index at the isolated \((-3)\) point is three
(the smooth rational exceptional single-curve
cyclic quotient, or its numerical index since this
singularity is rational). It uses square gap \(1/3\);
the remaining marked points are Du Val and use
total square gap \(4/3\). There can be no \(A_8\)
block: the rational resolution has Picard rank
eight and an ample pullback direction orthogonal
to all exceptional curves. Among the remaining
marked Du Val points, whose indices divide nine,
all local indices therefore divide three.
Consequently in the two-vertex genus-two lane
the normalized Cartier index of the mark is
exactly three. The previous divisibility test
then rules out a clean simple ramification over
such a member as well. The one-vertex conic
lane does not follow from this argument.


### The one-vertex genus-two case has no marked index nine either

Contract vertical \((-1)\)-curves of the conic bundle on
\(Y\) to a relatively minimal ruled surface. There are
six blowups in reverse, since \(K_Y^2=2\).
All components in a reducible fiber are smooth rational
and have square \(-1\) or \(-2\): their \(L\)-degree is
\(2+E^2\), nonnegative. Once a component reaches square
\(-2\) it cannot be blown up again. Therefore a reducible
fiber has one of two forms, directly from the blowup
sequence. Starting with two multiplicity-one \((-1)\)
ends, one may extend the chain between them by blowing
up a smooth point of an end. Its vertical exceptional
block is \(A_j\), using \(j+1\) blowups. Alternatively
one blows up the initial crossing of the two ends,
giving two multiplicity-one \((-2)\) leaves and one
multiplicity-two \((-1)\) curve. Further blowups extend
its multiplicity-two trunk. Its vertical exceptional
blocks begin with two separate \(A_1\)'s, then \(A_3\),
then \(D_j\) for \(j\ge4\), using \(j\) blowups in the
connected \(j\)-vertex cases. A section can meet only
a multiplicity-one component and does so transversely.

There is one horizontal \((-3)\) exceptional section
\(J\), and its coefficient in \(Z_C\) is \(1/3\).
If the mark meets \(J\), the earlier Schur-complement
argument gives an isolated \((-3)\) block and index
three. Otherwise let \(A\) be the positive intersection
matrix of a vertical block attached to \(J\), attached
at vertex \(i\). Its coefficient vector \(z\) solves
\[
                 A z=v+\tfrac13\epsilon_i,
\]
where \(v\) is the mark's contact vector on the block.
The central equation is \(\sum z_i=1\) over the attached
blocks. All coefficients have denominators dividing
nine because \(9C\) is Cartier. If a vertical block's
determinant is prime to three, \(z\) then has denominator
dividing three. The only blocks whose determinant
could raise this to nine in the six-blowup budget are
\(A_2,A_5\) from chains with two ends.

An attached \(A_5\) uses all six blowups, so \(z_i=1\).
The inverse \(A_5\) matrix has diagonal \(i(6-i)/6\)
and entries with denominator six.
Multiplying the attachment equation for \(z_i=1\)
by eighteen gives \(i(6-i)\equiv0\bmod3\).
Thus \(i=3\). The column of \(A^{-1}\) at \(i=3\)
has denominators dividing two, and \(A^{-1}v\)
has denominators dividing six. Thus \(z\) has
denominators dividing six and nine, hence three.

An attached \(A_2\) uses three blowups. Its
\(9z_i\) is \(2\bmod3\) by the inverse matrix with
diagonal \(2/3\) and off-diagonal \(1/3\).
There is room for at most one more attached block
(at least two blowups); its contribution to the
central equation after multiplying by nine is
either \(0\bmod3\) (determinant prime to three) or
\(2\bmod3\) (a second \(A_2\)). Neither gives zero
modulo three in the sum, so no \(A_2\) attaches.
Unattached vertical blocks cannot have a marked
index nine: they are Du Val, of rank at most six,
and the only possible odd local indices beyond
three dividing nine would require at least \(A_8\).

This proves that \(3(C'+Z_C)\) is integral on
the resolution. To pass from numerical to actual
Cartierness, work over the completed local
normalization at a marked point. The line bundle
of \(3(C'+Z_C)\) has cube trivial there because
\(9C\) is Cartier, and is trivial on the reduced
exceptional tree (all components are rational and
its degrees are zero). After a choice of cube
trivialization, the resulting finite étale
cube-root torsor is trivial on the reduced fiber:
its units are constants and have cube roots.
Finite étale covers are unchanged by nilpotent
thickening, so this trivialization extends
formally. Formal functions and properness give
actual triviality near the exceptional fiber,
and pushforward gives Cartier \(3C\) by normality.
Faithful flatness transfers the local Cartier
property from completion. Since \(C^2=8/3\)
excludes index one globally, **every genus-two
normalization has marked Cartier index three**.

In particular neither sectional genus one nor
two can absorb a clean simply ramified point
(\(e=2\)) of the reduced first-symbol map. At
an original \(A_2\) or \(A_5\) fixed point these
normalizations both require \(3\mid e\).
A higher-sectional-genus special member is not
restricted by this argument.


## Sectional genus three: rationality and the possible adjoint maps

A nonnormal sextic member of normalized sectional genus
three still has a rational minimal resolution. Indeed
\(K_Y\cdot L=-2\), so the Kodaira dimension is negative,
and the normalization adjunction identity gives
\[
       \Delta-K_{\rm rel}\cdot C'=\tfrac{10}{3},
       \qquad (C')^2\in\{0,1,2\}.
\]
If \(q(Y)>0\), the negative Kodaira dimension would make
\(Y\) ruled over a positive-genus curve. Its ruling contracts
the rational \(C'\), forcing \((C')^2=0\).
A contracted irreducible curve of square zero on this
fibration is the entire support of its fiber: it meets
the fiber with number zero, so cannot meet any other
component, and fibers are connected. Therefore every
exceptional component meeting \(C'\) is horizontal for
this ruling. Such an exceptional curve has arithmetic
genus at least one. Writing its square as \(-n_i\),
one has \(K_Y\cdot E_i\ge n_i\).
The diagonal entry of the inverse positive exceptional
matrix at that component is at least \(1/n_i\),
so any such intersection contributes at least one to
\(-K_{\rm rel}\cdot C'\). There must be an intersection
with the exceptional set since \(C^2=8/3\) is fractional.
But \((C')^2=0\) gives \(\Delta=8/3\) and requires
\(-K_{\rm rel}\cdot C'=2/3\). This contradiction
rules out irregularity, hence \(Y\) is rational.

The complete adjoint system \(|K_Y+L|\) now has three
sections and restricts to the canonical system on a
smooth genus-three hyperplane section. Write its moving
and fixed parts as \(P+Z\); then \(L\cdot P=4\),
\(L\cdot Z=0\), and \(Z\) is exceptional.
Hodge index gives \(0\le P^2\le 16/6\).
The following are the remaining geometric possibilities.

- If the adjoint map is composed with a pencil, its
  connected base is rational and the moving class is
  twice the fiber class. This pencil cannot have a
  base point on \(Y\): that would give multiplicity
  at least two for \(P\) and \(P^2\ge4\).
  The fiber has \(L\)-degree two, so embeds as a
  rational conic as before. Intersecting with the
  fiber gives \(Z\cdot\text{fiber}=0\), and then
  negativity gives \(Z=0\). Consequently
  \(K_Y^2=-2\) and \(C'\) is a section of the conic
  pencil with square zero (its fiber intersection
  is \((2-(C')^2)/2\)).
- If the map is generically finite, it is basepoint
  free. The only possibility with a base point would
  be \(P^2=2\) with one simple blowup leaving square
  one and a birational map to the adjoint plane.
  On that blowup the canonical intersection with
  the moving line class would have to be \(-3\).
  Instead it is \(K_Y\cdot P+1=-1+P\cdot Z\),
  a contradiction. Thus \(P^2\) is the degree of
  the adjoint map.
- For degree one, its general adjoint line is
  rational and \(K_Y\cdot P=-3\). This gives
  \(P\cdot Z=0\) and then \(Z=0\) as above.
  Hence \(K_Y^2=-1\). In the plane marking supplied
  by this map, \(L=4P-\sum_{i=1}^{10}e_i\):
  the hyperplane sections are quartics through ten
  blowup points counted successively. The mark
  maps to a line with square one on \(Y\), or to
  a conic with square zero, since it has
  \(P\)-degree \(2-(C')^2=1\) or \(2\).
- For degree two, the Stein factor is a normal double
  plane (finite flat by normality of the surface and
  smoothness of the base). The general adjoint
  curve has genus \(1+P\cdot Z/2\).
  This is an adjoint double plane, not the local
  double-plane model used for the degree-nine
  Milnor calculation.

These reductions do not give the normalized Cartier
index in genus three. They separate a conic lane, an
adjoint plane lane, and a double-plane lane in which
the actual conductor and ramification must be tested.


### The one-vertex genus-three conic lane still has no marked index nine

In the genus-three conic lane write \(L=2F-K_Y\), with
\(F\) the rational fiber and \(C'\) a section. Exceptional
curves horizontal over the pencil are again sections:
the general fiber embeds as a conic. Now they have square
\(-4\), since \(K_Y\cdot E=2F\cdot E=2\).
There are at most two vertices, as before. Assume only
one horizontal \(J\). Its coefficient in \(Z_C\) is
\(Z_C\cdot F=(2/3)L\cdot F-1=1/3\).
There are ten vertical blowups of a ruled surface
(\(K_Y^2=-2\)), with the same fiber configurations as
in genus two, because \(L\) is still nef and
\(L\cdot E=-K_Y\cdot E\) on vertical components.
Here \(\Delta=8/3\).

For an attached vertical chain \(A_{n-1}\), attached
at \(i\), let \(z_i\) be its coefficient at attachment.
The equation \(A z=v+\epsilon_i/3\) is unchanged.
The horizontal equation has right side \(4/3-v_J\),
where \(v_J=C'\cdot J\) is zero or one. In units of
ninths this means \(\sum 9z_i=12\) or \(3\).
Chains with determinant prime to three, and all
\(D\)-blocks, have denominator at most three since
\(9C\) is Cartier. The only attached chains which can
raise the index to nine have \(n=3,6,9\), with costs
\(3,6,9\) blowups, respectively. In an \(A_2\) the
attachment contribution \(9z_i\) is \(2\bmod3\).
In an \(A_5\) it is \(1\bmod3\) if the attachment
raises the index: if \(i=3\) the column has denominator
two and cannot raise it; otherwise the inverse
formula gives
\[
         9z_i=\frac{i(6-i)+3M_{ik}}2\equiv1\bmod3,
         \qquad M_{ik}=\min(i,k)(6-\max(i,k)).
\]
The mark is at a single multiplicity-one component
\(k\), or absent, in each fiber.

Thus the chains raising the index must spend at
least nine blowups, by the horizontal equation
modulo three (or the cost of an \(A_8\) alone).
The possible combinations are three \(A_2\)'s,
one \(A_2\) and one \(A_5\), or one \(A_8\).
There is then no remaining exceptional block
elsewhere: a single further blowup on a fresh
fiber produces two \((-1)\)'s, and these ordinary
chain fibers already include all their \((-2)\)'s.
Also \(v_J=0\): the minimum attachment sum already
exceeds three in units of ninths, using the inverse
diagonal and integrality (for \(A_8\) integrality
forces \(i=3\) or \(6\)).
Any unattached \(A_8\) supplying index nine on its
own also fails: it leaves just one blowup, so \(J\)
would be isolated with coefficient \(v_J/4\),
not \(1/3\).

None of the attached possibilities gives
\(9\Delta=24\):

- For three \(A_2\)'s the contact contribution on
  each is at most eight; achieving 24 would require
  all three contacts at their attachment vertices,
  which would give attachment sum 24 instead of 12.
- For \(A_2+A_5\), the first contributes at most
  eight. In the \(A_5\) the contact contribution
  \(9z_k\) is at most fifteen: substituting
  \(k=1,2,3,4,5\) in the inverse formula, the only
  larger integral value with \(i\ne3\) is sixteen
  for \(i=k=2\) or \(4\), already too large in the
  attachment sum. Thus the total is at most 23.
- For \(A_8\), take \(i=3\) by reflection.
  The attachment sum 12 gives
  \(\min(3,k)(9-\max(3,k))=6\),
  so \(k=1\) or \(7\). Its contact contribution
  is ten or sixteen, not 24.

As in genus two the numerical index at most three
promotes to Cartierness of \(3C\) by the cube torsor
on the reduced rational exceptional tree. This
extends the clean simple-ramification obstruction
to the genus-three **one-vertex conic** lane.
It says nothing about its two-vertex case or the
two generically finite adjoint-map cases.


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
Here the sum is over the line intersections.
Thus \(3\le N\le5\).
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
\(3C\); its actual Cartierness follows from the same
cube torsor argument on the exceptional rational trees.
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
Formal cube-torsor descent again gives Cartier \(3C\).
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

A private cluster of traversal three has length \(k\ge3\),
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
