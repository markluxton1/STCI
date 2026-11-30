# November 30, 2026 — birational geometry, FM, Losev–Manin, balancing and realization closures

**Conversation archive (reconstructed).** All user turns in this thread are quoted in order; the assistant's mathematical content is recorded in chronological order, including proposals, formulas, examples, non-results and corrections. This is a manually reconstructed research transcript, not a verbatim platform export: prose and rendered diagrams are condensed, and source links are provided where recoverable. Historical claims below are not automatically accepted results. See [the follow-up research note](../../arguments/torus/spectral_closure_degree_tests.md) for the new test and current status. No other conversations or personal context are included.

## Turn 1

**User:** Is there any advantage to studying the birational geometry of our moduli space together with the fibers from a forgetful map?

**Assistant:** Study birational geometry relative to forgetful maps rather than the moduli spaces in isolation. The Chow polynomial describes the configuration, forgetting exposes individual contributions to invariants, and birational geometry describes degenerations toward the small diagonal.

In the homogeneous Chow model H_m(X,Y,W)=prod_i(w_i X+u_i Y+v_i W), distinguish a component. The marked configuration maps to the space of remaining factors by forgetting and to the unmarked configuration by multiplying. Fix H_{m-1}; multiplication H_m=H_{m-1}(wX+uY+vW) is linear in the last factor. The first coefficient functional on H_m restricts to a linear form A(H_{m-1})w+B(H_{m-1})u+D(H_{m-1})v. Generic completion fibers are cut by hyperplanes, whereas the coefficient-zero base locus gives exceptional fibers. Projective planes give generic lines; projective lines give generic single completions.

Existing precedents: Fulton–MacPherson configuration compactification (blowups retaining collision directions), Kapranov Chow quotient (stable pointed P1), and relative projective geometry. Compare successive partial diagonals and the intersections of completion fibers, obstruction locus, exceptional divisors, and realizability. Forgetting a component need not preserve CI; induct on geometry rather than assuming CI descends. Check descent under the common torus action. Prioritize generic and exceptional fibers of the obstruction locus.

## Turn 2

**User:** Let's do that

**Assistant:** Spectral projection is H_Z(A,B)=prod_i(v_i A-u_i B)=sum_j c_j A^{m-j}B^j with A=p03, B=p12 (up to conventional normalizations); M1=0 is c1=0. It is not the full Chow form, which retains additional paired data.

Sym^m P1=P^m, obstruction V(c1)=P^{m-1}. Write retained H_{m-1}=a0 A^{m-1}+a1 A^{m-2}B+... and append vA-uB; c0=v a0, c1=v a1-u a0. Marked obstruction incidence:
\[
 \widetilde D_m=V(a_0u-a_1v)\subset\mathbf P^{m-1}\times\mathbf P^1.
\]
Forgetful map to P^{m-1} has unique point [u:v]=[a1:a0] when (a0,a1)≠(0,0); otherwise entire P1. It is the graph closure of projection, hence Bl_{P^{m-3}} P^{m-1} (empty center for m=2). Examples m=2 P1, m=3 F1, m=4 blowup P3 along line, m=5 blowup P4 along plane. Smooth toric. Exceptional center a0=a1=0 is B²|H_{m-1}, i.e. at least two spectral factors with v=0. Ordinary collisions in the translate torus do not jump fiber dimension.

Common scaling [u_i:v_i]→[lambda u_i:v_i] induces c_j→lambda^j c_j; equivariant blowup. On the finite locus, quotient of depressed nonzero coefficients is the corresponding open of P(2,3,...,m) (with nonzero constant term for genuine torus). Generic marked forgetful map stays birational. Restoring a provisional P2 factor model gives a0u-a1v=0, a projective line, with Gm of genuine completions when both u,v nonzero.

Small diagonal nu_m([u:v])=[(vA-uB)^m] pulls c1 back to -muv^{m-1}. In char 0, intersection with V(c1) consists of 0 and infinity, multiplicities 1 and m-1, outside translate torus. If char divides m the whole diagonal is contained. Universal nonreduced CI containment remains open. Next: forget two components.

## Turn 3

**User:** Let's do that but let's also use the FM construction for our models and forgetful maps

**Assistant:** For spectral P1 or provisional smooth compactification S of full translate torus (suggested P1×P1 so the spectral projection is a morphism), form FM S[m]→S^m by blowups of diagonals in decreasing cardinality, using transforms. Smoothness and SNC follow from Fulton–MacPherson and Li Li wonderful building sets. Compatible forgetful morphisms S[m]→S[m-1]→S[m-2], with ordinary coordinate projections downstairs. Multiply Chow factors; retain directions/scales of collisions upstairs. Start labeled, then take appropriate permutation/torus quotients.

Fix H_{m-2}=a0 A^{m-2}+a1 A^{m-3}B+... . Adding two factors yields obstruction
\[
 a_1v_1v_2-a_0(u_1v_2+v_1u_2)=0.
\]
For a0≠0 this (1,1) divisor is graph of involution iota([u:v])=[a1 v-a0 u:a0 v]. Fix r=m-2 distinct retained spectral points z_i. FM fiber over them is Bl_{(z_i,z_i)}(P1×P1): pairwise collisions on curve are divisors, nontrivial blowups arise when both new points meet same retained marking. Picard generated by H1,H2,E_i. Strict transform of graph class H1+H2-sum_{z_i=iota(z_i)} E_i. A center belongs to graph iff a1 v_i=2a0 u_i. Generic obstruction fiber smooth P1, self-intersection 2; at a single special center the restriction of global lifted divisor contains strict transform plus E_i, strict transform self-intersection 1. Distinguish total and strict transforms.

Full provisional S=P1×P1 model: completion space S×S=(P1)^4, spectral equation cuts graph × P1×P1=(P1)^3. Blow up point centers (z_i,z_i), surfaces S×{z_i}, {z_i}×S and diagonal Delta_S. Generic char 0 retained data avoid point centers; intersect the surface centers along 2r+2 disjoint rational curves under genericity (diagonal spectral involution has two fixed points including infinity). Generic restricted fiber is blowup along these curves. Projection of full FM to spectral FM is not automatic when different translates share q.

On a collision partition with multiplicities n_i and distinct spectral coordinates [u_i:v_i], sum n_i=m, restriction on torus is
\[
 \sum_i n_i u_i\prod_{j\ne i}v_j=0.
\]
This is the equation with denominators cleared on the torus (global pullback to boundary may have extra factors). Partitions of 4: q1+q2+q3+q4; 2q1+q2+q3; 2q1+2q2; 3q1+q2; 4q1. Independent of collision directions.

Introduce Q_i=u_i prod_{j≠i}v_j; quotient by common scaling in P^{m-1}, remove Q_i=0 and Q_i=Q_j for distinct spectral configurations. Obstruction is sum Q_i=0. This suggests De Concini–Procesi wonderful model directly on projective arrangement. FM model choice provisional, universal CI moment unresolved.

## Turn 4

**User:** Let's do it

**Assistant:** The arrangement Q_i=0,Q_i=Q_j is projectivized essential braid arrangement A_m, treating Q_0=0. Its minimal wonderful model is Mbar_{0,m+2} by De Concini–Procesi/Kapranov, with markings 0,infinity,q_i; fixing endpoints leaves common scaling. m=2 P1, m=3 degree-five del Pezzo, m=4 Mbar_{0,6}. Ordinary stable-curve forgetful maps, universal curves, cross-ratios, boundary strata.

Kapranov map kappa_infty:Mbar_{0,m+2}→P^{m-1}. H=sum Q_i=0; D=kappa_infty^{-1}H. In char 0 H contains no nonempty blowup center, so total transform equals strict transform, class psi_infty. Forget 0: f0:Mbar_{0,m+2}→Mbar_{0,m+1}. Remaining coordinate group affine (translation and dilation). H chooses the barycenter as origin. Projective projection from d=[1:...:1] restricts to isomorphism H≅P^{m-2}, since d∉H. Thus restricted f0 is birational. Over nodal base, on component carrying infinity the weighted barycenter uses multiplicities of spectral marks attached along each branch. If it lies at a node, the corresponding entire attached subtree belongs to obstruction fiber; otherwise a point. For m=4 the obstruction is Bl_{10 points} P2 (plane section of Kapranov blowup at five points and ten lines), maps to Mbar_{0,5}=Bl_4 P2 contracting six curves associated to colliding pairs at barycenter. These descriptions presume char 0 and labeled spectral model. If char divides m, projection center lies on H.

Dictionary: M1=0 centering, class psi_infty, forget origin universal curve, exceptional fibers barycentric collision subtrees. Suggested connect psi_infty with differential form gluing. No universal CI vanishing proved.

## Turn 5

**User:** Let's first determine all the forgetful maps, inducing the cases where we forget the special sections of 0 and infinity to see if there's a more symmetric construction that allows us to treat them all the same or if there's a fundamental difference. 

I would imagine there is a fundamental difference because those two sections represent where the curves in our arrangement never move. 

So maybe we should see how they differ and if \bar(M_{0,m+2}) is the right space or if the two endpoints mean we have to treat two of the marked points differently than the others

**Assistant:** Losev–Manin space is designed for two special endpoints and movable coincident points. Classify forgetful maps for (P;o,p;x_1,...,x_m): forget k movable → Gm residual symmetry; forget origin plus k → affine group; forget infinity plus k → affine in reciprocal coordinate; forget both plus k → PGL2, subject to at least 3 retained marks for ordinary stability. Forgetting movable changes arrangement, forgetting endpoint changes equivalence structure.

Homogeneous determinant bracket [a,b] on V (dim V=2). q_i proportional to [x_i,o]/[x_i,p]. Obstruction
\[
 M(o,p)=\sum_i[x_i,o]\prod_{j\ne i}[x_j,p]
\]
has multidegrees (1,m-1,1,...,1). Endpoints symmetric as torus definition but not in this equation. For F(z)=prod_i[x_i,z], M(o,p)=dF_p(o), classical binary polar. If distinct x_i and char 0, gradient has no common zeros (Euler plus squarefree), so beta_F(p)=P(ker dF_p) defines morphism of degree m-1. Forget origin gives one generic point; forget infinity m-1; forget both gives rational curve (m≥3 retained distinct stable marks). Forget one movable gives one generic point. Boundary exclusions may remove points; statement is generic on compactified models.

Endpoint exchange gives companion M(p,o)=dF_o(p), corresponds to penultimate coefficient / sum reciprocals on torus; classes psi_infty and psi_0 exchanged. Whether both are required by actual geometric gluing is a separate question.

Losev–Manin (Losev–Manin, *New moduli spaces of pointed curves and pencils of flat connections*; Hassett, *Moduli spaces of weighted pointed stable curves*) uses weights (1,1,epsilon^m), 0<epsilon≤1/m. Smooth toric permutohedral variety Lbar_m. Ordinary Mbar_{0,m+2} has tree curves, all marks interchangeable, no collisions; weighted model chains between heavy endpoints, light collisions permitted, toric. Hassett reduction contracts light-only tails. Forget light marks stays in family, forget heavy mark leaves total weight ≤2, not stable under same weights. Ordinary space can still resolve finer collisions and allow endpoint forgetting. Dense torus (Gm)^m/Gm includes small diagonal [1:...:1], no bubbles. Sum Q_i=0 hyperplane; two birational maps to P^{m-1} related by Cremona. Heavy marks on spectral P1 and fixed endpoints in embedded P3 are a priori distinct, require precise bridge via Chow/Plücker geometry. Polar identity is promising.

## Turn 6

**User:** So what would this suggest we should do if we want to understand the M_1=0 locus?

**Assistant:** Study D_m as its own subvariety in Lbar_m. D_m^o = V(sum Q_i)∩T_m is P^{m-2} minus m coordinate hyperplanes in general position, matroid U_{m-1,m}. Its closure in permutohedral space is maximal wonderful model of coordinate arrangement (De Concini–Procesi, Feichtner–Sturmfels); smooth rational projective SNC boundary.

Boundary divisor for ordered partition I|J is Lbar_|I|×Lbar_|J|. Choose dominant I for map to P^{m-1}; sum Q_i restricts to sum_{i∈I} Q_i, so D_m∩B_{I|J}=D_|I|×Lbar_|J|. Dominant singleton impossible, size two ratio [1:-1], size three D3=P1, size four D4=Bl_6 P2, recurse. Orientation matters.

Forget two light marks. Over retained torus let s=sum retained Q_i. Completion Q_{m-1}+Q_m=-s after normalization. Generic compactified fiber P1, over s=0 degenerates into two rational curves (opposite pair plus boundary). Relative toric fiber may be viewed as permutohedral surface L3 by collapsing retained block, with equation a line; when s=0 the line passes a blowup center, giving an exceptional component.

Trop(D_m^o)=B(U_{m-1,m})={w in R^m/R1: min_i w_i occurs at least twice}. For m=3 this is three balanced rays. Proposed compare with project Chow fan and investigate endpoint involution. Intrinsic geometry solved by existing wonderful theory; actual CI inclusion is not.

## Turn 7

**User:** Let's do it. The M_1 condition may be related to tropical balancing

**Assistant:** Distinguish tropical balancing of lattice directions, cancellation of minimum valuation terms, residue balancing of field-valued coefficients. Over non-Archimedean algebraically closed field, tropical hyperplane min attained at least twice, multiplicity one; m=3 primitive rays (1,0),(0,1),(-1,-1) sum zero. Valuations of (1,1,1) and (1,1,-2) agree for trivial valuation on constants though only second balanced. Ordinary tropicalization cannot distinguish small diagonal from balanced locus; need leading coefficients.

Actual spectral character xi=x1x2/(x0x3). On C_i=[s^4:s^3t:u_i st^3:v_i t^4], xi=q_i=u_i/v_i. Tropical curve direction (0,1,3,4) modulo diagonal; linear form ell(w)=w1+w2-w0-w3 kills common direction. Thus tropical quotient spectral valuation is val(u_i)-val(v_i). Compare translated tropical lines → transverse configuration → spectral valuations. Fink, *Tropical cycles and Chow polytopes*, explains limitations of ordinary Chow polytopes; constant translates have same tropical cycle under trivial valuation.

Endpoint incidence graph G_m has two vertices p0,p∞ and m parallel edges. Boundary map columns (-1,1), so H1(G_m;k)=ker partial=V(sum q_i). Graphic matroid U_{1,m}, cographic U_{m-1,m}. This matches matroid of balanced spectral locus. Natural rational differential
\[
 \eta=\tfrac14\xi\,d\log(x_3/x_0)
\]
restricts on each normalized component to q_i (s dt-t ds)/(st); residues q_i at p0, -q_i at p∞. Rosenlicht regular differential criterion: for reduced arrangement and simple poles, all local regular functions have common residue value at each singular point, so eta∈H0(Z,omega_Z) iff M1=0.

Nonreduced case: finite flat projection pi:Y→P1 [x0:x3] for CM curves avoiding center. Finite-morphism duality pi_*omega_Y=Hom(pi_*O_Y,omega_P1). On z=x3/x0, candidate functional g↦(1/4)Tr_pi(g xi) dz/z; at g=1 trace/4=sum n_i q_i. Multiplicities enter without smoothability. Need actual CI geometry to force extension; duality alone doesn't. Dictionary: conservation of flows, residues, projectivized cycle space, cographic Bergman fan, wonderful compactification, weighted traces. Next finite-duality extension.

## Turn 8

**User:** Let's continue

**Assistant:** For Y=V(F,G) degree (a,b), trace_pi(xi)=4M1, nilpotents counted by generic lengths. Scheja–Storch finite-flat CI trace formula Tr(g)=lambda(Jg), where J relative Jacobian D12 and lambda residue generator; holds even nonreduced. Under adjunction candidate homogeneous rational section x1x2 D12/(4 x0²x3²) has degree a+b-4, as required by omega_Y=O_Y(a+b-4).

A=k[x0,x1,x2,x3]/(F,G) finite free over R=k[x0,x3]. Endpoint fibers are Artin local CIs; Jacobian generates socle char 0. Since x1,x2 vanish at endpoints, x0x3 divides x1x2D12 in A. Need x0²x3² divisibility for regular dualizing section. Distinction lives in first infinitesimal neighborhood, not fiber alone; weighted residues equivalent to extra vanishing for the trace functional under whole translated support.

Invariant case: choose semi-invariant F,G with restrictions on disjoint line x1^a,x2^b, weights a,3b. Then F≡x1^a mod x0² and G≡x2^b mod x3² (weight support). Over R/(x0²), G monic in x2, filtration by powers of x1 has free successive pieces; multiplication by x1x2 strictly raises filtration, trace zero mod x0². Since trace=4M1 x0x3, M1=0. Includes reduced arrangements and invariant nonreduced CIs. This proof overlaps established repository results; stronger accepted sign-invariant ACM theorem does not require CI.

Compare Hilbert–Chow fibers with fixed invariant cycles and actual invariant ideals. Need not preserve reducedness; initially asked whether invariant limit retains enough CI structure. D'Andrea–Jeronimo trace/resultant literature relevant; arbitrary limits may not be CIs.

## Turn 9

**User:** Why not just pass to the toric limit? We don't need CI to hold, just for M_1 to be preserved

**Assistant:** Yes: Y0=lim_{lambda→0} lambda·Y under intrinsic torus fixing each C_i setwise. Specialization of fundamental cycles gives [Y0]=[Y]=sum n_i[C_i], hence M1 unchanged. Embedded points, loss of CI allowed. But invariance alone cannot force M1=0 (single C is invariant with moment 1). Weight initial ideal in_w((F,G)) (whole ideal, not merely initial equations) preserves graded Hilbert function and Hilbert series (1-t^a)(1-t^b)/(1-t)^4; saturation can change finite-degree pieces, not Hilbert polynomial. Minimal resolution and CI not necessarily preserved. Seek weaker inherited condition using grading, CI Hilbert series, support and multiplication by x1x2. Existing repository shows Hilbert numerator alone does not establish required finite-flat parity; this is a research question, not a proof.

## Turn 10

**User:** Yes - take a CI V(F,G) and then pass to the toric limit. What is M_1 in that case? We know that if the CI contains m distinct components, M_1 = 0. Can we generalize that when the CI contains collision of components m

**Assistant:** If [Y]=sum_{i=1}^r n_i[C_i], m=sum n_i=ab/4, toric limit same cycle and H_{Y0}=prod_i(v_iA-u_iB)^{n_i}. M1(Y0)=M1(Y)=sum n_i q_i. For m=4 weighted conditions for 1+1+1+1,2+1+1,2+2,3+1,4 as above. Unconditional preservation.

Let R_{a,b} be actual realizability locus, R^{dist} reduced distinct full arrangements. Distinct-component theorem gives R^{dist}⊂V(M1); closure also contained by homogeneous coefficient vanishing. Every collision that is an actual specialization of such cycles satisfies weighted balancing regardless of limiting scheme. Vertical toric degeneration changes scheme but not cycle; horizontal collision changes Chow point. We suggested testing cycle-level inclusion R⊂closure(R^{dist}), weaker than smoothing arbitrary embedded multiple structures. If true implies no diagonal in char 0. **Correction from current repo:** this proposed inclusion is false in the full arrangement space for exceptional (4,4) actual pairs. See turn 12; no universal conclusion. Losev–Manin interior allows collisions but is only spectral, not full cycle moduli.

## Turn 11

**User:** Let's do that - determine the closure of that locus in our moduli space

**Assistant:** Fix (a,b) vs union over ab=4m. Reduced CI invariant, choose semi-invariant generators normalized by pure powers on disjoint line, after ordering:
\[
 F=\sum_{3i+4j\le a} A_{ij}x_1^{a-3i-4j}x_0^{2i+3j}x_2^ix_3^j,\quad
 G=\sum_{3i+4j\le b} B_{ij}x_2^{b-3i-4j}x_3^{2i+3j}x_1^ix_0^j.
\]
A00=B00=1. On x0=x3=1, f(x,y)=sum A_{ij}x^{a-3i-4j}y^i, g=sum B_{ij}y^{b-3i-4j}x^i. Leading monomials x^a,y^b under total degree are relatively prime; universal quotient free rank ab. Spectral q=xy. For full translated arrangements det(TI-mu_xy)=P(T)^4 because four slice points per component, P monic degree m, c1=-M1. D'Andrea–Jeronimo and D'Andrea–Sombra sparse resultant Poisson formula provide established trace/elimination machinery. **Qualification:** boundary residual components must not be silently treated as genuine translates. On an admissible dense open, coefficient functions extend polynomially to generator space in char 0 by recursively extracting the monic fourth root; closure defined using that open.

Proposed nonemptiness criterion: a,b in numerical semigroup <3,4> and at least one divisible by 4. Necessary to have nonzero restrictions on x1=0,x2=0 and prevent line x1=x2=0. Generic sufficiency by avoiding common zeros on boundary orbit strata, Bertini on basepoint-free torus systems. Examples (3,4),(4,4),(4,6),(3,8),(4,7),(6,8) yes; (4,5),(6,6) no. This criterion is for invariant/reduced full arrangements and requires independent audit; not exclusion of arbitrary repeated actual CIs. Dense open parameter image closure contains all invariant CI cycles for admissible degree type.

Exact implicit spectral closure via J_{a,b}=ker(k[c1,...,cm]→k[A,B]) on admissible component, intersect cm≠0. Labeled root coordinates c_j=(-1)^j e_j(Q), then common scaling quotient and closure in Lbar_m (homogeneous ideal with weights j; use strict closure from torus). Prime before label cover. c1 in J; further relations may occur.

(3,4k): use r=x^4, r=-A10 q; after elimination
\[
 P(T)=T^{3k}+\sum_{3i+4j\le4k,\;i+j>0}
 B_{ij}(-A_{10})^{i+j}T^{3k-2i-3j}.
\]
All decrements 2,...,3k occur, not 1. Thus any depressed monic spectrum with nonzero constant term can be realized invariantly. Closure in Lbar_{3k}=D_{3k} (spectral sense). For m divisible by 3, union over degree types contains all balanced spectra via (3,4m/3). Proof details in follow-up note.

(4,6): eliminate r to P=T^6-(CT^3+DT^2)(AT+B)+E(AT+B)^2. Coefficients satisfy
\[
 c_5^4-4c_6c_5^2c_4+8c_6^2c_5c_3-16c_2c_6^3=0.
\]
With c6≠0, c1=0 and this relation describe exact invariant spectral closure, strictly smaller than balance hyperplane. (3,8) gives entire D6, (4,6) proper sublocus; diagonal outside D6. Detailed reconstruction and boundary check in follow-up note.

Consequences: Trop(R^{dist,sp}_{a,b})⊂B(U_{m-1,m}); equality for (3,4k); other degree types may impose additional tropical equations. Not shown arbitrary toric limits satisfy all universal identities of the two semi-invariant systems. Next proposed testing that assertion.

## Turn 12 — current continuation

**User:** let's continue and then put all of our chat history on the repo so that we have that available

**Assistant:** Reviewed current main, including AGENTS, universal first moment proof boundary, sign-invariant ACM theorem and exceptional quartic limits. Full fixed-degree closure inclusion is refuted by existing exceptional (4,4) doubled opposite pair, which is outside invariant realization closure. Toric limits have extra generators and embedded length two, though their Chow cycles and CI Hilbert series are unchanged. The depressed quartic spectral surjectivity is also already known; its exceptional spectral image is balanced. This distinction is essential.

New result in [research note](../../arguments/torus/spectral_closure_degree_tests.md): every invariant (4,b), b>4 spectrum P has R=P-T^b and S=R'-2c2 T^{b-3}-c3 T^{b-4} sharing a projective root after fixed-degree homogenization. Derive using linear L in quartic carrier and first-order evaluation at its root. If L constant c2=0, common root at infinity. A depressed polynomial T^b+c2 T^{b-2}+cb with c2 cb nonzero disproves generic membership. Thus fixed-degree spectral closure is proper inside D_b for b>4. This is a necessary closed condition, not an exact all-degree classification or a universal actual-CI assertion. Its significance is that spectral density may be too strong as well. Compare with known non-invariant actual sources; test before attempting general inclusion. UM1 remains open.

Record all turns and both positive and negative findings in draft PR, without promoting provisional claims or overwriting reviewed owners. This is a reconstruction of the math discussion, not an exact full-text export. Independent review and repository checks not yet performed.

## Literature and source map

- Fulton–MacPherson, *A compactification of configuration spaces*, Ann. of Math. 139 (1994), 183–225.
- Li Li, *Wonderful compactification of an arrangement of subvarieties*, Michigan Math. J. 58 (2009), 535–563.
- De Concini–Procesi, *Wonderful models of subspace arrangements*, Selecta Math. 1 (1995), 459–494.
- Kapranov, *Chow quotients of Grassmannians I* and *Veronese curves and Grothendieck–Knudsen moduli space M0,n*.
- Losev–Manin, [New moduli spaces of pointed curves and pencils of flat connections](https://arxiv.org/abs/math/0001003).
- Hassett, [Moduli spaces of weighted pointed stable curves](https://arxiv.org/abs/math/0205009).
- Feichtner–Sturmfels, [Matroid polytopes, nested sets and Bergman fans](https://arxiv.org/abs/math/0411260).
- Fink, [Tropical cycles and Chow polytopes](https://arxiv.org/abs/1001.4784).
- Rosenlicht, *Equivalence relations on algebraic curves*, Ann. of Math. 56 (1952), 169–191.
- Scheja–Storch, *Über Spurfunktionen bei vollständigen Durchschnitten*, J. Reine Angew. Math. 278/279 (1975).
- D'Andrea–Jeronimo, [Rational formulas for traces in zero-dimensional algebras](https://arxiv.org/abs/math/0503721).
- D'Andrea–Sombra, [A Poisson formula for the sparse resultant](https://doi.org/10.1112/plms/pdu069).
- [Canonical current proof boundary](../../arguments/torus/universal_first_moment_proof_boundary.md), [full vs spectral closure](../../arguments/torus/chow_realization_moment_separation.md), [quartic limits](../../arguments/torus/quartic_hilbert_chow_limits.md), [sign-invariant ACM](../../results/chow_acm_parity_vanishing.md).

Bibliography above records the references invoked in the discussion. The final continuation checked repository sources and searched trace/resultant literature; it is not a new independent audit of every earlier reference or derivation.
