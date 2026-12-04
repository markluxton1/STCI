# Degree-nine sextic: double-plane singularities

**Review candidate.** Local case analysis of the rank-one Hessian sector for the [degree-nine sextic gcd](sextic_degree_nine_gcd.md). The [cubic-cone analysis](sextic_degree_nine_cubic_cones.md) establishes the comparison formulas for residual singularities and the mixed Cartier class at crossings. The negative-index bound is thirteen at each fixed point. The geometric case analysis remains a candidate for independent review.

Source: [frontier development](https://github.com/markluxton1/STCI/blob/research/translated-cycle-frontier-review/research/investigations/translated-cycle-frontier/milnor-budgets-and-marked-cuts.md). The original branch is retained.

### A local double-plane Cartier test

Over \(\mathbf C\), write a completed normal rank-one-Hessian germ as
\(x^2=g(t,y)\), with squarefree \(g\), via the splitting lemma.
The projection of a smooth marked curve is immersive: its tangent
lies in \(x=0\). Straighten its projected equation to \(y=0\);
on the curve write \(x=a(t)\). If \(a=0\), the projected branch
is in the discriminant and \(y\) cuts \(2C\). At a singular point
\(C\) is not Cartier by embedding dimension, so its index is
exactly two. Otherwise \(y=0\) has two distinguished, different
lifts generically. If \(h=P+xQ\) cuts \(mC\), its norm is, after
rescaling \(h\) by the square root of a base unit,
\[
                      P^2-gQ^2=y^m .
\]
Consequently, for odd \(m\), **every normalized discriminant
branch meets the projected marked curve with even order**.
Reduce along that branch and compare orders in \(P^2=y^m\).
This is stronger than parity of the total order, which already
holds because \(g(t,0)=a(t)^2\).

For \(m=2k\), eligible signs on each discriminant branch are
\(P/y^k=\pm1\). If the signs agree, then the mark already admits
\(kC\) as Cartier. In fact \(P\pm y^k\) are coprime in the base:
a common prime would divide \(y\), but \(y\nmid P\) because the
divisor includes only one lift of \(y=0\). Thus the factorization
\((P-y^k)(P+y^k)=gQ^2\), with all of squarefree \(g\) in one
factor, gives \(P\pm y^k=2R^2,2gS^2\), in a suitable order
(absorbing units and possible signs). Then \(P=R^2+gS^2\) and
\(Q=\pm2RS\), so \(h\) is a square. The argument applies
automatically if \(g\) is irreducible. In particular a
nonramified mark at a rank-one point with irreducible
discriminant cannot be the source of an even local Cartier index
on the normal quintic. These statements about indices pass
from completion to the original local ring by faithful flatness
on the corresponding rank-one reflexive module.

The branchwise odd-index obstruction extends to a weighted
arrangement: each discriminant branch must see an even
\(\sum_i n_i I_i\), where \(I_i\) is the order of the projected
branch's equation on its normalization and projected coincident
branches are counted with their pushed-forward weights. This
formula assumes no projected support component lies in the
discriminant; the norm has precisely those projected weights.
For the two equal odd balanced weights, only discriminant
branches seeing *different* parities can obstruct. A smooth
discriminant branch transverse to the shared tangent sees both
orders one and provides no obstruction. Thus this test does not
recover centered trace or rule out the balanced pair in general.

### A degree-nine sextic residual gcd needs more than simple elliptic points

Use the three simple elliptic hypersurface
[normal forms](https://intlpress.com/site/pub/files/_fulltext/journals/ajm/2012/0016/0003/ajm-2012-0016-0003-a003.pdf#page=5).
The \(\widetilde E_6\) model is the ordinary triple point,
already contributing \((s,T,\mu_-)=(2,2,6)\).
For \(\widetilde E_7\) the double-plane discriminant is an ordinary
quartic with four distinct tangent lines. A smooth projected
curve is transverse to at least three and cannot have an odd
Cartier multiple by the norm test.

For \(\widetilde E_8\) use the weighted form
\(x^2=\prod_{i=1}^3(y-\lambda_i t^2)\) with distinct \(\lambda_i\).
An odd Cartier mark must project tangent to the common line
\(y=0\), by the norm test, and cannot be a ramification component.
On the degree-one simple elliptic resolution the chart
\(x=t^3X,\ y=t^2Y\) has exceptional elliptic curve
\(X^2=\prod(Y-\lambda_i)\), completed by \(P_\infty\).
This is the weighted blowup of weights \((3,2,1)\); the chart
\(t=0\) on the exceptional weighted sextic has a single point
at infinity, smooth and not an ambient quotient point.
The strict transform of \(t=0\) meets the exceptional curve
once there, so \(\mathcal O_D(-D)=\mathcal O_D(P_\infty)\).
The smooth mark is a graph over \(t\) and meets the exceptional
in its finite chart. Pullback of a Cartier \(mC\) requires
\(m(P-P_\infty)=0\) in the elliptic group. At a ramification
point \(P=(0,\lambda_i)\) the difference is a nonzero two-torsion
point, impossible for odd \(m\). Thus all three plane branch
intersection orders are exactly two, \(x|_C\) has order three,
and the first-symbol order is \(s=3\) (the normal \(x\) derivative
has order three and the \(y\) derivative at least four).
Choose \(z=y-y|_C(t)\). In the blowup chart \(z/t^2\) cuts
the marked strict transform transversely in the exceptional
direction, since the double cover is unramified there. A mate
cutting \(9C\) has exceptional order nine. Hence
\((z^9/h)|_C\) has order \(18-9=9\), giving \(T=3\).
The negative index is eight by the simple elliptic resolution
formula, with exceptional square \(-1,\ p_g=1,\ b_1=2\).

The two permitted elliptic rows obey \(T=s\),
\(\mu_-\ge2T\), and \(\mu_-\ge8(s-T)\).
Adding both rows to the previous three-\(\ell\) argument
does not alter any contradiction. Therefore **some fixed
non-Du-Val point in the degree-nine row is not simple
elliptic**. This leaves other minimally elliptic points
and higher geometric genus; the statement is not a
classification of all singularities of gluing type.

## Eighth pass: the remaining double plane has a cubic discriminant

Let \(x^2=g(t,y)\) be the fixed double plane, and let
\(\nu=\operatorname{mult}_0(g)\). Blow up the **plane base**
at its origin, with exceptional line \(E_b\) and strict
discriminant \(g'\), then take the normalized double cover
\(X\) over this blowup. In a chart with exceptional parameter
\(t\), write \(x=t^k X_1\), \(k=\lfloor\nu/2\rfloor\).
The new equation is \(X_1^2=t^\epsilon g'\),
\(\epsilon=\nu-2k\), so the blowup cover is normal.
Write \(D=\eta^*E_b\) for the full exceptional Cartier divisor
and \(D_{\mathrm{red}}\) for its underlying curve.
This is not the ordinary point blowup of the surface.

Here the same Milnor-form calculation works with an explicit
genus term. The trace decomposition of the new double cover
over the plane blowup \(B\) is
\(\eta_*\mathcal O_X=\mathcal O_B\oplus\mathcal O_B(kE_b)\).
For \(k=2\) the second summand has \(H^1\) of dimension one
(use the two exceptional quotients \(\mathcal O_{\mathbf P^1}(-1)\)
and \(\mathcal O_{\mathbf P^1}(-2)\)); the first has no \(H^1\).
Thus the old \(p_g\) is one plus the residual genera.
The relative canonical divisor is \((1-k)D\), either by
the double-cover branch formula or by pulling back the
residue \(dt\wedge dy/(2x)\) in a blowup chart.
Since \(D^2=-2\), its square for \(k=2\) is \(-2\).
Resolving any residual singularities adds their local
canonical terms orthogonally, and the link Betti-number
difference is \(b_1(D_{\mathrm{red}})\) by the same collapse
argument as for a cubic cone. Hence for \(\nu=4,5\),
\[
   \mu_-(S)=8+c-b_1(D_{\mathrm{red}})
                   +\sum_R\mu_-(R),
\]
where \(c\) counts reduced exceptional components and \(R\)
the residual points of the normalized plane blowup.

The degree-nine fixed budget first gives \(\nu\le5\) from
\(\mu(g)=\mu(S)\le23\) and \(\mu(g)\ge(\nu-1)^2\).
The double plane is Du Val for \(\nu\le2\), so consider
\(\nu=5,4\).

### Multiplicity five is too expensive

The exceptional curve of the cover is a double rational
line, so the baseline is nine and the residual budget
at most four. In particular every residual point is Du Val.
At a root of multiplicity \(j\) of the initial quintic
on \(E_b\), the local plane branch curve of the residual
double plane is \(t g'=0\), with
\(I(t,g')=j\). The plane Milnor addition formula gives
\(\mu(tg')=\mu(g')+2j-1\ge2j-1\), allowing \(\mu(g')=0\)
at a smooth point. Over all roots this consumes at least
\(10-\#\mathrm{roots}\ge5\) residual directions, contrary
to the budget.

### Multiplicity four violates the mixed Cartier condition

By the odd norm test, any discriminant branch transverse in
direction to the projected smooth mark must have even
multiplicity (its intersection with that mark is its
multiplicity). Thus the total quartic tangent multiplicity
is even in every direction other than the marked direction,
and it is even there as well because the total is four.
The initial quartic is a square. The new exceptional divisor
is the sum of two rational sections \(D_++D_-\) meeting over
its root directions. Each has \(D\cdot D_i=-1\).
There are either two doubled directions (baseline nine,
residual budget four), or one quadruple direction (baseline
ten, residual budget three). All residual points are Du Val.

Write \(w=D_+\cdot D_-\), and let \(u\) be the intersection
of the strict mark with \(D_+\). If \(a,b\) are the
exceptional coefficients in the genuine Cartier pullback,
\[
              a+b=9,\qquad a+w(a-b)=9u.
\]
Here the strict mark meets the full exceptional Cartier divisor
once because its projection is smooth over the parameter of
the plane blowup. In a smooth direction of \(D\), \(u=0\) or
\(1\). In the two-direction case the residual parameters
are \(n,k\) (model \(UV=t^n\) or \(t^k\) preserving \(t\)),
with \(n+k\le6\) and \(w=1/n+1/k\). If the mark is smooth
on \(D\), label it on the positive section. Then
\(1\le b\le4\) and \(w=b/(9-2b)\); in the range
\(2/3\le w\le2\) only \(b=3,w=1\) is possible.
It would have \(n=k=2\), but the unmarked crossing
congruence fails for \(a-b=3\).

At a marked crossing of this two-direction case, the source
is \(u=p/n\), \(0<p<n\), and at the other crossing
\(k\mid d=a-b\). The odd integer \(d\), with \(|d|\le7\),
satisfies
\[
             (nk+2k+2n)d=9k(2p-n).
\]
Consequently \(k\) is odd, hence one or three.
For \(k=1\), \(n=2,3,4,5\) gives respectively
\(3n+2=8,11,14,17\), none dividing a nonzero admissible
\(9(2p-n)\). For \(k=3\), the choices \(n=2,3\) give
zero or \(\pm9\) on the right after dividing by \(k\),
while \(d\ne0\) and the left coefficient is at least sixteen.
Thus no two-direction case survives.

At the unique quadruple direction the exceptional section
is tacnodal. The [tacnode calculation](sextic_degree_nine_cubic_cones.md#a-tangent-line-and-conic) with
residual budget three gives \(A_1\) or \(A_3\), with
\(w=3/2\) or \(1\) respectively. A marked crossing has
\(u=1/2\) in either case, forcing \(a=b=9/2\).
At a smooth direction, only \(w=1,\ b=3\) is numerically
possible as before. In \(A_3\) the two axial branches each
have class of order two (their axial orders are \(2,2\)),
so unmarked Cartierness requires \(a-b\) even, contrary
to \(a-b=3\).

We conclude that the required multiplicity-two fixed point
in the degree-nine sextic row is a double plane with
**multiplicity-three discriminant**. Branchwise parity
further limits the tangent directions to a triple
direction at the mark or a simple direction at the
mark and a doubled direction elsewhere. It does not
yet decide either cubic-discriminant case.


### A simple marked direction of the cubic discriminant is also impossible

In the multiplicity-three case use \(x=tX_1\) over the plane
blowup, so the equation is \(X_1^2=tg'\) and the full
exceptional fiber is \(2L\). The reduced \(L\) is rational,
\(L^2=-1/2\) numerically, and the strict mark meets \(L\)
with number \(1/2\) since the exceptional parameter on the
smooth mark has order one. Therefore the genuine mate pulls
back with divisor \(9C'+9L\).

If the marked direction is a simple root of the cubic, then
\(g'_Y\) is a unit there (where \(Y=y/t\)); the residual
point is \(A_1\) with coordinates \((t,g',X_1)\).
Write \(a'(t)=a(t)/t\); it has order at least one by
branchwise parity (the contact with a tangent smooth
discriminant branch is even and at least four for the
total cubic). In the residual local ring
\(X_1-a'(t)\) cuts \(C'+L\): on \(t\ne0\) use
\(g'_Y\) a unit, and at generic \(L\) the exceptional
orders of \(X_1,t\) are one and two.
The pulled-back mate is therefore a unit times
\((X_1-a')^9\) at the mark. Downstairs \(g_y|_C\) has
order two (this is the simple-root condition), and
\(a\) has order at least two. Thus the first-symbol
order is \(s=2\), and \(x-a(t)\) generates the
saturated first quotient. Its pullback is
\(t(X_1-a')\). The order of the power–socle ratio
is nine, so \(2T=9-2=7\), impossible for the actual
integral divisor \(T\). The argument uses the mixed
Cartier divisor, not Cartierness of \(9C'\) separately.
Consequently the remaining cubic discriminant has one
**triple tangent direction, the marked tangent**.


## Ninth pass: the remaining double plane also fits the old inequalities

The sole double-plane discriminant still unaccounted for has
multiplicity three and unique (marked) tangent. By Weierstrass
preparation, absorbing the unit into \(x^2\), and by a shift in
\(y\), write
\[
         x^2=y^3+b(t)y+c(t),
 \qquad \operatorname{ord} b\ge3,\quad \operatorname{ord} c\ge4 .
\]
The projected mark is now a graph \(y=f(t)\) of order at least
two. If \(\operatorname{ord}c=4\), the weighted leading
form is \(E_6\). If \(\operatorname{ord}b=3\) and
\(\operatorname{ord}c\ge5\), it is \(E_7\). In the remaining
case \(\operatorname{ord}c=5,\ \operatorname{ord}b\ge4\),
it is \(E_8\). In each case the omitted terms have strictly
larger weights in the corresponding simple hypersurface
normal form, hence do not change its Du Val type. Thus an
unhandled point has \(\operatorname{ord}b\ge4\), \(\operatorname{ord}c\ge6\).

Now take the weighted blowup of weights \((3,2,1)\) on
\((x,y,t)\). On the chart containing the strict mark set
\(x=t^3X,\ y=t^2Y\). The exceptional weighted curve is the
integral Weierstrass cubic
\[
              D:\quad X^2=Y^3+b_4Y+c_6
\]
completed by a single smooth point \(P_\infty\). The ambient
weighted quotient points are off \(D\): at infinity \(X,Y\)
are both nonzero and their weights are coprime. The curve
is smooth at infinity, and the weight-one coordinate \(t\)
cuts it simply at \(P_\infty\). Hence the exceptional
conormal is \(\mathcal O_D(P_\infty)\), with \(D^2=-1\).
The transform is normal near \(D\) since it is a hypersurface
there and is smooth at all smooth points of \(D\). In the
displayed chart the canonical residue \(dt\,dy/(2x)\)
acquires factor \(t^{-1}\), so the relative canonical
divisor is \(-D\).

The earlier blowup calculation now gives
\(\mu_-(S)=10-b_1(D)+\sum_R\mu_-(R)\): the added geometric
genus is one by formal functions (positive degree twists
on the integral genus-one curve have \(H^1=0\)); the relative
canonical square is \(-1\); and the component count gains one.
The topological Betti-number difference is \(b_1(D)\) as
before. If \(D\) is smooth the point is simple elliptic.
If \(D\) is nodal, the sole possible residual point has at
most four negative directions and is Du Val; its quadratic
form has rank at least two, from the node in \(X,Y\).
If \(D\) is cuspidal it has at most three negative directions,
also Du Val. In either case the residual points are \(A\)-type.

The strict mark meets \(D\) once in the finite chart, with
\(t\) still its parameter. The pullback divisor of the
actual mate is \(9C'+9D\). Locally at the mark \(h/t^9\)
therefore cuts \(9C'\). If the mark meets a smooth point
\(P\) on \(D\), it cannot have \(X(P)=0\):
such a point is a smooth Weierstrass ramification point,
with \(2(P-P_\infty)\sim0\) by the function \(Y-Y(P)\).
The class is nonzero (a function with the sole simple pole
\(P_\infty\) would make the integral arithmetic-genus-one
cubic isomorphic to \(\mathbf P^1\)). But \(9C\) Cartier
requires \(9(P-P_\infty)\sim0\) by restriction of the
pullback to \(D\). This works also for the singular integral
cubic. Thus at a smooth mark \(X(P)\ne0\), the first symbol
has order three, and \(y-f(t)\) lifts as \(t^2\) times a
first-quotient generator upstairs. The ratio
\(((y-f(t))^9/h)|_C\) then has order \(18-9=9\).
This gives \((s,T)=(3,3)\).

If the mark is at the singular point of \(D\), the transform
is singular there (a smooth surface cannot cut its singular
exceptional divisor to order one on a smooth strict branch).
The residual marked index divides nine, because \(h/t^9\)
really cuts \(9C'\). The low-rank \(A\)-type list consequently
leaves only \(A_2\), whose marked values are \(s'=T'=1\).
It matters that this row is seen in the \(Y\) first-quotient
slot, as the two normal coordinates have different weights.

- At a **node** of \(D\), use the parameterized Morse lemma
  in \(Y\) to write the residual model \(X^2-V^2=t^3\)
  up to a unit on the right, with \(\partial V/\partial Y\)
  a unit. On the strict mark both \(X,V\) have order one:
  the two factors have orders one and two. Thus the
  first derivative in \(X\) has minimal order and the
  \(Y\) class generates the saturated quotient.
- At a **cusp** of \(D\), the rank-two Hessian of \(A_2\)
  consists of the \(X^2\) term and a nonzero \(t^2\) term
  (a \(tY\) term would give rank three, and there is no
  \(Y^2\) on \(D\)). Along the strict mark \(X\) has order
  one, whereas the \(Y\) derivative has order at least two.
  Again the \(Y\) class is the required generator.

Consequently the old first symbol has order \(3+s'=4\)
(the \(X\) derivative has the factor \(t^3\), the \(Y\)
derivative \(t^4\)). The old quotient generator \(y-f(t)\)
lifts to \(t^2(Y-f(t)/t^2)\), and the exponent in \(h\)
is nine. Thus the order of the old power–socle ratio is
\(18-9+s'+2T'=12\), giving \((s,T)=(4,4)\).
The negative index is at least eleven in the nodal case
and twelve in the cuspidal one.

All new rows have \(T=s\), \(\mu_-\ge2T\), and
\(\mu_-\ge8(s-T)\). They therefore do not provide the
missing contribution in any of the three original
\(\ell\)-row contradictions. Combined with the [cubic-cone cases](sextic_degree_nine_cubic_cones.md), this would remove the degree-nine gcd row, subject to independent verification of the local coverage. In particular, for a
hypothetical **characteristic-zero singleton \((6,6)\) pair
on the fixed quartic, \(\deg E\ge10\)** without making a
Du Val assumption on the pencil. This is a bound on the
quadric residual gcd of actual equations, not a proof of
nonexistence of the remaining degree-ten-or-higher cases.
