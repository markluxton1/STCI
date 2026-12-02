# The ramified norm and the normalized endpoint divisors

A cut through the crossing of the infinite quadric computes the
characteristic polynomial of spectral multiplication on the original
affine plane section. This holds for any proper pair missing the
crossing line. Under the entire translated-cycle hypothesis, the
normalized divisor behind the norm is nonzero even when its pushed
divisor at the two fixed endpoints is zero. The positions and orders
of those divisors and the first-order units entering the norm are
different data.

Work over an algebraically closed field of characteristic zero.

## The determinant of a fixed ramified cut

Let \(L_\infty=V(z,w)\) and take a proper pair \(F_a,G_b\) avoiding
\(L_\infty\), with \(a\le b\). Fix the plane \(H\) parametrized by
\([z:x:y:w]=[\lambda r:x:y:\mu r]\), \(\lambda\mu\ne0\).
Write \(K=G_b+LF_a\), and impose the open condition
\(K([0:0:1:0])\ne0\). It is available since \(F_a,G_b\) have no
common zero on \(L_\infty\), and it is compatible with the
[moving-cut conditions](spectral_cusp_pencil_descent.md#moving-a-cut-of-the-same-carrier).
Use \(Q_t=\lambda\mu r^2-txy\) on \(H\) and \(g=F_a/x^a\).
The weighted norm \(N_{H,K}(t)\) on \(V(K|_H,Q_t)\) satisfies
\[
 \frac{N_{H,K}(t)}{N_{H,K}(0)}
   =\det_{E_H/k}\!\left(1-\frac{t}{\lambda\mu}m_{xy}\right),
 \qquad
 E_H=k[x,y]/(F_a(\lambda,x,y,\mu),G_b(\lambda,x,y,\mu)).
\]
Here \(m_{xy}\) is multiplication by \(xy\). The formula does not
require that the points on \(K\cap L_\infty\) be simple.

For the proof, work on the weighted normalizations of the reduced
components of \(K|_H=0\). Apply Weil reciprocity to \(g\) and
\(Q_t/Q_0\) over \(k(t)\). The divisors of \(Q_t,Q_0\) have no common
point with those of \(F_a,x\) over this field. For \(F_a\), the
intersection is the actual \(V(F_a,G_b)\cap H\), which avoids \(r=0\)
and hence is finite.
For \(x\), the assumption on \(K([0:0:1:0])\) excludes the only point
with \(x=r=0\). Thus the denominator divisor \(x=0\) contributes
one, because \(Q_t/Q_0=1\) there. The numerator contributes the norm
of \(Q_t/Q_0=1-txy/(\lambda\mu)\) on the actual cut in \(r=1\).
Cartier lengths agree with those on the weighted normalizations,
and a finite-algebra norm is this determinant. See [Weil reciprocity](https://link.springer.com/article/10.1007/s40879-021-00482-9).

For an entire translated cycle, the eigenvalues of
\(m_{xy}/(\lambda\mu)\) on this affine cut are the marked values
\(q_i\), with weights \(4n_i\). The determinant
therefore explains the independence of the normalized ramified norm
from the carrier row and the direction of the fixed plane. Varying
the row may change the individual paired jets without changing any
coefficient of their aggregate.

A proper pair shows why the ordered quartic support matters in using
this determinant. Take \(F=xy-zw\) and
\(G=x^4+y^4-z^3w-zw^3\). On the split quadric with
\([z:x:y:w]=[AC:BC:AD:BD]\), one has
\[
                 -G=(A^3D-B^3C)(BC^3-AD^3).
\]
These are two quartics of opposite ruling types. Both have mark
\(q=1\), pass through the fixed endpoints and have order four there
for \(zw\). The ordered \(x,y\) contacts are exchanged on the second
quartic, which lies outside the specified translate orbit.
The normalized ramified norm is \((1-t)^8\), with mixed coefficient
\(-8\). Both binary first normal rows are zero. Thus degrees,
endpoint orders for \(zw\), and interior spectral support alone
do not imply the [first-jet bridge](spectral_jacobian_first_jet_bridge.md#4-the-first-moment-is-a-perfect-residue-pairing-of-first-jets).

## A genuinely nonzero divisor on the generic carrier

Now impose the entire translated-cycle hypothesis. Let \(S\) be any
integral factor of an admissible carrier \(K\) of degree \(b'\).
The generic curve \(S\cap Q_t\) over \(k(t)\) is integral: off the
finite base locus it is the generic fiber of the pencil on \(S\),
and its pure curve structure adds no component over that finite set.
Its geometric components can split. They are conjugate, and the
generic quadric is split with both rulings defined over \(k(t)\).
If there are \(d\) components, each has bidegree
\((b'/d,b'/d)\).

The divisor of \(g=F_a/x^a\) on each geometric normalized component
is nonzero. Suppose it were zero on one. By conjugacy, \(g\) would
then be constant on all of them. Pass to a finite splitting field
and specialize at a used interior mark on \(S\). Such a mark exists
because \(S\cap V(F_a)\) is a proper curve supported in the actual CI.
Neither \(S\) nor \(V(F_a)\) contains the used quadric. For \(S\)
this follows from base-line avoidance. If \(V(F_a)\) contained it,
the proper restriction of \(G_b\) would give a \((b,b)\) divisor
supported on translates of the single ordered ruling class \((1,3)\),
which is impossible.
The quadric stays smooth and split over this local discrete valuation
ring. Take primitive bihomogeneous equations for the generic
geometric factors. Reducing their product gives the special carrier
section, so one specialized factor contains a supported quartic.
Its bidegree is still equal in the two rulings.

Write \(c\) for the constant value of \(g\) on that generic factor.
The factor divides \(F_a-cx^a\). If \(c\) has a pole, first clear it.
By Gauss's lemma the primitive factor divides the cleared polynomial
over the valuation ring. Reduction would force its nonzero special
factor to divide \(x^a\). That is impossible, since on the used smooth
quadric the curves in \(x=0\) are pencil base lines, and \(S\) contains
none of them. Thus \(c\) is integral. At the supported quartic of the
special factor its reduction is zero, since \(F_a\) vanishes and \(x\)
does not vanish identically. The special factor therefore divides
\(F_a\). Its entire divisor is then a positive sum of the translated
quartics of \(Z\) on the used quadric. All have class \((1,3)\) in
the same ruling order. This contradicts the equal bidegree.
See [the supported ruling class](quadric_pencil_spectral_intrinsic_geometry.md#1-the-original-embedding-is-induced-from-the-quadric).

For the binomial quartet \(f=x^4-z^3w,\ g_0=y^4-zw^3\), this
nonzero divisor occurs at only one endpoint. Take
\(K=\alpha f+\beta g_0\), \(\alpha\beta\ne0\), and on \(z=1\) write
\(V=y/x^3\). The normalized generic carrier has cyclic presentation
\[
 x^8=\frac{\alpha}{\beta}\frac{tV-1}{V^3(V-t^3)},
 \qquad \frac{f}{x^4}=1-tV.
\]
The orders \(1,-3,-1,3\) of the right-hand side at
\(1/t,0,t^3,\infty\) give total ramification at all four.
The points over \(1/t,\infty\) both map to \(p_0\):
the orders of \((x,y,w)\) are \((1,3,4)\) and \((3,1,4)\),
respectively. The divisor of \(f/x^4\) is eight times their
difference, with zero pushed divisor. This difference has exact
order eight in the geometric Jacobian of the carrier. Indeed a
function having a multiple of that difference as divisor must
be a deck eigenfunction \(x^jR(V)\). Its order at the point over
\(V=0\) is zero, forcing \(-3j=0\bmod 8\). It is then a base
function, whose orders at the two points are multiples of eight.
This torsion is in the carrier Jacobian. The marked additive
period lives on the spectral cusp of the base.

## Mixed jets can be nonzero even on a ramified cut

In the same binomial notation take the actual \((8,8)\) pair
\[
 F_\gamma=f^2+\gamma x^2zw\,g_0,\qquad G=g_0^2 .
\]
Its entire cycle is four times the binomial quartet for every
\(\gamma\), because restricting \(F_\gamma\) to \(g_0=0\) gives
\(f^2\). With \(K=\alpha F_\gamma+\beta G\), \(\alpha\beta\ne0\),
the pushed divisor of \(F_\gamma/x^8\) is zero. Indeed
\(V(K,x,zw)=V(x,y^8,zw)\) has length eight at each endpoint.
Also \(K|_{L_\infty}=\alpha x^8+\beta y^8\) has eight simple roots.

On \(x=1\), put \(U=y/x\). Along the pencil \(zw=tU\) gives
\[
 F_\gamma=(1-tUz^2)^2+\gamma tU(U^4-tUw^2).
\]
At the crossing root \(U_0\), the value of \((F_\gamma-1)/t\)
is \(\gamma U_0^5\). The trace on the length-two local special fiber
gives local norm coefficient \(2\gamma U_0^5\). For \(\gamma\ne0\), all eight
mixed contributions are nonzero and their sum is zero, by the
sum of fifth powers of the eighth roots of \(-\alpha/\beta\).
For \(\gamma=0\) all eight are zero, with the same central
restrictions and the same pushed endpoint divisor. This statement
uses the denominator \(x^8\). With \(y^8\) the pointwise jet is zero
on these cuts, since \(F_\gamma/y^8=-(\beta/\alpha)g_0^2/y^8\) on \(K\).

Independent review reconstructed the fixed-cut determinant, the
normalized divisor specialization and the local mixed jet, including
its dependence on the denominator.
