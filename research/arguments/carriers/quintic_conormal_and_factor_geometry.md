# Quintic carriers: conormal, factorization, residual divisors and low-pole spaces

## Integration guide: carrier structure is not mate existence

The conormal, factorization, residual-divisor, and low-pole-space analyses impose **necessary restrictions on a quintic carrier**. They do not automatically produce or exclude a homogeneous mate. The [endpoint jet/power-descent proofs](quintic_endpoint_jets_and_power_descent.md), [endpoint residual-support calculations](quintic_endpoint_residual_support_and_excess.md), and [intrinsic A4 conductor/sextic incidence](quintic_a4_contact_and_norm.md#quintic-a4-conductor-actual-contact-and-homogeneous-norm) test additional compatibility conditions. The normalization, factorization, and mate-existence steps have distinct hypotheses; retain their separate computations and counterexamples.

---

<a id="1-quintic-conormal-and-delpezzo-audit"></a>
## Quintic conormal and del Pezzo structural reductions

For the fixed characteristic-zero \(C_0\), this analysis uses the established conormal splitting \(N_{C_0}^\vee=\mathcal O(-7)^2\), [smooth-carrier obstruction](../equations/global_equations_and_constructions.md#p-005-a-smooth-carrier-obstruction), [formal-normal resultant](../normal-geometry/formal-normal-intersection.md#p-006), [normal-order bound](../normal-geometry/formal-normal-intersection.md#low-degree-surfaces-singular-along-the-whole-quartic), and [fixed-carrier descent](fixed_carrier_descent_and_cartier_models.md#canonical-compression-on-a-minimum-actual-carrier). The results below are necessary structural reductions, not a general quintic-carrier exclusion.

## 1. Generic order, compressed degree and the missing double divisor

Let X be an integral quintic occurring in a defining pair, and let the
other equation have degree b. P-011 proves that X has generic normal order
one along C; otherwise its equation is divisible by the unique quadric and
cannot be a successful carrier. The complete intersection has generic
multiplicity `r=5b/4`, so `b=4k` and `r=5k` for an integer k>0.

If the all-quartic exclusion is accepted, k=1 is impossible. Thus b>=8,
and the first degree pair to investigate is `(5,8)`, with multiplicity ten.
If X is a minimum integral carrier in a hypothetical presentation,
P-015 gives an actual compressed relation `eC~nH` on X, with

    5 divides e,   n=4e/5>=5,   e>=25/4.

Consequently e>=10 and n>=8. This does not prove that every quintic mate
compresses to degree eight: local Cartier orders and conductor descent can
force a larger value.

Let nu:S->X be the normalization and H=nu^*O_X(1). The unique prime c
over the generic point of C maps isomorphically to the entire smooth C.
Indeed c->C is finite birational, and its coordinate rings are integral
subalgebras of k(C) over the integrally closed rings of C. Hence they equal
those rings. We have `H^2=5` and `H.c=4`.

There is no actual relation `2c~mH` with integer m: intersecting with H
would give `8=5m`. More generally `jc~mH` requires `5|j` and `m=4j/5`.
The quartic normalization double-ribbon construction therefore cannot be
copied literally to degree five. Added resolution exceptional curves have
H-degree zero and do not repair the equation `8=5m`.

### Direct quintic normalization and global source constraints

The quintic carrier is regular at the generic point of C0. Otherwise restriction to the unique smooth quadric, where C0 has class(1,3), would contain twice C0 and leave residual class(3,−1), which is not effective. The quintic equation would have the quadric as a factor, contradicting integrality. This uses the saturated sheaf square, not an unsaturated ordinary ideal square.

Under a mate, full inverse support is the unique degree-one lift c≅C0. Its pullback divisor satisfies

    H²=5, H.c=4, b=4k, div(nu*G)=5k c~4k H,
    c_num=(4/5)H, c_num²=16/5.

Consequently c cannot be Cartier; a smooth normalization, or a lift avoiding its singular locus, is excluded in this lane. Any Cartier multiple r c requires5|r. These are normalization-index constraints, not conductor sufficiency.

The actual global quintic source has dimension dim I_C0(5)=35: sums of five weights from{0,1,3,4} cover0,...,20, proving surjective restriction of quintics to the binary degree-twenty space. The accepted first-normal map has image H0(O(13))² and kernel q I_C0(3), dimension7. These dimensions are not a parameter exhaustion or an all-power descent test.

## 2. A ribbon obstruction that survives singularities, and its limit

Suppose more generally that a normal surface S carries an actual effective
Cartier divisor R with Weil divisor 2c, where c is smooth. Normal surfaces
are Cohen--Macaulay, so R is a CM curve. Its nilradical J has generic rank
one, and J^2 vanishes generically. The latter is a finite-support subsheaf
of O_R and must be zero by Cohen--Macaulayness. The same argument removes
torsion in J. Thus R is an entire ribbon, including every singular point
of S, and J is a line bundle on c.

If R->P3 reduces to the embedding of C and is an immersion at the generic
point, the pullback of I_C induces a generically nonzero map

    N_C^* -> J.

Therefore `deg J>=-7`; for `deg J<-7` the Hom space is zero. Global
immersion of R is unnecessary. This is the direct proof used in the
accepted [quartic weighted-ribbon audit](genus_two_bisection_proof.md).

If S is Gorenstein in a neighborhood of R, Cartier adjunction and ribbon
duality give

    deg J=-2-deg((omega_S tensor O_S(R))|c).

Consequently a generically immersed Cartier double would require
`deg(omega_S|c)+R.c<=5`. The use of an actual Cartier double is essential.
For arbitrary S, neither its dualizing sheaf nor a numerical double class
may be silently treated as an invertible sheaf. In the quintic relation
`2c~mH` considered in Section 1, degree already prohibits the hypothesis.

For the standard Cartier adjunction interface, this audit freshly checked
the primary [Stacks effective-Cartier duality section](https://stacks.math.columbia.edu/tag/0B4C)
and [Gorenstein criterion](https://stacks.math.columbia.edu/tag/0DW9).
The ribbon and generic conormal deductions above are written out directly.

### The conormal defect of a marked Cartier multiple

Let f:S→X⊂P³ be the finite normalization of an integral degree-a hypersurface. Assume the full reduced inverse of the marked smooth quartic C is a single smooth irreducible curve c, and let H=f^*O_X(1). Suppose c has an actual effective Cartier multiple rc∼bH, as follows from any proper sole-support mate. Write d=H·c, so r d=b a. On S define J_i=O_S(−ic), the coherent divisorial ideal of functions of order at least i along c, for i≥0, and E_i=J_i/J_(i+1). The ideal of c kills each E_i. Its map to the order-i quotient at the generic DVR is injective by the valuation definition, so E_i is torsion-free rank one on the smooth c, hence is an invertible sheaf. In particular L=E_1 is intrinsic and does not depend on any choice of Cartier multiple. The products L^⊗i→E_i are generically nonzero and define effective defect divisors D_i via E_i≅L^i(D_i). These statements require neither Gorenstein normalization nor a Frobenius pairing.

Since J_r is invertible, J_(r+1)=J_r J_1 and E_r≅O_c(−rc). Hence
  deg L ≤ −b d/r = −d²/a,
  deg D_r = −b d − r deg L.
More generally E_(i+r)=E_i⊗O_c(−rc).

At a point p of c let ρ_p be the local Cartier index of c (it divides r). Write h for a local generator of J_(ρ_p) and u for a local lift to J_1 of a basis of L. The local coefficient of D_(ρ_p) is δ_p=ord_p((u^ρ_p/h)|c). The restriction is regular and generically nonzero. It has order zero exactly when c is Cartier at p: if the ratio is a unit then u^ρ_p generates J_(ρ_p) around p, so div(u)=c; the Cartier case is immediate. For a global multiple r the same coefficient of D_r is (r/ρ_p)δ_p (take h^(r/ρ_p) as equation). Thus ∑δ_p/ρ_p=−c²−deg L, with c²=d²/a the rational Cartier square from the actual relation. The sum vanishes precisely for Cartier c.

For a quintic containing C, generic regularity along C follows because double vanishing would force a factor of the unique containing quadric (the divided restriction of a quintic with two copies of C has noneffective class). Under a mate the single inverse c maps isomorphically to C and 5k c∼4kH, with H²=5 and H·c=4. Thus deg L ≤−16/5, hence ≤−4. The actual conormal map N_C^*≅O(−7)^2→L is generically nonzero because f is iso at the generic point of C and c is then a Cartier curve in smooth X. Its image is L(−G), with G a common-zero divisor. After division the two coefficients form a basepoint-free pencil (including its possible constant map) of degree j=7+deg L−deg G. Hence
  j+deg G=7+deg L≤3.
This excludes every mate degree on any actual candidate normalization where j+deg G≥4. It does not assert any such model exists or rule out all non-Gorenstein quintics. If deg L=−4 the non-Cartier defect sum is 4/5, allowing at most four actual index-five points (each costs at least 1/5); no bound on the possible local indices was used.

## 3. Multiplicity ten without global primitivity or a regular ratio

The separately delegated [multiplicity-ten filtration audit](../residuals/quasiprimitive_residual_cycles.md#uniform-quasiprimitive-restrictions-with-a-quartic-carrier)
supplies a direct finite-flat Frobenius proof, read and checked by this
auditor. A hypothetical CI(5,8) is generically curvilinear by Section 1.
Its saturated graded pieces E_i are line bundles, even at nonprimitive
points, and their actual multiplication gives

    E_i tensor E_(9-i) = E_9,
    E_i=L^i(D_i),   D_0=D_1=0,
    D_i+D_j<=D_(i+j),   D_i+D_(9-i)=D_9.

Complete-intersection duality gives `E_9=O_P1(-38)`. The first quotient
`N_C^* ->> L` therefore leaves exactly

| deg L | direction degree deg L+7 | deg D_9 |
| --- | --- | --- |
| -7 | 0 | 25 |
| -6 | 1 | 16 |
| -5 | 2 | 7 |

An everywhere primitive multiplicity-ten structure is numerically
impossible: it would require `9 deg L=-38`. Genus gives the same socle
equation, not an additional independent restriction.

Writing A=D_2, B=D_3, C'=D_4 and T=D_9, all necessary defect data reduce to

    (0,0,A,B,C',T-C',T-B,T-A,T,T),

    0<=A<=B<=C', 2A<=C', 2C'<=T,
    A+B+C'<=T, 3B<=T.

All inequalities hold coefficientwise at every support point. P-010 also
forces A>0 when deg L=-7. The exact standard-library enumeration in the
linked child record leaves 198/97/13 necessary degree triples, 308 total.
Those are not 308 structures or a classification of higher normal jets.
This auditor did not execute a second copy of that enumeration and adds
no new execution count.

After replacing G8 by G8+HF5, with an ambient cubic H whose restriction to
C is nonzero, one may arrange that both equations have generic normal
order one without changing their ideal. Their saturated common kernel is
represented by a basepoint-free binary pair of degree e=deg L+7. In the
balanced frame their first normal forms can thus be written

    f_1=h ell,  deg h=13-e,
    g_1=k ell,  deg k=25-e.

This does not prove h divides k. The completed local pair

    F=t u+v^10,   G=u

has radical (u,v), is finite flat of rank ten over k[[t]], and has
first-normal ratio 1/t. It preserves the exact pole shield from P-026.
Nor may D_9 be equated with the first-normal Fitting divisor: the child's
rank-ten model `(t x-y^2,x^5)` has respective lengths four and one.

## 4. A global Gorenstein sectional-genus filter

Let pi be the genus of a general pulled-back hyperplane on S. Bertini
avoids the isolated singularities of normal S, and its image is a plane
quintic, so `0<=pi<=6`. A mate supplies `rc~bH`, hence
`c=(4/5)H` numerically as a rational Cartier divisor.

If K_S is Cartier, its intersection with the smooth c is an integer.
Adjunction on the general hyperplane gives `K_S.H=2pi-7`, so

    K_S.c=(4/5)(2pi-7) is an integer.

Thus `pi=1 or 6`. If X is nonnormal, its hypersurface S2 property makes
the nonnormal locus a nonempty curve. A general plane meets that curve,
and normalization reduces the plane-quintic arithmetic genus, so pi<=5.
In that case a Gorenstein normalization under a mate must have pi=1.

More generally, if a global Cartier index t for K_S is known, this gives
`5 divides t(2pi-7)`. No such filter is asserted when K_S is not known to
be rationally Cartier. Rational singularities alone do not supply the
Cartier hypothesis.

## 5. Low sectional genus: the ruled argument audited

Under the established normalization and actual rational-lift hypotheses above, a minimal resolution \(\sigma:M\to S\) has nef and big \(L=\sigma^*H\), with
\[
 L^2=5,\qquad K_ML=2\pi-7,\qquad L\widetilde c=4.
\]
The [characteristic-free ruled-surface criterion and integral gap](ruled_surface_degree_criterion.md) give a common proof of rationality for \(\pi\le3\).

For \(\pi\le2\), \(A=-K_ML=7-2\pi\ge3\), so \(A\cdot4>5\). At \(\pi=3\), the ordinary strict inequality fails, but
\[
 0<5-1\cdot4=1<4-1.
\]
This is the forbidden positive integral gap on a nonrational ruled birational class. The gap proof uses the actual fiber and integer blowup multiplicities, including infinitely near centers; it supplies the divisibility argument when the correction sum is zero.

Thus \(M\) is rational throughout \(\pi\le3\). This is the existing geometric reduction in a general form, not a carrier exclusion. The common surface criterion works in every characteristic once these actual lift and numerical inputs are established. The other quintic arguments retain their own characteristic and normalization hypotheses.

## 6. Sectional genus one forces a single A4 normalization

At pi=1, rationality and surface Riemann--Roch produce an effective divisor
E linearly equivalent to K_M+L with L.E=0. For existence it is enough
that chi(K_M+L)=1 and h2(K_M+L)=h0(-L)=0. E is sigma-exceptional. Minimal
resolution has no exceptional smooth rational (-1) prime, and every
exceptional prime P has `K_M.P=2p_a(P)-2-P^2>=0`. Thus

    E^2=sum coeff_P(E) K_M.P>=0,

contradicting negative definiteness unless E=0. Consequently

    K_M=-L,  K_M^2=5.

The contraction is crepant, with ADE singularities, and S is a degree-five
Gorenstein del Pezzo surface with `K_S=-H`. This uses the same minimality
and negative-definiteness proof as the accepted
[genus-one quartic reduction](genus_one_two_adjoint_and_conductor.md#source-2026-10-09-session-genus-one-delpezzo-reductionmd).

In a rational degree-five del Pezzo marking, Pic(M) has basis h,e1,...,e4,
with L=3h-sum e_i. The roots P with L.P=0 and P^2=-2 are exactly
`e_i-e_j` and `+/- (h-e_i-e_j-e_k)`, 20 roots. Indeed writing
P=a h-sum b_i e_i gives sum b_i=3a, sum b_i^2=a^2+2; Cauchy forces
a=0,+/-1, and these equations give exactly the displayed list. Their root
system is A4. Its proper root subsystems are products of A_(r-1), where
the corresponding blocks partition five coordinates; none has a Cartan
matrix denominator divisible by five.

The smooth lift has `c#^2=2`. Write the pulled mate relation as

    c#+Z=(4/5)L,

where Z is its effective rational exceptional correction. Then
`-Z^2=6/5`. The exceptional intersection solution has denominator five,
so its graph must be the full A4, giving exactly one A4 singularity. Its
inverse Cartan matrix has diagonal `(4,6,6,4)/5`; a nonnegative integral
contact vector with norm6/5 is exactly the second or third unit vector.
Every contact vector with at least two positive entries has norm>=2.
Thus c# meets exactly vertex j=2 or3 once and transversely. For j=2,

    5Z=3E1+6E2+4E3+2E4;

the j=3 formula reverses the chain.

Because M is rational, numerical equality of divisor classes is linear
equality. The effective divisor `5c#+5Z` is therefore linearly equivalent
to 4L. Its section descends through `sigma_*O_M=O_S` to an actual section

    Q in H0(S,4H),  div(Q)=5c.

This proves the Cartier equivalence `5c~4H` by descent of an actual section;
it does not merely infer it from a rational numerical relation. Q cannot
be ambient if the quartic-carrier exclusion is accepted. Every mate of
degree b=4k pulls back to scalar Q^k: the actual divisor is 5kc, and the
quotient of two sections with that divisor is a global unit on normal
proper S. The unresolved question is whether any Q^k, k>=2, descends
through the entire conductor to X. No finite bound on k is proved.

## 7. The entire conductor in this genus-one quintic lane

Here `omega_X=O_X(H)` and `omega_S=O_S(-H)`. Finite duality identifies
the actual conductor ideal on S as

    I_S=O_S(-2H).

This is its actual invertible ideal in O_S, not only a numerical class;
its zero divisor D is Cartier in |2H|, with degree ten and arithmetic
genus six. Both reducible and nonreduced D are retained.

The respective Euler polynomials are

    chi(O_X(mH))=(5/2)m^2-(5/2)m+5,
    chi(O_S(mH))=(5/2)m^2+(5/2)m+1,
    chi(I_X(mH))=chi(O_S((m-2)H))
                 =(5/2)m^2-(15/2)m+6.

Consequently the entire downstairs conductor scheme Gamma satisfies

    chi(O_Gamma(mH))=5m-1,

so it has degree five and arithmetic genus two. I_X is MCM over the
Gorenstein hypersurface X, and the sequence
`0->I_X->O_X->O_Gamma->0` makes Gamma CM with no embedded or isolated
zero-dimensional components. MCM biduality gives
`Hom_X(I_X,O_X)=nu_*O_S`; dualizing that sequence therefore gives

    nu_*O_S/O_X=omega_Gamma(-H),

whose Euler polynomial is 5m-4. This retains the actual conductor scheme.
The degree comparison ten versus five does not establish that D->Gamma
is globally finite flat of rank two, or that Gamma is smooth or Gorenstein.
No replacement by a conductor line, branch polynomial, or reduced cover
has been made.

## 8. The unique line, complete restriction and tangent contact

In this degree-five del Pezzo setting the full anticanonical system embeds
S in P5, including its ADE points. On M, Riemann--Roch and characteristic-zero
Kawamata--Viehweg vanishing give h0(H)=6. The restriction to
`H0(c,O_P1(4))`, of dimension five, has a nonzero kernel.

The zero divisor of any kernel section is c+ell: the residual has H-degree
one, so ampleness makes it one reduced integral degree-one curve. Its
anticanonical image is a line, and hence ell is a smooth P1. Its strict lift
has self-intersection minus one by `K_M.ell#=-1` and adjunction. Numerically
`ell=(1/5)H`, so its exceptional correction again has norm6/5 and meets
A4 vertex2 or3 once.

Two distinct degree-one curves would have strict intersection
`1/5-(A4 inverse-Cartan cross entry)`. For these two allowed vertices,
the cross entry is at least4/5, making that intersection negative. There
is therefore exactly one degree-one curve ell on S. All kernel sections
have the same actual divisor c+ell, so their ratios are global units.
The restriction kernel has dimension one, and restriction to c is the
complete five-dimensional degree-four linear system.

The strict c and ell must meet opposite vertices: a common vertex gives
strict intersection `4/5-6/5<0`, while opposite vertices give
`4/5-4/5=0`. They are disjoint on M. The actual Cartier hyperplane divisor
c+ell is generically reduced and CM, hence reduced everywhere. Its
arithmetic genus is one. The union exact sequence gives

    0=chi(O_(c union ell))=1+1-length(c intersection ell),

so the entire intersection has length two, supported at the unique A4
point. Under the full anticanonical embedding, c spans a P4 as a rational
normal quartic, and ell is its tangent line at that point. This audit
does not infer a classification of all projections, uniqueness of the
carrier equation, or any power-descent obstruction from the tangent line.

The unique line satisfies5ell~H, by subtracting5c~4H from5(c+ell)~5H. If h is the section with divisor c+ell and u has divisor5ell, then Q=h^5/u is a regular section of4H with divisor5c. This is an actual intrinsic section identity, not a claim that either h,u or Q descends to the chosen four-coordinate projection. With a fixed marked center in the span of c, four lifts differ by the one-dimensional restriction kernel; the [intrinsic pair classification](del_pezzo_five_a4.md#1-dp5-a4-intrinsic-pair-classification) retains the additional nonendpoint marking parameter and prevents treating the endpoint four-parameter subfamily as all projections.

## 9. The sectional-genus-zero exclusion also passes

Section 5 already proves rationality at pi=0. Restriction to a smooth
general hyperplane P1 of H-degree five gives h0(S,H)=7, since
h1(O_S)=h1(O_M)=0 and the section sequence has constants as its kernel.
The full system maps S finitely and birationally to a nondegenerate
degree-five surface in P6: finiteness follows from ampleness, and
birationality follows because the original four-dimensional subsystem
already maps birationally to X. Its image is a surface of minimal degree.
The surface classification in degree five gives exactly the scrolls
S(2,3), S(1,4), and the cone S(0,5). These normal images make the finite
birational complete map an isomorphism.

The two smooth scrolls contradict a mate because the smooth curve c is
Cartier while its numerical square must equal16/5. Resolve the cone by
F5, with negative section E and L=E+5f. A hypothetical lifted integral
curve of H-degree four has class aE+4f, with a>=0. If a=0, an integral
fiber component is a ruling of degree one. If a>=1, its intersection
with E is4-5a<0, forcing E as a component. A strict transform is not E,
so neither case permits this smooth quartic. The cone therefore cannot
contain the lift even before assuming a mate. This proves the pi=0
quintic-carrier exclusion in every mate degree, using the standard
minimal-degree classification already audited in the
[quartic genus-zero record](sectional_genus_zero_normalization_proof.md).

## 10. Unresolved genus-one quintic descent

The \(A_4\) anticanonical projection and its distinguished nonambient quartic section still require descent of section powers through the Cohen–Macaulay genus-two conductor. The general \((5,8)\) case retains three first-quotient directions, four-divisor filtration, and nonregular-ratio strata. Neither is an all-mate exclusion. Normal quintics, non-Gorenstein higher-genus normalizations, and wholly thick presentations remain separate.

---

<a id="2-quintic-endpoint-factor-independent-audit"></a>
## Endpoint quintic quadric-factor and contact reduction

This calculation concerns the **displayed endpoint projection** of the \(A_4\) anticanonical model, not every quintic projection center. The [intrinsic pair classification](del_pezzo_five_a4.md#1-dp5-a4-intrinsic-pair-classification) treats endpoint and nonendpoint centers separately; the [explicit model](del_pezzo_five_a4.md#2-dp5-a4-explicit-model-independent-audit) supplies the coordinates. The factor and contact conclusions are necessary, not an exclusion of all quintic mates.

Work over an algebraically closed field of characteristic zero. Thus S is
the normal degree-five anticanonical del Pezzo model, its sole singular
point is A4, and the actual smooth lifted quartic c and unique line ell
satisfy

    H~c+ell~5ell,       5c~4H,       H^2=5,       H.c=4.

Its actual six anticanonical coordinates restrict on the dense U0-chart as

    U0=1, U1=r, U2=r^2, U3=r^3-rT,
    U4=r^4-(2r^2+r)T+T^2, h=T.

Here `div(h)=c+ell`, c is T=0 on this chart, ell is at infinity, and
the A4 point on ell is `[U3:U4]=[0:1]`. The endpoint projection is

    X0=U0+a h, X1=U1+b h, X2=U3+g h, X3=U4+d h,

with center disjoint from S. Sections 3--7 below additionally assume a!=0.

## 1. Finiteness, image degree and the actual factor

The four sections are independent: their restrictions to c are the four
independent literal monomials of C0. Center avoidance makes them globally
generated. A curve in a projection fiber would have H-degree zero, contrary
to ampleness. Hence the actual map pi:S->P3 is finite onto its integral
two-dimensional image X. Its degree times deg(X) is H^2=5. Generic degree
five would make X a plane and impose a nonzero linear relation between the
four sections; independence excludes that. Therefore pi is finite
birational and X is an integral degree-five hypersurface. Since S is normal,
it is the actual finite normalization of X.

On ell only U3,U4 are nonzero, so pi maps it isomorphically to
`ell'=V(X0,X1)`. This is the tangent trisecant ruling line at the parameter
infinity of the literal C0 and lies on the unique smooth quadric
`q=X0 X3-X1 X2`. In the convention `[C0]=(1,3)` it has class `(1,0)`.

An exact homogeneous identity on S is

    pi*q = h K,
    K=a U4-b U3-U2-(1+g)U1+d U0+(1+ad-bg)h.

For direct verification, `U0 U4-U1 U3=h(-U2-U1+h)`; expanding the four
projection sections gives the displayed formula. An identity on the dense
U0-chart is an identity of the actual sections on integral S. Alternatively
q vanishes on c and ell, so division by the actual Cartier divisor c+ell
has nonnegative valuation at every prime divisor; normality extends the
quotient to a regular section of H. Neither argument performs division
only at the level of numerical classes.

This factorization is special to the endpoint placement. The tangent line
at a nonendpoint of the literal C0 is not contained in q; the same division
cannot be imported to the extra nonendpoint-center parameter.

## 2. The index-five class-group argument, explicitly reconstructed

Use the actual smooth four-point blowup marking from the model audit:

    Pic(M)=Z h_plane + Z e1 + Z e2 + Z e3 + Z e4,
    L=3h_plane-e1-e2-e3-e4,
    E1=e1-e2, E2=e2-e3, E3=e3-e4,
    E0=h_plane-e1-e2-e3, ell#=e4.

The four E's are the entire exceptional A4 chain. Removing them identifies
the remaining open of M with S minus its singular point. Weil localization
therefore gives `Cl(S)=Pic(M)/sum Z E_i`. In this quotient the explicit
relations are

    e1=e2=e3=e4=ell,       h_plane=3ell.

There is no residual torsion relation. Thus

    Cl(S)=Z ell,       [H]=5ell.

For a Cartier divisor downstairs, its pullback is orthogonal to all four
exceptional roots. Write its integral pullback class as
`A h_plane+sum B_i e_i`. Orthogonality to the three differences gives
`B1=B2=B3=B4=B`; orthogonality to E0 gives `A+3B=0`. The pullback is
therefore `-B L`. Conversely every integral multiple of L is the pullback
of the corresponding multiple of H. Consequently the Cartier classes in
Cl(S) form exactly `5Z ell`, generated by H.

This proves the index-five assertion by actual integral relations; no
numerical cancellation or unspecified lattice saturation is needed. In
particular every effective prime avoiding A4 is Cartier everywhere and has
strictly positive H-degree divisible by five.

## 3. The residual divisor is integral, with arithmetic genus one

At A4 every coordinate except U4 vanishes, so `K(A4)=a U4`. If a!=0,
the effective Cartier divisor D=V_S(K) avoids the sole singular point.
Each prime in it is therefore Cartier. Write D as a sum of primes with
positive integral multiplicities. Each has positive H-degree at least five,
while `H.D=H^2=5`. There is exactly one prime, with multiplicity one. Since
D is a Cartier divisor on a Cohen--Macaulay surface, it has no embedded
points. It is integral and reduced.

Cartier adjunction on the Gorenstein S gives

    p_a(D)=1+(H.(H+K_S))/2=1.

This is arithmetic genus one, not a proof of smoothness or geometric genus
one. D can be singular even though the ambient S is smooth along it.

## 4. The restriction is birational and its image has Q-type (3,2)

The actual restricted map D->R=pi(D) is finite. Its degree times deg(R)
is `H.D=5`. Generic degree five would make R a line. But the restriction
kernel of `H0(S,H)->H0(D,H|D)` is exactly `k K`: this follows from
`0->O_S->O_S(H)->O_D(H)->0` and `H0(O_S)=k`. The four projection sections
therefore retain rank at least three on D, so their image cannot be a line.
Thus D->R is finite birational and R is integral of degree five.

Because pi*q=hK, R lies on Q. The actual quintic section X intersect Q
contains the distinct integral curves C0, ell' and R, of degrees four,
one and five. These account for all of its degree ten. As X does not
contain the quadric surface, its restriction is a Cartier divisor on smooth
Q. It is consequently exactly their sum with multiplicity one. Therefore

    [R]=(5,5)-(1,3)-(1,0)=(3,2),       p_a(R)=2.

The exact injection of integral curve rings globalizes to

    0 -> O_R -> pi_*O_D -> F -> 0.

Its cokernel has finite support because the curve map is finite birational.
Arithmetic genera give

    length(F)=chi(O_D)-chi(O_R)=0-(-1)=1.

This is the difference between these two actual curve models. If D is
singular, it is not its normalization, so length(F)=1 is not being called
the entire normalization defect of R.

## 5. The local intersection-length comparison survives singular curves

Let p belong to R intersect C0. Choose a local Cartier equation phi of
C0 on smooth Q at p. It is nonzero in the domain `A=O_(R,p)`, because R
and C0 are distinct integral curves. For the finite semilocal module
`B=(pi_*O_D)_p`, multiplication by its pullback is also injective. Indeed D
is integral and maps dominantly to R, so this function is nonzero in its
function field. Neither smoothness of R nor smoothness of D is required.

Apply multiplication by phi to `0->A->B->F_p->0`. The resulting exact
length comparison is

    0 -> ker(phi:F_p->F_p) -> A/phi A -> B/phi B
      -> coker(phi:F_p->F_p) -> 0.

On any finite-length module the kernel and cokernel of an endomorphism
have equal length. Hence

    length(A/phi A)=length(B/phi B).

Over the algebraically closed field the latter is the sum of the local
intersection lengths at all D-points over p. The phrase nonzerodivisor
belongs to the two integral curve rings A and B. It must not be interpreted
as injectivity on F_p: for example phi can annihilate F_p. The allowed
kernel is precisely what cancels the cokernel length. The owner has
clarified this wording while this bounded audit was in progress.

Summing over p proves that the total zero length of the pulled local
C0-equations on D is the actual intersection product

    R.C0=(3,2).(1,3)=11.

## 6. Scheme divisibility proves exactly seven excess lengths under a mate

Now additionally assume the actual full inverse-support condition of a
hypothetical mate, `(pi^(-1)(C0))_red=c`. Every D-point above R intersect C0
must then belong to D intersect c. Since D avoids A4 and A4 is the unique
c-point above the endpoint, R cannot pass through that endpoint. All
contacts under discussion are therefore on the smooth finite r-chart.

At a contact P in D intersect c, the ambient S is smooth and c has an
actual local Cartier equation t_c. Lift phi from Q to a regular function
on an ambient P3 chart. Its pullback to S vanishes scheme-theoretically on
c, since the actual restriction pi|c is the given embedding into C0.
Thus it belongs to `(t_c)` in O_(S,P), and on D it factors as

    phi|D = (t_c|D) v_P.

Two lifts of phi differ by the local equation q times a regular function;
on D its pullback is zero by `pi*q=hK`. Thus the induced function on D is
well-defined independently of the lift. Divisibility is supplied by this
scheme-theoretic morphism, not merely by set support.

Both factors in the displayed product are nonzero in the local integral
curve ring O_(D,P). They define finite-length quotients. The exact sequence

    0 -> O_D/(v_P) -- multiplication by t_c -->
      O_D/(t_c v_P) -> O_D/(t_c) -> 0

shows that the pulled contact length is the actual D-c intersection length
plus the nonnegative excess `length(O_D/(v_P))`. Full inverse support puts
all its zeros at the actual contacts; there are no other support points.
Since D is Cartier of class H and avoids the only surface singularity,
its ordinary local intersection lengths with c sum to `H.c=4`. Therefore

    sum_P length(O_D/(v_P))=11-4=7.

This establishes the owner's seven-excess reduction in full scheme length,
including singular D and singular R. The difference module of length one
does not bound these excess contacts: its kernel/cokernel contribution
has already canceled in Section 5. High contact between the two different
image curves can occur even when each image branch is smooth.

## 7. Projective scaling and a bounded first-normal support consequence

The actual affine projection coordinates are

    X0=1+aT, X1=r+bT,
    X2=r^3+(g-r)T, X3=r^4+(d-r-2r^2)T+T^2.

In the target X0-chart one must divide by X0. The target parameter along
C0 is `X1/X0=r+(b-ar)T+O(T^2)`. Subtracting its cube and fourth power from
X2/X0 and X3/X0 gives the first-normal coefficients

    U=g-r-3br^2+2ar^3,
    V=d-r-2r^2-4br^3+3ar^4.

This calculation includes projective scaling and agrees with the owner.
The cubic equation of C0 on Q in this chart is
`phi=(X0^2 X2-X1^3)/X0^3`. Its exact numerator pulls back as

    X0^2 X2-X1^3=T*(U+T P1+T^2 P2),
    P1=a^2 r^3+2a(g-r)-3b^2 r,
    P2=a^2(g-r)-b^3.

The restriction of K to c is

    W=a r^4-b r^3-r^2-(1+g)r+d=V-rU.

At every finite contact X0 is a unit, because X0|c=1. If U(r) is nonzero
at a root of W, the second factor in the exact numerator is a unit at that
contact, so the excess there is zero. Thus positive excess can occur only
at common roots of W and U. This is a necessary support condition, not a
bound on the order of the excess at a common root, a first-normal proof of
higher contact behavior, or a parameter exhaustion.

Since a!=0, U has degree three, so at most three finite points can carry the excess. In particular, coprime U,V exclude a mate under the full-support hypothesis in this endpoint a!=0 lane. Seven is a total scheme length, so comparing it with three distinct points is not a contradiction. Repeated roots, singular D, tangential intersection and higher projection terms remain relevant.

The divisibility used in the exact local length argument comes from the actual morphism c→C0, not from equality of reduced support. For example, t=z² and phi=z in k[[z]] have identical zero support, but phi is not divisible by t. This control explains why the scheme-theoretic ideal containment is an essential step.

<a id="8-exact-evidence-and-remaining-boundary"></a>
## 8. Exact certificate and remaining boundary

The [sparse-polynomial certificate](https://github.com/markluxton1/STCI/blob/5484e6f7760cee5f5512c01529856910007151e7/research/validation/2026-10-11-quintic-endpoint-factor-audit/verify_polynomials.py) verifies seven identities: \(q=hK\), both first-normal coefficients, \(W=K|_c=V-rU\), and the cubic residual factor and normalized numerator. The independent contact argument establishes the length exact sequences and projective scaling. These calculations do **not** prove an STCI exclusion.

For \(a\ne0\), the factorization gives an integral genus-one residual, \(Q\)-type \((3,2)\), and exactly seven necessary excess lengths; common roots of \(U,V\) are not excluded. The \(a=0\) boundary, endpoint conductor jets, nonendpoint center, other normalization genera, and normal quintics remain open separately.

---

## 5. a4 low pole spaces

# Exact low pole spaces on the degree-five A4 normalization


The original note recorded its direct proof as pending parent review. The
complete filtration derivation is linked below. Its section spaces through
degree six give the possible degree partitions of a residual divisor.
Projection exclusions and higher-contact bounds require further calculations.

Work over an algebraically closed field of characteristic zero. The normal
anticanonical degree-five surface S, its unique line ell, the complete smooth
quartic c, and the plane model are those of the
[intrinsic pair classification](del_pezzo_five_a4.md#1-dp5-a4-intrinsic-pair-classification).
In particular H is ample, `H~5ell`, `c~4ell`, and the actual section U0 of H has
divisor 5ell. The
[explicit-model audit](del_pezzo_five_a4.md#2-dp5-a4-explicit-model-independent-audit)
verifies the global model and its chart `U0!=0`.

## 1. The entire reflexive section filtration

On the affine complement `S\ell={U0!=0}`, use coordinates `r=x/y` and
`t=z/y=T-r^2`, and set `v=t^2-r^3=Z0/U0`. The
[complete pole-filtration proof](nonendpoint_residual_factorization_and_genus.md#2-the-pole-filtration-is-exhaustive-including-cancellation-strata)
computes the pole orders of `r,t,v` as `2,3,5` on the fourth blowup chart.
In the unique normal form over `k[r,v]` with basis `1,t`, leading
coefficients of equal-weight monomials are distinct powers of the
transcendental residue coordinate. They cannot cancel. For every `n>=0`,

    H0(S,O_S(nell))
      = span_k{r^i t^j v^k : i,k>=0, j in {0,1}, 2i+3j+5k<=n}.      (4)

This is the reflexive section space, including when `nell` is non-Cartier.
The pole-order calculation incorporates the cancellation in `t^2-r^3`.

## 2. The complete spaces through degree six

| n | Basis of H0(S,O_S(nell)) | Dimension |
| --- | --- | --- |
| 0 | 1 | 1 |
| 1 | 1 | 1 |
| 2 | 1,r | 2 |
| 3 | 1,r,t | 3 |
| 4 | 1,r,t,r^2 | 4 |
| 5 | 1,r,t,r^2,rt,v | 6 |
| 6 | 1,r,t,r^2,rt,v,r^3 | 7 |

For comparison with the intrinsic anticanonical coordinates,

    U1/U0=r, U2/U0=r^2, U3/U0=-rt,
    U4/U0=v-rt, hsec/U0=r^2+t.                (5)

Thus the n=5 row recovers all six anticanonical sections, and the n=4 row
contains the function `T=r^2+t` defining c off ell.

## 3. Class group and possible residual component degrees

The localization sequence for Weil divisor classes gives

    Z[ell] -> Cl(S) -> Cl(S\ell)=Cl(A2)=0.

There is no nonzero relation on ell. If m ell were principal, intersection
with the ample Cartier divisor H would give `m(H.ell)=m=0`. Hence

    Cl(S)=Z[ell].                             (6)

For an integral prime P, write `[P]=m[ell]`. Then `H.P=m`, so m is its
positive projective degree. If m=1, P is linearly equivalent to ell and is
the divisor of a section of `O_S(ell)`. Since the n=1 row is one dimensional,
the only such effective prime is ell itself. Every other integral prime
therefore has degree at least two. This also directly proves uniqueness of
the degree-one prime from the pole calculation.

Suppose an actual quadric section q has

    div(q)=c+D, and ell is not a component of D.

Its residual divisor D has class `2H-c=6ell` and degree six. Formula (6)
and positivity restrict the multiset of prime degrees, with multiplicities,
to exactly

    6; 4+2; 3+3; 2+2+2.                     (7)

These are possible partitions, not assertions that every projection realizes
each partition. Multiplicities and coincidences remain included; for example
3+3 can be twice the same cubic prime, and 2+2+2 can contain repeated conics.
The assumption excluding ell must be checked for the projection under study.

The residual section has a particularly small exact normal form. Since
`div(hsec)=c+ell` and `div(U0)=5ell`, the rational function

    f=q/(hsec U0)

has divisor `D-6ell`. It belongs to the n=6 row and has exact pole order six
because D does not contain ell. Accordingly

    f=alpha r^3+beta v+gamma rt+delta r^2+epsilon t+zeta r+eta,
    alpha!=0.                               (8)

Equivalently, as a polynomial on the affine plane,

    f=beta t^2+gamma rt+epsilon t
        +(alpha-beta)r^3+delta r^2+zeta r+eta. (9)

The coefficient alpha, rather than either coefficient of t^2 or r^3 taken
separately, detects pole order six. This follows from the pole weights in (4) and is essential on parameter
strata where `alpha=beta`.

## 4. Exact forms of the low-degree prime components

The same normal form gives a useful exhaustive list for degrees two through
four. A prime of degree m other than ell is the closure of the affine zero
divisor of a polynomial with exact pole order m. There are no prime divisors
hidden solely at the singular point.

* Degree two: after scalar normalization the polynomial is `r-r0`. Its affine
  zero curve is a line in A2, integral and reduced, so its closure is the
  degree-two prime.
* Degree three: its polynomial is `t+B r+C`, again after scalar normalization.
  It is a graph, integral and reduced, and has exact pole order three.
* Degree four: its polynomial is `r^2+B t+C r+D`, after scalar normalization.
  It is an integral degree-four prime precisely when B is nonzero: then it is
  a graph over r. If B is zero, it factors over the algebraically closed field
  as a product of two polynomials `r-r0`, with repetition allowed, so is a sum
  of degree-two divisors instead.

Thus factoring the seven-dimensional form (8) decides the partitions in (7)
without treating either r or T as independent weighted variables. It supplies
no higher-contact bound at the singular point or at projection ramification
points.


## Sectional genus five: the entire double-line conductor algebra

**Status (2026-12-04): proposed reduction of the non-Gorenstein
normalization gap, not independently reviewed.** Work in characteristic
zero. This is a calculation on the actual normalization of an arbitrary
integral quintic of normalization sectional genus five, not a return to the
already excluded Gorenstein-normalization A4 family. It does not assume
normalization Gorensteinness, toricity, or an ordinary projection.
The established inputs are the classical Serre conductor-length formula
for a one-dimensional Gorenstein ring
([Battistella, *Gorenstein curve singularities of genus three*, §2.3](https://doi.org/10.1007/s11565-024-00495-8)),
finite duality, the [purity and unit descent results](conductor_descent_algebra.md),
and the actual full inverse-support reduction above. The useful new
application is the explicit cubic-generator algebra and its restrictions
on a marked quartic mate.

### 1. The downstairs conductor is a line

Write \(X=V(F)\), \(\nu:S\to X\) for the normalization, \(H=\nu^*O_X(1)\),
and \(M=\nu_*O_S/O_X\). The general hyperplane section of \(S\) is
smooth and maps finitely birationally onto an integral plane quintic.
Thus its normalization deficit is \(6-5=1\).
The pure one-dimensional sheaf \(M\) has degree one, as follows by
restricting the defining exact sequence to a general hyperplane
(a nonzerodivisor on \(M\)). Consequently its support is one line
\(\ell\), with generic length one. Multiplication by any local equation
of \(\ell\) has image of finite support in \(M\), hence zero by purity.
So \(M\) is the pushforward of a line bundle on the smooth line.
Its annihilator is exactly \(I_{\ell/X}\), the actual conductor
\(\mathfrak a\). This conclusion also agrees with the generic
Gorenstein conductor length formula (downstairs length equals delta).

Since \(X\) is a hypersurface, \(\omega_X=O_X(1)\).
Finite duality identifies \(\nu_*\omega_S=\mathfrak a\omega_X\).
The depth-two property of \(\nu_*O_S\) over the Gorenstein surface
\(X\) gives \(\mathcal Ext^1_X(\nu_*O_S,\omega_X)=0\).
Dualizing the normalization sequence thus identifies
\(\mathcal Ext^1_X(M,\omega_X)=\omega_X/\mathfrak a\omega_X=O_\ell(1)\).
For a line bundle \(M_\ell\) on the CM line, duality for its closed
immersion gives \(\mathcal Ext^1_X(M,\omega_X)=
\mathcal Hom_\ell(M_\ell,\omega_\ell)\). Hence
\[
 M=O_\ell(-3).
\]
No Gorenstein hypothesis on \(S\) occurs in this calculation.

### 2. A single cubic generator of the normalization

Choose linear coordinates \(x,y\) cutting out \(\ell\).
The generic conductor point is singular, so \(F\) and its first
normal derivatives vanish on \(\ell\). Therefore write
\[
 F=x^2 A+xy B+y^2 D,\qquad A,B,D\in k[x,y,z,w]_3.
\]
The quadratic initial form at the generic line point is nonzero:
a reduced plane curve singularity of multiplicity at least three
has delta at least three, whereas this transverse delta is one.
Choose the basis \(x,y\) so that \(A|_\ell\ne0\).
In the rational function field with the indicated homogeneous degree
define
\[
 u=(xA+yB)/y=-yD/x .
\]
This is a rational section of \(3H\) satisfying the homogeneous identities
\[
 yu=xA+yB,\qquad xu=-yD,\qquad u^2-Bu+AD=0.       \tag{GF1}
\]
The monic equation makes \(u\) a regular normalization section of
\(3H\), by working in each pulled-back local frame. Its class in \(M(3)\)
is nonzero at the generic point of \(\ell\): otherwise the first relation
would give a nontrivial relation between the independent first normal
classes of \(x,y\) in the two-dimensional cotangent space of the
generic transverse plane singularity, with nonzero coefficient \(A\).
But \(M(3)=O_\ell\), so this nonzero global section generates it
everywhere. Thus the normalization algebra is generated over \(O_X\)
by this one cubic section, not merely generically so.

Write \(\mathcal D=V(\mathfrak a O_S)\) for the full upstairs conductor.
Modulo the conductor, put \(\xi=2u-B\) and
\(\Delta=(B^2-4AD)|_\ell\in H^0(\ell,O_\ell(6))\).
The conductor quotient is exactly the quadratic algebra
\[
 (\nu|_{\mathcal D})_*O_\mathcal D
   =O_\ell\oplus O_\ell(-3),\qquad \xi^2=\Delta.    \tag{GF2}
\]
Here the displayed expression for \(\xi\) is a section in twist 3;
multiplication on the second summand is given by \(\Delta\).
Indeed the inclusion of the downstairs conductor quotient and the
normalization quotient give an extension of \(O_\ell(-3)\) by
\(O_\ell\); the class of \(u\) generates the quotient and splits
the underlying module locally with the stated twists.
GF1 then gives the algebra structure. In particular the actual
upstairs conductor is a finite flat double scheme over the line,
with its nonreduced case retained.

### 3. Actual homogeneous section powers

For an upstairs section \(Q\in H^0(S,bH)\) having sole zero support
the smooth marked lift \(c\) (as for an actual mate), its restriction
to the full conductor is
\[
 Q|_{\mathcal D}=f+\xi g,\qquad
 f\in H^0(\ell,O_\ell(b)),\quad
 g\in H^0(\ell,O_\ell(b-3)).
 \tag{GF3}
\]
These coefficients are actual restrictions. Equivalently \(Q\) itself
is the sum of an ambient degree-\(b\) section and \(u\) times a lift
of a binary degree-\((b-3)\) form, by the normalization sequence and
\(H^1(X,O_X(b))=0\). A section descends exactly when its
second coefficient on the conductor vanishes. The same test applies
to every power by multiplication in GF2; no additional point
condition remains.

If \(\Delta=0\), the conductor is a split ribbon over \(\ell\).
Since the marked curve does not equal a conductor component,
\(f\) is generically nonzero. In characteristic zero
\[
 (f+\xi g)^N=f^N+N\xi f^{N-1}g.
\]
Consequently a nonzero \(g\) excludes every positive power, while
\(g=0\) gives descent of \(Q\) itself. The intrinsic additive class
is \(\xi g/f\) at the generic line point. There is no phase compression
in this cuspidal case. In particular a quartic root upstairs
(\(5c\sim4H\)) cannot give a mate on this lane, by the already
proved quartic-carrier exclusion; an upstream torsion order greater
than one is not disposed of by that observation.

If \(\Delta\ne0\), the generic conductor algebra is reduced, so
there is no additive obstruction on that generic component.
In the nonsplit quadratic field case, the single-field result
in [conductor algebra §9](conductor_descent_algebra.md#9-split-fields-the-exact-kummer-and-phase-factorization)
gives least descending exponent 1 or 2, conditional on existence.
For \(g\ne0\) eventual descent is therefore equivalent to \(f=0\):
the conjugation must send the section to its negative, or,
equivalently, \(2fg=0\) in the square.
In the split case write \(\Delta=h^2\) for a nonzero cubic on
\(\ell\), with the field square root extending to that section.
The exact condition is that the ratio
\[
 (f+hg)/(f-hg)
\]
be a constant root of unity. A frame on the line does not affect
this ratio. Both factors are generically nonzero because \(Q\) has
sole zero support \(c\). This retains the actual split phase and
does not infer bounded order from the branch count.

### 4. Marked support and a geometric additive obstruction

Under a mate the full inverse of \(C_0\) is the single smooth
\(c\simeq C_0\), with \(c\) rationally proportional to \(H\).
Let \(T=C_0\cap\ell\) be the actual finite intersection, and
\(t=\operatorname{length}T\). The line is not a component of
\(C_0\); its intersection length is at most three. Indeed a line
not on the unique containing quadric has intersection length at
most two, and a ruling line of the quadric meets its \((1,3)\)
curve in length one or three.

There is also a lower bound \(t\ge2\) for a mate. Resolve the
pencil of planes through \(\ell\) on the normalization and retain
the effective exceptional correction to the rational Cartier
relation of \(c\). A general fiber has hyperplane degree three:
the plane section on \(X\) consists of \(2\ell\) and the residual
cubic; the order at the generic point of \(\ell\) is exactly two.
On the smooth strict transform of \(c\) the pencil has degree
\(4-t>0\), obtained by removing the common zero divisor of the two
linear coordinate restrictions. The nef fiber class, intersected
with the total transform of \(c\equiv(4/5)H\), gives
\(4-t\le(4/5)3=12/5\); thus \(t\in\{2,3\}\).
This uses the actual marked total transform, not a ruling
assumed to descend to \(S\).

At every point of \(T\) the fiber of GF2 must have a singleton
underlying set, by full inverse support and \(\nu|_c\) an isomorphism.
If \(\Delta\ne0\), this gives
\(\operatorname{Supp}T\subset\operatorname{Supp}\operatorname{div}\Delta\).
Conversely, if \(Q\) has a nontrivial reduced descending phase,
then every zero of \(\Delta\) must be in \(T\). In the nonsplit
case \(Q|_\mathcal D=\xi g\) vanishes there. In the split case
the two restrictions agree at a collision root of \(h\);
a constant ratio different from one makes both values zero
there. Thus for nontrivial phase,
\[
 \operatorname{Supp}\operatorname{div}\Delta=\operatorname{Supp}T.
 \tag{GF4}
\]
In particular a squarefree sextic discriminant cannot support a
nontrivial phase. If the quadratic algebra is a field and the
phase is nontrivial, the normalization of its conductor curve is
rational: the double cover of the line branches at an even
positive number of odd-multiplicity discriminant zeros, and
there are at most three distinct zeros by GF4, so there are
exactly two branch points. These are necessary conditions, not
existence or a bound for the upstream divisor-class order.

If \(\Delta=0\), every contact of a sole-support mate with the
upstairs reduced conductor must lie in \(\operatorname{Sing}S\).
To prove this, suppose \(p\in c\cap\mathcal D_{\mathrm{red}}\)
is smooth on \(S\). Locally the ribbon GF2 defines a derivation
\(\partial:O_S\to O_{\mathcal D_{\mathrm{red}}}\) by taking the
\(\xi\)-coefficient after trivializing the twists. At \(p\)
this is a nonzero tangent vector (a local lift of \(\xi\)
has derivative 1), in the kernel of \(d\nu\) since ambient
functions have zero coefficient. The tangent of \(c\) is
not this kernel, since its restriction to \(X\) is the
embedding of the smooth \(C_0\). A local equation \(v\) of
\(c\) on the smooth surface therefore satisfies
\(\partial v(p)\ne0\).
Trivialize the polarization by a downstairs frame and write
\(Q=v^m U\) for a unit \(U\) and positive \(m\). On the
reduced conductor the coefficient of \(Q\) is
\[
 \partial Q
   =v^{m-1}\big(mU\,\partial v+v\,\partial U\big).
\]
The factor in parentheses is a unit at \(p\), and the
restriction of \(v\) is nonzero generically because the
conductor line is distinct from \(c\). Consequently
\(\partial Q\ne0\) as a germ on the reduced conductor, hence
\(g\ne0\) in GF3. No positive power descends.
At a singular point of \(S\), \(c\) may be non-Cartier and the
factorization into a local equation \(v\) is unavailable.
This is exactly the remaining contact case, not a reason to
exclude it using the smooth-contact argument.

### Reassessment

This computes the full conductor algebra on an actual unresolved
normalization genus, including both reduced and nonreduced
conductor possibilities. The additive obstruction is concrete:
it is the second coefficient in GF3 on the cuspidal lane, and
smooth normalization contact forces it nonzero. The reduced lane
requires the phase/contact condition GF4 or actual descent of
the original section. Neither the existence of an upstairs
primitive quartic root nor the smoothness of any marked
contact is automatic. Singular-contact cuspidal models,
degenerate discriminants, and the normalization class-group
order still require geometry. Genus two through four are
not covered by the defect-one argument. This does not assert
a new general quintic exclusion.
