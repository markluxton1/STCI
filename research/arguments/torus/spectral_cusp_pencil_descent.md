# What descends from the quadric pencil to the spectral cusp

The normalized trivialization of an actual complete intersection's
weighted spectral divisor can descend to the cusp while its full
intersection with the moving quadric fails to descend even as an
abstract finite scheme. The quadric pencil has a separate obstruction
at the crossing of its planes at infinity. Weil reciprocity gives the
exact effect of moving the auxiliary cut used in the carrier norm.
The [fixed-cut determinant and normalized divisor](ramified_slice_norm_and_endpoint_divisors.md)
identify what the ramified cut retains from an arbitrary actual source.
The [two-endpoint contraction](spectral_cusp_endpoint_contraction.md)
compares the map of the full graph to the cusp with the weighted norm.

Work over an algebraically closed field \(k\) of characteristic zero.
Let \(V(F_a,G_b)\subset\mathbf P^3_{[z:x:y:w]}\) be a proper homogeneous
CI with entire cycle \(\sum_i n_i[C_i]\) of translated quartics. Write
\(m=\sum_i n_i=ab/4\). Its homogeneous spectral form is
\(\mathcal H(A,B)=\prod_i(v_i A-u_i B)^{n_i}\), where \(A=xy\),
\(B=zw\) and all marks \([u_i:v_i]\) are interior. On the finite chart
\(q_i=u_i/v_i\), write \(M_1=\sum_i n_iq_i\). At spectral infinity
\(t=B/A\), let \(R=k[[t^2,t^3]]\subset N=k[[t]]\) and
\(D=N/(t^2)\). The marked class descends precisely when the normalized
spectral function \(\prod_i(1-q_it)^{n_i}\) has zero linear term.
See [the cusp period](../../literature/cuspidal_periods_relative_classes.md#the-spectral-cusp-and-its-boundary-class).

## The crossing in the pencil and the persistent endpoint scheme

For any \(R\)-scheme \(Y\), the ordinary base change \(Y_N\) has
\((Y_N)_D=Y_k\times_k\operatorname{Spec}D\) because \(R\to D\) factors
through \(k\). For a finite free \(N\)-algebra \(L\) the converse holds.
Given an identification \(L/t^2L\simeq (L/tL)\otimes_kD\), take the
inverse image in \(L\) of the constant subalgebra. Lifts of a basis of
that subalgebra give an \(N\)-basis of \(L\). The inverse image is its
\(R\)-span, hence a finite free \(R\)-algebra whose ordinary base change
is \(L\). This is the conductor square in this setting.
See [Ferrand, §2.2](https://www.numdam.org/item/BSMF_2003__131_4_553_0/).

Consider the graph of the quadric pencil over \(N\), with equation
\(zw=txy\). At a point of \(V(z,w)\) with \(xy\ne0\) it has local
functions \(u,v\) vanishing on the crossing with \(uv=t\).
No \(Y_N\) as above can map over \(N\) to the pencil at such a point.
In the local ring of \(Y_k\) with \(t^2=0\), the pulled-back functions
would have the form \(u_0+t u_1,v_0+t v_1\), with both \(u_0,v_0\)
in the maximal ideal. The coefficient of \(t\) in their product is
then in the maximal ideal and cannot equal one. This also excludes
descending a proper modification that maps onto the original pencil
over \(N\). On the open covered by \(z\ne0\) and \(w\ne0\) the two
affine-plane charts do descend as a scheme over \(R\). They glue
on their common open where \(t^2xy\) is invertible in chart coordinates,
so the usual transition uses \(t=t^3/t^2\) there.

There is a model if one allows saturation after pullback. Contract
the ideal \((zw-txy)\) to \(R[z,x,y,w]\) and extend it to
\(N[z,x,y,w]\). The extension contains \(t^2(zw-txy)\), and its
\(t\)-saturation is exactly \((zw-txy)\), whose quotient is \(N\)-flat.
The crossing argument concerns ordinary base change, before removing
the additional torsion.

Even in a descended affine-plane chart, the full endpoint intersection
can have nontrivial first-order deformation. Use the actual binomial
quartet
\[
 F_0=x^4-z^3w,\qquad G_0=y^4-zw^3,
\]
whose entire cycle consists of the four translated quartics with
\(q^4=1\). On \(z=1\), putting \(w=txy\) into the two equations gives
\((x^4-txy,y^4-t^3x^3y^3)\). Its first jet has algebra
\[
 D[x,y]/(x^4-txy,y^4).
\]
It is free over \(D\) with basis \(x^iy^j\), \(0\le i,j<4\).
In a trivial deformation the element \(x\) of the special fiber
would lift to an element with fourth power zero. Every lift is
\(x+t h\) and has fourth power \(t(xy+4x^3 h)\), which is nonzero
since \(xy\) survives modulo \(x^3\) in \(k[x,y]/(x^4,y^4)\).
Thus the full endpoint algebra is excluded from ordinary cusp descent
even as an abstract algebra. The weighted spectral function for the
same pair is \(1-t^4\), which descends. The endpoint calculation tests
the spectral parameter \(t\). It is separate from the
[longitudinal graph](marked_cusp_trace_modules.md#the-marked-trace-at-one-endpoint),
whose parameter is a coordinate along the curves.

## Moving a cut of the same carrier

Assume \(a\le b\), and choose \(K_b=G_b+LF_a\) containing none of
the four pencil base lines, as in the
[ordinary norm construction](spectral_boundary_modulus.md#every-actual-pair-has-such-a-product-of-norms).
Over \(k(t)\) put
\[
 C_\eta=V(K_b,zw-txy),\qquad g=F_a/x^a.
\]
Use the normalizations of the reduced components of \(C_\eta\), with
their fundamental-cycle multiplicities. The pushforward to \(C_\eta\)
of the weighted principal divisor of \(g\) is the fixed cycle
\[
 \sum_P e_P[P]
 = ab([p_0]+[p_\infty])-a[V(K_b,x,zw)].
\]
Here \(p_0=[1:0:0:0]\), \(p_\infty=[0:0:0:1]\), and the brackets on
the right retain the local lengths. Indeed \(V(F_a,K_b)=V(F_a,G_b)\),
and the moving quadric on each reduced branch cuts \((1-tq_i)zw\),
of order four at each endpoint. For the denominator, setting \(x=0\)
leaves \(zw=0\) on every quadric. Neither section vanishes identically
on a component of \(C_\eta\). Cartier intersection with the fundamental
cycle and normalization pushforward give the displayed orders, even
when the carrier section is nonreduced.
See [Cartier-divisor pushforward](https://stacks.math.columbia.edu/tag/02ST).

For a degree-\(d\) hypersurface \(H_t\) over \(k(t)\), let \(N_{H_t}\)
be the norm of \(g\) on its cut of \(C_\eta\), including local lengths
and residue field degrees. Require that the cut contain no component
and avoid the supports of both the numerator and denominator divisors.
Choose a fixed general degree-\(d\) reference \(H_0\). Weil reciprocity
applied to \(g\) and \(H_t/H_0\) on each normalization gives
\[
 \frac{N_{H_t}}{N_{H_0}}=
 \prod_P\left(\frac{H_t(P)}{H_0(P)}\right)^{e_P}.
\]
Evaluations at branches over each fixed \(P\) combine with the same
residue degrees used to push forward the divisor. The sum of the
\(e_P\) is zero, so scaling \(H_t\) does not change the correction.
See [Dolce,
Appendix B](https://link.springer.com/article/10.1007/s40879-021-00482-9).

For a product of \(d\) general hyperplanes the ordinary norm
construction gives numerator degree \(4dn_i\) over each \(q_i\)
and denominator degree \(4dm\) over zero. The comparison with any
other fixed general degree-\(d\) cut changes that norm by a constant
in \(k^\times\). Consequently the normalized norm of \(H_0\) is
\(\prod_i(1-q_i t)^{4dn_i}\). If \(H_t=H_0+tH_1+O(t^2)\),
the formula gives
\[
 \left.\frac{d}{dt}\log N_{H_t}\right|_{t=0}
   =-4dM_1+\sum_P e_P\,\frac{H_1(P)}{H_0(P)} .
\]
Here logarithmic derivative means \(N'_{H_t}/N_{H_t}\).
Any change caused by moving the cut is thus an evaluation term
at the fixed points. Removing it recovers exactly the period of the
original pair. If the evaluations are fixed to first order, the raw
norm already gives the same jet as the fixed cut.

## Cuts ramified at the crossing

For every actual pair one may choose the same \(K_b\) so that it meets
the line \(L_\infty=V(z,w)\) in \(b\) distinct points away from its
coordinate points. The restrictions \(F_a|_{L_\infty},G_b|_{L_\infty}\)
have no common zero because the actual CI misses \(L_\infty\).
The linear system spanned by \(G_b|_{L_\infty}\) and the products of
\(F_a|_{L_\infty}\) with forms of degree \(b-a\) is base-point-free.
A general member in characteristic zero is reduced and avoids the two
coordinate points, and the affine row replacement is a dense chart.
These are open conditions compatible with avoiding the four base lines.

Cut by a fixed plane \(z+\lambda w=0\), \(\lambda\ne0\).
It meets the four base lines only at the two excluded coordinate
points of \(L_\infty\). Its infinity fiber is supported at the \(b\)
points on \(L_\infty\), each of length two. The slice is smooth there,
by simplicity of the zeros of \(K_b|_{L_\infty}\).
On \(x=1\), \(w\) is a parameter on the slice near each of them and
\(t=-\lambda w^2/(y/x)\), giving ramification index two. The ratio
of this fixed slice norm to a general fixed reference is constant by
the moving-cut formula. Its normalized first coefficient is still
\(-4M_1\). Thus there is an all-pair model in which the norm at infinity
is a product of local norms over double covers.

The paired local contribution has a direct expression. Write a
direction through the line as \(z=\lambda r,\ w=\mu r\) on \(x=1\),
with \(\lambda\mu\ne0\). Near a root of \(K_b|_{L_\infty}\), write
\(U(r)=y/x=U_0+U_1r+O(r^2)\) and
\(\log(g(r)/g(0))=\ell_1r+\ell_2r^2+O(r^3)\).
The value \(g(0)\) is nonzero because \(x\ne0\) and the actual CI
misses \(L_\infty\).
The parameter \(\rho=r\sqrt{U_0/U(r)}\) gives
\(t=\lambda\mu\rho^2/U_0\).
Adding the logarithmic expansions at \(\rho\) and \(-\rho\)
gives coefficient
\[
                      \frac{2U_0\ell_2+U_1\ell_1}{\lambda\mu}
\]
at \(t\). The numerator is quadratic in \(\lambda,\mu\) since \(K_b\)
locally solves for \(U\) as a function of \(z,w\). The total is
independent of the direction by the fixed-cut comparison. Thus the
pure squares cancel in the sum over the roots of \(K_b|_{L_\infty}\).
The summed mixed coefficient is \(-4M_1\), or \(-2\) times the
existing source residue \(\Theta(F_a,G_b)\).
See [the binary first-jet formula](chow_hilbert_symplectic_form.md#1-an-exact-pullback-formula).

## A balanced pair whose individual boundary jets do not vanish

For the binomial quartet, every carrier in the original equation
pencil that avoids the base lines has the form
\(K=\alpha F_0+\beta G_0\), \(\alpha\beta\ne0\), and an independent
mate restricts to a scalar multiple of \(F_0\).
The surface \(V(K)\) is smooth. Its two derivatives in \(x,y\)
would force a singular point to have \(x=y=0\), where
\(zw(\alpha z^2+\beta w^2)\) has simple roots.
The divisors \(x=0\) and \(y=0\) on it are integral by Eisenstein
at \(z\). Each has degree four. Thus a nonzero degree-four section
on \(V(K)\) with divisor supported on \(xy=0\) is a scalar multiple
of \(x^r y^{4-r}\) for some \(0\le r\le4\): the vanishing orders
sum to four, and the quotient by that monomial is a global unit.

On the chart \(x=1\), write \(U=y/x,Z=z/x,W=w/x\). The two identities
on the moving carrier for \(g_r=F_0/(x^r y^{4-r})\) are
\[
 \alpha+\beta U^4=tU(\alpha Z^2+\beta W^2),\qquad
 g_r=U^{r-4}(1-tUZ^2).
\]
Along every section through a boundary point off the crossing and the
base lines, differentiation gives
\[
 \left.\frac{d}{dt}\log g_r\right|_0
   =\frac{U_0}{4}\left(-r Z_0^2+(4-r)\frac{\beta}{\alpha}W_0^2\right).
\]
The right side is independent of the tangent of the section. It
vanishes on the \(w=0\) boundary only for \(r=0\), and on the \(z=0\)
boundary only for \(r=4\). A general plane slice meets both away from
the crossing and base locus, transversely to the boundary. Even if
each point is separately normalized by its constant value, no such
choice of generator frame and ambient degree-four denominator makes
all individual first jets vanish. For the fixed plane cut, the sum
does vanish on each boundary plane: on that plane \(Z_0\) or \(W_0\)
is affine linear in \(U_0\), and the sums of the first three powers
over \(\alpha+\beta U_0^4=0\) are zero.

There is a ramified slice that does give pointwise descent for the same
pair. Take \(z+\lambda w=0\) with \(\lambda\ne0\) general, so
\(K\) cuts a smooth plane quartic there. The slice meets the infinity
fiber at the four points on the crossing, and it avoids the base points.
On this slice \(Z=-\lambda W\) and \(ZW=tU\), so
\[
                 F_0/x^4=1+\lambda t^2 U^2.
\]
This satisfies the pointwise congruence modulo the pullback of \(t^2\),
including at the four ramification points. The crossing changes what is
possible for the same function and the same equations.

For \(g=F_0/x^4\), the moving-cut formula has \(e_P=0\) everywhere,
since \(V(K,x,zw)=V(x,y^4,zw)\) has length four at each endpoint.
Arbitrary admissible motion of the cut leaves its norm unchanged.
The appropriate all-pair question is what the global equations force
on the collective first jet. Full pencil descent, full endpoint
descent and the pointwise unit congruences of this carrier-norm
construction are each stronger requirements.

Independent proof reviews reconstructed the conductor and endpoint
arguments, the weighted Weil reciprocity identity, and the carrier
boundary derivatives. They verified the ramified slice through the
crossing, which is essential to the scope of the pointwise test.
