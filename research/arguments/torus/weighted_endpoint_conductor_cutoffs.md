# Weighted endpoint interpolation and total contact in a plane curve

**Source.** *STCI-pure-powers-and-endpoint-contact.md*, §§1–6,
December 20, 2026. Work over an algebraically closed field of
characteristic zero. Take an actual proper homogeneous complete
intersection \(Y=V(F_a,G_b)\subset\mathbf P^3\), in coordinates
\([z:x:y:w]\), whose **entire** reduced support is a union of
translated quartics
\[
 C_p=[1:t:ut^3:vt^4],\qquad p=(u,v)\in T=(\mathbf G_m)^2 .
\]
Write \(n_p\) for its generic multiplicity at \(C_p\) and
\(m=ab/4=\sum_p n_p\). Use the already established
[paired Chow section](chow_section_spectral_geometry.md#the-intermediate-plane-zero-cycle-chow-form)
in its normalized affine frame,
\[
 {\mathcal P}(S,T)=\prod_p(T-u_p/v_p-S/v_p)^{n_p}.
\]
Here the second \(T\) is a polynomial variable, distinct from the
mark torus. A pure power in both variables means a singleton mark,
since the linear factors distinguish the paired coordinates. A pure
power after setting \(S=0\) does not distinguish marks on one quadric.
The arguments below bound actual realizations of that Chow form; they
do not assert that prescribing the product determines a defining pair.
For a singleton the degree exclusion of [Djaljapayan, Theorem 1.1](https://arxiv.org/abs/2612.26121)
requires both degrees at least five, and [Hellus–Hübl, Theorem 1.2](https://arxiv.org/abs/1312.7661v2)
forces common extreme factors. Neither restriction is imported to an
arbitrary entire arrangement.

Use the [entire finite modification](tropical_thickenings_and_endpoint_duality.md#the-entire-finite-modification)
and its two endpoint lattices, with the extension to an arrangement
spelled out below. The
[endpoint interpolation](orbit_endpoint_interpolation.md)
and [mark forcing](orbit_mark_forcing.md)
already control the same separated family and positive summands;
the new bound uses the weighted interpolation degree of the **whole**
fiber at each end.

## Whole-arrangement conductor cutoff

Let \(X\) be the closure of the full inverse image of the open torus
part of \(Y\) in \(\mathbf P^1\times T\), saturated by the parameter
at both ends, and \(\pi:X\to\mathbf P^1\) the projection.
A power of the ideal of the finite set of marks annihilates the
generic algebra and hence its full torus restriction by purity.
The closure is finite over the parameter line, and torsion-free
there by purity and saturation. Thus
\[
 \mathcal B=\pi_*\mathcal O_X=\bigoplus_p\mathcal B_p
   \simeq\bigoplus_{i=1}^m\mathcal O(\beta_i),
   \qquad \beta_i\ge0.
\]
The summands \(\mathcal B_p\) of rank \(n_p\) are the algebra
factors over the disjoint marked sections. Nonnegativity follows
because \(\mathcal B\) is a quotient of the constant algebra of
a finite neighborhood of the marks.

Use the quotient coordinates at the two ends in weight order
\(3,4\):
\[
 (u_0,v_0)=(u,v),\qquad
 (u_\infty,v_\infty)=(v^2/u^3,v^3/u^4).
\]
Let \(\omega_\epsilon\), for \(\epsilon=0,\infty\), be the
least integer \(k\) for which the monomials
\(u_\epsilon^i v_\epsilon^j\), \(i,j\ge0,\ 3i+4j\le k\),
span the **entire** special fiber algebra of \(\mathcal B\).
That degree is finite: \(u_\epsilon,v_\epsilon\) are units in the
finite algebra, so polynomial monomials also span the Laurent
algebra. One can compute \(\omega_\epsilon\) by rank on the
saturated fiber, not by evaluating on reduced marks alone. Set
\[
 D=\omega_0+\omega_\infty-4(a+b)+14.
\]
Then
\[
 \boxed{0\le\max_i\beta_i\le D.} \tag{1}
\]
In particular, a characteristic-zero singleton requires \(D\ge1\).

To see this, the parametrization induces a proper map
\(\nu:X\to Y\), finite because the fibers over either endpoint
are finite and the map on the torus is an isomorphism.
Purity gives the injection of \(\mathcal O_Y\) into
\(\nu_*\mathcal O_X\). At zero use \(t_0=x/z=t\);
at infinity use the actual projective parameter
\(t_\infty=y/w=t^{-1}u/v\), not just \(t^{-1}\).
The latter differs by a unit from \(t^{-1}\) on \(X\), so
defines the same fiber. In each completion the separated algebra
\(B\) is finite free over \(R=k[[t_\epsilon]]\): it is complete
for this parameter, has finite special fiber, and the parameter
is regular. The projective image algebra \(A\) contains
\(t_\epsilon^3u_\epsilon,t_\epsilon^4v_\epsilon\), and also
\(R\). The monomial basis of the full fiber of weight at most
\(\omega_\epsilon\) lifts to an \(R\)-basis of \(B\).
Multiplying every basis element by \(t_\epsilon^{\omega_\epsilon}\)
puts it in \(A\). This proves
\(t_\epsilon^{\omega_\epsilon} B\subset\mathfrak c\), where
\(\mathfrak c=\operatorname{Hom}_A(B,A)\) is the conductor:
the included submodule is already a \(B\)-ideal.
The basis is simultaneous over all marked components; a
separate cutoff for each mark would not by itself prove this
inclusion downstairs, where all components share the endpoint.

The finite-duality identities
[for the actual conductor](tropical_thickenings_and_endpoint_duality.md#actual-endpoint-lattices-and-the-full-conductor-boundary)
work unchanged for this finite modification, since they follow
from inversion of the local parameter in the common generic algebra,
the Gorenstein CI dualizing sheaf of \(Y\), and finite duality
([Stacks, Tag 0BUK](https://stacks.math.columbia.edu/tag/0BUK)).
Here \(\nu^*\mathcal O_Y(1)=\pi^*\mathcal O(4)\) by the
four base-point-free coordinate sections. Hence
\[
 \begin{split}
 \mathcal B(-\omega_0[0]-\omega_\infty[\infty])
  &\hookrightarrow \pi_*\mathfrak c
    \simeq \mathcal B^\vee(14-4a-4b),\\
 \mathcal B&\hookrightarrow\mathcal B^\vee(D).
 \end{split} \tag{2}
\]
Restrict the injection to a largest-degree summand:
the largest degree on the right is at most \(D\); vanishing
of maps from higher to lower line-bundle degree proves (1).
The map in (2) is a \(\mathcal B\)-module map, with the
usual dual module structure on \(\mathcal B^\vee\).

If \(D=0\), the quotient of the constant algebra is a trivial
bundle, so the coordinate sections and ring multiplication have
constant entries in a global basis. Purity then makes the original
homogeneous ideal invariant under the intrinsic integer-weight
torus. For a singleton, translate its mark to (1,1) by a diagonal
coordinate change commuting with the intrinsic torus, and apply the
[invariant-ideal exclusion R-0040](../../results/invariant_supported_ci_exclusion.md).
For an entire arrangement, the original CI is ACM and avoids
\(z=w=0\); full torus invariance implies the sign invariance of
[R-0084](../../results/chow_acm_parity_vanishing.md), hence
\(\sum_p n_pu_p/v_p=0\). The source trace calculation modulo
\((z^2,w^2)\) is already owned by the [first moment theorem](chow_arrangement_moments.md#the-first-moment-theorem). The invariant trace obstruction does not
say that every arrangement has nonzero movement.

## Multiplicity and stable log-zero cutoffs

Suppose \(n_p>1\) and one defining row has generic normal order
one at \(p\). The generic local algebra at that mark is
curvilinear. Let \(\delta_p\) be the degree of its kernel-direction
map, using the **fixed quotient coordinates** \(du,dv\) and
base parameter \(t\); it is the degree of the primitive binary
normal row after cancellation, including at infinity. Do not replace
this by a degree in a balanced normal bundle. Let \(J\) be the
augmentation ideal of \(\mathcal B_p\), and \(J_i\) the saturation
in \(\mathcal B_p\) of its generic \(i\)-th power. Then
\(J/J_2\simeq\mathcal O(\delta_p)\): the two coordinate
differences generate this rank-one quotient, and their relation
is the primitive normal row. Multiplication defines a generically
nonzero map
\(\mathcal O((n_p-1)\delta_p)\to J_{n_p-1}\subset\mathcal B_p\).
It is well-defined since replacing any lifted factor in \(J\)
by an element of \(J_2\) kills the product generically and hence
everywhere by flatness. By the conductor cutoff,
\[
 \boxed{(n_p-1)\delta_p\le D,\qquad
 m-n_p\ge m-1-\lfloor D/\delta_p\rfloor\quad(\delta_p>0).} \tag{3}
\]
For any simple mark \(n_p=1\) its length is already known.
A positive right side in (3) forces other support and hence a
nonempty stable log-zero divisor. This is a total multiplicity
outside the chosen mark, not necessarily that many distinct marks.

The arbitrary-order version uses the local coefficient ideal
\(K_p\) of the two normalized rows in \(\mathcal O_{T,p}\).
As in [mark forcing](orbit_mark_forcing.md#getting-positive-levels-from-the-actual-equations),
each coefficient lands in the positive-degree part of
\(\mathcal B_p\): reducing a row modulo positive summands
leaves a polynomial identity with constant vector coefficients.
The degree filtration \((\mathcal B_p)_{\ge j}\) is
multiplicative, since a bundle map from a line bundle of larger
degree to one of smaller degree is zero. Thus
\(K_p^{D+1}\) annihilates the generic algebra. More generally
choose coefficients of each row separated in weight from every
other nonzero coefficient of that row by at least \(g>0\).
Their images lie in \((\mathcal B_p)_{\ge g}\): on a
summand of degree \(\beta<g\), the selected coefficient's exponent
interval \([w,w+\beta]\) is disjoint from that of every other
coefficient in its own row; its entire projection therefore vanishes.
This particular gap lemma needs no nonzero-first-moment hypothesis. If they generate a primary ideal \(K'_p\)
at \(p\), then
\[
 \boxed{n_p\le
 \operatorname{length}\!\left(
 \mathcal O_{T,p}/(K'_p)^{1+\lfloor D/g\rfloor}\right).} \tag{4}
\]
Indeed the displayed power acts by zero on the generic fiber at
the mark by (1), which is a quotient of the transverse local ring
after scalar extension to \(k(t)\). The coefficient ideal is
not itself the generic transverse ideal. Formula (4) bounds
generic length, not only the nilpotence index; it requires neither
generic curvilinearity nor an assumed list of all marks. A certified
upper bound for \(D\) may replace it in (3)–(4).

If the joint coefficient ideal is reduced on the torus, then at
every actual mark it generates the maximal ideal. More generally
suppose the selected gap-\(g\) coefficients generate the maximal
ideal at every actual mark. For a repeated mark, at least one generic
linear row is nonzero, since the differentials of these coefficients
span the cotangent plane. That row is not a unit and gives normal
order one. Thus the generic algebra is curvilinear; its augmentation
ideal has nilpotence index \(n_p\). The same index statement holds
for a simple mark. Consequently \(n_p\le1+\lfloor D/g\rfloor\).
In the reduced coefficient case we may take \(g=1\); also the
kernel direction of a repeated mark cannot be constant, since
then all coefficient differentials of both rows annihilate the
same one-dimensional direction.

If \(N\) is the number of distinct marks, this gives
\(N\ge\lceil m/(1+\lfloor D/g\rfloor)\rceil\).
The total number of ordinary and exceptional zeros, with
multiplicity, of the stable logarithmic section on the fiber over
\(S=0\) is \(N-1\), by the
[stable character calculation](marked_character_and_residual_tests.md#1-the-first-jet-couples-the-exceptional-curves).
For one mark the two-puncture logarithmic line has zero count zero;
there is no assertion of a stable two-marked genus-zero moduli curve.
The main component contributes the number of occupied spectral
values minus one (zero if there is only one), and each group of
\(l\) coincident spectral values contributes \(l-1\) on its tail;
when all collide only the retained tail carries zeros. The residues
at marks or stable nodes do not vanish in characteristic zero.
We obtain
\[
 \boxed{\#\{\text{ordinary and exceptional log zeros, with multiplicity}\}
  \ge \left\lceil\frac{m}{1+\lfloor D/g\rfloor}\right\rceil-1.} \tag{5}
\]
Reducedness here is a condition on the coefficient ideal, not
on the projective CI or the multiplicity of its translated
components.

## Computing the cutoff by weighted plane relations

In the lower chart use the affine variables \((x,y,w)\), with
weights \((1,3,4)\), and at infinity use the reversed chart.
Write \(S_*=k[X_1,Y_3,W_4]\) for this weighted polynomial ring,
and \((S_*)_\lambda\) for its weight-\(\lambda\) part. These
subscripts indicate weights, not different marks.

Suppose two coprime weighted homogeneous forms \(H,J\)
of weights \(\alpha,\gamma>0\) vanish on the separated
special fiber in \(X_1=1\). Then at that end
\[
 \omega_\epsilon\le\alpha+\gamma-7. \tag{6}
\]
In fact substitute \(X_1=X,\ Y_3=Y^3,\ W_4=W^4\)
to pass to the ordinary projective plane. This is a finite
map to the weighted plane, and over the mark torus its
restriction is a degree-twelve finite étale cover. The two
pulled-back forms are coprime (a common curve would map to a
common curve under the finite map), so their ordinary-plane
complete intersection \(Z'\) is zero-dimensional. Its Koszul
resolution gives
\(H^1(\mathcal I_{Z'}(\alpha+\gamma-2))=0\):
the last twist there is \(-2\) and the middle terms are
\(\mathcal O(\alpha-2),\mathcal O(\gamma-2)\).
Hence sections of common degree \(\alpha+\gamma-2\) interpolate
any function on the entire lifted torus fiber; restriction
from \(Z'\) to that subscheme is surjective because both schemes
are finite. To interpolate a function on the original fiber,
multiply its pullback in the chart \(X=1\) by the unit
\(Y^2W^3\). Project the resulting interpolating homogeneous
polynomial to character \((2,3)\) for \(\mu_3\times\mu_4\).
This does not change the chosen restriction because it has
that character. All retained monomials are divisible by
\(Y^2W^3\); removing the latter leaves a polynomial in
\(X,Y^3,W^4\) of common weight \(\alpha+\gamma-7\).
This proves (6), including all nilpotents in the actual
fiber.

In particular a lowest weighted form of an actual local relation
vanishes on the separated fiber: substitute the weight-one
parameter and the two rescaled mark coordinates, divide by its
lowest parameter power and reduce at the endpoint. The same
argument applies to formal local relations, since increasing
weights give increasing powers of the complete endpoint
parameter.

### Regular weighted initial pair and the exact cutoff

Suppose two generators of the actual completed projective
local ideal have coprime lowest weighted forms \(H,J\).
This is always achievable at an end with an irreducible
lowest form \(H\) of either original row. If the other
lowest form is divisible by \(H\), subtract the product of
the corresponding weighted polynomial quotient with its actual
generator. The smallest weight of the remainder increases.
If this procedure did not terminate, completeness of the
positive-weight filtration would express the other generator
as a formal multiple of the first, contradicting that the
local ideal has height two. The successful finite shears
preserve that ideal. They need not be global homogeneous
changes of the original pair.

The weighted initial ideal is \((H,J)\). For a relation written
as \(A F+B G\), any cancellation of the lowest weighted terms
is given by the Koszul syzygy of the coprime leading forms.
Replace the leading coefficients by means of the same
Koszul syzygy of the actual generators, raising their
minimum weighted degree. Iterate until the leading term of
the relation is reached. Thus its leading form belongs to
\((H,J)\). This uses a finite number of steps for any nonzero
relation of prescribed order.

The associated graded local algebra is consequently
\(S_*/(H,J)\), a one-dimensional weighted complete
intersection. Its reduced support is exactly the weighted
cone of the union of the monomial orbit branches in this
chart: the local ideal is contained in their weighted
homogeneous ideal, which is radical, and contains some
power of it, by the actual entire-support hypothesis.
Passing to initial ideals preserves this sandwich; the
branch ideal and its powers are weighted homogeneous and
their formal completions have the same initial ideals.
No branch lies in \(X_1=0\) except its origin, so \(X_1\)
is regular on this unmixed complete intersection. Regularity
in the associated graded algebra implies that taking
the original quotient by \(X_1\) commutes with taking
the associated graded algebra: multiplication by \(X_1\)
increases every finite weighted order by exactly one.

The Hilbert series of \(S_*/(H,J,X_1)\) is the polynomial
\[
 P(q)=\frac{(1-q^\alpha)(1-q^\gamma)}
               {(1-q^3)(1-q^4)}.
\]
Its sum of coefficients is the length of the projective
endpoint algebra cut by the actual parameter, namely \(m\)
by the above compatibility and the rank-\(m\) projective
local algebra (equivalently, every reduced branch meets the
cut in order one). Hence \(P(1)=\alpha\gamma/12=m\).
A weighted monomial basis of this quotient lifts to a
homogeneous free \(k[X_1]\)-basis of \(S_*/(H,J)\):
graded Nakayama proves generation and the Hilbert series
or regularity proves independence. Specializing \(X_1=1\)
then gives a length-\(m\) plane algebra containing the
separated fiber; because both have length \(m\), the two
are equal. The filtration of the latter by weighted
monomials is the specialization of the graded free basis:
the degree-\(k\) slice of \(S_*/(H,J)\) maps to the span
of the basis elements of weight at most \(k\), by multiplying
by appropriate powers of \(X_1\).
It follows that the greatest required weight is \(\deg P\).
We have proved
\[
 \boxed{\alpha\gamma=3ab=12m,\qquad
        \omega_\epsilon=\alpha+\gamma-7.} \tag{7}
\]

### Exact conductor and splitting symmetry at regular ends

At a regular end as in (7), the same monomials lift to
an \(R\)-basis of the separated algebra \(B\). Their
corresponding projective monomials of weights \(w_i\), obtained
by multiplication by \(t_\epsilon^{w_i}\), form an \(R\)-basis
of \(A\). To see this, modulo \(t_\epsilon\) the latter
monomials have basis initial forms in the associated graded
quotient \(S_*/(H,J,X_1)\): the filtration is finite there,
and a lift of a graded basis is a basis. Nakayama and
rank \(m\) then apply over \(R\). The weighted
basis of \(S_*/(H,J,X_1)\) has Hilbert series \(P\);
its palindromicity \(q^{\omega_\epsilon}P(q^{-1})=P(q)\)
gives
\[
 \operatorname{length}(B/A)=\sum_i w_i
       =\tfrac12m\omega_\epsilon.
\]
Since \(A\) is Gorenstein, dualizing its finite free lattices
gives
\(\operatorname{length}(B/\mathfrak c)=2\operatorname{length}(B/A)\)
as in the [actual conductor identity (9)](tropical_thickenings_and_endpoint_duality.md#actual-endpoint-lattices-and-the-full-conductor-boundary).
The included ideal \(t_\epsilon^{\omega_\epsilon}B\)
already has this colength, so is the full conductor. This
argument uses a Gorenstein **downstairs** algebra, not
Gorensteinness of arbitrary separated endpoint fibers.

When both ends are regular, (2) is an isomorphism of
\(\mathcal B\)-modules. We therefore obtain
\[
 \boxed{
 D=\alpha_0+\gamma_0+\alpha_\infty+\gamma_\infty-4(a+b),
 \qquad \mathcal B_p\simeq\mathcal B_p^\vee(D)\quad
 \text{for every mark }p.} \tag{8}
\]
All marked splitting multisets are symmetric about \(D/2\).
If \(D\) is odd, each multiplicity is even because the
integer-degree summands pair with different degrees.
A simple mark has \(\mathcal B_p=\mathcal O\) and hence
forces \(D=0\), so the entire embedded quotient is constant.
These conclusions use regular weighted initial pairs at
both ends (or the corresponding proven conductor equalities).

### A uniform numerical pure-power test for two irreducible extremes

Suppose \(F_a\) has irreducible lowest forms at both ends,
of weights \(\alpha_0,\alpha_\infty\). At each actual repeated
mark \(p\), if their two quotient curves meet transversely
there after expressing both in the same fixed \((u,v)\) frame,
then their different tangent directions are the endpoint
directions of the primitive normal row of \(F\).
The endpoint derivatives are nonzero, so no primitive-row
cancellation changes these two values. Generically the row
has normal order one at \(p\); its direction is nonconstant
and \(\delta_p\ge1\). From (7)–(8) and
\(\alpha_0+\alpha_\infty\le4a\), the latter since both
weights come from this one original homogeneous form, we have
\[
 \begin{split}
 D&=12m(\alpha_0^{-1}+\alpha_\infty^{-1})
     +\alpha_0+\alpha_\infty-4(a+b)\\
  &\le12m(\alpha_0^{-1}+\alpha_\infty^{-1})-4b .
 \end{split}
\]
If \(\alpha_0^{-1}+\alpha_\infty^{-1}\le1/12\)
then a transverse candidate which occurs leaves at least
\(4b-1\) units of multiplicity outside it: if repeated,
(3) gives \(m-n_p\ge m-1-D\ge4b-1\);
if simple, nonnegative \(D\le m-4b\) implies
\(m-1\ge4b-1\). If all possible candidates are transverse,
pure power is impossible. The more generally applicable
test for a repeated mark with normal row of order one is
\(D<(m-1)\delta_p\) at that mark, independent of the
reciprocal bound. This is a conditional restriction on the
actual equations, not a claim that the two endpoint curves of
an arbitrary equation necessarily meet transversely; the low-weight
cubic case lies outside the reciprocal bound.


The related [fixed endpoint curve contact tests and quartic–quintic reconstruction](weighted_endpoint_curve_contact.md) use this weighted initial computation without claiming a varying-curve genericity statement.
