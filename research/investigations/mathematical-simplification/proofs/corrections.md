# Matched endpoint lengths and the first quartic lift

Use the coordinates, two cases and cost sums of [the correction theorem](biliaison.tex). Here the original complete intersection has sole support the fixed quartic in characteristic zero. The [extreme weight proof](weights.md) supplies the label convention and parity. The rational coefficient identities are included in [the flag checker](../checks/flags.py). In particular the three possibilities for the total lengths in that theorem need no conclusions of this supplementary analysis.

## Additional restrictions for an actual supported source

Now assume an actual proper homogeneous sextic pair with sole reduced support C and take its intrinsic minimum-weight limit, reversing coordinates for the other end. In these coordinates the endpoint types from [the two-flag proof](biliaison.tex) are the **direct** types. This follows from the source's extreme critical functional. The largest occupied label is at least 20 by the six-by-six central Hankel determinant, whose nonzero terms have average label 20. On the direct cubic the reverse costs fill by 12, so a nonzero Čech mode at twist eight has direct exponent at least 21. On the direct quartic it is 22 or 23. Reversal exchanges the labels ρ and 40−ρ. The full-length quartic extreme has odd label by the actual-source top-socle computation in the separate weight proof, hence a⁹=1 and a≠1 at each quartic end.

### Which endpoint can carry a zero of the quadric first symbol

Use the actual source's separated algebra over R=k[[r]], denoted B_sep, with special fiber E. In the finite chart put

    u=U−1,       s=V−U,       y−x³=r³u,       Q=w−xy=r⁴s.

The generic algebra is k((r))[s]/s⁹ by the sextic curvilinearity and quadric first-order results. The local ideal Q means its affine equation. Denote the order of its first class in the saturated first line by Θ₀, and the local coefficient of D₄ by T₀, so D₈ has coefficient 2T₀. These are divisors on the **original** projective CI.

Write u=∑_{i=1}⁸ a_i s^i over k((r)). The coefficient a₁ is r times the first class of y−x³ divided by the first class of Q. These two normal classes generate the first line over R.

* For the cubic with u=0 on E the powers of s are a basis upstairs by Nakayama. Hence a₁ lies in rR and Θ₀=0.
* In the extra-socle cubic case use the basis 1,s,…,s⁷,u. These specialize to a basis since in E/(u) the element s is V−1. In particular a₈≠0. Since su∈rB_sep, its coefficient λ=a₇/a₈ belongs to rR, and a_{i−1}−λa_i∈rR for 2≤i≤7. Suppose ord a₁≤0. Then λ≠0 and induction gives a_i with the same leading term as a₁ λ^{1−i} through i=8. The u-coefficient of u² in this basis is ∑_{i=1}⁷ a_i a_{8−i}/a₈, with leading term 7a₁λ. Its s²-coefficient consequently has leading term a₁²−7a₁²=−6a₁². This contradicts u²∈rB_sep. Thus Θ₀=0 here as well, with no assumption of curvilinearity of E.
* For a quartic, s is again a parameter of E and a₁ reduces to −a. This forces Θ₀=1 and the first class of y−x³ to be a unit.

Consequently the number of quartic ends is exactly the degree of the part of Θ supported on the two toric endpoints. No zero of Θ occurs at a cubic end.

### Exact matched correction lengths

Let η be the index of the R-span of 1,s,…,s⁸ in the separated algebra. It is zero in both full-parameter cases and also in the extra-socle case if κ≠0. In the extra-socle case η=−ord a₈ by the basis expansion, with η>0 if κ=0.

The R-span of 1,Q,…,Q⁸ has index 144+η in the separated algebra. Its index in the actual completed projective algebra is ∑_{i=0}⁸(iΘ₀+(D_i)₀)=36Θ₀+9T₀, by the diagonal entries in the saturated-power filtration and D_i+D_{8−i}=2D₄. This is the local Gram index of R-0181 for a single block. Subtract to get

    δ₀=144+η−9(4Θ₀+T₀).

By R-0070 the embedded length at the matched point of this full limit is D₀−δ₀, and the other endpoint receives the rest of its total. These are properties of the original moving source.

| Type | Matched correction | Total | Consequence |
| --- | ---: | ---: | --- |
| Quartic | 9T₀ | 13 | T₀=0 by the full-length label 27 computation, hence all 13 are at the opposite end |
| Cubic with U=1 on E | 9T₀ | 52 | T₀≤5 |
| Cubic with extra socle | 9T₀−29−η | 20 | T₀≥4. If κ≠0 the matched length is 7 or 16. |

For the quartic, the first coefficient of Q has order one and that of y−x³ order zero. The pole formula for the largest symbol label is therefore 27−2T₀, and the full-length extreme has label 27. For the cubic case when U=1 on E one can also read the matched excess as nine times the actual top half-divisor at this endpoint without an extreme parity assumption. In particular the extra-socle case cannot occur at either end if the first quotient is O(−5), since the entire D₄ then has degree three.

### The two possible quartic ends are coupled

Let the first line be O(−ℓ) on P¹, where ℓ∈{5,6,7}. In the balanced frame w−x⁴−3x(y−x³)/2, y−x³ let its quotient coefficients be P,R of degree ν=7−ℓ. The first class of Q is W=P+r R/2. At a quartic end one has P(0)=0, R(0)≠0, and rR/W has leading constant −a, so

    P₁/R₀=−1/2−1/a.

With ν=0 this forces a=−2, impossible. For ν=1 two quartic ends force P=p r, R=q constant, with pq≠0. Reversal exchanges the pair by (P′,R′)=(R^rev/2,2P^rev), giving

    (−1/2−1/a)(−1/2−1/a′)=1/4,       a+a′=−2.

Two ninth roots cannot have that sum, as is immediate in the complex numbers and hence for their number field. Thus any quartic end requires ℓ=5 or 6, and two quartic ends force ℓ=5. Equivalently the correction 13 occurs neither for ℓ=7 nor twice for ℓ=6.


### A residue determinant bound at an extra-socle end

For the cubic with u≠0 on E, write h for the matched embedded length and ρ for the actual largest label. The cyclic quotient at this extreme has length eight. The quotient cannot have length nine since a cubic annihilates the class whereas u does not vanish on E. The same upper and lower label bounds as in the single-row proof give 26≤ρ≤31. Then

    9ρ+2h−257 ≥ 2+5 max(0,ρ−27).

In particular the respective lower bounds for h at ρ=26,27,28,29,30,31 are 13,8,6,4,2,0.

Here is a local proof that also checks the normalization of the residue. Use the affine projection r=x, the transverse coordinates v=y−x³ and Q=w−xy, and the original local cohomology class of the proper CI. Its coefficient functional λ on the finite free actual R-algebra is a generator of the dual module, by the complete intersection residue pairing. Explicitly on this affine chart the coefficient of v⁻¹Q⁻¹ in a product with the class realizes the duality. The class of 1/(FG) generates its annihilator module by the Koszul resolution. The transverse coordinates have torus weights three and four. A term r^q v^{−i−1}Q^{−j−1} has weight q−3i−4j−7. The actual extreme class has weight −ρ−4, since a Čech exponent s₀ in degree eight has dual class weight −s₀−8 and label ρ=s₀+4. Thus the functional

    Φ = r^{ρ−3} λ

is integral on the separated lattice, generated as an algebra by u=v/r³ and s=Q/r⁴. Its reduction there is the extreme functional. In particular the reduction kills every multiple of u. This calculation also follows directly by evaluating each v^i Q^j against the displayed local cohomology expansion. The shift by seven is crucial.

Since the original Gram matrix is unimodular, the separated Gram determinant of Φ has order

    9(ρ−3)−2δ₀ = 9ρ+2h−257.

Put e=max(0,ρ−27), so 0≤e≤4. On the basis 1,s,…,s⁷,u assign weights w(s^i)=(7/2−i)e and w(u)=1+5e/2. Each entry Φ(bb′) has order at least w(b)+w(b′). Indeed the independent bounds for powers are max(0,ρ−3−4(i+j)), for entries with one u they are max(1,ρ−6−4i), and for u² the bound is ρ−9. These follow from the reduction of Φ and integrality of λ on the original algebra. Comparing for i+j≤6 and i+j≥7, then for i≤5 and i≥6, proves the assertion. Twice the sum of the assigned weights gives the stated lower bound. This is a necessary source condition, without a claim of sharpness.

### A first failed quartic lift has bounded order

Consider now a quartic endpoint. Let J be the unsaturated homogeneous flat initial ideal. Use the normalized translated class α(t) of the actual CI with α(0)=α₀. Its leading weight is −31 and the corresponding degree-eight Čech exponent is 23. The following uses the first-failure construction of [the first lifting failure](firstlift.md), but needs neither its residual-support computation nor the separate primitive-triple exclusion.

On quartic forms multiplication by α(t) is injective generically since there is no quartic equation of the actual CI. The special kernel is the line on H=x⁴−a z³w−(1−a)z²xy. The first failure to lift H occurs at a finite n≥1 by the Smith form over k[[t]]. We may choose

    H(t)=∑_{j=0}^{n−1} t^j H_{4+j},     H₄=H,
    H(t)α(t)=t^n β+O(t^{n+1}),         β∉S₄α₀,

where H_{4+j} has homogeneous degree four and intrinsic weight 4+j. Indeed projecting any lift onto this diagonal in the weight grading preserves annihilation to order n, and a leading coefficient in S₄α₀ could be removed to lift further. Every element of J kills β by multiplication by its relative lift. Here V(Ann α₀)=Y since both cyclic and full generic lengths are nine. Thus J and I_Y agree at the generic point of C. Primariness of Ann β gives I_Y β=0. The Čech exponent of β in H¹(O_Y(4))^∨ is 19−n, by subtracting the weight 4+n from 23.

The class α₀ is a nonzero multiple of [u⁸] on E by the direct flag. Write β=[u⁸]P in the corresponding notation for a functional on E, with P∈k[u]/u⁹. At n=1,2,3,4 the direct flags at costs 18,17,16,15 force P to have degrees at most 1,2,2,2 respectively. But the weight-(4+n) quartic monomials acting on α₀ already give the full indicated spaces. Their restrictions include, respectively,

    U,V  |  U,V,U²  |  V,U²,UV  |  U²,UV,V².

These spans have the asserted dimensions since U=1+u, V=1+b u and b≠0,1. This contradicts β∉S₄α₀. Thus n≥5.

Define K=∑ H_{4+j}, an actual homogeneous quartic with nonzero restriction to the source. On the separated lattice K has order exactly 4+n, and up to the common normalization the residue of r^{−4−n}K is P. To check this, work over k(r)[[t]] on the punctured orbit. The moving algebra is the separated algebra pulled back by r↦tr, with u,s unchanged in the moving frame. The moving class acts faithfully on the reduction E, since its cyclic length is nine. The ambient local cohomology over this power series ring is t-torsion-free, as seen on the transverse Laurent basis. Hence if multiplication of an element by the moving class is divisible by t^n, the element lies in t^n in the pulled-back lattice, by repeated reduction modulo t. The first nonzero coefficient acts on α₀ to give β. On the chart the evaluated lift is

    r⁴ ∑ (tr)^j H_{4+j}(1,1,U,V),

which gives exactly the claimed order and coefficient by substitution. The factors r^{4+n} simply account for the difference of the Čech exponents. In particular K contains C because K on the reduced affine chart has powers of r only through weight 3+n.

At this endpoint T₀=0, so the actual algebra is R[v]/v⁹ with v=y−x³ a primitive parameter by the unit first class of v. The separated algebra is R[u]/u⁹, since u is a parameter of E and u⁹=0 generically. If i≥1 is the first nonzero saturated layer of K on the actual CI, then P is divisible by u^i. The nonzero first coefficient of K is a global section of E_i(4) of degree 16−iℓ+deg D_i, with local order at least 4+n−3i. Thus

    n≤12−i(ℓ−3)+deg D_i.

For ℓ=5 the profile of the sextic reduction gives n≤10 with equality only at i=1, when the entire first-symbol divisor is 11 times the matched endpoint. Indeed i=2,3 give at most 9, and all later layers have negative degree in twist four. For ℓ=6, deg T=7, deg D₂≤3, deg D₃≤7. The only possible layers beyond i=3 occur at i=5 and require D₃=0. Thus n≤11 and n≥10 requires i=3 or 5. Both exceptions can be removed just by the reverse flag.

* If n=11 then i=5, and the direct cost eight forces P=c u⁵. Reverse cost eight includes U⁴/V from (0,1). Its degree-three coefficient is (1−(1−b)⁴)/b≠0 since a⁴≠1. This contradicts the required vanishing of [u⁸]P U⁴/V.
* If n=10 the direct cost nine forces deg P≤4, excluding i=5. At i=3 the reverse cost seven includes U⁴/V from (1,0), forcing P=c u³ V. The reverse constant U⁷/V³ now requires [u⁵] U⁷/V²=0. This coefficient is (a⁷−7a+6)/(a⁵(a−1)²), nonzero for a ninth root other than 1. Indeed |7a|=|a⁷+6| in a complex embedding would force a⁷=1.

Accordingly a quartic end requires 5≤n≤10 for ℓ=5 and 5≤n≤9 for ℓ=6. These inequalities alone do not exclude either case. The bounds use the original homogeneous presentation for the existence and nonvanishing of K, and its actual saturated flag for the upper bound. A local jet or an arbitrary flat family would not suffice.

The source presentation also supplies an initial sextic z²H at this end. Since T₀=0, the local actual CI sits on a smooth surface and one of the two sextic generators has nonzero normal linear part at the matched endpoint. Its linear term is in w, since the first class of y−x³ is a unit and the class of Q has order one. Its initial weight is at most four, so divisibility by H forces the asserted sextic. For an extra-socle cubic end every initial sextic Hf satisfies f∈I_C instead, because uf=0 on E and u is a nonzero socle element. Both statements concern the actual initial equations, not the entire saturated ideal.
