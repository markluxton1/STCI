# Bounding the next multiplication defect

Work over an algebraically closed field of characteristic zero. Let $C=[s^4:s^3t:st^3:t^4]$ and $X$ be a pure generically curvilinear lci thickening of $C$ of length $m=ab/4$, with $4\le a\le b$. Write $I=\mathcal I_C$, $J=\mathcal I_X$. Use $\mathcal O(d)$ for degree $d$ on the parametrizing line, and ambient twists for sheaves with subscript $X$. The ambient hyperplane restricts to $\mathcal O(4)$.

**Conclusion.** The earlier products bound a fixed divisor of every next jump. Above a certain degree that divisor gives the exact minimum. Below it, an extension class can increase the minimum. This separates a uniform exclusion test from the remaining question about the actual projective embedding.

## 1. The fixed divisor and the moving part

Take the saturated order filtration of $\mathcal O_X$. Its successive lines are $L_i=L^i(D_i)$, where $L=\mathcal O(-w)$ and $D_i$ is the actual zero divisor of the power map. Write $D_0=D_1=0$. Assume the necessary socle condition $T=L_{m-1}=\mathcal O(14-4(a+b))$. The complementary Gorenstein pairings give
$$
D_i+D_{m-1-i}=D_{m-1},\qquad
\deg D_{m-1}=(m-1)w+14-4(a+b).
$$

[Bănică–Forster, Proposition 3.7 and §3.8](https://www.math.lmu.de/~forster/eprints/multip_struct.pdf#page=11) give the embedded extension correspondence. [Djaljapayan, Propositions 2.1 and 2.4](https://hexagonmath.org/pdf/2612.05475v1#page=2) give the divisor identities and the next symbolic jump on a generically smooth integral carrier. Here we vary the next layer while keeping the embedded $X$ fixed. The deductions use these results and the [restricted equation module](https://github.com/markluxton1/STCI/blob/main/research/arguments/one_step_boundary_repair.md). No priority claim is intended.

Let $R=\ker(N_C^\vee\to L)=\mathcal O(w-14)$. The first normal terms of local equations of $X$ span $R(-B)$ for a uniquely determined effective divisor $B$. Equivalently $B$ records the torsion lengths of the ordinary conormal of $C$ in $X$. Put $\beta=\deg B$. There is a rank-two bundle sequence
$$
0\longrightarrow K=L\otimes T(B)
\longrightarrow E=J/IJ\longrightarrow R(-B)\longrightarrow0.
\tag{1}
$$
Indeed $\det E=\det N_C^\vee\otimes T$ by adjunction and finite duality. In local parameters $x,y$ with $y$ lifting $L$, write $F=\alpha x+\alpha' y$ and $G=\gamma x+\gamma' y$ for two generators of $J$. The socle frame is $\alpha\gamma'-\gamma\alpha'$ by the Koszul comparison. Multiplying it by $y$ gives $-\gamma F+\alpha G$. Its image in $K$ has divisor exactly $B$.

Pure generically curvilinear extensions $X^+$ of length $m+1$ correspond to line quotients $E\twoheadrightarrow M$ nonzero on $K$. Locally at the generic point this says the quotient sees $y^m$ in the ideal $(x,y^m)$. The jump of multiplication is therefore
$$
\Delta=D_m(X^+)-D_{m-1}=B+\operatorname{div}(K\to M).
\tag{2}
$$
There is no lci requirement on the extra layer.

Set
$$
A=4a+w-14,\qquad Z=4b+w-14,\qquad H=(A+Z)/2.
$$
After tensoring (1) by $R(-B)^{-1}$, its class is
$\xi\in H^1(\mathcal O(2\beta-2H))$. Let $\rho$ be the smallest degree of an effective divisor $P$ such that the image of $\xi$ in $H^1(\mathcal O(2\beta-2H)(P))$ vanishes. Geometrically, $\rho$ is the least pole degree of a meromorphic splitting.

Then the minimum next jump satisfies
$$
\boxed{\mu(X)=\beta+\rho,\qquad
\beta\le\mu(X)\le\max(\beta,H).}
\tag{3}
$$

To see exactness, the kernel line of a quotient in (2) maps to $R(-B)$ with the same divisor $P$ as $K\to M$, by determinants. It gives a lift of $R(-B-P)$ through (1). Conversely a lift for a minimum-degree killing divisor is already saturated, since saturation would otherwise shrink the divisor. For the bound, if $\beta\ge H$ the extension group vanishes. If $\beta<H$, twist the normalized sequence by $h=H-\beta$. The map $H^0(\mathcal O(h))\to H^1(\mathcal O(-h))$ has source dimension $h+1$ and target dimension $h-1$. Any nonzero element of the kernel gives a killing divisor of degree $h$.

### Precisely what the two values require

For a CI, $E=\mathcal O(-4a)\oplus\mathcal O(-4b)$. Its first symbols in $R(-B)$ are two binary forms of degrees $A-\beta$ and $Z-\beta$ without a common zero. If the smaller equation has nonzero first symbol then $\beta\le A$ and $\mu=A$. Otherwise the second symbol alone generates the line bundle, so $\beta=Z$ and $\mu=Z$. The minimum assertion follows from (2) by taking the kernel to be the first available summand. A line of higher degree cannot map nontrivially to that summand.

In particular, for $a<b$, the larger value can occur **only if $\beta=Z$**, even before assuming a CI, by (3). For $\beta\le A$ the smaller value requires precisely $\rho=A-\beta$. The bounds are necessary without assuming full subcanonicity. The converse from the previous note requires $\omega_X\simeq\mathcal O_X(a+b-4)$ in ambient twists.

## 2. Bounds from the earlier products

At a point $p$ write $d_i=\operatorname{mult}_pD_i$, $\delta_i=d_i-d_{i-1}$. Define
$$
h_j=d_j-\max_{1\le i<j}(d_i+d_{j-i}),\qquad
U_k=\sum_{j=2}^{k}h_j,\qquad
c=\max_{\substack{u,v\ge0\\u+v+1\le m-1}}(d_{u+v+1}-d_u-d_v).
$$
Use zero for an empty sum. Every $h_j$ is nonnegative. It measures what all products of two earlier positive layers together fail to generate in layer $j$. We have
$$
\boxed{c\ \le\ \operatorname{mult}_p B\ \le\
\min\left(U_{m-1},\
U_{\lfloor(m-1)/2\rfloor}+U_{\lfloor m/2\rfloor}\right).}
\tag{4}
$$
The simpler lower bound $\max_i\delta_i$ follows by taking $u=0$. Complementarity makes $\delta_i=\delta_{m-i}$, so this simpler lower bound and the second upper bound need only the first half of the flag. The maximum must be taken pointwise before summing over $C$.

**Lower bound.** Locally choose a generator $F$ whose first symbol has order $r=\operatorname{mult}_p B$, and a companion $G$ generating $J$ with it. On $F=0$ let $J_i'$ denote saturated order at least $i$ along $C$. Then $J_{m+j}'=GJ_j'$ because $G$ cuts out $X$ and is a nonzerodivisor. Indeed the assertion for $j=0$ is purity, and one then divides by $G$ at the generic point. Thus the local defect numbers extend by $d_{m+j}=d_{m-1}+r+d_j$, using the socle identity in §1 for $d_m$. Superadditivity applied to the pair $m-1-u,m-1-v$, followed by complementarity, gives $r\ge d_{u+v+1}-d_u-d_v$. This calculation is local and needs no normality of a carrier.

**Upper bound.** Write $X_i$ for the saturated length-$i$ truncation, $J_i=\mathcal I_{X_i}$ and $B_i$ for its first-symbol divisor, $i\ge2$. Filter the ordinary conormal of $C$ in $X_i$ by the images of the saturated powers. Its free quotient is $L$. The remaining torsion has length $\operatorname{mult}_pB_i$. Its grade $j$ is a quotient of $L_j/\sum_{s=1}^{j-1}L_sL_{j-s}$, of length $h_j$ before the quotient. Hence $\operatorname{mult}_p B_i\le U_{i-1}$.

If $i+j>m$ then $J_iJ_j\subset IJ$. This holds at the generic point in coordinates $(x,y^m)$ and holds everywhere because $J/IJ$ is locally free. The degree-two normal symbol of $IJ$ is divisible by the local equation of $B$. Taking products of the least-vanishing first symbols of $J_i,J_j$ gives $B\le B_i+B_j$. Use the central pair with $i+j=m+1$. This proves (4).

Write $\ell,u$ for the sums over $p$ of the two respective sides of (4). We obtain
$$
\ell\le\mu(X)\le\max(H,u).
$$
In particular $\ell>A$ and $u<Z$ rule out both possibilities when $a<b$. Also $\ell>Z$ suffices for any $a\le b$. When $\ell\ge H$ the minimum is exactly $\beta$.

## 3. An excluded family in unbounded bidegrees

A particularly transparent profile is $d_i=e\lfloor i/r\rfloor$ at a point, with $2\le r<m$ and $r\mid m$. The first positive jump is $e$ and the only nonzero $h_j$ is $h_r=e$. Thus $B$ has coefficient exactly $e$ there, however often this jump repeats. This profile has the local flat lci model
$$
(t^e x-y^r,\ x^{m/r}).
$$
The basis $x^k y^j$ for $k<m/r$, $j<r$ verifies the assertion by substituting $x=y^r/t^e$ generically.

For every even $n\ge8$ put $a=2n,\ b=2n+4,\ m=n(n+2),\ w=7$. Take disjoint effective divisors $P,Q,S$ of degrees $5,9n/2-15,7n/2+11$ on the parametrizing line. Consider
$$
D_i=\lfloor i/2\rfloor P+\lfloor i/n\rfloor Q+
\lfloor 2i/m\rfloor S .
$$
All three denominators divide $m$. This gives complementary duality pointwise and
$$
\deg D_{m-1}
=5(m/2-1)+(9n/2-15)(n+1)+7n/2+11
=7n^2-2n-9,
$$
exactly the required top degree. Nevertheless
$$
A=8n-7,\qquad \beta=\deg(P+Q+S)=8n+1=H,\qquad Z=8n+9.
$$
The next minimum is forced to be the midpoint. Both CI values are impossible. This is a conditional exclusion of a family of profiles. No global projective embedding of the profiles is presumed.

## 4. Why the gluing term cannot just be discarded

The following comparison varies the **formal ambient neighborhood**. It is not a counterexample in $\mathbf P^3$. It keeps the entire polarized thickening fixed and even keeps the ambient neighborhood modulo $I^m$ fixed. It shows why the earlier products alone cannot supply a general contradiction in formal geometry.

Let $n\ge3$ and set
$$
a=2n,\quad b=2n+2,\quad m=n(n+1),\quad w=6,\quad
d=6n-10,\quad \sigma=4n-2.
$$
On the first affine chart of the actual quartic take coordinates $(t,z,tz+x)$ with $y=z-t^3$. The quadric is $x=0$. On the opposite chart write $v,y',x'$ for the analogous coordinates. On the quadric their transition is
$$
v=t^{-1},\qquad y'=-t^{-6}y/P,\qquad P=1+t^{-3}y.
$$
The normal coordinate of the quadric transforms to first order by $x'=t^{-8}x$.

On the first formal chart put $s=t^d P^{n-3}$. This is regular even at $t=0$ by expansion. Define ideals on the two charts by
$$
J_U=(sx-y^n,x^{n+1}),\qquad J_V=(x',(y')^m).
$$
On the overlap, first substitute
$$
x_{\rm std}=x-y^n/s-c(t)y^m
$$
for the quadric coordinate, then apply the actual projective transition. Here $c$ is any Laurent polynomial. This invertible formal change agrees with the actual ambient transition modulo $I^n$. The two charts glue because the first ideal on the overlap is $(x_{\rm std},y^m)$. Varying $c$ fixes both the glued $X$ and its ambient neighborhood modulo $I^m$.

At $0$ the special fiber has length $m$ and the first equation is monic in $y$ up to sign. Together with $x^{n+1}=0$ this gives a free basis over the base parameter. In the generic algebra $x=y^n/s$ has leading coefficient $t^{-d}$. The basis $x^i y^j$ for $i\le n$, $j<n$ is triangular in generic order, so
$$
D_i=d\lfloor i/n\rfloor[0],\qquad B=d[0].
$$
On $X$ the transition is exactly the displayed quadric transition for the longitudinal and surviving normal variables. Use the hyperplane line bundle with transition $t^4P$ on $X$. Adjunction gives full subcanonicity. Indeed after elimination on the overlap the local dualizing frames are represented by the residues of $s^n\,dt\wedge dy/y^m$ and $dv\wedge dy'/(y')^m$. The second relative to the first has factor, up to sign,
$$
t^{6m-8-dn}P^{m-2-n(n-3)}=(t^4P)^\sigma .
$$

In the displayed equation frames the transition of $E$ is, up to constant signs,
$$
\begin{pmatrix}
t^{d+8} & t^{6m+d}c(t)\\
0 & t^{6m-d(n+1)}
\end{pmatrix}.
$$
Indeed $sx-y^n=sx_{\rm std}+scy^m$ and $x^{n+1}$ reduces to $s^{-(n+1)}y^m$ modulo $IJ$. In this frame convention $t^k$ denotes the transition of $\mathcal O(-k)$.

* With $c=0$ the sequence splits and $\mu=d=6n-10$.
* Taking $c=t^{p-6m-d}$ puts $t^p$ in the upper right. For $p=8n$ or $8n+4$ the diagonal exponents are $u=6n-2$ and $v=10n+10$ with $u<p<v$. Subtract $t^{v-p}$ times row one from row two on the first chart, then subtract $t^{u-p}$ times column two from column one on the opposite chart. This gives splitting exponents $p,u+v-p$. The summand of exponent $p$ maps nontrivially to the first-symbol line, as the new first row still has coefficient $t^u$ there. By (2) the minimum is $p-8$.

Thus the **same** earlier multiplication gives minima $6n-10$, $8n-8=A$ and $8n-4=H$. The only change is an ambient transition of order $m$.

### Where the actual projective embedding intervenes

In this example the prefix $X_n$ is $nC$ on the actual quadric. For any actual embedding with this prefix the quadric equation, if it first becomes nonzero in layer $i\ge n$, gives a nonzero section of $L_i(2)$ in ambient twist. That would require
$$
iw-\deg D_i\le8.
$$
Here $iw-\deg D_i=6(i\bmod n)+10\lfloor i/n\rfloor\ge10$ for all $i\ge n$. Thus the quadric would contain the whole $X$. A pure thickening on this smooth quadric is a Cartier multiple of $C$ and has no defects, a contradiction. The formal examples fail precisely this test of the global quadric equation.

The same argument applies to any degree-$e$ surface containing $X_k$. If $iw-\deg D_i>4e$ for every $k\le i<m$, it contains all of $X$. This is one way that an actual early homogeneous equation propagates information beyond the numerical product bounds.

## Appendix. Can identical divisors allow both target values?

Yes in varying smooth formal threefolds. Here is a separate construction. It keeps the graded multiplication fixed while allowing the underlying filtered algebra to vary. It demonstrates a loss of information already at the first-symbol divisor.

### A local ambiguity

Let $t$ be a uniformizer. In $k((t))[z]/z^8$ put $y=t^2z$, $x=t^3 f(z)$, using either
$$
f_1=z^2+z^3+z^5+z^7,\qquad
f_2=z^2+z^3+2z^4+5z^5+14z^6+41z^7 .
$$
The two algebras generated by $x,y$ over $k[[t]]$ have the same defect sequence
$$
(d_0,\ldots,d_7)=(0,0,1,2,3,4,5,5)
$$
and respective first-symbol orders $3$ and $5$.

For verification their defining regular sequences are
$$
\begin{aligned}
F_1&=x^2+3y^3-txy+2t^2y^2-2t^3x,\\
G_1&=y^4-txy^2-t^2y^3-t^4y^2+t^5x,\\
F_2&=x^2+y^3-txy,\\
G_2&=y^4-3txy^2-3t^2y^3+4t^3xy+t^4y^2-t^5x .
\end{aligned}
$$
Substitution gives zero, the special fibers have length eight, and $y$ generates the length-eight generic algebra. The special fiber basis $1,y,x,y^2,xy,y^3,xy^2,xy^3$ therefore lifts to a free basis by Nakayama and the generic rank. To read off the saturated orders, eliminate the earlier powers from the rows $1,z,f,z^2,zf,z^3,z^2f,z^3f$ in order. The successive pivots at orders $0,\ldots,7$ are $(1,1,1,-1,1,-1,-1,-1)$ and $(1,1,1,-1,-1,1,1,1)$. The respective powers of $t$ factored from the rows are $(0,2,3,4,5,6,7,9)$ in both cases. They are nondecreasing, so elimination lifts integrally. Subtract these exponents from $2i$ to obtain $d_i$. The first-symbol orders follow from the linear terms of the equations.

Replacing $y$ in the equations by $u^q$ for $q\ge1$ gives length $8q$ with defect $d_{\lfloor i/q\rfloor}$, by the free basis $1,u,\ldots,u^{q-1}$ over the original algebra. The first-symbol orders stay $3$ and $5$.

### Matching the two target degrees

Use the bidegrees of §3 and $q=m/8$. Use the last local model at eight points. At other distinct points prescribe the following floor profiles, all with coefficient one per point.

| Denominator | Number of points |
|---|---:|
| $2$ | $9$ |
| $n$ | $5n/2-19$ |
| $m/2$ | $11n/2-21$ |

The degree of the top divisor is again $7n^2-2n-9$. The floor profiles contribute $8n-31$ to $\beta$. Choosing the second local model at $j$ of the eight remaining points gives
$$
\beta=8n-31+3(8-j)+5j=8n-7+2j.
$$
Hence $j=0,4,8$ give $A,H,Z$ without any change in the $D_i$.

### Why these choices glue formally

One may work on small affine opens of $\mathbf P^1$ each containing one marked point, together with the unmarked open. The polynomial models above are flat after shrinking about their marked points, by the displayed bases, and are primitive off the marks. On overlaps the surviving parameter can be chosen as the coordinate of $\mathcal O(-7)$, and the other parameter straightened by subtracting its polynomial in the surviving parameter, which begins in order at least two. Glue each marked chart to the unmarked chart and use composition for the remaining transitions. Take the same degree $-7$ transition on the other normal coordinate. This gives a smooth formal ambient with the stipulated conormal splitting.

For clarity, full subcanonicity can be kept in this construction. On each chart choose a functional on the finite flat algebra with values in the top line $T$ which restricts to the identity on its socle and kills $1$. Such choices exist locally since the socle and unit are independent direct summands as base modules. The functional is a perfect Frobenius pairing by the complementary pairings in the saturated flag. On a primitive overlap change the surviving coordinate $u$ by $u+\sum_{i=2}^{m-1}c_i u^i$ so that all its powers $1$ through $m-2$ have zero functional. Solve successively from power $m-2$ downwards. At power $j$ the new coefficient $c_{m-j}$ enters with multiplier $j$ times the functional of $u^{m-1}$, a unit. This change preserves the linear normal transitions and lifts to the formal ambient. The functionals now glue, identifying the algebra's base dual with its tensor product by $T^{-1}$. [Finite duality](https://stacks.math.columbia.edu/tag/0BUK) gives the required dualizing bundle for the polarization pulled back from $\mathcal O(4)$ on the base.

Finally on the primitive overlaps a shear $x\mapsto x+c(t)u^m$ of the straightened normal coordinate changes the off-diagonal entry of (1) by an arbitrary multiple of the kernel frame $u^m$. It fixes the thickening. These changes realize arbitrary Čech corrections to (1) on the cover just described, so we may make (1) split. Formula (3) then gives $\mu=\beta$. Thus the same graded multiplication allows either target or the forbidden midpoint in this formal category.

These last examples have a retraction to the base and are not asserted to have the projective neighborhood of the rational quartic. They separate which information is missing. The divisors do not specify the ordinary conormal torsion, and even that torsion need not specify the global gluing. The fixed projective embedding imposes further constraints on both.

