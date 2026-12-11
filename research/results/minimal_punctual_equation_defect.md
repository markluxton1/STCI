---
id: STCI-R-0146
type: result
title: A sole-supported length-nine complete intersection with a punctual equation defect
scope: "#scope"
statement: "#statement"
proofs:
  - name: two cubics, a truncated parameter and the weight-five differential
    at: "#proof"
    using: [STCI-R-0030, STCI-R-0065, STCI-R-0144]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---
# A punctual equation defect at the minimum length nine

## Scope

Work over any field \(k\), with \(B=k[[t]],\ R=B[[x,y]],\ I=(x,y)\). Write \(H=\operatorname{in}_I(J)\), \(S=B[X,Y]\), and \(\Delta=\operatorname{in}_I(IJ)/S_+H\) for the relative equation defect. In normal degrees \(x,y\) have weight one and \(t\) has weight zero.

## Statement

Put
\[
 F=t^2x-ty^2-x^2y,\qquad G=txy-y^3-x^3,\qquad J=(F,G).
\]
These are the generators of a published plane cubic pencil in different coordinates. [Kollár, Example 46](https://arxiv.org/pdf/2407.08051#page=17) · [Moschetti–Pirola–Stoppino, Example 5.4](https://arxiv.org/pdf/2407.04569#page=9)

Along the marked axis this is a finite-free complete intersection of rank nine over \(B\) with \(\sqrt J=I\) and curvilinear generic fiber. Its relative defect is \(B/(t)\) on the class of \(X^5\), killed on page \(d_1\) of the normal Koszul sequence. The comparison defects of both actual transverse fibers are zero. Together with [vanishing through length eight](small_length_relative_equation_defect.md), this gives the exact least transverse length of a sole-support pair with zero generic defect and nonzero punctual relative defect in the split finite-flat model.

Replacing \(t\) by \(s^b\), \(b\ge1\), gives relative defect \(k[[s]]/(s^b)\) in the same weight, still at transverse length nine. The original two cubics also cut out a projective complete intersection supported on a single line in \(\mathbf P^3\).

## Proof

Modulo \(t\) the equations give the coprime homogeneous cubics \(x^2y,\ x^3+y^3\). The quotient has length nine and the actual slice comparison has zero defect by the [generic generator count over a transverse field](local_filtration_comparison_defect.md#statement). Thus \(t,F,G\) form a system of parameters in the regular local ring \(R\). Regularity of this sequence in any order makes \(M=R/J\) Cohen–Macaulay with \(t\) regular. Completeness and the finite closed fiber make \(M\) finite over \(B\), hence free of rank nine.

In \(k[z]/(z^9)\), set \(h=z^2+z^5+2z^8\). The identities
\[
 h-z^2-h^2z=0,\qquad hz-z^3-h^3=0
\]
give \(x=th,\ y=tz\) in \(B[z]/(z^9)\) as a solution of the equations. The induced map is an isomorphism after inverting \(t\), since its image contains \(z\) and both sides have dimension nine. Flatness embeds \(M\) in this truncated algebra, so \(x,y\) are nilpotent and \(\sqrt J=I\).

The equality
\[
 x^5=y^2F-(ty+x^2)G
\]
puts \(X^5\) in \(\operatorname{in}_I(IJ)_5\). For any relation of order at least four, substitute \(x=th,y=tz\), divide by \(t^4\) and reduce modulo \(t\). Its five degree-four coefficients then give a relation among \(h^i z^{4-i}\) for \(0\le i\le4\). Their least \(z\)-exponents are \(4,5,6,7,8\), so all five coefficients vanish modulo \(t\). Thus \(H_4\subset tS_4\), and \(X^5\) gives a nonzero class modulo \(S_1H_4\).

To see the differential, take \(v=tx^2-xy^2\in (IM)^2\). From \(yF-tG=tx^3-x^2y^2\) and \(G=0\) one gets \(xv=0,\ yv=x^4\) in \(M\). The weight-four top Koszul class represented by \(v\,e_x\wedge e_y\) therefore maps to \(\pm[X^5]\) under \(d_1\), with sign depending on orientation. In the generic tangent parameter \(y\), the coefficient of \(y^2\) in \(x\) is \(1/t\). The [length-nine lattice bound](small_length_relative_equation_defect.md#the-remaining-map-at-length-nine) makes the entire defect cyclic of length at most one. Its only possible weight is five. The exhibited nonzero class proves equality.

The base change \(k[[t]]\to k[[s]],\ t\mapsto s^b\) is finite free. Extension preserves \(I^n,J,IJ\), their intersections and the quotients defining \(H,\Delta\). Thus it replaces \(B/(t)\) by \(k[[s]]/(s^b)\).

## Projective realization and the plane pencil

In coordinates \([w:t:x:y]\) the two cubics are independent of \(w\). The polynomial identity for \(x^5\), followed by \(G\bmod x=-y^3\), shows that the radical is \((x,y)\) over every field. The pair is a height-two complete intersection of degree nine, so its cycle is \(9[L]\) on \(L=V(x,y)\). On \(L\cap\{t\ne0\}\) the derivative \(F_x=t^2\) is nonzero, hence the [smooth-carrier comparison](local_filtration_comparison_defect.md#statement) gives zero defect there. The unique exceptional point is the cone vertex \([1:0:0:0]\).

In Kollár's equation (46.1), substituting \((X,Y,Z)=(y,x,t)\) gives \(G,F\). In Moschetti–Pirola–Stoppino's equation (6.1), substituting \((X,Y,Z)=(-y,x,-t)\) gives \(F,G\). The latter authors classify over \(\mathbb C\) the one-base-point pencils with smooth general member and irreducible members. The integral identities above give the marked-axis calculation in arbitrary characteristic. [Kollár, *Log K3 surfaces with irreducible boundary*](https://arxiv.org/abs/2407.08051) · [Moschetti–Pirola–Stoppino, *Pencils of plane cubics with one base point*](https://doi.org/10.1007/s12215-024-01131-2)

In the underlying plane pencil \(G=0\) is a nodal cubic. On its parametrization
\[
 [t:x:y]=[a^3+b^3:a^2b:ab^2],
 \qquad F(a^3+b^3,a^2b,ab^2)=a^8b .
\]
This recovers the classical cubic with branch contacts eight and one at the node discussed by E. J. F. Primrose. The contact computation explains the concentrated plane intersection. The preceding calculation of \(\operatorname{in}_I(IJ)\) measures the relative equation defect at the vertex of the cone. [Primrose, *Coincidence points of a curve*, §4](https://doi.org/10.2748/tmj/1178245233)

## Limitations

The projective support is a line. The [tangent-pencil criterion](triple_point_tangent_pencil_defect.md) explains the defect at its vertex by ordinary tangent contact and applies to nonhomogeneous local equations at common triple points. Realization by global sextics supported on the fixed quartic remains open. [Sextic comparison](small_length_relative_equation_defect.md#transverse-specialization-and-projective-scope)

## Review

Independent reconstructions checked the truncated polynomial identities over the integers, the regular closed fiber in every characteristic, the full fourth-degree relation bound, the actual Koszul representative, the DVR length bound, flat ramified base change and the projective support. The [length-five family](supported_length_five_defect_specialization.md) exhibits the reverse specialization behavior.
