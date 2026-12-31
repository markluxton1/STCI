# Chow Forms and Cross-Ratio Geometry

Research note • 26 November 2026

The central observation is that a translated-quartic arrangement has one joint Chow form, factored into individual component Chow forms. Restricting that form to a suitable surface of joining lines turns its factors into graphs of projectivities between two fixed skew lines. The pairwise cross ratios of those projectivities recover the relative spectral coordinates, giving a geometric interpretation of the first moment M₁. None of this alone establishes an obstruction to complete-intersection realizability.

Companion: [STCI Obstruction Framework], especially §§3 and 5.3. The starting geometry comes from the final exchanges of Gluing Residue Conditions (24–25 November).

# 1. Setup and established theory

Work over an algebraically closed field k of characteristic zero unless indicated. Fix the ambient coordinates, the endpoints p₀=[1:0:0:0], p∞=[0:0:0:1], and the parametrization

```math
C_{u,v}:\quad [s:t]\longmapsto[s^4:s^3t:u st^3:v t^4],\qquad (u,v)\in T=(\mathbb G_m)^2.
```

The original quartic is C₁,₁. The diagonal torus stabilizer of C has weights (0,1,3,4); using the coefficient of s³t to normalize gives the above transverse torus. Distinct parameter pairs give distinct embedded curves; away from the two endpoints the coordinate x₁/x₀ recovers the parameter r=t/s and hence u and v. The curves share exactly the two endpoints and are disjoint on the dense ambient torus. The two spectral coordinates convenient for the three complementary pairs of coordinate lines are

```math
q=u/v,\qquad h=u^2/v,\qquad u=h/q,\quad v=h/q^2.
```

The first is the parameter of the quadric pencil x₁x₂=q x₀x₃. These conventions match the spectral coordinate in the Obstruction Framework; the auxiliary letter h is used here to avoid conflicting with the earlier α,β,γ coordinates.

Classical inputs: a degree-d integral curve in ℙ³ has a Chow form, unique up to scale, in H⁰(Gr(2,4),𝒪(d)); it cuts out the divisor of lines meeting that curve. For a rational parametrization it is the resultant of the two pulled-back plane equations defining a line. Additivity of incidence cycles gives multiplicativity of Chow forms. See [Chow forms and the Grassmannian](https://doi.org/10.1016/j.jsc.2017.03.010) and [Kohn, Coisotropic Hypersurfaces in Grassmannians](https://arxiv.org/abs/1607.05932). The symmetric-power and projectivity constructions below apply these existing facts; the quartic restriction formulas are direct specializations, not claims of literature novelty.

# 2. Product coordinates and forgetting components

Let G=Gr(2,4) and W_d=H⁰(G,𝒪_G(d)). For an effective translated cycle of total weight m, write

```math
Z=\sum_{i=1}^{r}n_i[C_{u_i,v_i}],\qquad \sum_i n_i=m,\qquad [R_Z]=\left[\prod_i R_{C_{u_i,v_i}}^{n_i}\right]\in\mathbb P(W_{4m}).
```

Thus the ordered parameter space Tᵐ, with repetitions allowed, maps by multiplying Chow sections to the joint Chow space. This descends through Symᵐ(T). On geometric points it distinguishes all translated cycles: the prime incidence divisors and their multiplicities recover the curves and weights. This does not require unique factorization in an arbitrary polynomial presentation of the Plücker ring. The full Chow form determines the cycle, not the scheme structure of a thickening.

Taking only the q-coordinate gives the simpler binary-form model. The morphism Symᵐ(ℙ¹) ≅ ℙᵐ sends an unordered effective divisor to its degree-m binary form:

```math
\begin{aligned}q_i&=[a_i:b_i],\\ H_Z(A,B)&=\prod_i(b_iA-a_iB)^{n_i},\\ H_Z(A,B)&=\prod_i(A-q_i B)^{n_i}=A^m-M_1A^{m-1}B+\cdots\quad(q_i\in\mathbb G_m),\\ M_1&=\sum_i n_iq_i.\end{aligned}
```

The product-versus-projective-space distinction from the conversation is exactly the quotient (ℙ¹)ᵐ → Symᵐ(ℙ¹) ≅ ℙᵐ in this one-coordinate model. For the full two-dimensional family, use Symᵐ(T), not ℙᵐ. Two distinct curves can have equal q; furthermore, separately taking the multisets of q and h loses their pairing. Keep the joint Chow form or the marked pairs when full recovery matters.

## Forgetful maps

For an ordered configuration and a subset I of the m labeled occurrences, projection onto I is a morphism Tᵐ → Tᴵ. On its product form it simply retains the selected factors. Iterated forgetting is compatible with composition. The identical statement holds for the ordered spectral parameters in (ℙ¹)ᵐ.

```math
(C_1,\ldots,C_m)\longmapsto (C_i)_{i\in I},\qquad R_{Z_I}=\prod_{i\in I}R_{C_i}.
```

On unordered cycles there is no canonical component to delete. The natural replacement is the marked-subcycle correspondence Symᵏ(T) × Symᵐ⁻ᵏ(T) → Symᵐ(T) by addition, together with projection to the retained subcycle. For k=m−1 the marked version divides R_Z by the chosen component factor, up to scale. A repeated component loses one occurrence unless its entire multiplicity is explicitly selected. The same construction on ℙ¹ is multiplication of binary forms. This is well-defined even at collisions, unlike a rational rule that tries to label roots of an unordered form.

These operations are not forgetful morphisms on the CI locus itself: deleting a component need not leave a complete-intersection cycle. In particular, M₁(Z−[C_i])=M₁(Z)−q_i. Any future use of forgetting must track this change.

# 3. Geometry on a surface of joining lines

Choose the skew coordinate lines L=ℙ⟨e₀,e₂⟩ and L′=ℙ⟨e₁,e₃⟩. Write P=[a:0:b:0] and P′=[0:c:0:d]. The unique joining line defines a closed embedding L×L′ → G, with image a smooth quadric surface S of lines meeting both axes. Its Plücker line bundle restricts to 𝒪(1,1).

On the dense torus, the projections of Cᵤ,ᵥ onto the axes have affine coordinates b/a=u r³ and d/c=v r³. Consequently its joining-line incidence is the graph of a projectivity between the two axes:

```math
\Gamma_q:\quad bc-qad=0,\qquad \phi_q([a:b])=[a:b/q].
```

A general point of this graph represents a line meeting the quartic at three distinct points (the three cube roots of b/(au)). The graph is a (1,1) divisor. Its appearance is not the assertion that the entire quartic Chow form is a linear factor: the endpoint divisors and the projection degree must be retained.

## Exact restriction of the Chow form

The line PP′ is cut out by b x₀−a x₂=0 and d x₁−c x₃=0. Pulling back to ℙ¹ gives s(b s³−au t³) and t(d s³−cv t³). Multiplicativity of the binary resultant supplies the factors b, c and the cube of the resultant relation of the two cubics. Up to nonzero scalar,

```math
R_{C_{u,v}}\big|_S \doteq bc(vbc-uad)^3\doteq bc(bc-qad)^3,\qquad R_Z\big|_S \doteq (bc)^m H_Z(bc,ad)^3.
```

Each side has bidegree (4m,4m). The factors b=0 and c=0 are the families of joining lines through p₀ and p∞, respectively. The exponent three is an incidence multiplicity arising from the degree-three projection, not the generic scheme multiplicity of a component of Z. The formula holds as a polynomial identity even on the boundary, with the incidence interpretation of three distinct points requiring characteristic different from 3.

## Other complementary axis pairs

Switch to L₁=ℙ⟨e₀,e₁⟩ and L₁′=ℙ⟨e₂,e₃⟩, using [a:b] and [c:d] for their respective coordinates. Here the projected ratios are r and r/q. The same graph has projection degree one. The pulled-back plane equations are s³(bs−at) and t³(du s−cv t), so

```math
R_{C_{u,v}}\big|_{S_1}\doteq b^3c^3(bc-qad),\qquad R_Z\big|_{S_1}\doteq (bc)^{3m}H_Z(bc,ad).
```

This is the cleanest test surface for reading the spectral polynomial without taking a cube root. It also makes the first moment accessible directly as a coefficient of a restricted joint Chow form.

For the third complementary pairing L₂=ℙ⟨e₀,e₃⟩, L₂′=ℙ⟨e₁,e₂⟩, the projected ratios are b/a=v r⁴ and d/c=u r². The relation is a double cover in the opposite direction. The pulled-back equations b s⁴−av t⁴ and st(d s²−cu t²) give

```math
R_{C_{u,v}}\big|_{S_2}\doteq ab(bc^2h-ad^2)^2.
```

This restriction detects h=u²/v and gives the other spectral coordinate. Together the two coordinates identify each component when paired, but the two separate restrictions of an unordered arrangement generally do not identify the pairing. The full Chow form remedies that loss.

# 4. Cross ratios as relative projectivities

Two components alone are not a classical cross ratio: four marked points on one projective line are required. In our setting the axes carry canonical coordinate marks 0 and ∞ from the fixed coordinate frame. All projectivities φ_q fix those marks under the chosen identification of the two axes.

For a general point P∈L, take Pᵢ′=φ_{q_i}(P) and Pⱼ′=φ_{q_j}(P). The four points 0,∞,Pᵢ′,Pⱼ′ lie on L′. Adopt the convention cr(0,∞;x,y)=x/y in the affine coordinate with those marks. Then

```math
\operatorname{cr}(0,\infty;P_i',P_j')=\frac{(b/a)/q_i}{(b/a)/q_j}=\frac{q_j}{q_i}.
```

This is independent of the chosen non-boundary point P. Equivalently, φᵢ⁻¹φⱼ is a projectivity of L fixing its two marks; its multiplier is the inverse ratio under the corresponding convention. The cross ratio extends algebraically to 1 when qᵢ=qⱼ, but then the four points are not distinct. It does not distinguish components with equal q. Changing the order of the marks inverts the cross ratio; the convention is fixed above.

Geometrically, each component defines a ruled correspondence of lines joining the two axes; the cross ratio compares where those correspondences land over the same source point. It is not the cross ratio of two arbitrary Chow forms as points of a high-dimensional projective space, and it is not an assertion that the same line meets both curves. The two marked axes and their coordinate endpoints are part of the construction.

For four distinct spectral components, the ordinary cross ratio cr(qᵢ,qⱼ;qₖ,qₗ) also equals the cross ratio of their four images on L′, since q↦(b/a)/q is a projectivity. That four-component invariant does not require the two fixed marks, but generally forgets more information than the marked pairwise ratios. The pairwise ratios satisfy ρᵢⱼρⱼₖ=ρᵢₖ and ρᵢⱼρⱼᵢ=1.

Existing theory: [Kapranov, Chow Quotients of Grassmannians I](https://arxiv.org/abs/alg-geom/9210002) identifies the Chow quotient compactification of ordered distinct points on ℙ¹ modulo PGL₂ with the moduli of stable pointed rational curves (over ℂ). The appropriate analogy here is the marked configuration (0,∞,q₁,…,qₘ), modulo the subgroup fixing 0 and ∞, namely Gₘ. For distinct points this is an open locus of M₀,ₘ₊₂. The full torus family is two-dimensional, and a stable-curve compactification does not by itself identify its CI locus. For ordinary projective cross-ratio invariance, see [Cross Ratios of Pencils of Lines](https://homepages.inf.ed.ac.uk/rbf/CVonline/LOCAL_COPIES/MOHR_TRIGGS/node30.html).

## When the axes become coplanar

The family that persists under degeneration is the Grassmannian incidence surface of lines meeting both axes, not merely the set of literal joins of two distinct points. In the Klein-quadric embedding, each incidence condition is a Schubert hyperplane. As long as L and L′ remain distinct, the two independent hyperplanes cut a quadric surface in a moving ℙ³.

If the axes meet at P and span a plane Π, the special surface is the union of the plane parametrizing all lines through P and the plane parametrizing all lines contained in Π. Their intersection is the pencil of lines in Π through P (a ℙ¹). These are the two rulings of maximal linear planes in the Grassmannian, and the union is a reduced quadric of the same Hilbert polynomial as ℙ¹×ℙ¹. In a one-parameter degeneration of distinct skew axes to distinct intersecting axes this incidence family is flat: it remains a relative degree-two hypersurface in a ℙ³-bundle. A single ℙ² would have the wrong degree. A projectivity description on the special fiber needs extra limiting data; it is not automatically a graph between intersecting axes. This is the classical Klein-quadric construction; see [Godsil, Finite Geometry, §20.3](https://www.math.uwaterloo.ca/~cgodsil/pdfs/bigGeom.pdf).

# 5. Incidence versus transversality

A line and a curve in ℙ³ cannot be transverse in the literal tangent-space-spanning sense (their dimensions add to two, not three). Here 'simple intersection' means the local intersection subscheme is reduced, or equivalently for a smooth curve that the line is not its tangent at the intersection point. A plane can meet a curve transversely in the usual sense. A line can have several simple intersections with one curve and still be a secant, hence a singular point of its Chow divisor.

On the dense open set of the joining surface S, a line meets Cᵢ iff bc=qᵢad. If qᵢ≠qⱼ, the two projectivity graphs are disjoint there, so a line meeting Cᵢ misses Cⱼ. When qᵢ=qⱼ, the graphs coincide, and in this particular family the same generic line meets both curves at three simple points each in characteristic zero. Simplicity follows because r↦r³ is étale away from 0 and ∞. On S₁ the intersection with each graph component is a single simple point. These are special-family implications, not general implications for arbitrary lines.

The ambient Chow divisor remembers incidence. Its singular locus and differentials can distinguish secant/tangent phenomena, but they are different from transversality to a second curve. For a smooth nonplanar space curve in characteristic zero, the singular locus of the Chow hypersurface is the secant congruence (including limiting tangents); see [Kohn, Nødland and Tripoli, Secants, Bitangents, and Their Congruences](https://arxiv.org/abs/1701.03711).

## Explicit examples over ℂ

Take C₁=C₁,₁ and C₂=C₂,₁, so q₁=1 and q₂=2. On S₁ fix P=[1:1:0:0]. The graph images are P₁′=[0:0:1:1] and P₂′=[0:0:2:1]. Their cross ratio relative to 0 and ∞ is 2. The joint spectral polynomial is (A−B)(A−2B)=A²−3AB+2B².

The joining line PP₁′ has x₀=x₁ and x₂=x₃. It meets C₁ simply at [1:1:1:1], since r=1 and x₁−x₀ has a simple zero there, but misses C₂: its only candidate in the dense torus is [1:1:2:1], and neither endpoint lies on the line. This is a direct counterexample to the proposed implication that a line meeting one component simply must meet another.

The line x₀=x₁=x₃ instead meets both C₁ and C₂ simply at [1:1:1:1] and [1:1:2:1], respectively. Both intersections are away from the endpoints. The common plane x₁=x₀ is transverse at these points, but it has higher-order contact at p∞; local simplicity must not be confused with global transversality of that plane.

Even conditional on meeting both curves, simple intersection with one need not imply simple intersection with the other. The tangent line to C₁ at r=1 has affine parametrization [1:1+λ:1+3λ:1+4λ]. At λ=1 it passes through [1:2:4:5], which lies on C₁/₂,₅/₁₆ at r=2. The tangent direction of the latter is (1,6,10) in the affine coordinates (x₁,x₂,x₃), whereas the line direction is (1,3,4). It therefore meets the latter simply but is tangent to C₁. These are actual translated quartics, not an analogy using unrelated curves.

# 6. Connection to the moment and residue obstruction

The relative projectivities encode the first moment after choosing any one marked component i as reference:

```math
H_Z(A,B)=\prod_j(A-q_jB)^{n_j},\qquad \frac{M_1}{q_i}=\sum_j n_j\,\rho_{ij},\qquad \rho_{ij}=\frac{q_j}{q_i}.
```

Consequently M₁=0 is a geometric balance of the multipliers of the relative projectivities; it is independent of common rescaling of the q-values. For two reduced components it means ρ₁₂=−1, a harmonic cross ratio with the two boundary marks. For arbitrary positive weights it gives ρ₁₂=−n₁/n₂. This is a condition on cycles, not a criterion that these cycles are realizable by two equations.

The small diagonal m[C₁,₁] has all ratios 1 and M₁=m, so it fails the balance condition in characteristic zero. The same failure occurs for any arrangement having a single common q-value, even if its other torus coordinate varies. The obstruction is therefore spectral, not merely a collision detector.

## The exact gluing statement on the reduced support

Let X be the reduced union of distinct translated curves with normalization the disjoint union of their ℙ¹'s. Since the only intersections are the two common endpoints, a tuple of meromorphic differentials ωᵢ=2nᵢqᵢ drᵢ/rᵢ has at most simple poles over those endpoints. The factor 2 is the normalization recorded in Gluing Residue Conditions; any common nonzero scalar gives the same balance in characteristic zero.

Rosenlicht's theorem for reduced curves identifies sections of the dualizing sheaf with meromorphic differentials on the normalization satisfying the residue test for every local regular function. For simple poles, all branches of a function at a common point have the same constant term, and higher terms contribute zero residue. The entire test thus reduces to a sum of branch residues at each endpoint. See [Altman–Kleiman, Proposition VIII.1.16, as recalled in Hyperelliptic Gorenstein Curves and Logarithmic Differentials](https://www.cambridge.org/core/journals/forum-of-mathematics-sigma/article/hyperelliptic-gorenstein-curves-and-logarithmic-differentials/65CD261998F6F4C3A71626FA564D16B5).

```math
\begin{aligned}\sum_{i}\operatorname{Res}_{p_0}(\omega_i)&=2M_1,\\ \sum_{i}\operatorname{Res}_{p_\infty}(\omega_i)&=-2M_1,\\ (\omega_i)_i\in H^0(X,\omega_X)&\iff M_1=0.\end{aligned}
```

This equivalence is established for the displayed tuple on the reduced support, including arbitrary assigned weights. It does not assert regularity as a Kähler differential or a corresponding construction on a nonreduced CI. The global residue theorem on each branch only cancels the two endpoints against each other; it does not force either endpoint sum to vanish separately.

## The unproved CI implication

The Obstruction Framework asks: if Y=V(F,G) is a proper complete intersection of surfaces of degrees a,b, and its entire fundamental cycle is a weighted sum of translated quartics, must M₁=0? The existing finite-projection identity gives ab=4m and Tr(μₓ₁ₓ₂)=4x₀x₃M₁. The recorded mixed-jet identity 2M₁=Res(ps−qr) supplies a second expression under its stated normalization. Neither identity gives vanishing by itself.

One precise gap is to construct, from arbitrary CI equations, a canonical regular dualizing differential on X=Y_red whose restriction to each normalization branch is the displayed weighted logarithmic differential. Finite duality for X↪Y gives ω_X≅Hom_𝒪Y(𝒪X,ω_Y), an inclusion into ω_Y, not an automatic projection of an arbitrary CI differential onto ω_X. The required element must land in that annihilator with the prescribed residues. Merely showing that a differential is regular on Y does not resolve this.

Alternatively, prove that the coefficient of Aᵐ⁻¹B in H_Z vanishes for the restriction of every joint Chow form coming from an actual CI. S₁ makes this a concrete equation on the restricted form; cross ratios rewrite it without privileging a spectral scale. The restriction and product identities hold for all translated cycles, so a new CI-specific constraint is essential.

At fixed (a,b), a proof for the reduced translated CI locus would extend to its closure inside Symᵐ(T) because M₁=0 is closed there. But a hypothetical nonreduced CI supported on C need not be in that closure. It requires a direct argument or a separate smoothing/density theorem. Cross ratios defined only on distinct configurations cannot themselves exclude a nonreduced diagonal limit. The polynomial moment is the appropriate collision-compatible invariant.

# 7. Status and concrete proof obligations

| Statement | Status |
| --- | --- |
| Joint Chow product, marked forgetting, spectral Symᵐ(ℙ¹) ≅ ℙᵐ | Established, classical |
| Three axis-pair restriction identities | Established by the displayed resultant computations |
| Cross ratio equals relative projectivity multiplier | Established with fixed marks and stated convention |
| Skew-to-intersecting incidence degeneration | Established for distinct limiting axes |
| General transversality implication between curves | False; explicit counterexamples above |
| M₁ as marked cross-ratio balance and reduced dualizing gluing criterion | Established |
| Arbitrary translated CI forces M₁=0 | Open; not implied by Chow theory or residue balancing |
| Diagonal is excluded from all CI realizations | Conditional on the previous statement (or a different obstruction) |

1. **Recover the CI compatibility step.** Use the existing Jacobian-colon and dualizing inclusion from the Obstruction Framework, and determine whether the weighted logarithmic differential is a regular section of ω_X for arbitrary F,G. Track the exact mixed-jet normalization; do not assume regularity from the product form.

2. **Use the joining surface S₁ as the test space.** Relate the coefficient of its restricted Chow form to the equations F,G, not just to the known support. Determine if there is a universal vanishing relation or a counterexample among existing translated CI constructions. Preserve residual translates and arbitrary multiplicities.

3. **Check the second spectral direction.** The h-restriction is another simple test; investigate only if a joint condition on q and h can be connected to the CI compatibility. Do not confuse separate marginal multisets with their joint component pairing. Forgetting should be used as a consistency test, not assumed to preserve realizability.

4. **Address collisions directly.** Either extend the compatibility to weighted cycles by finite CI duality or prove an appropriate translated smoothing theorem. The classical characteristic-zero STCI problem for space curves, including the rational-quartic case, remains open in the checked references; see [discussion of the space-curve problem](https://mathoverflow.net/questions/190938/is-every-projective-space-curve-a-set-theoretic-intersection-of-two-surfaces-wh).

Source verification: the STCI Obstruction Framework was read directly; relevant portions of Gluing Residue Conditions, including the two-axis projectivity and cross-ratio discussion, were recovered from conversation excerpts, not a full transcript. The coordinate conventions and restriction formulas were explicitly derived here to avoid relying on ambiguous earlier variable names. The repository proof of the mixed-jet identity and the CI compatibility step were not audited in this note. The cited classical results establish the ambient geometry and dualizing criterion, not the proposed obstruction.
