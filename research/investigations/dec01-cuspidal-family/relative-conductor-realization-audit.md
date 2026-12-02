# Second-pass audit: relative conductor and actual realization fibers

**Status (December 1, 2026):** bounded investigation of
the invariant carrier chart, supplementing
[realization and periods](realization-and-periods.md) and
[conductor and common quotient](conductor-and-common-quotient.md).
It does not claim a new unconditional UM1 class. The research lead
requested a thorough second pass and expressed confidence in the
broader direction. The earlier decision to park speculative reference
cuts, ordinary duality, and repeated equivalent trace formulations
does not mean the whole cuspidal-family/moduli direction is closed.

## 1. Existing inputs and concrete gap

The existing [fixed-carrier theorem](../../arguments/torus/fixed_carrier_chow_arrangements.md)
handles the monomial quartic carrier (beta=0).
The [LC9 chart](../../arguments/torus/low_degree_ci_chow_fibers.md)
handles the degree-(4,4) realization fiber including the quadratic
scheme and the reversal. These are already established.
Our initial conversation found the opposite parameter curve
Gamma_beta, its Picard groups and a three-sheet (4,8) slice, but
treated the realization map and the generalized Jacobian separately.
The gap is a **relative** identification of the actual mate fiber
with the zero of a marked Picard class, retaining nonreduced parameter
directions through beta=0. This is narrower than arbitrary CI but
makes the structural connection precise.

The classical inputs are Rosenlicht–Serre's normalization-unit
description, and Ferrand, [Conducteur, descente et pincement](https://www.numdam.org/articles/10.24033/bsmf.2455/):
for a finite pinching of a proper curve, the units on the conductor
and its inverse image compare the Picard groups. The normalization
morphism \(\mathbf P^1_A\to\Gamma\) is finite. The conductor quotients
\(C=N/X^2N\) and \(U=R/X^2N\) are finite free over \(A=k[\beta]\),
so their unit groups give the relative comparison of fppf Picard functors.
The literature probe found the general framework but no published
statement of this particular actual-source family. No novelty
priority beyond this scoped calculation is claimed.

## 2. One conductor algebra over the whole parameter line

Let \(A=k[\beta]\), \(N=A[t]\), and
\[
 X=t^2(t-\beta),\qquad Y=tX,\qquad R=A[X,Y]\subset N.
\]
Then \(Y^3=X^4+\beta XY^2\).
The following identity is valid over the entire base:
\[
 \boxed{R=A+AX+AY+X^2N.}                              \tag{RC1}
\]
Indeed \(X^2,X^2t,X^2t^2\) are \(X^2,XY,Y^2\); multiplication of the
identity \(t^3=\beta t^2+X\) by \(X^2t^j\) proves the inclusion
\(X^2N\subset R\) inductively. The right side is a subalgebra,
giving equality. The ideal \(X^2N=(t^4(t-\beta)^2)\) is the
conductor on each geometric fiber: the plane quartic is Gorenstein,
with delta three and normalization-conductor colength six; or
use the cusp and smooth branch contact two for beta nonzero,
and gaps 1,2,5 at zero. For the relative descent test only the
common ideal (RC1) is required, not a general base-change theorem
for conductors.

Modulo \(X^2\), the normalization algebra \(C=N/X^2N\) is
free of rank six over \(A\), with basis \(1,t,\ldots,t^5\).
The subalgebra \(U=R/X^2N\) is free of rank three with basis
\(1,X,Y\); the latter two span a square-zero ideal.
The quotient \(C/U\) is free of rank three, since the leading
coefficients of X and Y are one in degrees three and four.
Thus pinching is compatible with all base changes on the
beta-line, including dual numbers and nilpotent parameters.

For any polynomial \(h(t)\), write its remainder after division
by \(t^4(t-\beta)^2\) as \(r_0+r_1t+\cdots+r_5t^5\).
Comparison with \(1,X=t^3-\beta t^2,Y=t^4-\beta t^3\) gives
\[
\boxed{h\in R\quad\Longleftrightarrow\quad
 r_1=0,\quad r_2+\beta r_3+\beta^2r_4=0,\quad r_5=0.}  \tag{RC2}
\]
This holds over any coefficient algebra over A by monic division,
not merely at geometric points. The first equation is the common
ordinary cusp condition. The other two are carrier-dependent.

For \(h=h_D(t)=\prod(1-q_it)^{n_i}\), \(r_1=-M_1\)
because the conductor polynomial is divisible by \(t^4\).
For beta nonzero, (RC2) can also be written as the following
three boundary compatibilities:
\[
 h'(0)=0,\quad h(\beta)=h(0),\quad
 h'(\beta)=-2\beta[t^2]h-\beta^2[t^3]h .
\]
These follow by comparing \(h=h(0)+aX+bY\bmod X^2\) at the
length-four fiber over 0 and the length-two fiber over beta.
The displayed evaluation conditions on their own are NOT valid
at beta=0 as a relative criterion: their divided differences
must be retained. RC2 is the base-change-compatible version.

## 3. The relative Picard interpretation

The projective family Gamma is the plane quartic
\[
 Y^3 Z=X^4+\beta XY^2Z
\]
with parametrization \([Z:X:Y]=[S^4:S T^2(T-\beta S):T^3(T-\beta S)]\).
It is flat, integral on geometric fibers, with finite simultaneous
normalization \(\mathbf P^1_A\to\Gamma\). At infinity the coordinate
\(X/Y=S/T\) gives a smooth chart. Near the conductor it is the
pinch of the finite scheme \(C\) onto \(U\).
The relative generalized Picard group of degree zero is the
fppf quotient \(C^\times/U^\times\) (units of the finite free
algebras, with constants already in \(U^\times\)); this follows
from the conductor square and trivial relative degree-zero
Picard of the normalized projective line. The quotient is
smooth of relative dimension three; the unit schemes are
opens in rank-six and rank-three affine bundles and the
inclusion is a closed subgroup in the unit scheme.
[Brion, Corollary 2.3](https://arxiv.org/pdf/1310.0186#page=5) gives the
relative Picard sequence for pinching in terms of these unit schemes.

The common partial normalization is the constant ordinary
cuspidal family \(E\), with chart \(A+t^2A[t]\subset N\).
The inclusion \(R\subset A+t^2A[t]\) gives a relative map
\(E_A\to\Gamma\), and a surjection
\[
 \operatorname{Pic}^0(\Gamma/A)\longrightarrow
 \operatorname{Pic}^0(E_A/A)=\mathbb G_{a,A}.
\]
On normalized units the map is the first coefficient after
dividing by the constant term. Its kernel has relative
dimension two: generic fiber \(\mathbb G_m\times\mathbb G_a\),
special fiber \(\mathbb G_a^2\), using the characteristic-zero
normalization-unit description. This identifies the transition
from multiplicative to additive gluing on the actual carrier
family; it is not necessary to choose an auxiliary elliptic
smoothing.

For a relative spectral Cartier divisor of degree \(m\), with
\(h_D(0)=1\), leading coefficient a unit, and disjoint from
the conductor (in particular \(h_D(\beta)\) a unit),
the normalized trivializing function of \(D-mO\) is \(h_D\).
The degree-zero Picard class is trivial exactly when its
conductor jet is a unit from \(U\); the ordinary normalization
divisor is principal regardless. A unit of C that lies in U
is a unit of U (finite integral extension), so the relative
zero condition is precisely RC2. This describes the zero
scheme even over nonreduced base algebras. The sign of the
additive coordinate is fixed by \(r_1=-M_1\).

## 4. Actual quartic carrier: why the relative zero is the mate fiber

Fix the scale \(\rho=1\) and use the actual weight-four
carrier
\[
 F_\beta=x^4+\beta z^2xy-z^3w.
\]
On the coordinate torus its parameter equation is
\(v=1+\beta u\), so \(u=1/(t-\beta), v=t/(t-\beta)\);
the opposite transverse parameters are exactly \(X,Y\) above.
Take a weight-\(3d\) degree-\(d\) mate normalized by the coefficient
of \(y^d\). Every such mate is a linear combination of
\[
 z^j x^i y^{d-3i-4j}w^{2i+3j},\qquad
 i,j\ge0,\quad 3i+4j\le d.
\]
After dividing by \(y^d\), put \(X=xw^2/y^3\) and \(Y=zw^3/y^4\).
The restriction on the carrier is \(g(X,Y)\), with weighted
degree at most d for weights 3 and 4, and constant coefficient 1.

There is no hidden linear-system condition on this subring:
\[
 R\cap A[t]_{\le d}
 =\operatorname{span}_A\{X^iY^j:0\le j<3,\ 3i+4j\le d\}.
                                                               \tag{RC3}
\]
Reduce by \(Y^3=X^4+\beta XY^2\), which does not increase
weighted degree. The remaining monomials have distinct t-degrees
\(3i+4j\) and leading coefficient one. Thus a polynomial with
degree at most d cannot involve any remaining basis monomial
of larger weight. This argument works over base algebras
with nilpotents too. To identify the restriction kernel over
an arbitrary \(A\)-algebra, use the ambient identity
\[
 Y^3-X^4-\beta XY^2=-w^8F_\beta/y^{12}.
\]
In reducing \(y^dX^iY^j\) with \(j\ge3\), the multiplier of
\(-F_\beta\) is
\(z^{j-3}x^iy^{d-3i-4j}w^{2i+3j-1}\), with all exponents
nonnegative by the mate weight bound. Conversely the substitution
\((z,x,y,w)=(t-\beta,t-\beta,1,t)\) kills \(F_\beta\) and
sends \(X,Y\) to the expressions in §2. The reduced monomials
have distinct leading degrees with leading coefficient one
under this substitution. Thus the kernel consists exactly of
carrier multiples in the mate space, and the scheme chart
uses the unique representative with \(j<3\).

For \(m=d\) and \(h_D\) of degree d with constant 1 and leading
coefficient nonzero, an actual invariant mate exists iff
\(h_D\in R\). Necessity follows from the restriction and
exhaustion of the intersection degree. For sufficiency choose
the representative of RC3. At roots t, \(t\ne0\) and \(t\ne\beta\)
since \(h_D(0)=h_D(\beta)=1\). All roots are finite since its
leading coefficient is nonzero. They give actual interior
translated quartics; the torus coordinate change identifies
their generic lengths with root multiplicities. The carrier
is irreducible (primitive linear polynomial in w); the mate
does not vanish identically on it. Their proper intersection
has degree \(4d\), exhausted by these quartics, so purity
excludes residual components. Over the coefficient base the
same linear lifting and equations identify the canonical
invariant-mate chart with the relative Picard-zero incidence;
the support/exhaustion statement is on geometric fibers.
This does not assert a scheme structure on the unrestricted
CI realization functor or classify non-eigenform mates.

In particular, the first three previously separate observations
are now one actual-source statement in this chart:
**the carrier-dependent realization scheme is the zero scheme
of a relative generalized Jacobian class**, and the common cusp
quotient is its first equation. This covers arbitrary mate
degree in the fixed-scale weight-four/weight-3d chart, not
arbitrary degree-four carriers or general actual CIs.

## 5. Ramification, derived from the conductor rather than guessed

For \(d=4\), \(h_D=1+c_2t^2+c_3t^3+c_4t^4\), (RC2)
reduces to \(c_2+\beta c_3+\beta^2c_4=0\), exactly LC9
(assuming c4 nonzero). For \(d=8\), \(h_D=1-t^8\),
\[
 t^8\equiv 4\beta^3t^5-3\beta^4t^4\pmod{t^4(t-\beta)^2}.
\]
RC2 gives the ideal \((\beta^3,\beta^6)=(\beta^3)\), exactly the
threefold realization fiber found earlier. In the smooth
relative Picard group, the section defined by this \(h_D\)
meets the identity section with scheme-theoretic contact order
three near \(\beta=0\). Its pullback of the identity ideal is
\((\beta^3)\).
For the slice
\(h_D=1-3h^2t^2+4ht^5-t^8\), RC2 gives
\((h-\beta^3,h^2-\beta^6)=(h-\beta^3)\).
These are not additional examples offered as a research
program; they verify that one relative descent mechanism
accounts for the previously observed two- and three-sheet
ramification. In general one must use the scheme ideal
of all three equations, not just a ramification count.
The first equation is independent of beta, explaining why
it survives forgetting the carrier.

## 6. A canonical differential comparison

The plane relation \(f=Y^3-\beta XY^2-X^4=0\)
has \(f_Y=X^2t(3t-2\beta)\), while \(dX=t(3t-2\beta)dt\).
Adjunction for the plane quartic (dualizing sheaf O(1))
gives on the normalization the three Rosenlicht forms
\[
 \omega_0=\frac{dt}{X^2},\qquad
 \omega_X=\frac{dt}{X},\qquad
 \omega_Y=\frac{t\,dt}{X}.
\]
They are the rational expressions of the three independent
linear sections \(Z,X,Y\) of the canonical bundle; cancellation
is on the function field. The relative common cusp differential
is
\[
 \boxed{\omega_Y-\beta\omega_X=\frac{dt}{t^2}=-dq.}
\]
It persists at beta=0, where the basis consists of
\(dt/t^6,dt/t^3,dt/t^2\), corresponding to gaps 5,2,1.
This identifies the dual of the relative common additive
quotient on the space of canonical differentials, not merely
at the level of divisor coefficients. The remaining two
periods change with the carrier; the common invariant is
intrinsic relative to the marked spectral coordinate.
The identity connects the moving-cut Rosenlicht argument to
the relative carrier family, although it does not show
the existence of a vanishing reference cut for arbitrary CIs.

## 7. Corrections and remaining limits from the second pass

- Prior text said the user explicitly requested stopping.
  More accurately, the user challenged whether the proposed
  next step was guesswork; the assistant recommended parking
  that particular route. The present reassessment reopens the
  relative carrier/realization geometry, not the unsupported
  reference-cut suggestion.
- The previous summary's unframed extension defect and the
  framed cohomology class are distinct. The class
  \([xy/(z^2w^2)]\in H^1(O_Z(-2))\) changes by
  \(c[1/(zw)]\) under \(q\mapsto q+c\), as does its trace
  by \(4mc[1/(zw)]\). It does not inherit the invariance of
  the lattice quotient under this shift. The parallel
  conversation's full connecting-map derivation was not
  accessible; only its previously recorded formulas were
  retrieved again. Do not infer an equality of unframed
  Picard classes from this marked comparison.
- In the single quartic degeneration the ambient image
  special fiber has an embedded point; the reduced union is
  not the nodal normalization graph. In the actual nonreduced
  comparison, R' and N' are chosen finite modifications.
  These checks confirm the earlier scope restrictions.
- The old relative Picard note described the singularity and
  common quotient fiberwise, but omitted RC1–RC3, the relative
  unit quotient and the canonical differential comparison.
  The literature review checked the relative unit quotient and the
  order-three contact interpretation of \((\beta^3)\) on this chart.

## 8. Strategic consequence

This second pass suggests a concrete question that is materially
different from another expression for \(M_1\): which parts of
this relative Picard-zero realization description survive
under the forgetful map from arbitrary actual two-equation
sources, where no weight-four carrier is given? The present
proof relies precisely on a genuine eigenform carrier, exact
linear-system descent, and Bézout exhaustion. Any extension
must supply a replacement for those three steps using the
same actual pair, including nonreduced structures.
A generalization that only constructs the norm or its first
coefficient repeats existing work. A construction that maps an
actual source into a relative Picard-zero incidence before
forgetting the carrier would be substantive. No such general
map is known. The proved invariant coverage is unchanged.

This investigation supplements the existing fixed-carrier and LC9
proofs. The relative presentation concerns the chart of §4. The
[Cartier boundary calculation](../../literature/cuspidal_periods_relative_classes.md#cartier-limits-in-the-invariant-mate-chart)
uses its fixed divisor class to control Cartier Hilbert limits and
the possible local orders at the conductor, including coalescence.
