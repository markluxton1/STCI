# What the two rows remember over a singleton

Let $C=[s^4:s^3t:st^3:t^4]$ in $\mathbf P^3$ over an algebraically closed field of characteristic zero. Suppose $Z=V(F_a,G_b)$ is a proper complete intersection with $Z_{\rm red}=C$, and set $m=ab/4$. The calculation is uniform in $a,b$. Neither equation has to be an eigenform, and no hypothesis on the generic transverse algebra is needed until §4.

Source: December 18–23 note `STCI-comparison-matrices-and-vertical-fibers.md`. Compare [R-0077](../../results/connected_normal_directions.md) and the [local unbounded controls](rees_and_vertical_controls.md#3-unbounded-vertical-fibers-with-fixed-entirely-thick-generic-data). The new bounds depend on the common coefficient order, not just the generic length.

**Question.** If both equations lose their leading normal terms at a point, how much of the intersection can concentrate above it? The answer involves two numbers. One comes from the first nonzero normal coefficients, the other from the entire complete intersection. Their difference has a test involving just one more order.

## 1. Which matrix is intrinsic?

For $I_C=(U,V)$ locally, write
$$
\binom{F}{G}=M\binom{U}{V}.
$$
A row can change by any multiple of $(-V,U)$. The determinant class $\Delta$ in $\mathcal O_Z$ generates $\operatorname{Ann}_{\mathcal O_Z} I_C$, by [Kuhn–Mallory–Thatte–Wickelgren, Lemma 2.1](https://arxiv.org/pdf/2111.06848#page=2) for nested regular sequences of the same length. Its restriction to the reduced curve is zero for $m>1$. The rows on $C$ give the conormal map
$$
\mathcal O_{\mathbf P^1}(-4a)\oplus\mathcal O_{\mathbf P^1}(-4b)
\longrightarrow I_C/I_C^2=\mathcal O_{\mathbf P^1}(-7)^2 .
$$
Higher coefficients of an arbitrary lift of $M$ have no such interpretation on their own. We keep the actual equations.

Put $q=\min(\operatorname{ord}_C F,\operatorname{ord}_C G)$. The order-$q$ symbols $f,g$ are binary forms with coefficients on $C$, possibly with one row identically zero. On $X=\operatorname{Bl}_C\mathbf P^3$ let $E$ be the exceptional divisor, $H$ the hyperplane pullback and $u$ a local equation of $E$. Form
$$
W=V(F/u^q,G/u^q).
$$
Dividing **both** rows by the same power gives the ideal $I_Z\mathcal O_X(qE)$, independent of a local generator change. If the orders differ this retains an exceptional factor in one row. The two divisors meet properly because their common support is inside $E$ and at least one omits $E$ as a component. Thus $W$ is a pure Cohen–Macaulay curve and $W\cap E=V_E(f,g)$.

The balanced normal bundle gives $E=\mathbf P^1_C\times\mathbf P^1_{\rm dir}$, with $H|_E=(4,0)$ and $E|_E=(7,-1)$. Write the cycle as a divisor on $E$,
$$
[W]=\sum_\lambda n_\lambda H_\lambda+\sum_{p\in C}w_p P_p,
\qquad P_p=E_p,\qquad H_\lambda\sim(e_\lambda,h_\lambda),\quad h_\lambda>0.
$$
The $H_\lambda$ are the irreducible families of common directions that dominate $C$. Intersect $(aH-qE)(bH-qE)$ with $H$ and $E$ to obtain
$$
\sum n_\lambda h_\lambda=m-q^2=:\nu,\qquad
\sum n_\lambda e_\lambda+\sum w_p=7m+7q^2-4q(a+b)=:\mu. \tag{1}
$$
These are cycle equalities. The nilpotent scheme $W$ need not lie scheme-theoretically on $E$.

## 2. The next coefficient detects strict excess

At $p$ let $\alpha_p$ be the minimum order in a base parameter $t$ of all coefficients of $f,g$. Equivalently this is the multiplicity of $P_p$ in their gcd. It is positive precisely when $P_p$ occurs in $W$. Fix such a fiber $P$, and abbreviate $\alpha=\alpha_p$.

Near $P$ write
$$
\binom{F/u^q}{G/u^q}
=
\begin{pmatrix} A & B\\ C' & D\end{pmatrix}
\binom{t^\alpha}{u}.
$$
Here $t$ lifts a uniformizer on $C$. On $P$ the first column consists of the divided symbols of degree $q$ and the second of the next coefficients of degree $q+1$ in an adapted coordinate system. The determinant
$$
\Theta_p=(AD-BC')|_P\in H^0(P,\mathcal O_P(2q+1))
$$
is well defined up to the trivializations. Changing lifts can change a column by a multiple of the other. Intrinsically the matrix compares the equations with the local complete intersection $(t^\alpha,u)$.

**Dichotomy.** We have $w_p\ge\alpha$ and
$$
\begin{aligned}
w_p=\alpha &\iff \Theta_p\ne0,\\
w_p>\alpha &\iff \Theta_p\equiv0.
\end{aligned} \tag{2}
$$
In the first case the zero set of $\Theta_p$ is exactly the set of points where the horizontal components meet $P$.

Indeed $W$ contains the subscheme $(t^\alpha,u)$ of generic length $\alpha$ along $P$. Equality of lengths means equality there, equivalently invertibility of the comparison matrix by Nakayama. When lengths agree, the schemes agree everywhere off the horizontal components near $P$. Otherwise their difference there would give a nonzero finite-length subsheaf of $\mathcal O_W$. At a horizontal meeting they cannot agree locally. This proves the zero-set assertion, without assigning individual contact multiplicities to the different horizontal components.

## 3. A bound on the vertical multiplicity

At the generic point of $P$, let $j$ be the least positive integer with $u^j=0$ in $\mathcal O_{W,\eta_P}$. Write $k_i$ for the length over $k(C)$ of the generic horizontal part of
$$
\mathcal I_E^{i-1}\mathcal O_W/\mathcal I_E^i\mathcal O_W .
$$
These are cyclic sheaves up to a twist on the generic direction line. Their lengths are nonincreasing, with $\sum k_i=\nu$. We claim
$$
\boxed{j+2q\ \le\ \sum_{i\ge j}k_i.} \tag{3}
$$

The geometric point is that a section supported on $P$ and killed by its ideal has a prescribed negative degree. To produce such a section we must remove the horizontal components using equations of sufficiently high total degree.

Choose an ambient neighborhood of $p$ on which $U,V$ are regular generators of the curve ideal and $t$ lifts the base uniformizer. Its inverse image retains the whole fiber $P$; shrink to exclude other vertical components. At the generic point of the base the annihilator of layer $i$ on $\mathbf P^1_{k(C)}$ cuts a divisor of degree $k_i$, since the layer is a quotient of a line bundle. Choose its binary equation, clearing denominators and removing the common power of $t$. Lift the coefficients locally from $C$ and evaluate at $U/u,V/u$. This gives a section $B_i$ of $\mathcal O_X(-k_iE)$ which is a unit in local frames at $\eta_P$ and kills layer $i$ generically over $C$.

Set $K=\sum_{i\ge j}k_i$. With $s_E$ the canonical section of $\mathcal O_X(E)$, the product
$$
s_E^{j-1}\prod_{i\ge j,\ k_i>0} B_i
$$
is a section of $\mathcal O_W((j-1-K)E)$. Each factor takes the current horizontal layer into the next, so the product vanishes at every horizontal generic point. It is nonzero at $\eta_P$. Multiply by the largest power of $t$ that preserves this nonvanishing. The result is killed by $t$ and $u$ at every generic point of $W$ in the neighborhood, hence everywhere by purity.

Now the comparison determinant for $P\subset W$ gives
$$
\operatorname{Ann}_{\mathcal O_W} I_P
=\omega_P\otimes\omega_W^{-1}|_P
\simeq\mathcal O_P(-2q-1).
$$
Indeed $K_X|_P$ has degree $-1$, and each divided equation has degree $q$ on $P$. Since $E|_P$ has degree $-1$, the product just constructed gives a nonzero section of $\mathcal O_P(K-j-2q)$. This proves (3).

In particular $k_j>0$, so the earlier $j-1$ layers each have length at least one. Thus $2j\le\nu-2q+1$. At $\eta_P$ each successive $u$-layer is a quotient of $\mathcal O_{W,\eta_P}/u$ of length at most $\alpha$. Summing gives
$$
\boxed{\alpha_p\le w_p\le
\left\lfloor\frac{m-q^2-2q+1}{2}\right\rfloor\alpha_p.} \tag{4}
$$
The assertion is vacuous if there are no vertical fibers. This also explains the role of the coefficient order in the project's [unbounded vertical degenerations](rees_and_vertical_controls.md#3-unbounded-vertical-fibers-with-fixed-entirely-thick-generic-data).

For the strict transforms with individual orders $r,s$, the same proof works with their own $W,\alpha_p,w_p,k_i$, with $\alpha_p$ computed from the respective individual-order symbols. Replace $q^2$ by $rs$ and $2q$ by $r+s$ in (2)–(4), including the degree of $\Theta_p$. Unlike the construction using the common order, this version can depend on the chosen pair of generators.

## 4. When the first matrix has generic rank one

Here $q=1$ and $m>1$. The two linear symbols have a common saturated normal covector $\Lambda$, since independent rows would give $m=1$. Its zero direction traces a graph of bidegree $(e,1)$ in $E$. Near a common zero of the rows, write
$$
F_1=t^\alpha a_0(t)\Lambda,\qquad G_1=t^\alpha b_0(t)\Lambda,
$$
with at least one of $a_0,b_0$ a unit. Let $F_2,G_2$ denote quadratic normal terms in local coordinates. The row combination $a_0G-b_0F$ has no linear normal term. Its quadratic at $p$ is independent of the lifts of $a_0,b_0$ since both first rows vanish at $p$. Put
$$
Q_p=a_0(p)G_2(p)-b_0(p)F_2(p).
$$
Then $\Theta_p=\Lambda_p Q_p$. There is just one horizontal meeting point. A nonzero cubic supported there must be a scalar times $\Lambda_p^3$. Consequently
$$
\boxed{
Q_p=\begin{cases}
c_p\Lambda_p^2,\quad c_p\ne0 & w_p=\alpha_p,\\
0 & w_p>\alpha_p.
\end{cases}} \tag{5}
$$
In ambient terms the cancelled equation has a double plane as tangent cone, or has multiplicity at least three at $p$. The local combination is allowed to vary with $p$ and need not arise from one global change of generators.

Globally let $A=\sum\alpha_p[p]$ and $D=\sum w_p[p]$. The sole graph has coefficient $m-1$, so (1) and (4) give
$$
\deg D=(m-1)(7-e)-4(a+b)+14,\qquad
A\le D\le(\lfloor m/2\rfloor-1)A. \tag{6}
$$
Here $D$ agrees with the top multiplication divisor of the saturated quasiprimitive filtration. Indeed a smooth local auxiliary surface through $C$ whose direction misses the graph at $p$ (shrink the base neighborhood to retain this avoidance) cuts the divided intersection in length $w_p$ there, by proper intersection with the fiber. The [project's residual cycle formula](../residuals/quasiprimitive_residual_cycles.md#residual-intersection-statement) gives the same length as the top defect because the first class of this surface is a unit.

Thus a prescribed pair of first rows determines $\deg D-\deg A$. If it is positive, (5) forces a vanishing cancelled quadratic somewhere on $A$. More precisely with $B=\lfloor m/2\rfloor-1$,
$$
\deg D-\deg A\le(B-1)\sum_{p\in\operatorname{Supp} A,\ Q_p=0}\alpha_p.
$$
If $\deg D=\deg A$, every cancelled quadratic there must be a nonzero square in the specified direction.

## Scope

The [project's connectedness theorem](../../results/connected_normal_directions.md) controls the strict-transform common directions. The project already proves $A\le D$ in generic rank one. The point of the argument here is to compare the two orders pointwise and restrict the next coefficients. It gives necessary conditions. It does not show that the required jets can or cannot be realized simultaneously by two global forms in every degree.
