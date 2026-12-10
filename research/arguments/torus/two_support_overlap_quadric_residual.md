# Quadric residuals on the two-character quartic overlap

On the common-\(U,h\) locus the residual curve in either used quadric
has degree four. Its contact with the corresponding translate has degree
ten, so the degree of an actual mate on that residual curve forces
singular or endpoint contact on the heavier support.

Work over an algebraically closed field of characteristic zero. Use the
[two-character form (TS4)](two_support_quartic_source_reduction.md#canonical-quartic-forms-on-the-remaining-character-loci)
and simultaneously normalize the supports to \(C_\pm=C_{1,\pm1}\),
with spectral marks \(q_i=\pm1\). Write
\[
 H_U=z^2y-x^3,\qquad H_h=y^3-xw^2,\qquad
 F=H_U L+H_h M+\lambda Q_1Q_2,\qquad Q_i=xy-q_i zw.
\]
Assume \(F\) is integral and \((F,G_b)\) is a proper pair whose entire
cycle is \(n_1[C_1]+n_2[C_2]\) with positive weights and
\(n_1+n_2=b\).

## The residual and its contact bound

Parameterize \(Q_i\) by
\([z:x:y:w]=[ac:ad:bc:q_i^{-1}bd]\). Then
\[
 F|_{Q_i}=(bc^3-ad^3)(a^2 L+b^2 M),
\]
where \(L,M\) on the right are pulled back to the quadric. The first
factor cuts \(C_i\), of class \((1,3)\); the second cuts a residual
\(K_i\) of class \((3,1)\). Its degree in \(\mathbf P^3\) is four.
The factor is nonzero because \(F\) is integral, and \(K_i\) cannot
contain \(C_i\) because \((3,1)-(1,3)=(2,-2)\) is not effective.
Thus \(K_i\cap C_i\) has length ten on \(Q_i\).

Write \(L_z\) for the coefficient of \(z\) in \(L\) and \(M_w\) for
the coefficient of \(w\) in \(M\). The residual avoids both endpoints
if \(L_z M_w\ne0\), by evaluating its equation at the two ruling
corners. Then \(K_i\) is disjoint from \(C_j\) for \(j\ne i\).
The mate cuts a Cartier divisor of degree \(4b\) on \(K_i\), supported
at its contacts with \(C_i\). At a contact where \(F\) is smooth,
the contribution is \(n_i\) times the local contact length: in the
regular surface \(F\) the mate is a unit times the \(n_i\)-th power
of a local equation of \(C_i\). If all contacts are smooth on \(F\),
this gives \(4b=10n_i\).

In particular that equality is impossible for a heavier support,
\(n_i\ge b/2\). If the residual misses both endpoints, let
\(\kappa_i\) be the sum of the contact lengths at the points where
\(F\) is singular, and let \(s_i\) be the number of these points.
The smooth contributions are exact and each singular contact
contributes at least one, so
\[
 4b\ \ge\ n_i(10-\kappa_i)+s_i.
\]
In type \((4,5)\) the heavy triple requires \(\kappa_i\ge4\).
The heavy quadruple requires \(\kappa_i\ge6\), since
\(\kappa_i=5\) would use all twenty units at smooth contacts
while at least one singular contact remains. If all ten contacts
are simple, the bound requires at least five singular contacts
for the triple and at least seven for the quadruple.

These constraints exclude the open carrier locus with no endpoint
on \(K_i\) and with all heavy-support contacts smooth on \(F\).
For fixed \(L,M\) with \(L_zM_w\ne0\), the contacts are independent
of \(\lambda\). At each contact, varying \(\lambda\) changes
\(dF\) by a multiple of \(Q_j\,dQ_i\ne0\), so at most one
\(\lambda\) makes that point singular. For a prescribed heavier
support there are at most ten candidate parameters \(\lambda\).

The excluded open is nonempty in the carrier space. Take \(L=z\)
and \(M=w\), so \(K_i\) is the smooth ruling graph
\(a^3c+q_i^{-1}b^3d=0\), which misses the endpoints. General
\(\lambda\) makes all contacts smooth on \(F\). The quartic is
integral: a proper surface factor would restrict to a nonempty
effective divisor of equal positive bidegrees on \(Q_i\).
Neither of the two reduced irreducible factors \(C_i,K_i\) of
\(F|_{Q_i}\) has equal bidegrees, so no proper factor is possible.

## First symbols at the contacts

For the support with \(q_i=\varepsilon\in\{1,-1\}\), work in \(z=1\)
with coordinates \(s=x,\ u=y-s^3,\ v=w-\varepsilon s^4\). For a
linear form \(N\) write \(N_i(s)=N(1,s,s^3,\varepsilon s^4)\).
Put \(D=Q_1Q_2=x^2y^2-w^2\). The equation becomes
\[
 F=A u+B D,\qquad A=L+y^2 M,\quad B=\lambda+sM.
\]
Along the support \(dD=2s^5u-2\varepsilon s^4v\), using \(u,v\)
also for their linear increments. The normal linear forms
\(u,dD\) are independent at each torus point. Define
\[
 K(s)=L_i+s^6M_i,\qquad P(s)=\lambda+sM_i,\qquad
 R(s)=L_i-\lambda s^5.
\]
Here \(K\) is the equation of the contact divisor in this chart,
and at a contact \(F\) is singular exactly when \(P=0\).
The identity \(K=R+s^5P\) gives two polynomials \(P,R\) of
degree at most five for the singular contacts.

## Quintic mates with simple contact

Assume \(L_z M_w\ne0\) and the contact divisor of the heavier
support consists of ten simple points. Then \(P\) has degree
exactly five. This excludes the quadruple profile, which needs at
least seven singular contacts. For a heavy triple, the five
singular contacts are exactly the five distinct roots of \(P\).
They lie on the torus, so \(\lambda\ne0\), and \(R=kP\) for
\(k=L_z/\lambda\ne0\). Coefficient comparison gives
\[
 L_y=M_x=0,\qquad L_x=kM_z,\qquad
 L_w=k\varepsilon M_y,\qquad M_w=-\lambda/(k\varepsilon).
\]

The five smooth contacts contribute fifteen to the mate degree
on \(K_i\). Each singular contact therefore contributes one,
so \(G\) is smooth there. In this smooth surface \(F\) cuts
\(3C_i\) locally. Its quadratic term vanishes on the tangent
plane to \(G\) and consequently has rank at most two.

To test that rank let \(T=A-(k+s^5)B\), which vanishes along
the support. At a root of \(P\) the quadratic term of \(F\) is
\[
 u\,dT+dB\,\ell,\qquad
 \ell=(k+s^5)u+dD.
\]
Its only dependence on the tangent increment \(ds\) is
\(P'\,ds\,\ell\), with \(P'\ne0\). Hence the rank bound
requires \(u\,dT\) to vanish when \(ds=\ell=0\).
On this line \(v=(k+3s^5)u/(2\varepsilon s^4)\). Substituting
this value and \(M_i=-\lambda/s\), the coefficient of \(u\) in
\(2s^4 dT\) becomes
\[
 kM_y(k+s^5)+\lambda s(k-s^5)
 \equiv k^2M_y-kM_zs^2 \pmod{P}.
\]
The polynomial on the right vanishes at all five distinct roots,
so \(M_y=M_z=0\). Thus \(L=L_z z,\ M=M_w w\) and
\(\lambda^2=-\varepsilon L_z M_w\).
Scaling the equation and applying
\((z,x,y,w)\mapsto(z,rx,r^3y,r^4w)\) with \(r^5=k\)
gives \(F=zH_U-\varepsilon wH_h+D\). Changing the sign of \(w\)
exchanges the supports. This characterizes the carrier in the
simple-contact triple case up to these changes of coordinates.

The [explicit quartic–quintic realization](../../results/quartic_quintic_nonzero_first_moment.md)
has this carrier with \(\varepsilon=1\) and mate
\((x^2+yw)H_U+(y^2+zx)H_h\). On \(C_+\) its polynomials are
\(K=1-s^{10}\) and \(P=1-s^5\), giving five simple singular contacts.
On \(C_-\) they are \(K=1+s^{10}\) and \(P=1+s^5\), which have
no common root. Its entire cycle is \(3C_++2C_-\), and
\(M_1=1\) refutes UM1.

For any actual pair on this simple-contact stratum, the characterization
of \(F\) and its degree-five mate classification below identify the entire
ideal with the displayed one in the transported coordinates. Every
quintic generator of such a pair therefore has only weights \((3j,2j)\)
in degree \(4j\), listing the heavy component first.
[All quintic generators](quintic_mate_family.md#varying-the-quintic-generator-of-the-same-complete-intersection)

## The graph fibers distinguish the two marks

The ordinary scheme fibers of the quadric-pencil graph of the explicit pair
have different embedded structures. Over \([1:1]\) the torus fiber has five
punctual nilradical stalks of length two with nonzero square. Over \([-1:1]\)
it has ten of length one with square zero. At each of these points the
local pencil fiber on \(F\) is a crossing. The length of the nilradical
there is one less than the component weight, so it identifies the heavier
mark without measuring the generic thickening. The reduced torus fibers
are the two translated quartics restricted to the torus.

**Compute at an ordinary target point.** On the coordinate torus the
[full and strict pencil graphs](spectral_cusp_endpoint_contraction.md#from-the-arrangement-to-the-pencil)
both identify with the actual CI equipped with \(q=xy/(zw)\). The fiber at
\([\varepsilon:1]\) is its ordinary scheme intersection with \(Q_\varepsilon\).
Use \(z=1\), \(\xi=x\), \(u=y/\xi^3\), and \(t=\xi^5\). On this quadric
\(w=\varepsilon u\xi^4\). Removing the invertible powers of \(\xi\) gives
the two equations \((u-1)A_\varepsilon,(u-1)B_\varepsilon\), where
\[
 A_\varepsilon=1-\varepsilon t^2u^3,\qquad
 B_\varepsilon=1+(1+\varepsilon)tu^2+t^2u^4.
\]
In \(R=k[\xi^{\pm1},u^{\pm1}]\), the quotient by \((A_\varepsilon,B_\varepsilon)\)
maps isomorphically as a module to the ideal generated by \(u-1\) in the
fiber, by multiplication by \(u-1\). The support of this ideal lies on
\(u=1\), so the ideal is the fiber's nilradical. Multiplication of two
elements of the nilradical corresponds to multiplying their representatives
in the quotient and then multiplying by \(u-1\).

For \(\varepsilon=-1\), \(B_--uA_-=1-u\). The quotient is the reduced
scheme given by \(u=1,t^2=-1\), ten points in the \(\xi\)-coordinate.
Thus the nilradical has square zero. For \(\varepsilon=1\), write
\(v=tu^2\). On \(K_+=V(A_+)\) we have \(u=v^2,t=v^{-3}\).
The map \(K_+\to\mathbf G_{m,v}\) given by \(\xi^5=v^{-3}\) is étale
in characteristic zero. Since \(B_+=(1+v)^2\), the quotient has length
two at each of the five points with \(v=-1\). In each quotient
\(u-1=(v+1)(v-1)\) has order exactly one. The nilradical therefore has
nonzero square and zero cube at each of these points. Both fibers have
total nilradical length ten. The degree comparison explains this equality:
on each \(K_\varepsilon\), the full quintic cuts degree twenty and the
common quartic factor accounts for ten of it.

**Why the local length measures the weight.** More generally, suppose that
at a point of an actual CI on a smooth carrier the local pencil fiber cuts
\(C+K\), with \(C=(a)\) smooth and \(K=(b)\) sharing no component with it.
Assume that \(C\) is the only local support of the mate and has weight \(n\).
On the carrier the mate is a unit times \(a^n\), so the ordinary graph
fiber has local ring \(\mathcal O_{F,p}/(ab,a^n)\). Its nilradical is
\((a)\). The residual \(K\) locates the vanishing of the pencil
differential along \(C\), since the differential of \(ab\) on \(C\) is
\(b\,da\). For \(1\le j<n\) each quotient \((a)^j/(a)^{j+1}\) is
\(\mathcal O_{F,p}/(a,b)\) by multiplication by \(a^j\), since \(a\)
is regular modulo \(b\). Thus at a transverse contact the completed
ring is \(k[[a,b]]/(ab,a^n)\) and the punctual length is \(n-1\).
At a nontransverse contact the successive layers each have the local
intersection length. [Normal crossings divisors](https://stacks.math.columbia.edu/tag/0CBN)

For the displayed pair, the contacts found above are transverse on
\(Q_\varepsilon\) because \(1-\varepsilon t^2\) has simple roots on \(u=1\).
In ambient torus coordinates \((\xi,u,q)\), the \(q\)-derivative of
\(F/\xi^3\) at those contacts is \(2\varepsilon t-2t^2\). It is nonzero
at \(t=-1\) for \(C_+\) and at \(t^2=-1\) for \(C_-\). Consequently
\(F\) is smooth there and \(q-\varepsilon\) on \(F\) is a unit times
\((u-1)A_\varepsilon\), by subtracting the restriction at
\(q=\varepsilon\) from the ambient equation. These two branch equations
meet transversely on \(F\).
The punctual lengths give \(n_+=3,n_-=2\) using only the known reduced
support and the ordinary graph fibers. At the other five contacts on
\(C_+\), where \(t=1\), \(F\) is singular and \(B_+=4\), so the torus
fiber is reduced there.

**How the cubic meets this calculation.** In the plane \(y=\tau x\),
\(v=tu^2=\tau^2x/z\). On the displayed \(G\), the double residual
component \(v=-1\) in the \(q=1\) quadric section cuts out the common
third point of the endpoint tangents on the [residual plane cubic](quintic_mate_plane_cubic.md#the-spectral-map-on-the-residual-cubic).
In the generic plane, \(v=\tau^2\xi\) cuts \(v=-1\) simply and the
\(q\)-derivative of \(G/\xi^5\) at that point is \(u-1\ne0\). Thus the
cubic is smooth there and its map has simple ramification. Along the
double component, \(\tau^5=t^2u^5=u\).
Thus its moving point meets \(C_+\) at \(\tau^5=1\), exactly at the
five punctual defects of the graph. After the common quartic has been
factored out, the graph records the cut of \(K_+\) by the doubled
component, of length two at each point. Under \(G\mapsto G+\ell F\), the
cofactor \(B_\varepsilon\) on \(Q_\varepsilon\) changes by a multiple of
\(A_\varepsilon\). Its
restriction to \(K_\varepsilon\) is unchanged, even when the residual
cubic and the doubled quadric component disappear. For instance, a shear
by \(\ell=z\) makes the plus cofactor smooth at the five points and
tangent to \(K_+\) with the same order two. The graph's ordinary fiber
therefore retains an intersection feature of the two equations that
the displayed quintic presents as ramification on a moving curve.

Independent review reconstructed the fiber ideals and local comparison.
Exact reduction over \(\mathbf Q\) in Singular checked the restricted
equations, the two colon ideals, their nilpotent powers, and the ambient
derivatives used in the carrier and ramification comparisons.

## Moving the contacts to an endpoint

Act by \([z:x:y:w]\mapsto[\lambda^4z:\lambda^3x:\lambda y:w]\)
with \(\lambda\ne0\). This preserves both reduced quartics and their
quadric marks. In the chart \(w=1\), the five doubled residual contacts
on \(Q_+\) and the ten simple ones on \(Q_-\) all move to
\([0:0:0:1]\) as \(\lambda\) tends to zero. The reversal exchanging
\(z,w\) and \(x,y\) preserves \(F\) and takes \(G\) to \(-G\), so it
gives the other endpoint limit.

### Limit of the residual contact on a used quadric

In \(w=1\) use \(y\) and \(b=x-y^3\) on \(Q_\varepsilon\), with
\(z=\varepsilon xy\). By reversal the residual calculation above
applies with \(t=y^5\) and \(u=x/y^3\). On \(Q_+\), writing
\(v=tu^2\) gives \(u=v^2,t=v^{-3}\) modulo the first residual
equation. Modulo \((v+1)^2\) this yields
\(u-1=\tfrac23(t+1)\) and \((t+1)^2=0\). So the residual ideal is
\(((y^5+1)^2,b-\tfrac23 y^3(y^5+1))\), equivalently
\((b^2,y^5+1+\tfrac32 b y^2)\). The equivalence follows by multiplying
the first expression for \(b\) by \(y^2\) and reducing modulo
\((y^5+1)^2\). In the reverse direction, the second ideal gives
\(y^5+1=-\tfrac32 b y^2\) and \(b(y^5+1)=0\). These equations also
show that \(y\) is a unit on the original residual scheme.

Under the action \(y\mapsto\lambda y,\ b\mapsto\lambda^3 b\), the
two families of residual contacts are therefore
\[
 Q_+:\quad (b^2,\ y^5+\tfrac32 b y^2+\lambda^5),
 \qquad Q_-:\quad (b,\ y^{10}+\lambda^{10}).
\]
They are flat of length ten by monic division. At \(\lambda=0\) the
plus residual contact has two-dimensional tangent space, and the minus
residual contact lies on the smooth branch \(b=0\). Thus the two
contact schemes still differ when their support is the same endpoint.
The common reduced quartic stays fixed. Multiplying the residual
ideal by its local equation \(b\) gives the flat family of full cuts
on each used quadric: in \(R=k[\lambda,y,b]\) the quotient \(R/(bJ)\)
fits into the exact sequence with quotient \(R/(b)\) and kernel \(R/J\)
for the residual ideal \(J\). This operation cuts by the quadric first
and then takes the flat limit.

### Limit of the actual intersection on the torus

In \(z=1\) put \(r=x\), \(u=y/r^3\), and \(v=w/r^4\). For the
moving equations set \(t=\lambda^5r^5\). Up to units the first
equation is
\[
 f=u-1+t(u^2-v^2)-t^2v(u^3-v^2).
\]
The [fixed-carrier identity](../../results/quartic_quintic_nonzero_first_moment.md#proof)
gives the second equation \(g\), normalized by the power \(x^5\)
in its original chart, in the form
\[
 (1-tu^2)^2g\equiv -t^3 P\pmod f,\qquad
 P=(u-v-t(u^3-v^2))(u^3-v^2)^2.
\]
Near \(\lambda=0\) the factor \(1-tu^2\) is a unit. Saturating the
moving ideal by \(\lambda\) gives \((f,P)\) there. Indeed its two
reductions modulo \(\lambda\) are a regular sequence, so the ideal is
already \(\lambda\)-saturated. The torus part of the flat fiber is
\[
 (u-1,\ (v-1)^3(v+1)^2).
\]
It retains the \(3:2\) multiplicities. Setting \(q=u/v\) to either
used mark now cuts out just the corresponding reduced torus curve.
In particular the normal direction of the surviving thickening is
cut out to first order by the used quadric there.
The [branch calculation at the receiving endpoint](transverse_neighborhood_motion_and_conormal.md#9-the-thickened-directions-as-the-crossings-collect)
follows that direction along the moving quartics and computes the
different ways the double and triple structures extend at the limit.

The full projective flat fiber has the original Hilbert polynomial,
so a complete intersection with that polynomial would have degree
product twenty and degree sum nine, hence type \((4,5)\). The limit
ideal contains \(zH_U\) in degree four and \(x^2H_U\) in degree five
from the respective lowest intrinsic weights of the two generators.
The quintic is independent modulo linear multiples of the quartic,
so in a \((4,5)\) CI these would generate the ideal. Their common
cubic factor excludes proper intersection. The torus simplification
thus occurs in a flat limit that needs further projective equations.

### Cutting after taking the limit

At the destination endpoint the ordinary cut of the flat limit can
be calculated in \(w=1\), where the action has weights \((4,3,1)\) on
\((z,x,y)\). Use \(b=x-y^3\) and \(p=z-xy\), of weights three and
four. The full weighted initial ideal comes from the highest-weight
parts of a weighted Gröbner basis. Modulo the equations \(z=\pm xy\)
it gives the following ideals in \(k[b,y]\):
\[
 Q_+:\quad (b^3,b^2y^5,by^9),\qquad
 Q_-:\quad (b^3,b^2y^4,by^{10}).
\]
For example, extract these ideals in Singular with

```singular
ring R=0,(p,b,y),wp(4,3,1);
intvec weights=4,3,1;
poly x=b+y^3;
poly z=p+x*y;
poly H=z^2*y-x^3;
poly F=z*H+b+(x*y)^2-z^2;
poly G=(x^2+y)*H-(y^2+z*x)*b;
ideal basis=std(ideal(F,G));
ideal limit;
poly h;
for (int i=1;i<=size(basis);i++)
{
  h=basis[i];
  limit[i]=h-jet(h,deg(h,weights)-1,weights);
}
ideal plusCut=limit,p;
ideal minusCut=limit,p+2*x*y;
std(plusCut);
std(minusCut);
```

Factoring out the common branch gives punctual lengths \(9+5=14\)
and \(10+4=14\), respectively, by counting the monomials in the
residual quotient. The flat limits of the two cuts had length ten
after removing the branch. Thus at this endpoint cutting the flat
limit adds four units of punctual length on either quadric compared
with taking the flat limit of the cuts. The two operations have the
same reduced torus fibers. Direct homogenization with the family
parameter, saturation by that parameter, and specialization gave the
same two cut ideals. [Eisenbud, Theorem 15.17](https://www.math.ens.psl.eu/~benoist/refs/Eisenbud.pdf#page=345)

The [paired-chart comparison](actual_pair_to_chow_transfers.md#tracing-the-extra-length-in-the-paired-endpoint-chart)
identifies the length-four module as parameter torsion and computes
its map to the corresponding length-three module after forming the
paired image of the moving family.

## All mate degrees on the explicit fixed quartic

Fix \(F=zH_U-wH_h+D\) and the quintic \(G\) above. The quartic
summands have intrinsic torus weights \(3,13,8\), respectively.
On any translate contained in \(F\), their restrictions are
distinct monomials in the longitudinal parameter, so all three
vanish. Since \(z,w\) are nonzero on the torus, \(H_U=H_h=0\)
forces \(U=1\) and \(V=\pm1\). Thus the only translates on
this fixed quartic are \(C_+,C_-\).

Let \(T_b\) be any proper mate to this \(F\) whose entire cycle
consists of translates. Write its weights as \(r,s\ge0\), with
\(b=r+s>0\). On \(F\) the rational section \(T_b^2/G^s\) has
degree \(2r-3s\), with that same order on \(C_+\) and order zero
on \(C_-\). If \(2r-3s\ne0\), take this section or its reciprocal
to make the degree and order positive. It is regular at both
generic points by their discrete valuation rings, and a unit in
local frames at every other codimension-one point. The \(S_2\)
surface property extends the section. It lifts to an ambient form
of its degree \(d\) by \(H^1(\mathbf P^3,\mathcal O(d-4))=0\).
The lift gives sole support on \(C_+\), contradicting the
[quartic-carrier theorem](../../results/quartic_carrier_exclusion.md).

Consequently \(r=3j,\ s=2j,\ b=5j\) for some \(j\ge1\).
The ratio \(T_b/G^j\) and its reciprocal extend across the
codimension-two points by the same argument. The ratio is a
nonzero constant by projectivity and integrality. Conversely each
restriction \(T_b|_F=cG^j|_F\) with \(c\ne0\) gives the stated
cycle. This determines the exact mate degrees and sections on this
fixed quartic.

The same section division precludes an unequal mate on any
integral quartic regular at the marked generic points if it also
has a balanced mate on just these two supports. Indeed for a
balanced mate \(P\) with weights \((a,a)\) and a mate \(T_b\) with
weights \(r>s\), the ratio \(T_b^a/P^s\) extends as a section of
degree \(a(r-s)>0\) supported only on the heavier translate.
The [retained exceptional pencils](quartic_exceptional_carrier_geometry.md#all-mate-degrees-on-a-retained-exceptional-carrier)
have the exact mate sequence \(b=4j\), with equal weights
\((2j,2j)\) and restrictions given by powers of an independent
pencil section.

The joint review of PRs #198 and #199 independently reconstructed the
residual class, contact counts, first symbols, and quadratic-rank
calculation, and checked the fixed-carrier section argument. The
simple-contact result uses the ten distinct torus contacts. [R-0118](../../results/quartic_quintic_cycle_image.md)
excludes \((4,1)\) on every quartic carrier. Conversely, [R-0147](../../results/quartic_quintic_ideal_fiber.md)
shows that every actual \((3,2)\) pair in characteristic zero is a
transport of the explicit ideal. Thus the contact calculation and the
two intrinsic Hilbert limits above apply to its entire fixed-cycle CI fiber.
