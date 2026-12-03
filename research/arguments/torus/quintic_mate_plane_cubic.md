# The plane cubic that determines all mates on the explicit quintic

The same quartic–quintic pair that gives the unequal spectral weights
also gives a divisor relation on a plane cubic inside its quintic.
On this cubic the missing constraint comes from one non-torsion
point. It forces the ratio \(3:2\) for every entire translated mate of
the fixed quintic, in every degree. The cubic here is the generic
plane section after removing a double line on the actual carrier.

Work over an algebraically closed field \(k\) of characteristic zero.
Write the equations of the known pair as follows.
[R-0089](../../results/quartic_quintic_nonzero_first_moment.md)
\[
 H_U=z^2y-x^3,\qquad H_h=y^3-xw^2,\qquad Q_\pm=xy\mp zw,
\]
\[
 F=zH_U-wH_h+Q_+Q_-,\qquad
 G=(x^2+yw)H_U+(y^2+zx)H_h.
\]
Write \(C_\pm=[s^4:s^3t:st^3:\pm t^4]\) and \(S=k[z,x,y,w]\).

**Fixed quintic theorem.** For a proper pair \((G,T_d)\) with the
entire fundamental cycle consisting of interior translates, the
mate degree is \(d=4j\) and the cycle is \(3j[C_+]+2j[C_-]\) for
some \(j\ge1\). The equation classes are exactly
\[
 T_d=cF^j+GK,\qquad c\in k^\times,\quad K\in S_{4j-5},
\]
where \(S_e=0\) for \(e<0\).

## The carrier and its generic plane cubic

The only translates on \(G\) are \(C_+,C_-\). On a translate in
the chart \(z=1\), put \(x=\xi,\ y=U\xi^3,\ w=V\xi^4\) with
\(U,V\ne0\). The weights of \(G\) are \(5,10,15\) in \(\xi\), and
the outside coefficients are \(U-1\) and \(U^2(U^3-V^2)\).
Thus \(U=1,V=\pm1\). At the generic points of these curves,
\(H_U,H_h\) are transverse parameters. The coefficient \(y^2+zx\)
is nonzero there, so \(G\) is regular at both generic points.

The quintic is integral. On \(Q_-\), put
\([z:x:y:w]=[ac:ad:bc:-bd]\), and choose \(i^2=-1\). The restriction
of \(G\) factors as
\[
 (bc^3-ad^3)(a^2d-i b^2c)(a^2d+i b^2c).
\]
The factors cut distinct irreducible ruling graphs of types
\((1,3),(2,1),(2,1)\). No nonempty proper sum of these types is
diagonal. A surface factor of degree \(0<e<5\) would restrict to
an effective subdivisor of type \((e,e)\), since \(G|_{Q_-}\ne0\).
This excludes a proper factor.

Let \(\tau\) be the parameter of the plane pencil \(y=\tau x\)
through the line \(L=V(x,y)\). The restriction \(G|_{y=\tau x}\)
has factor \(x^2\). The remaining plane cubic \(E\) over \(k(\tau)\)
has equation
\[
 g_\tau=\tau z^2x+\tau^2z^2w+(\tau^5-1)x^3-\tau x^2w
          +\tau^3zx^2-\tau^2xw^2-zw^2.
\]
It is smooth by the specialization checked below. Write \(O=[1:0:0]\),
\(W=[0:0:1]\), and \(D=[1:0:\tau^2]\) in the plane coordinates
\([z:x:w]\). The line \(x=0\) cuts \(O+W+D\), so for the plane
hyperplane class \(H\) on \(E\) we have \(H\sim O+W+D\).

The two ordinary intersections with \(C_\varepsilon\),
\(\varepsilon\in\{1,-1\}\), form a degree-two divisor \(D_\varepsilon\)
on \(E\). They have \(x^2=\tau z^2\) and \(w=\varepsilon\tau^2z\).
Indeed \(y/x=\xi^2\) on the support, which gives these two points
over a separable extension of \(k(\tau)\). The line
\(w=\varepsilon\tau^2z\) cuts them with the third point obtained from
\[
 g_\tau|_{w=\varepsilon\tau^2z}
  =(\tau z^2-x^2)\big((1-\tau^5)x-(1-\varepsilon)\tau^3 z\big).
\]
That point is \(D\) for \(\varepsilon=1\), and
\(N=[1:2\tau^3/(1-\tau^5):-\tau^2]\) for \(\varepsilon=-1\). Hence
\(D_+\sim H-D\) and \(D_-\sim H-N\).

## The marked points in the Picard group

The tangent at \(O\) is \(x+\tau w=0\), and the tangent at \(W\) is
\(z+\tau^2x=0\). Both have third point \([\tau^3:-\tau:1]\), as
substitution in \(g_\tau\) verifies. Comparing these two tangent
divisors gives \(2[W-O]=0\).

The existing quartic mate \(F\) cuts \(3D_++2D_-+O+W\) on \(E\).
The two orders away from the endpoints come directly from the known
cycle on \(G\). At the generic point of either curve the nonzero
polynomials in \(\tau=y/x\) are already units, so passing to the
generic pencil fiber preserves the local ring and its divisor order.
The residue extension from \(y/x=\xi^2\) is separable and of degree two.
At \(O\) the first term of \(F\) in the plane is \(\tau x\), and at
\(W\) it is \(x\) in the chart \(w=1\). The tangent equations show
that \(x\) is a local parameter at both points. Since the displayed
divisor already has degree \(12\), it is the whole cubic cut of \(F\).
The relation \(3D_++2D_-+O+W\sim4H\) then gives
\[
 2[D+N-O-W]=0.
\]
Put \(A=[D-O]\), \(B=[W-O]\), and \(J=[D+N-O-W]\). Thus \(B,J\)
are killed by two, and \([N-O]=B-A+J\).

### The non-torsion point

The section \(A=[D-O]\) has infinite order. Everything in this claim
is defined over \(\mathbb Q(\tau)\); equality of points is preserved
and reflected by extension of fields. Specialize at \(\tau=2\), where
the plane cubic is
\[
 g_2=2z^2x+4z^2w+31x^3-2x^2w+8zx^2-4xw^2-zw^2.
\]
It has good reduction at \(11\) and \(13\). For the smoothness check,
on \(z=1\) the equation \(\partial_wg_2=0\) gives
\((4x+1)w=2-x^2\). At \(x=-1/4\) the right-hand side is
\(31/16\ne0\) in both fields, so we can solve for \(w\). Substituting in
\(\partial_zg_2\) and \(\partial_xg_2\) and clearing denominators gives
the two polynomials
\[
 127x^4+96x^3+36x^2+68x+12,\qquad
 1500x^4+1004x^3+237x^2+24x-14.
\]
Their resultants in the two fields are \(5\) and \(6\), respectively.
On \(z=0,x=1\), the same \(w\)-partial would force \(w=-1/4\),
where the \(z\)-partial is \(127/16\ne0\) in both fields. At
\([0:0:1]\) the \(z\)-partial is \(-1\). This checks geometric
smoothness over both residue fields, and hence smoothness of the
rational specialization and the generic cubic.

At \(\tau=2\), compare the class \(2A-B=[2D-O-W]\) with the flex
condition for \(D=[1:0:4]\). Since \(H\sim O+W+D\) and all divisors in
\(|H|\) are line cuts of the plane cubic, this class vanishes exactly
when the tangent at \(D\) cuts \(3D\). At \(11\) that tangent is
\(x=7z+w\), and its restriction is \(3(w-4z)^3\). At \(13\) the
tangent is \(x=-z-3w\), and its restriction is
\(2(w-4z)^2(w-2z)\). Thus \(2A-B\) reduces to zero at \(11\) and to a
nonzero point at \(13\). The cubic over \(\mathbb F_{13}\) has
ten rational points. In the chart \(z=1\), the values
\(x=0,2,3,6,11\) give respectively \(2,2,1,2,2\) choices of
\(w\), and the other eight values give none. The line \(z=0\)
contributes \(W\) alone.

The kernel of good reduction on torsion is primary for the residue
characteristic. Indeed the successive quotients in the formal group
filtration at the identity are additive groups of the residue field,
so multiplication by an integer prime to the residue characteristic
is injective in the reduction kernel. If \(2A-B\) were torsion on the
rational specialization, its order would be a power of \(11\), and
its image in the order-ten group at \(13\) would be zero. The two
reductions contradict this. A torsion section on the generic elliptic
curve would specialize to torsion at the smooth fiber \(\tau=2\).
Thus \(2A-B\), and therefore \(A\), has infinite order on \(E\).

## Consequence for the entire mate system

For an arbitrary proper degree-\(d\) mate \(T_d\) as in the statement,
write \(r,s\) for its generic lengths along \(C_+,C_-\), allowing zero.
The ambient degree gives \(5d=4(r+s)\), so \(d=4j\) and \(r+s=5j\).
Away from \(x=0\), the planes meet the support curves transversely at
generic smooth points of \(G\), giving contribution \(rD_++sD_-\) on
\(E\) by the same local-ring comparison. The point \(D\) on \(x=0\)
moves dominantly along \(L\) as \(\tau\) varies. The restriction of
\(T_d\) to \(L\) is a nonzero
section because the entire curve support is among \(C_+,C_-\). Its
value at this generic \(D\) is therefore nonzero.
The entire divisor on \(E\) is therefore
\[
 rD_++sD_-+\alpha O+\beta W\sim 4jH,
 \qquad \alpha+\beta=2j.
\]
The endpoint orders are taken on the same plane cubic, with no
smoothness assumption at the endpoints of the original quintic.
Using the classes above, this relation simplifies in \(\operatorname{Pic}^0(E)\) to
\[
 2(s-2j)A+(j+\beta-s)B-sJ=0.
\]
The last two terms are torsion and \(A\) has infinite order. Thus
\(s=2j\) and \(r=3j\).

The ratio \(T_d/F^j\) and its inverse are regular in every
codimension-one local ring of the integral quintic. This uses the
two discrete valuation rings at \(C_\pm\), and the absence of any
other divisor in either zero locus. The hypersurface is \(S_2\), so
both ratios extend across codimension two and are inverse global
functions. They are constant by projectivity and integrality. This
gives the equation classes in the theorem. Conversely each displayed
class is a proper mate and has the asserted cycle by the original
pair and its powers.

## Verification and scope

Exact polynomial substitution checked the two carrier restrictions, both
secant factorizations, the common tangent point and the two endpoint
linear terms. The arithmetic check uses the two gradient resultants, the
tangent restrictions in the two residue fields and the direct point count
at \(13\). The theorem concerns the displayed quintic and its simultaneous
ambient translates. The plane-cubic calculation uses the actual source
carrier and the original mate divisor; its genus-one curve is the smooth
generic fiber of the plane pencil through \(L\).

In the pencil \(G_\kappa\) through both support curves, the spectral
quadrics give an independent classification in all degrees. Only
\(\kappa=\pm1\) admit entire translated mates.
[The moving-carrier comparison](quintic_mate_family.md#two-opposite-realizations-in-one-pencil)

Independent reconstruction checked the plane-pencil divisors, the two
good reductions and nontorsion, the codimension-one orders, and the
resulting all-degree section argument. A second arithmetic check used
the discriminant in the chart \(x=1\) and counted the points in that chart.

## The spectral map on the residual cubic

Work over \(k(\tau)\) in characteristic zero. On the residual plane cubic
of \(G_\kappa\), the spectral function is \(q=\tau x^2/(zw)\). It
defines a morphism to the spectral line on the normalization. The
parametrization \(q\mapsto[q:1:q^3]\) of the spectral cusp therefore
gives a map from the source cubic to that cusp. The
tangents at \(O,W\) are \(x+\kappa\tau w=0,\ z+\tau^2x=0\).
Substitution into the cubic gives, respectively,
\((\kappa^2\tau^5-1)w^2(z-\kappa\tau^3w)\) and
\((\tau^5-1)x^2(x+\kappa\tau w)\). Both tangents therefore have
the same third point \(R_\kappa=[\kappa\tau^3:-\kappa\tau:1]\).

For \(\kappa\ne0\), \(q(R_\kappa)=\kappa\). Write \(v=\tau^2x/z\)
and \(a=\tau^5\). Substituting for \(w/z\) on the torus gives
\[
 P(v,q)=v^4+(\kappa q+1)v^3+(1-a)q^2v^2-a(q^2+\kappa q)v-aq^2=0 .
\]
At \(R_\kappa\) the coordinates are \((-1,\kappa)\), where
\(P_q=(1-a)\kappa\) and \(P_v=\kappa^2-1\). Thus the curve is
smooth there and \(q\) ramifies there precisely at \(\kappa=\pm1\).
The fiber over either supported mark \(\varepsilon=\pm1\) factors as
\[
       P(v,\varepsilon)=(v^2-a)(v^2+(1+\varepsilon\kappa)v+1).
\]
For \(\kappa=\varepsilon\) the residual factor is \((v+1)^2\),
so ramification at \(R_\kappa\) is simple. For \(\kappa=0\),
\(R_0=W\) and \(q=-x/\tau+O(x^2)\) on \(w=1\), giving no
ramification at the marked point.

The [mate classification](quintic_mate_family.md#two-opposite-realizations-in-one-pencil)
therefore has a geometric description on this pencil. Precisely the
mate-bearing members ramify at the common third point, and its image
selects the weight-three mark of the primitive pair. Ramification
elsewhere can also occur on a supported fiber. For \(\kappa=-3\varepsilon\)
the residual factor is \((v-1)^2\), the curve is smooth there
(\(P_q=-\varepsilon(3a+1)\)), and the carrier admits no entire translated
mate. The classification of existence uses the actual surface and mate.

For \(G=G_1\), \(q^*[0]=O+W+2D\), by the line \(x=0\) and the
tangents above. This gives a degree-four map. Over \(q=1\), the factor
\(v^2-a\) cuts \(D_+\), so \(q^*[1]=D_++2R_1\).
Comparing these two fibers and using
\(2O+R_1\sim H\sim O+W+D\) gives \([D_+-2O]=B\), the endpoint
two-torsion class. The other quartic gives \([D_--2O]=2A-J\)
by the secant through \(N\). Thus only that quartic supplies the
infinite-order contribution in the mate divisor relation above.

The infinite-order
class \([D-O]\) that fixes the weights already pushes to the zero
divisor at the level of its representative. For example the divisor
of the norm of \(F/x^4\) is \(6[1]+4[-1]-10[0]\). The norm
normalized to one at infinity is \((1-1/q)^6(1+1/q)^4\), with
first coefficient \(-2M_1=-2\). Each quartic contributes two moving
points in this plane. The norm reads their weighted image, while
the relation constraining their weights lives on the source cubic.
[Norm and principal-divisor pushforward](https://stacks.math.columbia.edu/tag/02RS)

The choice of carrier matters here. On \(L=V(x,y)\), \(G\) vanishes
and \(F\) restricts to \(-z^2w^2\). Replacing \(G\) by
\(G+\ell F\) with a linear form \(\ell\) nonzero on the generic
point of \(L\) preserves the intersection ideal and removes the line
from the carrier. The same plane pencil then loses its fixed double line.
