---
id: STCI-R-0201
type: result
title: A shared singular point is necessary on the rational quartic
scope: "#scope"
statement: "#statement"
proofs:
  - name: the full polar cut and its finite correction
    at: "#proof"
    using: [STCI-R-0001, STCI-R-0133]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---

# A shared singular point is necessary on the rational quartic

## Scope

Over an algebraically closed field of characteristic zero, let homogeneous
forms \(F,G\) of positive degrees \(a\le b\) in \(\mathbf P^3\) have exactly the
fixed quartic \(C=[s^4:s^3t:st^3:t^4]\) as their reduced common zero set.

## Statement

There is a point of \(C\) where **both** surfaces are singular. Equivalently,
their intersection cannot be primitive everywhere, even if the smooth
containing surface may vary from point to point. Indeed a smooth local
equation in the ideal \((F,G)\) requires a nonzero linear term of at
least one generator.

This is Theorem 1 of the
[December contact investigation](https://github.com/markluxton1/STCI/blob/13f7ceb8b962563b3742e2341a15ae3d15c9865c/research/investigations/contact-and-singular-carriers/polars/01-polars.md).
It goes beyond the [obstruction to one global smooth surface](smooth_surface_model_obstruction.md).
[Ellia, Corollary 16](https://arxiv.org/pdf/1409.3801#page=8)
restricts primitive structures to a finite list. The proof here uses
the polar argument independently of that list.

## Proof

### The required length

Suppose the singularities do not meet. By the
[degree floor](quartic_carrier_exclusion.md) both degrees are at least
five. Write \(m=ab/4\) for the generic length. Locally on a smooth
generator the other cuts the divisor \(mC\), so the ideal has local
form \((u,v^m)\). Write \(-\ell\) for the degree of the nilradical
modulo its square. Its successive powers have quotients of degree
\(-i\ell\), \(0\le i<m\). Summing Euler characteristics and using
complete-intersection adjunction gives
\[
                  (m-1)\ell=4(a+b)-14 .
\]
The kernel of the map from the ambient conormal bundle of degree
\(-14\) onto that line has degree \(\ell-14\). The first normal
terms of the generators are sections of its twists, of degrees
\(4a-14+\ell\) and \(4b-14+\ell\), with no common zero. Both degrees
are positive, so both sections are nonzero. Both surfaces are integral.
Indeed every positive-degree factor meets the other form in a curve
supported on \(C\), and two factors would kill the first normal term.

Let \(\Sigma_F\) be the scheme cut out by the four partial derivatives
of \(F\). At a zero of its first normal term use \(u=G\), a second
normal parameter \(v\) and a curve parameter \(t\). Up to a unit,
\(F=uA+v^m\). Euler's identity lets us include \(F\) in its Jacobian
ideal. Modulo \(u\) this ideal is \((A(0,v,t),v^{m-1})\), of length
\((m-1)\operatorname{ord}_t A(0,0,t)\) by the filtration by \(v\).
These are all the contacts. Thus
\[
 W=\operatorname{length}(\Sigma_F\cap V(G))
      =(m-1)(4a-14+\ell)=b(a^2-7a/2+4).                          \tag{1}
\]

### How much a polar cut can supply

Put \(d=a-1\). Take the three derivatives tangent to the vector space
of a general plane. Off \(\Sigma_F\) their common zero set is a
general fiber of the projective gradient map, hence finite or empty.
Two general combinations cut a proper CI \(P\). Denote the third
by \(h\), and the pure curve part of its zero scheme on \(P\) by
\(T\). Put \(L=d^2-\deg T\). Then
\[
 d+2g\le L\le d^2,\qquad W\le b(d^2-L)+z,\qquad z\le L^2/d,       \tag{2}
\]
where \(g\) is the geometric genus of the general plane section of
\(F\) and \(z\) is the length of the finite-support subsheaf of
\(\mathcal O_{V_P(h)}\).

Indeed \(T\) is supported on \(\Sigma_F\), which the plane cuts
properly. The three derivatives restrict to the plane section's own
Jacobian equations, and the full Jacobian cut is a closed subscheme
of the three-polar cut. Thus the degree of \(T\) is bounded by the
Tjurina length of the integral
plane section, at most twice its total delta invariant by the
[plane curve Milnor formula](https://arxiv.org/pdf/1505.07075#page=1).
This gives the first inequality. Cutting by \(G\) contributes
\(b\deg T\) on the pure part and at most \(z\) on the finite part.

For the last bound let \(R\subset P\) have ideal \(0:h\) on \(P\).
Multiplication embeds \(\mathcal O_R(-d)\) in \(\mathcal O_P\), so
\(R\) is pure. Double annihilation at the generic Artin Gorenstein
rings and purity identify the ideal of \(T\) on \(P\) with
\(\mathcal Hom_P(\mathcal O_R,\mathcal O_P)=\omega_R(4-2d)\).
Indeed the quotient by the double annihilator embeds locally in a
sum of copies of \(\mathcal O_P\). Thus \(R\) has degree \(L\)
and the quotient of this ideal by \(\mathcal O_R(-d)\) has length
\(z=(4-d)L+2p_a(R)-2\).

Use the Hilbert vector \(h_i\) of an Artin reduction of the saturated
general plane section of \(R\). The first difference of the Hilbert
function of \(R\) dominates the plane-section Hilbert function by
saturation. Summing through a large degree gives
\(z\le\sum_i (2i+2-d)h_i\).
The reduction in two variables contains a regular pair of degree
\(d\), since a general line misses \(P\). As in the
[diagram proof](https://github.com/markluxton1/STCI/blob/13f7ceb8b962563b3742e2341a15ae3d15c9865c/research/investigations/contact-and-singular-carriers/polars/01-polars.md#a-bound-for-three-forms),
one can take the leftmost \(h_i\) cells on each diagonal of a
\(d\)-square to get a downward closed diagram. The binary CI Hilbert
vector bounds each diagonal by its available length. Here \(h_i\)
becomes nonincreasing at its first deficiency and \(h_{i+1}<h_i\)
for \(i\ge d-1\) while \(h_i>0\). This follows since multiplication by
the two variables grows any nonzero binary subspace by at least one
dimension, with equality only for the full multiples of one form.
The latter possibility for a proper subspace would give a common
factor in the base point free range. If the ideal is zero in degree
\(d-1\), the two independent degree-\(d\) forms give the first drop.

For row and column lengths \(r_x,c_y\) the bound is now
\(\sum r_x^2+\sum c_y^2-dL\le L^2/d\). The inequality follows by
summing the squares of
\(\mathbf1_{\rm diagram}(x,y)-r_x/d-c_y/d+L/d^2\). This proves (2),
including the contribution from isolated or embedded polar points.

### Incompatibility

On the normalization \(C^2=16/a\) by the actual mate. The integral
square of the strict transform on a minimal resolution is at most
\(\lfloor16/a\rfloor\). Keeping this rounding in
[normalized adjunction](normalized_sectional_genus_adjunction.md)
gives \(8g\ge2a+8-a\lfloor16/a\rfloor\). Use its rounded-up lower
bound \(g_0\) for \(g\), and put \(L_0=d+2g_0\).
The concave function \(E(L)=W-b(d^2-L)-L^2/d\) must be nonpositive somewhere
in \([L_0,d^2]\).

The remaining arithmetic is a divisor check with three possible
right hand sides. Indeed
\[
 \ell=(16a+16b-56)/(ab-4),\qquad
 (\ell a-16)(\ell b-16)=4((\ell-7)^2+15).
\]
The first expression decreases in each variable for \(a,b\ge5\)
and is positive and less than five. The adjunction equation excludes
\(4\mid\ell\). Both factors are positive since
\(b(\ell a-16)=16a-56+4\ell\), and similarly after exchange.
Taking divisors for \(\ell=1,2,3\), imposing \(4\mid ab\), and checking
both endpoints gives the
[exact arithmetic table](https://github.com/markluxton1/STCI/blob/13f7ceb8b962563b3742e2341a15ae3d15c9865c/research/investigations/contact-and-singular-carriers/polars/01-polars.md#the-quartic-contradiction).
Only \((a,b,L_0)=(13,16,18)\) survives those checks. There
\(E(19)=119/12>0\) and \(E(d^2)>0\), so concavity excludes the
whole interval from 19 onwards. This leaves \(L=18\), requiring
\(z\ge24\). But the diagram then gives \(z\le0\).
Indeed if its longest row or column has length \(w\le6\), the sum of
squares is at most \(2wL\le216\). Otherwise remove a longest row
after transposing if needed. The remaining \(t=18-w\) cells have sum
of squares at most \(t^2+t\), since distinct cells share at most one
row or column. Restoring the row adds \(w^2+w+2t\), giving at most
210 by convexity for \(7\le w\le12\). Subtract \(dL=216\).
This contradicts (1)–(2).

## Review

The pinned proof and its condensed argument here were independently
reconstructed, including
the polar curve and finite correction, the diagram estimate, the local
Jacobian length, the adjunction input and the arithmetic exception.
The following standard-library replay was inspected and run. Its rows
agreed exactly with the pinned table. The endpoint refinement was
also checked directly.

~~~sh
git show 13f7ceb8b962563b3742e2341a15ae3d15c9865c:research/investigations/contact-and-singular-carriers/polars/polar.py | python3 -
~~~

## Limitations

If one equation is generically smooth along \(C\), the shared singular
locus is finite and nonempty. The provisional [local correction argument](https://github.com/markluxton1/STCI/blob/13f7ceb8b962563b3742e2341a15ae3d15c9865c/research/investigations/contact-and-singular-carriers/polars/shared-polar-correction.md)
addresses how (1) changes there. If both vanish to order at least two along \(C\),
\(\Sigma_F\cap V(G)\) contains \(C\). The argument excludes neither
possibility. It uses no computer-assisted quintic exclusion.
