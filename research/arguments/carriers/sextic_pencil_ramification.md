# Sextic pencil ramification and transverse cuts

**Reviewed transverse slice and primitive collision bounds (R-0131, R-0132), and scoped fixed-point ramification calculations.** The generic multiplicity-nine pencil has eight moving primitive points in the degree-ten gcd row. Retain the actual local generator presentations. A normal special member has isolated singularities; nonnormal special members are a different regime.

Source: [commit-pinned frontier proof](https://github.com/markluxton1/STCI/blob/5709f6a6e7d8ac1661ddff16b124b95905780d27/research/investigations/translated-cycle-frontier/sextic-pencils.md). The original proof and unresolved cases are retained. See the [PR #214 independent review](https://github.com/markluxton1/STCI/pull/214#pullrequestreview-6200821431) and the linked Result records for the exact reconstructed proof scopes.

## A transverse-cut test and a general rank bound

Over an algebraically closed field of characteristic zero, let an actual CI have sole smooth support \(C\)
and generic multiplicity \(m\). At a common singular point choose a
local parameter \(t\) along \(C\), whose zero slice is transverse to \(C\), and let \(q=0\) be a smooth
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
For \(m=2\), write \(a=A_u(0)\), \(b=A_v(0)\) after the
perturbation, and \(A(t,0,0)=c t^e+O(t^{e+1})\), \(c\ne0\).
Choose the perturbation so \(b\ne0\) and \(4a-b^2\ne0\).
The Hessian block in \((u,v)\) is then invertible, and
the implicit critical solution has leading terms determined by
\[
  2a u+b v=-c t^e,\qquad b u+2v=0.
\]
In particular \(u=-2c t^e/(4a-b^2)+O(t^{e+1})\) and
\(v=bc t^e/(4a-b^2)+O(t^{e+1})\); both have order \(e\).
All higher terms in the implicit system contribute only at
higher order. This proves the same order conclusion for \(m=2\).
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
[reduced cubic Milnor formula](marked_surface_modification_lemmas.md#the-negative-index-after-one-blowup-of-a-reduced-cubic-cone).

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
part splits \(U,V+s\). More explicitly the two critical
equations, with \(B\) a unit and holomorphic in these
coordinates, give \(V=-s+O(s^2)\) and \(U=O(s^3)\):
the \(V\)-equation has leading term \(BU\) and the
remaining forcing term \(-3sBV^2\); the \(U\)-equation
has leading term \(B(s+V)\).
In the critical value the product \(B(s+V)U\) has order
at least five and \(U^3\) order at least nine, while
\(-sBV^3\) has nonzero leading term \(B(0)s^4\).
The residual singularity is therefore \(A_3\).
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
In the unscaled coordinates \((s,U,B)\), the cubic
initial equation is
\[
 U\bigl(U^2+B((1+c)s+\beta' U+\gamma'B)\bigr).
\]
The conic is smooth because \(1+c\ne0\); its restriction
to the line \(U=0\) has two distinct linear factors, and
both crossings have \(s\ne0\), since \(\gamma'\ne0\).
Thus the second blowup has a reduced line-and-conic
exceptional divisor with both crossings in the indicated chart.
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

## Retired lift example and redundant moving bound

The specified (14,14,2) residual pencil has gcd degree seven; the [projective Milnor budget R-0121](../../results/projective_milnor_negative_index_budget.md) gives a budget of 85 directions. The pencil would require eleven moving \(A_8\) points, using 88 directions. The [degree-nine gcd bound R-0124](../../results/singleton_sextic_residual_gcd_nine.md) includes this application. The original slice proof is retained at the [source](https://github.com/markluxton1/STCI/blob/5709f6a6e7d8ac1661ddff16b124b95905780d27/research/investigations/translated-cycle-frontier/sextic-pencils.md#the-14142-residual-pencil-does-not-lift-to-a-singleton) for its independent local Hessian mechanism. Do not repeat the superseded restriction that the global moving-point budget requires ADE fixed points.

The [special-fiber conductor comparisons](../../investigations/sextic-special-fiber-descent/README.md) bound marked charges in the two necessary degree-ten profiles. They do not exclude the degree-ten sector; the companion low-genus and Hodge routes retain their hypotheses and unverified geometric gates.
