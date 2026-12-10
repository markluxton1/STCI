# Socle Layers and Euler Characteristic

The generic transverse length records how thick a curve is. The distribution of that length among normal layers, together with the degrees and point torsion of those layers, has to reproduce the arithmetic genus of the actual complete intersection. This is where local order jumps can be compared with global geometry.

## The socle gives a line with known degree

Let $Y=V(F_a,G_b)$ in $\mathbf P^3$ have sole smooth reduced support $C$ of degree $e$ and genus $g$. Write $J=I_C\mathcal O_Y$, $n=ab/e$, and $d=\max\{j:J_\eta^j\ne0\}$ at the generic point $\eta$ of $C$. Put $L=e(a+b-4)-(2g-2)$. Finite duality for $C\hookrightarrow Y$ and complete-intersection adjunction give
$$
\operatorname{Ann}_Y(J)\simeq\omega_C(4-a-b),\qquad
\deg\operatorname{Ann}_Y(J)=-L.
$$
Purity forces $J^{d+1}=0$ everywhere. Consequently $J^d$ is a line subsheaf of this socle with the same generic fiber. Write $J^d=\operatorname{Ann}_Y(J)(-D)$ for an effective divisor $D$. Torsion in intermediate **quotients** of the powers can still occur.

## The exact budget

For $L_j=J^j/J^{j+1}$ write $T_j$ for its point torsion, $B_j=L_j/T_j$, and $h_j=\operatorname{rk} B_j$. Suppose every torsion-free quotient $V$ of $\operatorname{Sym}^jN_{C/\mathbf P^3}^{\vee}$ has $\deg V\ge-\lambda j\operatorname{rk} V$. A globally generated twist of the conormal supplies such a $\lambda$. Define
$$
M=\sum_j jh_j,\qquad
\Delta=\sum_j(\deg B_j+\lambda jh_j+\operatorname{length}T_j).
$$
Each of the degree corrections and point lengths is nonnegative. Add Euler characteristics of the actual layers to get $\chi(\mathcal O_Y)=n(1-g)-\lambda M+\Delta$. Adjunction for the CI gives the same characteristic as $-ne(a+b-4)/2$. At the generic point the transverse Artin CI is Frobenius. Annihilator orthogonality gives $2M\le nd$ by comparing complementary powers. Combining the two calculations gives
$$
n(\lambda d-L)=\lambda(nd-2M)+2\Delta .
$$
Thus the genus pays for both the asymmetry of generic layers and defects at closed points. The number $d$ is the actual generic Loewy index.

For $C_0$ in characteristic different from two, [The monomial quartic and its normal bundle](The%20monomial%20quartic%20and%20its%20normal%20bundle.md) gives $\lambda=7$. With $\mu=7d+14-4(a+b)$ the left side is $n\mu$, and the top layer gives $0\le\deg D\le\mu$. Characteristic two has a different conormal splitting.

## What equality controls

If $\lambda d=L$, the generic symmetry becomes exact and every layer has its minimum degree and zero torsion. Multiplication pairs $L_i$ with $L_{d-i}$ into the socle. The pairings are perfect generically, and their determinants have degree zero, so they are perfect on the entire curve. This makes the full associated graded algebra Gorenstein everywhere. On the balanced rational quartic each $L_j(7j)$ is then trivial, so this normalized graded algebra is constant. The argument concerns the associated graded algebra of an actual thickening. An embedded retraction and a splitting of the filtered algebra require further information.

Even with a positive budget, if the generic normal algebra is graded Gorenstein, the complementary multiplication maps between the bundles $B_i$ and $B_{d-i}^\vee\otimes J^d$ are generically isomorphisms. The sum of their torsion cokernel lengths is $2\sum_j\operatorname{length}(T_j)-n\deg D$. This places a bound on the defect divisor of the actual top power. It also explains why a jump measured in one layer cannot be treated as a free change to the local equations.

## The first exceptional divisor as a second measurement

For a proper pair in a smooth projective threefold with sole smooth support $T$ and cycle $c[T]$, let $r,s$ be the two orders, $A_i=\deg(\mathcal O(D_i)|_T)$, and choose a line bundle $M_T$ of degree $\lambda$ with $N_{T}^{\vee}\otimes M_T$ nef. The complete strict intersection on the blowup is an effective cycle on the exceptional divisor $E$. It pushes to $(c-rs)[T]$. Its intersection with $E$ is $A_1s+A_2r-rs\deg N_T$. Pairing with the nef class $-E|_E+\pi^*M_T$ gives
$$
A_1s+A_2r\le\lambda c+(\deg N_T-\lambda)rs .
$$
Every vertical fiber has degree one against that nef class, so it occupies part of the bound even if it vanishes under pushforward. This extends the divisor computation in [First Normal Factors on the Blowup](First%20Normal%20Factors%20on%20the%20Blowup.md). The socle identity uses the whole filtration, including the higher jets that the exceptional cycle alone leaves undetermined. See [Full Initial Ideals and Actual Generators](Full%20Initial%20Ideals%20and%20Actual%20Generators.md) and the separate pencil calculation in [The Genus Budget of a Quartic Pencil](The%20Genus%20Budget%20of%20a%20Quartic%20Pencil.md).

## Sources

- Checkpoint · `Third Pass - Normal filtrations and invariant limits.md`.
- R-0032 and its proof, including the reflection argument, the sharp codimension-two Hilbert bounds, and the audit of equality and torsion. [Statement](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/results/full_conormal_socle_budget.md) · [Proofs and audit](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/arguments/normal-geometry/socle_and_loewy_bounds.md)
- R-0094, with the projective bundle convention and the vertical contribution. [Exceptional inequality](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/results/sole_support_blowup_inequality.md)
- Cohen–Macaulay duality used in the full equality analysis. [Stacks Project, Lemma 47.16.7](https://stacks.math.columbia.edu/tag/0B5A)
