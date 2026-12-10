# Split sextic residual roots and torsion

An integral sextic of normal order two can have a mate only if the normalized preimage of the quartic splits or is non-Cartier. For the reduced split case with no vertical component, the mate equations and Hodge index leave three residual-root patterns. Cartier branches and a clean split conductor give separate exclusions.

## The branches on the normalization

Let $X=(F=0)$ be an integral sextic singular along a smooth rational quartic $C$, and let $Q=(q=0)$ be its unique quadric. Restriction to $Q$ forces the generic normal order of $F$ to be two, as in [The thick sextic space and its first normal image](The%20thick%20sextic%20space%20and%20its%20first%20normal%20image.md). On the normalization $\nu:S\to X$, write $\Gamma_i$ for the curves over $C$ and $\delta_i=[k(\Gamma_i):k(C)]$. The multiplicity formula at the generic point of $C$ gives $2=\sum_i s_i\delta_i$ with $s_i$ positive integers.

If there is a single branch $\Gamma$ and it is Cartier, a degree-$b$ mate pulls back to $m\Gamma\sim bH$, where $H=\nu^*\mathcal O_X(1)$. Since $H^2=6$ and $H\Gamma=4\delta$, intersection with $H$ and $\Gamma$ forces
$$
\Gamma^2=\frac{16\delta^2}{6}.
$$
The values for $\delta=1,2$ are $8/3$ and $32/3$, inconsistent with an integral Cartier self-intersection. With a single non-Cartier branch the mate would make a positive multiple Cartier and allow a rational self-intersection. With two branches both degrees over $C$ are one.

## Two sections of the exceptional surface

Assume characteristic zero. Let $Y=\operatorname{Bl}_C\mathbb P^3$, with hyperplane pullback $H$ and exceptional divisor $E$. The convention for bidegrees is $H|_E=(4,0)$ and $E|_E=(7,-1)$. The first strict transform $X'$ has class $6H-2E$. Suppose its intersection with $E$ is reduced, with two distinct sections $Z_1\sim(d,1)$ and $Z_2\sim(10-d,1)$, $0\le d\le5$, and no vertical component. Equivalently the quadratic normal form splits into two distinct primitive factors with no common base polynomial multiplying the product. The blowdown $X'\to X$ has finite fibers and hence is finite, so its normalized source is $S$. The divisor $E|_S$ is $\Gamma_1+\Gamma_2$, with $\Gamma_i$ corresponding to $Z_i$.

A mate pulls back to the Cartier divisor $m_1\Gamma_1+m_2\Gamma_2\sim bH$. The Cartier tests $H$ and $E$ are valid even for Weil branches.
$$
H^2=6,\quad HE=8,\quad H\Gamma_i=4,\quad
E\Gamma_1=7-d,\quad E\Gamma_2=d-3.
$$
Thus $m_1+m_2=3b/2$ and $(7-d)m_1+(d-3)m_2=8b$. Their difference gives $(5-d)(m_1-m_2)=5b$ and $m_2/b=(5-3d)/(4(5-d))$ for $d<5$. Positivity leaves the following possibilities, with integer $k>0$. Intersecting the mate with the low branch gives $z_{12}=\Gamma_1\Gamma_2$, using $\Gamma_1^2=7-d-z_{12}$.

| $d$ | $(m_1,m_2,b)$ | Required $z_{12}$ | Required $\Gamma_1^2$ |
| --- | --- | --- | --- |
| $0$ | $k(5,1,4)$ | $19/4$ | $9/4$ |
| $1$ | $k(11,1,8)$ | $17/5$ | $13/5$ |

Both values of $z_{12}$ exclude Cartier branches. On a normal surface these intersections are computed using Mumford numerical pullbacks. For instance, on $xy=t^n$ the two reduced branches of $t=0$ have local intersection $1/n$. The exceptional sections intersect in degree ten on $E$. Smoothness of $X'$ at their intersections would give that degree as the branch intersection on $S$. For transverse $A_{r-1}$ models the respective total corrections to ten would have to be $21/4$ and $33/5$.

## Clean split conductor

The clean-conductor result assumes a complex integral sextic generically nodal along $C$, smooth normalization, two degree-one branches, and source conductor exactly $\mathcal I_C\mathcal O_S=\mathcal O_S(-\Gamma_1-\Gamma_2)$ with no extra component. The Kleiman–Lipman–Ulrich double-point formula gives $K_S+\Gamma_1+\Gamma_2=2H$. Each $\Gamma_i\simeq\mathbb P^1$, so adjunction gives $\Gamma_1\Gamma_2=10$. For the split classes above the self-intersections become $-d-3$ and $d-13$. The mate equations then require $d^2-10d-35=0$, with no integral solution.

The conductor square in this clean model gives
$$
0\longrightarrow\mathcal O_X\longrightarrow\nu_*\mathcal O_S
\longrightarrow\mathcal O_C(-Z)\longrightarrow0,\qquad
\operatorname{length}Z=10.
$$
The corresponding invariants are $\chi(\mathcal O_S)=2$, $p_g(S)=1$, $q(S)=0$, $K_S^2=-4$ and $c_2(S)=28$. An ordinary sextic with rational-quartic double curve has a degree-twenty discriminant, twenty pinch points and a connected genus-nine conductor cover. The clean argument specifically requires smoothness and the stated equality of ideals. A singular normalization, extra conductor curves, and point-supported factors in $\mathcal I_C\mathcal O_S$ are outside that model.

## Hodge index and residual ruling clusters

Return to the split/no-vertical hypotheses, allowing singular $S$. On a resolution use $\Gamma^\#$ for the numerical pullback of the low branch. Let $K_0=2H-E$ be the pulled-back adjunction class cut by the strict transform of $Q$. Its use does not require a formula for the canonical divisor of the resolution. One has
$$
E^2=4,\qquad HK_0=4,\qquad K_0^2=-4,\qquad K_0\Gamma=d+1.
$$
With $L=H+K_0$ and $M=\Gamma^\#+\frac{d+1}{4}K_0$, the preceding self-intersections give $L^2=10$, $LK_0=MK_0=0$ and $(LM)^2=L^2M^2$. Equality in Hodge index gives $M\equiv \frac12 L$ for $d=0$ and $M\equiv \frac35 L$ for $d=1$.

For a root of multiplicity $\mu$ in the residual binary quartic $R=F|_Q/h^2$, use the full Cartier cluster $K_i$ over its ruling line, including multiplicities and all exceptional components of the pullback. Distinct ruling lines are disjoint. Their clusters satisfy $HK_i=\mu$, $EK_i=3\mu$ and $LK_i=0$. Numerical proportionality therefore gives
$$
\Gamma^\# K_i =
\begin{cases}
\mu/4 & d=0,\\
\mu/2 & d=1.
\end{cases}
$$
This intersection is integral because $K_i$ pulls back a Cartier divisor and pairs to zero with the exceptional correction in $\Gamma^\#$. A squarefree root already violates integrality. In general $4\mid\mu$ for $d=0$ and $2\mid\mu$ for $d=1$, leaving only $[4]$ for $d=0$ and $[4],[2,2]$ for $d=1$.

## Square residuals and the local class group

Over an algebraically closed field of characteristic zero, those three residual patterns have $R=P_2^2$. The section $hP_2$ of $\mathcal O_Q(3,3)$ lifts to $T\in I_C(3)$. Since $F-T^2$ is divisible by $q$ and $(\mathcal I_C^2:q)=\mathcal I_C$ locally along $C$, the carrier is
$$
F=T^2+qK,\qquad T\in I_C(3),\qquad K\in I_C(4).
$$
Each point where the low section meets the residual ruling divisor in the quadric direction is singular on $X'$. At a smooth point the local contribution of that ruling to the intersection with the low branch would be at least $\mu$, exceeding the entire cluster budget. At a collision the equation on $E$ vanishes as a product of the two factors, and on the strict transform of $Q$ it vanishes to order at least two along the ruling. The two transverse divisors together detect the vanishing of the differential.

Because $E|_S=\Gamma_1+\Gamma_2$, subtracting $kE|_S$ from the mate gives a Cartier multiple $4k\Gamma_1$ for $d=0$ or $10k\Gamma_1$ for $d=1$. The integer $k$ matters in a torsion local class group. In an independently established ordinary $A_{\mu-1}$ germ $xy=t^\mu$, contact $\alpha$ gives the class $\alpha\bmod\mu$, a local Mumford term $\alpha^2/\mu$, and correction $\alpha(\mu-\alpha)/\mu$. For $d=1,[4]$ with two simple contacts and ordinary $A_3$ germs, the order-four class forces $k$ even. This leaves the even scales available to the class-group test.

## The two totally ramified rulings of $C_0$

In the balanced $(\xi,\eta)$ frame of [The thick sextic space and its first normal image](The%20thick%20sextic%20space%20and%20its%20first%20normal%20image.md), evaluate on $q_1=\xi+z\eta/2=0$ by substituting $\xi=-z\eta/2$. For $d=1,[4]$ supported at the totally ramified ruling over $z=0$, the normal factors can be written
$$
(p_0-2z)\xi+\tfrac12p_0z\eta,\qquad
u(z)\xi+\bigl(z^{10}+\tfrac12zu(z)\bigr)\eta.
$$
Their evaluations are $z^2$ and $z^{10}$, and primitivity of the low factor requires $p_0\ne0$. The eleven equations for the normal image force $u_9=-2$ and $u_0=u_3=u_6=0$. Both coefficients of the high factor are then divisible by $z$, contradicting the no-vertical hypothesis. Reversing the coordinates gives the exclusion at the other totally ramified ruling.

For $d=1,[2,2]$ at those same two rulings, an exact content-free pair is
$$
\ell=\xi+\tfrac32 z\eta,\qquad
m=(1-3z^4+z^8)\xi+\tfrac12(z-z^5+z^9)\eta.
$$
The evaluations are $z$ and $z^5$, so the product homogenizes to $s^6t^6$. Its three coefficients satisfy all eleven normal-image equations, certifying the first-normal incidence on that boundary. The archived next-jet computation gives an affine collision polynomial of degree at most five and a square residual factor for $d=0$ under first-normal divisibility and next-coefficient vanishing. A large $d=1$ chart gives the same behavior. The older record leaves the surviving root patterns open beyond the stated exclusions and partial jet checks.

## Later repository frontier

The pinned normalized first-graph argument excludes any carrier with a single horizontal tangent root and no vertical first-normal fiber. Its ruling-cluster calculation extends the split residual-root divisibility to degree $3p$, normal order $p$ and no vertical fibers. With exactly two normalized branches, the Cartier tests recover the same two sextic rows, including the non-Cartier correction.

KG07 concerns actual $(6,6)$ pencils reaching transverse length nine. R-0130 requires the residual-quadric gcd to have degree at least ten in a hypothetical singleton. R-0141 forces a marked ruling and a singular point in the surviving mixed $(1,2)$ defect degrees. Its degree-three row permits double or triple rulings. The remaining mixed cases and genuinely two-order-one histories are open in the pinned repository. See [Open questions and proof boundaries](Open%20questions%20and%20proof%20boundaries.md).

## Sources

- `_sources/Extraction continuation/Math Automation/RESEARCH_RECORD.md`, P-019 lines 1561–1616, P-020 lines 1617–1742, P-023 lines 1972–2049, P-027 lines 2050–2122, P-030 lines 2577–2614, and P-041 lines 3635–3729.
- `Extraction continuation/Math Automation - Research report on thick sextics and multiplicity six.md`, “Thick degree six and the split frontier”. `_sources/Extraction continuation/Math Automation/RESEARCH_REPORT.md`, §3.6 and §§6–8.
- `_sources/Extraction continuation/Math Automation/LITERATURE_LEDGER.md`, “Normalization conductors and ordinary double surfaces.” [Kleiman–Lipman–Ulrich, Theorem 2.3](https://www.math.purdue.edu/~jlipman/papers/2-point.pdf) · [Kulikov–Kulikov](https://www.mathnet.ru/php/getFT.phtml?jrnid=sm&option_lang=eng&paperid=7526&what=fullteng)
- [Mumford, numerical intersections on a resolution](https://www.numdam.org/item/PMIHES_1961__9__5_0/)
- `research/arguments/carriers/numerical_surface_pullback.md`, (N9), (N11) and (N12)–(N15), and `research/investigations/proof-audit/cross-repo-audit.md`, “The entirely-thick branch on a specified actual carrier”. [Normalized branch intersections](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/arguments/carriers/numerical_surface_pullback.md#cartier-test-divisors-and-the-degree-three-per-order-boundary) [Cross-repo audit](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/investigations/proof-audit/cross-repo-audit.md)
- `research/investigations/proof-audit/knowledge-gain-priorities.md`, KG07, and `research/investigations/proof-audit/open-items.md`, “Translated-cycle frontier results and remaining questions”. [KG07](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/investigations/proof-audit/knowledge-gain-priorities.md#kg07-the-genuine-sextic-frontier) [Open mathematics](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/investigations/proof-audit/open-items.md)
- `research/results/singleton_sextic_residual_gcd_ten.md`, R-0130, and `research/results/sextic_mixed_triple_quadric_ruling.md`, R-0141, “Scope”, “Statement” and “Limitations”. [Singleton gcd bound](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/results/singleton_sextic_residual_gcd_ten.md) · [Mixed sextic marked ruling](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/results/sextic_mixed_triple_quadric_ruling.md)
