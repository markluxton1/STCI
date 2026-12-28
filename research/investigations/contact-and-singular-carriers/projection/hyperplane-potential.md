# One homogeneous function of the marked plane

**Scope.** Working deduction for independent verification against checkout
1132587e7c8522d30556664d9b88dfd2c5e3aec1. Let \(k\) be algebraically closed
of characteristic zero, \(C=[s^4:s^3t:st^3:t^4]\subset\mathbf P^3\) and
\(S=k[X_0,\ldots,X_3]\). A plane \(H=\sum h_iX_i\) cuts out
\(P_H(s,t)=h_0s^4+h_1s^3t+h_2st^3+h_3t^4\). Put
\[
 B=(\mathbf P^3)^\vee,\quad Z=\{(p,H)\in C\times B:P_H(p)=0\},
 \quad D=\{(p,H)\in Z:P'_H(p)=0\}.
\]
Here \(P'_H\) is evaluated in any local parameter and frame at the marked
root. Write \(\pi:Z\to B\). Unless specified, twists on \(Z\) are from \(B\).
The surface \(D\) of marked tangencies is a smooth irreducible divisor, with
\(\mathcal O_Z(D)=\mathcal O_C(2)\boxtimes \mathcal O_B(1)|_Z\) where
\(\mathcal O_C(2)\) in this one formula means degree two on the parametrizing
line. Indeed the jet of order one of this embedding has rank two everywhere.
A general tangent plane has one double and two simple roots. The image of
\(D\) is the degree-six reduced irreducible discriminant. The remaining
collisions occupy codimension at least two in \(B\).
See research/arguments/curve/special_plane_and_line_sections.md §6.
Use \(W_r=V(\mathcal I_C^{r+1})\), so \(W_0=C\), and on \(W_r\) all twists
are ambient.

## Result

Given any integer \(\sigma\ge0\), there is a linear identification
\[
 H^0(W_r,\omega_{W_r}(-\sigma))\ \simeq\
 \left\{ U\in H^0(Z\setminus D,\pi^*\mathcal O_B(\sigma)) :
  \operatorname{Tr}_{Z/B}U=0,\quad
  \operatorname{ord}_{\rm odd}U\ge 2(\sigma-r)+1 \right\}.
 \tag{1}
\]
The trace is the generic sum over the four roots. At a general tangent
plane write the colliding roots over \(u^2=s_0\) with \(s_0\) a local
discriminant parameter. The odd order is the valuation in \(u\) of the
difference between those two values of \(U\), infinite for zero
difference. Use any base frame in this definition. A rational homogeneous
function of \(h\), with the root \(p\) specified, represents such a section.
Regularity on \(Z\setminus D\) includes the simple root sheets over
singular discriminant planes. The trace condition forces the even part
to be regular at a general double root. Thus for \(r\le\sigma\) the
function extends regularly over \(Z\). For \(r>\sigma\) its pole divisor
is bounded by \((2r-2\sigma-1)D\).

For \(U\leftrightarrow\theta\ne0\), its ideal of homogeneous
constant-coefficient annihilators is exactly
\[
 \{f\in S:f(\partial_h)U=0\} =
 \{f\in S:f\theta=0\}.
 \tag{2}
\]
On the right use section multiplication, and on the left differentiate
on the affine cone over the dual space, letting the marked simple root
move. Homogeneous components of different degree cannot cancel. The
ideal on the right is saturated and defines a pure thickening of \(C\).
The least \(r\) in (1) is the last nonzero nilradical power at its
generic point.

In particular, if \(a,b>0\), \(4\mid ab\), \(\sigma=a+b-4\ge0\), a
coprime homogeneous pair of degrees \(a,b\) has sole support \(C\) **if and only if**
there is a nonzero trace-free \(U\) of degree \(\sigma\) regular on
\(Z\setminus D\) such that both \(F_a(\partial_h)U=G_b(\partial_h)U=0\).
For any such \(U\), the two equations generate its full annihilator. For
any such pair, \(U\) is unique up to scalar, with \(r\le ab/4-1\).
The criterion uses no normality, primitivity or order-one hypothesis.
It is a reformulation of actual source incidence, leaving its nonemptiness
open. It places the search on the reduced incidence and separates a
linear pole condition from a simultaneous differential annihilator
condition. A proper pair in the kernel suffices without separately
checking a length or a rank equality.

In bidegree \((6,6)\), any such pair has generic local
algebra \(k(C)[v]/(v^9)\) by
research/arguments/carriers/sextic_pair_reduction.md. Thus \(r=\sigma=8\).
The right side of (1) is the entire trace-free space of regular sections
in degree eight. It has dimension \(3\binom{10}3=360\), since
\(\pi_*\mathcal O_Z/\mathcal O_B=\mathcal O_B(-1)^3\) by the divisor
sequence. Two coprime order-six annihilators on that space would suffice.

## The scalar residue map

For \(\zeta\in H^0(W_r,\omega_{W_r}(j))\), \(j\ge1\), take the individual
dualizing residue
\[
 T_j(\zeta)(p,H)=\operatorname{res}_p(\zeta/H^j).
\]
Intrinsically it pairs \(\zeta\) with the principal part supported at
\(p\) of \(1/H^j\) in \(H^1(W_r,\mathcal O_{W_r}(-j))\). Thus the sum
of all roots' residues is zero by the global principal part, and the
construction commutes with passage to a smaller thickening through its
dualizing subsheaf. Locally choose a parameter \(t\) on \(C\) and normal
coordinates \(y_1,y_2\). Then \(\mathcal O_{W_r}\) is the truncated
polynomial algebra in \(y_1,y_2\) over the parameter ring, and finite
duality writes \(\zeta\) as a linear functional on these monomials with
coefficients times \(dt\). Apply that functional to \(H^{-j}\), then take
the usual residue in \(t\). This local formula follows from the dual of the
boundary for principal parts over the smooth parameter ring, or directly
by a Laurent-series pairing in a local basis. It gives a regular function
of the marked root and plane off \(D\), homogeneous of degree \(-j\).
Over simple roots ordinary differentiation gives
\[
 \partial_{h_i} T_j(\zeta)=-jT_{j+1}(X_i\zeta).
 \tag{3}
\]
Indeed shifting the parameter to a moving root adds a total derivative
in \(t\), whose residue is zero. These formulas can all be checked on
\(X_0=1\) with \(t=X_1\), \(y_1=X_2-t^3,\ y_2=X_3-t^4\), and on its
reversal at infinity.

Each \(T_j\) is injective. To see this, replace \(r\) by the least
order needed for \(\zeta\). This is legitimate by
\(\omega_{W_{q-1}}=\mathcal H om_{W_q}(\mathcal O_{W_{q-1}},\omega_{W_q})\),
which is the subsheaf killed by \(\mathcal I_C^q\). At the generic point
the top coefficient of \(\zeta\) on degree-\(r\) monomials is nonzero.
Expand
\[
 H^{-j}=\sum_{i=0}^r(-1)^i\binom{j+i-1}i
              (H-P_H)^i P_H^{-j-i}.
\]
Near the collision of the marked root \(x\) with \(y\), write
\(P_H(t)=(t-x)(t-y)c(t)\), \(c(x)\ne0\) at a general collision.
A summand with denominator \(P_H^q\) has pole of order at most \(2q-1\)
in \(x-y\), by taking the coefficient of \((t-x)^{q-1}\). For
\(q=j+r\) the coefficient of that exact pole is
\((-1)^{q-1}\binom{2q-2}{q-1}c(x)^{-q}\) times the numerator at collision.
The numerator there is a nonzero scalar times the top functional applied
to the \(r\)-th power of the first normal part of \(H\). At a general
point of \(C\) the tangent planes range through the full projectivized
conormal space. Their powers span by characteristic zero. Thus the top
pole really occurs, with odd order \(-2(j+r)+1\). This proves injectivity.

## Why \(T_1\) is onto the allowed residues

Write \(A_r\) for the rank-four algebra on \(B\) given by the kernel
\[
 \pi_*\mathcal O_{(r+1)Z}\xrightarrow{d_t}
 \pi_*\big(\Omega^1_{\mathbf P^1}|_{rZ}\big)
\]
on the product \(C\times B\), with zero target if \(r=0\). The same
letter \(\pi\) denotes projection from these thickenings. Differentiating
a multiple of \(P_H^{r+1}\) gives a multiple of \(P_H^r\), and the map
is onto on each fiber. At a root of multiplicity \(e\) this is
differentiation from \(k[w]/w^{e(r+1)}\) to
\((k[w]/w^{er})\,dw\), surjective in characteristic zero. The sources and
targets are locally free of ranks \(4(r+1)\) and \(4r\) by flatness of
these divisors. Thus the kernel is a vector bundle, identified by
restriction with a subalgebra of \(\pi_*\mathcal O_Z\) since the
restriction is generically injective.

At a simple branch \(u^2=s_0\), the ramified factor of this subalgebra is
\[
 k[[s_0]]+s_0^r u\,k[[s_0]]
\]
after scalar extension of the residue field if needed. Indeed \(P_H\)
can be replaced by \(u^2-s_0\) times a unit. For a polynomial representing
a kernel section, its derivative is divisible by \((u^2-s_0)^r\).
Integrating between \(-\sqrt{s_0}\) and \(+\sqrt{s_0}\) gives the stated
odd divisibility, attained by a primitive of \((u^2-s_0)^r\), since
\(\int_{-1}^1(v^2-1)^r\,dv\ne0\) in characteristic zero. This argument
uses formal polynomial primitives and survives completion. The other
two factors are unchanged.

Consequently the trace-free rational functions of degree \(-1\), regular
off \(D\), of odd order at least \(-2r-1\), are precisely
\[
 H^0(B,(A_r/\mathcal O_B)^\vee(-1)).
\]
Indeed the trace pairing is perfect over the generic étale locus. Over
the simple branch, pairing with \(1\) on the ramified factor tests
regularity of the even part, and pairing with \(s_0^r u\) tests
the claimed odd order. Away from the branch divisor this is ordinary
regularity. These codimension-one tests suffice since \(B,Z\) are smooth,
\(\pi\) is finite and the dual is locally free. The trace-free condition
annihilates constants.

The divisor sequences give
\[
 0\to A_r/\mathcal O_B\to \mathcal O_B(-r-1)^{4r+3}
 \to T\to0,\qquad
 0\to T\to\mathcal O_B(-r)^{4r+1}\to\mathcal O_B\to0,
\]
where \(T=\pi_*(\Omega^1_{\mathbf P^1}|_{rZ})\).
Dualizing, twisting by \(-1\) and taking sections gives
\[
 (4r+3)\binom{r+3}{3}-(4r+1)\binom{r+2}{3}
 =\sum_{i=0}^r(i+1)(7i+3)
\]
as the dimension of the target. This equals \(h^1(W_r,\mathcal
O_{W_r}(-1))=h^0(W_r,\omega_{W_r}(1))\) by the conormal filtration with
\(N_{C/\mathbf P^3}=\mathcal O_{\mathbf P^1}(7)^2\).
Hence \(T_1\) is an isomorphism.

## Integrating and differentiating

For each \(g\in S_\sigma\), the one-form
\[
 \alpha_g=\sum_i T_1(X_i g\theta)\,dh_i
\]
is homogeneous of weight zero, horizontal for scalar dilation because
\(\operatorname{res}_p(g\theta)=0\), and closed by (3).
It descends to a regular closed form on \(Z\setminus D\). All such forms
are exact there. In fact projection to \(C\) is an affine-plane bundle.
On each of the two standard affine charts, impose \(P_H(t)=0\) and
\(P'_H(t)=1\) to eliminate the constant and linear coefficients in that
chart. The resulting chart is affine three-space. Polynomial closed
one-forms have polynomial primitives in characteristic zero. The
difference on the connected overlap is constant and can be removed.
Choose the unique primitive \(U_g\) with trace zero, possible since
the derivative of the trace is zero. This choice is linear in \(g\).

Descend in degree. For \(g\in S_j,\ j<\sigma\), define
\[
 U_g={1\over \sigma-j}\sum_i h_i U_{X_i g}.
\]
Then \(\partial_{h_i}U_g=U_{X_i g}\), by induction, symmetry of the
next derivatives, and Euler's identity for the weight \(\sigma-j-1\).
Set \(U=U_1\). It has trace zero, weight \(\sigma\), and
\[
 g(\partial_h)U=T_1(g\theta)\qquad(g\in S_{\sigma+1}).
 \tag{4}
\]
Trace-free homogeneous solutions of (4) are unique. If all derivatives
of order \(\sigma+1\) vanish, those of order \(\sigma\) are constants
in the function field of the connected incidence cone, hence zero by
trace. Descending gives zero. The simple branch derivation in a
transverse base variable has leading normal part \((2u)^{-1}\partial_u\)
after choosing a local square root coordinate. A nonzero odd term of
least order \(k\) therefore has least order \(k-2d\) after \(d\)
such derivatives, with nonzero coefficient. In affine cone coordinates
each partial derivative lowers odd order by at most two and some fixed
coordinate derivative attains this drop at a general branch. The even
part is regular by trace. Applying this to (4) gives exactly the bound
in (1), with equality for the least \(r\) needed for \(\theta\), since
we may choose \(g\) nonzero at a general point.

Conversely, given \(U\) on the right of (1), every derivative of order
\(\sigma+1\) belongs to the target of \(T_1\). Differentiation preserves
regularity wherever the marked root is simple, even if other roots
collide. Write \(g(\partial_h)U=T_1(\zeta_g)\). Commutativity and (3),
using injectivity of \(T_2\), give
\[
 X_i\zeta_{X_j f}=X_j\zeta_{X_i f}\qquad(f\in S_\sigma).
\]
Thus on \(X_i\ne0\) put
\(\theta=\zeta_{X_i^{\sigma+1}}/X_i^{\sigma+1}\).
The identities let us replace the variables in any monomial one at a
time, so the local sections agree and \(g\theta=\zeta_g\) for every \(g\)
of degree \(\sigma+1\). Uniqueness in (4) proves (1).

If \(f\in S_d\) with \(d\le\sigma+1\), vanishing of
\(f(\partial_h)U\) implies \((gf)\theta=0\) for all \(g\) of degree
\(\sigma+1-d\), hence \(f\theta=0\) by the coordinate charts.
Conversely vanishing of those derivatives of \(f(\partial_h)U\)
forces that function to vanish, by trace as above.
For \(d=\sigma+j\), \(j\ge1\), (3) gives
\[
 f(\partial_h)U=(-1)^{j-1}(j-1)!\,T_j(f\theta).
\]
This proves (2) in all degrees.

The image of multiplication by \(\theta\) is a subsheaf of a
Cohen–Macaulay dualizing module on a pure curve, so it has no punctual
subsheaf. Its annihilator is the ideal sheaf of a pure curve \(X\)
supported on \(C\), and section multiplication reads its saturated
homogeneous ideal. By finite duality \(\theta\) belongs to
\(H^0(X,\omega_X(-\sigma))\). If a proper pair of the prescribed
degrees annihilates \(U\), then \(X\subset Y=V(F,G)\), and
\[
 0\ne\theta\in H^0(X,\omega_X(-\sigma))
   \hookrightarrow H^0(Y,\omega_Y(-\sigma))=H^0(Y,\mathcal O_Y)=k .
\]
The last two equalities follow from CI adjunction and the Koszul
resolution. The nonzero constant is a generator everywhere, so its
annihilator in \(\mathcal O_Y\) is zero and \(X=Y\). Conversely a
sole-support CI has \(\mathcal I_C^{ab/4}\mathcal O_Y=0\) by generic
length and purity. The adjunction generator injects by finite duality
into \(H^0(W_{ab/4-1},\omega_{W_{ab/4-1}}(-\sigma))\) and supplies \(U\).
These injections correspond to the inclusions in (1), because
individual residues are compatible with restriction of principal parts.
No smooth deformation or limiting CI is invoked.

## Saturated étale order for a projected thickening

For a pure thickening \(X\) of generic length \(m\) and last nonzero
generic power \(r\), let
\(E_X\) be the finite flat incidence algebra of intersections with all
planes over \(B\). This is locally free by constant length \(4m\) and
flatness of the universal Cartier cut on \(X\times B\). The étale
splitting of the reduced algebra over the discriminant complement
defines an inclusion of its generic algebra in \(E_{X,k(B)}\).
The intersection of this generic subalgebra with \(E_X\) is exactly
the order \(A_r\) above, independent of the other data of \(X\).

Indeed one may lift a local parameter \(t\) of the reduction to \(X\).
On the incidence \(P_H(t)\) is nilpotent with exponent at most \(r+1\).
A section of \(A_r\) evaluates unambiguously on this lifted parameter.
Changing it by a nilpotent in \(\mathcal I_C\mathcal O_X\) leaves the
value unchanged by Taylor expansion, since its \(j\)-th derivative
for \(1\le j\le r\) is divisible by \(P_H^{r+1-j}\).
This embeds \(A_r\) and agrees generically with the étale section.
For equality, test codimension one. The locally free sheaves \(A_r\)
and \(E_X\) are reflexive on smooth \(B\). Each is the intersection of
its height-one lattices in its generic fiber, so the intersection
defining the saturated order can likewise be computed there.
Only the simple branch needs checking. The
ramified factor has order \(k[[s_0]]+s_0^r u\,k[[s_0]]\) as above.
The class of \(s_0^r u\) has nonzero image in the incidence fiber at
a general collision. Indeed use the primitive of \((u^2-s_0)^r\)
above. In the special fiber it is a nonzero multiple of \(u^{2r+1}\).
In the local ring of \(X\) at a general point write the plane equation
as \(c\,u^2+v\), \(c\) a unit and \(v\) in the nilradical. Then modulo
the plane equation \(u^{2r+1}=(-1)^r u v^r/c^r\), which is nonzero.
To justify this, work where the nilradical graded pieces are all
locally free. The plane equation acts on every piece by the
nonzerodivisor \(cu^2\). Hence intersection with the last layer is
exactly the plane equation times that layer. A general tangent plane
has \(v^r\) nonzero on the last-layer fiber since powers span in
characteristic zero. Therefore \(u v^r\) survives modulo \(u^2\)
on that layer. Constants are independent by reduction. This proves
the asserted equality, including \(r=0\) by the reduced case.

Consequently on every general pencil of planes, the projection order
has six \(A_{2r}\) points, locally \(k[[u^2,u^{2r+1}]]\) for \(r\ge1\),
and normalization defect and arithmetic genus \(6r\).
For \(r=0\) it is the smooth normalization.
At selected pencils higher contact or a vanishing top symbol may
enlarge the saturated order. Restricting \(A_r\) need not commute with
taking the saturation. This sharpens the general-projection version
of the comparison in research/arguments/carriers/tame_projection_sections.md
without asserting equality in its two-endpoint projection.

A strict failure under restriction occurs on \(X=2C\) on the smooth
quadric, a test thickening independent of any CI assumption. In the
chart \(X_0=1\), put \(x=X_1,\ y=X_2,\ X_3=xy\) and
\(\epsilon=y-x^3\), so \(\epsilon^2=0\). Take the pencil
\(H-s_0X_0\) for \(H=X_0-X_1-X_2+X_3\).
Its center misses \(C\). The restriction of \(H\) has one double root
at \(x=1\), its two other roots are simple, and the pencil crosses
the discriminant transversely. Write \(u=x-1,\ c=x^2+x+1\).
On the fiber at \(s_0=0\) the equation is \(u(cu+\epsilon)=0\), so
\(u^3=0\) near the marked point. After completion isolate the ramified
factor of the reduced cover by its monic quadratic with special value
\(u^2\). Its primitive in \(u\) represents a nonconstant basis element
modulo constants in the ramified part of \(A_1\), by the kernel
calculation. It specializes to \(u^3/3\), nonzero in the kernel on
\(k[u]/u^4\), yet zero in \(E_X/s_0 E_X\). Thus the restricted
inclusion is unsaturated over the pencil DVR. This example was
supplied by the independent projection verifier.

## Sources and limits

* Serre duality and finite duality for curves underlie the principal
  parts and adjunction argument. See
  [Stacks, Duality](https://stacks.math.columbia.edu/tag/0E31)
  and [finite morphisms](https://stacks.math.columbia.edu/tag/0AWZ).
  The input fixed geometry, conormal splitting and use of ideal powers
  are in research/arguments/curve/fixed_quartic_geometry.md and
  research/arguments/torus/marked_apolar_realization.md.
* The divisibility by an odd power of a difference of two roots
  is the quasiinvariant condition. Compare [Bandlow–Musiker, §5](https://arxiv.org/pdf/0707.3174)
  for a basis by polynomial integrals in the \([n-1,1]\) isotypic
  component for the full symmetric group. Here the derivative kernel on the marked-root
  cover handles the incomplete four-coordinate linear system.
* [Fabre](https://arxiv.org/pdf/1002.4211) studies Abel–Radon transforms
  of locally residual currents, notably trace and analytic extension.
  Here the total trace vanishes and we retain individual residues.
  [Elias–Rossi](https://arxiv.org/pdf/1705.05686) describe admissible
  positive-dimensional Gorenstein inverse systems. Here the scalar
  rational potential is constructed directly in the fixed incidence.
  No literature-priority claim is intended.
* This is not a proof of existence or exclusion of any unverified
  bidegree. The open problem in these terms is whether the differential
  kernel of a nonzero allowed \(U\) ever contains a coprime pair with
  degree sum \(\sigma+4\). Individual powers of equations through the
  reduced curve annihilate every potential at sufficiently high order.
  In fact exponents \(r+1\) guarantee this annihilation, but two such
  powers have total degree at least \(4r+4\). Nonzero sections in (1)
  require \(4\sigma\le7r-2\) by the conormal filtration. Hence these
  guaranteed powers overshoot \(\sigma+4\).
