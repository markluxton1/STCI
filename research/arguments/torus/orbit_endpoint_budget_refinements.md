# Simultaneous endpoint budgets and moving tangent contacts

## Scope and the two budgets

Work over an algebraically closed field of characteristic zero with an
actual proper homogeneous CI of degrees \(a,b\) supported only on
\(C=C_{1,1}\), so \(4m=ab\). The local mark chart is
\([1:t:Ut^3:Vt^4]\), with \(p=(1,1)\) and \(q=U/V\).
The opposite incoming chart has \(U'=V^2/U^3,V'=V^3/U^4\) and
preserves \(q\). Its physical parameter is \(y/w=q/t\).

At each end orient the coordinates so that the incoming weights are
\((0,1,3,4)\); for the opposite end use the reversed coordinates.
Write \(\mu,\nu\) for the least weights of the two forms in that
orientation. Let \(P\) range through the irreducible factors of
their incoming gcd, with degree \(d_P\) and weight \(\lambda_P\).
Include the coordinate factors. Write \(n_P>0\) for the generic
intersection length on \(P=0,\rho=0\) of the two normalized
equations
\(\rho^{-\mu}F(z,\rho x,\rho^3y,\rho^4w)\) and
\(\rho^{-\nu}G(z,\rho x,\rho^3y,\rho^4w)\).
This is the vertical cycle multiplicity *before* saturation, not
the exponent of \(P\) in the gcd.

The two identities already proved in [the endpoint resultant
bounds](orbit_resultant_bounds.md#counting-the-two-boundary-divisors)
and [the second weight constraint](orbit_resultant_bounds.md#a-second-constraint-on-the-same-factors)
are, in this incoming orientation,
\[
 \sum_P n_P(d_P,\lambda_P)
 =(4ab-a\nu-b\mu,\,3ab-\mu\nu)=:(S,B).
\]
The identical computation works for whole translated arrangements.
It uses the complete cycle: non-torus boundary curves change the
comparison. The existing intersection proof on a projective bundle
also gives the weight budget for the reversed orientation, since a
degree-\(d_P\) form of weight \(\lambda\) has reversed weight
\(4d_P-\lambda\). For the singleton,
[Hellus–Hübl, Theorem 1.2(a,b)](https://arxiv.org/abs/1312.7661v2)
in particular ensures an incoming common factor through \(C\) at
each end, and all minimal primes of either extreme ideal have height
one. It does not determine the vertical multiplicities; this theorem
concerns the characteristic-zero singleton, not arbitrary arrangements.

Changing generators can change the budgets without changing the
source. If \(G\) is replaced by \(G+LF\), with homogeneous \(L\)
of degree \(b-a\), lowering its minimum incoming weight from
\(\nu\) to \(\nu-c\), then modulo the first normalized equation
the new second is \(\rho^c\) times the old second. On the first
normalized hypersurface \(\rho\) cuts exactly its incoming divisor,
with multiplicities. Additivity of the Cartier intersection with the
second equation therefore adds \(c\) copies of that divisor to the
vertical cycle, increasing the two totals by \(c(a,\mu)\).
This is a presentation effect, not a changed embedded interior.

## What the two budgets determine about a horizontal end

Here call an end horizontal relative to the quadric test if the
quadric \(Q=xy-zw\) does not divide the incoming gcd. Define
\[
 c_P=\operatorname{ord}_{\eta=1}P(1,1,\eta,\eta),\qquad
 E=\sum_P n_Pc_P.
\]
Coordinate factors contribute zero. No noncoordinate irreducible
factor here restricts identically to \(Q\), by the horizontal
hypothesis. The vertical cycle in the mark chart is the cycle of
the raw normalized equations at the endpoint, with the same generic
lengths \(n_P\): on substituting \([1:t:Ut^3:Vt^4]\) into the
ambient normalized family, change variables from \((\rho,t)\)
to \((\rho t,t)\) and divide by the units \(t^\mu,t^\nu\).
The quadric test line is \(U=V=\eta\), so \(E\) is its vertical
intersection multiplicity at the mark. This is **not** the fiber
dimension of the contracted vertical module over \(p\).

In particular for one factor the equations require
\(n_P=S/d_P\) and \(B=\lambda_P S/d_P\); for two factors with
different weight/degree ratios they determine the two lengths by
a nonsingular linear system. Actual lengths must be positive
integers. In general if \(c_P=\alpha d_P+\beta\lambda_P\) for
every factor then \(E=\alpha S+\beta B\). Otherwise allowable counts
are constrained by both integer rows. These are necessary tests.

For instance if only \(A=z^2y-x^3\) and \(z=0\) can occur,
allowing zero to denote an absent factor, then \(E=n_A=B/3\) and
\(n_z=S-B=(a-\mu)(b-\nu)\); the second summand cannot be spent on
the torus. In the opposite incoming orientation \(A\) becomes
\(y^3-xw^2\) in the original coordinates.

The refined horizontal bound is
\[
 \boxed{\,3E\le \min(S,B,4S-B).\,}
\]
Indeed restrict \(P\) to the smooth quadric. In the Segre chart
\([sc:tc:se:te]\), the curve \(C\) is defined by
\(s^3e-t^3c=0\); the restriction has multiplicity \(c_P\)
on this divisor because its Laurent equation on the quadric
vanishes to order \(c_P\) in the normal mark coordinate.
Thus the type \((d_P,d_P)\) contains \(c_P\) times a divisor of
type \((3,1)\), giving \(d_P\ge3c_P\).
In the affine chart \(z=1\) the restriction is a weight polynomial
in \(x,y\) with \(w=xy\); it contains \((y-x^3)^{c_P}\)
so \(\lambda_P\ge3c_P\). Reversal gives
\(4d_P-\lambda_P\ge3c_P\). Summing proves the bound.
The source *STCI-horizontal-ends.md*, §3 gives an alternative
weight-only comparison by moving the test quadric, taking a degree-three
plane cover and blowing up its incoming origin; the simultaneous class
calculation above retains the stronger three-row bound. The alternative
source argument is not a separate accepted proof route here.

For both horizontal ends write \(W\) for the sum of the two
weight spans. Restrict the homogenized normalized pair to the
line \(q=1\) in the mark torus, and remove the largest common
power \((U-1)^r\) in the two rows. The original binary resultant
at \(p\) has order \(E_0+E_\infty\), since both original spans
are used and no vertical endpoint curve contains the test line.
It is the determinant of the Sylvester presentation at the generic
vertical factors as in [endpoint interpolation](orbit_endpoint_interpolation.md#keep-the-two-ends-of-the-same-parameter).
Removing the common power subtracts \(rW\) by bihomogeneity.
The residual rows on this line meet properly near the mark, with
total intersection length \(J\) over the punctured parameter line
and \(j_0,j_\infty\) at the ends. The local identity is therefore
\[
 E_0+E_\infty=rW+J+j_0+j_\infty.
\]
It uses the two rows themselves, not their separate endpoint fibers.
The [strict contact and local rescaling refinement](horizontal_end_rescaling.md)
shows that equality with W is impossible for a singleton with both ends
horizontal and determines the difference between the raw and projective
residual intersection lengths at each horizontal end.

## When the two outer cubics are forced by tangent motion

Keep sole support and suppose the generic transverse algebra is
curvilinear of length \(m>1\). The tangent direction in the fixed
mark plane defines a rational map of the longitudinal projective
line to \(\mathbf P^1\), extending to a morphism of degree \(h\).
In this section test by a general affine line through \(p\)
instead of \(q=1\); define
\[
 K_i=\sum_{P\text{ at end }i} n_P\,\operatorname{mult}_p P(1,1,U,V).
\]
The general line intersects each vertical prime with its ordinary
multiplicity at \(p\); the quadric is allowed in this section. Take the
general line in the fixed mark chart. Reversal is a local automorphism
there, preserving ordinary multiplicities. When E_i is defined,
\(K_i\le E_i\).
The lower and upper incoming weights are \((\mu_i,\nu_i)\), and
\(W=4(a+b)-\sum_i(\mu_i+\nu_i)\).

We have
\[
 \boxed{\,W+(m-1)h\le K_0+K_\infty.\,}
\]
Take the binary resultant of the actual stripped and homogenized
orbit equations with *their full weight spans*. Its divisor on the
mark torus comes from the endpoint curves: over each generic
height-one factor only the vertical pieces remain, and the
Sylvester cokernel computes their lengths. The horizontal support
projects to a point, not a divisor. Both spans are positive; for
the singleton the [one-eigenform argument](orbit_mark_forcing.md#why-small-eigenforms-survive)
would otherwise force balance, impossible here. The restriction
to the general line through \(p\) has a common mark parameter
\(u\) to first order and not to higher common order, by generic
curvilinearity and the choice of line. Cancelling it from both
rows subtracts \(W\) from the resultant order. The residual rows
give the \(h\) tangent hits on the punctured line, counted with
multiplicity. Choose the test line to avoid exceptional fibers,
where the transverse Hilbert function changes; a constant tangent
map has no hits for a general choice.

Near a hit in an interior parameter \(s\), finite flatness and
Nakayama identify the local algebra with \(k[[s]][u]/(u^m)\):
\(u\) is a transverse generator and its \(m\)-th power is zero
generically, hence everywhere by torsion-freeness. The other
mark parameter satisfies \(v=\gamma(s)u+O(u^2)\).
On the line \(v=cu\), cancelling \(u\) leaves the ideal
\((u^{m-1},\gamma(s)-c+O(u))\). The determinant of multiplication by
the second row on the free module with basis \(1,u,\ldots,u^{m-2}\)
has order \((m-1)\operatorname{ord}_s(\gamma(s)-c)\), by triangularity.
The residual endpoint contributions are nonnegative; summing the
interior hits proves the lower bound.

On the other hand, every noncoordinate \(P\) through \(p\)
except the incoming cubic \(A=z^2y-x^3\) restricts nontrivially to
\(U=1\): otherwise \(P\) would vanish on the dense torus of that
irreducible cubic and be an associate of it. The degree in \(V\)
of this restriction is at most \(\lfloor\lambda_P/4\rfloor\)
and bounds the ordinary multiplicity of \(P\) at \(p\). The
cubic \(A\) is simple there and has weight three. Hence
\[
 4K_i\le B_i+n_{A,i},\qquad 3K_i\le B_i.
\]
In particular for \(j\ne i\),
\[
 n_{A,i}\ge
 4\big(W+(m-1)h-\lfloor B_j/3\rfloor\big)-B_i.
\]
Set \(p_i=3\) if the incoming cubic occurs and \(p_i=4\) otherwise.
Both incoming weights are at least \(p_i\): Hellus–Hübl guarantees
a factor through \(p\); the only incoming noncoordinate eigenprime
through \(p\) of weight less than four is \(A\) (the weight-three
polynomial at \(z=x=1\) is linear in \(U\)). We have
\(K_i\le\lfloor B_i/p_i\rfloor\).
If \(s\) counts the ends missing their respective cubic, combining
the exact budgets with the lower bound gives
\[
 (m-1)h\le (8-s)(m-1)-4(a+b)+14
 -\sum_i\left\lceil\frac{(\mu_i-p_i)(\nu_i-p_i)}{p_i}\right\rceil .
\]
Indeed \(12m/p_i\) is integral and
\(\lfloor B_i/p_i\rfloor+\mu_i+\nu_i
=12m/p_i+p_i-\lceil(\mu_i-p_i)(\nu_i-p_i)/p_i\rceil\).
A singleton attaining
\[
 h=\left\lfloor8-\frac{4(a+b)-14}{m-1}\right\rfloor
\]
must therefore have **both outer cubics** in its two endpoint
gcds. Their common mark candidates satisfy \(U=1,\ V^2/U^3=1\).
This is a statement about the two extreme factors, not retention of
the second sign by the actual homogeneous ideal.

## Why the simultaneous rows matter: actual controls

Write \(A=z^2y-x^3,\ D=zy^2-x^2w,\ H=A+D\), now both cubics.
The degree-\((16,18)\) proper pair
\[
 F=(z^{13}+w^{13})H+zD^5,\qquad G=H^6
\]
has only the noncoordinate extreme factors \(A,D\) in the
two respective endpoint gcds, with incoming degree/weight
\((3,3),(3,6)\). Its whole cycle is not a translated arrangement.
The necessary entire-cycle budgets, if one tried to impose
sole support, would be

| End | \(\mu,\nu\) | \(S,B\) | Required multiplicity |
| --- | --- | --- | --- |
| zero | \(3,18\) | \(810,810\) | \(270\) by either row |
| infinity | \(6,36\) | \(468,648\) | \(156\) by degree, \(108\) by weight |

Near the mark set \(v=U-1,\ d'=U^2-V,\ h'=v+t^3d'\).
The stripped first row at zero is
\((1+t^{52}V^{13})h'+t^{27}(d')^5\); the second is \((h')^6\).
At the generic incoming endpoint prime the first row solves for
\(h'\) with order 27 in t, so the vertical multiplicity is
\(27\cdot6=162\).
At \(\tau=1/t\) the analogous row is
\((\tau^{52}+V^{13})(d'+\tau^3v)+\tau^{28}(d')^5\).
Along the first row \(d'\) is a unit times \(\tau^3 v\)
near the generic endpoint prime; then \(d'+\tau^3 v\) has
order \(43\) there. The length is \(43\cdot6=258\).
The two endpoint curves are simple on \(q=1\), so these also
are the tested counts \(E_0,E_\infty\).

A more informative boundary control passes both old separate
weight bounds:
\[
 F=(z^{11}+w^{11})H+w^5D^3,\qquad G=H^6,\qquad(a,b)=(14,18).
\]
The same sole-support extreme factors would have inconsistent
budgets at infinity. The zero normalized rows are
\[
 (1+t^{44}V^{11})h'+t^{35}V^5(d')^3,\qquad(h')^6.
\]
The infinity rows are
\[
 (\tau^{44}+V^{11})h''+\tau^{12}V^5(d')^3,\qquad(h'')^6,
 \qquad h''=d'+\tau^3v .
\]
Eliminating the first row at the respective generic vertical
prime gives \(h'\) of order \(35\) and \(h''\) of order
\(12+3\cdot3=21\). Thus \(E_0=210,E_\infty=126\);
both satisfy \(E_i\le\lfloor B_i/3\rfloor\), since
\(B_0=702,\ B_\infty=540\).
But \(S_\infty=396\) and the only incoming factor \(D\)
would require lengths \(396/3=132\) and \(540/6=90\).
Both boundary controls are proper since \(H,D\) have no common
factor and the boundary monomial factor of the perturbation
does not divide \(H\); for example \(z=x=0\) is extra support.
Neither is a sole-support CI.

For an actual whole translated cycle, [R-0147](../../results/quartic_quintic_ideal_fiber.md)
has \(3C_{1,1}+2C_{1,-1}\), and at either end \(\mu=3,\nu=5\)
with sole outer cubic, so \(S=B=45\) predicts length \(15\).
In the lower chart let \(r=t^5,\ L=U^3-V^2,\ k_0=1-rU^2\).
The normalized rows are
\[
 P=k_0(U-1)+r(1-rV)L,\qquad
 R=(1+rUV)(U-1)+r(1+rU^2)L.
\]
Expansion gives
\[
 k_0^2 R\equiv r^3L^2(V-U+rL)\pmod P.
\]
At the generic prime \(t=0,U=1\) the three factors \(k_0,L,V-U+rL\)
are units, and \(P\) eliminates \(U-1\). Hence the length is \(15\).
Reversal takes the displayed homogeneous pair to itself up to
signs, giving the same count at the other end.

## Constant interior and transferable boundary multiplicity

When ordinary boundary components are allowed, even the whole
embedded torus intersection and both extreme pairs can stay
unchanged while the two vertical lengths trade off. Keep \(A,D,H\)
as above; choose integers \(\ell>n\ge1,\ 1\le j<3n\) and put
\(b=4+6\ell,\ p_b=b-3n\). Take equal-degree forms
\[
 F_j=x^{p_b}H^n+y x^{j+1}z^{2+3\ell-j}D^\ell,\qquad
 G=y^{p_b}H^n .
\]
The low pair is \((x^{p_b}A^n,y^{p_b}A^n)\), the high pair
\((x^{p_b}D^n,y^{p_b}D^n)\); the new row lies strictly between
the weights. On the open torus the ideal is \(((h')^n,(d')^\ell)\)
independent of \(j\), with transverse length \(n\ell\).
The reduced projective support is independent too: on \(y=0\)
the second summand vanishes, and on \(H=0\) its monomial and
\(D\) factors have identical vanishing set for all \(j\).
Properness follows because \(y\) does not divide \(F_j\) and
\(H\) shares no factor with \(xyzD\).
When \(n\ge2\) both forms are generically singular along \(C\).

Near zero, normalized ideal is
\(((h')^n,t^j(d')^\ell)\); near infinity it is
\(((h'')^n,\tau^{3n-j}(d')^\ell)\).
Compute the vertical lengths on each reduced generic curve
first, then multiply by \(n\) by Cartier intersection
additivity. At zero \(d'\) is a unit, and at infinity
\(h''=0\) gives \(d'=-\tau^3 v\). Consequently
\[
 E_0=nj,\qquad E_\infty=n(3n-j+3\ell).
\]
The saturated interior family in the product is identical for
all \(j\). On \(q=1\), where \(v=U-1\) and
\(d'=(1+v)v\), the stripped interior rows after dividing
by \(v^n\) generate
\(\big((1+t^3(1+v))^n,v^{\ell-n}\big)\).
At each of the three simple roots \(1+t^3=0\) this has length
\(n(\ell-n)\) by the regular parameters \(v,1+t^3(1+v)\).
For \(n=1,\ell=2\) the two allowable choices give
\(E_0,E_\infty=(1,8)\) or \((2,7)\), with unchanged interior
jumps and endpoint fibers. Only \(4n\ell\) degrees of \(b^2\)
are accounted for by the torus cycle, explaining why the entire-cycle
budget cannot be imposed on this example.

The [two-cut difference](orbit_endpoint_root_survival.md#exact-local-saturation-and-cut-difference-tests) extracts both actual generic length and vertical contact count from proper local cuts of the full raw pair: \(K_i=2L_1-L_2\) for a general line, and \(E_i=2L_1-L_2\) for the horizontal spectral line. This gives neither count from the extreme rows alone.

## Provenance and limits

Version-0 source STCI-endpoint-distribution.tex, pp. 1–6.
The ambient equivalence and budgets are inherited from the
canonical endpoint resultant bounds (including the mixed-space
intersection argument); the integer row consequences, horizontal
and tangent-line bounds and boundary transfer examples refine
that account without replacing it. The two displayed residual
pairs' extreme weights, the budgets and the R-0147 congruence
were checked by direct exact polynomial expansion as well as the
local calculations above. The source's horizontal terminology
refers to the quadric test, not the horizontal primary components
of the raw orbit family. Curvilinearity is used only in the
moving-tangent statement, not the budget identities or horizontal
count. No new singleton exclusion or general root-survival
implication follows.

For generically curvilinear singletons, the [full vertical attachment reconstruction](orbit_tangent_attachment_reconstruction.md)
uses this kind of contact but retains the primary schemes and their directional
jets. The unique negative section and its linear recovery need those schemes,
not merely the two numerical contact budgets.

The [linked horizontal quadric trace comparison](horizontal_quadric_trace_lattices.md) retains the actual two endpoint ideal lattices and torsion-residual extension, with normal jet ranks from the same coefficient intervals. It does not imply that one extreme must be vertical.
