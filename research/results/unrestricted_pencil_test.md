---
id: STCI-R-0204
type: result
title: One inequality for unrestricted existence on the fixed quartic
scope: "#scope"
statement: "#statement"
proofs:
  - name: a compact set of weights and replacement of the carrier
    at: "#proof"
    using: [STCI-R-0200, STCI-R-0202, STCI-R-0203]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---

# One inequality for unrestricted existence on the fixed quartic

A mate prescribes a positive integer on every curve above the quartic,
its order of vanishing. In general we do not know these integers, how
unequal they are, or how many branches there will be. We can nevertheless
give a test in which **one pair of auxiliary forms can rule out all the
allowed proportions on a surface at once**. The key is to choose a
presentation in which the second equation vanishes on every branch at
least as much as the curve ideal raised to the degree of that equation.

## Scope

Work over an algebraically closed field of characteristic zero. The
question is whether \(C=[s^4:s^3t:st^3:t^4]\) is the set-theoretic
intersection of two homogeneous surfaces in \(\mathbf P^3\).

Consider integral surfaces \(X\) of degree \(a\) containing \(C\),
smooth off \(C\), with \(H^1(T,\mathcal O_T)=0\) on a smooth projective
resolution of their normalization. There is **no** regularity assumption
along \(C\). Take all prime curves \(\Gamma_i\) over \(C\) on the
normalization. Let \(f_i\) be their degrees over \(C\), and \(e_i\)
the orders of the curve ideal there. The generic normal order of the
surface equation is \(p=\sum e_i f_i\) by the
[transverse length calculation](../arguments/equations/branch_jet_comparison.md#the-valuation-quotient-and-its-extension-problem).

For an [auxiliary pencil](branch_pencil_variation.md#scope), take two
independent restrictions of forms \(P,Q\) of the same degree \(d\)
with the same positive orders \(m_i\) on the branches. Put
\[
 \Delta=ad-4\sum_i f_i m_i,\qquad
 u_i=\deg\big(\gamma_i\longrightarrow\mathbf P^1,\quad
                    x\longmapsto[\operatorname{res}_{\Gamma_i}(P/Q)(x):1]\big)
\]
on the smooth projective models \(\gamma_i\) of the branch curves.
Thus \(\Delta\) is the degree left over outside the quartic in either
cut, and \(u_i\) counts poles of the leading ratio with multiplicity.
A constant contributes zero. Two general choices in any pencil through
the curve with independent restrictions have matching orders.

## Statement

The quartic is a set-theoretic complete intersection **if and only if**
there exists such an \(X\) with \(a\ge4p\) on which every auxiliary
pencil satisfies
\[
 \boxed{\qquad
 \sum_i e_i u_i+(a/4-p)\min_i\frac{u_i}{f_i}\ \le\ \Delta .
 \qquad}                                                        \tag{1}
\]
If a solution exists, there are such surfaces of arbitrarily high degree.

More generally fix \(X\) and a positive rational \(M\ge p\). Define
\[
 K_M=\{x_i\ge e_i,\ \sum f_i x_i=M\}.
\]
Then
\[
 \sum_i e_i u_i+(M-p)\min_i\frac{u_i}{f_i}
                 \ \le\ (4M/a)\Delta                           \tag{2}
\]
for all pencils is equivalent to the presence in \(K_M\) of a
vector in the kernel of the [corrected intersection matrix](branch_leading_coefficients.md#scope)
\(L_{ij}=16 f_i f_j/a-M_i\cdot M_j\). Here \(M_i\) is the numerical
pullback of \(\Gamma_i\) to the resolution. If there is no such vector,
**one pencil** violates (2), and its orders can be chosen proportional
to a vector in \(K_M\). Formula (1) takes \(M=a/4\), so the weights
are the orders of a possible mate divided by its degree.

Thus a violation excludes the normalized weights in \(K_M\). It can
leave other proportions on the same surface. The reduction to this
compact set is for **existence in some degrees**, where changing the
surface and the embedded scheme is allowed.

## Proof

Write \(E_i=u_i-4f_i\Delta/a\). The difference between the left and
right sides of (2) is precisely
\[
                         \min_{x\in K_M} x^{\mathsf T}E .         \tag{3}
\]
Start with \(e_i\) units on each branch. Assign all the remaining
mass \(M-p\) to a branch with the smallest \(u_i/f_i\), counting a
unit of \(x_i\) as \(f_i\) units of mass. This proves (3).

If \(x\in K_M\) lies in the kernel, then \(E\le Lm\) by
[R-0202](branch_pencil_variation.md#statement), so
\(x^{\mathsf T}E\le0\). Conversely, minimize \(t^{\mathsf T}Lt\) on
the compact convex set \(K_M\). If it misses the kernel, the minimum
is positive by positive semidefiniteness. Differentiating towards
each \(x\in K_M\) gives
\[
                x^{\mathsf T}Lt\ \ge\ t^{\mathsf T}Lt>0 .
\]
This strict margin persists for a rational \(t'\in K_M\) sufficiently
near \(t\), by compactness. The vertices are rational, so this works
also on the boundary. Clear denominators and use the simultaneous
approximation in R-0202. After division by the common scale, one
pencil has \(E\) sufficiently close to \(Lt'\) that (3) is positive.
This proves the fixed-surface assertion. Simultaneity is essential.
Separate maxima on different branches could come from different pencils.

A nonempty intersection of \(K_M\) with the rational kernel has a
rational point. By [R-0200](branch_leading_coefficients.md#recovering-the-equation)
its ray gives a homogeneous mate in some degree. This uses the absence
of off-curve conductor and the vanishing irregularity.

For the other direction suppose \(F,G\) cut out just the quartic,
with degrees \(a_0,b\). One may take \(F\) irreducible by choosing a
factor, since every factor meets the opposite surface in a curve.
For \(N\) large and a general form \(D\) of degree \(Nb-a_0\), use
\[
                     X=V(G^N+DF),\qquad a=Nb .
\]
The [general surface argument](../arguments/carriers/general_surfaces_and_deep_jets.md#retaining-a-mate)
gives all the stated surface hypotheses. The mate on \(X\) is \(F\).
At the generic point of the quartic, \(D\) is a unit. Hence the branch
orders of \(F\) are \(Nz_i\) where \(z_i=v_{\Gamma_i}(G)\ge e_i\).
The mate relation and its degree give
\[
              Lz=0,\qquad \sum_i f_i z_i=a_0 b/4 .
\]
This total is independent of \(N\), even if the branches change.
For \(N\ge a_0\), the vector \(Nz/a_0\) belongs to \(K_{a/4}\).
In particular \(p\le a/4\), and (1) holds. This proves the assertion
for unrestricted existence.

### A consequence for the first two normal coefficients

Suppose \(X\) passes (2) for all pencils and is not the containing
quadric, which is already excluded by \(a\ge4p\) in (1).
Apply (2) to the [divided-symbol pencil of R-0203](normal_symbol_pencil.md).
Write \(\rho_i\) for the degree of the map to the line of normal
directions. Factor out the first normal form's common divisor of
degree \(\beta\). Let \(\lambda_i\) count its pulled-back zeros left
uncovered by the next coefficient along the normalized root, with
multiplicity. Put \(v_i=\rho_i+\lambda_i/(p+1)\). The formula for
that pencil gives
\[
 \sum_i e_i v_i+(M-p)\min_i(v_i/f_i)
                   \ \le\ M(7-16p/a).                           \tag{4}
\]
Since \(\sum e_i\rho_i=4a-7p-\beta\), at fixed \(M\) the horizontal
degree and the total uncovered multiplicity are bounded independently
of \(a\). Indeed \(p\le M\), and both summands on the left are
nonnegative. In particular \(4a-\beta\le14M\) and
\(\sum e_i\lambda_i\le7M(M+1)\). Thus a solution would give arbitrarily high carriers on
which the first normal form has a common divisor of degree \(4a-O_M(1)\)
and the next coefficient covers all but a bounded amount of it on
every branch. This large overlap occurs automatically in the displayed
replacement, as the [local calculation](../arguments/carriers/general_surfaces_and_deep_jets.md#the-same-growing-jet-can-hide-the-difference)
shows. The question is what persists when one reaches the higher
terms of the actual equation.

## Limitations

For an actual pair a **fixed** mass \(M=a_0b/4\) works in (2) for
arbitrarily high replacements. This is also an equivalent existence
condition. The choice \(M=a/4\) in (1) removes dependence on the
unknown pair. Neither assertion requires existence of a degree-one
mate. Clearing denominators and killing torsion can raise the degree.

The proof supplies no bound on the degree of the separating pencil.
A finite set of successful inequalities is only partial evidence.
A general very high surface through fixed data can remove all mates,
and even [growing orders of agreement](../arguments/carriers/general_surfaces_and_deep_jets.md#the-same-growing-jet-can-hide-the-difference)
would miss the distinction. This is an exact alternative with a
geometric witness to seek. No surface passing the universal test for
the quartic is known here.

## Review

Independent reconstruction checked compact minimization, rational
approximation, simultaneous realization by one pencil, the two choices
of total weight after replacement, and (4) within R-0203's hypotheses.
The quantifier over carriers is essential for unrestricted existence.
