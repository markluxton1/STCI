# Centered Chow forms, transverse moments and five colliding translates

Work over an algebraically closed field $k$ of characteristic zero. Write $C_{u,v}=[1:r:ur^3:vr^4]$ on the torus and $C=C_{1,1}$. We distinguish collisions of distinct translates in the fixed $\mathbf P^3$ from arbitrary pure schemes of cycle $m[C]$. In a collision each translate parameter may vary along the degeneration, independently of $r$. A **pure limit** means the flat limit itself has no embedded points.

**Results.** On the open torus the missing information in a Chow collision can be retained by the limiting linear span of the products with one factor deleted. In the singleton case this gives a nested sequence of spaces for the successive pure structures. At multiplicity five the Hilbert polynomials of pure collisions, allowing the incoming arrangement to be special, are exactly
$$
\boxed{20n+\chi,\qquad \chi\in\{-55,-46,-45,-43,-42,-39,-38,-37,-36,-35\}.}
$$
Five general translates have $\chi=-35$. The list is a statement about attainable polynomials, not a claim that every scheme with one of them is a translate collision.

## 1. Retaining moments at a collision

We use the paired marks $q=u/v$, $p=1/v$ from *STCI-Centered-Chow.pdf*, §3. The other character is $\eta=u^2/v=q^2/p$. For a translated cycle with multiplicities $n_i$, put
$$
L_i=1-(q_i-1)X-(p_i-1)Y,\qquad K=\prod_i L_i^{n_i}.
$$
The projective Chow form is $\prod_i\operatorname{Ch}(C_i)^{n_i}$. The centered form $K$ and the total multiplicity $m$ also specify this cycle. At a singleton based at $C$, $K=1$ and the projective Chow form is $\operatorname{Ch}(C)^m$. All ordinary Laurent moments $\sum_i n_i q_i^a p_i^b$ equal $m$ there. The first moment $M_1$ is one of these. The distinction between a residue and its Jacobian-weighted trace matters here.

Let $F=k(r)$. For a pure scheme with the given cycle, let $B$ denote its actual transverse algebra over $F$. It is an $m$-dimensional quotient of $F[q^{\pm1},p^{\pm1}]$. Set $a=q-1$, $b=p-1$, $L=1-aX-bY$ in this algebra. Its norm is $K$. Retain the following linear space over $F$:
$$
\mathcal W_B=\{\,K\lambda(L^{-1}):\lambda\in B^\vee\,\}\ \subset F[X,Y]_{\le m-1}.
$$
The norm times the inverse is polynomial of degree at most $m-1$ by Cayley–Hamilton. Dividing by $K$, a unit at the origin, recovers every mixed moment since
$$
[X^iY^j]\lambda(L^{-1})=\binom{i+j}{i}\lambda(a^i b^j).
$$
The monomials span $B$, since the inverses of the units $q,p$ are polynomials in them by finite dimensionality. Thus $\mathcal W_B$ has dimension $m$. A polynomial belongs to the transverse ideal exactly when all the recovered functionals annihilate it. On the singleton this is the ordinary inverse system in binomially rescaled coordinates. The ideal contracts to the entire pure curve by purity, including its two endpoints. Embedded zero-dimensional pieces cannot be recovered by this procedure.

The ordinary trace produces just one member of this space. With $\mathcal E=X\partial_X+Y\partial_Y$ one has
$$
K\operatorname{Tr}_B(L^{-1})=mK-\mathcal E K,
$$
by summing $1/L_i$ with multiplicities. In particular this member becomes the constant $m$ at the singleton. For an actual complete intersection the earlier relative residue formula turns a functional into this trace by inserting the relative Jacobian. The unweighted dualizing functional can still pair nontrivially with the nilpotent layers.

For $m$ distinct translates,
$$
\mathcal W_B=\operatorname{span}\{K/L_1,\ldots,K/L_m\}.
$$
Each generator is precisely the centered product for a forgetful map. When the marks collide, take the limit of the **span** in the Grassmannian. Indeed over a DVR a finite flat transverse algebra has free dual, and the displayed map has rank $m$ on both fibers. Its image is a subbundle and commutes with specialization. Specializing the individual generators first can make them all equal. For example at $m=2$ the difference of the two products divided by the collision parameter recovers the linear form of the tangent direction.

On a singleton all centered denominators are one, and $B\twoheadrightarrow B'$ gives $\mathcal W_{B'}\subseteq\mathcal W_B$. In particular a one-dimensional new layer adds one independent functional modulo the old ones. Multiplication on the algebra corresponds to shifting its moments. This gives a linear description of the extension data that the minimum supporting degree alone loses.

This argument uses the [full Chow fiber description](https://github.com/markluxton1/STCI/blob/main/research/arguments/torus/full_chow_scheme_fibers.md), [joint residue and trace identities](https://github.com/markluxton1/STCI/blob/main/research/arguments/torus/residue_moments_and_joint_spectrum.md), and classical inverse systems, for example [Mourrain, §§2–3](https://arxiv.org/abs/1609.05720). For a Gorenstein algebra a single generator of the dual as a $B$-module suffices together with all its shifts. The full dual formulation also covers non-Gorenstein algebras.

## 2. The missing moment in the fourth-to-fifth lift

Suppose $q$ generates the transverse algebra. The [monogenic description](https://github.com/markluxton1/STCI/blob/main/research/arguments/torus/monogenic_transverse_ideal.md) gives $B=F[T]/P(T)$ with $T=q$ and $\eta=\Lambda_r(T)$ of degree $<m$. Take $\lambda$ to be the coefficient of $T^{m-1}$ in the remainder. For distinct $q_i$,
$$
\lambda(\eta)=\sum_i\frac{\eta_i}{P'(q_i)}
$$
by Lagrange interpolation. On a collision that stays in the cyclic chart this specializes to $[(q-1)^{m-1}]\eta$. More generally $\lambda((q-1)^{m-1-j}\eta)$ reads the $j$th coefficient at a singleton. The weighted expression can survive when the ordinary power sums have lost all variation. If $q$ fails to generate, use a different generator when possible or the full space in §1.

In *STCI-m5-hilbert-polynomials.md*, §5, the quadruples with the same triple have, over $F$,
$$
G^4=0,\quad u=1+2G/r^3,\quad
v=1+(3+r)G/r^3+(r^2+r)G^2/r^4+(2r^2+4r+c)G^3/r^4.
$$
The coefficient of $q-1$ in $\eta$ is $(r-1)/(r+1)$, already nonconstant. At the regular section $r=1$, with $t=q-1$,
$$
\eta=1+\tfrac12t^2+\left(\tfrac14+\tfrac c8\right)t^3\pmod{t^4}.
$$
Consequently the scalar obstruction computed in the earlier frames is
$$
e_X=\tfrac12-5c=\tfrac{21}{2}-40\lambda(\eta)\big|_{r=1}.
$$
This identity is specific to this pencil and these coordinates. It gives an exact connection to its fifth-layer jump. For $c=0$ the moment is $1/4$, while for $c=1/10$ it is $21/80$. The ordinary Chow data is identical. A single specialization at $r=1$ suffices here because only one scalar varies. In general the entire rational dependence on $r$ must be retained.

## 3. The role of translates and the endpoints

Every translate is invariant under $r\mapsto sr$ acting with weights $(0,1,3,4)$ on $\mathbf P^3$. This property survives flat limits. On the torus the algebra of such a limit is extended from a finite $k$-algebra $B_0$ of the marks $(u,v)$. Indeed the ideal is graded by powers of the invertible $r$, so it is generated by weight zero. Conversely any finite $B_0$ gives an invariant pure closure. This explains why the nonconstant pencil in §2 is out of reach of ordinary translate collisions.

Here is a useful direct version of [weight evaluation](https://github.com/markluxton1/STCI/blob/main/research/arguments/torus/sharp_arrangement_generator_degrees.md). Define
$$
F_j(u,v)=\operatorname{span}_k\{u^a v^b: a,b\ge0,\ 3a+4b\le j\}\subset B_0,\qquad
\delta(u,v)=\sum_{j\ge0}(m-\dim F_j).
$$
The opposite marks are $u'=v^2/u^3,\ v'=v^3/u^4$. Then
$$
\boxed{P(n)=4mn+m-\delta(u,v)-\delta(u',v').}
$$
On the first chart the subring $k[r,ur^3,vr^4]$ has degree-$j$ part $r^jF_j$. Thus the cokernel in $B_0[r]$ has length $\delta$. The reversed chart uses parameter $q/r$ and gives the other length. The two larger charts glue to $\mathbf P^1_{B_0}$ and give a finite map to the pure closure, an isomorphism on the torus, with pullback of the hyperplane bundle of degree four. This proves the formula. Equivalently $\delta$ is the sum of the weights at which a basis first appears. The moment space of §1 computes the same dimensions by dual evaluation. For example, five general marks, or the punctual algebra $k[t]/(t^5)$ with $u=1+t$, $v=u^5$, have the first five weight monomials independent at both ends. In the punctual example these are powers of $1+t$ with exponents $0,1,5,2,6$ at one end and $0,7,11,14,18$ at the other, so ordinary interpolation of the binomial coefficients proves independence.

For $m=5$ the first five available weights are $0,3,4,6,7$, so $\delta\ge20$. Five general translates attain equality at both ends. If the incoming sum of endpoint defects is $d_{\rm in}$ and the limiting transverse algebra has sum $d_{\rm out}$, the flat limit has extra length $d_{\rm out}-d_{\rm in}$ over its pure hull, entirely at the endpoints. Indeed the family on the open torus is the product with the finite flat family of marks, and the polynomial is constant in the projective flat family. The limit is pure exactly when the sums agree. Each individual defect can only increase by semicontinuity of the evaluation ranks.

## 4. Exact possibilities for five marks colliding at $(1,1)$

Write $x=u-1,y=v-1$. Translation by constants does not change the weight filtration. The possible pairs of endpoint costs up to reversal are
$$
\{(i,j):20\le i\le j\le22\}
\ \cup\ \{(27,20),(27,21),(30,20),(30,21),(30,30),(40,20)\}.
$$
The two pairs with sum 60 both give $\chi=-55$.

### Upper and lower bounds

First suppose $B_0$ is curvilinear, so $B_0=k[t]/(t^5)$. If $x$ generates, take $t=x$. For $y$ linear in $t$ the weights are $0,3,6,9,12$, giving 30. Otherwise the cost is at most 22. If $y$ has degree two, use $1,x,y,xy,y^2$. For degree three use $1,x,y,x^2,xy$, and for degree four use $1,x,y,x^2,x^3$.

If $x$ does not generate, take $t=y$. Orders $2,3,4,\infty$ of $x$ respectively give the following basis weights, by triangular reduction modulo $t^5$.

| Order | Weights | Cost |
|---|---|---:|
| 2 | $0,3,4,6,7$ | 20 |
| 3 | $0,3,4,7,8$ | 22 |
| 4 | $0,3,4,8,12$ | 27 |
| $\infty$ | $0,4,8,12,16$ | 40 |

For embedding dimension two, the possible Hilbert functions are $(1,2,2)$ and $(1,2,1,1)$. In the first case choose two independent quadratics, so the cost is at most $3+4+7+8=22$. In the second, the degree-two pairing has rank one by associativity. If $x$ is outside its radical, $1,x,y,x^2,x^3$ gives cost at most 22. Otherwise $y^3$ spans the last layer and $x^2,xy$ are multiples of it. The costs are 21 if $x^2\ne0$, 22 if $x^2=0$ and $xy\ne0$, and 27 if both vanish. In the last case $x'=u'-1=2y+y^2-3x$, $y'=v'-1=3y+3y^2+y^3-4x$. The two products $x'^2,x'y'$ span the last two layers, so the opposite cost is 20.

To check the opposite costs in the remaining exceptional cases, let $D,E$ denote the coefficients of the two exterior products of
$$
(1,u,v,u^2,uv),\qquad(1,u,v,u^2,v^2)
$$
in the basis $1,t,\ldots,t^4$. A nonzero $D$ gives 20. When $D=0$ and $E\ne0$, the cost is 21. Primes denote the same products at the opposite end. Direct expansion modulo $t^5$ gives

| Marks | $D'$ | $E'$ |
|---|---|---|
| $u=1+c t^4,\ v=1+t$ | $12c+5$ | $12(3c+2)$ |
| $u=1+t,\ v=1+a t$ | $(a-1)^4 P(a)$ | $2(a-1)^4 Q(a)$ |

Here
$$
\begin{aligned}
P(a)&=5a^6-48a^5+205a^4-470a^3+605a^2-420a+126,\\
Q(a)&=12a^6-115a^5+470a^4-1025a^3+1260a^2-838a+240.
\end{aligned}
$$
Euclidean division gives $\gcd(P,Q)=\gcd(P,P')=1$, where $P'$ here is the derivative, and $P(1)=3$. Thus cost 27 pairs only with 20 or 21, cost 40 with 20, and cost 30 with 20, 21 or, for $u=v$, 30. This proves the bounds.

### All the polynomial values are reached by pure flat limits

The following choices also prove that the two endpoint rank conditions can be met simultaneously. Use the finite free algebra
$$
B_s=k[[s]][t]\big/\prod_{i=1}^5(t-is),\qquad J_s(t)=\prod_{i=1}^4(t-is).
$$
Every row separates the five marks for $s\ne0$ and gives a length-five punctual scheme at $s=0$. A generic parameter in the table may be taken constant. When a special parameter value is indicated, allow the coefficient to depend on $s$ by the simple-root rule just below.

| Marks $(u,v)$ | Generic costs | Special choice at $s=0$ | Resulting costs |
|---|---|---|---|
| $(1+t,1+t+t^2+t^3+c t^4)$ | $(20,20)$ | $c=1$ | $(21,20)$ |
| $(1+t,1+cJ_s)$ | $(22,20)$ | $c=-7/3$ | $(22,21)$ |
| $(1+t,1+t+J_s)$ | $(22,22)$ | | |
| $(1+cJ_s,1+t)$ | $(27,20)$ | $c=-5/12$ | $(27,21)$ |
| $(1+t,1+a t)$ | $(30,20)$ | $P(a)=0$ | $(30,21)$ |
| $(1+t,1+t)$ | $(30,30)$ | | |
| $(1,1+t)$ | $(40,20)$ | | |

For the first row at $s=0$ the products are $D=c-1$, $E=2c-3$, $D'=c+8$, $E'=2c+21$. For the second, $D'=18(3c+7)$ and $E'=48(3c+10)$. In each special column the required vanishing of $D$ or $D'$ is a simple root with the other test $E$ or $E'$ nonzero. The formal implicit function theorem lifts that root to a power series preserving the vanishing. This is a DVR collision, which suffices for the flat-limit assertion.

For rows with $J_s$, the relations $tJ_s=5sJ_s$ and $J_s^2=J_s(5s)J_s$ keep the stated first cost fixed. On the third row four points are on $u=v$ and the fifth is off it. This is preserved by reversal. At the central fiber $v'-u'$ has order four in $u'-1$, so the opposite cost is also 22 throughout. The affine rows keep cost 30 by the powers of $u-1$, and the final row keeps 40 by the powers of $v-1$. All these families therefore give pure limits by §3.

In particular even a collision with the same final Chow form can depend on the incoming arrangement. Five on a common quadric give the Cartier multiple $5C$ of polynomial $20n-55$. If five general translates approach that same transverse algebra, the flat limit has extra length 20. For instance take $u_i=1+is$ and $v_i=u_i+s^5 b_i$ for general constants $b_i$. The interpolation polynomial of the perturbations in $u-1$ has all coefficients divisible by $s$, so the transverse limit is diagonal. For generic $b_i$ the first five weight monomials are independent at both ends on the generic fiber. This can also be seen by taking $v_i=u_i^5$ as a test of nonvanishing for fixed $u_i$ over $k((s))$.

## 5. What to keep for the complete intersection problem

The [sign-symmetry theorem](https://github.com/markluxton1/STCI/blob/main/research/arguments/torus/chow_acm_parity_vanishing.md) in the project says that for a sign-invariant ACM curve with entire cycle a sum of these translates in characteristic zero, $M_1=\sum n_i q_i=0$. A pure translate collision is invariant under the entire longitudinal torus, and at a singleton $M_1=m$. Consequently this special class cannot contain a singleton complete intersection. The argument does not apply to an arbitrary thickening merely because its cycle is invariant.

The useful comparison object for arbitrary pure schemes is the family of moment spaces $\mathcal W_B$ over $k(r)$. Fixed translate collisions give constant spaces. In the general case the space can vary with $r$, and sign symmetry amounts to its equality at $r$ and $-r$ as rational subspaces in these transverse coordinates. The [marked apolar realization criterion](https://github.com/markluxton1/STCI/blob/main/research/arguments/torus/marked_apolar_realization.md) is a separate test for whether a dual generator comes from an appropriate global dualizing section and satisfies the central conditions. An arbitrary generic moment functional need not do so.

