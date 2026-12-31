# Homogeneous multiplication and extensions on the broken quadric

30 December 2026 · Research note · characteristic zero for the polarized multiplication and ruling-bundle conclusion

## Conclusion

There are three distinct pieces of geometry. The full broken quadric carries one common quadric-adic filtration, with every normal step costing two degrees of the homogeneous equation. On an individual component a normal symbol has forced vanishing along the attachment boundary; removing that prescribed vanishing recovers the same balanced biform on the original quadric. Multiplication in the **filtered**, rather than just associated-graded, equation ring is canonically described in characteristic zero by the simultaneous contractions of the two ruling directions. Higher terms are synchronized on every component, including triple attachments.

Extensions across components are genuinely different from extensions on each component. In particular all ruling line bundles from \(Q\) extend separately on each component, but their common gluing on the first thickening of the full broken quadric recovers the already known nonzero ruling-imbalance class. Finally, restricting a module to an individual thickened component introduces a precisely calculable normal-action defect even for a free module. These universal attachment terms must not be mistaken for defects of an actual defining pair.

These statements develop the model and connect earlier project results; no STCI exclusion or new positivity estimate is sought.

## 1. Inputs and existing theory

Use the universal space of the preceding note STCI-moving-axes-universal-base-scheme.md. Write \(Q=\mathbf P^1_A\times\mathbf P^1_B\), \(q=x_{00}x_{11}-x_{01}x_{10}\), \(H=\mathcal O_{\mathbf P^3}(1)\), \(M=\operatorname{Bl}_{\Delta_Q}(Q\times Q)\), \(Y\) its joining-line projective bundle and \(e:Y\to\mathbf P^3\) evaluation. Set \(\mathcal L=e^*H\). The divisor
\[
 D=e^*Q=S_1+S_2+R_A+R_B
\]
is simple normal crossings; \(S_i\) is the endpoint section and \(R_A,R_B\) are inverse images of the respective ruling divisors of \(M\). Locally evaluation is \((U,V,x,y,z)\mapsto(U,V,q=xyz)\), with any nonvanishing factors regarded as units. Write \(D_i\) for any of the four components, \(e_i:D_i\to Q\), and
\[
 B_i=(D-D_i)|_{D_i}
\]
for its attachment boundary (only nonempty intersections are included).

The established ingredients are the conormal algebra of a Cartier divisor ([Stacks, Effective Cartier divisors and invertible sheaves](https://stacks.math.columbia.edu/tag/0C4S), [normal cone](https://stacks.math.columbia.edu/tag/062Z)); the classical characteristic-zero harmonic decomposition (also the two-dimensional Cauchy decomposition), see Giorgio Ottaviani, [Harmonic Decomposition of Polynomials](https://people.dimai.unifi.it/ottaviani/harmonic_decomposition.pdf); and classical normalized binary transvectants, e.g. Abdesselam–Chipalkatti, [The higher transvectants are redundant](https://www.numdam.org/item/AIF_2009__59_5_1671_0/), Ann. Inst. Fourier 59 (2009), on the Cauchy and transvectant formalism. We use only polarization and the elementary determinant contraction to derive the specific product formula, not their redundancy theorem.

Most importantly the project already has the characteristic-zero first-order and all-order Picard nonlifting calculation (with a precise characteristic-p version), punctured extensions, and actual homogeneous two-column matrices on multiple quadrics: [punctual_quadric_extensions.md](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/arguments/normal-geometry/punctual_quadric_extensions.md), especially §§2–6. Its first-order class is calculated by the square-zero units sequence ([Stacks, Lemma 37.4.1](https://stacks.math.columbia.edu/tag/0C6Q)) and the discrepancy \(x_{00}x_{11}/(x_{01}x_{10})\). We transport this *existing* calculation to the broken quadric, to understand where gluing enters; we do not rederive it or generalize its STCI consequences.

These theories already solve the abstract graded pieces, classical polynomial decomposition and linear-bundle lifting on the multiple quadric. The remaining point here is the geometric relationship to individual attachments, synchronized multiplication and the artificially introduced component restriction defects. No novelty claim is made for the standard algebraic machinery.

## 2. One filtration, compatible thickened pieces

For integers \(d\ge 0\), let \(S_d=H^0(\mathbf P^3,\mathcal O(d))\), with \(S_d=0\) for negative degrees. The homogeneous \(q\)-adic filtration is
\[
 F^jS_d=q^j S_{d-2j},\qquad
 \operatorname{gr}^j S_d\simeq H^0(Q,\mathcal O_Q(d-2j,d-2j)).
 \tag{1}
\]
Use the exact quadric restriction sequence and \(H^1(\mathbf P^3,\mathcal O(k))=0\).

Since \(e\) is flat, \(nD=e^{-1}(nQ)\) scheme-theoretically for every \(n\ge1\). The proper flat map \(e_D:D\to Q\) has four-component SNC surface fibers: two blowups of \(Q\) at the evaluated point and two products of the rulings through that point, as in the earlier note. All pieces, their pairwise intersection curves and their triple points have no higher structure-sheaf cohomology. The incidence complex consists of two triangles sharing an edge, hence has cohomology just \(k\) in degree zero. The usual alternating resolution of the SNC fiber proves \(H^0(\mathcal O_{\text{fiber}})=k\) and \(H^r=0\) for \(r>0\). For \(e\) the fibers off \(Q\) are smooth quadrics, with the same conclusion. Proper flat cohomology and base change give
\[
 Re_*\mathcal O_Y=\mathcal O_{\mathbf P^3},\qquad
 R(e_D)_*\mathcal O_D=\mathcal O_Q,\qquad
 R(e_{nD})_*\mathcal O_{nD}=\mathcal O_{nQ}.
\]
For the last identity one can also use the Cartier sequence and flat base change in the form of the two-term resolution of \(\mathcal O_{nQ}\) before applying projection formula (avoiding any flatness assumption on the immersion \(nQ\hookrightarrow\mathbf P^3\)). Consequently the \(n\)-jet section space on the full broken divisor is exactly
\[
 \boxed{H^0(nD,\mathcal L^d)=S_d/q^n S_{d-2n}.}\tag{2}
\]
The transition from order \(j\) to \(j+1\) has kernel \(\mathcal L^{d-2j}|_D\), whose \(H^1\) vanishes because \(H^1(Q,\mathcal O_Q(k,k))=0\) for every integer \(k\). Thus every globally compatible jet of this ambient degree lifts additively; for \(j>d/2\) no new sections appear. This does not assert multiplicative splitting.

There is an intrinsic simultaneous gluing description of every finite thickening. The augmented complex
\[
 0\to\mathcal O_{nD}\to\bigoplus_i\mathcal O_{nD_i}
 \to\bigoplus_{i<j}\mathcal O_{nD_i\cap nD_j}
 \to\bigoplus_{i<j<k}\mathcal O_{nD_i\cap nD_j\cap nD_k}\to0
 \tag{3}
\]
is exact, using the scheme-theoretic intersections of the thickened components and the alternating restriction maps. There is no quadruple intersection. To verify it, on a monomial chart the intersection of the ideals \((x_i^n)\) is their product. A monomial survives on precisely the components whose relevant exponents are below \(n\). Its complex is the augmented simplex on that set, hence exact. Localization preserves the calculation. The same argument works for distinct positive thicknesses if needed. Twisting by \(\mathcal L^d\) preserves exactness. In particular, (2) is exactly the space of degree-\(d\) sections on all thickened components agreeing on their thickened pairwise intersections; the triple intersections record the usual compatibility.

## 3. The geometric cost of a normal layer

Suppose \(F=q^jF'\) with \(F'\in S_{d-2j}\) and \(f=F'|_Q\). For a nonzero \(f\), the order of the pullback on each \(D_i\) is exactly \(j\), as every \(D_i\to Q\) is dominant. Divide \(e^*F\) by the \(j\)-th power of the canonical section cutting out \(D_i\) and restrict to \(D_i\). This is its \(j\)-th component-normal symbol, a section of \(\mathcal L^d(-jD_i)|_{D_i}\). Since \(D=\sum D_i\) and \(\mathcal O_Y(D)=\mathcal L^2\), one obtains
\[
 \boxed{\sigma_{i,j}(F)=s_{B_i}^{j}\,e_i^* f, \qquad
 \mathcal L^d(-jD_i)|_{D_i}
 \simeq \mathcal L^{d-2j}|_{D_i}(jB_i).}\tag{4}
\]
Here \(s_{B_i}\) is the canonical boundary section. Locally this is precisely division of \((xyz)^j\) by \(x^j\), leaving \((yz)^j\).

On every component the symbol therefore has **forced** order \(j\) on every incident attachment boundary. At a triple point it contains the two boundary factors simultaneously; these are not residual contact orders and cannot be charged or optimized independently. After removing the prescribed boundary vanishing, the symbol is the pullback of the *same* biform \(f\) of bidegree \((d-2j,d-2j)\) on \(Q\). Conversely every such biform lifts to \(F'\) by the quadric restriction sequence, giving exactly this single synchronized collection. Equation (4) applies to an actual element in filtration level \(j\); for a general equation the \(j\)-th higher coefficient requires a choice of lift of previous layers, which we make precisely below. It is not legitimate to take arbitrary affine Taylor coefficients in \(q\) as intrinsic biforms of bidegree \((d-2j,d-2j)\).

At associated-graded level multiplication is now immediate:
\[
 (s_{B_i}^{j}e_i^*f)(s_{B_i}^{k}e_i^*g)
   =s_{B_i}^{j+k}e_i^*(fg).
\]
This gives the leading symbol of a product. The higher terms are not described by multiplication in the normal cone alone.

## 4. A canonical geometric splitting and its higher multiplication

Work in characteristic zero. Write
\[
 A_r=H^0(Q,\mathcal O_Q(r,r))=
 \operatorname{Sym}^r V\otimes\operatorname{Sym}^r W
\]
for two 2-dimensional spaces of binary linear forms (with determinant lines trivialized compatibly with \(q\)). The restriction \(S_r\to A_r\) has the natural polarized section \(\ell_r\): for a pure tensor \(a^r\otimes b^r\),
\[
 \ell_r(a^r\otimes b^r)=L_{a,b}(X)^r,\qquad
 L_{a,b}(X)=a^{\mathsf T}X b.
\]
Equivalently symmetrize all pairings of the two lists of \(r\) factors. Pure powers span, and polarization gives the well-defined linear section, equivariant for the two ruling groups. The harmonic description is \(\ell_r(A_r)=\ker\Delta\cap S_r\) with \(\Delta=\partial_{00}\partial_{11}-\partial_{01}\partial_{10}\). Every section uniquely decomposes
\[
 \boxed{F=\sum_{i=0}^{\lfloor d/2\rfloor}q^i\ell_{d-2i}(f_i),\qquad f_i\in A_{d-2i}.}\tag{5}
\]
This is the classical harmonic (or Cauchy) direct sum. Uniqueness also follows by restricting to Q, subtracting the chosen lift, dividing by q, and repeating. This choice respects the two rulings, not a chosen transverse splitting along the specific curve \(C\).

For two binary forms of degrees \(r,s\), use the normalized order-\(k\) transvectant \(T_k\) characterized on pure powers by
\[
 T_k(a^r,c^s)=[a,c]^k a^{r-k}c^{s-k}.
\]
The normalization is the usual alternating contraction divided by the falling factorials \(r^{\underline{k}}s^{\underline{k}}\); it is defined for \(0\le k\le\min(r,s)\). On biforms define the simultaneous contraction \(\mathcal T_k\) by applying this order in **both** ruling factors, extended bilinearly. It maps \(A_r\times A_s\to A_{r+s-2k}\) with determinant twists understood. Let \(\gamma_{r,s,k}\) be
\[
 \gamma_{r,s,k}=
 \frac{r^{\underline k}s^{\underline k}}
 {k!\,(r+s-2k+2)(r+s-2k+3)\cdots(r+s-k+1)}
\]
(empty product 1 for \(k=0\)). Then
\[
 \boxed{\ell_r(f)\ell_s(g)
 =\sum_{k=0}^{\min(r,s)}\gamma_{r,s,k}\,
 q^k\ell_{r+s-2k}(\mathcal T_k(f,g)).}\tag{6}
\]
This is the classical simultaneous contraction law in our normalization; here is a short proof to fix every coefficient. The operator \(\Delta\) kills \(L_{a,b}^r\) (its coefficient matrix is rank one). The commutator \([\Delta,q]=E+2\), with \(E\) the Euler operator, gives \(\Delta(q^k H_n)=k(n+k+1)q^{k-1}H_n\) for a harmonic homogeneous \(H_n\). Applying \(\Delta^k\) to the product and restricting to \(Q\) therefore isolates the \(k\)-th layer with scalar \(k!(r+s-2k+2)\cdots(r+s-k+1)\). On pure powers direct determinant contraction gives
\[
 \Delta^k(L_{a,b}^r L_{c,d}^s)
 =r^{\underline k}s^{\underline k}
 [a,c]^k[b,d]^k L_{a,b}^{r-k}L_{c,d}^{s-k}.
\]
Its restriction to \(Q\) is the simultaneous normalized transvectant with the specified scalar. Pure powers span, proving (6). Terms beyond \(\min(r,s)\) vanish by the same calculation. All displayed scalars are nonzero in characteristic zero.

The elementary first instance is the geometric exchange of two Segre pairings:
\[
 x_{00}x_{11}
 =\tfrac12(x_{00}x_{11}+x_{01}x_{10})+\tfrac12 q .
\]
The first term is the polarized lift of the product on \(Q\); the second is a genuinely higher-order term. There is no section of \(S/(q^2)\to S/(q)\) as a graded algebra: it would be the unique lift on linear generators, and would incorrectly force their determinant difference to vanish modulo \(q^2\). Thus the additive splitting of the homogeneous layers is not an algebra splitting.

For general \(F,G\) with decompositions (5), of degrees \(d,e'\), the coefficient of \(q^l\) in their product in this same splitting is
\[
 \boxed{(FG)_l=\sum_{i+j+k=l}
  \gamma_{d-2i,e'-2j,k}\,\mathcal T_k(f_i,g_j).}\tag{7}
\]
This is an all-degree formula for the actual divided multiplication, not only its lowest-order symbol. The geometric meaning is that a jump by \(k\) layers is produced by a contraction of order \(k\) in each ruling at once, and costs \(2k\) additional homogeneous degrees. A contraction in just one ruling does not furnish another balanced \(q\)-layer.

Under evaluation \(q=xyz\), the jump by \(k\) multiplies the product by that common normal monomial to power \(k\); in component \(D_i\) its leading contribution at the new order \(l\) carries the boundary factor \(s_{B_i}^l\) from (4). This last statement concerns the symbol of the individual \(q^l\)-summand, or the actual first surviving layer after lower layers cancel, not an assertion that an arbitrary product has independent component jets given just by associated-graded symbols. Formulas (5)–(7) give the full pullback polynomial, whose higher component jets include the variation of the lower-layer lifts themselves.

## 5. A genuine gluing phenomenon: extensions of ruling bundles

This is a useful calibration against known project mathematics, not a proposed impossibility argument. Let \(N=\mathcal O_Q(s,t)\). Put \(p_i:Y\to Q\) for the two marked-point maps and write \(\mathcal A_i=p_i^*\mathcal O_Q(1,0)\), \(\mathcal B_i=p_i^*\mathcal O_Q(0,1)\). The following global line bundles on \(Y\) restrict to \(e_i^*N\) on the respective components:
\[
\begin{array}{c|c}
 S_1 & \mathcal A_1^{s}\mathcal B_1^{t}\\
 S_2 & \mathcal A_2^{s}\mathcal B_2^{t}\\
 R_A & \mathcal A_1^{s-t}\mathcal L^t\\
 R_B & \mathcal B_1^{t-s}\mathcal L^s
\end{array}
\]
Indeed on an endpoint \(e=p_i\); on a ruling the appropriate \(A\) or \(B\) coordinate is shared and the other factor is obtained from the hyperplane bundle. Consequently **every** bidegree, balanced or not, extends separately to every thickened component, even to arbitrary orders, by these explicit extensions. They need not agree on the thickened overlaps.

The project’s first-order calculation on \(2Q\) is
\[
 \delta_Q(N)=(s-t)\gamma,\qquad
 0\ne \gamma\in H^2(Q,\mathcal O_Q(-2,-2)) .
\]
Since \(R(e_D)_*\mathcal O_D=\mathcal O_Q\), projection formula gives an isomorphism
\[
 H^2(Q,\mathcal O_Q(-2,-2))
 \xrightarrow{e_D^*} H^2(D,\mathcal O_D(-D)).
\]
Naturality of the exact sequence of units for first-order thickenings therefore gives
\[
 \boxed{\delta_D(e_D^*N)=(s-t)e_D^*\gamma.}\tag{8}
\]
In characteristic zero a common extension to \(2D\) exists precisely for the diagonal bidegrees; these already extend via \(\mathcal L^s\). This is a case where all four individual extensions exist but cannot glue, and the gluing class is exactly the original ruling imbalance. For arbitrary thickness applied to pullbacks of ruling bundles, the same argument at each layer works: \(H^1(D,\mathcal O_D(-jD))=0\) and \(H^2(D,\mathcal O_D(-jD))\) identifies with the cohomology on \(Q\) by the same projection formula. Lifts, when they exist, are unique up to isomorphism; induction and naturality preserve the known finite-order Picard lifting condition on \(nQ\). In particular one can transport the project's positive-characteristic divisibility criterion too if desired; this paragraph uses only the geometry and the prior criterion, not characteristic-zero polarization.

A telling connection to the marked quartic: if a coefficient in \(A_{d-2i}\) is divisible on \(Q\) by \(h^j\), where \(C=(h=0)\) has class \((1,3)\), its primitive quotient is in
\[
 H^0(Q,\mathcal O_Q(d-2i-j,d-2i-3j)).
\]
These twists have imbalance \(2j\); further \(q\)-normal steps change both degrees equally and preserve this imbalance **if the same C-divisor factor is retained**. Thus the geometric reason individual component lifts need not combine is visible before any special quartic, sextic, or multiplicity calculation. This is a description of line-bundle extension, not a statement that the primitive factor of an arbitrary actual equation spans an invertible sheaf on the higher thickening. Earlier punctured MCM and matrix examples demonstrate why that distinction is essential. The product operators (7) can change the order of divisibility by \(h\), and no independence of the \(h\)-orders of the split coefficients is assumed.

## 6. Separate true normal-action defects from universal boundary terms

The thickened union \(nD\to nQ\) is flat, but an individual component \(nD_i\to nQ\) is not flat along its attachment boundary (when \(n\ge2\)). This is visible in the normal action even for \(\mathcal O_{nD_i}\) itself. Fix \(1\le j<n\). Locally write \(q=x_i b\), where \(b\) is the product of the equations of the other components, and work modulo \(x_i^n\). Since \(b\) is a nonzerodivisor modulo powers of \(x_i\),
\[
 \operatorname{Ann}(q^j)= (x_i^{n-j}),\qquad
 q^{n-j}\mathcal O_{nD_i}=x_i^{n-j}b^{n-j}\mathcal O_{nD_i}.
\]
In intrinsic form the discrepancy is
\[
 \boxed{
 \frac{\operatorname{Ann}_{\mathcal O_{nD_i}}(\mathcal I_D^j)}
      {\mathcal I_D^{n-j}\mathcal O_{nD_i}}
 \simeq
 \mathcal O_{jD_i\,\cap\,(n-j)(D-D_i)}(-(n-j)D_i).
 }\tag{9}
\]
The intersection in (9) is scheme-theoretic; the formula follows by identifying the numerator with \(\mathcal O_{jD_i}(-(n-j)D_i)\) using multiplication by \(x_i^{n-j}\), then quotienting by the factor \(b^{n-j}\). In the special case \(j=1\) the defect is supported on \((n-1)B_i\) inside the reduced \(D_i\), twisted by \(-(n-1)D_i\). It is present with no defining pair at all.

Equivalently, locally over \(nQ\) the periodic resolution of \(\mathcal O_{jQ}\) with alternating maps \(q^j,q^{n-j}\) computes its first Tor against \(\mathcal O_{nD_i}\); the result is (9), with the source twist \(\mathcal L^{-2j}\) in global notation. This records exactly the reference nonflatness. There is no such defect for the full \(\mathcal O_{nD}\): multiplication by \(q\) is the normal Cartier action before quotienting by \(q^n\), so the annihilator equals the corresponding power ideal there.

For an actual homogeneous pair whose intersection scheme lies on \(nQ\), let \(\mathcal M\) be its ideal module inside \(\mathcal O_{nQ}\) (or any coherent module there). Flat pullback to \(nD\) preserves the genuine quotient
\[
 \operatorname{Ann}_{\mathcal M}(q)/q^{n-1}\mathcal M
\]
from the project’s actual-column account, and more generally preserves all normal-action kernels, images and the associated graded modules. In particular after passing to the true \(q\)-graded pieces, the individual components see their pullbacks over \(Q\). Restricting the **ungraded** module to \(nD_i\) is different: component Tor terms can interact with the actual defect. Equation (9) evaluates the universal free-module reference; no additive formula subtracting it from the defect of an arbitrary module is asserted. Nor does tensoring (3) with an arbitrary nonflat module automatically preserve exactness. The derived restrictions, or an explicit analysis of their Tor terms, are needed for that comparison.

This identifies a concrete reason one must work with the full thickened union when following higher multiplication, rather than attributing every apparent layer excess on the individual components to the original homogeneous equations.

## 7. What has become ready for subsequent study

The three operations are now distinct and compatible:

1. **Filtration:** every normal step has a balanced loss of two degrees and forced boundary factors on the individual surfaces.
2. **Multiplication:** formula (7) computes the actual higher normal corrections as same-order contractions of both ruling directions. It can be applied to the actual combinations and cancellations of the homogeneous equation columns, not only to their initial forms.
3. **Extension:** separate lifts of primitive unbalanced coefficients can exist; the common gluing remembers the already established ruling-imbalance class. Nonflat restrictions also create the explicit boundary defects (9), which are distinct from true defects of the originating ideal.

The next development, without claiming an obstruction, would be to follow the same true filtered ideal through (7) and the thickened-overlap complex (3), tracking which terms remain when lower layers cancel and which component defects come only from (9). This would connect the project’s two-column normal-action quotient and its higher multiplication maps to the universal attachment geometry. We have not yet proved such a formula for general nonflat module gluing or a new constraint on existence of homogeneous pairs. The construction requires neither a special degree nor a special multiplicity. Polarized multiplication as written requires characteristic zero; the Cartier filtration, thickened gluing and reference Tor calculation do not.
