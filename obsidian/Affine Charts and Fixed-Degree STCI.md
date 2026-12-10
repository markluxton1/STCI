# Affine Charts and Fixed-Degree STCI

An integral projective curve is a set-theoretic complete intersection (STCI) if two homogeneous equations have that curve as their entire common support. On an affine chart, a radical pair can define the curve correctly and still create an extra component at infinity. Across characteristics, a comparison of fibers also needs control of the degrees.

## The exact condition at infinity — P-007

Let $C\subset\mathbf P^3_k$ be integral and fix $H=(x_0=0)$ with $C\not\subset H$. Write $C^\circ=C\cap D_+(x_0)$. For nonconstant affine polynomials $f,g$, let $F,G$ be their ordinary homogenizations and denote their highest homogeneous parts by $f_{\mathrm{top}},g_{\mathrm{top}}$. Then

$$
|V_+(F,G)|=C
\quad\Longleftrightarrow\quad
|V_{\mathbf A^3}(f,g)|=C^\circ
\quad\text{and}\quad
\gcd(f_{\mathrm{top}},g_{\mathrm{top}})=1.
$$

A common leading factor cuts out a plane curve in $H$, whereas $C\cap H$ is finite. Conversely, a correct affine pair has no common affine hypersurface factor, and its ordinary homogenizations have no $x_0$ factor. Thus $F,G$ form a regular sequence. The projective intersection is pure of dimension one. Its components meeting the chart close up to $C$, and a component in $H$ would contradict the leading-form test. Purity rules out separate isolated points at infinity as well. The criterion applies to every projective defining pair for $C$, since divisibility of either form by $x_0$ would put a curve in $C\cap H$.

For the monomial quartic $C_0=[s^4:s^3t:st^3:t^4]$, the two reduced affine generators on $x_0=1$ are $x_2-x_1^3$ and $x_3-x_1x_2$. Their ordinary homogenizations are

$$
F=x_0^2x_2-x_1^3,\qquad G=x_0x_3-x_1x_2.
$$

The leading parts share $x_1$, and the projective support is $C_0\cup V_+(x_0,x_1)$. Saturating $(F,G)$ by $x_0$ recovers the closure of the affine curve and removes this extra line. The original pair fails the projective support test. More generally, if an affine pair generates the reduced affine ideal of $C_0$ and passes the leading-form test, the projective CI would be generically reduced and Cohen–Macaulay with support $C_0$, hence would equal the reduced curve. The reduced rational quartic is not a projective CI. A successful affine pair must therefore define a thickening at the generic point.

Szpiro’s affine theorem, as stated in Forster’s Theorem 5.2, supplies a radical pair for an lci curve in $\mathbf A^3$. Coprime leading parts are the additional projective requirement. In the Ferrand construction, a double structure on a projective lci curve is the zero scheme of a rank-two bundle section. Freeness on the affine chart supplies polynomial components there. Splitting on $\mathbf P^3$ would give homogeneous equations for this particular double, with Horrocks’ criterion available to test that splitting. For a smooth rational quartic, a split double would have $ab=8$, and nondegeneracy leaves $(2,4)$. On its unique smooth quadric, the class $(4,4)$ of a quartic section differs from the double class $(2,6)$ up to exchange of rulings. The Ferrand bundle for this double is therefore indecomposable. Higher generic multiplicities remain possible in the STCI question.

## Fixed degrees in families — P-013

Let $T$ be noetherian and $\mathcal C\subset\mathbf P^3_T$ a closed family. Fix $a,b>0$. The points $t\in T$ where the **geometric** fiber $\mathcal C_{\bar t}$ admits a defining pair of degrees $(a,b)$ form a constructible set.

Take $Q$ to be the product over $T$ of the two projective coefficient spaces and $Z\subset\mathbf P^3_Q$ the common zero scheme of their universal forms. The images in $Q$ of

$$
\mathcal C_Q\setminus Z,\qquad Z\setminus\mathcal C_Q
$$

record failures of the two inclusions of supports. Chevalley makes both images constructible. Remove their union and apply Chevalley to the image in $T$ of the remaining subset of $Q$. A nonempty constructible set in the geometric coefficient fiber contains a point over the algebraic closure of the residue field, so the image means geometric existence. The proof applies to any fixed finite list of degree pairs, in particular to $a,b\le B$ for a fixed $B$.

Over an integral noetherian one-dimensional arithmetic base with infinitely many closed points, such as a nonempty open of a number ring, a constructible set missing the generic point is finite and one containing it contains a nonempty open. Thus a fixed pair, or a fixed degree bound, occurs on the geometric generic fiber if and only if it occurs at infinitely many closed fibers, equivalently at all but finitely many. Infinite closed points matter to this three-way equivalence. For instance $\operatorname{Spec}\mathbf Z_{(p)}$ has only one closed point.

The positive-characteristic $(3,4p)$ construction for smooth rational quartics has unbounded second degree. Craighero–Gattazzo’s exclusion of every cubic carrier for a smooth rational quartic over an algebraically closed field of characteristic zero implies that on a number-ring model of such a quartic only finitely many reductions can have a $(3,b)$ pair with $b\le B$ for each fixed $B$. The [explicit positive-characteristic constructions](Explicit%20positive-characteristic%20pairs%20for%20the%20monomial%20quartic.md) illustrate the same distinction between existence and a degree bound that transfers to characteristic zero.

The boundary test and the [Chow identity](Chow%20Resultants%20and%20Schubert%20Pencils.md) inspect the support of a specified pair. Constructibility concerns existence in a bounded coefficient space.

## Sources

- § “Argument and evidence in the record” for the boundary proof, quartic example, and Ferrand comparison. Research record, P-007, lines 385–477.
  `Extraction continuation/Math Automation - Research record - P-007 an exact affine-to-projective boundary criterion.md`
- § “Argument and evidence in the record” for the coefficient-space argument and the arithmetic-base correction. Research record, P-013, lines 1103–1158.
  `Extraction continuation/Math Automation - Research record - P-013 fixed-degree STCI is constructible in families.md`
- P-012 for the $(3,4p)$ construction and “Affine results and the projective gap” for the literature comparison. [Forster, Theorem 5.2](https://www.math.lmu.de/~forster/eprints/Compl_inter.pdf) · [Szpiro, TIFR Lectures 62](https://mathweb.tifr.res.in/sites/default/files/publications/ln/tifr62.pdf) · [Chevalley, Stacks Project, Tag 054K](https://stacks.math.columbia.edu/tag/054K) · [Craighero–Gattazzo, theorem and hypotheses](https://www.numdam.org/item/RSMUP_1989__81__171_0/).
  `Extraction continuation/Math Automation - Research record - P-012 every smooth rational quartic is an STCI in positive characteristic.md`
  `Extraction continuation/Math Automation - STCI literature scope and precise hypotheses.md`
