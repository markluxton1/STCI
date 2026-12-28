---
id: STCI-R-0212
type: result
title: Minimum residual attachment and maximum variation in a pencil
scope: "#scope"
statement: "#statement"
proofs:
  - name: conductor jets with variable leading coefficients and convex minimization
    at: "#proof"
    using: [STCI-R-0200, STCI-R-0202, STCI-R-0204, STCI-R-0207, STCI-R-0211]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---

# Minimum residual attachment and maximum variation in a pencil

Start from one integral surface through the quartic. A construction
can try to make the leftover curve meet the quartic as little as
possible. A different experiment varies two auxiliary equations in
a pencil and watches how their leading ratio moves on each branch.
After accounting for degree, the best values in these two experiments
are equal. This gives two ways of estimating the same number from
opposite sides using **actual homogeneous equations**.

## Scope

Work over an algebraically closed field of characteristic zero with
the quartic \(C=[s^4:s^3t:st^3:t^4]\). Let \(X\) be integral of
degree \(a\), normal off \(C\), and use the [branches of R-0200](branch_leading_coefficients.md#scope).
On the normalization the inverse curves \(\Gamma_i\) have degrees
\(f_i\) over \(C\). On a resolution their numerical pullbacks
\(M_i\) define \(L_{ij}=16 f_i f_j/a-M_i\cdot M_j\).
Put \(e_i=v_i(\mathcal I_C)\) and \(p=\sum f_i e_i\).
Assume \(a\ge4p\), and put
\[
             K=\{x_i\ge e_i,\ \sum_i f_i x_i=a/4\}.
\]

**One cut.** For any positive integer \(r\) take a degree-\(d\)
form \(G\) whose nonzero restriction to \(X\) has orders \(n_i\)
with \(n/r\in K\) and \(m=\sum f_i n_i\ge2\). The part on \(C\)
has degree \(4m=ar\). Its linked residual has degree \(a(d-r)\).
Put \(A(G)=\operatorname{length}(C\cap R)\) for this actual
residual \(R\), as in [R-0211](residual_attachment_and_socle.md).
We may insist on **positive** residual degree.

**One pencil.** Independently take forms \(P,Q\) as in
[R-0202](branch_pencil_variation.md#scope), with independent
restrictions of common degree \(j\) and equal positive branch
orders \(s_i\). Write \(u_i\) for the degree of their leading ratio
on the smooth model of \(\Gamma_i\), zero for a constant. Put
\[
 \Delta=aj-4\sum_i f_i s_i,\qquad
 V(P,Q)=\sum_i e_i u_i+(a/4-p)\min_i(u_i/f_i)-\Delta .
\]
The pencil need not have the orders of the first cut.

## Statement

\[
 \boxed{\quad
 \inf_{r,G}\frac{A(G)-4(d-r)}r
   =\min_{x\in K}\max_i\frac{(Lx)_i}{f_i}
   =\sup_{P,Q}\frac{V(P,Q)}{\sum_i f_i s_i}\ \ge0 .
 \quad}                                                         \tag{1}
\]
For any one cut and any one pencil, the left expression gives an
upper bound and the right expression a lower bound. Their difference
measures how much room remains between the two estimates. Agreement
gives the optimum without computing the full matrix.

The common value is zero exactly when \(K\) meets the kernel of \(L\).
If the resolved normalization has \(H^1(\mathcal O)=0\), zero is
then **attained on the left**. The primary part of that cut has
its own homogeneous equation on \(X\), by R-0211. A positive value
gives a strict lower bound for every admitted cut and one pencil
with \(V>0\). Other proportions may still work on this carrier.
By [the replacement theorem and R-0204](unrestricted_pencil_test.md#statement),
unrestricted STCI is equivalent to zero on **some** such carrier
smooth off \(C\) with that vanishing. A sequence of positive values
tending to zero on different surfaces does not suffice.

## Proof

### Minimizing the degree of the last layer

We first vary the local equation while keeping its orders. Fix one
resolution \(P_0\) with disjoint smooth strict branches \(\gamma_i\)
and map \(\psi:P_0\to X\) through the normalization. Write \(H\)
for the hyperplane pullback. Given \(n_i>0\), put
\[
 D^\#=\sum n_iM_i,\quad b=4\sum f_i n_i/a,\qquad
 M(n)=\max_i (Ln)_i/f_i .
\]
Take \(D^\#\) and \(b\) integral, and \(n_i\ge N_i=\max(1,c_i)\)
where \(c_i\) are the generic conductor exponents. Take
\(\sum f_i n_i\ge2\), automatic after scaling. There is no need
for the condition on \(K\) in this step. For a parameter \(g\) of
orders \(n_i\) in \(\mathcal O_{X,\eta_C}\), let \(S(g)\) be the
socle of the pure closure of \(g\) and set
\(\delta(g)=\deg S(g)-\deg\omega_C(4-a-b)\). Then
\[
 M(n)\ \le\ \min_{v_i(g)=n_i}\delta(g)\
                    \le\ M(n)+O_X(1).                           \tag{2}
\]
The constant works for **all** these vectors on this fixed surface.

For the lower bound use [R-0207](socle_and_branch_variation.md#statement).
For the upper bound, choose \(k=\lceil M(n)/4\rceil+k_0\) and put
\[
 B=\sum N_i\gamma_i,\qquad
 \mathcal L=\mathcal O_{P_0}(D^\#-bH+kH).
\]
The degree of \(\mathcal L(-j\gamma_i)|_{\gamma_i}\) is
\(4k f_i-(Ln)_i-j\gamma_i^2\) for \(0\le j<N_i\).
Choose \(k_0\) once so these degrees are at least \(2g(\gamma_i)\).
Each reduced branch has a nonzero section, and the first cohomology
of each successive layer vanishes. Thus one section on \(B\) has
nonzero restriction on every branch.

The length of \(R^1\psi_*\mathcal L(-B)\) is bounded uniformly by
[the exceptional-cycle argument](branch_leading_coefficients.md#bounded-exceptional-corrections).
Its filtration uses only degrees on contracted curves, on which
\(D^\#,H\) are orthogonal, and the fixed divisor \(-B\). The support
lies in the fixed finite image of the exceptional locus. Multiply
the section by a fixed product of planes through those points,
raised to at least that length bound. This adds a bounded degree
\(k_1\) and kills the obstruction in the higher direct image by the
projection formula. No plane contains the quartic, so the product
preserves generic nonvanishing on every branch. The resulting jets
lift **locally over \(X\)**
to \(\mathcal L(k_1H)\).

In a generic frame of \(\mathcal O_X(-b+k+k_1)\) take one such
lift \(h_0\) and put \(g=1/h_0\). Its orders are exactly \(n_i\),
so the conductor puts \(g\) in the original generic ring. For any
local lift \(h\) of those same jets, \((h-h_0)g\) has orders at
least \(N_i\) in the common frame. It is in the conductor with
zero residue. Thus \(hg\) is a unit at \(\eta_C\). Off \(C\) in
codimension one the lift is regular by normality there. By \(S_2\)
it is a dual multiplier for the ideal of the pure closure, with the
indicated twist. The images of the lifts in the
[socle quotient](socle_and_branch_variation.md#the-leading-multipliers)
agree generically and hence everywhere on overlaps. They give a
nonzero global section of \(S(g)^\vee\otimes\omega_C(4-a-b+k+k_1)\).
This gives \(\delta(g)\le4(k+k_1)\) and proves (2).

A parameter is a fraction of homogeneous forms of the same degree
with denominator a unit at \(\eta_C\), by working on an affine
chart. Its numerator cuts out the chosen generic ideal. Allowing
a different \(g\) at each scale is essential here. The cost for
[powers of one fixed parameter](socle_growth_under_powers.md)
can include discrepancies among the sheets over the same point.

### From cuts to weights

For a cut on the left of (1), [R-0211](residual_attachment_and_socle.md#statement)
identifies \(A(G)-4(d-r)\) with \(\delta(g)\) since \(b=r\).
R-0207 bounds it below by \(M(n)\) without any integrality
requirement on \(D^\#\). Conversely for any rational \(x\in K\)
take sufficiently divisible \(r\) and apply (2) to \(n=rx\).
Divide by \(r\) and pass to the limit. Rational points are dense
in the rational polytope \(K\). This proves the left equality.
Multiplying the equation by a form nonzero generically on \(C\)
can ensure \(d>r\) without changing the generic ideal or the defect.

### From weights to a single pencil

Set \(U=\{y\ge0:\sum f_i y_i=1\}\).
The minimum in the middle of (1) is
\[
 \min_{x\in K}\max_{y\in U}x^{\mathsf T}Ly
             =\max_{y\in U}\min_{x\in K}x^{\mathsf T}Ly .         \tag{3}
\]
Indeed for any \(t\) below the left value, the compact convex
image \(((Lx)_i/f_i)_i\) of \(K\) misses the box of vectors with
all coordinates at most \(t\). A strict separating functional
has nonnegative coefficients. Normalize to sum one and divide
each by \(f_i\) to get a point of \(U\) giving minimum above \(t\).
The reverse inequality is immediate.

Write \(E_i=u_i-4f_i\Delta/a\). By the
[weight calculation](unrestricted_pencil_test.md#proof),
\(V=\min_{x\in K}x^{\mathsf T}E\), and \(E\le Ls\) by R-0202.
This bounds the right side of (1) by (3). Approximate the maximizing
\(y\) by strictly positive rational points of \(U\). Clear denominators
and apply [simultaneous approximation](branch_pencil_variation.md#proof)
to the resulting orders. Then \(E/\sum f_i s_i\) approaches \(Ly\)
on every branch at once. Compactness of \(K\) gives the reverse bound.

Finally \(M(x)\ge x^{\mathsf T}Lx/(\sum f_i x_i)\ge0\), with
zero exactly on the kernel. The kernel and \(K\) are rational.
Under the irregularity hypothesis a rational vector there gives
a mate on the ray by R-0200. Taking a power puts its orders over
an integer scale \(r\), and multiplying by an additional form
gives the claimed positive-residual attainment.

## Varying the total weight

For the [fixed total \(M\) variant](unrestricted_pencil_test.md#limitations)
use a rational \(M\ge p\) in place of \(a/4\) in \(K\). In the
first expression use \(4(d-4rM/a)\) as the subtraction with
\(4rM/a\) integral. In the last use
\(\sum e_i u_i+(M-p)\min_i(u_i/f_i)-(4M/a)\Delta\)
as numerator. The proof is unchanged. A hypothetical pair gives
such a fixed total along replacements of unbounded degree.

## Limitations

Neither approximation controls the ambient degrees required, or
the error in (2) as \(X\) varies. The geometry of a particular
family of surfaces is therefore essential to using (1) uniformly.

## Review

The proof of the uniform estimate was independently reconstructed
through the global section on the fixed jets, bounded local lifting
and gluing in the socle quotient. The two optimizations were checked
separately, including the allowed variation of the parameter, density
on the boundary, the normalization of both totals and the extra
hypotheses for finite attainment at zero.
