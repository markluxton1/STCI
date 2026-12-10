# Mate realization as the quintic carrier varies

In characteristic different from two, the pencil \(G_\kappa\) admits entire
translated mates exactly at \(\kappa=\pm1\), where the two quartics
carry reversed weight assignments. Every quintic generator \(G+LF\) of
the original ideal has the original mate system in every characteristic.
In the larger family \(G_\kappa+LF\) with two distinct marked quartics,
each carrier admitting an entire translated mate has a unique weight ray.

## A closed locus for a fixed cycle

Let \(S_e=k[z,x,y,w]_e\), with \(S_e=0\) for \(e<0\), and let
\(U\subseteq\mathbf P(S_a)\) be the open space of geometrically integral
degree-\(a\) surfaces. Fix a positive mate degree \(d\) and a cycle
\(Z\) of degree \(ad\). The equation line on \(U\) gives a bundle map
\[
 S_{d-a}\otimes\mathcal O_U(-1)\longrightarrow S_d\otimes\mathcal O_U.
\]
The map is multiplication by the carrier equation. It is injective on
each fiber and has locally free cokernel with fiber \(S_d/G S_{d-a}\)
at \([G]\). The projective bundle of lines in this cokernel parametrizes
nonzero mate restrictions up to scalar and is proper over \(U\).
Every restriction represented there gives a proper pair because the
carrier is integral.

The line resultant gives a morphism from this bundle to the projective
space of Chow forms. Locally choose a representative \(T\) of the
restriction. Adding a multiple of \(G\) leaves the resultant on each
line unchanged, and rescaling either equation rescales that resultant.
The resultant is a nonzero Chow form for a proper pair, so the projective
maps glue. The inverse image of \([\operatorname{Ch}_Z]\) is closed,
and its image under the proper bundle projection is closed in \(U\).
Its geometric points are exactly the integral carriers admitting a
degree-\(d\) mate with full cycle \(Z\). [The line resultant for a
proper pair](../equations/global_equations_and_constructions.md#p-033-the-global-chow-resultant-certificate)

The same closedness holds after pulling back to a family of integral
carriers. If one member excludes a specified cycle in degree \(d\),
the corresponding locus is proper in an irreducible base.

## Two opposite realizations in one pencil

Work over an algebraically closed field of characteristic different
from two. In the notation of the [explicit quartic–quintic pair](../../results/quartic_quintic_nonzero_first_moment.md#statement), put
\[
 G_\kappa=(x^2+\kappa yw)H_U+(y^2+zx)H_h.
\]
On a translate \([1:\xi:U\xi^3:V\xi^4]\) the powers in \(G_\kappa\) are
\(5,10,15\). The extreme coefficients are \(U-1\) and
\(U^2(U^3-V^2)\), so the only translates on any member are \(C_+,C_-\).
The same holds after adding \(LF\). The powers in \(F\) are \(3,8,13\)
and those in \(L\) lie in \(\{0,1,3,4\}\), so \(LF\) contributes no
power divisible by five.

For each \(\varepsilon=\pm1\), use Segre
coordinates \([ac:ad:bc:\varepsilon bd]\) on \(Q_\varepsilon\). Put
\(A=a^2d\) and \(B=b^2c\). The restriction is
\[
 G_\kappa|_{Q_\varepsilon}
 =(bc^3-ad^3)\bigl(A^2+(1+\varepsilon\kappa)AB+B^2\bigr).
\]
Any factor \(A+\lambda B\) of the quadratic has \(\lambda\ne0\) and
defines a smooth twisted cubic \(K_\varepsilon\), the graph
\([c:d]=[a^2:-\lambda b^2]\). This uses the reduced graph even if the
factor is repeated. This also proves every \(G_\kappa\) integral. A
surface factor would cut a diagonal divisor on the quadric, and the
classes \((1,3),(2,1),(2,1)\) have no proper nonempty diagonal subsum.
On \(C_\varepsilon\), where
\(([a:b],[c:d])=([s^3:t^3],[s:t])\), the factor restricts to
\(st(s^5+\lambda t^5)\). Thus the torus contact has length five,
including in characteristic five when all five contacts coincide.

Suppose \(\kappa\ne\pm1\). Every point of either marked curve in the
torus is smooth on \(V(G_\kappa)\). On \(z=1\), the Jacobian of \(H_U,H_h\) in \(y,w\)
has determinant \(-2xw\), so these are independent normal parameters
there. The two coefficients of \(G_\kappa\) along \(C_\varepsilon\) are
\(\xi^2(1+\kappa\varepsilon\xi^5)\) and \(\xi(1+\xi^5)\), which can
vanish together only when \(\kappa=\varepsilon\). If a degree-\(d\)
mate \(T\) had entire translated cycle of weights \(r_+,r_-\), then
\(T|_{K_\varepsilon}\) would be nonzero of degree \(3d\). Near each
torus contact, \(T\) is a unit times a local equation of
\(C_\varepsilon\) to power \(r_\varepsilon\). The contact length is
computed by the same ambient ideal sum on either surface, so
\(5r_\varepsilon\le3d\). Summing gives \(5(r_++r_-)\le6d\), while
Bézout gives \(5(r_++r_-)=25d/4\). The argument applies to every proper
pair on the pencil.

At \(\kappa=1\) the mate is \(F\). At \(\kappa=-1\) the involution
\(w\mapsto-w\) interchanges the two curves and gives the mate
\(F^-=F(z,x,y,-w)\). Both carriers are integral. By the fixed-ideal
classification below and its image under the involution, their mates
have degree \(4j\) and restrict to \(cF^j\) and \(c(F^-)^j\),
respectively. The weight vectors are \((3j,2j)\) and \((2j,3j)\),
with \(j\ge1\) and \(c\ne0\). The [plane cubic proof](quintic_mate_plane_cubic.md#consequence-for-the-entire-mate-system)
also recovers the ratio at \(\kappa=1\) in characteristic zero.

## Varying the quintic generator of the same complete intersection

For any linear form \(L\), let \(S_L=V(G+LF)\), with \(G=G_1\).
Its pair with \(F\) defines the original ideal, with weights \((3,2)\)
for distinct marks and multiplicity five when they coincide. Every
\(S_L\) is integral in any characteristic. Any proper factor of its
quintic would meet the integral quartic \(F\) in a proper intersection
whose entire cycle is translated. The [fixed-quartic mate theorem](../../results/quartic_quintic_nonzero_first_moment.md#all-mate-degrees-on-this-quartic)
requires its degree to be divisible by five. In characteristic different
from two, the [endpoint contact proof](quintic_endpoint_contact.md) gives
generic regularity along both marked curves and excludes every singleton mate.

For distinct marks, the [fixed-carrier section-division theorem](fixed_surface_restriction_lifts.md#comparing-multiplicities-on-one-fixed-carrier)
and the exclusion of singleton mates force every actual weight vector
to be proportional to the known \((3,2)\). Thus \((r,s)=(3j,2j)\)
for a positive integer \(j\), and Bézout gives \(d=4j\).
The same section-division theorem, in its zero-vector case, gives
\(T/F^j\in k^\times\) on \(S_L\): the quotient has degree zero and
zero order at each marked generic point and is a unit elsewhere
in codimension one. This uses the arbitrary-characteristic seed proof,
not the narrower recorded scope \(b\ge a\) and characteristic zero
of [R-0103](../../results/fixed_whole_cycle_mate_uniqueness.md).
The entire translated mates on \(S_L\) are exactly
\[
 T=cF^j+(G+LF)K,\qquad j\ge1,\quad c\in k^\times,\quad K\in S_{4j-5}.
\]
The powers of \(F\) give the converse.

If additional curve components are permitted, \(H_U\) cuts both marked
quartics with multiplicity one for every \(L\) outside characteristic two.
Indeed, modulo \(H_U\) at their generic points the quintic is
\((y^2+zx+L(z^2-xw)/x)H_h\) by the identity for \(xF\). The coefficient
on \(C_\varepsilon\) is \(\xi(1+\xi^5)+\ell(1-\varepsilon\xi^5)/\xi\),
where \(\ell=L(1,\xi,\xi^3,\varepsilon\xi^4)\). Its degree-one term
survives, and \(H_U,H_h\) are independent normal parameters. The
remaining cycle has degree \(3\cdot5-2\cdot4=7\).

In characteristic two the two translates coincide as \(C_0\). The
same comparison of powers on a translate gives \(C_0\) as the only
possible support. A degree-\(d\) mate of multiplicity \(m\) then has
\(4m=5d\), hence \(d=4j\) and \(m=5j\). For generic regularity, write
\(u=y/\xi^3\), \(v=w/\xi^4\) on \(z=1, x=\xi\ne0\), and put
\(\ell=L(1,\xi,\xi^3,\xi^4)\). On \(C_0\), the first normal coefficient
\(\partial_u(G+LF)\) is
\(\xi^3(1+\xi^5)^2(\xi^2+\ell)\). It is nonzero at the generic point
because \(\ell\) has no term of degree two. The section \(F^j\) has
the same multiplicity \(5j\), so the zero-vector case of the same
section-division theorem again gives uniqueness up to scalar. This gives the displayed formula in
characteristic two as well.

The residual plane section can still change with the generator.
Write \(\ell_0=L(z,0,0,w)\). Since \(F(z,0,0,w)=-z^2w^2\), the
generic plane \(y=\tau x\) has fixed-line multiplicity zero on
\(G+LF\) if \(\ell_0\ne0\). If \(0\ne L\in\langle x,y\rangle\),
its restriction is a nonzero multiple of \(x\) over \(k(\tau)\),
so the fixed line has multiplicity one. At \(L=0\) it has multiplicity
two. Thus the three residual plane degrees are five, four and three,
respectively. For each generator, the
[marked divisor relation](actual_pair_to_chow_transfers.md#the-generic-plane-through-the-two-endpoints)
has to be read on its own residual curve.

## Varying both parameters

In characteristic different from two, the endpoint charts again exclude
singleton mates on \(G_\kappa+LF\).
In these charts both marked branches pass through the same smooth point,
so they lie on the same multiplicity-one component and are regular
generically there. If an entire translated mate exists, each other
surface component would meet it in a positive-degree curve cycle with
components outside \(C_+,C_-\). Hence every member with a mate is integral.
By [section division](fixed_surface_restriction_lifts.md#comparing-multiplicities-on-one-fixed-carrier),
two independent weight vectors on such a member would give a singleton
mate. The group spanned by the realized weights therefore has rank one.
Its positive generator is realized by section division, and any mate
is a power of that generator's mate up to a scalar and a multiple of
the carrier. Its two weights need not be relatively prime for this
argument to apply.

In the larger parameter space, the two integral fibers at
\((\kappa,L)=(1,0),(-1,0)\) exclude every fixed weight vector on at
least one of them. The fixed-cycle loci are therefore proper closed
subsets of the integral-carrier open, and the geometric generic member
has no entire translated mate in any degree. In characteristic zero the
degree-four locus is determined below. Higher primitive mate degrees on
the remaining special mixed members are open.

## Quartic mates in the mixed family

In characteristic zero, \(G_\kappa+LF\) has a quartic mate with entire
translated cycle exactly when \(\kappa=1\) (arbitrary \(L\)) or when
\((\kappa,L)=(-1,0)\). Both loci already have mates in all degrees \(4j\).

Indeed the only translates on the mixed carrier are the two marked
curves, by the weight calculation above. The [cycle classification](../../results/quartic_quintic_cycle_image.md)
forces weights \(3,2\) in one order. By the [embedded fiber](../../results/quartic_quintic_ideal_fiber.md),
write the ideal as \((F_\lambda^\varepsilon,G_\lambda^\varepsilon)\),
where \(\varepsilon=1\) keeps the heavier curve at \(C_+\) and
\(\varepsilon=-1\) substitutes \(-w\) for \(w\) in those generators.
Consequently \(G_\kappa+LF=cG_\lambda^\varepsilon+L'F_\lambda^\varepsilon\)
for \(c\ne0\) and \(L'\) linear. Both quintics \(G_\kappa,G_\lambda^\varepsilon\)
have weights divisible by five. A linear multiple of either quartic has
weights in the four other residue classes. Thus \(G_\kappa=cG_\lambda^\varepsilon\).
Comparing the coefficients of \(x^2H_U,\ y^2H_h,\ zxH_h,\ ywH_U\)
gives \(c\lambda=1,\ c/\lambda=1,\ c=1,\ \kappa=c\varepsilon\).
These products are independent since the coprime cubics \(H_U,H_h\)
have no syzygy with quadratic coefficients.

It follows that \(\lambda=1,\ \kappa=\varepsilon\) and
\(LF=L'F_1^\varepsilon\). For \(\varepsilon=-1\) the two quartics are
distinct and integral, so \(L=L'=0\). For \(\varepsilon=1\) the displayed
pair works for every \(L\). At any other mixed parameter with \(L\ne0\),
a first entire translated mate would have degree at least eight, since
its degree is divisible by four by Bézout. For \(L=0,\ \kappa\ne\pm1\)
the twisted-cubic proof above already excludes every degree.
