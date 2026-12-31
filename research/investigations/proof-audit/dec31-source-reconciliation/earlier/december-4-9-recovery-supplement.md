# December 4–9, 2026 — research recovery supplement

- **U** and **R** indicate a discussion prompt and a reported response, respectively.
- **A:** existing archive or research page inspected; a statement's presence in a page is not a proof audit.
- **Q:** unfinished question, motivation, or proposed connection. No assertion of novelty.
- **Gap:** a missing definition, derivation, example or qualification that must be retrieved before the corresponding report can be relied on as a theorem.

Local IDs DR01–DR18 label this supplement only. Conversation times below are UTC where supplied by retrieval; a December 9 UTC timestamp can refer to the evening of December 8 locally. No canonical conversation IDs were returned. Titles are those visible in the recent history, not fabricated links. Earlier DS IDs remain unchanged. Formula notation follows the recovered reports where possible; ambiguous notation is explicitly retained as ambiguous.

## DR01 — The simultaneous formal-neighborhood problem

**Source:** Compare Formal Neighborhoods, Dec. 8–9; U; R (Dec. 9 03:31–03:35 UTC). See also [Explorations in Intrinsic STCI Geometry], §§5–6, and `Symmetry-of-Geometry-Roadmap.md`, §§10 and 12.

The object of comparison is the entire diagram, not just the abstract curve:

$$C=Z_{\mathrm{red}}\subset Z=X\cap Y\subset X,Y\subset \mathbb P^3.$$

User's explicit correction: include the intrinsic formal neighborhood of the actual intersection when different from the reduced curve. Compare its thickenings, the carrier neighborhoods, and the ambient completion using the maps between them. The generic transverse algebra and a Chow cycle are different observations; neither automatically recovers how the thickening varies along the support.

For the marked quartic $C=[s^4:s^3t:st^3:t^4]$, $Q=(x_0x_3-x_1x_2=0)$ gives a ruling projection retracting the curve's neighborhood in $Q$ onto $C$. The earlier assistant reported that even the first infinitesimal neighborhood of $C$ in $\mathbb P^3$ has no retraction. The conormal sequence gives the relevant extension class in $\operatorname{Ext}^1(\Omega_C^1,N^*_{C/M})$. The exact ambient transition computation is not recovered.

The canonical identity $K_C\simeq K_M|_C\otimes\det N_{C/M}$ only records the determinant. The normal sequence in characteristic zero, also in the roadmap, is

$$0\to\mathcal O_C(6)\to\mathcal O_C(7)^{\oplus2}\to\mathcal O_C(8)\to0.$$

Here degrees mean degrees on the normalizing projective line. The sequence is nonsplit, yet either adjunction route gives $K_C\simeq\mathcal O_C(-2)$, since $K_{\mathbb P^3}|_C=\mathcal O_C(-16)$. The normal sequence and the conormal extension controlling retraction are distinct. Extension of a bundle to a first thickening is another distinct question.

**Q:** Understand exactly which internal/external coordinate changes cannot be extended simultaneously. A formal action should encode composable infinitesimal changes; merely knowing the canonical determinant does not record all mixed terms. User wanted geometric arguments and existing references incorporated, not a new coordinate-heavy calculation.

## DR02 — Ribbons, the blow-up and the missing section

**Source:** Compare Formal Neighborhoods; R (Dec. 9 03:37, 03:42, 03:56, 04:07 UTC). Reported calculations, not checked proofs.

For the primitive multiplicity-four case of bidegree $(4,4)$, the retrieved report specifies conormal line $L=\mathcal O(-6)$ and layers $\mathcal O,\mathcal O(-6),\mathcal O(-12),\mathcal O(-18)$. A ribbon is described by a quotient $N_C^*=\mathcal O(-7)^2\twoheadrightarrow L$. On $B=\operatorname{Bl}_C\mathbb P^3$, a ribbon determines a section $S$ of $E=\mathbb P(N_C)\cong\mathbb P^1\times\mathbb P^1$. The reported obstruction for the next extension is the splitting of

$$0\to\mathcal O(2)\to N_{S/B}\to\mathcal O(6)\to0.$$

A contact/incidence construction for a tangent-plane map was also reported to give an extension $0\to\mathcal O(2)\to\mathcal W\to\mathcal O(6)\to0$. The recovered report described a degree-four osculation divisor and the criterion that $\lambda^2$ be scheme-theoretically constant on it for a ribbon-to-triple extension. Neither $\lambda$ nor the precise osculation divisor nor the equivalence proof was recovered; these are not usable statements until those definitions are restored. The discussion invoked classical contact geometry and Bănică–Forster obstruction theory; no exact reference or theorem number was retrieved.

The quartic embedding uses the four-dimensional system $V=\langle s^4,s^3t,st^3,t^4\rangle$ inside $H^0(\mathbb P^1,\mathcal O(4))$. A reported example of a degree-four tangent-plane map is

$$\gamma=[t^4-2st^3:3s^2t^2-st^3:-s^4-s^3t:s^4].$$

The point of the example was that the coordinates of the chosen map supply the missing monomial $s^2t^2$, so the two linear systems together recover the full degree-four system: $V+V_\gamma=H^0(\mathcal O(4))$ in the stated characteristic-zero context. A space curve has many planes through its tangent line; the choice of this tangent-plane map must not be confused with a unique intrinsic Gauss map or with the osculating-plane map. Recover its actual construction and its dependence on the ribbon/carrier before using it as an invariant.

**Unverified residue of the earlier calculation:** the recovery mentions second-order survivors denoted “quadric”, $C=0,BD=-A^2$, and $B=D=0,A/C=1\pm\sqrt{-2}$, followed by a third-order obstruction class $-4/u^5$ and a conclusion that only the quadric extends to multiplicity four in that primitive case. The coefficient names $A,B,C,D,u$ and their parameterization are unavailable. Preserve these as search handles only, not as a new exclusion result; the existing repository is authoritative for the established quartic-carrier exclusion.

**U/Q:** Given the proposed Gauss map recovery of the missing section, does that recovery help the STCI problem? Does the missing section become visible in the intrinsic formal neighborhoods, in the two carrier neighborhoods, and through their compatibility?

## DR03 — Higher normal orders and missing sections

**Source:** Compare Formal Neighborhoods; U, R (Dec. 9 06:59–07:02 UTC).

Put $r=\operatorname{ord}_C(F)$ and $s=\operatorname{ord}_C(G)$. If both are at least two, the first ambient thickening $C_1$ lies inside both carriers and hence inside $Z$. The prior response studied the missing quadratic sections in the space

$$U=H^0(C_1,\mathcal O(2))/\operatorname{im}H^0(\mathbb P^3,\mathcal O(2))\cong k^3.$$

Here $C_1$ is defined by $I_C^2$; the denominator means the image, not the whole ambient section space abstractly. The dimension three is reported. For $r=s=2$, the response discussed leading quadratic forms and subspaces named $A_F,A_G$, extension spaces written $\delta^{-1}(A_F)$, $\delta^{-1}(A_G)$ and $\delta^{-1}(A_F+A_G)$. Exact definitions of $\delta$ and these subspaces were not recovered. The reported common-normal-motion obstruction, for a parameter called $k$ (degree of the common normal direction, precise convention missing), was

$$H^1(\mathbb P^1,\mathcal O(2k-6)),\qquad \dim=5,3,1,0\quad(k=0,1,2,\ge3).$$

The report also records a general missing-section count $q(q-1)(2q+5)/6$; the exact choice of thickening and twist indexed by $q$ and the derivation were not recovered. Do not use the count without recovering those hypotheses.

**Earlier related evidence (not an identification of the missing $\delta$):** November 18 pasted research material records the exact symbol-lifting sequence

$$0\to I_C^{n+1}(d)\to I_C^n(d)\to\operatorname{Sym}^nN^*_{C/\mathbb P^3}(d)\to0$$

and connecting map $\delta_{n,d}:H^0(C,\operatorname{Sym}^nN^*(d))\to H^1(\mathbb P^3,I_C^{n+1}(d))$. Failure for one prescribed symbol does not rule out all possible compatible pairs. Another November report gives an eleven-dimensional missing-symbol space involving $H^1(\mathbb P^3,I_C^3(6))$. Source filenames: `Pasted text(20261118-171203).txt`, `Pasted text(20261118-161408).txt`, reported by retrieval. The original complete files were not inspected in this pass.

**Q:** Find the true joint condition in the higher normal layers, not just another individual lifting condition; compare the resulting spaces with the endpoint actions and first-normal adjunction.

## DR04 — Longitudinal and transverse endpoint formal actions

**Source:** Formal Group Action Analysis, Dec. 7–8; U; R (Dec. 8 03:53, 05:09 UTC). Study both actions separately and together, and ask how to use the blow-up dictionary to recover information about the interior.

Write $C_{u,v}=[1:t:ut^3:vt^4]$, $u,v\ne0$. The longitudinal action is $\lambda\mapsto\operatorname{diag}(1,\lambda,\lambda^3,\lambda^4)$, with infinitesimal generator $t\partial_t$. The transverse torus observables on the dense open are

$$U=x_0^2x_2/x_1^3,\qquad V=x_0^3x_3/x_1^4.$$

A separated model described in the discussion is $\mathbb P^1\times(\mathbb G_m)^2$ with fibers $U=u,V=v$. The actual blow-up sequence producing the relevant open model was not recovered. The opposite endpoint frame was reported as

$$q=\frac{U}{Vt},\quad U'=\frac{V^2}{U^3},\quad V'=\frac{V^3}{U^4}.$$

The monomial change of transverse exponents is

$$\begin{pmatrix}-3&2\\-4&3\end{pmatrix}.$$

These formulas preserve the explicit endpoint comparison rather than treating the endpoints independently. The broader preference for homogeneous Chow coordinates remains; this torus chart is a local comparison, not a replacement for the primary homogeneous construction.

For a purported endpoint CI grading, the recovered report gives

$$H_0(z)=\frac{(1-z^f)(1-z^g)}{(1-z^3)(1-z^4)},\qquad(f/a,g/b)=(1,3)\ \text{or}\ (3,1).$$

It also gives $\delta_0+\delta_\infty=m(2a+2b-7)+\deg\mathcal E$ with $m=ab/4$. The exact local graded algebra, meanings of $f,g,\mathcal E$ and hypotheses of these formulas were not recovered. A conductor duality expression involving $\pi_*\mathfrak c$ and $\mathcal E$ was returned only as a truncated fragment and is not transcribed as an identity. In the reduced arrangement case the separately recovered genus formula in DR05 has no such correction term.

**Q:** Which compatible formal actions extend across both endpoint charts and actual global carriers? Which of their invariants descend to the arrangement rather than depending on chosen equations?

## DR05 — Cobordism: actual CI families, arrangements and singleton support

**Source:** Translate Cobordism Degeneration Discussion, Dec. 8–9; U, R (Dec. 9 04:24 UTC). Compare [Intrinsic Geometry of STCI], §5, and the existing `Symmetry-of-Geometry-Roadmap.md`, §12 (A).

Start with general surfaces of degrees $a,b$, $ab=4m$, whose intersection is a smooth integral curve $D$. The question is whether an actual family of intersections can end at a translated arrangement or a nonreduced scheme with sole support $C$, and where the topology is retained as the reduced support changes. Distinguish families in the Chow variety from flat families of proper intersections of the actual defining surfaces.

$$\deg D=4m,\quad\omega_D=\mathcal O_D(a+b-4),\quad p_a(D)=1+2m(a+b-4).$$

For a reduced arrangement of $m$ distinct marked translates meeting only at the two endpoints, normalization gives $p_a(Z)=1-m+\delta_0+\delta_\infty$. If it is a CI of degrees $a,b$, this requires

$$\delta_0+\delta_\infty=m(2a+2b-7).$$

Away from the endpoints the support has $m$ disjoint copies of $\mathbb G_m$. The cycle specialization $\sum[C_i]\rightsquigarrow m[C]$ is not sufficient for CI realizability.

**Fixed-quadric control:** translates lying on the same smooth quadric have class $(1,3)$ in the chosen ruling convention. The complete linear system $|\mathcal O_Q(m,3m)|$ contains the smooth generic member, an arrangement of such translates, and the divisor $mC$. Its arithmetic genus is $(m-1)(3m-1)$. For $m>0$ it equals the CI genus above precisely when $2(a+b)=3m+4$; the recovered example is $(a,b,m)=(4,4,4)$. Equality of genus does not establish that the family is a family of ambient complete intersections. The quadric control illustrates both the utility and the limit of a family on one carrier.

The recovery also returned a proposed algebraic cobordism expression $[D]=m[C]-m(2a+2b-7)[\mathbb P^1\to p]$ in an incompletely specified $\Omega_1$. The target space, coefficient convention, normalization and proof were not retrieved. In particular one cannot equate cobordism classes of curves over a point with classes of maps into an ambient variety without specifying the theory. Preserve the expression as a reported lead only.

The existing roadmap already distinguishes nearby/vanishing cycles, topological manifold cobordism, Levine–Pandharipande double-point cobordism, and birational cobordism. A torus orbit family over the punctured parameter line is globally trivialized by the action; its cohomological monodromy alone cannot obstruct the desired CI limit. The question concerns local specialization, semistable skeleta, endpoint contributions and carrier compatibility. The roadmap contains a worked folded-skeleton comparison; link rather than duplicate it.

## DR10 — Cross-ratio collisions: product observation versus separate contact

**Source:** Dec. 5 21:58–22:02 UTC retrieval; R. This is a separate strand from intrinsic four-point moduli.

For the cut $03|12$, a recovered coordinate cross-ratio is

$$q=\frac{(a_3-a_0)(a_2-a_1)}{(a_2-a_0)(a_3-a_1)}.$$

Pair separation supplies a double zero in the reported example, but the product observation forgets the separate within-pair differences. The reported additive/product model has a reduced boundary relation $u_{03}=2u_{12}$ and a third thickening $(u-2v)^3$ in a surface. The definitions of the boundary coordinates and the exact thickening argument are not retrieved. The important correction from the subsequent exchange: the four coordinate values of a point of $\mathbb P^3$ are not inherently an intrinsic four-point configuration. The construction depends on coordinates. The six ratio observables obey $r_{ij}r_{jk}=r_{ik}$ and retain separately labeled diagonal comparisons where defined. This is another example of one observation combining contact orders and forgetting separate rates. It is not a replacement for the homogeneous Chow form or proof of a universal first-moment condition.

## DR11 — Group-law degeneration and root-of-unity orbit collisions

**Source:** Dec. 4 19:56 UTC and Dec. 8 23:15 UTC reports (R); [Degeneration of Group Laws and Quartic Arrangements] (existing page linked in roadmap; not reread in this pass).

Recovered formulas for the two-frame group-law comparison include

$$[A:U]*_\delta[B:V]=[AB+\delta UV:AV+BU],$$

$$ (3,1)\longrightarrow(1,1)+2(1,0),\qquad (r,r^3,r^4)\longrightarrow(z,3z,4z),\qquad (q_j/q_i-1)/\lambda\longrightarrow z_j-z_i.$$

These formulas refer to the earlier chosen degeneration charts and ruling convention, not to all possible CI families. The saved page describes the corresponding boundary components and coalescing simple poles of invariant differentials. The exact frame comparison and parameter scalings belong to that page.

For a cyclic orbit the earlier symmetry discussion recorded

$$\prod_{\zeta\in\mu_n}(X-\zeta aY)=X^n-a^nY^n$$

in the split separable case, with the weighted orbit pencil a line joining $n[0],n[\infty]$ in $\operatorname{Sym}^n\mathbb P^1$. Cyclic lines are secants of the Veronese curve and can limit to tangent pencils. This latter material is already preserved in the Dec. 8 weighted-fiber addendum, not a new result.

**Gap:** the earlier review identified a specific characteristic-zero failure of a binomial/root-of-unity CI degeneration. The precise family, obstruction, and assumptions were not recovered. Do not substitute the superseded universal $M_1$ claim or assert an exclusion from the orbit identity alone. See DR18 for the status of the endpoint trace.

## DR12 — Weighted fibers and valuations: material already documented

**Source:** Roots Of Unity And Closure, Dec. 8; [Geometry and Algebra from Symmetry], both dated addenda (A, directly inspected).

Roots of unity and non-Archimedean completeness do not force algebraic closure: $\mathbb C((t))$ is the recorded counterexample. Valuations extend to algebraic extensions and a Galois group acts transitively on extensions of a valuation; decomposition and inertia describe further structure. In the characteristic-zero/algebraically closed constant field setting, let $K=k(x)$, $F$ its algebraic closure, $G=\operatorname{Aut}(F/k)$, $H=\operatorname{Aut}(F/K)$ and $\Omega$ the nontrivial valuation classes trivial on $k$. The saved note gives points as $\Omega/H$, transformations from $N_G(H)/H$, and finite-index overgroups $J\supset H$ as weighted cover fibers, with multiplicity $[J_w:H_w]$. Classical pencils are $B+f^*[y]$, including non-Galois covers; $B$ is the fixed divisor. The page identifies Lüdtke's reconstruction theorem and qualifications. Keep the original addendum as the detailed note and link it in the future vault.

**Gap:** no precise new Dec. 4–9 argument varying rational/real point weights was recovered. Do not conflate the degree of an integral effective divisor in a symmetric power, weighted pointed-curve stability, and a chosen numerical polarization. Preserve the question about varying weights as a question. DS27 already distinguishes canonical degrees of fibers from moduli-space canonical geometry.

## DR14 — Tropical descent and the limits of single-valued modifications

**Source:** Dec. 6; existing `Second Pass/tropical-addendum.md` as returned in retrieval; existing notebook and roadmap (A). This is primarily a link, with formulas retained here because of the formal-neighborhood comparison.

Proposed boundary divisor group $A_B$ and relation subgroup $P_B$ lead to testing whether an observable descends through $q$ by comparing $q(v)=q(w)$ with equality of the observable at $v,w$. The saved proposal is

$$\mathscr Q_U=\operatorname{coker}(\mathscr{PL}_{\operatorname{Trop}(U)}\to(q_U)_*\mathscr{PL}_{\Sigma_Z}).$$

The sheaf definition, refinements, sufficiency and hypotheses remain to be established. The recovered counterexample in the notebook uses $X=(\mathbb G_m)^2\setminus(V(x-y)\cup V(xy-1))$ and the additional deleted divisor $x=1$. Two valuations with old observation $(0,0,1,2)$ can have orders 1 and 0 on $x-1$. This is a warning against an unrestricted single-valued graph-modification assertion; the detailed choices of valuations are in the prior note. The four-line example includes $E^\circ\cong\mathbb G_m$ and $v_E=v_1+v_2$, with contraction removing the ray. Keep local fan coarsening separate from a global lattice quotient.

**Q:** compare boundary extension, integral visibility and PL descent, small opens and higher-order gluing, rather than asserting that all the obstructions coincide. No missing new small-open calculation was recovered.

## DR15 — Relative tropicalization and adjunction in families

**Source:** Valuations For Quartic Problem, Dec. 7–8; U; [Intrinsic Geometry of STCI], directly inspected (A), and earlier SP-I24.

Distinguish removing $F=0,G=0$ and mapping to $\mathbb G_m$, from additionally deleting coordinate hyperplanes, and from using the full intrinsic torus. In the earlier formulation with $r=\gcd(a,b)$ (not the normal order $r$ of DR03), a relative function was $F^{b/r}/G^{a/r}$ and the observed valuation $(b/r)v(F)-(a/r)v(G)$. It does not determine both individual orders. The page compares these with resolved-pencil/dicritical divisors, Rees valuations, log models and finite generation. The open question calls for an actual family in which adjunction holds generically and the appropriate information survives at a desired limit.

For a transverse gluing/linkage divisor on $C$, the earlier page records degree $4(a+b)-14$ via the normal determinant. If the special CI is nonreduced along all of $C$, that determinant vanishes identically on $C$; taking the first nonzero parameter coefficient retains a limiting section but generally depends on the family. Distinguish this from the intrinsic dualizing line, which is preserved in a flat proper CI family. These are already recorded; the gap is the common geometric lifting condition, not another restatement of the degree.

## DR16 — Sarkisov, conductor, mixed normal terms: preserve the independent page

**Source:** Sarkisov Link Geometry, Dec. 7; related discussions Dec. 8–9; [Explorations in Intrinsic STCI Geometry] (A, directly inspected).

The page has eleven sections including a resolved pencil/socle comparison, first-symbol extension and contraction descent, common ambient neighborhoods, two cubic restrictions, mixed-term ambiguity, global support/rank test, Artinian degree recognition, and quadric collisions. The blow-up of the quartic is also described via a Sarkisov link to $V_5$ blown up along a conic. The exceptional image is nonnormal; the conductor compares three branches, including first transverse terms. User's specific question: where does the family of quadrics parameterized by $q$ go under the link? The existence of the link is not the answer to that question.

For the paired-projection rectangle, the page uses cubics $H=z^2y-x^3$ and $K=y^3-xw^2$ (its own coordinate convention). With nilpotence indices $\alpha,\beta$ for the images of $H,K$ in the generic transverse algebra, the inclusion $(H^\alpha,K^\beta)\subset(F,G)$ supplies a coefficient determinant of degree $3\alpha+3\beta-a-b$. Axial restrictions need not determine the mixed terms. The inspected page states a restricted affine ambiguity given by $HK\cdot P$, with $P$ in the appropriate colon ideals at the two other components, and further global tests that still do not recognize the two defining degrees automatically. The open task is to constrain the joint image/colon resolution, not just construct a supported thickening of the correct degree. The page explicitly reconciles many findings with existing results and does not claim an all-degree exclusion.
