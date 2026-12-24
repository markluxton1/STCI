# The first failure to lift the lower-degree equation

Provisional all-degree consequence for independent review. Work over an algebraically closed field of characteristic zero with an actual sole-supported pair of degrees $a\le b$, $g=a+b$, $m=ab/4$, on the fixed quartic. Put $I=I_C$ and $M=H^2_I(S)$. Let $\alpha(t)$ be the critical inverse-system class translated by the intrinsic torus, rescaled so $\alpha(0)=\alpha_0\ne0$. Either end is allowed. Denote by $J$ the homogeneous flat initial ideal, with no saturation. An element of $J_j$ is the reduction of a degree-$j$ equation over $k[[t]]$ annihilating $\alpha(t)$.

Every element of $J$ kills $\alpha_0$ by specialization. Its annihilator defines a pure curve by [the rank proof](rank.tex), so it also contains the ideal of the pure quotient of the projective limit. Indeed saturation and removal of a finite subsheaf do not change the ideal at the generic point, from which the pure ideal is contracted. We can therefore apply [the boundary argument](biliaison.tex) to this particular eigenline. The least annihilator $H$ of $\alpha_0$ has degree $e<a$ and is unique up to scalar. Write $c=g-e$ and $D=V(H)$. The pure curve $X$ with $I_X=\operatorname{Ann}\alpha_0$ is supported on $C$, of generic length $l\le m$. Its biliaison gives $\mathcal I_{X/D}\simeq\mathcal I_{Z/D}(-c)$ for a nonempty invariant pure curve $Z$. In particular **every** element of $J_j$ for $j<c$ is a multiple $HA$.

There is the following simultaneous restriction.

* Either $l<m$ and all these cofactors $A$, in all degrees $j<c$, vanish along $C$,
* or there is a nonzero section of $\omega_Z(4)$ killed by all these cofactors. In particular they all vanish on one and the same irreducible component of $Z$.

This restricts the initial equations coming from the source. The proof needs lifts of those equations. In the second case the pure part of the common zero locus on $Z$ must have nonzero twisted dualizing sections in twist four.

## The lifting calculation

The map $S_e[[t]]\to (0:_M I^m)_{e-g}[[t]]$ given by multiplication on $\alpha(t)$ is injective over $k((t))$ since $e<a$. Its specialization has one-dimensional kernel $kH$. By Smith form there is a largest $n\ge1$ to which an equation beginning with $H$ lifts. Thus
$$
 H(t)=H+O(t),\qquad H(t)\alpha(t)=t^n\beta+O(t^{n+1}),
 \qquad \beta\notin S_e\alpha_0.
$$
Indeed a leading coefficient in $S_e\alpha_0$ could be removed by modifying the order $n$ term of $H(t)$.

Every $P\in J$ kills $\beta$. Multiply the displayed equation by an actual lift $P(t)$ annihilating $\alpha(t)$ and use the leading term. If $j<c$ and $P=HA\in J_j$, then
$$
 A\beta\in S_j\alpha_0.
$$
To see this divide $P(t)$ by $H(t)$ through all orders below $n$. At each step the leading remainder annihilates $\alpha_0$ and so is a multiple of $H$ by the [kernel sequence](rank.tex) and the negative twist $j-c$. Thus $P(t)=A(t)H(t)+t^n B(t)$ with $A(0)=A$. Taking order $n$ gives $A\beta=-B(0)\alpha_0$.

If any such $A$ does not contain $C$, then $I_X\beta=0$ by primariness, since $A I_X\beta=0$. If $l=m$, then $J$ and $I_X$ coincide at the generic point of $C$ by length, so again $I_X\beta=0$ by primariness. This proves the stated alternative once we identify the relevant quotient.

## The quotient in every twist

For each $j$, put
$$
 B_j=(0:_M I_X)_{j-g}/S_j\alpha_0 .
$$
The biliaison defines a nonzero section $\sigma\in H^0(\omega_Z(c+4-e))$ with annihilator $I_Z$ and gives
$$
 B_j\simeq H^0(\omega_Z(j+4-e))/S_{j-c}\sigma .
$$
Indeed apply the dualized ideal sequence from [the rank proof](rank.tex) on $D$, first to $X$ in twist $j-c$ and then to $Z$ in twist $j$. Their middle terms are identified by the biliaison. In particular the module of global sections of the common middle term has presentations
$$
\begin{array}{l}
0\to H^0(\mathcal O_D(j-c))\to
 H^0(\mathcal H om_D(\mathcal I_{X/D},\mathcal O_D(j-c)))
 \to H^0(\omega_X(j+4-g))\to0,\\
0\to H^0(\mathcal O_D(j))\to
 H^0(\mathcal H om_D(\mathcal I_{Z/D},\mathcal O_D(j)))
 \to H^0(\omega_Z(j+4-e))\to0.
\end{array}
$$
The unit from the second row at $j=0$ maps to $\alpha_0$ in the first quotient. The unit from the first row at $j=c$ maps to $\sigma$ in the second quotient. This proves the formula by taking the quotient by both left terms. For completeness a section $h$ in the first left term maps into the second left term exactly when the corresponding multiplier $u\in H^0(\mathcal O_D(j))$ satisfies $u\alpha_0=0$. Such multipliers are precisely $H^0(\mathcal I_{X/D}(j))$, by saturation and the defining annihilator. The biliaison takes them onto $H^0(\mathcal I_{Z/D}(j-c))$, exactly the possible $h$. Thus $\operatorname{Ann}\sigma=I_Z$. These identifications commute with multiplication.

For $j<c$ the second term in the denominator vanishes. Since $e<a<b+1$ and $e<c$, the nonzero class of $\beta$ in $B_e=H^0(\omega_Z(4))$ is killed by all the indicated $A$. The dualizing sheaf on a pure locally Cohen–Macaulay curve has no finite subsheaf, proving the common-component assertion. More precisely annihilation by an ideal cuts out the dualizing module of the corresponding subscheme of the curve by finite-map duality.

One extension to $j=c$ is useful. The same division works whenever $(I_X)_j=H S_{j-e}$, here through degree $c+1$ by the nonplanarity argument in [the boundary proof](biliaison.tex). At $j=c$ it gives $A\overline\beta\in k\sigma$. If one of the earlier cofactors does not vanish scheme-theoretically on $Z$, multiplication by it forces this scalar to be zero. Thus the same common component then persists through degree $c$.

## Sextic instance

For the weight-four case $\rho=27$ in [the conductor calculation](conductor.md), $l=9=m$ and the lower curve $Z$ is supported on $L=(x=z=0)$. Indeed the rational function $\varphi$ is invertible away from $L$ and $C$, as follows from the equalities in the three boundary orders at $q=0$ and the displayed formula for $f$. At the generic point of $C$ its pole order is exactly nine, so $\varphi\mathcal I_{X/D}$ has no residual component there. Purity finishes the assertion. Therefore the two independent quadratic cofactors of the initial sextics both vanish on $L$. This forces their weights to be at most five, since the degree-two weight spaces of weights six, seven and eight are spanned by $y^2,yw,w^2$ respectively. The entire degree-six initial pencil has weights at most nine in the indicated orientation. This is a source restriction independent of whether the limit remains a CI.

For the isolated weight-four case $\rho=26$, excluded for an actual full-length extreme by [socle parity](weights.md), the residual cycle is $3L+L′$ with $L′=(x=w=0)$. At $L′$ the order is $q-3+3n_*=1$, so the same support conclusion for $L$ alone cannot be used there.
