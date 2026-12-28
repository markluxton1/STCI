# Five points on the exceptional line

## Setting and scope

Work in characteristic zero. Keep the endpoints and translate labels ordered. In coordinates $[z:X:Y:w]$ put
$$
 C_{u,v}=[s^4:s^3t:u st^3:v t^4],\quad
 q=u/v,\quad \eta=u^2/v,\quad \alpha=v^2/u^3,\quad\beta=v^3/u^4 .
$$
The diagonal torus $T=\mathbf G_m^2$ multiplies all position pairs $(u,v)$ by the same pair. The original open excludes equal values of any of $u,\alpha,q,\eta$ on a pair. We keep the quartic incidence divisors as a separate decision.

The calculations below treat reduced unions of at most three distinct translates in the position torus. We distinguish the Hilbert polynomial, the dimensions of equations in every degree, and the separate problem of constructing a boundary quotient.

## 1. The five markings reconstruct the triple

Write $Q=XY-zw$. Normalize the first position to $(1,1)$. At three distinct translates on the same quadric, the three positions are $(1,1),(r,r),(s,s)$ with $r,s\ne0,1$ and $r\ne s$. The two normal coordinates are $x=q_2-1$ and $y=q_3-1$. Write $\lambda=y/x$ on the exceptional line of the blowup of $x=y=0$.

| Mark on the exceptional line | Geometric source | Original point under the identification below |
|---|---|---|
| $1$ | $q_2=q_3$ | $1$ |
| $0$ | $q_1=q_3$ | $r$ |
| $\infty$ | $q_1=q_2$ | $s$ |
| $A=(s-1)/(r-1)$ | Three positive-sign quartic branches | $\infty$ |
| $B=(s^{-1}-1)/(r^{-1}-1)$ | Three negative-sign quartic branches | $0$ |

All five are distinct. Each pair coincidence labels the omitted translate. The fractional linear map
$$
 f(t)=\frac{s-1}{r-1}\frac{t-r}{t-s}
$$
realizes every row. In particular the two quartic points recover the two anchors. The inverse formulas are
$$
 s=\frac{A-1}{B-1},\qquad r=\frac{B}{A}\frac{A-1}{B-1}.
$$
They give an isomorphism on the distinct open. If only the two quartic labels are lost, the ambiguity is simultaneous inversion. An entirely unmarked five-point set also loses which points were the three translates.

### Which boundary is recovered?

With $r,s$ as coordinates the three pair maps retain $r,s,s/r$. Their closure is the blowup of $(\mathbf P^1)^2$ at $(0,0)$ and $(\infty,\infty)$, the two base points of $s/r$. The two quartic marks supply exactly the two other four-point cross-ratios. These are the maps forgetting one anchor at a time. Together the five maps embed the stable five-pointed space by [Giansiracusa–Gillam, Theorem 1.3](https://arxiv.org/pdf/1103.4661). In the same coordinates the stable closure adds the blowup of $(1,1)$. Indeed $A$ has its remaining indeterminacy there, and $B=(r/s)A$ has the same local base ideal. Its other base point $(0,0)$ and that of $A$ at infinity were already resolved.

For $r=1+t,\ s=1+ct$ with $c\ne0,1$, all three ratios tend to one. Both quartic marks tend to $c$. The stable curve has a component carrying the three translate marks and their attachment, and a second component carrying the two anchors. The parameter $c$ survives on the first component. Thus even along this one stratum the three pair limits do not recover its full stable boundary.

This extra blowup of the **base of triples** differs from the next two blowups in the **normal directions** to that base.

**How this sits in the original log canonical model.** For the four pair comparisons, the open stratum of the exceptional divisor of three equal $q$ values is $M_{0,5}\times M_{0,4}$. Its first factor specifies the distinct positions with the two anchors. Its second is the independent direction $\lambda$ away from $0,1,\infty$. To check that this is the entire open stratum, give the three $q$ differences weight one and all other graph coordinates weight zero. The leading positions satisfy $q_i=1$ after normalization. The three nonzero leading differences have one linear relation and are taken up to common scaling. All other comparisons are nonzero exactly for the distinct positions above.

In the original hübsch model, adjunction on a closed stratum gives its log canonical compactification. Hence the closure of this stratum is $\overline M_{0,5}\times\overline M_{0,4}$, since the product has ample log divisor and the log canonical model is unique. Here we use [Hacking–Keel–Tevelev, Theorems 1.11 and 9.1](https://arxiv.org/pdf/math/0702505), and the four-comparison log model. The two sections extend as the graphs of the two anchor-forgetting maps, followed by the chosen ordering of the remaining four points. They intersect on the boundary. This argument pertains to the original log canonical model before introducing any quartic divisor as boundary.

## 2. What blowing up the quartic points does

For $\epsilon=\pm1$ and $d=0,1,2$, write
$$
 D_{\epsilon,d}=\det(1,q_i,q_i^d\eta_i^\epsilon)_{i=1}^3 .
$$
The entries in parentheses form row $i$. Put $h_i=\eta_i^\epsilon$ and $L=(h_3-1)/(h_2-1)$. The equation on the chart of the first blowup, after dividing by $x$, is
$$
 (1+x\lambda)^d h_3-1-\lambda\big((1+x)^d h_2-1\big)=0 .
$$
At $x=0$ the three branches meet at $\lambda=L$. All three are smooth there. There are two disjoint such sections over the locus of distinct translates on one quadric. In the fourfold the centers are surfaces. They are points on a transverse surface slice.

Blow up $(x,\lambda-L)$ on each section. Use the coordinate
$$
 \mu_\epsilon=\frac{\lambda-L}{xL(L-1)}.
$$
Subtract the varying $L$ when the $\eta_i$ vary. To first order the strict equation before this second blowup is
$$
 -(h_2-1)(\lambda-L)+d x L(h_3-h_2)=0 .
$$
Since $h_3-h_2=(L-1)(h_2-1)$, the new line meets the branches at $\mu_\epsilon=0,1,2$ and the old exceptional at $\infty$. On the transverse surface the central line has self-intersection $-3$ and the two new lines have self-intersection $-1$ each.

| New component | $0$ | $1$ | $2$ | $\infty$ |
|---|---|---|---|---|
| Over $A$ | $QX^2$ | $QXw$ | $Qw^2$ | Attachment |
| Over $B$ | $QY^2$ | $QzY$ | $Qz^2$ | Attachment |

Each entry names the limiting equation line along the indicated divisor. An arc with the same second jet can still leave that divisor at higher order. The construction separates the branches, without claiming that a jet forces a quartic to exist along an arc.

Both new four-pointed lines have constant cross-ratio. The varying five-pointed central line carries the moduli of the three positions. When the direction itself avoids all five marks it amounts to specifying a sixth marked point on that line.

### Which of these blowups does the log divisor retain?

Count $k$ of the three quartic branches at a section as actual boundary, in addition to the original pair comparisons. If we make the second blowup, adjunction gives
$$
 (K+\partial)\cdot E_\epsilon=-2+(1+k)=k-1 .
$$

| $k$ | Degree | Local consequence |
|---:|---:|---|
| 0 | $-1$ | The blowup is unnecessary for this boundary. |
| 1 | 0 | The one branch already crosses the original exceptional transversely. |
| 2 | 1 | Separating the branches gives a stable three-pointed line. |
| 3 | 2 | The new four-pointed line is stable. |

With one quartic from each sign the first exceptional already has five boundary points, hence degree three. With all six the two blowups give degrees $3,2,2$ on the three components. Around the distinct common-quadric stratum all crossings are then simple normal crossings. At other boundary strata the sections can meet, for example $A=B$ in the simultaneous collision above. The calculation proves local positivity only.

## 3. Which quotient is being used?

As long as the labels lie in $T$, including the finite comparison loci, we have the exact splitting
$$
 (p_1,\ldots,p_m)\longleftrightarrow
 (p_1,p_2/p_1,\ldots,p_m/p_1).
$$
The action is free on the first factor. Each invariant center is the product of $T$ with its normalized center. All the finite blowups above descend by [flat base change for blowups](https://stacks.math.columbia.edu/tag/01OF). Keeping the first factor also recovers the actual embedded position in the chosen projective frame.

When the positions can reach the toric boundary, the existing ratio models compactify the open quotient. They do not provide a pointwise geometric quotient of a product of complete toric surfaces. If a cocharacter lies inside a maximal cone, translating every position along it sends all positions to the same toric fixed point for arbitrary fixed ratios. Those limiting positions cannot determine the ratios.

Let $S_8$ be the toric surface with rays through $\pm(0,1),\pm(1,1),\pm(2,3),\pm(1,2)$ in the original position lattice. For a chosen compactified ratio model $B_m$ carrying all pair maps to $S_8$, one precise comparison is to take the joint closure of the absolute positions and the point of $B_m$ inside $S_8^m\times B_m$. Its projection to $B_m$ has a section for each choice of normalized label, by the extended pair maps. Any invariant morphism from the joint closure to a separated variety factors through this projection. Compose with one section and check equality on the dense open. This gives the categorical property for separated targets. Its fibers can contain many orbits. No conclusion about a flat family of embedded curves at toric infinity follows from that property.

### The normalized toric Chow quotient is a different test

For the bare toric surface $S_8$ with fan of the four character kernels, [Di Rocco–Schaffler, §3, Lemmas 3.5 and 5.1](https://arxiv.org/pdf/2110.04842) describe the fan of the normalized diagonal Chow quotient. For two labels it is the common refinement of the fan and its negative, hence the original fan. The interior blowup at the identity comes from the arrangement.

For three labels there are extra walls. In the integral weight basis $(\nu q,\nu\eta)$ the fan has the axes and diagonals. Take translated fan centers
$$
 (0,0),\quad(3,1),\quad(2,3+\varepsilon),\qquad |\varepsilon|<1/2 .
$$
All pair differences keep their signs against the four kernels. Yet the upward ray from the first center, leftward ray from the second, and southwest diagonal from the third meet at $(0,1)$ exactly for $\varepsilon=0$. The translated fan subdivision therefore changes. One can use the negatives of these centers for the valuation convention of that paper. It follows that the pairwise sign fan misses a Chow wall. This example concerns the position fan alone, before further arrangement or equation blowups.

## 4. Which divisors are needed for the embedded geometry?

We ask that **every nonempty subunion** of at most three distinct torus labels have the generic invariant in question. This makes the tests compatible with deletion. Repeated supports and nonreduced curves are outside this classification.

| Condition on the removed locus | Geometric change |
|---|---|
| $u_i=u_j$ | Pair contact at zero increases from three to four. The pair shares the endpoint cubic $z^2Y=u_iX^3$. |
| $\alpha_i=\alpha_j$ | Pair contact at infinity increases from three to four. The pair shares $w^2X=\alpha_i Y^3$. |
| $q_i=q_j$ | The two curves have the same quadric $XY=q_i zw$. |
| $\eta_i=\eta_j$ | The two curves have the same ruled cubic $zY^2=\eta_i X^2w$, with double line $X=Y=0$. |
| $D_{-,2}=0$ | Collinearity in $[1:u:v]$ raises the triple defect at zero by two, assuming distinct $u_i$. |
| $D_{+,2}=0$ | Collinearity in $[1:\alpha:\beta]$ gives the same jump at infinity, assuming distinct $\alpha_i$. |
| $D_{\pm,0}=0$ or $D_{\pm,1}=0$ | The other four quartic weight spaces acquire equations. They impose no extra endpoint defect by themselves. |
| Opposite $q$ or $\eta$ values | Incidence changes in the third-label fiber. Neither forces an additional rank loss on the otherwise generic locus. |
| Equal $v$ or equal $\beta$ | The corresponding endpoint quartic for the pair is binomial. The dimension of that space need not change. |

**Generic Hilbert polynomial.** Exclude the two endpoint pair equalities, and for three labels also the two $d=2$ determinants. These are necessary and sufficient. The [endpoint evaluations](https://github.com/markluxton1/STCI/blob/main/research/arguments/torus/marked_chow_endpoint_incidence.md#2-three-markings-the-cusp-appears-intrinsically) have jump orders $0,3$ for pairs and $0,3,4$ for triples on the generic locus. With the first coordinates distinct, a collinear triple has jumps $0,3,6$. This proves the criterion. Special loci can still be retained in a family of a fixed generic polynomial by allowing embedded structure where such an extension exists.

**Generic Hilbert function in every degree.** Exclude all four pair equalities, and for three labels also the six quartic determinants. There is no further test in higher degree. The [homogeneous weight table](https://github.com/markluxton1/STCI/blob/main/research/arguments/torus/quartic_three_support_vanishing.md#quartic-weight-spaces) proves the assertion through degree four. In degree two the repeated block tests $q$. In degree three the further tests are $u,\eta,\alpha$. In degree four all seven three-column blocks have full rank on pairs since each contains two columns whose ratio is $q$ or its inverse. On triples the central block is Vandermonde in $q$, and the other six test exactly the displayed determinants. A rank loss in any block lowers the total rank because the generic rank is maximal in every block.

For the higher degrees, take weights $(0,1,3,4)$ and reverse the endpoints to reduce to weight $j\le 2n$ in degree $n$. Weights below four have one column or the pair $1,u$, with the corresponding reversed test at infinity. For $n\ge6$ and $4\le j\le2n$, the block contains a monomial multiple of the full-rank quartic block $1,u,v$. Indeed $j-4$ lies in $[0,4(n-4)]$ and degree $n-4\ge2$ realizes every integer weight in this interval. This holds in degree two by inspection and propagates by multiplying by $z$ and $w$. The monomial rescales the evaluation rows by nonzero factors. For $n=5$ the weight-four block covers $4,5,7,8$. The remaining $6,9,10$ use the weight-six quartic block multiplied by $z,Y,w$ respectively. This completes the proof.

This test keeps dimensions constant, hence kernels of the evaluation matrices are bundles on that open. It does not determine which quartic lifts through a boundary point, or which equations form a complete intersection. The fixed-graded-rank moduli framework is [Haiman–Sturmfels, Theorem 1.1](https://arxiv.org/pdf/math/0201271).

**Choice of boundary.** Starting from the four pair comparisons, the two endpoint determinants are the smallest additional deletion for the generic reduced Hilbert polynomials. They already supply the two quartic marks on the exceptional line. Use the other four as labeled incidence loci unless one also wants the generic homogeneous ranks in every degree. This is a local recommendation for the stated objective. Global schönness, flatness of compactified deletions after these new removals, and compatibility with a chosen quotient at infinity require their own checks.

