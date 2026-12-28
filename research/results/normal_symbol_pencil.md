---
id: STCI-R-0203
type: result
title: What the next normal coefficient adds to a pencil through the quartic
scope: "#scope"
statement: "#statement"
proofs:
  - name: lifting the divided symbol and counting its poles
    at: "#proof"
    using: [STCI-R-0202]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---

# What the next normal coefficient adds to a pencil through the quartic

The first normal form of a surface can vanish identically over some
points of the curve. Divide out this common factor **on the curve**,
lift the remaining form to one homogeneous equation, and compare it
with ordinary products of cubics. At each direction the new equation
measures how much of the common factor survives in the next coefficient.
This works also for a surface singular along the whole curve.

## Scope

Over an algebraically closed field of characteristic zero, take the fixed
quartic \(C=[s^4:s^3t:st^3:t^4]\) and an integral surface \(X=V(F)\)
of degree \(a\) through it, other than the containing quadric. Use the
[pencil notation](branch_pencil_variation.md#scope). Write \(p\) for
the order of \(F\) along \(C\), \(e_i\) for the orders of the curve
ideal on the normalized branches, \(f_i\) for their degrees over \(C\),
and \(\rho_i\) for their direction degrees on the first blowup. Thus
\(p=\sum e_i f_i\) and \(a\ge3p\) by
[restriction to the quadric](../arguments/equations/branch_jet_comparison.md#the-valuation-quotient-and-its-extension-problem).

On the first exceptional surface \(C\times\mathbf P^1\), the initial
form \(F_p\) of bidegree \((4a-7p,p)\) factors as \(gR\). The common
coefficient divisor \(B=(g)\) on \(C\) has degree \(\beta\), and
\(R\) has no fiber component. Call each reduced irreducible component
of \(R=0\) a horizontal root. With \(w\) a local exceptional equation,
the strict surface has local equation
\[
                         gR+wU=0 .
\]
For \(x\in\gamma_i\) over \(B\), use the map from the smooth branch
curve to its root to read both orders in
\[
 \ell_i=\sum_{x\mapsto B}
       \min\{\operatorname{ord}_x g,\operatorname{ord}_x(U|_{\gamma_i})\},
 \qquad \lambda_i=\beta f_i-\ell_i .
\]
Use infinite order for zero. The proof shows that the resulting
divisors are intrinsic. Neither simple roots nor normality of the
first strict surface is required.

## Statement

Put \(s=p+1\) and \(d=\max(3s,a-\lfloor\beta/4\rfloor)\). Take the
system of \(s\)-fold products of cubics through \(C\), multiplied by
all forms of degree \(d-3s\). Enlarge it by a single degree-\(d\) lift
\(A\) of the order-\(p\) symbol \(rR\), with
\(r\in H^0(C,\mathcal O_C(d-a)(B))\) nonzero at every point of \(B\).
Such lifts exist. Two general members of the enlarged system have
orders \(s e_i\). Relative to a general pair from the original system,
their ratio on \(\gamma_i\) gains exactly \(\lambda_i\) in degree.
Their [excess over residual degree](branch_pencil_variation.md#statement)
therefore satisfies
\[
 \frac{E_i}{p+1}
   =\rho_i-(7-16p/a)f_i+\frac{\lambda_i}{p+1}
   \ \le\ (Le)_i .                                               \tag{1}
\]
If the strict surface is smooth at every meeting of a horizontal
root with a vertical fiber over \(B\), then \(\ell_i=0\) and equality
holds simultaneously in (1).

In particular every possible vector \(z\) of mate orders must satisfy
\[
 \sum_i z_i\ell_i\ \ge\
 \big[\beta-(p+1)(7-16p/a)\big]\sum_i z_i f_i
       +(p+1)\sum_i z_i\rho_i .                                 \tag{2}
\]
If the orders are proportional to \(e\), **or** all branches lie over
one horizontal root, existence requires
\[
 \sum e_i\ell_i\ \ge\ (p+1)\kappa-\beta
    \ \ge\ 5p(2p-1)/3>0,\qquad \kappa=4a-14p+16p^2/a.            \tag{3}
\]
Thus in these circumstances a vertical fiber alone is insufficient.
Some attachment to a root must be singular on the strict surface.

## Proof

The degree of the line of \(r\) is \(4(d-a)+\beta\ge0\), so choose a
nonzero \(r\) avoiding the finite support of \(B\). Write \(I\) for the
ambient ideal sheaf of the curve. On the smooth containing quadric
\(Q\), the curve has type \((1,3)\) up to interchange. The local
regular sequence for \(C\) beginning with the quadric gives
\[
 0\to I^{j-1}(d-2)\to I^j(d)\to
       \mathcal O_Q(d-j,d-3j)\to0.
\]
Induction gives \(H^1(I^j(d))=0\) for \(d\ge3j-1\), by the cohomology
of the two rulings. Apply this with \(j=s\) to lift the symbol in
\(I^p/I^{p+1}\).

On the first graph, after division by \(w^p\), the lift is
\(rR+wA'\) in local frames. At the generic point of a branch \(g\)
is a unit. The equation of the graph shows that \(A\) has order
at least \(s e_i\). The ordinary products supply equality for a
general choice by [cubic generation](connected_normal_directions.md#proof).
After division by \(w^s\) those products generate a line on \(\gamma_i\)
of degree \(d h_i+s(\rho_i-7f_i)\), with \(h_i=4f_i\). The new
coefficient in the same line is the rational section
\[
                         A'-rU/g .
\]
Its polar divisor has degree exactly \(\lambda_i\). Indeed at the
points over \(B\), \(r\) is a unit, and \(A'\) is regular. Changing
the lift adds a regular section. Changes of frames preserve the pole
orders, which also shows that the minima defining \(\ell_i\) are
intrinsic. After twisting the line by that pole divisor, the old
sections generate off the poles and the new one generates at the
poles. A general pair generates on all the finitely many branch curves
at once. This proves the gain. Substituting
\(\Delta_R=ad-4sp\) gives (1) by R-0202.

At \(g=R=w=0\) the differential of the strict equation is \(U\,dw\).
When \(U\) is a unit at all these meetings, the enlarged base ideal
after division by \(w^p\) is locally
\[
                (w,rR+wA')=(R)
\]
there, since \(w=-gR/U\). Off the roots over \(B\) it is the unit
ideal on the vertical fibers, and where \(g\) is invertible it is
\((w)\). Away from the exceptional surface the products already
generate. Thus the whole system after removal of its fixed divisor
defines a morphism on the strict surface. On the vertical fibers only
the coordinate of \(A\) survives, so the morphism contracts them.
On a common resolution all exceptional curves over the normalization
have moving degree zero. The fixed divisor has branch orders \(s e_i\)
and is orthogonal to every exceptional curve. Hence it is the
numerical pullback \(\sum s e_i M_i\). A general pencil loses no
further degree on the branches. This proves the equality assertion.

Apply the weighted inequality of R-0202 to obtain (2). On a single
root, \(\rho_i/f_i\) and \(\ell_i/f_i\) are constant, since both
divisors pull back from the normalization of the same reduced curve.
Thus the weighted comparison in that case also holds with \(z=e\).
The [first exceptional divisor](../arguments/carriers/numerical_surface_pullback.md#root-slopes-recover-the-branch-matrix)
gives \(\sum e_i\rho_i=4a-7p-\beta\). This gives (3), using
\(\beta\le4a-7p\). Indeed \((p+1)\kappa-(4a-7p)\) is increasing
for \(a\ge3p\), and at \(a=3p\) it equals \(5p(2p-1)/3\).

## Limitations

The general inequality is (2). Multiple root curves can give different
signs in (1), and the actual weights can differ from \(e\). Even with
one root, large \(\ell_i\) can simply reflect a common factor in
successive normal forms. Further coefficients then matter.

## Review

Independent reconstruction covered the lift, the divisor counting
the new poles on possibly repeated roots, the moving system on the
strict surface in the smooth-attachment case, and the weighted and
one-root deductions. The general comparison allows other branches
to carry different orders.
