# The Genus Budget of a Quartic Pencil

A proper $(4,4)$ intersection $W\subset\mathbb P^3$ over an algebraically closed field of characteristic zero has

$$
P_W(n)=16n-32,\qquad p_a(W)=33,\qquad \omega_W=\mathcal O_W(4).
$$

These Koszul and adjunction identities hold on the proper-intersection open in the flat family of pencils, including nonreduced members. The Hilbert polynomial counts the actual scheme structure. The cycle assignment in [Collision Families and Complete Intersection Limits](Collision%20Families%20and%20Complete%20Intersection%20Limits.md) retains the multiplicities and support.

## Reduced gluing and nilpotent layers

For a reduced $W$ with $r$ irreducible components, normalization genera $g_i$ and total normalization defect length $\delta$, the normalization exact sequence gives $33=\sum_i g_i+\delta-r+1$. If $r_p$ is the number of branches at $p$, write

$$
b=\sum_p(r_p-1)-r+1,\qquad u=\delta-\sum_p(r_p-1).
$$

Then $33=\sum_i g_i+b+u$. Here $b$ is the loop number of the graph of components and singular points, and $u$ accounts for gluing beyond the identification of branch origins. On a normalized component of degree $e$ and genus $g$, the conductor divisor has degree $4e-2g+2$ by adjunction. For a reduced union $C_0\cup R$ with a residual curve $R$, it gives $\operatorname{length}(C_0\cap R)=18$, $\deg R=12$, and $p_a(R)=16$.

| Actual $(4,4)$ curve | Source of the arithmetic genus |
| --- | --- |
| Intersection of two products of four planes in general position | Sixteen lines and forty-eight nodes give $b=48-16+1=33$. |
| $V(x_1^4-x_0^3x_3,\ x_2^4-x_0x_3^3)$ | Four smooth rational quartics with two endpoints, each of $\delta_p=18$. The allocation is $33=0+3+30$. |
| $V(L^4,M^4)$ for independent linear forms | A length-sixteen thickening of a line. Its layers under a projection to the line are $\mathcal O_{\mathbb P^1}(-i-j)$ for $0\le i,j\le3$, giving $16(n+1)-48=16n-32$. |
| $V(L^4,G_4)$ with $D=V(L,G_4)$ a smooth plane quartic | Its cycle is $4[D]$. The four layers $\mathcal O_D(-j)$ give $\sum_{j=0}^3(4n-4j-2)=16n-32$. |

The thickened line has arithmetic genus $33$ with reduced support $\mathbb P^1$. The thickened plane quartic gives a pure multiplicity-four cycle at the same degrees. Excluding $4[C_0]$ uses the marked quartic embedding and actual equations.

## Multiplicity along the marked quartic

For hypothetical sole support $C_0$, the local complete intersection would be quasiprimitive by the order-one equations and the [common first-normal direction](First%20Normal%20Factors%20on%20the%20Blowup.md). The multiplicity-four graded pairing gives $\mathcal O_C,L,L^2(D_2),L^3(D_2)$. Thus $3\deg L+\deg D_2=-18$ by $\chi(\mathcal O_W)=-32$. The balanced quotient bound leaves $(\deg L,\deg D_2)=(-7,3)$ or $(-6,0)$, the two quadruple types discussed in the filtered exclusion. The [quartic-carrier theorem](Quartic%20carriers%20for%20the%20monomial%20quartic%20in%20characteristic%20zero.md) rules out sole support.

In an actual proper $(4,4)$ pair with generic multiplicity three on $C_0$, the primary triple $T$ has degree twelve and the residual curve $R$ has degree four. Liaison gives $\mathcal I_{T/W}\simeq\omega_R(-4)$ and therefore $p_a(T)-p_a(R)=16$. The corresponding union sequence gives $\operatorname{length}(T\cap R)=18-2p_a(R)$. If the saturated quasiprimitive triple has layers $\mathcal O_C,L,L^2(D_2)$ with $L=\mathcal O(e-7)$, then

$$
p_a(T)=19-3e-\deg D_2,\qquad
p_a(R)=3-3e-\deg D_2.
$$

These formulas use the triple's own filtration and attachment scheme. The reviewed primitive $e=1$ example has $p_a(R)=0$ and $\operatorname{length}(T\cap R)=18$. Its reduced intersection $C_0\cap R$ has length six. Compare [Socle Layers and Euler Characteristic](Socle%20Layers%20and%20Euler%20Characteristic.md) for other ways in which the filtration of the actual intersection controls its Euler characteristic.

## Sources

- Koszul and normalization budgets, actual reduced and nonreduced controls, and the liaison calculation for $3[C_0]+[R]$, `research/arguments/normal-geometry/extracted_intrinsic_44_multiplicity_and_genus_budgets.md` (“Degenerating a (4,4) curve,” §§2–6, and “What multiplicity at least three forces,” §7). [Pinned repository argument](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/arguments/normal-geometry/extracted_intrinsic_44_multiplicity_and_genus_budgets.md)
- Fourth-order numerical types and proof scope, `research/results/quartic_44_filtered_exclusion.md`. [Pinned result](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/results/quartic_44_filtered_exclusion.md)
- Flat families and nearby topology context, `Mathematical Research Notes/Roadmap - Families, cobordism and topology.md` (§12) and `Mathematical Research Notes/Recovery - Cobordism and complete intersection degenerations.md` (DR05).
- Constancy of projective Euler characteristic and the normalization defect. [Stacks Project, Lemma 36.32.2](https://stacks.math.columbia.edu/tag/0B9T) · [Delta invariant](https://stacks.math.columbia.edu/tag/0C3Q)
