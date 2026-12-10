# Cuspidal projection in positive characteristic

**P-012, archive-proved and independently audited.** Every smooth nondegenerate rational quartic $C\subset\mathbf P^3_k$ over an algebraically closed field of characteristic $p>0$ is cut out set-theoretically by a cubic and a form of degree $4p$. **P-014, archive-proved after repair**, gives the least possible degree on the chosen cubic carrier. Moh's published criterion gives STCI from a birational projection with only cusps when its center is disjoint from the curve. This construction projects from a point of $C$, producing a cubic image and enabling the explicit degree calculation.

## Projection from a point of the quartic

By [Geometry and low-degree carriers of a rational quartic](Geometry%20and%20low-degree%20carriers%20of%20a%20rational%20quartic.md), one ruling induces $f:C\simeq\mathbf P^1\to\mathbf P^1$ of degree three. If $f$ is separable, the different has degree four by Riemann–Hurwitz, also in wild characteristic two. Hence some ruling fiber meets $C$ in $2R+P$ or $3R$. If $f$ is inseparable, $p=3$ and every geometric fiber is $3R$. Project from $P$ in the first case and from $R$ in the second. After removing the simple base point the three linear projection coordinates give a basepoint-free degree-three system on $C$. A line image would place $C$ in a plane, so the system maps birationally onto a plane cubic.

In the $2R+P$ case the line of projection is tangent at $R$ and meets $C$ simply at the center $P$. The tangent direction at $P$ differs from $PR$, so the image of $R$ has no second preimage. In the $3R$ case use a local expansion $\gamma(u)=uv_1+u^2v_2+O(u^3)$ at the center. Triple line contact gives $v_2\in kv_1$, so the map after cancelling $u$ has zero differential at $R$. Its tangent-direction image again has a singleton fiber, since the line meets $C$ only at $R$. The nonimmersive branch accounts for the entire genus defect $1=1-0$ of the plane cubic, so the image has one cusp.

Put the cusp preimage at $[0:1]$ and the cusp at $[0:0:1]$. The first two normalization coordinates span $\langle s^3,s^2t\rangle$ by nonimmersion. Target row operations bring the third to $t^3+\alpha st^2$. A shift in $t$ removes $\alpha$ if $3$ is invertible. With the projection center at $[0:0:0:1]$, the cubic carrier is

$$
F=Y^3-X^2Z\quad\text{or, in characteristic three,}\quad
F=Y^3+\alpha XY^2-X^2Z.
$$

## The inverse curve and the Frobenius lift

The finite normalization of this cubic cone is

$$
\nu:\mathbf P(1,1,3)\to V_+(F),\qquad
[s:t:z]\longmapsto[s^3:s^2t:t^3+\alpha st^2:z].
$$

Finiteness follows from the monic equations for $s$ and then $t$. Birationality follows from $t/s=Y/X$ and $z/s^3=W/X$ on $X\ne0$. The cusp has a unique normalization point over each geometric point. Off the cone vertex this determines $[s:t]$ and the fourth coordinate determines $z$ up to weighted scaling. The vertex also has a unique preimage. Thus $\nu$ is a finite universal homeomorphism.

The original quartic coordinates are $[ls^3:ls^2t:l(t^3+\alpha st^2):h]$, with $l$ linear and $h$ quartic. The center corresponds to $P=(l=0)$ with $h(P)\ne0$. The inverse image of $C$ has support

$$
D=V_+(\phi),\qquad \phi=lz-h.
$$

The equation gives the graph $z=h/l$ away from the weighted vertex and adds the vertex itself. The graph has an irreducible equation since $\gcd(l,h)=1$.

For the standard cusp let $R_0=k[s^3,s^2t,t^3]$. In binary degree $3m$ for $m\ge1$ it lacks only the monomial $st^{3m-1}$. In characteristic $p\ne3$, the coefficients of $\phi^{3p}=(l^p z^p-h^p)^3$ have binary degree divisible by three and $s$-exponents divisible by $p$. Thus they lie in $R_0$.

For characteristic three let $R_\alpha=k[s^3,s^2t,t^3+\alpha st^2]$. In the cone coordinates put

$$
U=XZ^2+\alpha Y^2 Z+\alpha^2 XYZ-\alpha^3Y^3,\qquad
S_9=X^3,\qquad T_9=Z^3-\alpha^3U.
$$

Their pullbacks are $s^3t^6,s^9,t^9$. Consequently $\phi^9=l^9z^9-h^9\in R_\alpha[z]$. For $l=as+bt$ and $h=\sum_{i=0}^4 h_i s^{4-i}t^i$, the degree-twelve lift is

$$
G=(a^9S_9+b^9T_9)W^9-\sum_{i=0}^4 h_i^9 S_9^{4-i}T_9^i.
$$

In both cases $\phi^{3p}$ belongs to the coordinate ring of the cone and has weighted degree $12p$, hence lifts to an ordinary degree-$4p$ form $G$. Its inverse zero set is exactly $D$. Surjectivity gives $V_+(F,G)=C$, and the corresponding affine cones also agree as closed sets, giving $\sqrt{(F,G)}=I_C$.

## Minimum degree on the specified cubic carrier

**P-014.** By unique factorization every mate pulls back to $c\phi^N$ with $c\ne0$. Homogeneity forces $3\mid N$ and gives mate degree $4N/3$.

For the standard cusp, descent holds exactly when $p\mid N$ among those exponents. The absence of $st^{3m-1}$ gives sufficiency by Frobenius. For necessity keep the cusp coordinates fixed, put $R=[0:1]$, and suppose $p\nmid N$.

| Coefficients of $l=as+bt$ | Obstruction among coefficients of $\phi^N$ |
| --- | --- |
| $b=0$ | The coefficient of $z$ has missing-monomial coefficient $\pm Na h(R)^{N-1}\ne0$ since $P=R$. |
| $a,b\ne0$ | In the coefficient $l^N$ of $z^N$, the missing-monomial coefficient is $Na b^{N-1}\ne0$. |
| $a=0,\ b\ne0$ | In the coefficient $-N l^{N-1}h$ of $z^{N-1}$, the coefficient of $st^{N+2}$ is $-N b^{N-1}h_1\ne0$. Here $h_1=[st^3]h$, which is nonzero because the first three quartic coordinates have zero projective differential at $R$ and $C$ is smooth there. |

The third case repairs the earlier use of the constant term, which could miss an obstruction when $h(R)=0$. Moving $P$ by a parameter change can also change the displayed semigroup coordinates.

For the nonclassical cusp in characteristic three, $\alpha\ne0$. For $m\ge1$, a form $\sum c_i s^{3m-i}t^i$ belongs to $(R_\alpha)_m$ exactly if $c_{3m-1}=m\alpha c_{3m}$. The plane cubic relation gives dimension $3m$, and among generator monomials only $(t^3+\alpha st^2)^m$ affects the two top coefficients, proving both directions. If $P\ne R$, the coefficient $l^N$ of $z^N$ violates this condition for $N=3,6$, where $m=1,2$. If $P=R$, the constant coefficient $(-h)^N$ violates it for the same exponents, where $m=4,8$ and $h(R)\ne0$. In both instances Frobenius makes the next coefficient zero and the leading one stays nonzero. The lift of $\phi^9$ above achieves the minimum.

| Cubic carrier | Least exponent $N$ | Least mate degree |
| --- | --- | --- |
| Standard cusp, $p\ne3$ | $3p$ | $4p$ |
| Standard cusp, $p=3$ | $3$ | $4$ |
| Nonclassical cusp, $p=3$ | $9$ | $12$ |

These minima concern the specified cone. [Explicit positive-characteristic pairs for the monomial quartic](Explicit%20positive-characteristic%20pairs%20for%20the%20monomial%20quartic.md) also treats a different carrier of degree four for the fixed embedding.

## Sources

- `Mathematical Research Notes/_sources/Extraction continuation/Math Automation/RESEARCH_RECORD.md`, P-012 at lines 908–1102 and P-014 at lines 1159–1278. The proof record reports independent audits, including characteristic two and the repaired coefficient argument.
- `Mathematical Research Notes/_sources/Extraction continuation/Math Automation/LITERATURE_LEDGER.md`, lines 447–465. T. T. Moh, *Set-theoretic complete intersections*, *Proc. AMS* 94 (1985), 217–220, gives the published cuspidal projection criterion with disjoint center. [Published article](https://doi.org/10.1090/S0002-9939-1985-0784166-1)
- STCI repository at commit e35c79833eae0bc40fcfb452c5f44910fec4ccc8, current proofs of P-012 and P-014. [Smooth rational quartics in positive characteristic](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/arguments/arithmetic/rational_quartics_in_positive_characteristic.md)
