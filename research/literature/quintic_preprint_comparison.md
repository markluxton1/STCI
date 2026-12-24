# The quintic exclusion and our proof for the Macaulay quartic

Source: saved `STCI-quintic-comparison.md` and `check_quintic_ADE.py`
(December 24, 2026, after the 85-file consolidation and first coverage audit).
This is a **literature comparison**, not an independent acceptance of the
full computer-assisted exclusion. On the reconciliation pass the primary
abstract, D5 Theorems 1.1–1.2, Proposition 2.6, Proposition 4.7 and the
section inequality (4.4) were checked against the cited paper; the saved
numerical script was replayed exactly. The reported D4/D5 proof comparisons
and original archive checks below are from the saved note, and are not
all reconstructed in this pass. Internal scoped theorems keep their
existing review status. A singleton degree-five proof would not exclude
the translated quartic–quintic intersection, and the unrestricted STCI
problem remains open.

Comparison of the December 16 and 21 preprints, checked December 24, 2026. All statements below concern an algebraically closed field of characteristic zero. Write $C_0=[s^4:s^3t:st^3:t^4]$, and let $C$ denote an arbitrary smooth rational quartic in $\mathbf P^3$.

**The most useful numerical comparison is exact.** In the all-Du-Val-on-$C$ part of the quintic paper, the last numerical configuration is row III of our $(5,8)$ proof. A section count eliminates all the larger least companion degrees first. Our argument for $C_0$ then finishes this branch with just the symbolic triple. The paper uses one more layer to get the result for every $C$.

## Scope and sources

- [D4, *Smooth rational quartics and set-theoretic complete intersections*](https://arxiv.org/pdf/2612.26121), Theorem 1.1 and Propositions 8.1, 8.3, 8.5. Djaljapayan excludes quartic carriers for every $C$. If a normal quintic with only Du Val points along $C$ has a companion, its least degree is a multiple of four between 8 and 672.
- [D5, *A degree bound for set-theoretic complete intersections of smooth rational quartics*](https://hexagonmath.org/pdf/2612.05475v1), Theorems 1.1–1.2. The computer-assisted preprint claims to exclude every integral quintic, including common singularities, with no upper bound on the companion. Conditional on that exclusion, factorization forces every irreducible factor of either equation to have degree at least six. Whether any presentation exists remains open.
- [Our quartic proof](../arguments/carriers/quartic_carrier_proof.md), [normal quintic–octic proof](../arguments/carriers/quintic_octic_ade_cover_and_triple.md) and [nonnormal Gorenstein proof](../arguments/carriers/quintic_gorenstein_normalizations.md) concern $C_0$ and its projective equivalents. The normal quintic–octic theorem assumes ADE singularities everywhere on the quintic. The Gorenstein hypothesis in the nonnormal theorem concerns the normalization, and the companion degree is arbitrary.

## Why the quartic proof needs another idea in degree five

On a normal quartic, D4 §3 combines the negative Milnor index $\nu_p$, gradient order $r_p$ and adjunction correction $c_p$. The total of $\nu_p+2r_p-6c_p$ is at most $19+18-36=1$. After the ruled and K3 cases, the remaining irrational point on the curve costs more than this. The corresponding quintic bound becomes $44+26-6(46/5)=74/5$. The same estimate loses its force.

For nonnormal quartics both proofs organize the normalization by sectional genus $0,1,2$. In genus two D4 §7 compresses our bisection, section and endpoint analysis into an obstruction to a section through a double fibre. In D5 §5.4 the analogous planes through the double line leave plane cubics. The geometry of the resulting fibration is essential.

## Normal quintics and the multiplication divisors

Set $H=\mathcal O_S(1)$ and $i=\operatorname{lcm}_p\operatorname{ind}_p(C)$. Under the companion hypothesis, $iC\sim(4i/5)H$ and $b_{\min}=4i/5$. On $S$ take the symbolic filtration $J_j=\mathcal O_S(-jC)$ and $L_j=J_j/J_{j+1}$. Put $L_1=\mathcal O_{\mathbf P^1}(-w)$ and let $D_j$ be the zero divisor of $L_1^{\otimes j}\to L_j$, with $e_j=\deg D_j$ and $d_{j,p}=\operatorname{mult}_pD_j$.

D5 Proposition 2.4 gives $d_{m-1,p}=(m-1)r_p-mc_p$ for a companion cutting $mC$. This is our [different–socle identity](../arguments/carriers/marked_different_and_socle.md). Our [symbolic flag](../arguments/carriers/symbolic_flag_cartier_index.md) and [cyclic-cover formula, §3.5](../arguments/carriers/normal_carrier_divisor_geometry.md) also use complementary products and sums of defects. D5 uses the local identity at **each** $h$,

$$
c_p(h)=h^2c_p-h(h-1)r_p+2\sum_{j<h}d_{j,p}.
$$

Write $K_h=5\sum_p c_p(h)$. A marked $A_{N-1}^k$ contributes $5a(N-a)/N$ to $K_h$, with $a=hk\bmod N$ in $[0,N-1]$. For $B=hC+tH$, $d=HB$, D5 §4.1.2 gives

$$
\chi(B)=5+\frac{d(d-5)-K_h}{10}.
$$

The important move is to test sections of $B$ and $H-B$ for *every* $h$. The quotient after subtracting $C$ is a line bundle on $\mathbf P^1$. Its Euler characteristic determines its section count. Serre duality requires $\chi(B)\le h^0(B)+h^0(H-B)$. D5 (4.4) substitutes upper bounds on the right.

**The double cover gives the same number.** Put $T=5C-4H$. At index 10, $T$ has order two. For a globally ADE quintic our cover weight $W$ gives $\chi(\mathcal O_{\widetilde Z})=10-W/4$. The two eigensheaves give $10-K_5/10$. Thus our $W\ge16$ is exactly $K_5\ge40$. D5 Lemma 4.2 gets this directly. When both $H\pm T$ have several sections, their products lift to a matrix of quadrics. Its minors vanish identically because their degree is four. Factorization reduces the borderline case to a difference of lines. Restriction to a plane quintic would yield two distinct linearly equivalent doubled points, impossible by gonality.

### What happened to the five candidates from December 18?

The table reruns the ADE part of D5 Proposition 4.7. Each entry counts numerical multisets of marked singularities. The columns use the paper's tests independently of the December 18 cover calculations. Counts therefore include rows previously discarded by other arguments. The first column of counts uses (4.7), the second the weaker index and correction bounds, and the third adds (4.4).

| Least degree | Initial | After bounds | After restriction |
|---:|---:|---:|---:|
| 8 | 127 | 11 | 1 |
| 16 | 1,275 | 18 | 0 |
| 24 | 1,577 | 220 | 0 |
| 28 | 36 | 15 | 0 |
| 48 | 5,619 | 47 | 0 |
| 56 | 21 | 1 | 0 |
| **All degrees, including those omitted above** | **10,709** | **466** | **1** |

**Degree 56 by hand.** The unique row after bounds is $2A_{13}^3+A_6^2+A_6^1+A_4^2+2A_1$, with $i=70$ and $(K_3,K_4,K_5)=(54,36,30)$. Take $B=4C-3H$. The formula above gives

$$
\chi(B)=\chi(H-B)=1,\qquad
\chi(B-C)=\chi(H-B-C)=2.
$$

Here $B-C$ has degree $-3$, and $H-B-C=-T$ has degree zero and is nontrivial. Neither has sections. Both restriction quotients have Euler characteristic $-1$, hence are $\mathcal O_{\mathbf P^1}(-2)$. So $h^0(B)=h^0(H-B)=0$, contradicting $\chi(B)=1$ by duality. This argument uses no special coordinate of $C_0$.

### The one surviving row

With the notation of our §4 the survivor is

$$
A_1+3A_4^1+A_4^2+A_9^1+2A_9^3.
$$

It has rank 44, index 10 and $(K_1,\ldots,K_5)=(46,54,44,46,40)$. Consequently $w=7$. At this weight $K_3=24+10e_2$ and $K_4=-44+10(e_2+e_3)$, so $(e_2,e_3)=(2,7)$.

| Our four arithmetic rows | $K_3$ | $K_4$ | $K_5$ | $(e_2,e_3)$ |
|---|---:|---:|---:|---|
| I | 34 | 36 | 40 | $(1,7)$ |
| II | 24 | 36 | 50 | $(0,8)$ |
| III | 44 | 46 | 40 | $(2,7)$ |
| IV | 34 | 46 | 50 | $(1,8)$ |

For row III the $A_1$ and $A_4^2$ each contribute a simple point to $D_2$. Our §6 forces a double endpoint on $C_0$. D5 Proposition 2.6 instead shows that $e_2=2$ at weight seven forces $e_3=3$ or $e_3\ge11$. The mechanism is a principal-parts degree gap. After the quadratic term agrees with a reference cone, the difference of cubic terms is a meromorphic section of $\mathcal O(-14)$ with poles bounded in degree by $e_3+3$. For $e_3\le10$ the difference vanishes, and the cone has $e_3=3$.

With genus-one marks allowed, 399 labelled possibilities survive the weak section test, including the single ADE row. The joint defect tests and the locations of poles exclude them. D5 §§4.3–4.4 handle higher local geometric genus separately. These steps are essential to the full claim.

## Nonnormal quintics

**Genus one.** The $A_4$ del Pezzo model agrees even in coordinates. Put $y=1$, $s=-x$, $c=-z$ in [our formulas (10)–(12)](../arguments/carriers/del_pezzo_five_a4.md). D5 §5.1 uses $(1,s,s^2,c,sc,c^2+s^3)=(Z_5,-Z_4,Z_3,-Z_2,Z_1,Z_0)$ and $(c-s^2)^5=-Q$. Our proof analyzes conductor contact and descent. D5 compares pairs of points projecting to the same point and constrains their projective scale by a fifth power.

**Genus two.** On $B=1$, put $t=C/B$, $U=A/B$, $V=E/B$ in [our toric source, §§4–5](../arguments/carriers/quintic_non_gorenstein_toric_sources.md). The surface, mark and quartic section become

$$
UV=t^5,\qquad U=\frac{t^3}{1+t},\qquad
q_B=\frac{((1+t)U-t^3)^5}{U^3}.
$$

This is D5 §5.1 case III with parameter $-1$. Cases I and II also enter the paper's analysis. For this toric source and $C_0$, [our projection argument](../results/toric_quintic_carrier_exclusion.md) aims at the stronger conclusion of extra inverse points for every admissible centre. Its combined review is marked pending.

**Genera three through five.** D5 Proposition 5.2 finishes genus three and leaves two genus-four cases, a plane conic and a line with fixed tangent plane. Sections 5.2 and 5.3 treat those. In genus five, [our rank-two conductor calculation](../arguments/carriers/quintic_genus_five_conductor.md) for $(5,8)$ forces a common zero of the three cubic coefficients of the transverse quadratic along the double line. In D5 §5.4 each such zero gives a contracted section $R_i$ on the blowup. The cubic pencil $f$ satisfies $fD+\sum\lambda_i=12/5$, where $D$ is the strict transform. Two numerical lists reach descent.

| $fD$ | $5\lambda_i$ | Orders of the degree-$4n$ companion on the line |
|---:|---|---|
| 1 | $3,4$ | $n,3n$ |
| 2 | $1,1$ | $2n,2n$ |

In each list $5D+\sum 5\lambda_iR_i\sim4H$. The line orders and a single horizontal prime give residue matching for the quartic root. Its $n$th power already descends, so D4 Lemma 4.2 handles the nilpotents. The resulting quartic contradicts D4. This is a conditional degree reduction on these two lists.

## Scope of the check

The [accompanying standard-library Python script](quintic_preprint_comparison.support/check_quintic_ADE.py) reconstructs the Du Val count from the local norm table, prints the four rows and checks the degree-56 contradiction. It assumes the geometric input. The original saved comparison reports a check of the [author's archive](https://github.com/Valjakas-Djaljapayan/rational-quartics-degree-bound) against its published SHA-256. Seven of 19 main logs were reproduced byte for byte. The runs for **quadruple** and **FixedPlane_contacts** used the original scripts. For **low**, **pencil**, **fibre_orders**, **gradient** and **pencil_edges** the saved comparison reports replacing the FLINT tree solver and SymPy inverse where applicable with exact rational linear algebra. That comparison did not rerun the other twelve main tasks or independently verify the exhaustiveness of every geometric reduction. The reconciliation pass reran only its independent ADE checker; the output reproduced 10,709, 466, 1 and the exact row-III and degree-56 controls. Replay from the repository root: `python3 research/literature/quintic_preprint_comparison.support/check_quintic_ADE.py`. This replay assumes the paper’s local mark tables, reduction hypotheses and geometric section bounds; it does not independently prove their exhaustiveness.

At degree six the preliminary argument $3\operatorname{ord}_C(F)\le\deg F$ allows order two. The multiplication line bundles above still apply with a generically smooth carrier. A pair with both orders at least two requires separate analysis. The quintic theorem also concerns a single reduced support, so our translated $(4,5)$ example is unaffected.

