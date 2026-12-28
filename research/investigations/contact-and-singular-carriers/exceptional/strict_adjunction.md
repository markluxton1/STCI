# Normalized adjunction for an integral full exceptional cut

Provisional proof, 24 December 2026. The checkout used here is
1132587e7c8522d30556664d9b88dfd2c5e3aec1. The separate comparison
with the [strict rank argument](strict_rank.md)
uses that provisional note only where stated.

## 1. Scope and notation

Work over an algebraically closed field of characteristic zero. Suppose
two actual homogeneous equations \(F,G\) of degrees \(a\le b\) in
\(\mathbf P^3\) have proper intersection supported solely on the fixed
smooth rational quartic \(C=C_0\), and both have order at least two
along \(C\). On \(U=\operatorname{Bl}_C\mathbf P^3\) use \(H\) for the
hyperplane pullback and \(E\) for the exceptional divisor. Write \(S,T\)
for the individual strict transforms, \(W=S\cap T\), and assume that
the whole scheme \(D=W\cap E\) is integral. Singularities of \(D\) and
nonnormality of \(S\) are allowed, including at the same point.

Apply
[R-0077](https://github.com/markluxton1/STCI/blob/1132587e7c8522d30556664d9b88dfd2c5e3aec1/research/results/connected_normal_directions.md)
and
[R-0153](https://github.com/markluxton1/STCI/blob/1132587e7c8522d30556664d9b88dfd2c5e3aec1/research/results/integral_exceptional_cut.md).
On the exceptional product put the base factor first. Then
\[
 \begin{gathered}
 H|_E=(4,0),\qquad E|_E=(7,-1),\qquad D\in|(d,e)|,\\
 S\sim aH-eE,\quad T\sim bH-eE,\qquad a,b\ge3e,\quad e\ge2,\\
 ne=ab/4-e^2,\qquad nd=7ab/4+7e^2-4e(a+b).
 \end{gathered}
\]
In particular \(n\ge 5e/4>e\). Locally \(W=(h,t^n)\) with \(t=0\)
cutting out \(E\) and \(h\bmod t\) cutting out \(D\).
Let \(P,Q\) be the binary multipliers of the equation of \(D\) in the
two restrictions to \(E\). They are coprime. Put
\[
 c=\deg P=4a-7e-d,\qquad r=\#\operatorname{Supp}(P),\qquad
 c_*=\sum_{x:\operatorname{ord}_xP\ge2}\operatorname{ord}_xP .
\]
Here \(c>0\) by R-0153 and \(c_*\le\min\{c,2(c-r)\}\). Two useful
identities are
\[
 n+e=ab/(4e),\qquad 7e-d=16e^2/a+4e^2c/(ab).                \tag{1}
\]
The equation \(F\) is integral. In fact every irreducible factor has
proper nonempty intersection with \(G\) and hence vanishes along
\(C\). Its initial form has positive degree on a generic exceptional
fiber. The product on that fiber cuts the integral generic fiber of
\(D\), so there is just one factor with multiplicity one. The same
reasoning applies to \(G\).

Write \(X\to S\) for the finite normalization, \(\pi:Y\to X\) for
its minimal resolution, and \(g\) for the genus of the normalization
of a general plane section of \(F=0\). The pullback of such a section
to \(Y\) is smooth and integral and computes this genus. Indeed the
basepoint-free system has two-dimensional image and is birational
onto its image, so this follows from Bertini in characteristic zero.
Write \(\Gamma\subset X\) and \(\Gamma'\subset Y\) for the strict
curves over \(D\), and \(\bar D\) for the smooth normalization of all
three curves. The maps \(\Gamma'\to\Gamma\to D\) are finite birational,
as proper nonconstant maps of integral curves. Put
\[
 p_D=p_a(D)=(d-1)(e-1),\qquad p'=p_a(\Gamma'),\qquad
 \gamma=g(\bar D).
\]
We use the same letters \(H,E\) for their pullbacks throughout.

## 2. The vertical divisor and the exact genus identity

On \(X\) put \(V=E-\Gamma\). On \(Y\) put
\[
 \pi^*\Gamma=\Gamma'+R,\qquad E=\Gamma'+Z .
\]
Here \(\Gamma\) is \(\mathbf Q\)-Cartier and \(V\) is effective, with
\[
 n\Gamma=\operatorname{div}_X(G'),\quad
 bH\sim n\Gamma+eE,\quad
 nV=\operatorname{div}(w)\quad\text{near the roots of }P.       \tag{2}
\]
The first divisor uses the pulled-back section defining \(T\).
At the generic point of \(D\), \(S\) is regular because its restriction
to \(E\) is generically reduced. The Cartier divisor of the mate on
the finite normalization has pure codimension one and has no inverse
curve over a point, so its complete support is \(\Gamma\) with
multiplicity \(n\). The cycle of \(V\) pushes to the vertical fibers
of \(P\) with their multiplicities by the projection formula.
Over any root of \(P\), in local trivializations one has
\[
 F'=wG'+t^n v,\qquad v\text{ a unit near }D,\qquad
 w|_E=P/Q.                                                    \tag{3}
\]
Indeed \(G'\) generates modulo \(t\) along this part of \(D\), so
R-0153 gives (3). Restriction to \(E\) identifies \(w|_E\) by
cancellation of the local equation of \(D\). On \(X\), taking
divisors gives the last equality of (2) near these points.

In particular \(R\) is effective and exceptional, \(Z\) is an
effective integral divisor, and \(Z-R=\pi^*V\) is effective. The
projection formulas give
\[
 H^2=a,\quad H\Gamma=4e,\quad E\Gamma=7e-d,\quad
 HV=0,\quad EV=-c,\quad \Gamma V=ec/n.                      \tag{4}
\]
Let \(B\) be the divisorial conductor on \(X\). Finite duality gives
\[
 K_X=(a-4)H-(e-1)E-B
\]
up to linear equivalence. Indeed \(S\) is a Cartier surface in the
smooth blowup with \(K_U=-4H+E\), and the dual of its finite
normalization as a module is the conductor ideal in the common
function field. See [Stacks, finite dualizing modules](https://stacks.math.columbia.edu/tag/0BUK)
and [comparison with duality](https://stacks.math.columbia.edu/tag/0BUL).
Use numerical pullback for any Weil divisor on \(X\), taking its
strict transform plus the unique exceptional correction of
intersection zero against every exceptional curve. The exceptional
intersection matrix is negative definite. Its negative has
nonpositive off-diagonal entries and inverse with nonnegative entries.
Thus \(K_Y-\pi^*K_X\le0\) since each exceptional curve has
nonnegative canonical degree by adjunction and minimality.

Define
\[
 A_0=2-4e+\frac a2+\frac{ad}2-\frac{ad}{2e}.
\]
Then
\[
 \boxed{2g=A_0+\frac a{4e}(ec-B\Gamma)+\frac eb(K_XV-c).}       \tag{5}
\]
To see this, intersect (2) with \(K_X\), using \(K_XH=2g-2-a\).
Adjunction on the exceptional product or direct substitution gives
\[
  (K_X+E)\Gamma=2p_D-2+ec-B\Gamma .
\]
This retains the **arithmetic** genus of \(D\) and identifies the
exact conductor subtraction. Substituting \(E\Gamma=7e-d\),
\(p_D=(d-1)(e-1)\) and (1) gives (5). On the resolution the same
calculation gives
\[
 \begin{aligned}
 (K_X+E)\Gamma
   &=2p'-2+Z\Gamma'+K_YR,\\
 B\Gamma&=2(p_D-p')+ec-Z\Gamma'-K_YR.                       \tag{6}
 \end{aligned}
\]
Here \(K_X\Gamma=K_Y(\Gamma'+R)\) by numerical pullback, and
\((K_Y+\Gamma')\Gamma'=2p'-2\) since \(\Gamma'\) is a Cartier
curve on the smooth surface. In particular (6) allows the inverse
curve to be singular and to be a proper partial normalization of
\(D\).

There is a useful lower bound
\[
 K_XV\ge-c_*.                                                \tag{7}
\]
Every irreducible component of \(\pi^*V\) is contracted by \(H\).
Its self-intersection is negative by Hodge index as \(H^2=a>0\).
By adjunction its canonical degree can be negative only on a smooth
rational \((-1)\)-curve and then is \(-1\). No such curve is
\(\pi\)-exceptional. For a root \(x\) of \(P\) of multiplicity \(h\),
the nonexceptional components over it have integral coefficients
\(z_i\) in \(\pi^*V\) and map onto the fiber with positive degrees
\(f_i\) satisfying \(\sum z_i f_i=h\). This accounts for at most
\(h\) in negative canonical degree.

When \(h=1\) the unique nonexceptional component \(L\) has coefficient
and mapping degree one. It has \(EL=-1\) and
\((\Gamma'+R)L=e/n>0\) by (2). Thus \(E-L\) meets \(L\), because
\(E-L\) is effective integral and contains the support of
\(\Gamma'+R\) near \(L\). Consequently \(L^2\le-2\). This proves (7).


## 3. Pointwise conductor subtraction

For a point \(p\in D\) let \(\delta_p(D)\) be its delta invariant,
and \(\delta'_p\) the sum of the delta invariants on \(\Gamma'\)
over \(p\). Let
\[
 k_p=\operatorname{length}\mathcal O_{D,p}/(P)
     =\sum_{y\in\bar D,\ y\mapsto p}\operatorname{ord}_y P
\]
with zero value off the multiplier. Put \(B_p=(B\Gamma)_p\),
\(Z_p=(Z\Gamma')_p\) and write \(R_p\) for the part of \(R\)
over that point. The subscript on an intersection denotes the entire
contribution over \(p\). Then
\[
 \boxed{B_p=2(\delta_p(D)-\delta'_p)+k_p-Z_p-K_YR_p.}          \tag{8}
\]
For a branch version, let \(u_y,u'_y\) be the conductor exponents
of the Gorenstein curves \(D,\Gamma'\) on the common normalization.
Then
\[
 u_y+\operatorname{ord}_y P
  =u'_y+\operatorname{ord}_y
      \big((\pi^* B+Z-K_{\rm rel})|_{\Gamma'}\big),
 \qquad K_{\rm rel}=K_Y-\pi^*K_X .                           \tag{9}
\]
The last order is computed on the single branch of the curve on
\(Y\) by rational linearity on the locally Cartier summands.

Here are details justifying the local assertion. Locally in the
smooth threefold write \(\Omega\) for a nowhere-zero volume form
and \(\eta\) for the residue of \(\Omega/F'\) on \(S\). On \(Y\)
the divisor of the rational form \(\eta/t\) is
\[
 -\pi^*B+K_{\rm rel}-\Gamma'-Z .
\]
This follows from finite duality for \(\eta\) and the definition of
numerical pullback. Taking the ordinary logarithmic residue at the
generic point of \(\Gamma'\) gives the same rational differential
on \(k(D)\) as taking the iterated residue on \(U\), up to sign.
One may compare at the smooth generic transverse intersection.
Taking \(E\) first, the restriction \(F'|_E=P\cdot h_D\) gives
a local generator of the dualizing sheaf on \(D=(h_D=0)\) divided
by \(P\). Its order on the normalization is
\(-u_y-\operatorname{ord}_y P\). Taking \(\Gamma'\) on \(Y\)
first, adjunction gives a generator on \(\Gamma'\) times the local
coefficient after removing the simple pole. Its normalized order is
\(-u'_y-\operatorname{ord}_y((\pi^*B+Z-K_{\rm rel})|_{\Gamma'})\).
The assertion that a dualizing generator has order minus the
conductor exponent is again finite duality, now for a Gorenstein
curve. This proves (9).

For such a curve the sum of the branch exponents at a point is
twice its delta invariant. For example if \(A\subset\bar A\) is
the normalization and \(J\) the conductor, dualizing the sequence
with quotient \(\bar A/A\) over the one-dimensional Gorenstein
ring \(A\) gives \(\ell(A/J)=\ell(\bar A/A)\) by local duality.
Adding the latter length gives \(\ell(\bar A/J)=2\delta\).
The same normalization sequence or the divisor projection formula
computes \(k_p\). Summing (9) therefore yields (8). Indeed
\((\pi^*B\cdot\Gamma')_p=B_p\), since \(\Gamma\) is
\(\mathbf Q\)-Cartier and the exceptional corrections pair trivially
with numerical pullbacks. Similarly
\((-K_{\rm rel}\cdot\Gamma')_p=K_Y R_p\).

The value \(B_p\) has an interpretation directly on \(S\). For every
irreducible curve \(J\subset\operatorname{Sing}(S)\) write
\(\alpha_J=2\delta_J\) for twice the delta invariant on a general
transverse curve section at a general point. This includes vertical
singular fibers. Let \(l_{J,p}\) be the sum of the orders of \(G'|_J\)
on all branches of \(J\) over \(p\), using the strict equation.
Then
\[
 B_p=\frac1n\sum_J\alpha_J l_{J,p}.                          \tag{10}
\]
Indeed the pushforward of the conductor cycle along \(J\) has
coefficient \(\alpha_J\), computed by a general transverse section
on an open set where normalization restricts to its smooth
normalization. Equivalently use the preceding length calculation on
the one-dimensional Gorenstein local ring at \(\eta_J\), with residue
field degrees included. The projection formula for \(n\Gamma\) from
(2) proves (10). Thus every normal point of \(S\) contributes
\(B_p=0\), regardless of the singularity of \(D\).

For comparison, on a local smooth threefold with coordinates
\(u,v,t\), take
\[
 E=(t),\qquad F'=v^2-u^3,\qquad G'=qF'+t^n
\]
with \(q\) a unit. The whole cut on \(E\) is an integral cusp,
\(P\) is a unit and \((F',G')=(F',t^n)\). The normalization
\(u=s^2,v=s^3\) is smooth, \(\Gamma'\) is smooth, \(Z=R=0\)
and \(B_p=2\). This realizes the full arithmetic genus loss of one
at this point in (6). The model uses only the local structure,
with no assertion of a pair of global homogeneous equations.
It rules out dropping the conductor subtraction using that local
structure alone.

## 4. Branch compensation and the global lower bounds

Let \(N_P\) be the number of points of \(\bar D\) over the \(r\)
roots of \(P\). Write \(R_{\rm away}\) for the degree of the
ramification divisor of the degree-\(e\) map \(\bar D\to C\)
away from those fibers. Then
\[
 \begin{aligned}
 Z\Gamma'&\ge
 \sum_{y\in\bar D,\ P(y)=0}
  \left\lceil \frac{\operatorname{ord}_y P}{n}\right\rceil
 \ge N_P,\\
 2\gamma-2+N_P&= e(r-2)+R_{\rm away}.                         \tag{11}
 \end{aligned}
\]
For the first inequality, the divisor \(Z\) is integral on \(Y\)
and dominates \(\pi^*V\), whose branch order on the normalized curve
is exactly \(\operatorname{ord}_y P/n\) by (2)–(3). The second
identity is Riemann–Hurwitz in characteristic zero. In particular
the estimate treats a ramified point of \(D\to C\) and a singular
point with several branches differently.

Combining (5)–(6) and (11) gives the exact formula
\[
\begin{split}
 2g={}&2+\frac a4(r-5)+\frac{ad}{4e}+\frac eb K_XV\\
 &+\frac a{4e}
 \big[2(p'-\gamma)+R_{\rm away}
       +(Z\Gamma'-N_P)+K_YR\big].                            \tag{12}
\end{split}
\]
All four terms in brackets are nonnegative. In particular
\[
 \boxed{2g\ge 2+\frac a4(r-5)+\frac{ad}{4e}-\frac{ec_*}b.}    \tag{13}
\]
Dropping the nonnegative bracket in (12) while retaining the actual
\(K_XV\) is equivalent to the conductor bound
\[
 \boxed{B\Gamma\le 2p_D-2+ec-e(r-2)=2d(e-1)+e(c-r).}         \tag{14}
\]
For instance a reduced multiplier gives \(B\Gamma\le2d(e-1)\)
even if every branch value of the normalized cover is a root of
the multiplier.

Here is a second estimate when one can locate the nonnormal points.
Let \(\mathcal N\) be the finite set of points of \(D\) at which
\(S\) is nonnormal. For \(p\in D\) write
\[
 M_p=\sum_{y\mapsto p}\left\lceil
              \operatorname{ord}_y P/n\right\rceil .
\]
Then (8)–(11) give
\[
 B\Gamma\le\sum_{p\in\mathcal N}
              \big(2\delta_p(D)+k_p-M_p\big),                  \tag{15}
\]
and (5), (7) yield
\[
 2g\ge A_0+\frac a{4e}(ec-B\Gamma)
                   -\frac eb(c+c_*).                         \tag{16}
\]
Either (14) or (15) can be used in (16). More sharply one can keep
the actual normalized ramification in (12), the actual
\(K_YR\), or the full branch data in (9). At every point outside
\(\mathcal N\), (8) recovers the entire arithmetic genus correction
and the entire contribution \(k_p\).

For using a threshold of the form \(A_0+c(e-1)(5e-2)/(2b)\), (13)
and (1) simplify to
\[
 \begin{aligned}
 2g-A_0-\frac{c(e-1)(5e-2)}{2b}\ \ge\
 &(a-3e)(a-4e)+\frac{7a}2-8e\\
 &+\frac{(e+1)(e-2)c}{2b}
   -\frac a4(c-r)+\frac e b(c-c_*).                          \tag{17}
 \end{aligned}
\]
This is a numerical comparison only. Repeated roots and small
\(a/e\) can make its right side too small to imply the desired
threshold. No assertion that the right side is uniformly positive
is needed for any of the preceding formulas.


## 5. Which points above a multiplier root can be nonnormal

There are restrictions on the set in (15) beyond the total length
of \(P\) on \(D\). Work over one root \(x=0\) of multiplicity \(h\).
After taking a local frame of \((a-b)H\) from the original space,
\(w\) in (3) is well-defined modulo \(t^n\) near the entire
exceptional fiber. Indeed \(G'|_E\) is a nonzerodivisor on \(E\),
so \(G'\) remains a nonzerodivisor on every \(iE\), by the natural
filtration. The quotient \(F'/G'\) modulo \(t^n\) exists near the
points of \(D\) by (3), and away from \(D\) on that fiber by
invertibility of \(G'\). Uniqueness glues the quotients as a section
of \((a-b)H\) on the indicated part of \(nE\).

If \(h\ge2\), write
\[
 w=x^h\cdot\text{unit}+t f
\]
by lifting the base function \(P/Q\) from the curve to the original
space in the chosen frame. A lift of the form \(x^h\cdot\text{unit}\)
exists by lifting \(x\) and the residual unit separately. Thus
\(f|_{E_x}\) is a section of
\(\mathcal O_{E_x}(-E)=\mathcal O_{\mathbf P^1}(1)\).
For such lifts the section is independent of the choices in a fixed
frame, since terms in the difference divided by \(t\) still contain
a factor of \(x\) or \(t\). Equivalently, it is the normal derivative
of \(w\) along a fiber where its entire differential tangent to \(E\)
vanishes.

**Local test.** At any multiplier point \(p\), if \(dG',dw\)
are independent in the ambient smooth threefold, \(S\) has an
isolated singularity of type \(A_{nk_p-1}\). Consequently the
following necessary conditions hold.

* Over a simple root, every nonnormal point on \(D\) is singular
  on \(D\) or ramified for the map of the smooth locus to the base.
  Indeed \(dw|_E\) is a nonzero multiple of \(dx\), so independence
  already holds on \(E\) at any smooth unramified point.
* Over a repeated root with \(f|_{E_x}\ne0\), at most one **smooth**
  point of \(D\) can be nonnormal on \(S\). At every other smooth
  point \(dw=f\,dt\ne0\), and \(dG'\) is independent of \(dt\)
  since \(G'|_E\) cuts out \(D\) there.
* If \(h\ge2\) and \(f|_{E_x}=0\) identically, the whole fiber is
  singular on \(S\), by (3) and \(n>1\). In this last case a
  positive-dimensional singularity through the indicated points
  might still be confined to the fiber. A separate global argument
  is needed to force a nonvertical singular curve.

For the local test, choose coordinates \(u=G',z=w,y\). The restriction
\(t_0(y)=t(0,0,y)\) has order \(k_p\), by the length of the quotient
by \((G',w,t)\) computed on \(D\). Since \(n\ge3\),
\[
 F'=uz+t^n v
\]
has invertible Hessian in \(u,z\), and the equations of the critical
section in these two variables give \(u,z\) both divisible by
\(t^{n-1}\) on that section. Thus \(t\) there is a unit multiple of
\(t_0\), and the critical value has order \(nk_p\). Translating by
the section and completing squares gives the asserted type.
For clarity, after the translation the terms of order at least two
in \(u,z\) are a quadratic form in these two variables with an
invertible symmetric coefficient matrix of power series. A constant
linear change supplies a unit first pivot, and completing squares
and taking roots of units gives two new parameters with invertible
linear part. The remaining pure \(y\)-series of order \(nk_p\)
is likewise a pure power after a change of parameter. These steps
work formally and over \(\mathbf C\) analytically. See also the
[Greuel–Pfister splitting lemma](https://arxiv.org/abs/2507.17078).
In particular such a point is normal and has \(B_p=0\) by (8).

If the [strict rank argument](strict_rank.md)
is used, an independent-differentials point pays \(nk_p-1\)
negative squares, improving the local \(k_p(n-1)\) estimate by
\(k_p-1\). The adjunction formulas (5)–(17) do not depend on that
topological input.

## 6. Scope

The arithmetic genus in (5) is exact. The simultaneous singularities
of \(D\) and nonnormality of \(S\) are measured by (8)–(10).
The lower bounds (13)–(16) recover part of this correction from
ramification and from the support of the vertical divisor. To
recover the uncorrected arithmetic genus everywhere would require
a new bound on the actual conductor orders in (10), or a separate
compensation for their contribution. The cusp example shows the
pointwise issue. Nothing here excludes every integral full cut,
and a reduced horizontal direction alone does not imply the
scheme hypothesis of §1.
