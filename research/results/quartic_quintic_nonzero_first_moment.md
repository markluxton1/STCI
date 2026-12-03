---
id: STCI-R-0089
type: result
title: A quartic–quintic complete intersection with nonzero first spectral moment
scope: "#scope"
statement: "#statement"
proofs:
  - name: the proper pair and its two generic lengths
    at: "research/results/quartic_quintic_nonzero_first_moment.md#proof"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: the smooth residual quartic determines the entire translated mate system
    at: "research/results/quartic_quintic_nonzero_first_moment.md#all-mate-degrees-on-this-quartic"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---
# A quartic–quintic complete intersection with nonzero first spectral moment

## Scope

An explicit homogeneous pair over \(\mathbb Q\), considered over any
algebraically closed field of characteristic zero. The two supports are
translates of the fixed rational quartic in the same ambient coordinates.
The mate classification fixes the displayed quartic generator.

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
form a proper \((4,5)\) complete intersection with entire fundamental
cycle \(3[C_+]+2[C_-]\), where
\[
 C_\pm=[s^4:s^3t:st^3:\pm t^4].
\]
The spectral marks are \(q_+=1\) and \(q_-=-1\). Thus
\[
 \frac{\mathcal H(A,B)}{h_0}=(A-B)^3(A+B)^2,\qquad
 \frac{h_1}{h_0}=-1,\qquad M_1=1.
\]
The universal first-moment implication for actual entire translated CI
cycles (UM1) is false. The \((3,2)\) quartic–quintic profile is realized.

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

For the generic lengths, put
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

## Independent binary residue check

On the line \(z=w=0\), the central equations are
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
Their cycles are \(3j[C_+]+2j[C_-]\). This classifies equation classes
modulo \(F\) in every mate degree on the displayed carrier.

On a translate with \(z=1,\ x=\xi,\ y=U\xi^3,\ w=V\xi^4\),
the three summands of \(F\) restrict to
\[
 (U-1)\xi^3,\qquad (U^2-V^2)\xi^8,\qquad
 -V(U^3-V^2)\xi^{13}.
\]
Their distinct weights force \(U=1\) and \(V=\pm1\) if the translate
lies on \(F\). The mate's cycle is therefore \(r[C_+]+s[C_-]\), with
\(r,s\ge0\) and \(b=r+s\).

On \(Q_-\), use \([z:x:y:w]=[ac:ad:bc:-bd]\) to obtain
\[
 F|_{Q_-}=(bc^3-ad^3)(a^3c+b^3d).
\]
The residual curve \(K_-\) is the smooth graph \(a^3c+b^3d=0\) of
class \((3,1)\), hence degree four. It misses both shared endpoints
and meets \(C_-\) at the ten simple torus points \(1+\xi^{10}=0\).
It is disjoint from \(C_+\), whose only intersections with \(Q_-\) are
the endpoints. To check \(F\) at the ten contacts, put
\(u=y/\xi^3,\ v=w/\xi^4,\ t=\xi^5\) on \(z=1\). Then
\[
 F/\xi^3=u-1-t^2v(u^3-v^2)+t(u^2-v^2).
\]
Its \(v\)-derivative on \(C_-\) is \(2t(t+1)\), which is nonzero at
\(t^2=-1\). At each of these smooth carrier points the mate is a unit
times the \(s\)-th power of a local equation of \(C_-\). The local
intersection of \(K_-\) and \(C_-\) has length one, computed by their
ambient ideal sum on either carrier. The mate therefore cuts degree
\(10s\) on \(K_-\), and also degree \(4b\) since it contains no component
of \(K_-\). Thus \(s=2j,\ r=3j,\ b=5j\).

The ratio \(T_b/G^j\) and its inverse are regular in every
codimension-one local ring of the integral hypersurface. Its \(S_2\)
property extends both across codimension two. They are inverse
everywhere, and global regular functions are constant by projectivity
and integrality. This gives the formula for \(T_b\) modulo \(F\).
Powers of the displayed mate give the converse.

## Consequences

The degree product \(20\) is the smallest possible for a
characteristic-zero counterexample to UM1. The
[degree comparison](../arguments/torus/universal_first_moment_proof_boundary.md#minimal-degree-product-and-irreducible-generators)
reduces smaller products to the proved \((3,4)\) and \((4,4)\) cases.

The ordinary normalized spectral norm for this pair has germ
\((1-\tau)^{12}(1+\tau)^8=1-4\tau+O(\tau^2)\) at spectral infinity,
where \(\tau=1/q\) is the parameter on the spectral normalization.
It fails the ordinary cusp descent condition of belonging to
\(k[[\tau^2,\tau^3]]\). Equivalently the degree-five weighted spectral
divisor has nonzero class relative to \(5O\) on the marked cusp.

For positive integers \(r,s\), Cartier multiplicity gives the entire
cycle \(rs(3[C_+]+2[C_-])\) for \((F^r,G^s)\), of bidegree
\((4r,5s)\). Simultaneously rescaling the ambient coordinates multiplies
both spectral marks and the moment by the same nonzero scalar. In
particular every nonzero moment value occurs in bidegree \((4,5)\) after
such a change.

## Limitations

The all-degree mate classification is for the displayed integral quartic.
The exhibited cycle has two support components. Both the \((4,1)\)
quartic–quintic realization problem and the unrestricted sole-support
STCI question for the fixed quartic in characteristic zero remain open.

## Review

The pair was obtained by solving the mate-order conditions on the
[two-character overlap carrier](../arguments/torus/two_support_overlap_quadric_residual.md)
during joint review of PRs #198 and #199. The cycle calculation was
independently reproduced, including the plane and torus checks of
properness and multiplicities. The [Singular replay](quartic_quintic_nonzero_first_moment.support/check.sh)
checks the rational primary decomposition against the two torus
closures and their degrees. The homogeneous proof above establishes the
geometric statement over every algebraically closed characteristic-zero
field.

Independent review checked the smooth residual quartic, its ten simple
contacts, and the whole-mate degree identity. For an alternative proof
of proportionality, \(T_b^2/G^s\) has order \(2r-3s\) at \(C_+\) and
zero at every other codimension-one point. If this order is nonzero,
the ratio or its inverse extends and lifts to a sole-support mate by the
[retained-pencil section division argument](../arguments/torus/quartic_exceptional_carrier_geometry.md#all-mate-degrees-on-a-retained-exceptional-carrier).
The inherited [quartic-carrier exclusion](quartic_carrier_exclusion.md)
then gives a contradiction. The explicit counterexample and the residual
proof above are independent of that exclusion.
