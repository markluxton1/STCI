# Two endpoint quartics and flat forgetful maps

**Result.** For the ordered three-label open below, no hübsch compactification admits even one flat forgetful morphism to a separated compactification of the corresponding two-label open. This includes arbitrary changes to the pair surface alone. For the original pair surface the obstruction applies to every intrinsic tropical compactification of the source.

The proof is local over the opposite pair. A separate calculation at infinity explains why the previous blowup of that pair alone is now insufficient. Neither calculation decides whether the three-label open is hübsch by itself.

## 1. The open and its quotient

Use an algebraically closed field of characteristic zero with trivial valuation. For a translate $C_{u,v}=[s^4:s^3t:u st^3:v t^4]$, put
$$
q=u/v,\qquad \eta=u^2/v,\qquad \alpha=v^2/u^3,\qquad \beta=v^3/u^4.
$$
Write $T=\mathbf G_m^2$, $e=(1,1)$, $\delta=(1,-1)$ and $\mathcal D=\{u,\alpha,q,\eta\}$. Let $F$ be the complement in $T$ of the four levels $\chi=1$ for $\chi\in\mathcal D$.

Use the ratios $a=p_2/p_1,\ b=p_3/p_1$. The three-label open $X$ consists of $a,b,b/a\in F$ with
$$
D_0=\det(1,u_i,v_i)_{i=1}^3\ne0,\qquad
D_\infty=\det(1,\alpha_i,\beta_i)_{i=1}^3\ne0
$$
evaluated at $(e,a,b)$. The three forgetful maps are $a,b,b/a$. They are smooth on the open by restriction of torus projections in suitable coordinates. We treat the map retaining $a$.

The two determinants before normalization change by invertible common column factors under diagonal translation. The change from $(p_1,p_2,p_3)$ to $(p_1,a,b)$ gives an actual product with $T$ as long as positions remain in the torus, including all finite comparison loci. Invariant blowup centers there are products and blowup commutes with [flat base change](https://stacks.math.columbia.edu/tag/01OF). At infinity we compactify the open quotient. Only ratios on the punctured arc enter the calculation. A common translation depending on the parameter leaves them unchanged. We make no identification with a pointwise quotient of a product of complete toric surfaces or with its Chow quotient.

The intrinsic torus has as coordinates the four position units, the twelve differences $\chi(d)-1$ for $d=a,b,b/a$, and the two determinants. Indeed the position Laurent ring is factorial. The differences come from primitive characters. The first determinant is the irreducible two-by-two determinant in the translated affine coordinates, and endpoint reversal is a monomial automorphism giving the other one. The fourteen removed factors are pairwise nonassociate.

## 2. Two tests on a tropical fan

A tropical fan has support equal to the tropicalization, and its cone of dimension $k$ has an orbit meeting the fourfold in pure dimension $4-k$. See [Gubler–Rabinoff–Werner, Theorem 9.3](https://arxiv.org/pdf/1508.01179). For a schön compactification, log ampleness requires each open stratum to have no positive-dimensional torus stabilizer. See [Luxton–Qu, Theorem 2.14](https://arxiv.org/pdf/0902.2009) and [Hacking–Keel–Tevelev, Theorem 9.1](https://arxiv.org/pdf/math/0702505).

For a weight $w$ in the relative interior of a cone $\sigma$, every vector in the span of $\sigma$ permits a small two-sided straight perturbation of $w$ inside the support. Thus if all such perturbations are radial, $w$ generates a ray of every tropical fan. We take positive order for a zero. For each comparison, $(\nu\chi,\nu(\chi-1))$ lies on a tropical line, which contains no straight segment through its vertex. This freezes a pair of zero weights under any two-sided perturbation. A positive difference weight forces character weight zero.

## 3. The same retained pair with two different third labels

Use local coordinates
$$
x=u(a)-1,\qquad y=\alpha(a)-1,\qquad
z=u(b)-1,\qquad w=\alpha(b)-1.
$$
They are étale coordinates at $(\delta,e)$ since $\partial\alpha/\partial v$ is nonzero there.

### Third label general

Fix $b=b_*$ general. At $a=\delta$ the determinants are $2z$ and $2w$, both nonzero. Consider arcs with $\nu x=\nu y=1$. Only these two graph entries have nonzero weight. The cone containing this weight in its relative interior lies in the $x,y$ weight plane. Indeed the tropical lines of the other comparisons fix the position weights and the other comparison weights at zero. The two Laurent determinants then have nonnegative order, which also fixes their zero weights under a two-sided perturbation.

If this weight generated a ray, the open stratum on that ray would be
$$
\mathbf G_m\times\{b:b,b/\delta\in F\}.
$$
In the ray chart the free coordinate is $y/x$. The equations $u(a)=\alpha(a)=1$ force $a=e$ or $\delta$, and the nonzero $q(a)-1$ excludes $e$. All other entries restrict to functions of $b$ alone. Every nonzero slope is attained because $x,y$ are local parameters. The resulting scaling of $y/x$ contradicts log ampleness on a hübsch model.

Consequently on a hübsch source the cone has dimension two and spans the full $x,y$ weight plane. Every orbit character is independent of both leading coefficients. **For fixed general $b_*$ all arcs approaching $\delta$ with equal positive orders of $x,y$ have the same limit.** The argument applies to any common order because the weight lies on the same half-line.

### Third label tends to the first

At $(a,b)=(\delta,e)$ the eight vanishing comparisons have linear parts, up to nonzero constants,
$$
x,\ y,\ z,\ w,\ z-x,\ w-y,\ z+w,\ z-w.
$$
The two quartics have expansions
$$
D_0=2z+O(\mathfrak m^2),\qquad D_\infty=2w+O(\mathfrak m^2).
$$
Give these ten entries order one and all others order zero. A general tangent vector realizes the weight.

This time the weight **must** generate a ray. The position and inactive weights stay zero in any two-sided perturbation. For each of $u,\alpha$ the three pair differences satisfy a triangle relation, for example $u(b)-1=(u(a)-1)+u(a)(u(b/a)-1)$. The minimum of the three orders must occur twice. Perturbing in both directions forces both minimum and maximum of the slopes to occur twice, hence all three slopes agree. On the $b$ block the two exact identities
$$
\eta-1=q(u-1)+(q-1),\qquad
\alpha^{-1}-1=\eta(q-1)+(\eta-1)
$$
link the two triangles by the same argument. All eight orders are therefore equal to a common $h>0$. The leading positions are forced to be $\delta,e$. Both determinants have order $h$ by the displayed expansions. Only radial perturbations remain.

On this ray the general tangent directions form an open subset of $\mathbf P^3$ cut out by nonvanishing of the eight forms. In particular the ratios $y/x,z/x,w/x$ are characters on the orbit, so these arcs give a three-dimensional family of distinct limits. On the original pair surface $B=\operatorname{Bl}_e S_8$ the whole family lies over the single point $\delta$.

### Why changing the target alone cannot work

Suppose a hübsch source admits a morphism to any separated compactification of $F$ extending the first projection. For each arc $(a(t),b(t))$ of the preceding three-dimensional family, also take $(a(t),b_*)$ with the same fixed general $b_*$. The two projected arcs agree on the punctured disk. Separatedness gives the same projected limit. By the general-third-label calculation that limit is independent of the arc. Thus a single fiber has dimension at least three while the general fiber has dimension two. This rules out flatness, and relabeling proves the assertion for each deletion.

## 4. What the quartics change at infinity

The old toric surface $S_8$ has rays through $\pm(0,1),\pm(1,1),\pm(2,3),\pm(1,2)$ in $(\nu u,\nu v)$ coordinates. Take
$$
a=(t,A),\qquad b=(B,C)
$$
for general nonzero constants $A,B,C$. Here $\nu D_0=0$ and $\nu D_\infty=-4$. The first determinant is
$$
D_0=u(a)(v(b)-1)-(u(b)-1)v(a)+u(b)-v(b).
$$
For a small two-sided perturbation the $b$ weights stay zero, including those of $u(b)-1$ and $u(b)-v(b)$. Write $h=\nu u(a)$ near one and $k=\nu v(a)$ near zero. If $k>0$ the last term gives $\nu D_0=0$. If $k<0$ the middle term gives $\nu D_0=k$. At $k=0$ we have $\nu D_0\ge0$. No straight perturbation through $(k,\nu D_0)=(0,0)$ can vary either coordinate. All remaining weights are now fixed multiples of $h$, including $\nu D_\infty=-4h$ from the unique lowest term $-(\alpha(b)-1)\beta(a)$.

This gives another compulsory ray. Its pair image $(1,0)=(0,-1)+(1,1)$ lies strictly inside a two-cone of $S_8$. Its three-dimensional stratum maps to a toric fixed point, also after blowing up $\delta$. Swapping the retained labels negates the projected direction. Endpoint reversal sends $(1,0)$ to $(-3,-4)$. The four required directions are therefore
$$
\pm(1,0),\qquad\pm(3,4).
$$
These are precisely the kernels of $v$ and $\beta$. They restore the twelve-ray fan of $S_{12}$ without deleting the two levels $v=1$ and $\beta=1$.

For compatible tropical refinements of the original target the calculations give the lower bound $\operatorname{Bl}_{e,\delta}S_{12}$. The four toric insertions and the blowup of $\delta$ all occur at ordinary boundary crossings. Each inserted line has log degree $-2+2=0$ for the given pair open. Flatness would also require changing the source, as proved in §3. Sufficiency of these refinements for a flat schön model is a separate question.

