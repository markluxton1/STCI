# Cartier Compression and Conductor Descent

Fix an integral hypersurface $X=V(F)\subset\mathbf P^3_k$ of degree $a$ and an integral curve $C\subset X$ of degree $d$. A **mate** of degree $b$ is a form $G$ of that degree whose restriction to $X$ is nonzero and has zero support $C$. The exact test uses section descent for the full normalized inverse image. When $X$ is regular at the generic point of $C$, the actual local Cartier indices give a separate way to recover the minimum mate degree.

## Fixed-degree descent — P-032

Let $\nu:S\to X$ be the finite normalization, let $L=\mathcal O_X(1)$, and write $H=\nu^*L$. Put

$$
Q_X=\nu_*\mathcal O_S/\mathcal O_X,\quad
\mathfrak c=\operatorname{Ann}_{\mathcal O_X}(Q_X),\quad
\Delta=V_X(\mathfrak c),\quad
\widetilde\Delta=S\times_X\Delta.
$$

Use the full inverse support $W=(\nu^{-1}C)_{\mathrm{red}}$. If $W$ has an isolated point outside its curve components, there is no mate. The pullback of the zero scheme of a mate is an effective Cartier divisor on the integral surface $S$, whose support has pure codimension one.

Otherwise write $W=\bigcup_i\Gamma_i$. A degree-$b$ mate exists if and only if there is an effective Cartier divisor $A=\sum_i m_i\Gamma_i$ with every $m_i>0$ and an isomorphism $\mathcal O_S(A)\simeq H^{\otimes b}$ under which the canonical section $s_A$ descends to $X$. It is the sum $A$ that must be Cartier. The individual prime curves can fail to be Cartier. Both the carrier and its normalization may be singular, and the support $C$ may be singular.

Projection formula and the normalization exact sequence show that descent is equivalent to the image of $s_A$ vanishing in $H^0(X,Q_X\otimes L^{\otimes b})$. Equivalently, the restriction to $\widetilde\Delta$ must be the pullback of a section on $\Delta$. The reason is Ferrand's conductor fiber-product sequence

$$
0\longrightarrow\mathcal O_X
\longrightarrow\nu_*\mathcal O_S\oplus\mathcal O_\Delta
\longrightarrow\nu_*\mathcal O_{\widetilde\Delta}
\longrightarrow0,
$$

where the last map subtracts the two restrictions. Tensor by $L^{\otimes b}$. This tests the potentially nonreduced conductor schemes. In the transverse cusp $K[\![t^2,t^3]\!]\subset K[\![t]\!]$, with $K=k(C)$, the normalized section $t$ does not descend, while $t^2$ and $t^3$ do. The first section maps to a nonconstant element modulo the conductor $(t^2)$ upstairs, and only constants come from the downstairs conductor quotient.

In module terms, use $M_A=\nu_*\mathcal O_S(-A)$ and $I_A=\mathcal O_X\cap M_A$ inside the total quotient sheaf. A descending inclusion $L^{-b}\hookrightarrow I_A$ must have image $\mathcal O_S(-A)$ after extending the ideal to $S$. The injection $M_A/I_A\hookrightarrow Q_X$ records the descent defect. On the cusp the map $1\mapsto t$ into $tK[\![t]\!]$ has the desired upstairs image and fails to factor through the downstairs ring.

The pullback of a mate has exactly this divisor and descends automatically. Conversely a descended section lifts to a degree-$b$ form by $H^1(\mathbf P^3,\mathcal O(b-a))=0$, and finite surjectivity makes its zero support on $X$ exactly $C$. Intersection with $H$ gives the necessary degree identity

$$
ab=A\cdot H=d\sum_i m_i[k(\Gamma_i):k(C)].
$$

Here $H^2=a$ by finite birationality and the branch weights are full function-field degrees, including inseparability.

## Some mate degree on a fixed carrier

The later fixed-carrier theorem R-0003 allows an unspecified positive degree and works over any algebraically closed field for an integral Cohen–Macaulay projective surface with finite normalization and an ample $L$. Once $W$ has no isolated component, take

$$
\Lambda=\left\{(m_1,\ldots,m_s,b)\in\mathbf Z^{s+1}:
\sum_i m_i[\Gamma_i]=b[H]\text{ in }\operatorname{Cl}(S)\right\}.
$$

A vector determines an upstairs rational section up to a scalar. At each generic conductor component away from $C$ it is a unit in the semilocal normalization $B_\eta$ of the downstairs ring $A_\eta$ after trivializing $L$. The classes in $B_\eta^\times/A_\eta^\times$ define a homomorphism from $\Lambda$ to the product of the **full** unit quotients. A section in some positive power of $L$ cutting out exactly $C$ exists if and only if the kernel modulo the torsion subgroup of that product contains a vector positive on every branch. Such a vector automatically has $b>0$ by intersecting with $H$.

Torsion of the off-$C$ classes allows a common descending power there. Positivity on all inverse branches over $C$ puts a further power into the conductor there, and $S_2$ on the base extends codimension-one descent to a global section. In particular, if all nonnormality of $X$ is supported on $C$, any effective Cartier $A\sim bH$ with full inverse support produces a mate after raising the section to a sufficiently large power. The fixed-degree section still needs the original conductor test. In characteristic zero a residual root-of-unity phase can leave an additive nilpotent defect in the full unit quotient.

## The actual Cartier index — P-015 and P-032

Suppose $X$ is regular at the generic point of $C$. Hartshorne–Polini’s Proposition 7.1 gives the fixed-carrier criterion $r[C]=b[L]$ in $\operatorname{APic}(X)$ for positive integers $r,b$. A mate restricts to the effective divisor $rC$ with $dr=ab$. The converse uses the canonical section and the ambient lift. This applies to a singular integral $C$, since a height-one prime on the regular locus of a surface is Cartier. Hypersurfaces satisfy the $G_1$ and $S_2$ conditions underlying the almost-Cartier divisor theory.

Jaffe’s local-to-global sequence, as in Hartshorne–Polini Proposition 2.2(c), is exact at its first two groups:

$$
0\longrightarrow\operatorname{Pic}(X)
\longrightarrow\operatorname{APic}(X)
\longrightarrow\bigoplus_{p\in X^{(2)}}
\operatorname{APic}(\operatorname{Spec}\mathcal O_{X,p}).
$$

At points $p\in C$ where $X$ is nonregular, let $e_p$ be the order of the image of $[C]$ and set $e=\operatorname{lcm}_p e_p$, with empty lcm one. The points are finite in number and the orders divide $r$. The sequence gives $eC$ Cartier. The class of $eC$ is torsion in $\operatorname{Pic}(X)/\mathbf Z[L]$ since $r/e$ times it is $b[L]$. Hartshorne–Polini Lemma 7.6 proves this quotient is torsion-free in characteristic zero. The stronger complete-intersection theorem of Česnavičius–Scholze, Corollary 7.2.3, applies to all projective complete intersections of dimension at least two over a field and gives the same saturation in arbitrary characteristic. Therefore

$$
eC\sim nL,\qquad n=\frac{de}{a}\in\mathbf Z_{>0}.
$$

The canonical section lifts, so on this fixed carrier $n$ is the minimum mate degree and every mate degree is a positive multiple of $n$. If $X$ has minimum degree among **integral carriers occurring in a defining pair**, factor the lifted degree-$n$ equation. Each irreducible factor, paired with $F$, still meets in a curve with support $C$ by proper intersection and purity. This forces $n\ge a$ and $e\ge a^2/d$. For a degree-six minimum carrier of a rational quartic, this yields $3\mid e$, $e\ge9$, and first compressed possibility $(6,6)$. The argument allows nonnormal $X$. If $X$ is singular at the generic point of $C$, the scalar almost-Cartier relation loses the branch and gluing information of the conductor criterion.

## Hodge equality and the low-index exclusion

For a **normal** integral hypersurface over an algebraically closed field, the fixed-carrier theorem R-0113 in any characteristic gives a mate exactly when $C$ is $\mathbf Q$-Cartier and $C^2=d^2/a$. Necessity follows from $rC\sim bL$. For sufficiency, the Cartier rational class $C-(d/a)L$ is orthogonal to $L$ and has square zero. Hodge index makes it numerically trivial, and a Cartier multiple is linearly trivial by the triviality of $\mathbf{Pic}^{\tau}$ for projective complete intersections of dimension at least two. This produces the positive divisor relation whose canonical section lifts. Setting $\mu=a/\gcd(a,d)$, the primitive Weil class $\mu[C]-(d/\gcd(a,d))[L]$ then has order $e/\mu$, with $e$ the actual lcm of local indices. Computing the local indices and self-intersection on a given carrier can still require its singularity data.

For the fixed smooth $C_0$ in characteristic zero, the local Cartier powers yield a quantitative obstruction for any integral carrier regular at the generic point of $C_0$. If there is a mate of generic multiplicity $m=ab/4$, write $\mathcal O_{\mathbf P^1}(-\ell)$ for the first free conormal quotient, with $\ell\le7$. Let $A_p$ be the vanishing order of the carrier’s first normal symbol in its saturated line and $D_p^{(r)}$ the effective top-socle defect of the local Cartier multiple $rC_0$. Comparing the Cartier multiple with powers of the actual index divisor gives

$$
D_p^{(m)}=(m/e_p-1)A_p+(m/e_p)D_p^{(e_p)},\qquad
\sum_p \frac{A_p+D_p^{(e_p)}}{e_p}=\ell-\frac{16}{a}.
$$

If $e_p\le s$ everywhere for $s\ge3$, the degree bound is

$$
4a^2-(7s+6)a+16s\le0.
$$

It uses $\sum_p A_p=4a-14+\ell$. When $\ell\le6$ the normalized sum already gives a stronger bound. In the constant-direction case $\ell=7$, the symbolic-triple comparison forces a contribution of at least $1/s$ beyond $(\sum_p A_p)/s$, either through a positive primitive-index defect or through the contribution at index two.

When all actual downstairs local almost-Cartier indices are at most four, **no mate exists in any degree**. Indeed $e\mid12$, and the exact minimum degree $4e/a$ and the [exclusion of all carrier degrees through four](Quartic%20carriers%20for%20the%20monomial%20quartic%20in%20characteristic%20zero.md) reduce the ordered minimum-mate pairs to $(6,8)$ and $(8,6)$ with $e=12$. The bound $D_p^{(12)}\ge 2A_p$ contradicts the octic degree budget. In the sextic case it forces $\ell=7$, total slack one, and vanishing of the defects $D_p^{(e_p)}$. The symbolic triple is then locally primitive everywhere and its first conormal direction is constant. The [quadratic obstruction P-010](Primitive%20Triples%20and%20Quadratic%20Normal%20Transitions.md) rules this triple out. The nonnormal extension uses regularity of the relevant fractions at every height-one prime and extends by $S_2$, using the actual Cartier divisor downstairs. This bound and exclusion require the smooth fixed embedding, characteristic zero, and generic regularity along $C_0$. The general conductor criterion remains available for carriers singular along all of $C_0$.

## Sources

- § “Argument and evidence in the record” for the field-degree formula, exact conductor and module criteria, cusp, and extension to singular integral support. Research record, P-032, lines 2777–2947.
  `Extraction continuation/Math Automation - Research record - P-032 normalization and conductor criterion for singular support.md`
- § “Argument and evidence in the record” for compression and the minimum-carrier argument. Research record, P-015, lines 1279–1361.
  `Extraction continuation/Math Automation - Research record - P-015 canonical compression by the carrier Cartier index.md`
- § “Singular support and conductor descent.” Research report, §§3.8–3.11, 4–8.
  `Extraction continuation/Math Automation - Research report on global and singular-support encodings.md`
- Full inverse support, the positive-vector criterion, exact indices and the index-at-most-four argument. [R-0003 and the current fixed-carrier proof, §4](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/arguments/carriers/fixed_carrier_descent_and_cartier_models.md#4-an-exact-fixed-carrier-criterion-including-thick-support) · [R-0113, Hodge equality and exact mate degrees](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/results/normal_carrier_hodge_and_exact_index.md#statement) · [Actual almost-Cartier extension](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/arguments/carriers/normal_carrier_symbolic_torsion.md#normality-is-unnecessary-the-actual-almost-cartier-power-theorem) · [Quantitative degree bound](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/arguments/carriers/normal_carrier_symbolic_torsion.md#6-a-stronger-all-carrier-degree-index-bound) · [Bounded-index exclusion and symbolic triple, §§4–7](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/arguments/carriers/normal_carrier_symbolic_torsion.md#bounded-index-exclusion).
- Published inputs for the local sequence, fiber product and Picard saturation. [Hartshorne–Polini, Proposition 2.2(c), Proposition 7.1 and Lemma 7.6](https://arxiv.org/abs/1301.3222) · [Ferrand, Conducteur, descente et pincement, §§2.2 and 5.4](https://www.numdam.org/item/BSMF_2003__131_4_553_0/) · [Česnavičius–Scholze, Corollary 7.2.3](https://annals.math.princeton.edu/2024/199-1/p02) · [Cotner–Zavyalov, Theorem 1.1.8](https://www.cambridge.org/core/journals/compositio-mathematica/article/lefschetz-theorems-in-flat-cohomology-and-applications/8556201EDB51D7F2F76F5950A800CD64).
