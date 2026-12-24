# Last-layer bounds from the five contacts and recovery of a hidden quintic

Work over an algebraically closed field of characteristic zero. Write
\[
 C=[1:r:r^3:r^4],\quad Q=xy-zw,\quad Q_-=xy+zw,\quad
 H=z^2y-x^3,\quad J=y^3-xw^2 .
\]
Use the known [quartic–quintic pair](../../results/quartic_quintic_nonzero_first_moment.md)
\[
 F=QQ_-+zH-wJ,\qquad G=(x^2+yw)H+(y^2+zx)J .
\]
The additional condition in the bounds below is the prescribed generic
double of this example, not just the reduced curve. They do not use a
curvilinear model for all actual intersections.

## Five roots of the quotient direction

In \(z=1\), let \(r=x,\ h=y-r^3\), and use \(h,Q=ry-w\) as transverse
parameters. Modulo the square of the ideal of \(C\),
\[
 J\equiv r^6h+2r^5Q,\quad
 F\equiv(1-r^5)D_1,\quad G\equiv r^2(1+r^5)D_1,\quad
 D_1=(1+r^5)h+2r^4Q.
\]
The first-order quotient is \(D_1=0\). At the five interior points with
\(r^5=-1\), the relation
\(Q=-(1+r^5)h/(2r^4)\) records tangency to the quadric in this quotient.
The five zeros are simple. The point is to use this factor in the last
layer without presuming that all intermediate layers are line bundles.

## Last nonzero power of the quadric

Suppose a proper homogeneous CI of degrees \(a,b\) has sole support \(C\)
with multiplicity \(m=ab/4\ge2\), with generic transverse ring
\(k(r)[T]/(T^m)\) and generic first relation \(D_1=0\bmod T^2\).
The quadric section \(Q^{m-1}\) is nonzero generically and is annihilated
by the ideal \(I_C\); the latter property extends by purity.
By the [Noether linkage sequence, FKL (2.3.2)](https://arxiv.org/pdf/math/0003075#page=4),
\[
  (0:_{\mathcal O_Z} I_C)=\omega_C(4-a-b)
                    =\mathcal O_{\mathbf P^1}(14-4(a+b)).
\]
Thus \(Q^{m-1}\) is a nonzero section of degree
\(8(m-1)+14-4(a+b)\) on the parameter line. Near each of the five
interior roots the equality in this last layer is
\[
 Q^{m-1}=\left(-\frac{1+r^5}{2r^4}\right)^{m-1}h^{m-1}.
\]
The equality holds generically by the normal order, and everywhere in
the indicated open by purity; it does not require either surface to
remain smooth near a special point. It yields
\[
       5(m-1)\le 8(m-1)+14-4(a+b).
\tag{1}
\]
For \((4,5)\) this would require \(20\le10\); for \((8,10)\) it requires
\(95\le94\). This excludes precisely the given generic double in those
singleton bidegrees. [Djaljapayan, Theorem 1.1](https://arxiv.org/pdf/2612.26121)
already excludes every characteristic-zero singleton with a generator
of degree at most four, not just the direction used in (1).

## Endpoint separators force the opposite partner

Suppose the generic algebra at \(C\) has length \(n\ge2\), again
curvilinear with the same \(D_1\) relation. Assume every other
component of the CI is an orbit
\[
 C_i=[1:r:U_i r^3:V_i r^4],\qquad U_i V_i\ne0,
\]
with multiplicity \(n_i\); the other generic algebras need not be
curvilinear. Multiply \(Q^{n-1}\) by
\(\mathcal J=\prod_i I_{C_i}^{n_i}\). Each such ideal power kills its
corresponding generic algebra, regardless of its structure. The
resulting map lands in the same socle line on \(C\) by purity, and
factors through the restriction image of \(\mathcal J\): the kernel
of restriction maps to zero generically on \(C\), hence everywhere.
With \(\delta_i=\operatorname{length}(C_i\cap C)\) and the endpoint
contact divisor \(\Delta=\sum_i n_i(C_i\cap C)\), this is the nonzero
line-bundle map
\[
 \mathcal O_C(-\Delta)
    \xrightarrow{\, Q^{n-1}\,}
 \mathcal O_{\mathbf P^1}\big(8(n-1)+14-4(a+b)\big).
\]
Here \(\Delta\) is defined by the ordinary restrictions to \(C\), and
is supported entirely at the endpoints. The five interior factors in
(1) persist because the separator is a unit near each of the five
roots. Consequently
\[
       4(a+b)-14\le 3(n-1)+\sum_i n_i\delta_i.
\tag{2}
\]
This is the last-normal-layer variant of
[the endpoint contact inequality](orbit_mark_forcing.md#how-the-endpoint-contacts-enter)
specialized to the given normal direction. The existing contact formula
gives
\(\delta_i=6+\mathbf1_{U_i=1}+\mathbf1_{V_i^2/U_i^3=1}\).
Only the opposite orbit \(C_-=C_{1,-1}\) can have cost eight.

For degrees \((4,5)\), if \(n\ge3\), then
\[
 22\le3(n-1)+8(5-n)\le22.
\]
Equality forces \(n=3\) and both remaining copies supported on \(C_-\).
The five contact roots, counted twice, account for all ten zeros of
the map.

Even \(n=2\) forces the presence of \(C_-\). If it were absent,
\(\delta_i\le7\), so (2) would force \(n=2\) with the upper bound seven
on the total number of zeros of the above map. Five interior zeros
are known. Choose any other orbit and an end where its contact is
three. In the chart at that end (renaming the reversed mark if
necessary), \(U_i\ne1\), and the local function
\[
 Q' = Q-\frac{U_i-V_i}{U_i-1}\,r h
\]
vanishes on both orbits. On the generic target double
\[
 Q'=\left(1+\frac{2(U_i-V_i)}{U_i-1}\frac{r^5}{1+r^5}\right)Q.
\]
The coefficient is regular and a unit near the chosen end; coordinate
reversal preserves the prescribed double because it preserves \(F\)
and changes the sign of \(G\). In the separator construction with
\(n=2\), replace \(Q\) by \(Q'\) and omit one factor \(I_{C_i}\) in
that neighborhood. Products still kill every other generic algebra,
and the last layer on \(C\) is still killed by \(I_C\). Thus the
original map factors locally via restoration of the omitted contact
ideal, which has order three there; the unit comparison is valid
generically and extends as a comparison of maps into the socle line.
There are at least three further zeros at the end, beyond the five
interior zeros. This contradicts the bound seven. This only forces
presence of the opposite orbit in the \(n=2\) case; the separate
full-cycle classification in [R-0147](../../results/quartic_quintic_ideal_fiber.md)
and [R-0118](../../results/quartic_quintic_cycle_image.md) has its own
hypotheses and proofs.

## The length-six truncation determines the hidden quintic

For the explicit fixed-cycle control
\[
 A_c=F^2+z(Q+cz^2)G,\qquad G^2,
\]
the [powered-pair owner](orbit_endpoint_examples.md#a-change-of-thickening-with-fixed-cycle)
already proves that the cycle is \(12[C]+8[C_-]\) for every \(c\).
Suppose \(c\ne0\). At the generic point of \(C\), \(A_c\) has a nonzero
linear term from \(G\), since the coefficient \(z(Q+cz^2)\) is a unit
there. Its first relation is \(D_1=0\). In the length-twelve
curvilinear algebra of the proper pair \(A_c,G^2\), multiplication by
\(G\) is of order six: the quotient by \(G\) is the local algebra
\((F^2,G)\) of length six by Cartier additivity. Thus quotienting by
the sixth power of the maximal ideal gives precisely the embedded
length-six truncation on the smooth generic sheet \(G=0\).

**Claim.** Up to scale, \(G\) is the unique homogeneous quintic vanishing
on that generic truncation.

First \(G\) is irreducible. On the Segre quadric \(Q=0\), put
\([z:x:y:w]=[ac:ad:bc:bd]\); writing these Segre variables as
\(\alpha,\beta;\gamma,\delta\) instead to avoid conflict with the
shear parameter, the homogeneous restriction of \(G\) is
\[
 (\beta\gamma^3-\alpha\delta^3)
       (\alpha^2\delta+\beta^2\gamma)^2.
\]
The factors are irreducible (each is a primitive linear form in one
pair of Segre variables) of bidegree \((1,3)\) and \((2,1)\),
respectively; the latter appears twice. No proper nonempty subcollection
of the three factors, counting repetition, has equal bidegrees.
A surface factor not vanishing identically on \(Q\) restricts to a
section of equal bidegrees there, whereas \(Q\nmid G\) by the nonzero
restriction. Thus there is no positive proper-degree factor.

A second independent quintic \(P\) through the embedded truncation
would therefore cut on \(G\) a proper \((5,5)\) CI with local length
at least six along \(C\). Bézout forces length six exactly and
residual cycle a line \(L\). Choose a plane with equation \(\pi\)
containing \(L\). The plane is not identically zero on the
nondegenerate curve \(C\). The section \(\pi Q^5\) kills the residual
line generically and is nonzero in the last layer along \(C\).
It is therefore in the socle line on \(C\), twisted by degree eleven,
whose degree is
\[
 4\cdot11+14-4(5+5)=18.
\]
The first relation \(D_1=0\) on the generic length-six block implies
the same five interior factors, each to order five, by multiplying
the local last-layer equality also by \(\pi\). Purity extends the
equality; both sides are killed on \(L\). There would be at least
25 zeros, impossible. This proves uniqueness of the hidden quintic
from the embedded truncation, not from the cycle or the first
relation alone.

**Source.** `STCI-five-contacts.tex`, §§1–6. The original
pair's support and lengths, powered cycle and the
generic varying tangent proof are already owned by the cited
accounts; the novel comparisons are the specified-direction
last-layer bound, local separator saving, and hidden-quintic
uniqueness. No unrestricted singleton obstruction or lower-degree
STCI construction follows.
