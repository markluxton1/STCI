# The quartic–quintic translated-cycle image

Accepted cycle-image classification (R-0118). The proof combines residual
liaison, balanced ordinary normal layers, and the integral pullback of a
Cartier divisor at a rational double point. It is extracted and clarified from
the [frontier proof](https://github.com/markluxton1/STCI/blob/research/translated-cycle-frontier-review/research/investigations/translated-cycle-frontier/low-degree-cycles.md#the-quarticquintic-profile-41-is-empty).

## Statement and scope

Over an algebraically closed field of characteristic zero, the entire cycle
of any proper homogeneous \((4,5)\) complete intersection supported on
translates \(C_{U,V}=[s^4:s^3t:Ust^3:Vt^4]\), \(UV\ne0\), is in the
ambient diagonal orbit of \(3[C_{1,1}]+2[C_{1,-1}]\).
Every member of that orbit is realized. The [fixed-cycle ideal
fiber](../../results/quartic_quintic_ideal_fiber.md) uses the same link
with a different residual on the realized orbit. The characteristic-two
collision is outside the statement.

## Reduction by liaison

The [existing partition and carrier reductions](chow_quintic_mate_partitions.md#3-the-characteristic-zero-frontier)
leave only \((3,2)\) and \((4,1)\) on the opposite pair
\(C_\pm=C_{1,\pm1}\), after one simultaneous diagonal change of ambient
coordinates. The quartic carrier is integral and has form
\[
 F=H_UL+H_hM+\lambda D,\quad
 H_U=z^2y-x^3,\quad H_h=y^3-xw^2,\quad D=x^2y^2-z^2w^2,
\]
where \(L,M\) are linear forms. See the
[carrier reduction](two_support_quartic_source_reduction.md#canonical-quartic-forms-on-the-remaining-character-loci).

Suppose that the entire cycle is \(4[C_+]+[C_-]\). The reduced union
\(Y=C_+\cup C_-\) is locally Cohen–Macaulay. At the first endpoint
the branch ideals have sum \((y-x^3,w,x^4)\) in \(z=1\), giving length
four; reversing coordinates gives length four at the other endpoint
as well (the reversed parameter \(V\) is again \(\pm1\)).
Hence \(\chi(\mathcal O_Y)=2-8=-6\) and \(p_a(Y)=7\).

Link \(Y\) in \(Z=V(F,G)\), using the residual ideal \(I_R=I_Z:I_Y\).
This is algebraic linkage, with shared components allowed; the
[linkage account](chow_moment_residual_speciality.md#1-a-low-degree-symmetry-criterion-from-linkage)
records the precise locally Cohen–Macaulay hypotheses and cites
Franco–Kleiman–Lascu, *Gherardelli linkage and complete intersections*,
Propositions 2.1 and 2.3. The residual is pure of degree twelve, supported
on \(C_+\). The linkage genus formula is
\[
 p_a(R)-p_a(Y)=\tfrac12(4+5-4)(12-8)=10,
\]
so \(p_a(R)=17\). Equivalently, the residual-link ideal sheaf \(\mathcal I_Y/\mathcal I_Z\) on \(Z\) identifies with \(\omega_R(-5)\); the Euler characteristic sequence gives this equality.

At the generic point of \(C_+\), the two ambient local parameters are
\(F,Q_+\): the restriction of \(F\) to \(Q_+\) has multiplicity exactly
one on \(C_+\), since \(F|_{Q_+}\ne0\) and its class \((4,4)\)
cannot contain twice a \((1,3)\) curve. Thus the carrier is regular
there and \(Q_+\) is a uniformizer. The residual triple is generically
curvilinear.

## Genus forces a constant conormal direction

The first torsion-free ordinary normal layer of \(R\) is a quotient
\(A=\mathcal O_{\mathbf P^1}(-7+d)\) of
\(\mathcal O(-7)^2\), with \(d\ge0\), by the balanced conormal
splitting. The torsion-free graded algebra is
\(\mathcal O_C\oplus A\oplus A^2\) because it is generated in degree one;
higher layers vanish by purity. This part of the
[ordinary normal-layer proof](../normal-geometry/curvilinear_genus_and_defects.md#3-curvilinear-generic-algebra-the-bundle-part-is-forced)
uses purity and generic curvilinearity, not Gorensteinness of \(R\).
For total ordinary torsion length \(\tau\ge0\), its genus is
\(19-3d-\tau\). Consequently \(17=19-3d-\tau\) forces \(d=0\)
(and \(\tau=2\)). The quotient of \(\mathcal O(-7)^2\) now has
constant kernel direction in a balanced frame. Since \(F\in I_R\),
its first normal symbol belongs to that kernel.

On \(z=1,x=t\), use \(a=y-t^3,\ b=w-t^4\).
The [balanced frame](../quartic_specialization_and_symbols.md)
is \(c=b-\tfrac32ta,\ a\). Direct first-order expansion gives
\[
 H_U\equiv a,\qquad H_h\equiv-2t^5c,\qquad
 D\equiv-2t^4c-t^5a.
\]
The coefficients of the first symbol of \(F\) are therefore
\[
 P=-2t^5M|_{C_+}-2\lambda t^4,\qquad
 Q=L|_{C_+}-\lambda t^5.
\]
Both are nonzero: if \(P=0\), then \(\lambda=M=0\), and if
\(Q=0\), then \(\lambda=L=0\), contradicting integrality.
They are proportional by the constant kernel direction. Their
possible monomials have exponents \(\{4,5,6,8,9\}\) and
\(\{0,1,3,4,5\}\), respectively. The common exponents are only
\(4,5\). Thus \(L=\delta w,\ M=\alpha z\), and proportionality
forces \(\alpha\delta=-\lambda^2\). The three constants are nonzero.
Rescaling the equation and applying the intrinsic torus
(weights \(7,9,8\) on \(wH_U,zH_h,D\)) gives
\[
 F=wH_U-zH_h+D.
\]

## Local Cartier integrality excludes odd total weight

At \(p_0\) in \(z=1\), the equation is
\[
 f=w(y-t^3)-y^3+(t-1)w^2+t^2y^2.
\]
The Hessian in \(y,w\) at the origin is nonsingular. The formal
implicit function theorem gives a unique critical section
\((y_0(t),w_0(t))\), since
\[
 w_0=3y_0^2-2t^2y_0,\qquad
 y_0=t^3-2(t-1)w_0.
\]
These imply \(y_0=t^3+O(t^5)\) and
\(w_0=-2t^5+O(t^6)\); substitution shows that the critical
value has leading term \(t^8\), solely from \(t^2y_0^2\).
The formal Morse lemma over \(k[[t]]\) yields \(uv=\epsilon(t)t^8\),
with \(\epsilon\) a unit and transverse linear coordinates at
\(t=0\) proportional to \(w\) and \(y-w\).
The singularity is of type \(A_7\) and is normal locally.

On each of the two branches \(y=t^3,w=\pm t^4\), subtraction
of the critical section gives \(y-y_0=O(t^5)\) and
\(w-w_0=\pm t^4+O(t^5)\). The formal transverse coordinate
change therefore gives order four for both \(u\) and \(v\).
After four successive \(t\)-chart point blowups the two strict
curves have \(u/t^4\) and \(v/t^4\) nonzero at the central
exceptional component; their limits are different since the
leading signs are opposite. They meet that component transversely,
with \(t\) a parameter. Thus their intersection vectors on the
minimal \(A_7\) resolution are both the fourth unit vector.

The actual quintic section cuts the effective Cartier divisor
\(4C_++C_-\) near this point. If \(E_1,\ldots,E_7\) is the exceptional
chain, its integral pullback has correction coefficients
\(v\in\mathbf Z^7\) satisfying
\[
 A_7 v=5e_4,
\]
where \(A_7\) is the positive Cartan matrix. The first entry of
\(A_7^{-1}e_4\) is \(1/2\) (the full column is
\((1/2,1,3/2,2,3/2,1,1/2)\)). Hence \(v_1=5/2\), a contradiction.
This is the usual [Mumford numerical pullback](https://www.numdam.org/articles/10.1007/BF02698717/),
which agrees with ordinary pullback on Cartier divisors.
Global normality of \(F\) is not required.

The remaining \((3,2)\) orbit is realized by
[R-0089](../../results/quartic_quintic_nonzero_first_moment.md)
and simultaneous ambient diagonal transformations.

## What the proof explains

The genus determines the saturated first normal direction before the
local singularity analysis begins. The local calculation is not a
standalone restriction on all carriers: it is a parity condition on
the unique carrier remaining after this global rigidity argument.
On that carrier any local Cartier combination of the two marked
branches has even total coefficient. The proof does not extend this
parity to arbitrary quartic carriers. For the realized cycle the link
instead retains one extra layer on the heavier branch, from which both
ambient equations can be recovered.
