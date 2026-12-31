# Degeneration of Group Laws and Quartic Arrangements

Research note • 4 December 2026 • Scope: group-law degeneration, quartic descent, and the geometry of arrangement parameters. Work over an algebraically closed field of characteristic zero unless stated otherwise.

**Main conclusion.** There is a natural one-parameter degeneration of the multiplication law to addition, compatible with the three-factor descent model. It gives a flat projective family of multiplication graphs and a geometric deformation of the conic fibers. However, the degree-three power map drops to a degree-one map on the additive open fiber. The missing bidegree is carried by boundary fibers, not by a smooth additive quartic. This is the central constraint any application to complete intersections must address.

Sources: [Chow Forms and Cross-Ratio Geometry]; [STCI Obstruction Framework]; recovered formulas from the December 3–4 conversation Descent To Arrangements. The source Pages are historical: the later repository result R-0089 reportedly disproves universal M₁=0 (see §8). No such vanishing is assumed here.

## 1. Literature first: what is already solved

The group-scheme deformation itself is classical. For any ring R and λ∈R, the smooth affine commutative group scheme G^(λ)=Spec R[x,(1+λx)⁻¹] has law x⊕y=x+y+λxy, identity 0, inverse −x/(1+λx). Where λ is invertible it is Gₘ by x↦1+λx; where λ=0 it is Gₐ. This is the elementary one-dimensional input to Sekiguchi–Suwa theory (and the deformation to the normal cone of the identity in Gₘ). See Mézard, Romagny and Tossici, [Sekiguchi–Suwa theory revisited, JTNB 26 (2014), 163–200](https://jtnb.centre-mersenne.org/articles/10.5802/jtnb.863/), and Sekiguchi–Suwa, [A note on extensions of algebraic and formal groups, V](https://www.jstage.jst.go.jp/article/math1924/29/2/29_2_221/_article/-char/en). These results solve the existence of the abstract group-law deformation, not its compatibility with a degree-four embedded curve or a CI realization.

The symmetric quadratic-algebra model below is the one recovered from Descent To Arrangements. It keeps both endpoint marks on equal footing. The projective graph and divisor computations are elementary applications of this theory and flatness of relative effective Cartier divisors (see [Stacks Project, Tag 056P](https://stacks.math.columbia.edu/tag/056P)). No literature novelty is claimed for these calculations; the quartic-specific compatibility with CI equations is the remaining question.

## 2. Recovering the original three-factor dictionary

Use the source Pages' convention:

```math
C_{u,v}=[s^4:s^3t:u st^3:v t^4],\quad q=u/v,\quad h=u^2/v,\quad Q_q: x_1x_2=q x_0x_3.
```

On the x₀≠0 chart, use a=x₁/x₀, b=x₂/x₀, c=x₃/x₀. The descent map to three projective lines is the closure of the rational map ([x₀:x₁],[x₀:x₂],[x₀:x₃]); one can resolve its base loci by taking its graph closure. Do not assume that this is a specified sequence of ordinary blowups of P³ without checking the original blowup dictionary. The equation on the torus is ab=qc. For C₁,₁, r=t/s, the triple is (r,r³,r⁴). For Cᵤ,ᵥ the triple is (r,ur³,vr⁴). On a fixed carrier Q_q, replacing the second and third affine coordinates by b/u and c/v gives the standard product law on that component. For a whole arrangement these rescalings need not be common; this is important.

Writing the first two factors as [A:U],[B:V] and the third as [D:W], the graph of the weighted multiplication is UVD=qABW. Its projection to the first two factors is the blowup of the two base points of the product pencil (0,∞) and (∞,0). The three-factor presentation is symmetric in the sense that on the open group one can solve for any factor using multiplication and inverse; the choice of output is not intrinsic.

## 3. The two endpoint weights and the coefficient conic

Recover the normalization from the descent conversation by introducing homogeneous coefficient coordinates [R:X:Y] and [S:T] on the source:

```math
[S:T]\longmapsto[S^4R:S^3TX:ST^3Y:T^4R],\qquad D_q=V(XY-qR^2)\subset\mathbb P^2_{[R:X:Y]}.
```

For RXY≠0, substitution in Q_q gives S⁴T⁴(XY−qR²)=0, so D_q is precisely the conic of normalized coefficient triples on that carrier. It lives in coefficient space, not inside the original P³ as a subcurve of C. Its open R≠0 has coordinates (X/R,Y/R) with product q; it is a Gₘ-torsor, and becomes Gₘ after choosing a base point. For q≠0 it is smooth. The missing points R=0 are [0:1:0] and [0:0:1]. For q=0 it becomes the union of two lines. At R=0 the quartic parametrization has common factors or degenerates; its raw image is not its flat limit.

To relate it precisely to the source Pages' transverse parameters, put x=X/R, y=Y/R. Reparametrization r↦r/x normalizes the x₁ coefficient to 1, giving u=y/x³, v=1/x⁴, hence u/v=xy=q. The map from D_q° to the fixed-q translate locus is a μ₄ quotient on geometric points: (x,y)↦(ζx,ζ⁻¹y) for ζ⁴=1. Thus the conic is a useful finite cover of the one-dimensional spectral fiber, not a new independent spectral coordinate. The entire transverse space is still two-dimensional.

```math
\begin{array}{c|ccc}
\text{chart}&\text{first transverse ratio}&\text{second transverse ratio}&\text{remaining ratio}\\
\tau=T/S&x_1/x_0=x\tau&x_2/x_0=y\tau^3&x_3/x_0=\tau^4\\
\sigma=S/T&x_1/x_3=x\sigma^3&x_2/x_3=y\sigma&x_0/x_3=\sigma^4
\end{array}
```

The (1,3) and (3,1) weights are exchanged at the two ends. On Q_q ≅ P¹×P¹, with Segre coordinates a,b and c=ab/q, the curve has projection degrees (1,3). Its divisor class in the convention O(d₁,d₂) is (3,1), because the first projection degree is d₂; exchanging rulings gives (1,3). The degree 4 in P³ is the sum of the projection degrees, while genus (3−1)(1−1)=0. Keep local endpoint weights, projection degrees, and divisor-class conventions distinct: they encode the same asymmetry in different ways.

## 4. Symmetric deformation: two boundary points merge

Let δ be an affine parameter and use the rank-two algebra R_δ=k[ε]/(ε²−δ). Its projectivized units form the group G_δ=P¹\V(A²−δU²). Multiplication of A+Uε gives the law

```math
[A:U]*_\delta[B:V]=[AB+\delta UV:AV+BU],\quad e=[1:0],\quad [A:U]^{-1}=[A:-U].
```

Norm multiplicativity proves closure and the quadratic algebra proves associativity. The family is smooth over A¹_δ (an open of a smooth P¹-bundle). For δ≠0, after adjoining η with η²=δ, the coordinate r=(A+ηU)/(A−ηU) identifies the group with Gₘ. The two excluded points A=±ηU map to 0 and ∞; they coalesce at [0:1] when δ=0. At δ=0 the affine coordinate z=U/A gives ordinary addition. Over the δ-line without the quadratic base change the generic torus need not be split; over the η-line it is split off zero.

On the open group, the symmetric law is z⊕δ w=(z+w)/(1+δzw) wherever the denominator is nonzero. After δ=η² and λ=2η, the coordinate x=U/(A−ηU) satisfies 1+λx=r. Thus this model is the standard G^(λ) degeneration in a different compactification/trivialization. The construction does not distinguish either endpoint, and inversion exchanges them.

## 5. The additional P¹ parameter and the graph surfaces

Use the same three projective factors as the recovered descent model, with output [D:W]. The family of graph surfaces over A¹_δ is

```math
\mathcal S_\delta:\quad W(AB+\delta UV)=D(AV+BU).
```

Over the parameter P¹_[d:e], δ=d/e, take the single equation W(eAB+dUV)=eD(AV+BU). Every fiber is a nonzero section of O(1,1,1), so the family is a relative effective Cartier divisor in a flat product and is flat. The fiber at [1:0] is the reduced union UVW=0 of three coordinate surfaces. This extension is a chosen projective graph compactification, not a smooth group scheme on all of P¹. No nontrivial algebraic group law is everywhere regular on projective P¹.

For δ≠0 the graph is the blowup of P¹×P¹ at the two distinct opposite endpoint pairs, hence a smooth degree-six del Pezzo surface. Indeed the pencil (AB+δUV, AV+BU) has those two reduced base points. At δ=0 they collide at (∞,∞). In local coordinates a=A/U, b=B/V, the base ideal (ab,a+b) has length two; the graph is its blowup. With W=U=V=1 the equation near output infinity is ab=D(a+b), an ordinary double point in characteristic zero (nondegenerate quadratic form). Thus the additive graph is not a smooth copy of the original quadric or its generic blowup. The singularity records the collision of the endpoint pairs.

**Conic interpretation on the graph.** Fix a group-valued output [D:W]=[1:c]. The fiber in the first two factors is the (1,1) equation AV+BU=c(AB+δUV). Its coefficient matrix has determinant δc²−1; for c in the affine group chart (1−δc²≠0) it is a smooth projectivity graph, hence a plane conic in the Segre embedding of P¹×P¹. At δ=0 it becomes z+w=c on the affine chart and its projective closure is still a smooth (1,1) conic. In multiplicative coordinates it is the compactification of r₁r₂=r₃, precisely the same product-fiber geometry as XY=qR² in §3 after matching the output value and coordinates. The normalized coefficient conic and the ambient ruling conic are isomorphic fiber models, not literally the same embedded conic. This gives a direct interpretation of the conic as a torsor under the group acting by (g,g⁻¹) on the two inputs.

## 6. Deform the quartic simultaneously: power maps and the degree obstruction

On the open group the canonical curve is the homomorphism g↦(g,[3]g,[4]g), with [4]g=g*[3]g. The multiplicative fiber is (r,r³,r⁴); the additive fiber is (z,3z,4z). Its first two coordinates are the Segre model of the quartic. For a fixed-q translated component one can also use g↦(g,k*[3]g,g*k*[3]g), with a group-valued shift k. For multiple components, k and the spectral output normalization must be transported jointly; no single component-dependent coordinate change identifies the entire arrangement.

```math
\begin{aligned}
[3]_\delta[A:U]&=[A^3+3\delta AU^2:3A^2U+\delta U^3],\\
[4]_\delta[A:U]&=[A^4+6\delta A^2U^2+\delta^2U^4:4A^3U+4\delta AU^3].
\end{aligned}
```

For δ≠0 these are degree 3 and degree 4 morphisms of the compactified line (in the split coordinate they are power maps). At δ=0 they acquire common factors A² and A³, respectively; after cancellation they are degree one, as required by the additive group in characteristic zero. This is not a mere change of coordinates on a family of smooth quartics.

### Exact flat limit on the fixed Segre quadric

Let [B:V] be the [3] output. The closure of its graph over A¹ is cut out by

```math
V(A^3+3\delta AU^2)-B(3A^2U+\delta U^3)=0.
```

It has constant divisor class (3,1) and is flat by the relative Cartier divisor criterion. At δ=0 its equation factors as A²(AV−3BU)=0. Hence the special fundamental cycle is Γ_[3]₀ + 2L, where Γ_[3]₀ is the (1,1) graph of z↦3z, and L={A=0} is a ruling fiber of class (1,0). Under Segre, the degree-four curve degenerates to a smooth conic plus a doubled ruling line (as a cycle; the displayed divisor specifies its scheme structure on the quadric). Swapping the rulings gives the opposite bidegree (1,3) and opposite boundary fiber. The arithmetic genus remains zero. The additive conic alone has degree two, and cannot be the entire flat quartic limit.

### Three-factor limit: retaining the fourth-power direction

The cycle of the closure in (P¹)³ has constant multidegree (1,3,4). In the split base change δ=η², the special cycle is Γ_add + 2L₂ + 3L₃, where Γ_add is the closure of (z,3z,4z), and L₂={∞}×P¹×{∞}, L₃={∞}×{∞}×P¹. Here is a cycle-level justification: away from A=0 the limit is Γ_add. At A=0 the graph equation forces either B=0 or D=0 (set A=0, U≠0 in S₀), so only L₂ and L₃ can be additional curve components. The generic graph closure is integral and flat over the parameter DVR (torsion-free); properness preserves the degrees of the pullbacks of O(1) from all three factors. The first degree forces Γ_add to occur once, and the second and third degrees force multiplicities 2 and 3. This does not identify embedded points or the entire limiting scheme. Projection to the first two factors contracts L₃ and recovers exactly the previous cycle. This is why the third factor matters even when the Segre quadric records only two.

## 7. Group law on C and coalescing cross ratios

The fixed smooth rational quartic minus its two marked endpoints is isomorphic to Gₘ, by r=t/s, after choosing the identity r=1. It cannot itself acquire an additive group law while both punctures remain distinct: its coordinate ring k[r,r⁻¹] has nonconstant units, unlike k[z]. The family above changes the marked boundary; the underlying normalization remains P¹, but the two deleted sections meet. Its additive fiber describes the open part of the limiting degree-two main component, not the original punctured quartic with unchanged embedding.

Multiplicative translations in the split coordinate become addition in the contraction chart. If g_i has coordinates r_i=1+λz_i with z_i extending across λ=0, then

```math
\frac{r_j}{r_i}=1+\lambda(z_j-z_i)+O(\lambda^2),\quad \prod_i r_i^{n_i}=1+\lambda\sum_i n_i z_i+O(\lambda^2).
```

This is the infinitesimal version of the source Page's marked cross-ratio geometry: relative multipliers contract to additive differences. It requires a common centering and scaling, and only configurations approaching the identity at the chosen rate survive in the finite additive chart. Generic fixed unequal q-values do not all do so. If spectral q_i are used as the r_i, the transformed binary form is λ^(−m)H_Z(1+λZ,1)=∏(Z−z_i)^{n_i}. This is a coordinate transformation of the existing cycle invariant, including repetitions; it is not a new realizability equation.

Likewise the invariant differential is dz/(1−δz²), or (2η)⁻¹dr/r after the split base change. It has two simple poles for δ≠0 and becomes dz, with a double pole at the merged infinity. Thus the pole order is conserved in the coalescence even though the separate residue conditions change. This suggests comparing the Rosenlicht dualizing condition of the source Page with higher principal parts at a merged boundary. It does not imply that the weighted differential extends as a regular dualizing section of a CI.

## 8. What this says (and does not say) about arrangements and STCI

The original Chow restriction on the source Page's joining surface S₁ is R_Z|S₁ ≍ (bc)^{3m} H_Z(bc,ad), with H_Z(A,B)=∏(A−q_iB)^{n_i}. The separate third-axis restriction detects h_i=u_i²/v_i. Both coordinates and their pairing must be retained; a degeneration of q alone loses information. A family of fundamental cycles has Chow limits, with the degrees and boundary multiplicities from §6. But a cycle does not specify the nilpotent structure of a nonreduced CI. A family of ambient projective automorphisms on the punctured base is not automatically an automorphism over the special fiber; limiting equations may acquire common factors and residual components.

**Correction to the historical source Pages.** The recovered December 3 repository-status message identifies R-0089 as a quartic–quintic CI with cycle 3[C₁,₁]+2[C₁,₋₁], and M₁=3−2=1. It reports that the same equations specialize in characteristic two to sole support C. This makes the universal characteristic-zero CI ⇒ M₁=0 claim false, not an open target. The precise equations and current repository proof were not independently audited for this Page. The Chow identities and the weighted Rosenlicht equivalence on reduced support remain valid; the counterexample refutes the claimed implication to the latter, not the equivalence itself. The example also warns against interpreting additive centering as a universal CI restriction. For a proper CI the inequality m_C(F,G)≤ab/4 is immediate from degree; the significant remaining question is the geometry of its equality case in characteristic zero.

**Concrete obstruction to the naive strategy (proved in this model):** the additive curve on a fixed Segre quadric does not preserve the original (1,3)/(3,1) type by itself. Any deformation that discards the boundary lines has changed the degree and cannot establish a statement about the original quartic arrangements. More generally, on a fixed P¹×P¹ any subgroup graph of a Gₐ homomorphism Gₐ→Gₐ in characteristic zero has degree (1,1) if nonzero; a degree-three homomorphism is impossible. A varying compactification, extra boundary components, or another geometric mechanism is necessary.

**Potential connection, not a theorem:** the collision converts the endpoint weights and logarithmic pole data into boundary multiplicities and higher principal parts. These may furnish an interface between the three-factor descent and the finite-CI dualizing/jet machinery in the Obstruction Framework. Nothing computed here forces a nontrivial constraint on the CI image or excludes m[C].

## 9. Prioritized research steps and exit criteria

1. **Recover the exact global blowup dictionary.** Identify the graph closure of P³⇢(P¹)³ used in the descent discussion, including its exceptional divisors, the pullback of O_P³(1), and the transforms of Q_q. Verify how inversion exchanges the two endpoint charts and how the coefficient conic sits in this model. Exit: a common birational diagram with all divisor classes and no privileged coordinate introduced ad hoc.

2. **Transport the joint arrangement, not individual curves.** Construct a single family of carriers and coefficient conics with group-valued shifts/parameters, preserving the joint (q,h) pairing. Determine which families of translates admit finite additive limits and which escape to the boundary. Use the projective graph and conic fibers above as the common test geometry. Exit: an actual family over a DVR or an explicit obstruction to such a common family.

3. **Track the boundary cycle and scheme under the descent map.** The main conic + doubled ruling line calculation and the additional third-factor multiplicity are the starting cases. For weighted unions and moving shifts, compute how the boundary cycle changes; compare the Chow form and the limiting scheme on a common resolution. Exit: a functorial account of the missing degree that distinguishes genuine cycle equality from loss under projection.

4. **Bring actual CI equations into the degeneration.** Use the R-0089 counterexample as a control (after checking its proof home), then study how a flat limit of the two-equation ideal behaves under the same common degeneration. Check saturation, common factors, excess intersection and the finite-duality inclusion rather than inferring CI from the Chow cycle. Exit: a CI-specific constraint on boundary distributions or a precise demonstration that the proposed constraint is automatic.

5. **Test the equality case rather than resurrecting M₁=0.** Ask whether any resulting boundary invariant distinguishes m[C] from mixed-support cycles of the same degree, and whether it is stable under collisions and arbitrary bidegree. If it does not constrain the actual CI ideal, stop this route as an obstruction argument. In parallel, compare the invariant differential degeneration with the endpoint conductor/principal-part pairing only if it is supported by the common family.

## 10. Verification ledger

| Statement | Status |
| --- | --- |
| Multiplication-to-addition group-scheme degeneration | Established, classical |
| Symmetric projectivized-unit model and flat P¹ graph family | Explicitly verified above |
| D_q coefficient conic and μ₄ quotient | Direct calculation in recovered parametrization |
| Smooth conic fibers of the graph for group-valued outputs | Direct calculation |
| (3,1) flat limit = (1,1) conic + twice a ruling fiber | Exact divisor calculation |
| Three-factor cycle = additive main component + 2L₂ + 3L₃ | Cycle-level argument above, not full scheme analysis |
| Cross-ratio contraction and invariant differential limit | Direct calculation, requires chosen center/base change |
| Universal CI moment-zero assertion | Refuted according to recorded R-0089; proof home not re-audited |
| Common global deformation respecting arbitrary translated arrangements and CI equations | Open in this note |
| New STCI obstruction from the additive boundary | Speculative; no claim of proof |

Source and scope limitations: both requested Pages were directly read; the Descent To Arrangements formulas and R-0089 update were recovered from conversation excerpts, not a complete transcript or current repository audit. The chosen projective graph at parameter infinity and the Segre specialization are explicit models, not claimed to be the unique compactification. The main calculation concerns the normalization and cycle geometry; no general conclusion about flat limits of two-equation ideals is asserted.
