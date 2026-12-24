---
id: STCI-R-0089
type: result
title: A quartic–quintic complete intersection with nonzero first spectral moment
scope: "#scope"
statement: "#statement"
proofs:
  - name: the proper pair and its generic lengths outside characteristic two
    at: "research/results/quartic_quintic_nonzero_first_moment.md#proof"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: flatness over the integers and the characteristic-two collision
    at: "research/results/quartic_quintic_nonzero_first_moment.md#arithmetic-specialization"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: the entire translated mate system on the fixed quartic
    at: "research/results/quartic_quintic_nonzero_first_moment.md#all-mate-degrees-on-this-quartic"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: the entire translated mate system on the fixed quintic in characteristic zero
    at: "research/arguments/torus/quintic_mate_plane_cubic.md#the-carrier-and-its-generic-plane-cubic"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: endpoint contact and the entire mate system on every quintic generator
    at: "research/arguments/torus/quintic_mate_family.md#varying-the-quintic-generator-of-the-same-complete-intersection"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: the two realized parameters of the opposite-weight quintic pencil
    at: "research/arguments/torus/quintic_mate_family.md#two-opposite-realizations-in-one-pencil"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---
# A quartic–quintic complete intersection with nonzero first spectral moment

## Scope

An explicit homogeneous pair over \(\mathbb Z\) and its fibers over
algebraically closed fields in every characteristic. The supports are
translates of the fixed rational quartic in one ambient coordinate system.
The mate classifications cover the displayed quartic and every quintic
generator of its displayed complete intersection. A separate pencil
through the two marked curves is classified outside characteristic two.

## Statement

In \(\mathbf P^3_{[z:x:y:w]}\), put
\[
 H_U=z^2y-x^3,\qquad H_h=y^3-xw^2,\qquad
 Q_+=xy-zw,\qquad Q_-=xy+zw,\qquad D=Q_+Q_- .
\]
Then
\[
 F=zH_U-wH_h+D,\qquad
 G=(x^2+yw)H_U+(y^2+zx)H_h
\]
define a flat family of proper \((4,5)\) complete intersections over
\(\mathbb Z\). Outside characteristic two the geometric fiber has
entire cycle \(3[C_+]+2[C_-]\), where
\[
 C_\pm=[s^4:s^3t:st^3:\pm t^4].
\]
In characteristic two, \(C_+=C_-=C_0\) and the entire cycle is
\(5[C_0]\). The marked polynomial, with both factors read in the ground
field, gives in every characteristic
\[
 \frac{\mathcal H(A,B)}{h_0}=(A-B)^3(A+B)^2,\qquad
 \frac{h_1}{h_0}=-1,\qquad M_1=1.
\]
This disproves the characteristic-zero universal first-moment
implication for actual entire translated CI cycles (UM1) and realizes
the \((3,2)\) quartic–quintic profile. The characteristic-two fiber
gives a sole-support \((4,5)\) presentation with generic length five.

On every quintic \(S_L=V(G+LF)\), the proper mates with entire translated
cycle are precisely \(cF^j+(G+LF)K\) of degree \(4j\), with \(j\ge1\)
and \(c\ne0\). Their cycles are \(3j[C_+]+2j[C_-]\) when the curves are
distinct and \(5j[C_0]\) in characteristic two. In the pencil
\(G_\kappa=(x^2+\kappa yw)H_U+(y^2+zx)H_h\) outside characteristic
two, exactly \(\kappa=1,-1\) admit such mates, with the two weights
exchanged at \(-1\).

## Proof

The quartic \(F\) is integral. In the Segre coordinates
\([z:x:y:w]=[ac:ad:bc:bd]\) of \(Q_+\), its restriction is
\[
 F|_{Q_+}=(bc^3-ad^3)(a^3c-b^3d).
\]
The two factors cut irreducible ruling graphs of classes \((1,3)\) and
\((3,1)\). A surface factor of degree \(0<d<4\) would restrict to an
effective divisor of class \((d,d)\) on \(Q_+\). It cannot vanish
identically there because \(F|_{Q_+}\ne0\), and neither proper nonempty
part of the displayed divisor has diagonal bidegree.

For the generic lengths outside characteristic two, put
\[
 a_0=xz-y^2,\qquad b_0=z^2-xw,\qquad
 c_0=x^2+yw,\qquad e_0=y^2+xz .
\]
Since \(xD=z^2H_h-y^2H_U\), one has \(xF=a_0H_U+b_0H_h\). The identities
\(a_0e_0-b_0c_0=-yH_h-wH_U\) and
\(ya_0-wb_0=zQ_+-H_h\) then give
\[
                  a_0^2G\equiv -(zQ_+-H_h)H_h^2\pmod F .
\]
At the generic point of either \(C_\pm\), the cubics \(H_U,H_h\)
generate the maximal ideal of the ambient local ring. On the torus their
Jacobian in \(y,w\) has determinant \(-2z^2xw\ne0\), so they are independent
normal parameters. Both \(x\) and \(a_0\) are units there. The relation
for \(xF\) makes the local ring on \(F\) a DVR with uniformizer \(H_h\).
The factor \(zQ_+-H_h\) is a unit at \(C_-\) and vanishes at \(C_+\).
In particular \(G|_F\ne0\), so the pair is proper. The generic lengths
are at least three at \(C_+\) and exactly two at \(C_-\).
These contribute at least \(3\cdot4+2\cdot4=20=\deg F\,\deg G\).
Bézout and purity of the complete intersection give exactly the asserted
lengths and exclude any further component.

## Arithmetic specialization

On \(z=w=0\), the restrictions \(x^2y^2,\ y^5-x^5\) are coprime in every
characteristic. A common surface component would meet that line, so
each geometric fiber is a proper CI. To see flatness directly, if
\(pH=AF+BG\) for a prime \(p\), reduce modulo \(p\). The syzygies of the
two fiber equations are generated by \((G,-F)\) modulo \(p\). Subtract
a lift of that syzygy to make \(A,B\) divisible by \(p\), then cancel
\(p\) to get \(H\in(F,G)\). The graded quotient is torsion-free over
\(\mathbb Z\), hence flat.

Over \(\mathbb Z_{(2)}\), flatness excludes irreducible components
confined to the special fiber. The two generic support closures are
contained in the proper images of the two integral parametrizations
\(C_\pm\). Both special images equal \(C_0\), and the specialized
equations vanish there. Thus the special support is exactly \(C_0\).
Purity and degree \(20\) of the proper special CI give the entire
cycle \(5[C_0]\). This collision retains odd generic length, compared
with length four in the
[binomial and exceptional-pencil collisions](../arguments/torus/quartic_hilbert_chow_limits.md#a-second-flat-arithmetic-collision-with-a-different-normal-direction).

## Independent binary residue check

In characteristic zero, the central equations on \(z=w=0\) are
\(f=x^2y^2\), \(g=y^5-x^5\), a regular sequence of length \(20\).
With normal directions ordered as \(z,w\), the first normal rows are
\((-x^3,-y^3)\) and \((xy^3,-x^3y)\). Their determinant is
\(x^6y+xy^6\), and the ordered binary Jacobian is ten times that
determinant. Its residue is the binary intersection length, so the
[marked residue](../arguments/torus/spectral_jacobian_first_jet_bridge.md#4-the-first-moment-is-a-perfect-residue-pairing-of-first-jets)
is \(\Theta=2\).

## All mate degrees on this quartic

Let \(S=k[z,x,y,w]\). On this fixed \(F\), the proper mates \(T_b\)
with entire translated cycle are exactly
\[
 b=5j,\qquad T_b=cG^j+FK,\qquad
 j\ge1,\quad c\in k^\times,\quad K\in S_{5j-4}.
\]
Their cycles are \(3j[C_+]+2j[C_-]\) outside characteristic two and
\(5j[C_0]\) in characteristic two. This classifies equation classes
modulo \(F\) in every mate degree on the displayed carrier.

On a translate with \(z=1,\ x=\xi,\ y=U\xi^3,\ w=V\xi^4\),
the three summands of \(F\) restrict to
\[
 (U-1)\xi^3,\qquad (U^2-V^2)\xi^8,\qquad
 -V(U^3-V^2)\xi^{13}.
\]
Their distinct weights force \(U=1\) and \(V=\pm1\) if the translate
lies on \(F\). Outside characteristic two the mate's cycle is therefore
\(r[C_+]+s[C_-]\), with \(r,s\ge0\) and \(b=r+s\).

On \(Q_-\), use \([z:x:y:w]=[ac:ad:bc:-bd]\) to obtain
\[
 F|_{Q_-}=(bc^3-ad^3)(a^3c+b^3d).
\]
The residual curve \(K_-\) is the smooth graph \(a^3c+b^3d=0\) of
class \((3,1)\), hence degree four. It misses both shared endpoints
and its contact with \(C_-\) on the torus is \(1+\xi^{10}=0\).
This has length ten, with ten simple points except in characteristic
five, where \(1+\xi^{10}=(1+\xi^2)^5\) gives two points of length five.
It is disjoint from \(C_+\), whose only intersections with \(Q_-\) are
the endpoints. To check \(F\) at these contacts, put
\(u=y/\xi^3,\ v=w/\xi^4,\ t=\xi^5\) on \(z=1\). Then
\[
 F/\xi^3=u-1-t^2v(u^3-v^2)+t(u^2-v^2).
\]
Its \(v\)-derivative on \(C_-\) is \(2t(t+1)\), which is nonzero at
\(t^2=-1\). At each of these smooth carrier points the mate is a unit
times the \(s\)-th power of a local equation of \(C_-\). The contact
lengths can be computed by the ambient ideal sum on either carrier.
The mate therefore cuts degree \(10s\) on \(K_-\), and also degree
\(4b\) since it contains no component of \(K_-\). Thus \(s=2j,\ r=3j,\ b=5j\).

In characteristic two the Segre proof still gives an integral \(F\).
In the coordinates just used, the linear part of \(F/\xi^3\) along
\((u,v)=(1,1)\) is \((1+t)^2(u-1)\), so \(F\) is regular at the
generic point of \(C_0\). A whole-translated degree-\(b\) mate has
cycle \(b[C_0]\). If \(5\nmid b\), choose integers \(m,n\) with
\(mb+5n=1\). The rational section \(T_b^mG^n\) of \(\mathcal O_F(1)\)
has order one at \(C_0\) and is a unit in local frames at all other
codimension-one points. The \(S_2\) property extends it, and the
hypersurface restriction sequence lifts it to a linear form on
\(\mathbf P^3\). That would give a hyperplane through the nonplanar
\(C_0\), so \(b=5j\).

In every characteristic, the ratio \(T_b/G^j\) and its inverse are regular in every
codimension-one local ring of the integral hypersurface. Its \(S_2\)
property extends both across codimension two. They are inverse
everywhere, and global regular functions are constant by projectivity
and integrality. This gives the formula for \(T_b\) modulo \(F\).
Powers of the displayed mate give the converse.

## All mate degrees on the quintic in characteristic zero

Fix the other generator \(G\) of the same pair. Every proper mate
whose entire cycle consists of translates has degree \(4j\) and
restriction \(cF^j|_G\), with \(j\ge1\) and \(c\ne0\). Thus the
entire cycle is \(3j[C_+]+2j[C_-]\) on either fixed carrier.
One proof restricts the mate to a smooth cubic in the
pencil of planes through the endpoint line. An infinite-order
class in its Picard group detects the multiplicity ratio.
[Fixed-quintic proof](../arguments/torus/quintic_mate_plane_cubic.md) ·
[Variation of the carrier](../arguments/torus/quintic_mate_family.md)

## Every quintic generator of the embedded pair

The integral members of the degree-five part of \((F,G)\), up to
equation scaling, are precisely \(G+LF\) with \(L\) linear. Each carries
the mate \(F\). When the marks are distinct, changing the ratio would
give a hypersurface cutting just one of the two quartics on the same
quintic. After two point blowups at each endpoint, the strict quartics
still have contact two at both ends on a smooth chart. A mate cutting
\(mC_+\) would therefore vanish to order at least \(4m\) on \(C_-\),
whose full restriction has degree \(16m/5\). This proves the uniform
classification. The same contact argument confines arbitrary quintics
through the pair admitting a singleton mate to four codimension-five
linear subspaces. [Endpoint proof and the full linear system](../arguments/torus/quintic_endpoint_contact.md) ·
[Equation classes and characteristic two](../arguments/torus/quintic_mate_family.md#varying-the-quintic-generator-of-the-same-complete-intersection)

In characteristic zero the degree \(4j\) mate gives the spectral form
\((A-B)^{3j}(A+B)^{2j}\) up to scalar, and its additive class on the
marked cusp is \(j\). Thus the carrier and the mate degree determine
the whole weighted arrangement here.

The degree-five part of \((F,G)\) also accounts, up to simultaneous
coordinate change, for every quintic generator on the characteristic-zero
simple-contact \((3,2)\) overlap where the heavy residual misses the
endpoints and has ten simple contacts. There the quartic is forced to
be the displayed \(F\), and the fixed-quartic classification determines
its degree-five mate modulo \(F\). The [residual-link proof](quartic_quintic_ideal_fiber.md)
removes the contact hypotheses and identifies the full characteristic-zero CI fiber.
[Simple-contact carrier characterization](../arguments/torus/two_support_overlap_quadric_residual.md#quintic-mates-with-simple-contact)

## Consequences

The degree product \(20\) is the smallest possible for a
characteristic-zero counterexample to UM1. The
[degree comparison](../arguments/torus/universal_first_moment_proof_boundary.md#minimal-degree-product-and-irreducible-generators)
reduces smaller products to the proved \((3,4)\) and \((4,4)\) cases.

In characteristic zero, the fourth-power spectral norm has germ
\((1-\tau)^{12}(1+\tau)^8=1-4\tau+O(\tau^2)\) at spectral infinity,
where \(\tau=1/q\) is the parameter on the spectral normalization.
It fails the ordinary cusp descent condition of belonging to
\(k[[\tau^2,\tau^3]]\). Equivalently the degree-five weighted spectral
divisor has nonzero class relative to \(5O\) on the marked cusp.
In characteristic two the fourth power loses its linear term,
while the spectral polynomial itself still has \(M_1=1\).

For positive integers \(r,s\), Cartier multiplicity gives the entire
cycle \(rs(3[C_+]+2[C_-])\) for \((F^r,G^s)\), of bidegree
\((4r,5s)\). Simultaneously rescaling the ambient coordinates multiplies
both spectral marks and the moment by the same nonzero scalar. In
particular every nonzero moment value occurs in bidegree \((4,5)\) after
such a change.

## Limitations

The uniform quintic-generator classification fixes the embedded ideal
\((F,G)\). The separate plane-cubic proof for \(G\) uses characteristic
zero. Quintics through the same reduced pair can have different mate
systems, as the two opposite realizations in the pencil show.
On the displayed quartic, \(G^j\) also spans the entire degree-\(5j\)
system of contact at least \(3j\) on \(C_+\) modulo the carrier, allowing
arbitrary residual curves. Higher normal terms of the quartic can remove
this space. [Maximum contact on the deformed carriers, R-0150](quartic_pencil_contact_slopes.md).

In characteristic zero the exhibited cycle has two support components.
[R-0118](quartic_quintic_cycle_image.md) excludes the remaining
\((4,1)\) orbit in the quartic–quintic cycle image. Unrestricted
sole-support STCI for the fixed quartic in characteristic zero remains open.

## Review

The pair was obtained by solving the mate-order conditions on the
[two-character overlap carrier](../arguments/torus/two_support_overlap_quadric_residual.md)
during joint review of PRs #198 and #199. The cycle calculation was
independently reproduced, including the plane and torus checks of
properness and multiplicities. The [Singular replay](quartic_quintic_nonzero_first_moment.support/check.sh)
checks the primary decompositions over \(\mathbb Q\) and \(\mathbb F_2\)
against their torus closures and degrees. Independent review checked the
arithmetic collision by flatness and local symbols, and the all-degree
proofs including the contact lengths at five and the degree-one
section argument at two.

For an alternative characteristic-zero proof
of proportionality, \(T_b^2/G^s\) has order \(2r-3s\) at \(C_+\) and
zero at every other codimension-one point. If this order is nonzero,
the ratio or its inverse extends and lifts to a sole-support mate by the
[retained-pencil section division argument](../arguments/torus/quartic_exceptional_carrier_geometry.md#all-mate-degrees-on-a-retained-exceptional-carrier).
The inherited [quartic-carrier exclusion](quartic_carrier_exclusion.md)
then gives a contradiction. The explicit counterexample and the residual
proof above are independent of that exclusion.

Independent reconstruction of the fixed-quintic route checked the quadric
factorization, the generic cubic, each divisor in the plane pencil and the
extension of the ratio by the surface’s \(S_2\) property. Two independent
arithmetic calculations verified smooth reduction at 11 and 13, the flex
test and the order-ten group at 13. The resulting non-torsion statement
concerns the section on this generic cubic.

Independent reconstruction checked the strict equations and their two
contact lengths at both endpoints for all linear forms, the endpoint
coefficient conditions in the full quintic system, and section division
at the marked generic points, including the first normal coefficient
on the merged curve in characteristic two. In the separate pencil it checked the
residual twisted cubics on both quadrics, including repeated factors,
and the torus contact length in characteristic five.

The [two-contact reconstruction control](../arguments/torus/paired_contact_reconstruction.md#the-actual-quarticquintic-control) computes the normal graph on the heavier support and the projected residual resultants directly; it does not apply the sole-support endpoint correction.

For the actual pair, the [primitive normal determinant](../arguments/torus/quartic_quintic_normal_determinant.md) computes its two conormal quotient degrees and exact endpoint attachment orders. The [last-layer comparison](five_contact_last_layer.md) uses the specific first normal relation to recover the hidden quintic of the nonzero shear powered control.
