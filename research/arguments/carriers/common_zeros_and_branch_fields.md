# Separating sheets can leave the pencil bound unchanged

What changes if a pencil distinguishes two branches that looked the
same at first? There are two effects. A moving zero on one branch may
stop lying above a moving zero on the other. A fixed zero common to
both equations may disappear. The first effect can change attachment
without increasing the variation visible to the pencil test.

## Comparing a cut to a pencil containing it

Use [R-0211](../../results/residual_attachment_and_socle.md) over an
algebraically closed field of characteristic zero on a fixed integral
carrier \(X\) normal off the quartic \(C\). Compare a cut \(P\)
with a pencil spanned by \(P,Q\) as in
[R-0202](../../results/branch_pencil_variation.md), with the same
degree and orders on every branch. Let \(\Delta\) be the residual
degree of either, \(a=\deg X\), \(f_i=\deg(\gamma_i\to C)\) and
\(e_{x/p}\) the ramification index. Put
\[
 D_i(P)=\mathcal R_P^\#|_{\gamma_i}=\sum_x d_{i,x}[x],\qquad
 B_i=\min(D_i(P),D_i(Q)),\qquad
 E_i=u_i-4f_i\Delta/a ,
\]
where \(\mathcal R_P^\#\) is the corrected remaining divisor and
\(u_i\) the degree of the leading ratio. The minimum is pointwise.
Set \(\lambda(P)=\lim_r\operatorname{length}(C\cap R_{P^r})/r\),
using the residual after removing the full primary component. Then
\[
 \lambda(P)-4\Delta/a-E_i/f_i
 =\sum_p\left(\max_{j,x\mapsto p}\frac{d_{j,x}}{e_{x/p}}
                -\frac{\sum_{x\in\gamma_i,\ x\mapsto p}d_{i,x}}{f_i}\right)
     +\frac{\deg B_i}{f_i}.                                     \tag{1}
\]
Indeed \(u_i=\deg D_i(P)-\deg B_i\) and the maximum computes the
stable attachment by R-0211. The inner sum divided by \(f_i\)
is a weighted mean of the normalized orders. Both losses are
nonnegative. This applies to rational numerical pullbacks as well.
The two experiments in [R-0212](../../results/optimizing_the_socle.md)
can be independent. Here they deliberately have a member in common.

## Change only the moving images

Suppose \(\sum f_i>1\). Take any form \(P_0\) nonzero on \(X\)
whose positive orders on the branches reach the generic conductor
thresholds, taking a power if needed. For sufficiently large \(l\)
there exists a homogeneous \(H\) of degree \(\deg P_0+l\) such that
for general forms \(A,B\) of degree \(l\) the pencils
\[
                     P=P_0 A,\qquad Q_t=P_0 B+tH
\]
have the following properties at \(t=0\) and general nonzero \(t\).

* The orders, residual degree, common divisors \(B_i=D_i(P_0)\)
  and all moving degrees \(u_i=4l f_i\) agree.
* For a general member of the pencil the moving contribution to its
  stable attachment is \(4l\) at zero and \(4l\sum f_i\) at general
  nonzero \(t\). The fixed contribution stays the same.

Here is the construction. Let \(K=k(C)\). Choose a tuple \(\xi\)
in the finite separable \(K\)-algebra \(\prod_i k(\Gamma_i)\)
whose values under all geometric embeddings are nonzero and distinct.
Each forbidden equality cuts out a proper linear subspace over
\(K\). Equivalently \(\xi\) is a unit generating this algebra, as
can be seen by interpolation after passing to a splitting field.
Lift it to a unit of the semilocal normalization at \(\eta_C\)
by the Chinese remainder theorem. In affine frames, multiplying by
\(P_0\) puts the lift in the original local ring by the conductor.

Clear its denominator, a unit at \(\eta_C\), and homogenize.
The leading tuple of the resulting form divided by \(P_0\) is
\(\xi\) times a common nonzero element of \(K\) in a generic frame.
Make the tuple regular as sections of the pulled-back twist on
every \(\gamma_i\) by multiplying by planes through the images of
its finitely many poles to sufficient orders. Any further degree
can be obtained with ambient factors. These multiplications preserve
the separating property and the orders. Call the resulting form \(H\)
and the regular tuple \(\xi'\).

On each branch remove \(D_i(P_0)\). The two remaining sections are
\(A|_{\gamma_i}\) and \(B|_{\gamma_i}+t\xi'_i\). General \(A,B\)
have no common zero on \(C\), and finitely many values of \(t\)
can cause a common zero over the zeros of \(A\). This gives the
first assertion. At \(t=0\) every leading ratio gives the same
graph over \(C\). At general \(t\ne0\) the tuple
\((B+t\xi')/A\) generates the product algebra. Each ratio therefore
generates its branch field over \(K\) and the different fields give
distinct images in \(C\times\mathbf P^1\), even for isomorphic covers.
The [distinct-image formula](../../results/residual_attachment_and_socle.md#information-lost-when-counting-attachment)
proves the second assertion.

## What to change next

This construction allows a large degree. It gives no improvement
at all in the weighted pencil test. For fixed orders a genuine gain
in \(E_i\) requires reducing \(\deg B_i\). This follows also from
\(E_i=(Ln)_i-\deg B_i\). Try to remove a common zero **with the degree
and branch orders prescribed**. Compare the values reached by the
actual system with the high-degree local limit. There, when the
corrected divisor is integral and the conductor thresholds hold,
freedom from a base zero over a point on the normalization is
equivalent to the prescribed divisor being Cartier there by the
[exceptional-fiber argument](leading_ratio_poles.md#how-to-measure-the-improvement).
The obstruction can therefore come from the local divisor itself
or from the restriction to one ambient degree.

For actual movement of the surface compare [simultaneous
interpolation on residual arcs](critical_values_and_global_lifts.md)
with the [correction at the new zeros](../../results/special_multipliers_and_residual_contact.md).
