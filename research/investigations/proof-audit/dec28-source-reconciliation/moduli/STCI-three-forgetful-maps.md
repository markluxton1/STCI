# Three forgetful maps and the two negative levels

Work in characteristic zero with ordered translates modulo simultaneous translation. All position pairs below use the original $(u,v)$ coordinates. Put
$$
 q=u/v,\qquad \eta=u^2/v,\qquad \alpha=v^2/u^3,\qquad
 e=(1,1),\quad \delta=(1,-1).
$$
Let $F$ exclude the identity levels of $q,\eta,u,\alpha$ in the two-dimensional torus $T$. Write $F^\pm$ for the smaller open also excluding $q=-1,\eta=-1$. Let $S$ be the smooth toric surface with rays $\pm(0,1),\pm(1,1),\pm(2,3),\pm(1,2)$.

## 1. One open construction, two boundary questions

Choose either pair open $U$. Set $a=p_2/p_1$, $b=p_3/p_1$. Add one torus factor and delete the comparisons to each retained label:
$$
 X(U)=\{(a,b)\in U\times T:b\in U,\ b/a\in U\}.
$$
The three forgetful maps $a,b,c=b/a$ give a closed immersion in $U^3$, cut out by $b=ac$. This description introduces no new choices. If the same smaller target is required for each deletion, both additional levels must be excluded on all three pairs.

For a proper pair model $B$, the only integral compactification of this open jointly embedded by those three maps is its schematic closure $Y_B\subset B^3$. That closure is flat over each factor for both pair models below. Its boundary fails the schön condition. The log canonical compactification retains extra directions that the three maps contract.

## 2. The pair surface and the new obstructions

The two smooth hübsch pair surfaces are
$$
 B_0=\operatorname{Bl}_e S,\qquad B_\pm=\operatorname{Bl}_{e,\delta}S .
$$
Here is the complete list of finite vertices for the enlarged arrangement.

| $(u,v)$ | $(q,\eta)$ | Branches |
|---|---|---|
| $(1,1)$ | $(1,1)$ | $u=1,\alpha=1,q=1,\eta=1$ |
| $(1,-1)$ | $(-1,-1)$ | $u=1,\alpha=1,q=-1,\eta=-1$ |
| $(-1,1)$ | $(-1,1)$ | $q=-1,\eta=1$ |
| $(-1,-1)$ | $(1,-1)$ | $q=1,\eta=-1$ |

The directions at each multiple point are distinct. On the graph of the six differences the two coordinate blowups for the quadruple points restrict to the two ordinary point blowups. In a toric chart at infinity divide each difference by its leading monomial. Each character kernel meets its matching toric boundary transversely, with distinct levels at distinct points. Thus the graph closure is transverse to the toric strata. Every boundary curve is rational with at least three punctures, including four on the exceptional line over $\delta$. The open has no positive-dimensional torus stabilizer. This proves log ampleness by [Luxton–Qu, Theorem 2.14](https://arxiv.org/pdf/0902.2009).

**The triple obstruction.** For either new double vertex $v=(-1,\pm1)$ take $a=b=v$, $c=e$. On each of the first two pairs the active comparisons are the two signed levels of $q,\eta$. The third pair has all four identity levels. In logarithmic tangent coordinates $A,B$ near the two copies of $v$, the eight linear forms consist of
$$
 A_q,\ A_\eta,\ B_q,\ B_\eta,\quad
 (B-A)_q,\ (B-A)_\eta,\ (B-A)_\eta-(B-A)_q,\ (B-A)_q+(B-A)_\eta.
$$
Their rank is four. They form a connected arrangement because the two triangles of differences are linked by the four forms on $B-A$. At equal positive order these eight entries give a forced tropical ray. Indeed a two-sided perturbation would require both maximum and minimum to be attained twice in each linear triple relation, so the three orders in each such relation remain equal. Inactive differences and position weights stay zero by the character graph equations.

The associated boundary divisor has dimension three. Its general point records a tangent direction in $\mathbf P^3$ off the eight hyperplanes. It maps to the single point $v$ of the pair surface. The expected fiber dimension is two. This proves nonflatness for any intrinsic tropical compactification with this target. In particular refining only the source cannot help.

The enlarged three-label open is still hübsch. The initial-scheme argument for character differences applies also to $\chi-\lambda$ for constant nonzero $\lambda$. At zero character weight an active difference imposes a translate of a kernel. Formal logarithms at a solution yield the same linear tangent equations, up to nonzero scalars. The initial schemes are products of opens in disjoint torus cosets and linear initial spaces. On the fan of character signs and maximum-weight bases of the active rows, the cone dimension and the dimension of the connected stabilizer of an initial component both equal the dimension of the common kernel of the zero-weight characters plus the number of components of the initial matroid. Hence the strata have no residual torus stabilizer. See [Helm–Katz in Proposition 9.8](https://arxiv.org/pdf/1508.01179) and [Luxton–Qu, Theorems 1.5 and 2.14](https://arxiv.org/pdf/0902.2009).

For fixed $a\in F^\pm$ the third-label fiber deletes the two copies of this six-curve arrangement based at $e$ and $a$. A new triple intersection requires one copy to hit a vertex of the other. The table shows that the new incidence walls are $u(a)=-1$ and $\alpha(a)=-1$. They are disjoint in $F^\pm$. This incidence change is compatible with smoothness of the open projection.

### Why continuing to delete levels cannot finish the job

There is an exact check on the position torus. The homomorphism
$$
\phi(u,v)=(u^2/v^2,u/v^2)
$$
satisfies $(q,\eta,u,\alpha)\circ\phi=(u,\alpha^{-1},q^2,\eta^{-2})$ and $\phi^2(u,v)=(u^2,v^2)$. Thus $F^\pm=\phi^{-1}(F)$ and $X(F^\pm)=(\phi\times\phi)^{-1}X(F)$. The old double point has two preimages. This finite étale comparison concerns the tori only.

More generally, no finite addition of constant levels in these same four directions, applied to all pairs, gives flat intrinsic tropical projections to the log canonical pair surface. Every remaining ordinary double $v$ gives the same obstruction with $a=b=v$, $c=e$, using its two independent characters. To eliminate all doubles, any excluded $q$ or $\eta$ level of order $2^n$ must meet the other coordinate's identity level on a deleted $u$ or $\alpha$ level of order $2^n$. Intersect that latter level with the other diagonal character's identity level. Since $u=\eta/q$ and $\alpha=1/(q\eta)$, both $q$ and $\eta$ there have order $2^{n+1}$. A further level of that order is forced. Start at order two. This obstruction concerns only the four fixed directions and canonical targets.

## 3. Flatness of the literal three-map closure

This is a separate calculation. It works for $B_0$ and $B_\pm$, and also for the original open with $\delta$ blown up by hand.

First take $W=\overline{\{b=ac\}}\subset S^3$. Its normalization has the common fan of the three position valuations. By [Di Rocco–Schaffler, Lemma 5.1 and Proposition 3.8](https://arxiv.org/pdf/2110.04842) it maps flatly to each copy of $S$ because the fan is centrally symmetric and the surface is smooth.

**Why normalization changes nothing here.** In the lattice basis $q,\eta$, each maximal cone of $S$ has one axial and one diagonal primitive generator. For chart cones $\sigma,\tau,\gamma$ on $a,c,b$, a pair of lattice exponents $(x,y)$ belongs to the image monoid exactly when
$$
 P=\gamma^\vee\cap(x-\sigma^\vee)\cap(y-\tau^\vee)
$$
contains a lattice point. Membership in its saturation asks only that $P$ be nonempty. A nonempty $P$ has a vertex since it lies in a pointed cone. A nonintegral vertex has both coordinates half-integral and comes from two independent diagonal bounds. There are only three diagonal inequalities, so at least one of the two diagonal directions has no opposing bound. Move inward for that direction by a half-step in each coordinate, preserving the other diagonal. Integral axial bounds are respected, and the result is integral. This proves saturation on every chart and hence normality of the literal closure.

Base change $W$ along $B\to S$ on the retained factor $a$. Near $b\in T$ this is $B_a\times T_b$ since $c=b/a$ extends by inversion and torus translation. The same holds with $b,c$ exchanged. Pulling back the two remaining blowups gives ordinary point blowups on each surface fiber except when their centers coincide. At a coincidence the fiber has local equations
$$
 xv=yu,\qquad xs=yr
 \quad\text{in }\mathbf A^2_{x,y}\times\mathbf P^1_{[u:v]}\times\mathbf P^1_{[r:s]} .
$$
Its two components are the blowup of the plane and a copy of $\mathbf P^1\times\mathbf P^1$ meeting along the exceptional diagonal. The two equations have codimension two in every affected fiber and in the total smooth chart. Thus the source there is Cohen–Macaulay, with constant relative dimension two, and [miracle flatness](https://stacks.math.columbia.edu/tag/00R4) applies. Elsewhere flatness follows from the toric family or the single blowup chart. The generic fiber is integral with the designated open dense. Flatness over the integral base therefore identifies this entire pullback with the schematic closure $Y_B$. The proof applies to all three projections.

**What the closure forgets.** At three equal $q$ values with the other characters general, write $x=q(a)-1$, $y=q(b)-1$. The boundary transverse to this smooth center is $xy(y-x)=0$. Blowing up the codimension-two center gives discrepancy $1-3=-2$. Consequently the pair fails log canonicity and cannot be schön. Taking $x=t,y=\lambda t$ for $\lambda\ne0,1$ fixes the three pair limits and varies the exceptional direction $[1:\lambda]$. This failure persists with either choice of levels. It occurs before any actual collision of translates.

