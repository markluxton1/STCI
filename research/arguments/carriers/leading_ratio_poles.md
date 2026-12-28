# Finding a pencil by canceling normal terms

The [variation criterion](../../results/branch_pencil_variation.md)
allows any auxiliary pair. A practical way to make one is to start
with ordinary products through the fixed quartic and add **one equation
whose order on the surface is higher than its ambient order**. The new
information is the divisor of poles of a leading coefficient. Here is
how to compute it and why it tests a change to the high terms of the
surface. Use the characteristic-zero notation of that result.

## How to measure the improvement

Fix \(s>0\). Start with the products of \(s\) cubics through \(C\)
and all degree-\((d-3s)\) multipliers, \(d\ge3s\). An added form \(A\)
of degree \(d\) must have order at least \(s e_i\) on **every** branch.
On a smooth model principalizing the curve ideal, let \(w\) be its local
generator. The product system divided by \(w^s\) generates a line on
each smooth branch curve \(\gamma_i\). Let \(\alpha_i\) be the
restriction of \(A/w^s\) at the generic point, possibly zero, in the
same line. Adding \(A\) increases the degree of the ratio of a general
pair by
\[
                    g_i=\deg(\alpha_i)_\infty .
\]
Indeed the sections generate exactly the original line twisted by
this pole divisor. The old sections suffice away from the poles and
the new section generates at them. Use zero gain for the zero section.

One can measure this using just the residue fields. Take two general
linear combinations \(P,Q\) of the baseline products whose divided sections
have no common zeros on any branch. Then
\[
 (\alpha_i)_\infty=
 \gcd\left((\operatorname{res}_{\Gamma_i}(A/P))_\infty,\,
           (\operatorname{res}_{\Gamma_i}(A/Q))_\infty\right).   \tag{1}
\]
At every point at least one denominator is a unit in a local frame.
One fixed denominator alone can introduce spurious poles.

The [first-graph correction](branch_residual_comparison.md#what-can-be-read-before-solving-for-the-weights)
is \(V\) in \(P_0=\sum e_i M_i+V\), the divisor of the principalized
ideal. Write \(\epsilon_i=V\cdot\widetilde\Gamma_i\). Then
\(g_i\le s\epsilon_i\). In fact if \(s\sum e_i M_i\) is integral,
remove this divisor from \(A\) to get a regular section with restriction
\(a_i\). For \(a_i\ne0\) we have
\[
 g_i=s\epsilon_i-\deg\gcd\big(sV|_{\gamma_i},\operatorname{div}(a_i)\big).
\]
Use a smooth model with smooth strict branches. The same upper bound
for general \(s\) follows by taking powers. Powers of an entire system
scale its excess. A gain requires new leading coefficients.

For \(X\) normal off \(C\), the best gain from **one** added form is
\(s\epsilon_i-O(1)\) simultaneously on every branch as sufficiently
divisible \(s\) grows, allowing large \(d\) depending on \(s\).
Indeed take the valuation ideal with orders \(s e_i\) from
[R-0200](../../results/branch_leading_coefficients.md#the-leading-coefficient)
and twist it until globally generated. Its leading layer on \(C\)
embeds in the pushforward of the corrected line on \(\gamma_i\)
with bounded colength. The further hyperplane twist preserves this
bound by the projection formula for the higher direct image.
Pull back by the finite flat map \(\gamma_i\to C\)
and evaluate onto the line. The missed length is at most \(f_i\) times
that colength. All generators lift to homogeneous forms. The generated
subline contains the product line and can differ from it only at the
finitely many points over \(V\). Choose one general section generating
the subline at all those points and nonzero generically on each branch.
This proves the estimate without an effective degree bound.

Exact attainment may cost more. For those divisible \(s\), a corrected
section nonzero at a point over \(y\in Y\) on an exceptional fiber
is nowhere zero on that connected fiber. Its degree is zero on every
component. Its divisor therefore misses a neighborhood of the fiber
after shrinking on \(Y\), so \(s\sum e_i\Gamma_i\) is Cartier at \(y\).
Conversely at a Cartier point a local generator has no corrected zero,
and the high twist supplies such a value. Thus exact gain on a branch requires
Cartierness at points charged by \(V|_{\gamma_i}\), even when the
asymptotic loss is bounded.

## Combining gains on different branches

Let \(W\) be a homogeneous system with nonzero restriction to \(X\).
Its orders \(m_i(W)\) are the minima of the orders of its members.
At these orders, the leading sections generate a line on each smooth
branch. Its degree is \(u_i(W)\). Choose one general member and then
a second avoiding its finitely many zeros in these generated lines.
For independent restrictions this realizes the degrees simultaneously
by one pencil. A system restricting to dimension one has \(u_i=0\).

* The system spanned by products of members of two systems adds
  their orders, moving degrees, residual degrees and excess vectors.
  The leading lines tensor because all products are available.
  Preselected ratios could suffer cancellation. Multiplication by
  the full ambient system of any nonnegative degree adds no excess
  or vanishing orders, so systems can be brought to the same degree.
* In a sum of systems of equal degree, take the smaller order on
  each branch. For unequal orders only the smaller contributes to
  the moving degree there. At a tie compare both sets of leading
  sections in the same rational line. In any common containing line
  the new base divisor is the pointwise minimum of their two base
  divisors. Recompute the residual degree from **all** the new minima.

For a finite list of auxiliary pencils with vectors \(E^j\), test
whether one \(x\) in [the polytope \(K_M\)](../../results/unrestricted_pencil_test.md#statement)
has \(x^{\mathsf T}E^j\le0\) for every \(j\). If infeasible, strict
separation of the compact convex image
\(x\mapsto(x^{\mathsf T}E^j)_j\) from the negative orthant gives a
nonnegative combination of the \(E^j\) with strictly positive minimum
against \(K_M\). Approximate the coefficients by nonnegative rationals
and clear denominators. The product with these multiplicities supplies
**one** violating pencil. It must have at least two independent
restrictions since positive excess is required somewhere. Thus
different branches can be studied by different systems before
combining the results.

## The complete system through a predecessor

Take \(Y\subset X\) as in [R-0205](../../results/carrier_predecessor.md)
and use the entire degree-\(d\) system through \(Y\) for large \(d\).
Resolve the normalization and principalize \(J=\mathcal I_{Y/X}\)
with divisor \(P_J=\sum n_iM_i+V_J\), where \(n_i=v_i(J)\).
The exceptional remainder \(V_J\) is effective by the same
intersection-matrix argument as for the curve ideal, since
\(-P_J\) is relatively generated. Hypersurface restriction supplies
all of \(H^0(X,J(d))\), which generates \(J(d)\) in high degree.
Thus after division the generated line is the restriction of
\(dH-P_J\), giving
\[
                  E_i=(Ln)_i-V_J\cdot\widetilde\Gamma_i .
\]
On a carrier generically singular along \(C\), an actual predecessor
has \(J=gK^\vee\) in local frames. The finite algebra \(K^\vee\)
contains 1 and extends to the unit ideal on the normalization.
Consequently \(V_J=0\), \(Ln=0\), and the whole excess vector is zero.
In fact for \(d\ge b\) the system contains \(g\) times every ambient
form of degree \(d-b\), and every member divided by \(g\) is regular
upstairs. This gives zero excess throughout that range, with only a
line of restrictions in degree \(b\). The vanishing alone need not
recover the precise last-layer class on the
[conductor double curve](../../results/partial_normalization_predecessor.md).

## The first coefficient at which two surfaces differ

Fix an equation \(F\) of degree \(k\) and order \(p\) on \(C\). Take
an integral surface
\[
                 X=V(DF+H),\qquad
 \deg X=a>k,\quad D|_C\ne0,\quad H\in H^0(I_C^s(a)),\quad s>p .
\]
Here \(H\) denotes a polynomial. The horizontal roots of the first
normal form come from \(F\). Let \(H_s\) be the order-\(s\) symbol
on the exceptional surface. On \(\gamma_i\), let \(c_i\) be the degree
of the common zero divisor of \(D|_C\) and \(H_s\) pulled back along
the root map. A zero restriction of \(H_s\) gives the full divisor
of \(D|_C\).

For \(d\ge\max(k,3s)\), add \(F\) times a general degree-\((d-k)\) form.
Indeed \(F=-H/D\) at the generic point of each branch. Dividing by
\(w^s\) gives the leading ratio \(-H_s/D|_C\) in local frames. The
multiplier avoids all the potential poles. Thus the gain is exactly
\(4(a-k)f_i-c_i\), and the enlarged system gives
\[
 E_i=s\big(\rho_i-(7-16p/a)f_i\big)+4(a-k)f_i-c_i.              \tag{2}
\]
This tests the first term beyond a long common jet in
[the general-surface comparison](general_surfaces_and_deep_jets.md#the-same-growing-jet-can-hide-the-difference).

For example, if \(3s\le a\), a general \(H\) can avoid all the
horizontal roots over the zeros of \(D|_C\), since products of cubics
with multipliers generate the divided bundle there. Then every
\(c_i=0\). As soon as \(4(a-k)>7s\), in particular when \(a>12k/5\),
every \(E_i\) is positive. This **one explicitly specified system**
therefore excludes every mate on that integral surface, regardless
of the number of branches, irregularity or conductor. The test works
for any \(H\) with the specified nonvanishing.

One can also count the **zeros** left after cancellation. On the
normalization \(R\) of a fixed reduced horizontal root of \(F_p\),
let \(f_R=\deg(R\to C)\) and suppose \(H_s|_R\ne0\). Put
\(Z_R=(\operatorname{div}_R H_s-\operatorname{div}_R D)_+\).
On every branch above this root,
\[
       E_i/f_i=\deg Z_R/f_R-4k+16sp/a .                           \tag{3}
\]
Indeed the symbol on \(R\) has degree
\((4a-7s)f_R+s\deg(R\to\mathbf P^1_{\rm direction})\), and both
the common divisor and the remainder pull back with degree factor
\(f_i/f_R\). Substitute in (2). A mate therefore requires a root
where the symbol vanishes identically or one where
\(\deg Z_R\le(4k-16sp/a)f_R\), a bounded number for fixed \(F\).

When \(H=G^N\) and \(s=N\operatorname{ord}_C G\), the symbol is a
power. A root on which the initial form of \(G\) vanishes identically
gives zero gain. On each other root, general \(D\) avoids the finite
zeros and gives full gain. In the first situation the order of \(F\)
on that branch is strictly higher than \(s e_i\). A next question is
how to reach those higher orders **on selected branches** while
retaining the other inequalities. Compare the
[simultaneous evaluation on residual arcs](critical_values_and_global_lifts.md)
with the [actual moving intersections](../../results/two_successive_surface_replacements.md)
arising when two replacements are composed.

## A check where the first data coincide

The [fixed first-normal family](quartic_pencil_contact_slopes.md)
explains the distinction. Its surfaces have the same first normal
equation and the same cut on the quadric. On each the cubic pencil
has excess \(1\), since five simple vertical fibers leave horizontal
direction degree \(4\). Yet the full one-branch numbers \(4-C^2\)
are \(8/3\) on the central surface and \(7/2\) on every other one.
The central square follows by intersecting \(5H=3C+2C_-\) with \(C\),
using \(C\cdot C_-=8\), and the other square is computed in the
[resolution of the nodes](quartic_pencil_contact_slopes.md#the-residual-quartic-on-the-other-members).
Here \(H\) again denotes a hyperplane.

One and the same polynomial \(G\) from that family recovers the two
numbers. At all five special points \(G\) has nonzero differential.
In the owner's coordinates the coefficients of the independent
\(dU,dV\) on \(C\) are \(t^2(1+t^5),t(1+t^5)\) with \(t^5=1\).
Centrally \(G\) cuts \(3C\) near those points. Off the center its
order is at least two because the first normal equation is unchanged.
There \(2C\) is Cartier, and \(G\) generates its ideal locally.
Otherwise \(G\) would belong to the square of the maximal ideal,
impossible at a node where ambient and surface cotangent spaces agree.

Write \(j=3\) or \(2\) respectively, and take local parameters
\(u=G,v\) generating the curve ideal. The surface equation has form
\(uA+v^j B\) with \(B\) a unit. On \(C\), \(A\) has a simple zero.
The horizontal direction lies in the \(v\)-chart with \(u/v=0\).
In degree \(d\ge3j\) multiply \(G\) by a form avoiding the five
points. This added form gains
one pole at order \(j\) at each of the five points, since
\(u/v^j=-B/A\). There is no gain at a smooth point of the surface
along \(C\). Thus \(E/j=1+5/j\), recovering both numbers exactly.
At order two the central contribution is still zero. This illustrates
why the order at which an actual coefficient becomes visible matters.
