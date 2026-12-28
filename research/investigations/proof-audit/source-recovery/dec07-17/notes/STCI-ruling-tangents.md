# Does length force special ruling data?

## Scope and answer

Work over an algebraically closed field of characteristic zero. On the blow-up of the rational quartic let $E$ be the exceptional divisor, $Q'$ the strict quadric and $S_Q=Q'\cap E$. On $Q'=\mathbf P^1_x\times\mathbf P^1_y$ the curve $C=S_Q$ has type $(3,1)$ and is the graph of $y=x^3$. On $E$ this section has type $(1,1)$. Let $D\subset E$ be a smooth integral direction curve of type $(d,e)$, distinct from $S_Q$. A tower consists of compatible Cartier divisors $D_h\subset hE$ reducing to $D$. Write $U=D\cap S_Q$ and $Y_h=D_h\cap Q'$. Then $Y_h$ has length $h(d+e)$. For reduced $U$, it consists of one length-$h$ curvilinear scheme at each mark, transverse to $C$ for $h\ge2$.

Length alone does not universally force marks to share ruling fibers or force tangent interpolation failure. In the diagonal family the actual outstanding issue is whether extendability confines the first lifts to a specific small locus. The following calculations describe this locus. They give no assertion of existence of diagonal towers through the required terminal order.

## 1. All-order control without a singleton pair

Fix $e\ge11$, $d=5e+20<7e$ and $c_0=3e+5$. The [actual symbol theorem](https://github.com/markluxton1/STCI/blob/main/research/arguments/normal-geometry/diagonal_and_transverse_contact.md#which-first-normal-symbols-are-actual-equations) realizes every equation of type $(4c_0-7e,e)=(d,e)$ by a surface of degree $c_0$ and normal order $e$. Its strict transform cuts out Cartier lifts on every $hE$. A general symbol gives smooth integral $D$ and general $U$ since restriction to $S_Q$ is onto by $H^1(E,\mathcal O(d-1,e-1))=0$. In particular ruling images can be distinct.

Even with $D$ fixed one can vary all but five chosen tangent directions independently. Add a form of order at least $e+1$ and degree $c_0$. After removing $(e+1)C$ on the quadric, the flag permits arbitrary residuals of type $(2,2e+4)$. Their restrictions to $C$ fill all forms of degree $6e+14=N-6$ where $N=d+e$, by the graph sequence with kernel $\mathcal O(-1,2e+3)$. The slope changes at the marks are these values up to independent nonzero scalars, because $U$ is reduced. Hence any $N-5$ of the slopes can be prescribed even for towers extending to all orders. This does not give a singleton pair or the diagonal class.

## 2. Exact test in the diagonal family

Let $e=d=3v+2$, $v\ge2$, $i=v+1$, $m=e+i$, $N=2e$, $b=2m-1$, and $k=2N-b-2=4v+1$. Assume $U$ reduced with distinct $y$-coordinates. In the one-step test at auxiliary degree $4e-1$, the two evaluations on $Y_2$ have bidegrees $(1,b)$ and $(2,b-1)$. Their simultaneous surjectivity is equivalent to
$$
H^0(Q',\mathcal I_{Y_2}(1,k))=0.
$$
Thus failure of this sufficient continuation test is exactly containment of the marked tangent vectors in a curve linear in $x$ of $y$-degree at most $k$, allowing vertical components.

**Proof.** For the projection $p$ to $y$, evaluate the two linear $x$-coordinates:
$$
0\to V\to\mathcal O_{\mathbf P^1_y}^{2}\to p_*\mathcal O_{Y_2}(1,0)\to0.
$$
The map is onto stalkwise. At a mark either $y$ is a parameter on the double point or a linear $x$-coordinate supplies its nilpotent direction. Distinct ruling images separate the stalks. The bundle splits as $\mathcal O(-\alpha)\oplus\mathcal O(-\beta)$ with $\alpha\le\beta$ and $\alpha+\beta=2N$. The first evaluation fails precisely when $H^1(V(b))\ne0$, equivalently $\beta\ge b+2$, or $\alpha\le k$. The last condition is exactly the displayed incidence.

If the first evaluation succeeds then the cokernel for $(1,b-1)$ has dimension at most one, since $\beta\le b+1$ and $\alpha\le N<b$. Work in affine frames containing all marks. A functional annihilating $(2,b-1)$ would, together with its multiple by $x$, annihilate $(1,b-1)$. A nonzero such functional must therefore be an eigenvector for multiplication by $x$ on the dual. Since the $x$-coordinates are distinct, it is supported on one double point. Already $(1,b-1)$ interpolates an individual double point, a contradiction. This proves the second evaluation automatically succeeds.

## 3. Quantifying the exceptional tangent configurations

Fix the marks. The transverse tangent data have dimension $N$. The locus failing the test has dimension at most $k$, hence codimension at least $N-k=2v+3$.

Indeed write a witness of type $(1,k)$ as a graph times a vertical factor of degree $r$, after removing the entire common factor of the two coefficients. Suppose the vertical part covers $s\le r$ marks. The remaining graph has degree $k-r$ as a map from $y$ to $x$ and passes through $N-s$ specified points. As $N-s>k-r$, these impose at least $k-r+1$ independent linear conditions by interpolation in one coefficient. The family of graphs has dimension at most $k-r$. At the uncovered marks their tangents are forced. Allow the $s$ covered tangents arbitrary. The union in tangent space has dimension at most $k-r+s\le k$. Locations of unmarked vertical components add no tangent choices.

For a fixed diagonal $D$ the actual space of first lifts gives at least $N-5$ independent slope parameters. Indeed $\mathcal O_E(e,e)$ extends to $2E$ by $H^2(\mathcal O_E(-7,1))=0$. Sections lift by $H^1(\mathcal O_E(e-7,e+1))=0$. Corrections of this latter type restrict onto $H^0(S_Q,\mathcal O(2e-6))$ by the divisor sequence. Thus failure has codimension at least $2v-2$ within this affine family of slope data. This estimate need not hold after imposing higher lifts.

## 4. How to test actual long towers

For fixed separated $U$, let $A_h$ be the image in tangent space of towers through level $h$. If $\dim A_h>k$, some such tower passes the test. For an irreducible family whose image has dimension above $k$, a general member passes. A smaller dimension does not establish failure. The exact test is containment in the incidence of Section 2. The obstruction groups for prolongation can be found in the [root-curve tower](https://github.com/markluxton1/STCI/blob/main/research/arguments/spectral/moving_power_and_spectral_roots.md). No claim is made that a general first lift persists.

For an actual diagonal singleton pair, $Y_{3e}$ is the complete intersection of two residual curves of type $(e,3e)$ on $Q'$. They have no common component because the strict intersection is supported on $D$ and $D\ne S_Q$. Their intersection length $6e^2$ exceeds the dimension $(e+1)(3e+1)$ of the section space for $e\ge2$, yet there is a pencil through it. This is definite special behavior of the full trace. It does not by dimension counting imply special first tangents. In fact a witness of type $(1,k)$ would use only $4e$ conditions of contact with each residual, against intersection number $e(k+3)>4e$. Bézout alone does not force a component from this first-order incidence.

**References.** The splitting input is Grothendieck's theorem on vector bundles on the projective line. The [ambient CI bridge](https://github.com/markluxton1/STCI/blob/main/research/results/actual_ci_smooth_root_bridge.md) and the [quadric-flag calculation](https://github.com/markluxton1/STCI/blob/main/research/arguments/equations/global_equation_jets.md) give the background. The incidence calculation and dimension bounds are deductions in this note.
