---
tags:
  - stci
  - algebraic-groups
  - flat-limits
---

# Multiplicative to Additive Degeneration

In the explicit symmetric model over a characteristic-zero field, the graph of the cube map on a Segre quadric specializes to an additive conic and a doubled ruling. The common three-factor graph retains a further ruling of multiplicity three. These are limits of specified graph families.

## The quartic as a multiplication graph

On $x_0\ne0$ put $a=x_1/x_0$, $b=x_2/x_0$, $c=x_3/x_0$. The rational descent map uses the projective completions of these three coordinates. Its graph closure resolves the map as a correspondence. The original quadric carrier gives $ab=qc$ there, and a curve on it gives $(a,b,c)=(r,ur^3,vr^4)$. In the three factors $[A:U],[B:V],[D:W]$ the weighted multiplication graph has equation $ABW=qUVD$. Projection to the first two factors blows up the opposite endpoint pairs $(0,\infty),(\infty,0)$. The full dictionary of this ambient descent graph, including the hyperplane class and the boundary divisors, is a separate global comparison. See [Translated Quadric Arrangements and Torus Incidence](Translated%20Quadric%20Arrangements%20and%20Torus%20Incidence.md).

Normalize the coefficients of $s^4,t^4$ to be equal by passing to coefficient coordinates $[R:X:Y]$. The parametrization $[s^4R:s^3t X:st^3Y:t^4R]$ has carrier $Q_q$ precisely when $XY=qR^2$ on the nondegenerate coefficient locus. The smooth coefficient conic for $q\ne0$ has two boundary points at $R=0$. On its open write $x=X/R$, $y=Y/R$. The conversion to transverse parameters is $(u,v)=(y/x^3,1/x^4)$. The fixed-$q$ conic open covers the fixed-$q$ translate locus by the quotient $(x,y)\mapsto(\zeta x,\zeta^{-1}y)$ for $\zeta^4=1$. It encodes the two endpoint charts symmetrically. The local ratios are $(x\tau,y\tau^3,\tau^4)$ at $\tau=t/s$ and $(x\sigma^3,y\sigma,\sigma^4)$ at $\sigma=s/t$, in the coordinate order $x_1,x_2$ followed by the opposite endpoint coordinate.

## Classical group deformation in the symmetric frame

The standard smooth group over a base with parameter $\lambda$ has coordinate ring $k[\lambda,x,(1+\lambda x)^{-1}]$ and law $x+y+\lambda xy$. The coordinate $1+\lambda x$ identifies its nonzero fibers with $\mathbb G_m$, and the zero fiber is $\mathbb G_a$. This is the one-dimensional deformation in Sekiguchi–Suwa theory. [Mézard–Romagny–Tossici](https://doi.org/10.5802/jtnb.863)

The symmetric model takes projective units of the rank-two algebra with generator $\epsilon$ and relation $\epsilon^2=\delta$. On the open where the norm $A^2-\delta U^2$ is nonzero, multiplication reads

$$
[A:U]*_\delta[B:V]=[AB+\delta UV:AV+BU].
$$

After $\delta=\eta^2$, the multiplicative parameter is $r=(A+\eta U)/(A-\eta U)$, and the excluded points $A=\pm\eta U$ coalesce at $[0:1]$. At $\delta=0$ the affine coordinate $z=U/A$ has additive law. The identification with the standard family uses $\lambda=2\eta$ and $x=U/(A-\eta U)$, so that $r=1+\lambda x$. Without the split change of base the generic torus may be nonsplit.

The open part of the original quartic, with both endpoints removed, has ring $k[r,r^{-1}]$ and nonconstant units. The additive chart has ring $k[z]$. The boundary collision changes the open curve while the abstract normalization stays a projective line.

The projective family of graph surfaces is

$$
\mathcal S_\delta\colon W(AB+\delta UV)=D(AV+BU).
$$

Homogenizing $\delta=d/e$ gives $W(eAB+dUV)=eD(AV+BU)$ over the parameter line. Each fiber is a divisor of type $(1,1,1)$ cut out by a nonzero section. The relative Cartier criterion gives flatness, including the fiber $UVW=0$ at $e=0$. For $\delta\ne0$ the graph is the blowup of the two reduced opposite boundary pairs. At $\delta=0$ their base scheme has local ideal $(ab,a+b)$ of length two, in coordinates $a=A/U$ and $b=B/V$. The graph is its blowup, with an ordinary double point at the merged triple infinity. The local equation there is $ab=D(a+b)$ on $U=V=W=1$. [Stacks, relative effective Cartier divisors](https://stacks.math.columbia.edu/tag/056P)

Fixing an output $[1:c]$ gives the $(1,1)$ conic $AV+BU=c(AB+\delta UV)$, smooth when $1-\delta c^2\ne0$. It compactifies a product fiber $r_1r_2=r_3$ in the split frame and the sum fiber $z_1+z_2=c$ on the additive chart. This gives the same torsor geometry as the coefficient conic, in a different ambient space.

## Exact limits of the quartic graph

The open homomorphism $g\mapsto(g,[3]g,[4]g)$ is $(r,r^3,r^4)$ for the split torus and $(z,3z,4z)$ for the additive group. In projective coordinates the power maps are

$$
\begin{aligned}
[3]_\delta[A:U]&=[A^3+3\delta AU^2:3A^2U+\delta U^3],\\
[4]_\delta[A:U]&=[A^4+6\delta A^2U^2+\delta^2U^4:4A^3U+4\delta AU^3].
\end{aligned}
$$

The two-factor graph is the divisor $V(A^3+3\delta AU^2)-B(3A^2U+\delta U^3)=0$ of class $(3,1)$. Its special equation $A^2(AV-3BU)=0$ retains the divisor scheme: a smooth $(1,1)$ conic plus the ruling $\{A=0\}$ with multiplicity two. This keeps degree four and arithmetic genus zero in the fixed Segre embedding.

The three-factor flat closure over a DVR has multidegree $(1,3,4)$. Away from $A=0$ the special fiber is the additive graph. At $A=0$ the surface equation forces $BD=0$, allowing just the two further curve components $L_2=\{\infty\}\times\mathbb P^1\times\{\infty\}$ and $L_3=\{\infty\}\times\{\infty\}\times\mathbb P^1$. Degree in each factor gives

$$
[\mathcal C_0]=[\Gamma_{\rm add}]+2[L_2]+3[L_3].
$$

This determines the fundamental cycle. Projection onto the first two factors contracts $L_3$. Recovering the full limiting ideal in three factors requires scheme data beyond the degree calculation.

### The semistable graph and valuation image

Over $\mathbb C[\![\eta]\!]$, first blow up $(a,\eta)=(0,0)$, with $a=A/U$ and exceptional coordinate $w=a/\eta$. In the charts $b=B/V,\ d=D/W$,

$$
b=\eta\frac{w^3+3w}{3w^2+1},\qquad
d=\eta\frac{w^4+6w^2+1}{4w(w^2+1)}.
$$

Blow up the two simple roots of $3w^2+1$ and the three simple roots of $w(w^2+1)$ on that exceptional component. The resulting reduced nodal tree has a main component attached at $w=\infty$ and five tails. The two cube tails map with degree one to $L_2$ and the three fourth-power tails map with degree one to $L_3$. The first exceptional component contracts in the image.

With $\nu(\eta)=1$ the central vertex has $(\nu(a),\nu(b),\nu(d))=(1,1,1)$. For $s=\nu(w-w_0)\in(0,1)$, the cube tails both give $(1,1-s,1)$, the two nonzero fourth-power tails both give $(1,1,1-s)$, and the tail at zero gives $(1+s,1+s,1-s)$. The coincident cube segments give tropical weight two, with expansion factor one on each annulus. The involution $\eta\mapsto-\eta$ exchanges the two cube tails and the nonzero fourth-power tails. These permutations disappear from the projected valuation segments. All component genera and the first Betti number of the tree are zero, in agreement with the rational generic graph. [Baker–Payne–Rabinoff](https://arxiv.org/abs/1104.0320)

## Spectral contraction and the boundary question

Relative multipliers contract to additive differences when all the relevant marks use a common center and scale, $r_i=1+\lambda z_i$. Then $(r_j/r_i-1)/\lambda$ specializes to $z_j-z_i$. With $r_i=q_i$, the transformed binary form is $\lambda^{-m}H_Z(1+\lambda Z,1)=\prod_i(Z-z_i)^{n_i}$. Fixed unequal $q_i$ cannot all have finite coordinates in this one chart. Likewise the identity $\prod_{\zeta\in\mu_n}(X-\zeta aY)=X^n-a^nY^n$ for a split separable cyclic orbit determines a spectral divisor. A CI degeneration from those orbit data requires an actual pair.

The invariant differential $dz/(1-\delta z^2)=(2\eta)^{-1}dr/r$ has two simple poles before the collision and becomes $dz$, with a double pole at the merged infinity. Comparing its higher principal parts with [endpoint duality](Endpoint%20Residues%20and%20Pair-Dependent%20Trace.md) is a proposed bridge. For a whole translated arrangement it would require a common family transporting the joint $(q,h)$ data, the actual ideals, and the finite-duality maps. The exact graph and ribbon controls in [Collision Families and Complete Intersection Limits](Collision%20Families%20and%20Complete%20Intersection%20Limits.md) give distinct tests of that compatibility.

## Sources

- `Mathematical Research Notes/Multiplicative to Additive Degeneration.md`, §§1–7 and joint arrangement discussion. Degeneration of Group Laws and Quartic Arrangements
- `Mathematical Research Notes/Roadmap - A folded skeleton in a group-law degeneration.md`, the resolved graph, branch degrees and valuation table in §12. Symmetry of geometry
- `Mathematical Research Notes/Roadmap - Double fixed points and degenerating transformations.md`, §2 on the split and additive frames. Symmetry of geometry
- `Mathematical Research Notes/Recovery - Group law degeneration and orbit collisions.md`, DR11. December recovery supplement
- `Mathematical Research Notes/STCI-context/Pages - STCI crossover source passages.md`, group-law Page blocks 44–58. Companion Page
