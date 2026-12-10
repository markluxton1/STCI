# Space-curve STCI problem and literature

**P-001, scope of the Math Automation record.** Let $k$ be algebraically closed and $I_C\subset k[x_0,x_1,x_2,x_3]$ the saturated homogeneous prime of an integral projective curve. The general question asks whether there always exist two homogeneous forms with

$$
V_+(F,G)=C,\qquad \sqrt{(F,G)^{\rm sat}}=I_C.
$$

The projective equality also identifies the affine cones, since the origin belongs to both. Thus one may use the equivalent $\sqrt{(F,G)}=I_C$ here. The statement includes singular integral curves. Kneser's three-surface bound and the height-two lower bound give $\operatorname{ara}_+(I_C)\in\{2,3\}$. For a proposed pair with sole support $C$ the two forms have no common factor. The proper intersection has degree $ab$, so $\deg C\mid ab$ by Bézout. More generally its cycle is $m[C]+R$ with residual degree $ab-m\deg C$. [Hartshorne–Polini, introduction and §7](https://arxiv.org/abs/1907.05472)

The archived search through September 30, 2026 leaves the general problem open in characteristic zero, already for the smooth complex curve $C_0=[s^4:s^3t:st^3:t^4]$. Eisenbud–Harris, Example 3.13 and Proposition 3.14, explicitly give the four minimal ideal generators and the unresolved two-form question. Murayama's April 2026 notes retain the open status. The **current STCI repository** fixes this embedded $C_0$ and studies proper surface pairs, their actual cycle multiplicities and residual support. Its characteristic-zero question remains open with both defining degrees at least five by [Quartic carriers for the monomial quartic in characteristic zero](Quartic%20carriers%20for%20the%20monomial%20quartic%20in%20characteristic%20zero.md). [Eisenbud–Harris](https://www.ams.org/bookstore/pspdf/gsm-250-prev.pdf) · [Murayama, Question 2.6.40](https://www.math.purdue.edu/~murayama/ma665.pdf) · [Pinned project statement](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/README.md)

## What the established general results cover

- **Projective positive cases.** Plane curves, twisted cubics and scheme-theoretic complete intersections give basic cases. Robbiano–Valla include arithmetically Cohen–Macaulay monomial space curves. For a smooth rational quartic, $h^0(C,\mathcal O_C(1))=5$ while ambient linear forms supply only four sections, so it is neither linearly normal nor arithmetically Cohen–Macaulay. [Robbiano–Valla](https://doi.org/10.1007/BFb0061654) · [Hartshorne–Polini, Example 3.4](https://arxiv.org/abs/1907.05472)
- **Affine theorems.** Forster, Theorem 5.2, gives an STCI for lci curves in affine space, using the Ferrand double and affine vector-bundle results with Szpiro and Mohan Kumar. The projective rank-two bundle construction gives a thickening as a section's zero scheme. Two projective hypersurfaces require a splitting of the bundle for that construction or another way to obtain homogeneous equations with the correct boundary. Cowsik–Nori's theorem cuts out pure affine curves in $\mathbf A^n$ by $n-1$ equations in positive characteristic. The affine cone of a projective space curve has dimension two, and working in an affine chart requires a further boundary test. See [Affine Charts and Fixed-Degree STCI](Affine%20Charts%20and%20Fixed-Degree%20STCI.md). [Forster](https://www.mathematik.uni-muenchen.de/~forster/eprints/Compl_inter.pdf) · [Szpiro](https://mathweb.tifr.res.in/sites/default/files/publications/ln/tifr62.pdf) · [Cowsik–Nori](https://doi.org/10.1007/BF01390268)
- **Recent affine and commutative-algebra scope.** The 2026 Mandal–Zinna journal theorem assumes a three-dimensional affine algebra over a characteristic-zero $C_1$ field, with height-two lci ideal, free conormal and torsion Grothendieck-group class. Their separate November 2025 preprint states a more general dimension-three affine result. Neither hypothesis applies wholesale to the dimension-four homogeneous ring. Hassanzadeh's residual-intersection theorem produces a perfect subideal with the same radical under Serre conditions. Recovering two homogeneous generators requires additional structure. [Mandal–Zinna journal article](https://doi.org/10.1016/j.jalgebra.2025.10.042) · [Separate preprint](https://arxiv.org/abs/2511.07589) · [Hassanzadeh](https://arxiv.org/abs/2409.05705)
- **Published cohomological criterion.** For an integral curve here, the second vanishing theorem already gives $H^i_{I_C}=0$ for $i>2$. Hartshorne–Polini's form of Hellus's theorem then asks for codepth two of the graded module $H^2_{I_C}$, equivalently a homogeneous coregular sequence of length two. Quasi-cyclicity is necessary. The constant-coefficient étale calculations for smooth curve complements stay within the cohomological bound for a cover by two affine opens. [Hartshorne](https://annals.math.princeton.edu/1968/88-3/p03) · [Walther–Zhang, §4.1.1](https://arxiv.org/abs/2106.09796) · [Hartshorne–Polini, Theorem 3.1 and §4](https://arxiv.org/abs/1907.05472) · [Lyubeznik](https://annals.math.princeton.edu/1993/137-1/p02)

## Published quartic exclusions

| Result | Hypotheses and conclusion | Reference |
| --- | --- | --- |
| Cubic carrier of any mate degree | Over an algebraically closed field of characteristic zero, no smooth rational quartic is an STCI on a cubic. | [Craighero–Gattazzo (1989)](https://www.numdam.org/item/RSMUP_1989__81__171_0/) |
| Specific $(3,4)$ and $(4,4)$ exclusions | For characteristic different from two and three, Craighero excludes $(3,4)$ for $C_0$, Stagnaro excludes cubic–quartic osculation along all smooth rational quartics, and Craighero–Gattazzo exclude $(4,4)$ for $C_0$. Some of the proofs also record characteristic-three constructions. | [Craighero (1981)](https://www.numdam.org/item/RSMUP_1981__65__177_0/) · [Stagnaro (1983), Thm. 3](https://media.accademiaxl.it/memorie/S5-VVII-P1-2-1983/Stagnaro51-87.pdf) · [Craighero–Gattazzo (1986)](https://www.numdam.org/item/RSMUP_1986__76__177_0/) |
| Two binomials | In characteristic zero a projective monomial space curve cut out by two binomial surfaces is an ideal-theoretic CI. The four generators of $I_{C_0}$ exclude this possibility. | [Thoma (1989)](https://doi.org/10.1090/S0002-9939-1989-0984817-6) |
| Extremal bigraded components | For a defining pair for $C_0$, the two lowest components in its natural bigrading share a nonunit divisor in $I_{C_0}$, as do the two highest components. This is a necessary condition. | [Hellus–Hübl (2016)](https://arxiv.org/abs/1312.7661) |
| Almost-Cartier and ordinary carriers | For $C$ meeting $\operatorname{Sing}(X)$ at finitely many points, a mate on $X$ exists exactly when $r[C]=m[H]$ in $\operatorname{APic}(X)$ for positive integers $r,m$. On a carrier with at most ordinary singularities and ordinary nodes in characteristic zero the degree–genus bound excludes smooth rational quartics that meet the singular locus finitely. | [Hartshorne–Polini (2015), Prop. 7.1 and Cor. 7.9–7.10](https://arxiv.org/abs/1301.3222) |

## The finite reductions and their hypotheses

Jaffe's Theorem X and §13, remark 4, assume a smooth non-CI curve and no common singular point of the two surfaces. For degree four and genus zero the necessary degree pairs, ordered by the smaller degree, are

$$
\begin{gathered}
(3,4),(3,8),(4,4),(4,7),(6,26),(9,48),(10,28),(12,18),\\
(13,16),(17,220),(18,118),(19,84),(20,67),(22,50),(28,33).
\end{gathered}
$$

The theorem states no characteristic-zero requirement, and the source separately notes the characteristic-zero cubic exclusions and characteristic-two $(4,4)$ example. The lack of a general monotonicity result for the sequence of infinitely-near types is one limitation of extending the method. Jaffe's separate characteristic-zero Theorem B excludes a quartic carrier with only rational singularities for a quartic of genus zero, by linear normality, without requiring the two surfaces to lack a common singularity. [Jaffe (1995), Thm. 11.11 and §13](https://arxiv.org/abs/alg-geom/9410008)

Ellia's Corollary 16 assumes a **primitive** presentation in characteristic zero. From the fifteen preliminary pairs in Lemma 4 it excludes $(3,4),(3,8),(4,4),(13,16),(28,33)$. The archive's summary retained $(28,33)$, which is excluded in the published final list. The remaining ten pairs are necessary candidates on the primitive locus. [Ellia (2015), Lemma 4 and Cor. 16](https://arxiv.org/abs/1409.3801)

The archive's constructive characteristic-$p$ result for the **whole** smooth rational-quartic family is [Cuspidal projection in positive characteristic](Cuspidal%20projection%20in%20positive%20characteristic.md). Published Hartshorne–Moh monomial existence and [Explicit positive-characteristic pairs for the monomial quartic](Explicit%20positive-characteristic%20pairs%20for%20the%20monomial%20quartic.md) apply to $C_0$ in particular. A universal projective statement in positive characteristic was absent from the archive's checked sources.

## Sources

- `Mathematical Research Notes/_sources/Extraction continuation/Math Automation/RESEARCH_RECORD.md`, lines 9–110, P-001 and K-001–002. These reconstruct the broad Math Automation problem and date the literature assessment.
- `Mathematical Research Notes/_sources/Extraction continuation/Math Automation/LITERATURE_LEDGER.md`, lines 9–182 and 313–527. Dated statements of scope and primary citations.
- `Mathematical Research Notes/Extraction continuation/Math Automation - STCI literature scope and precise hypotheses.md`, §§ Projective status and broad results and Affine results and the projective gap.
- `Mathematical Research Notes/Extraction continuation/Math Automation - Carrier literature and rational-quartic exclusions.md`, §§ Carrier geometry and blowups, Quartic exclusions with their precise scopes, and Positive characteristic and cohomology.
- STCI repository at commit e35c79833eae0bc40fcfb452c5f44910fec4ccc8. The fixed-curve framing and the degree filter are in [README](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/README.md) and [fixed quartic geometry, §1](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/arguments/curve/fixed_quartic_geometry.md).
