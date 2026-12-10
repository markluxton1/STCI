# Quartic carriers for the monomial quartic in characteristic zero

**R-0001, accepted in the STCI project.** Over an algebraically closed field of characteristic zero, let $C=C_0=[s^4:s^3t:st^3:t^4]$. For every integral quartic hypersurface $X\supset C$ and every homogeneous form $G$ of positive degree, $V_+(X,G)_{\mathrm{red}}\ne C$. This applies to projective equivalents of the fixed embedding and allows every mate degree, every normalization and every conductor scheme.

If $F,G$ gave a defining pair, they would have no common factor, and every irreducible factor of $F$ with $G$ would give a proper intersection supported on $C$. The same holds for factors of $G$ with $F$. Nondegeneracy excludes a plane, P-004 excludes the unique quadric, and the published cubic-carrier theorem applies to any mate degree. R-0001 adds degree four, so **each irreducible factor and therefore both defining degrees must be at least five**. The existence of such a pair remains open. See [Geometry and low-degree carriers of a rational quartic](Geometry%20and%20low-degree%20carriers%20of%20a%20rational%20quartic.md) and [Space-curve STCI problem and literature](Space-curve%20STCI%20problem%20and%20literature.md) for the lower degrees.

## Common constraints from an actual mate

Let $\nu:S\to X$ be the finite normalization, $\sigma:M\to S$ a smooth resolution, $H=\nu^*\mathcal O_X(1)$ and $L=\sigma^*H$. Write $\pi$ for the genus of a general normalized plane section. Then $L^2=4$, $K_ML=2\pi-6$, and $\pi=3$ for normal $X$ while $0\le\pi\le2$ for nonnormal $X$.

1. **Generic regularity.** If $X$ were singular along all of $C$, a general integral plane quartic section would have four distinct singular points and normalization defect at least four. Its arithmetic genus is three. The same argument works when the degree of the marked curve exceeds the arithmetic genus of the plane section. For quintic carriers the inequality is unavailable.
2. **Full inverse support.** There is one curve $c\simeq C$ over the generic point. If a mate of degree $b$ exists, the zero set of $\nu^*G$ is all of $\nu^{-1}(C)$, and the Cartier zero divisor is pure of dimension one on $S$. It follows that $(\nu^{-1}C)_{\mathrm{red}}=c$ with no extra inverse points. Intersecting with $H$ gives $\operatorname{div}(\nu^*G)=bc\sim bH$. This gives Cartierness of the multiple $bc$.
3. **Smooth passage on the resolution.** The strict transform $\widetilde c$ maps isomorphically to $c$. A local function at a singular point of $S$ restricting to a uniformizer on $c$ pulls back with positive order on every exceptional prime over the point. The order on $\widetilde c$ is one, so the lift passes transversely through a smooth point of one exceptional prime. Pulling back the divisor of the mate gives $\widetilde c+Z\equiv L$ with effective rational exceptional $Z$ and $ZE_i=-\widetilde cE_i$.

Writing $\epsilon=-Z^2=\widetilde c Z$, adjunction gives the shared constraint

$$
\widetilde c^2=4-\epsilon,\qquad \epsilon+K_MZ=2\pi.
$$

For a nonnormal quartic, the ruled-surface inequality with $\delta=L\widetilde c=4$ and $A=-K_ML=6-2\pi$ forces rationality independently of the mate. Indeed on a nonrational ruled surface of base genus $g>0$ it gives $L^2\ge A\delta+(2g-2)\delta^2$, whereas $A\delta>4$. The complete system on $S$ has $h^0(S,H)=6-\pi$ by restricting to a general section, using $H^1(\mathcal O_S)=0$ from the rational resolution.

## Normal quartics

Jaffe's Theorem B excludes a quartic with only rational singularities, since $C$ fails linear normality. The Ishii–Nakayama classification of the remaining normal quartics is used over $\mathbb C$. Positive-genus ruled cases have ruling degree at most three. The rational cases have $K_M=-E$ for an effective exceptional divisor $E$ with $d=-E^2\in\{1,2,3\}$ and $\rho(M)=10+d$. The argument descends a hypothetical pair and its radical-equality witnesses to a finitely generated field and embeds it into $\mathbb C$ to obtain the full algebraically closed characteristic-zero statement.

The positive-definite exceptional matrix $B=(-E_iE_j)$ and passage vector $m_i=\widetilde cE_i$ determine the coefficients of $Z$ by $B^{-1}m$. If $t=\widetilde cE$, the adjunction and Cauchy–Schwarz bounds give $t+\epsilon=6$ and $t^2\le d\epsilon$. The whole correction vector matters. Its least common denominator gives the degree of an actual compressed mate by numerical-to-linear equivalence on the rational resolution, pushforward to the normal surface and ambient lifting. For the ADE points, Jaffe's local pairs bound total correction by $RP/(R+P)$ when their total root rank is bounded by $R$ and their total first-normal order by $P$.

| Exceptional support of $E$ | Final contradiction |
| --- | --- |
| Irreducible | Smooth passage gives $t=1$ and correction $1/d$ on that exceptional prime. The rest would require $5-1/d$ from ADE points with $R\le8+d$ and $P\le7$. The bound is strictly smaller for $d=1,2,3$. |
| Reduced and reducible | The support has a cycle intersection graph, including the two-prime intersection-two case. Exact enumeration of the cyclic matrices, passage positions and ADE correction columns leaves five numerical rows. Four have denominator two and would give a quadric mate. The final row has a $\left(2,2,5,2\right)$ cycle for $d=3$, six $A_1$ points and an end $A_2$ point. Actual ideal vanishing would require defect at least $6/2+1/3=10/3$ against an available budget of three. |
| Nonreduced | The support is a rational SNC tree, with positive coefficients satisfying $Ba=(b_i-2)_i$ for $b_i=-E_i^2$. The tree calculation keeps the full inverse-column denominators. Independent mate exclusions through degree five, including P-040, leave only Type D with $t=2$. Its presentation gives $\mathfrak m_p\mathcal O_M=\mathcal O_M(-E)$ for the irrational singularity. Smooth passage gives $t=1$. |

The use of P-040 in the nonreduced case is an input from the independent multiplicity-five proof, [Quasiprimitive Multiplicity Five on the Rational Quartic](Quasiprimitive%20Multiplicity%20Five%20on%20the%20Rational%20Quartic.md). This dependency is essential when using R-0001 to deduce the degree bound.

## Nonnormal quartics

| Normalized sectional genus | Geometry and decisive checks |
| --- | --- |
| $0$ | The complete system gives a normal minimal-degree surface of degree four in $\mathbf P^5$. The possibilities are the two smooth scrolls, the Veronese surface and the cone $S(0,4)$. The scroll proof uses the full degree-three conductor scheme, including its nonreduced cases, to compress powers to a quadric mate or contradict immersion. For the Veronese, regular projection pencils have three Jordan types. Fiber counts or a nonzero conductor jet exclude each, while pencils singular in every member give a quadric image. On $S(0,4)$ the class group forces $c\sim H$, so $c$ avoids the vertex. In the base plane quartic, multibranch points violate full inverse support. At a singleton singular branch, differentiating the descended unit times a power gives tangency to the projection kernel, contradicting immersion. |
| $1$ | The complete system gives a degree-four ADE del Pezzo surface in $\mathbf P^4$. The $D_5$ root lattice gives a Cartier double $2c\sim2H$. Its ribbon can have nilideal $\mathcal O(-6)$. Restriction identifies the five anticanonical sections with those of the rational normal quartic. The actual projection deletes its middle coordinate. In equations $z^2-Az-R_1=Lz+R=0$, the full conductor is $(L,R)$. The five partitions of the omitted-coordinate derivative quartic are checked against this algebra and the fixed projection center. Squarefree and $[2,1,1]$ use actual projection fibers. The $[4]$ and $[3,1]$ partitions force a singular line, and $[2,2]$ uses quadratic trace and norm to exclude every positive power. |
| $2$ | The complete adjoint pencil $f=K_M+L$ gives plane conics. Writing $\lambda=K_MZ$, the intersection constraints give $\lambda+\epsilon=4$, $\lambda^2\le\epsilon$ and $\lambda\ge0$ integral, yielding $(\lambda,\epsilon)=(0,4)$ or $(1,3)$. The full downstairs conductor is a reduced line and its pulled ideal gives an actual lift to the ambient blowup along that line. The strict transform there is normal Gorenstein ADE. The normalization $S$ can have different singularities. |

In genus two, the **bisection** $(\lambda,\epsilon)=(0,4)$ yields a degree-two Stein cover of $\mathbf P^1\times\mathbf P^1$ and an actual Cartier double $2c\sim2H$ on $S$. Purity and the Hilbert polynomial give nilideal $\mathcal O(-8)$. The map from the ambient conormal $\mathcal O(-7)^{\oplus2}$ to this line must be generically nonzero, but its Hom space vanishes.

In the **section** case $(1,3)$, the conductor line meets $C$ in length three. It is a ruling of the unique quadric, cutting $t^3-as^3=0$ in the standard coordinates, with either three distinct contacts or an endpoint of triple contact. For distinct contacts the actual exceptional conductor divisor is of bidegree $(2,2)$ and the inverse-chain bound gives

$$
\operatorname{coeff}_B Z
=\frac{(n+1-k)/(n+1)}{3-n/(n+1)-m/(m+1)}<1
$$

for contact position $k$ on a chain of length $n$ and second length $m\ge0$, contradicting $\lambda=1$. At the triple endpoint, the actual first normal coefficients and ADE attachment positions determine the correction. The doubled-horizontal case uses its cubic normal coefficient, including repeated roots and the point at infinity. Its allowed $A_3,A_5,A_7$ attachments yield total correction at most $5/2$ against the required three. The sources give the local equations for those attachments.

## Characteristic and verification scope

[Explicit positive-characteristic pairs for the monomial quartic](Explicit%20positive-characteristic%20pairs%20for%20the%20monomial%20quartic.md) constructs an actual quartic carrier in every positive characteristic. Derivatives of descended powers can vanish when the exponent is divisible by the characteristic. Characteristic two changes the conormal splitting, and characteristic three makes the ruling trisecant inseparable. The normal and nonnormal cases above preserve their individual hypotheses.

The pinned result uses exact numerical certificates and focused geometric proofs. The proof owner's verification distinguishes reconstructed graph checks, the restricted weighted simple-elliptic chart, and the recovered genus-one partition certificate. The degree-four theorem closes the fixed quartic-carrier branch. Higher-degree carriers and arbitrary characteristic-zero pairs remain a separate existence question.

## Sources

- `Mathematical Research Notes/_sources/Extraction continuation/Math Automation/RESEARCH_RECORD.md`, P-004–005 at lines 244–290, P-011 at lines 850–907 and P-040 at lines 3590–3634. These supply low-degree and multiplicity-five inputs available in the archive.
- `Mathematical Research Notes/_sources/Extraction continuation/Math Automation/LITERATURE_LEDGER.md`, lines 347–369 and 401–423, for Jaffe and the historical quartic-pair and cubic-carrier theorems. [Jaffe, Theorem B](https://arxiv.org/abs/alg-geom/9410008)
- Ishii and Nakayama, *Classification of normal quartic surfaces with irrational singularities*, Main Theorem and §2.4. [Published article](https://www.jstage.jst.go.jp/article/jmath1948/56/3/56_3_941/_pdf)
- STCI repository at commit e35c79833eae0bc40fcfb452c5f44910fec4ccc8. Scope and factors are in [R-0001](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/results/quartic_carrier_exclusion.md). The case arguments, numerical certificates and verification boundaries are in [the proof, §§1–9](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/arguments/carriers/quartic_carrier_proof.md) and [the audit, pilot section](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/investigations/proof-audit/cross-repo-audit.md#pilot-degree-four-and-the-partial-degree-five-exclusions).
