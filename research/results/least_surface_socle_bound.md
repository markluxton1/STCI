---
id: STCI-R-0209
type: result
title: A socle bound with equality criterion at the least surface degree
scope: "#scope"
statement: "#statement"
proofs:
  - name: poles on every reduced component and equality in the length count
    at: "#proof"
    using: [STCI-R-0200, STCI-R-0202, STCI-R-0207]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---

# A socle bound with equality criterion at the least surface degree

How can we recognize two global equations without already having
an adjunction class on a thickening? Take the least degree of **one**
surface through the scheme. It gives a lower bound on the
degree of the largest line in the last nilpotents of the scheme.
Equality forces the second equation. A least surface can have several
components or repeated factors. The reason it matters that the degree
is least is that **every component must see a pole**.

## Scope

Over an algebraically closed field of characteristic zero let
\(Z\subset\mathbf P^3\) be any pure curve with cycle \(m[C]\),
\(m\ge2\), on \(C=[s^4:s^3t:st^3:t^4]\). Define
\[
 a=\min\{j:H^0(\mathcal I_Z(j))\ne0\},\qquad
 S=0:_{\mathcal O_Z}\mathcal I_C,\qquad
 s=\max\{j:H^0(C,S\otimes\mathcal O_{\mathbf P^1}(-j))\ne0\}.
\]
Purity makes the socle \(S\) a vector bundle on \(C\simeq\mathbf P^1\).
Thus \(s\) is its **largest** splitting degree on the parameter line.
We allow arbitrary socle rank and assume no local complete-intersection
or residue condition. An ambient twist by 1 adds four to line degrees.

## Statement

\[
             \boxed{\quad s\ \ge\ 14-4a-\frac{16m}{a}.\quad}      \tag{1}
\]
Equality holds precisely for a homogeneous complete intersection. In
that case \(b=4m/a\) is an integer at least \(a\), the socle is
\(\omega_C(4-a-b)\), and **any** degree-\(a\) equation through \(Z\)
can be completed to a defining pair.

If \(Z\) is locally Gorenstein, this is the genus bound
\[
                p_a(Z)\ \le\ 1+2m(a+4m/a-4),                     \tag{2}
\]
with the same equality criterion. Whether equality is attained on this
quartic is exactly the unrestricted question. Closed-immersion duality
gives \(S=\omega_C\otimes(\omega_Z|_C)^{-1}\). By duality and
[degree on the fundamental cycle](https://stacks.math.columbia.edu/tag/0BEL),
\(m\deg(\omega_Z|_C)=2p_a(Z)-2\). For arbitrary pure \(Z\) use (1).

## Proof

### Local multipliers along the quartic

Choose a least form \(F=\prod_j F_j^{r_j}\) with distinct irreducible
factors of degrees \(a_j\). Every \(X_j=V(F_j)\) contains \(C\), since
a factor that is a unit generically on \(C\) can be removed by purity.
On \(X=V(F)\) set
\[
 I=\mathcal I_{Z/X},\qquad K=\mathcal I_{C/X},\qquad J=I:K,\qquad
 U=\omega_C(4-a).
\]
Then \(S=J/I\). As in [R-0207](socle_and_branch_variation.md#the-leading-multipliers),
\(I,J\) are maximal Cohen–Macaulay and duality gives
\[
                 0\to J^\vee\to I^\vee\to S^\vee\otimes U\to0.   \tag{3}
\]
These assertions use that \(X\) is Gorenstein and \(Z\) pure. Ideals
containing a nonzerodivisor have duals given by fractional multipliers
in the total quotient ring, including on a nonreduced hypersurface.

At the generic point of \(C\) write \(R=\mathcal O_{X,\eta}\),
with maximal ideal \(\mathfrak m\), and use the same letters for
stalks. The module \(I^\vee/R\) is the
[local dual](https://stacks.math.columbia.edu/tag/0A81) of \(R/I\).
The kernel of its restriction to the socle is precisely its product
by \(\mathfrak m\), by duality between annihilator and quotient.
Hence
\[
                          J^\vee=R+\mathfrak m I^\vee .           \tag{4}
\]

On the normalization of each \(X_j\) take every branch \(\Gamma_i\)
over \(C\), writing \(i\in j\) for this incidence and \(f_i\) for
the degree over \(C\). For a multiplier \(h\) use its image \(h_j\)
in the fraction field of the reduced component. Define
\[
 t_i=\max_{h\in I^\vee}\{-v_i(h_j)\}\ \ge0,\qquad
 D_j=\sum_{i\in j}t_i\Gamma_i,\qquad u_j=\sum_{i\in j} f_i t_i .
\]
The maximum is finite by finite generation, and \(1\in I^\vee\).
Use infinite valuation for zero. On branches with \(t_i>0\), (4)
shows that the leading coefficient of pole order \(t_i\) depends
only on the image in (3).

### A component with no pole gives a smaller equation

Suppose \(u_j=0\). Every \(h_j\) lies in the normalization of
\(R_j=\mathcal O_{X_j,\eta}\). A nonzero homogeneous directional
derivative \(P_j\) of \(F_j\) of degree \(a_j-1\) can be chosen in
the conductor of \(R_j\).

Here is the trace argument for the
[monogenic different](https://stacks.math.columbia.edu/tag/0BWI). Choose a center off \(X_j\), use it
as the last coordinate point, and work on an affine chart meeting
the generic point of \(C\). Up to a scalar the affine ring has form
\(B[v]/(f)\) with \(B\) a polynomial ring in two variables and \(f\)
monic separable over its fraction field. For \(A=B[v]/(f)\) its trace dual is
\(\frac{1}{f'(v)}A\). Indeed the trace after division
by \(f'\) extracts the top coefficient of the reduced polynomial
by Lagrange interpolation, giving a perfect pairing on the monomial
basis. Integral elements pair integrally by ordinary trace since
\(B\) is integrally closed. Localize to get the conductor assertion
for the derivative in this direction.

Thus \(P_j h_j\in R_j\) for all \(h\). Multiplication by \(F/F_j\)
identifies \(R_j\) with \((F/F_j)R\), also when \(r_j>1\).
The same map after passing to total fractions shows that
\[
                    (F/F_j)P_j\, I^\vee\ \subset R .
\]
By biduality \((F/F_j)P_j\in I\). Purity extends this generic
containment to \(Z\), giving a nonzero degree-\((a-1)\) equation.
This contradiction proves \(u_j>0\) on **every** component.

### One choice attaining all positive poles

Put \(d=14-4a-s\). The least splitting degree of \(S^\vee\otimes U\)
is \(d\). Thus maps from \(\mathcal O_{\mathbf P^1}(d)\) generate
this bundle. Choose one such map whose generic local lifts \(h\)
in (3) attain all the \(t_i>0\) simultaneously. Each failure is a
proper linear condition over the ground field since the leading
coefficient factors through (3), and there are finitely many branches.

On a resolution of each normalized component use the numerical
pullback \(D_j^\#\), smooth strict branches \(\gamma_i\), and
hyperplane pullback \(H_j\). For a common denominator \(r\), the
leading restrictions of the local lifts give nonzero maps
\[
       p_i^*\mathcal O_{\mathbf P^1}(rd)
            \longrightarrow\mathcal O(rD_j^\#)|_{\gamma_i}
                  \qquad(t_i>0),                               \tag{5}
\]
where \(p_i:\gamma_i\to C\). Indeed \(h_j\) has no poles away
from the indicated curves locally. Pull back the effective divisor
\(\operatorname{div}(h_j)+D_j\) numerically. The restrictions of
\(h_j^r\) glue with the indicated transitions by (4), exactly as
in [the leading-multiplier argument](socle_and_branch_variation.md#the-leading-multipliers).
This requires no global lift in (3).

Since \(H_j\cdot D_j^\#=4u_j\), summing the degree inequalities
of (5) with weights \(t_i\) and using Hodge index gives
\[
          d u_j\ \le\ (D_j^\#)^2\ \le\ 16u_j^2/a_j .
                                                                    \tag{6}
\]
In particular \(u_j\ge a_jd/16\).

### The length available for all these poles

Choose a generic lift and add a ground-field scalar so its valuations
are zero at all branches with \(t_i=0\). This changes no positive pole.
The resulting \(h\) is a unit of the total quotient ring since it
is nonzero on every reduced component. Write
\(\lambda(h)=\operatorname{length}_R R/(R:h)\). Then
\[
 m\ \ge\lambda(h)
      =\sum_j r_j u_j+\lambda(1/h)
      \ \ge\sum_j r_j u_j\ \ge\ ad/16 .                         \tag{7}
\]
The first inequality uses \(I\subset R:h\). For the identity,
write \(h=v/w\) with \(v,w\) nonzerodivisors. Then
\(\lambda(h)=\operatorname{length}(R/wR)-\operatorname{length}(R/(v,w))\),
and interchange \(v,w\) for the reciprocal. The length modulo a
parameter is the sum of its branch valuations weighted by \(r_j f_i\).
Filter the hypersurface ring by the successive factors of \(F\),
with repetitions. The successive quotients are \(R_j\), where the
parameter is still a nonzerodivisor. On each \(R_j\) passage to
normalization preserves this length since the kernel and cokernel
of multiplication on the finite-length difference have equal length.
This proves (7) and hence (1).

### Separating the sources of strictness

Let \(\Theta_j=16u_j^2/a_j-(D_j^\#)^2\) be the Hodge discrepancy
and \(\Xi_j=(D_j^\#)^2-du_j\) the weighted degree of the zeros
in (5), divided by \(r\). Rearrangement gives
\[
 \frac{a}{16}\left(s-14+4a+\frac{16m}{a}\right)
   = m-\lambda(h)+\lambda(1/h)
          +\sum_j\frac{r_j a_j}{16u_j}(\Theta_j+\Xi_j).           \tag{8}
\]
Every term is nonnegative. The first two record loss of length in a
single multiplier and failure of the reciprocal to be regular in the
actual local ring. The third compares divisors on the normalization
and records the zeros left in their leading coefficients. In the
[branch matrix](branch_leading_coefficients.md#scope) of \(X_j\),
\(\Theta_j=t^{\mathsf T}L_jt\) using the orders on that component.
For any auxiliary pencil there, [R-0202](branch_pencil_variation.md#statement)
bounds its excess vector by \(L_j\) applied to the pencil orders.
This gives a way of detecting strictness by equations on individual
components, even when the least surface itself is nonreduced.

Also \(m-\lambda(h)\ge\operatorname{rank}S-1\). This is the
length after quotienting \(I^\vee/R\) by the cyclic submodule
generated by \(h\) modulo \(R\), whose image in the top is at most
a line by (4). In particular high socle rank carries its own loss.

### What equality recovers

All inequalities in (6) and (7) are equalities. Thus
\(1/h\in R,\ I=R:h=(1/h)\) at \(\eta\). Its generator is a nonunit
parameter, so **all** \(t_i>0\). In particular the socle has rank
one. The map chosen from \(\mathcal O_{\mathbf P^1}(d)\) is then
an isomorphism, and every map (5) is an isomorphism too.

For each point of \(C\), lift a local frame by (3). On the reduced
components the residual divisors miss every inverse branch, by the
[exceptional-fiber argument](socle_and_branch_variation.md#equality).
At any isolated inverse points over that point the multiplier is
regular on the respective normalizations. Add one local scalar
avoiding zeros at all these points. This preserves (3) and all
leading values. Over a branch the same exceptional-fiber argument
still applies, since the new restrictions in (5) remain nowhere zero.
After shrinking, the image of every residual misses
the point. Multiplication \(I\to\mathcal O_X\) is an isomorphism
in codimension one there. At \(\eta\), \(I^\vee=hR\) and (4) now gives \(J^\vee=h\mathfrak m\),
so every lift of a frame is \(h\) times a unit. Away from
\(C\) a regular nonunit would still be a nonunit on some reduced
normalization above it. The multiplier is generically nonzero on
every component, hence injective, and depth two removes any finite
cokernel. Thus \(Z\) is Cartier on \(X\).

Equality in Hodge index gives \(D_j^\#\equiv(4m/a)H_j\), since
\(u_j=a_jm/a\). These are the pullbacks of the Cartier cut on each
reduced component. Every integral curve of \(X\) is in such a
component, so \(\mathcal O_X(aZ)(-4m)\) is numerically trivial.
By [the theorem of the base, Proposition 4.3](https://chngr.github.io/assets/theorem-of-the-base.pdf)
and [Cotner–Zavyalov, Theorem 1.1.8](https://www.cambridge.org/core/journals/compositio-mathematica/article/lefschetz-theorems-in-flat-cohomology-and-applications/8556201EDB51D7F2F76F5950A800CD64)
it is trivial, including on a nonreduced hypersurface. Moreover
\(\operatorname{Pic}(X)/\mathbf Z[\mathcal O_X(1)]\) is torsion-free
by [Česnavičius–Scholze, Corollary 7.2.3](https://arxiv.org/pdf/1912.10932#page=89).
Thus \(\mathcal O_X(Z)=\mathcal O_X(b)\) for an integer \(b=4m/a\).
The hypersurface sequence supplies the second homogeneous equation.
Minimality gives \(b\ge a\). Conversely a complete intersection has
the stated socle by adjunction and its smaller degree is least by
the Koszul resolution. This finishes the proof.

## A gap in the possible least degrees

Fix \(5\le A\le B\) with \(AB=4m\). For any \(Z\) as above with
\(s\le14-4(A+B)\), (1) gives
\[
                       (a-A)(a-B)\ge0 .
\]
At either endpoint (1) forces a complete intersection, whose least
degree is the smaller one. Thus exactly three alternatives remain. They are
\(a<A\), a complete intersection of type \((A,B)\), or \(a>B\).
In particular there is an exact recognition test
\[
 Z\text{ is that CI}\quad\Longleftrightarrow\quad
 H^0(\mathcal I_Z(A-1))=0,\qquad H^0(\mathcal I_Z(B))\ne0.
\]
Only the middle alternative gives the pair. The same trichotomy holds
for locally Gorenstein \(Z\) with at least the proposed CI genus,
by (2). The [predecessor comparison](../arguments/equations/predecessor_residue_comparison.md)
explains how the two tests change when the last quotient or a global
residue is already given.

## Complementary truncations: a linked comparison

**Status:** derived comparison using (8) and ordinary CI linkage, not a
new independently reviewed result or a proof of strictness.

The rank observation after (8) gives the explicit refinement, with
\(h=\operatorname{rank}S\),
\[
 s\ge 14-4a-\frac{16(m-h+1)}a .
\]
To use this when the proposed CI itself has rank-one socle, apply it
to complementary pure parts of the same putative CI.

Let \(X\) be a hypothetical CI of type \((a,b)\) with \(a\le b\),
supported solely on \(C\), \(4m=ab\). Set \(A=\mathcal O_X\),
\(J=\mathcal I_{C/X}\), \(T=\omega_C(4-a-b)\).
For any nonempty proper pure \(D\subset X\) of generic length \(d\)
let \(P=\mathcal I_{D/X}\), \(Y=X:D\), \(c\) the least equation
degree of \(Y\), and assume \(m-d\ge2\). Put
\[
 E=(P/JP)_{\rm tf},\qquad h=\operatorname{rank}E,\qquad
 l=\min\operatorname{split}E.
\]
All splitting degrees are on the parameter line. Gorenstein linkage,
or dualizing \(0\to P\to A\to\mathcal O_D\to0\) into \(A\),
gives \(\mathcal O_Y=\mathcal Hom_A(P,A)\). The sheaf Ext term
vanishes because \(\mathcal O_D\) is maximal CM on \(X\).
Tensor-Hom adjunction identifies the socle of \(Y\) with
\(\mathcal Hom_C(E,T)\); hence its largest line degree is
\(14-4(a+b)-l\). Substitution in the rank-refined bound gives
\[
 \boxed{d+h-1\le\frac{(a-c)(b-c)}4-\frac{cl}{16}.}
\]
This compares actual embedded complementary ideals, not merely the
Hilbert function of a transverse algebra.

For the power filtration, let \(P_j\) be the saturation of \(J^j\)
inside \(A\) by generic equality, so the quotient \(D_j\) is pure;
put \(P_0=A\), \(d_j=\operatorname{length}_{\eta}(A/P_j)\),
\(h_j=d_{j+1}-d_j\), \(Y_j=X:D_j\), and \(c_j\) its least degree.
Every quotient \(P_j/P_{j+1}\) is killed by \(J\) and is torsion-free
on \(C\). Since \(JP_j\subset P_{j+1}\) with equality generically,
it is precisely the torsion-free part of \(P_j/JP_j\).
The map from \(\operatorname{Sym}^j(\mathcal I_C/\mathcal I_C^2)\)
to that quotient is generically surjective. By the
[balanced conormal](quartic_conormal_characteristic_jump.md), each
least line degree \(l_j\) is at least \(-7j\).
For every \(1\le j\) for which \(Y_j\) has length at least two,
\[
 d_{j+1}-1\le
 \frac{(a-c_j)(b-c_j)}4-\frac{c_jl_j}{16}
 \le\frac{(a-c_j)(b-c_j)}4+\frac{7jc_j}{16}.
\]

There is an automatic interval with **no degree drop**. Standard
linkage identifies \(\mathcal I_{Y_j/X}=\omega_{D_j}(4-a-b)\).
The vanishing needed to prevent degree-\((a-1)\) equations is,
by Serre duality, \(H^1(\mathcal O_{D_j}(b-3))=0\).
Its power filtration has layers with minimum line degrees at least
\(-7i+4(b-3)\), \(0\le i<j\), so this holds whenever
\(7(j-1)\le4b-11\). Thus \(c_j=a\) on that interval and
\[
 \boxed{d_{j+1}-1\le-\frac{al_j}{16}\le\frac{7aj}{16}.}
\]
To force strictness for the original candidate it would suffice,
for any such \(j\), to prove that the actual multiplication forces
\(l_j>-16(d_{j+1}-1)/a\), or to violate the more general inequality
using the actual \(c_j\).

There is strictness on the **complementary** curves before the
first coordinate loss: whenever \(s^2t^2\) lifts to \(D_j\), it is
not ambient, so \(H^1(\mathcal I_{D_j}(1))\ne0\).
CI linkage dualizes the Rao module, whence \(Y_j\) is not ACM
and in particular cannot be a CI. The unrefined bound on \(Y_j\)
is therefore strict:
\[
 d_j<\frac{(a-c_j)(b-c_j)}4-\frac{c_jl_j}{16}.
\]
This gives genuine positive loss for that residual, even if its
socle rank is one. It does not show positive loss for \(X\) itself:
the equation degrees and multiplicities in the two bounds differ.

The existing [first-coordinate-loss calculation](../arguments/torus/first_loss_complementary_pairing.md#the-leading-section-and-its-five-quartic-multiples)
gives a nonzero map from the layer at the jump to
\(\omega_C(-1)=\mathcal O_{\mathbf P^1}(-6)\). This implies
\(l_j\le-6\) at that layer, an upper rather than a lower bound.
The five ambient multiples are additional realization information,
but the existence of that functional alone cannot supply the required
opposite inequality. The balanced conormal estimate need not violate
the bound either. The remaining question is to constrain the **least**
line degree using the joint embedded multiplication, rather than add
another socle or residue encoding.

This uses ordinary algebraic linkage of locally CM curves in an
arithmetically Gorenstein scheme (Migliore--Nagel,
[A tour of liaison theory](https://academicweb.nd.edu/~jmiglior/MN6final.pdf),
and the socle result above); no claim of literature novelty is made.

## Limitations

### Relation to the speciality lemma

[Roggero–Valabrega, Theorem 4 and §2](https://doi.org/10.1023/B:COMP.0000005076.71029.a9)
bound the largest twist at which the dualizing sheaf has a global
section generating it almost everywhere. Their codimension-two
theorem includes nonreduced locally Cohen–Macaulay schemes generically
local complete intersections, and allows **any** lower bound on
the least equation degree. For a subcanonical curve the speciality
bound at the least degree gives (2) with the same equality case.
Here (1) uses the full socle on the reduced curve, with no hypothesis
that a corresponding section lifts to the dualizing sheaf. The proof
uses the **actual least degree** to activate every component. Substituting
a lower bound for \(a\) in (1) is not justified in general by this
argument.

For the genus comparison, [Liu, Lemma 4.1](https://arxiv.org/pdf/2407.20161#page=15)
gives (2) with a nonnegative periodic correction for arbitrary
one-dimensional subschemes on an integral degree-\(a\) surface, or
more generally when the relative ideal satisfies the stated tilt
semistability hypothesis. Here the least surface can be reducible
or nonreduced. The pole count controls the largest socle summand and
identifies the equation pair at equality. These comparisons do not
assert priority in the literature.

## Review

Independent reconstruction covered the top of the dual for arbitrary
socle rank, the componentwise different including repeated factors,
simultaneous attainment of the positive poles, both length identities,
the passage from the leading restrictions to Cartier generation, and
the Picard inputs on the full hypersurface. The genus conversion uses
local Gorensteinness. The degree test for an extension uses the
actual embedded quotient, as detailed in the linked comparison.

The equality criterion is an exact recognition theorem on a supplied pure embedded curve, not a proof that a curve attaining equality exists. Compare the separate [one-generator criterion](one_equation_realization.md) and the [unrestricted existential replacement criterion](unrestricted_pencil_test.md). Their domains are different; compare the [three embedded inputs](../arguments/equations/predecessor_residue_comparison.md#which-embedded-input-is-given).
