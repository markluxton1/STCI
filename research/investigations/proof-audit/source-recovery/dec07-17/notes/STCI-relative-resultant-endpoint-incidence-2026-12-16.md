# STCI longitudinal resultants, endpoint incidence, and weighted arrangements

Date: 2026-12-16. Continuation of the December 15 resultant investigation.

## Outcome and scope

The arbitrary-degree construction is supplied by established relative resultant, determinant-of-cohomology, strict-transform, and degree theory. Applying that theory identifies the following distinction:

1. The binary resultant is a section whose divisor records the codimension-one image of the **raw residual incidence**.
2. The weighted arrangement is recovered from a degree-one longitudinal cut of the **joint saturated closure**.
3. Even all scheme-theoretic Sylvester rank strata do not determine the weights in general. A local counterexample below proves this.
4. The full relative Koszul complex, the marked endpoint equations, and joint saturation retain enough information to recover both endpoint schemes and their common weighted cycle.

The results below concern the compactified longitudinal family over the open quotient torus. They do not assume that the graph over the entire compact Chow quotient is a projective-line bundle. No new characteristic-zero STCI obstruction is established.

Work over an algebraically closed field of characteristic zero, as in the cited repository note. The bundle, Koszul, and saturation statements hold much more generally under their stated hypotheses. The illustrations use characteristic zero.

## 1. Existing mathematics checked first

### Primary external inputs

- François Ducrot, *Structures du cube et fibrés d’intersection*, arXiv:alg-geom/9712010, §§6.1 and 6.3, especially Lemma 6.3.1 and Definition 6.3.4: intersection line bundles and resultant sections for projective flat families of pure dimension over locally Noetherian bases. The universal construction uses sufficiently positive line bundles. For a projective-line bundle, the explicit Sylvester construction below directly treats every positive pair of degrees. [Paper](https://arxiv.org/pdf/alg-geom/9712010).
- Stacks Project, Lemma 30.8.4, Tag 01XX: projective-bundle cohomology, compatible with base change. In particular, all relative cohomology of O(-1) on a projective-line bundle vanishes. [Statement](https://stacks.math.columbia.edu/tag/01XX).
- Stacks Project, Lemma 36.30.1, Tag 0A1H: a perfect object tensored with a bounded complex of finitely presented base-flat modules with proper support has perfect derived pushforward, compatible with arbitrary base change. This applies to the Koszul complex on the projective-line bundle. [Statement](https://stacks.math.columbia.edu/tag/0A1H).
- Stacks Project, §31.9, Tag 0C3C: Fitting ideals, their base-change compatibility, and the distinction between Fitting support and annihilator support. [Statement](https://stacks.math.columbia.edu/tag/0C3C).
- Stacks Project, §31.34, Tag 080C: strict transform removes sections supported on the exceptional divisor. This is the relevant saturation operation. [Statement](https://stacks.math.columbia.edu/tag/080C).
- Stacks Project, Definition 33.44.1 and Lemma 33.44.6, Tag 0AYQ: degree equals an Euler-characteristic difference and is the sum of component degrees weighted by generic lengths. This supplies the weight-recovery formula. [Statement](https://stacks.math.columbia.edu/tag/0AYQ).
- Svante Janson, *Resultant and Discriminant of Polynomials*, Theorem 1.19: the classical Sylvester-corank/gcd-degree identity for nonzero polynomials of their actual degrees. The homogeneous formulation includes roots at infinity; zero-form cases are treated directly below. [Author's mathematical notes](https://people.kth.se/~jockum/Janson_Diskriminanter.pdf).

These results solve the construction problem. The concrete issue left to analyze is which compression of the incidence retains the transverse multiplicities and both endpoint schemes.

### Repository evidence

The following current files were read, rather than inferred from conversation summaries:

- [Separated longitudinal cusp cut](https://github.com/markluxton1/STCI/blob/main/research/arguments/torus/separated_longitudinal_cusp_cut.md): ordinary endpoint charts, actual scheme closure, finite flat longitudinal map, weighted endpoint cuts, and the distinction between endpoint ideals and equation frames.
- [Relative arrangement blowup family](https://github.com/markluxton1/STCI/blob/main/research/arguments/torus/relative_arrangement_blowup_family.md), §3: the product P¹ × T over the quotient torus.
- [Transverse neighborhood motion and conormal geometry](https://github.com/markluxton1/STCI/blob/main/research/arguments/torus/transverse_neighborhood_motion_and_conormal.md), §§5–6: finite closure, contraction to the original CI, and opposite endpoint coordinates.
- [Chow quotient fan and blowup comparison](https://github.com/markluxton1/STCI/blob/main/research/arguments/torus/chow_quotient_fan_and_blowup_comparison.md): the singular compact toric quotient and the limits of a global bundle description.
- [R-0089: quartic–quintic example](https://github.com/markluxton1/STCI/blob/main/research/results/quartic_quintic_nonzero_first_moment.md): the actual homogeneous pair with cycle 3[C₊] + 2[C₋].

The repository tree read during this investigation reported main at `0026455b175a388342b817b5544e461bc6291e79`. No repository files were changed.

## 2. The longitudinal model in arbitrary ambient degrees

Let T = (G_m)² denote the open orbit quotient, and distinguish the two projections

\[
\pi:X=\mathbf P^1_{[s:t]}\times T\longrightarrow T,
\qquad p:X\longrightarrow\mathbf P^1.
\]

The contraction is

\[
\psi([s:t],U,V)=[s^4:s^3t:Ust^3:Vt^4]
\]

in coordinates [z:x:y:w]. Put E₀ = V(t), E∞ = V(s), and r = t/s. This keeps both longitudinal endpoints.

For a homogeneous surface equation F of degree a, write

\[
F(1,r,Ur^3,Vr^4)=\sum_w F_w(U,V)r^w.
\]

Let w₋ and w₊ be its least and greatest occupied weights. Then

\[
\psi^*F=t^{w_-}s^{4a-w_+}f(s,t;U,V),
\quad d:=\deg_{s,t}f=w_+-w_-.
\]

The endpoint valuations are w₋ and 4a−w₊. Similarly, a degree-b equation G gives a residual binary form g of degree e. Thus d and e are weight widths, and need not equal a and b. They can be zero.

The two residual endpoint restrictions are the extreme weight coefficient sections. They are well-defined sections of the appropriate restricted line bundles; writing them as functions uses the displayed product trivialization.

## 3. The resultant line bundle

State the bundle construction over any base B on which the longitudinal family is a projective-line bundle:

\[
\pi:\mathbf P(E)\longrightarrow B,
\qquad \pi_*\mathcal O(1)=E.
\]

This fixes the projectivization convention. Let

\[
L=\mathcal O(d)\otimes\pi^*M,\qquad
N=\mathcal O(e)\otimes\pi^*P,
\quad f\in H^0(L),\quad g\in H^0(N),\quad d,e>0.
\]

The relative Sylvester map is

\[
\mathsf S_{f,g}:
\operatorname{Sym}^{e-1}E\otimes M^{-1}
\oplus\operatorname{Sym}^{d-1}E\otimes P^{-1}
\longrightarrow\operatorname{Sym}^{d+e-1}E,
\qquad(A,B)\mapsto Af+Bg.
\]

Its determinant is a section

\[
R(f,g)\in H^0(B,\mathscr R),\qquad
\boxed{\mathscr R=M^{\otimes e}\otimes P^{\otimes d}
\otimes(\det E)^{\otimes de}.}
\]

Indeed det SymᵏE = (det E)^{k(k+1)/2}, so the difference of target and source determinant exponents is de. This is the relative binary instance of the intersection line ⟨L,N⟩. Consequently

\[
c_1(\mathscr R)=e\,c_1(M)+d\,c_1(P)+de\,c_1(E)
=\pi_*(c_1(L)c_1(N)).
\]

On T with the displayed trivialization, E, M and P are trivial. The resultant is a Laurent-polynomial function, though the line-bundle formulation controls changes of frames and extensions.

On an integral base, a nonzero resultant section defines an effective Cartier divisor, possibly empty. If the section is identically zero, it does not define a Cartier divisor. For a proper original CI, after the individual universal endpoint factors have been removed, a generic common root would give a common divisor upstairs; hence the residual resultant is nonzero when d,e > 0.

### The relative Koszul complex

Put the Koszul complex in degrees −2, −1, 0:

\[
K(f,g)=[L^{-1}N^{-1}\longrightarrow L^{-1}\oplus N^{-1}
\longrightarrow\mathcal O_X].
\]

At the critical twist q = d+e−1, its left term is O(−1) tensored with a base line bundle. Projective-bundle cohomology therefore gives

\[
R\pi_*(K(f,g)(q))\simeq[\mathsf S_{f,g}]
\]

in degrees −1, 0. This requires no fiberwise regular-sequence hypothesis. It is an identity of perfect complexes and is compatible with base change.

If f,g form a regular sequence on the total space, K resolves O_Y for Y = V(f,g). In particular this applies to a proper pair of divisors on the smooth threefold X. Then

\[
\operatorname{coker}\mathsf S_{f,g}
\simeq\pi_*\mathcal O_Y(q).
\]

This module describes the raw incidence, including endpoint components. Specializing its presentation is legitimate; discarding derived information and asserting flatness of the actual incidence is not automatic.

## 4. Endpoint incidence and fiber strata

For d,e > 0, the raw incidence has the following fibers at a geometric point b of B.

| Specialized forms | Incidence in P¹_b | Sylvester corank |
| --- | --- | ---: |
| Both nonzero and coprime | Empty | 0 |
| Both nonzero, homogeneous gcd degree c | Finite common-root scheme of length c | c |
| f_b = 0, g_b nonzero | Zero divisor of g_b, length e | e |
| g_b = 0, f_b nonzero | Zero divisor of f_b, length d | d |
| f_b = g_b = 0 | The entire P¹_b | d+e |

The full-fiber locus is the zero scheme of all coefficients of both forms, equivalently the rank-zero scheme of the Sylvester map. Intermediate minors detect gcd-degree jumps. Their scheme structures are the usual determinantal/Fitting structures.

The raw endpoint incidence schemes are

\[
B_0^{\rm raw}=V(f|_{E_0},g|_{E_0}),\qquad
B_\infty^{\rm raw}=V(f|_{E_\infty},g|_{E_\infty}).
\]

These may contain curves. The reduced supports or just the two restricted values do not determine the orders of the resultant along those curves. Full local intersection lengths, including higher endpoint jets, determine those orders.

## 5. Joint closure, with both endpoints retained

Dividing universal factors from the two generators separately does not give the strict closure of their intersection. Set

\[
J=(f,g),\qquad I_W=J:(st)^\infty,
\qquad W=\overline{Y\cap\{st\ne0\}}.
\]

The displayed saturation is understood locally in line-bundle frames. It is intrinsic to the effective Cartier boundary E = E₀ + E∞. There is a canonical exact sequence

\[
0\longrightarrow\mathcal T_E
\longrightarrow\mathcal O_Y
\longrightarrow\mathcal O_W\longrightarrow0,
\qquad\mathcal T_E=\mathcal H^0_E(\mathcal O_Y).
\]

Equivalently, T_E = I_W/J inside O_Y. It retains the excess structure supported entirely on the endpoint boundary. The actual endpoint cuts W∩E₀ and W∩E∞ remain present in W.

Keep Y, T_E, W, and the endpoint restriction maps together. The filtration of T_E by powers of the respective endpoint equations records the higher attachments. Before saturation, an endpoint equation may be a zero divisor, and derived restriction has the annihilator as its Tor term. On the pure closure it is regular. Saturation and taking an ordinary fiber in a varying parameter family need not commute without a separate base-change argument.

### Why the determinant gives a divisor while the arrangement gives points

For the proper raw intersection on X,

\[
\operatorname{div}R(f,g)=\pi_*[Y]
\]

as divisor cycles. A longitudinal P¹ over an isolated quotient point is contracted, and its one-dimensional cycle pushes forward to zero.

If the entire original cycle is translated, all non-boundary components of Y are precisely these contracted longitudinal curves. Consequently the resultant divisor comes from T_E. At a prime divisor D of the smooth quotient base, the valuation of det S is the length of its cokernel over the DVR O_{B,η_D}; this equals the contribution of T_E there. It does not count the vertical curve multiplicities.

The desired operation is instead

\[
\boxed{\pi_*[W\cap E_0]=\pi_*[W\cap E_\infty]
=\sum_i n_i[b_i].}
\]

These are actual effective zero-cycles, retaining positions and weights. Their classes in CH₀ alone may lose the positions. In intersection notation, the extra degree-one longitudinal class is c₁(O(1)).

## 6. Weight recovery and Chow coordinates

Assume W is the pure closure of a proper entire translated CI, with cycle

\[
[W]=\sum_i n_i[\mathbf P^1\times b_i].
\]

The repository proves that p:W→P¹ is finite flat. One can see the mechanism directly: a power of the ideal of the finite set {b_i} annihilates O_W, so W is finite over P¹; purity gives torsion-freeness on the smooth longitudinal curve and hence flatness. The block over b_i has rank n_i.

Therefore both Cartier endpoint fibers have block length n_i. Put A_ε = H⁰(W∩E_ε,O), for ε = 0,∞. The fixed quotient characters give multiplication operators m_U,m_V on these finite-dimensional algebras. Then

\[
\det(ZI-Xm_U-Ym_V)
=\prod_i(Z-u_iX-v_iY)^{n_i}.
\]

This is the Chow polynomial of the weighted quotient points in the specified affine chart, homogenized in the dual variables. Likewise the spectral projection is

\[
\boxed{\det(A\,m_V-B\,m_U)
=\prod_i(v_iA-u_iB)^{n_i}.}
\]

Both endpoints give the same polynomials. The full algebras and their embeddings retain more information than these determinants: nilpotent shape can differ while the cycle remains fixed. The spectral polynomial alone can also merge different paired quotient points.

There is a second recovery using the saturated pushforwards M_q = π_*O_W(q). For q sufficiently large,

\[
\boxed{n_i=\ell_{O_{T,b_i}}(M_{q+1,b_i})
-\ell_{O_{T,b_i}}(M_{q,b_i}).}
\]

Proof: on the block W_i, the longitudinal finite pushforward is a vector bundle of rank n_i. Its Euler characteristic after twisting by O(q) is linear in q with leading coefficient n_i. Higher cohomology vanishes for q sufficiently large. Equivalently use the multiplication exact sequence for either degree-one endpoint section. A derived version uses Euler lengths for every q in the Grothendieck group **with the finite support retained**, not in unrestricted K₀(T).

The Koszul complex on X together with the boundary equations reconstructs J, its saturation and these endpoint cuts. A downstairs reconstruction should retain the graded multiplication and endpoint maps; the minors alone forget them.

## 7. All Sylvester rank schemes can agree while weights differ

This is a local test of the general binary-family construction, not a claim that both examples are entire translated homogeneous CIs of prescribed degrees in P³.

Let the base be Spec k[[u,v]], with longitudinal coordinates [T:S]. Consider

\[
\begin{aligned}
f_A&=(u+v)T+uvS,&g_A&=(u+2v)T+2uvS,\\
f_B&=uT+vS,&g_B&=uT+(v+uv)S.
\end{aligned}
\]

Both pairs are proper complete intersections on the smooth threefold. Every form has residual degree one and no universal endpoint factor. Their 2×2 Sylvester matrices satisfy exactly

\[
I_1=(u,v),\qquad I_2=(u^2v).
\]

Thus every scheme-theoretic rank stratum agrees.

For A, invertible row operations recover the ideal (uT, vT+uvS). On ST≠0 this is (u,v), so the saturated closure is P¹×{0}, with weight one.

For B, g_B−f_B=uvS. On S≠0, writing r=T/S and then restricting to r≠0, the ideal is

\[
(ru+v,uv)=(ru+v,u^2).
\]

The vertical weight is two. Its saturated homogeneous ideal is

\[
(uT+vS,u^2,uv,v^2).
\]

Its endpoint cuts are (v,u²) at T=0 and (u,v²) at S=0, each of length two; A has length-one cuts. This proves that even all the determinantal rank schemes do not recover the weights or the endpoint schemes in general. It does not prove that rank schemes supplemented by the full endpoint data must fail, nor does it rule out extra consequences on a more restricted homogeneous source locus.

## 8. The two requested illustrations

### (4,4): residual degree zero really occurs

For

\[
F_0=x^4-z^3w,\qquad G_0=y^4-zw^3,
\]

write A=1−V, B=U⁴−V³. Their pulled-back equations are

\[
s^{12}t^4 A,\qquad s^4t^{12}B.
\]

After individual endpoint factors are removed, both residual degrees are zero. The joint ideal is simply (A,B) on T; W=P¹×V(A,B), with four reduced points in characteristic zero. The base Koszul complex recovers them, and both endpoint cuts equal V(A,B).

A useful presentation check: replace the generators by F₀+G₀ and F₀+λG₀, with λ≠0,1. The same original ideal now yields residual degree-eight forms

\[
As^8+Bt^8,\qquad As^8+\lambda Bt^8.
\]

Their resultant is a nonzero constant times A⁸B⁸. Their joint saturation still gives (A,B). Thus the raw resultant and residual widths depend on the equation presentation, even for the same embedded CI.

More generally, if d=0<e, the Sylvester map is f·Id_e and Res(f,g)=f^e; its rank-zero locus is only f=0, whereas whole-fiber containment still requires all coefficients of g to vanish. If d=e=0, a binary divisor resultant has no information about the codimension-two incidence; use the base Koszul complex.

### (4,5): both actual endpoint schemes display 3 and 2

Use the accepted R-0089 pair

\[
H_U=z^2y-x^3,\quad H_h=y^3-xw^2,\quad D=x^2y^2-z^2w^2,
\]
\[
F=zH_U-wH_h+D,\qquad
G=(x^2+yw)H_U+(y^2+zx)H_h.
\]

Its cycle is 3[C_{1,1}]+2[C_{1,-1}]. Set

\[
A=U-1,\quad H=U^3-V^2,\quad \tau=r^5.
\]

Removing the universal endpoint factors gives

\[
f=A+(U^2-V^2)\tau-VH\tau^2,
\]
\[
g=A+[UV A+H]\tau+U^2H\tau^2.
\]

Both residual degrees in r are ten. Direct calculation, independently checked, gives

\[
\operatorname{Res}_\tau(f,g)=A^3H^3,
\qquad\boxed{\operatorname{Res}_r(f,g)=A^{15}H^{15}}
\]

up to the harmless sign convention. Substitution τ=r⁵ raises the quadratic resultant to its fifth power.

The coefficient-zero ideal is (U−1,V²−1), reduced at both points. The 20×20 Sylvester matrix has corank twenty at each. The resultant treats its two endpoint divisors U=1 and U³=V² with equal multiplicity fifteen. None of those observations distinguishes the actual weights three and two.

Here the full endpoint calculation is short. Put a=1−U²τ and b=1−Vτ. Near r=0, a is a unit and

\[
f=aA+\tau bH,\qquad
g\equiv-\frac{\tau^3H^2(U-V-H\tau)}{a^2}\pmod f.
\]

After saturating by r, the local closure ideal is (f,H²(U−V−Hτ)). Setting r=0 gives

\[
\boxed{I_0=(U-1,(V-1)^3(V+1)^2).}
\]

For the other endpoint, reverse the ambient coordinates: [z:x:y:w]↦[w:y:x:z]. This preserves F and changes G to −G. The adapted quotient coordinates are

\[
U^-=V^2/U^3,\qquad V^-=V^3/U^4,
\qquad r^-=U/(Vr).
\]

The same calculation gives

\[
I_\infty=(U^--1,(V^--1)^3(V^-+1)^2).
\]

In the original quotient coordinates this is

\[
\boxed{I_\infty=(U^3-V^2,(V-U)^3(V+U)^2).}
\]

Both schemes have length three at (1,1) and length two at (1,−1). They lie on different transverse curves and retain different embeddings. Their weighted cycle, and therefore their paired and spectral Chow polynomials, agree.

An independent saturation computation gave the equivalent opposite-endpoint ideal

\[
((U-1)^3,(U-1)^2(V-1),V^2-3U^2+3U-1).
\]

Equivalence follows on UV≠0 by using V²=U³: the second generator of the boxed ideal is a unit times (V−U)(U−1)²; multiplying by V+U yields a unit times (U−1)³. This also checks the opposite-coordinate presentation.

## 9. What is established, and what remains open

**Established external theory:** the relative resultant line, Koszul pushforward, gcd/rank strata, strict-transform torsion, and the generic-length interpretation of degree.

**Established repository input:** the separated product over T, the finite flat longitudinal closure for actual entire translated CIs, its contraction to the original embedded scheme, and weighted endpoint cuts.

**Deductions checked here:** the precise boundary correction between residual incidence and joint closure; the failure of all Sylvester rank schemes to recover weights for general local binary families; and the explicit resultant and both endpoint ideals in (4,5). The latter were checked both through algebraic identities and independent elimination. No originality claim is made for the general constructions.

**Remaining boundary issue:** over the entire compact Chow surface, the graph can have singular or reducible fibers and is not known here to be a projective-line bundle. The Deligne/intersection-line formulation applies to appropriate proper flat curve models. On the actual graph, verify flatness or use a justified perfect derived model with its actual boundary line bundles before asserting a global Sylvester-bundle formula. A smooth resolution of source and base permits a determinant-of-cohomology formulation, but does not by itself supply the same regular effective resultant section or the same simple fiber description.

**Remaining STCI issue:** recovery is not an additional obstruction. The unresolved question is what further restrictions the full boundary correction, its two endpoint filtrations, and the contraction to homogeneous degree-a and degree-b equations impose. Equality of the two weighted endpoint cycles is automatic from finite flatness.

Keep the contraction map if the original embedded endpoint schemes in P³ are wanted: the degree-one separated cuts are not interchangeable with the original hyperplane cuts, whose pullbacks have longitudinal order four. Formation of a scheme-theoretic image need not commute with taking a cut.

Finally, preserve equation frames for any period comparison. The cited note exhibits identical endpoint Cartier ideals with a changed framed norm parameter after multiplying by a first-order unit. Recovering the weighted cycle gives no universal first-moment vanishing or complementary-coefficient symmetry; R-0089 already forbids such a conclusion.

The informative next object is therefore the exact boundary correction T_E and its two endpoint filtrations, with their maps to the actual homogeneous equation bundles. Replacing that object by another determinant or by rank ideals alone loses information already shown to matter.
