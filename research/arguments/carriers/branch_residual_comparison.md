# How residual curves measure the branch intersections

Keep the [branch notation and hypotheses of R-0200](../../results/branch_leading_coefficients.md#scope).
The normalization separates the possible ways of approaching \(C\) on the
surface. A mate on \(X\) would impose a single weighted intersection rule
on **every** other curve on its normalization. Here we show how to look
for a violation with an actual residual curve and which local intersections
to investigate. All inequalities between vectors are coordinatewise.

## One residual is enough

For a nonzero degree-\(d\) section on \(X\) write its normalized divisor
as \(\sum n_i\Gamma_i+R\), where \(n_i\ge0\) and \(R\) includes the multiplicities but
no \(\Gamma_i\). Write \(\widetilde R\) for the strict transform and
\(\delta_R=H\cdot\widetilde R=ad-\sum h_i n_i\). Its contact in excess
of a hyperplane section scaled to the same degree is
\[
 w_i=\widetilde R\cdot M_i-\delta_R h_i/a=(Ln)_i.                 \tag{1}
\]
Indeed, on \(T\) the other components of the total transform are
exceptional, hence orthogonal to \(M_i\). These are **corrected**
intersections. Counting just visible points downstairs can give a different
answer.

Assume \(X\) is normal off \(C\) and \(H^1(T,\mathcal O_T)=0\).
Exactly one of the following holds.

* There is a mate in some degree.
* A homogeneous cut through \(C\) has \(w\ge0,\ w\ne0\). Its residual
  can be chosen to have smooth integral strict transform of multiplicity one.

A mate gives \(z>0\) with \(Lz=0\) by [R-0200](../../results/branch_leading_coefficients.md#recovering-the-equation).
Every other cut therefore satisfies \(z^{\mathsf T}w=0\). This direction
requires neither extra hypothesis.

Conversely suppose there is no mate. Then \(L\) has no strictly positive
kernel vector. A real positive vector would give a rational one by
density in the rational kernel. Minimize \(t^{\mathsf T}Lt\) subject to
\(t_i\ge1\). A minimum exists because the image of this polyhedron under
a square root of \(L\) is a translate of a finitely generated closed
cone. At the minimum, \(Lt\ge0\), with equality at every coordinate
where \(t_i>1\). These conditions for a fixed active set are rational
linear equalities and inequalities, so a rational solution exists.
Necessarily \(Lt\ne0\).

Here is how to realize the vector up to scale. Choose an effective
exceptional \(Z\) with negative intersection with every exceptional curve,
using the [exceptional matrix](../../results/branch_leading_coefficients.md#bounded-exceptional-corrections),
or take zero if there are none. Clear denominators in \(t\) and
\(\sum t_iM_i\). Then \(-\sum t_iM_i-Z\) is relatively ample for
\(\pi\), so
\[
 B\ \sim\ dH-\sum_i t_iM_i-Z
 \tag{2}
\]
is ample for large \(d\) by [twisting by an ample bundle on the base](https://stacks.math.columbia.edu/tag/0C4K).
Scale the entire expression, including \(Z\), to make it very ample
and put every \(t_i\) beyond the conductor threshold. A general member
\(B\) is smooth integral and contains no prescribed boundary curve.
Add back the effective divisors in (2). The resulting section of
\(\mathcal O_T(dH)\) pushes down to \(Y\) since
\(\pi_*\mathcal O_T=\mathcal O_Y\). Its orders \(t_i\) make it descend
to \(X\) by the [same conductor argument](../../results/branch_leading_coefficients.md#the-missing-ambient-sections).
The hypersurface sequence lifts it to a homogeneous cut. It has
residual strict transform \(B\) and contact \(Lt\), as claimed.

This construction also permits comparison of two residuals **of the
same residual degree**. Use (2) and
\[
 B'\sim(d+\textstyle\sum h_i t_i/a)H-2\sum t_iM_i-Z
\]
with the same \(Z\). Take \(d\) large enough for both classes to be
ample, clear denominators and scale both together. Their intersection
numbers with each exceptional curve agree. The differences
\((B'-B)\cdot\widetilde\Gamma_i=(Lt)_i\) can thus be read as
ordinary intersections on \(T\). The ambient cuts can have different
degrees.

## What small residual degree can mean

For any fixed very ample witness system (2), let
\(\delta_B=H\cdot B\). Choose a member avoiding the components of any
specified \(\widetilde R\). Equation (1) gives
\[
 0\le (B+Z)\cdot\widetilde R
    =(\delta_B/a)\delta_R-(Lt)^{\mathsf T} n.                    \tag{3}
\]
In the absence of a mate, at least one **fixed branch** has order
bounded by a constant times residual degree on every cut.
This refines the [bounds from a fixed nef divisor](normalization_residual_capacity.md#4-several-inverse-curves-give-a-finite-collection-of-linear-constraints).
There are three possibilities under the two extra hypotheses.

1. A positive kernel vector gives a mate.
2. If there is a nonzero nonnegative kernel vector but none strictly
   positive, one can keep a **fixed positive residual** as degrees grow.
   Choose a rational such vector. After scaling, the corresponding
   effective divisor on \(Y\) is linearly equivalent to a positive
   multiple of \(H\) by the same numerical argument as in R-0200.
   Multiply powers of its section by one fixed conductor-vanishing cut
   from (2). The products descend because the conductor is an ideal on
   the normalization. Their residual stays fixed. Some branches receive
   only the orders of the fixed cut.
3. If no nonzero nonnegative vector is in the kernel, residual degree is
   at least a positive fraction of \(ad\) for every cut on this \(X\).
   Minimize \(x^{\mathsf T}Lx\) on the nonnegative unit simplex.
   Derivatives towards its vertices give \((Lx)_i\ge x^{\mathsf T}Lx>0\)
   for every \(i\). Perturb to a positive rational \(t\) preserving
   strict positivity of \(Lt\) and use (2)–(3). They give
   \(\delta_R\ge c_X\sum h_i n_i=c_X(ad-\delta_R)\) for some \(c_X>0\).

This describes alternatives on a fixed surface. It asserts neither that
the middle possibility occurs for the quartic nor that the fraction
is uniform as the surface varies.

## What can be read before solving for the weights

If \(Ln=0\) for \(n>0\), expanding the diagonal entries using that
equation gives, for every \(t\),
\[
 t^{\mathsf T}Lt=\sum_{i<j} n_i n_j
 \big(M_i\cdot M_j-h_i h_j/a\big)
 (t_i/n_i-t_j/n_j)^2.                                          \tag{4}
\]
For a partition into two nonempty sets take \(t_i=n_i\) on one set
and zero on the other. The sum of the weighted excesses across the
partition is nonnegative, and is positive if the kernel is
one-dimensional. Thus in the latter case the graph joining pairs with
\(M_i\cdot M_j>h_i h_j/a\) is connected. Even without uniqueness, if
every cross contact is at most the threshold and one is strictly below
it, there can be no such \(n\). The individual terms in (4) can have
either sign. Connectivity alone is insufficient.

For the quartic let \(e_i=v_{\Gamma_i}(I_C)\),
\(p=\sum e_i f_i\) and let \(\rho_i\) be the degree on the normalized
branch of \(\mathcal O(1)\) pulled back from the direction line in
\(E=\mathbf P(N_{C/\mathbf P^3})\simeq\mathbf P^1\times\mathbf P^1\).
The corrected pairings are unchanged on a common higher resolution
by pullback and the projection formula. There principalize the marked ideal with
divisor \(P=\sum e_iM_i+V\). Then \(V\) is effective exceptional by
relative generation and the exceptional matrix. Write
\(\epsilon_i=V\cdot\widetilde\Gamma_i\ge0\).
The [first blowup calculation](numerical_surface_pullback.md#root-slopes-recover-the-branch-matrix)
gives
\[
 (Le)_i=\rho_i+\epsilon_i-f_i(7-16p/a).                          \tag{5}
\]
A general cubic through \(C\) has orders \(e_i\) by generation of
\(I_C(3)\). If (5) has mixed signs, further information really is
needed. For example the positive semidefinite matrices
\(\left(\begin{smallmatrix}4&-2\\-2&1\end{smallmatrix}\right)\)
and \(\left(\begin{smallmatrix}5&-3\\-3&2\end{smallmatrix}\right)\)
agree on \((1,1)\). Only the first has a positive kernel vector.
This is a linear algebra comparison, with no claim of surface realization.

### Separating branches by actual contact

For distinct branches on a smooth common resolution write \(Q_E\)
for the intersection matrix of exceptional curves \(E_k\) over \(Y\)
and \(c_i=(\widetilde\Gamma_i\cdot E_k)_k\). Then
\[
 M_i\cdot M_j=\widetilde\Gamma_i\cdot\widetilde\Gamma_j
                   +c_i^{\mathsf T}(-Q_E)^{-1}c_j .              \tag{6}
\]
The second term records meetings hidden by the resolution. It can be
nonzero even if the strict branches have different directions.

Suppose the strict branches map to **distinct** horizontal curves
\(Z_i,Z_j\) on the exceptional divisor \(E\) of the first blowup.
Put \(d_i=[k(\Gamma_i):k(Z_i)]\). Then
\[
 \widetilde\Gamma_i\cdot\widetilde\Gamma_j
 \le\min(d_i,d_j)(Z_i\cdot_E Z_j).                               \tag{7}
\]
Indeed near each meeting, lift a local defining equation of \(Z_i\)
on \(E\) to the ambient blowup. On the resolution it vanishes along
\(\widetilde\Gamma_i\) and restricts on the normalized other curve
to the pullback of that local equation. Grouping orders over the points
of \(Z_i\cap Z_j\) gives the bound with \(d_j\) by the degree of the
finite map of normalized curves. Interchanging gives the other bound. If the
first strict surface is finite over \(X\), \(Y\) itself maps to that
blowup. The same argument there bounds **the full corrected contact**
in (7). Locally the effective Cartier cut contains \(\Gamma_i\) and
misses the generic point of \(\Gamma_j\). Subtracting \(\Gamma_i\)
leaves an effective Weil divisor. Its numerical pullback is effective
and omits the strict \(\Gamma_j\), so its intersection there is
nonnegative. Without finiteness, retain (6). Coincident horizontal
curves need a later distinction.

The next geometric issue is whether the **same surface equation** can
supply the exceptional terms in (5) and (6) and the required kernel.
Computing a minimizing vector from the finished matrix would already
presuppose most of this information.

The [matrix for a deep perturbation](../../results/high_order_surface_intersections.md)
answers this for a general multiplier. Compare [special zeros](../../results/special_multipliers_and_residual_contact.md)
and [changes at old fibers](changes_at_old_fibers.md).
