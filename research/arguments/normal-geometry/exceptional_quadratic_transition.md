# The next exceptional bundle depends on the quadratic embedding

Let \(C\) be a smooth curve in a smooth threefold \(X\), and use the convention that \(\mathbf P(N)\) parametrizes lines in \(N=N_{C/X}\). A subline \(L\subset N\), with locally free quotient \(M=N/L\), determines a section \(B\subset E=\mathbf P(N)\) of the exceptional surface in \(X_1=\operatorname{Bl}_C X\). Then
\[
0\longrightarrow M\otimes L^{-1}\longrightarrow N_{B/X_1}
\longrightarrow L\longrightarrow0.
\tag{1}
\]
The extension is determined by the quadratic embedding transition along the chosen direction, not by \(N\) and \(L\) alone. In fact, for fixed line bundles \(L,M\) on \(C\), every class in \(H^1(C,M\otimes L^{-2})\) occurs in (1) for a smooth threefold with first normal bundle \(L\oplus M\) and its distinguished line \(L\).

## Exact transition and realization

The two outer terms of (1) are the relative tangent line of \(\mathbf P(N)\) along \(B\), and the tautological line \(N_{E/X_1}|_B\), respectively. For the extension, choose adapted regular normal parameters \(u_i,v_i\), with \(L\) the \(u_i\)-direction. The following matrices act on the **values of normal vectors**, not on conormal frame generators. On overlaps, the relevant coefficients, restricted to \(C\), are
\[
u_j=g_{ij}u_i+a_{ij}v_i+\text{terms of order at least two},\qquad
v_j=h_{ij}v_i+c_{ij}u_i^2+\text{other terms of order at least two}.
\]
There is no linear \(u_i\) term in \(v_j\), and “other terms” excludes \(u_i^2\). The expansions can be read in completed local charts; restrictions of the coefficients to \(C\) suffice. On \(X_1\) put \(\eta_i=v_i/u_i\). The section \(B\) is \(u_i=\eta_i=0\), and its normal coordinate transition is
\[
u_j=g_{ij}u_i,\qquad
\eta_j=(h_{ij}/g_{ij})\eta_i+(c_{ij}/g_{ij})u_i
\quad\bmod (u_i,\eta_i)^2.
\tag{2}
\]
Indeed terms \(a_{ij}v_i\) and the quadratic correction to \(u_j\) affect \(u_j\) only at second order along \(B\), and affect \(\eta_j\) only at second order after canceling \(u_i\). This identifies the extension class in \(\operatorname{Ext}^1(L,M\otimes L^{-1})\). For instance, in the output chart's frames the off-diagonal Čech coefficient is \(c_{ij}/g_{ij}^2\).

For realization take local copies of a trivial affine plane over an open cover of \(C\), and glue with
\[
u_j=g_{ij}u_i,\qquad v_j=h_{ij}v_i+c_{ij}u_i^2.
\]
Here \(g_{ij},h_{ij}\) are the component transition functions of \(L,M\). Given a Čech cocycle \(\chi_{ij}\) for \(M\otimes L^{-2}\), expressed in the output frames, put \(c_{ij}=g_{ij}^{2}\chi_{ij}\). The resulting composition condition is \(c_{ik}=h_{jk}c_{ij}+c_{jk}g_{ij}^2\), precisely the cocycle equation. The gluing gives a smooth affine-plane fibration (locally trivial with polynomial transition maps) with the zero section. Its linear transition is independent of \(\chi\), but (2) realizes \(\chi\) as the next extension.

Already over \(C=\mathbf P^1\), set \(L=M=\mathcal O(2)\). Zero and nonzero classes in \(H^1(\mathcal O(-2))\) give \(\mathcal O\oplus\mathcal O(2)\) and \(\mathcal O(1)^{\oplus2}\), respectively; the latter is the nonsplit Euler sequence. Thus the same first \(E\simeq\mathbf P^1\times\mathbf P^1\) and the same constant section can have \(\mathbb F_2\) or \(\mathbb F_0\) as the next exceptional ruled surface.

## Scope and relation to the fixed quartic

This gives the exact datum that first exceptional-bundle geometry omits. It strengthens the [successive ruled-surface comparison](formal-normal-intersection.md#successive-ruled-exceptional-surfaces-a-concrete-open-comparison) by showing that a recursion carrying only \(N\) and \(L\) cannot in general recover the next surface, even for smooth sections. For the fixed quartic, the ambient embedding is already specified; the extension is not a free variable. The [constant-section calculation in R-0077](../../results/connected_normal_directions.md#the-normal-bundle-of-a-constant-section) computes its actual quadratic transition. See also the [Stacks Project, exceptional divisor convention](https://stacks.math.columbia.edu/tag/0FUT). The gluing models above do not realize an intersection in the specified projective ambient space, supply global surface sections, or control which of the possible normal lines the actual equations choose. Multisections may require different treatment; no assertion about them is made here.
