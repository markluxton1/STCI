# From a fixed-carrier semigroup gap to joint projection resultants

**Status (2026-12-01): provisional conversation synthesis.** Companion to [resolved endomorphism](resolved_endomorphism.md). The research lead's question: why not mimic the successful fixed-carrier missing-coefficient argument for an arbitrary actual homogeneous pair? Preserve the distinction between a local coefficient calculation and a global section condition. The following uses characteristic zero, the entire translated-cycle hypothesis for the asserted Chow identities, and the notation of the companion note. No new unrestricted UM1 coverage is asserted.

## 1. Fixed carrier: why the missing coefficient is exposed

Assume the actual pair has the carrier \(G=z^3w-x^4\) as one equation (after homogeneous row operations if appropriate). Then \(v_i=1\), and Bézout forces the other equation \(F\) to have degree \(m\). The graded carrier ring and its normalization are
\[
 K[Y]=k[s^4,s^3t,t^4,Y],\qquad
 \overline K[Y]=k[s,t]^{(4)}[Y],
 \quad [z:x:y:w]=[s^4:s^3t:Y:t^4].
\]
Here \(Y\) has weighted degree four in the normalization parametrization (ordinary degree one in the displayed graded ring). The normalization is the weighted projective surface \(\mathbf P(1,1,4)\) in its fourth-Veronese presentation; no smoothness assumption at its vertex is needed.

On the normalization each curve has equation \(Y-q_i st^3\). Its generic multiplicity in the mate agrees with the original CI cycle length because the normalization is an isomorphism at its generic point. The actual mate has degree \(4m\) in the weighted parametrization. The prescribed factors exhaust that degree, so
\[
 F(s^4,s^3t,Y,t^4)=c\prod_i(Y-q_i st^3)^{n_i},\quad c\ne0.
\]
The coefficient of \(Y^{m-1}\) is \(-c M_1 st^3\). The monomial \(st^3\) is not in \(K_1=\langle s^4,s^3t,t^4\rangle_k\). Since the mate already lies downstairs, this forces \(M_1=0\).

This is a case of the existing [fixed-carrier arrangement theorem](../../arguments/torus/fixed_carrier_chow_arrangements.md) (the opposite orientation of its displayed carrier) and [fixed-surface descent](../../arguments/torus/fixed_surface_restriction_lifts.md). It is not a new fixed-carrier theorem. Near the cusp \(t=1\), the semigroup is \(\langle3,4\rangle\) with gaps \(1,2,5\). In particular the first-order gap is the same type of additive condition as the pinching of \(2\infty\) on the spectral line, though the full cusp here has additional gaps. The distinction between the fixed-carrier cusp and the spectral modulus must be retained.

**Local-to-global mechanism:** the first spectral coefficient exists upstairs, but a single actual homogeneous mate has to descend with precisely the specified degree, with no additional factor. Local lci structure cannot replace this: the [quadric graph control](../../arguments/torus/transverse_chow_quadric_graph_gluing.md) has an entire arrangement of four distinct quartics on \(Q_1\), divisor type \((4,12)\), degree 16 and genus 33 as for a \((4,4)\) CI, and \(M_1=4\), yet no global homogeneous pair of that type. The user specifically rejected expecting CI to imply an extra local condition; the source of cancellation must be the compatibility of globally prescribed equations.

## 2. Try the same semigroup for the two-equation joining-line resultant

Let \(N=ab=4m\). For the line joining \([s:t:0:0]\) and \([0:0:As:Bt]\), restrict the actual equations to
\[
 \widehat F=F(sR,tR,AsS,BtS),\quad
 \widehat G=G(sR,tR,AsS,BtS).
\]
The binary resultant is bihomogeneous of degrees \((2N,N)\) in \(([s:t],[A:B])\). The established joining-line Chow identity gives, on the entire translated-cycle incidence,
\[
 \operatorname{Res}_{R,S}(\widehat F,\widehat G)
 =c(st)^N A^{3m}H(A,B).
\]
Use the monic chart for \(H\) here; the factor \(c\) absorbs the fixed nonzero scalar. This follows from the componentwise degree-one ruling graph and fixed endpoint incidence factors, not from an independent restriction on the actual source.

To put the same construction into the carrier ring, set \(X=s^3t\) and use the line
\[
 [s^4 R:X R:Y S:t^4 S].
\]
Then
\[
 \mathscr R=\operatorname{Res}_{R,S}(F(s^4R,XR,YS,t^4S),G(s^4R,XR,YS,t^4S))
 =c X^N Y^{3m}\prod_i(Y-q_i st^3)^{n_i}\in K[Y].
\]
Indeed the joining-line formula in coordinates \([a_0:a_1],[c_0:c_1]\) is \(a_1^{3m}c_0^{3m}\prod(a_1c_0-q_i a_0c_1)^{n_i}\). The unwanted factors record endpoint incidence of the chosen line family, not residual components of the actual CI.

The first coefficient in \(Y\) is now
\[
 [Y^{N-1}]\mathscr R=-cM_1X^{N-1}s^4t^4\in K.
\]
Multiplication by the boundary factor \(X^N\) fills the semigroup gap, because \(X st^3=s^4t^4\). The same coefficient is in \(X^N\overline K\) automatically, but it is in \(X^N K\) **if and only if** \(M_1=0\). Dividing in the normalization is not descent: for example \(s^4t^4/X=st^3\in\overline K\setminus K\). The target is actual divisibility downstairs, not its saturation in the normalization.

The fixed-carrier example avoided the problem because degree exhaustion gave the spectral product directly as an actual global equation; there was nothing to divide out. Trying to remove the complete boundary factor downstairs would force additional gap coefficients, which are not universal (see [quartic spectral realization](../../arguments/torus/marked_chow_endpoint_incidence.md)). First-order removal is the relevant target, but no source-level Koszul cancellation implying it is established. This motivated trying a projection with no extraneous endpoint factor at all.

## 3. Fixed-center projection: no extraneous resultant factor, but trace descent fails branchwise

Project from \(e_y=[0:0:1:0]\), which is disjoint from the entire support, to \(\mathbf P^2_{[z:x:w]}\). Each translated curve maps birationally onto \(D_{v_i}:z^3w-v_i x^4=0\). The proper CI resultant in \(y\) is
\[
 \operatorname{Res}_y(F,G)=c\prod_i(z^3w-v_i x^4)^{n_i}.
\]
Here the resultant is the homogeneous binary resultant in the eliminated coordinate and a line parameter, equivalently the ordinary univariate resultant when a generator is monic in \(y\) with degrees fixed by its value at the center. There is no boundary correction: the projected cycle already has degree \(ab\).

Near \(p_\infty\) on \(w=1\), a reduced branch has local normalization coordinate \(r=z/x\) and
\[
 z=r^4/v_i,\quad x=r^3/v_i,\quad y=q_i r.
\]
Its cusp ring is \(k[[r^3,r^4]]\). On a group with common \(v_i=v\), the *generic transverse algebra over the reduced branch* has weighted trace of \(y\) equal to \(r\sum_{v_i=v}n_i q_i\), when viewed through the rational longitudinal parameter \(r\). Caution: a thick projection may have nilpotent transverse \(v\)-directions; this generic trace uses the reduced branch parameter and actual generic lengths, not a presumed action of the reduced branch ring on the whole scheme. If a trace with these multiplicities descended to the cusp ring it would force the group sum to vanish. Finite locally free trace would guarantee ordinary trace descent under an appropriate finite-flat algebra map, but there is no such general map or flatness assertion.

There is an actual reduced CI disproving branchwise descent:
\[
 F=x^4-z^3w+z^2xy,\quad G=y^4-zw^3.
\]
On the torus \(1-v+u=0,\ u^4=v^3\). With \(q=u/v\) these give \(q^4+q-1=0,\ v=q^{-4}=1/(1-q)\). The polynomial has four distinct nonzero roots in characteristic zero (common root with \(4q^3+1\) would have to be \(4/3\), impossible); \(v\) is injective on them. The restrictions to \(V(z,w)\) are \(x^4,y^4\), so the pair is proper and disjoint from the projection center. Four distinct quartics exhaust degree 16; purity and generic multiplicity one give a reduced CI. The group sums are the individual nonzero roots \(q_i\), whereas their aggregate is zero. Therefore branchwise descent is false even in the actual reduced CI locus.

This resolves the specific proposed analogy: projection to a cusp is not the same as a global mate on a fixed cusp carrier. The separate trace is not a regular section on each cusp, and separating branches before tracing is too strong.

## 4. Retain both equations through a module and perturb the projection

Set \(B=k[z,x,w]\) (the letter \(B\) here denotes the coefficient ring, not the spectral homogeneous coordinate). Since \(e_y\notin Y\), at least one generator has nonzero value there. Exchange generators and rescale so \(F\) is monic of degree \(a\) in \(y\). Then \(\mathcal P=B[y]/F\) is finite free with the graded power basis, and the actual algebra \(E=B[y]/(F,G)\) has presentation
\[
 0\longrightarrow\mathcal P(-b)\xrightarrow{\mu_G}\mathcal P
 \longrightarrow E\longrightarrow0 .
\]
Injectivity uses regular-sequence properness. Multiplication by \(y\) commutes with \(\mu_G\); \(\det\mu_G=\operatorname{Res}_y(F,G)\) is the zeroth Fitting determinant, with the grading supplying its degree. This is the classical norm and resultant construction (compare [prescribed Sylvester bundles](../../arguments/equations/chow_bundle_maps.md) and Eisenbud–Schreyer, [Resultants and Chow forms via exterior syzygies](https://arxiv.org/abs/math/0111040)); a free presentation over \(B\) is not a free module over the projected curve.

Move the projection by retaining \(W=w+\epsilon y\) and eliminating \(y\). Over the formal neighborhood of \(\epsilon=0\) the center remains disjoint and the same generator has invertible leading coefficient. The component's image equation is
\[
 z^3W-v_i x^4-\epsilon u_i zx^3.
\]
After \(W=0\), normalize the resultant by its coefficient of \(x^N\) (a unit) to obtain
\[
 \mathscr R_y(\epsilon;z,x,0)=x^{3m}\prod_i(x+\epsilon q_i z)^{n_i}
 =x^N+\epsilon M_1zx^{N-1}+O(\epsilon^2).
\]
One can recover this first variation without choosing a basis in a singular branch module. However \(zx^{N-1}\) is allowed in the original plane coefficient ring. Divisibility by the missing cusp generator is no longer the issue; the factor \(x^{3m}\) now comes from specializing \(W=0\), not from a projection residual component.

The existing twisted-cubic-plus-line control \(F=x^2-zy,\ G=y^2-wx\) yields, after \(w=-\epsilon y\),
\[
 \operatorname{Res}_y(F,G)=x^4+\epsilon zx^3
\]
(up to normalization; eliminate using \(zy=x^2\), or the binary resultant). Thus the global two-equation presentation alone does not enforce stationarity. This is not a counterexample to UM1, since its cycle is not entirely translated quartics. See the [quadric graph control](../../arguments/torus/transverse_chow_quadric_graph_gluing.md) and [Hilbert symplectic account](../../arguments/torus/chow_hilbert_symplectic_form.md).

## 5. Compare the opposite projection: return to the established first-jet residue

From \(e_x\), retain \(Z=z+\epsilon x\). On each component,
\[
 w^3Z-\frac{v_i^3}{u_i^4}y^4
       -\epsilon\frac{v_i^2}{u_i^3}wy^3=0 .
\]
The normalized resultant at \(Z=0\) is
\[
 \mathscr R_x(\epsilon;0,y,w)=y^{3m}\prod_i(y+\epsilon q_i w)^{n_i}
 =y^N+\epsilon M_1wy^{N-1}+O(\epsilon^2).
\]
The two projections recover the same spectral form, but their equality is a cycle identity and does not force their common first coefficient to vanish.

Their centers lie on \(L=V(z,w)\). Compare the lines
\[
 (z,w)=(\alpha x,\delta y),\qquad
 (z,w)=(\alpha y,\delta x).
\]
In the common normalized Chow frame, the two restrictions are \(H(1,\alpha\delta)\) and \(H(1,\alpha\delta)^3\), respectively. Hence their mixed coefficients differ by \(2M_1\). More generally the graph \(z=Ax+By,\ w=Cx+Dy\) has quadratic Chow term \(-M_1(AD+3BC)\), with determinant component \(M_1(AD-BC)\); this component vanishes on rank-one tangent pencils even when \(M_1\ne0\).

For the **same actual homogeneous pair** write
\[
 F=f+zp+wq_F+zw h_F+\cdots,\qquad
 G=g+zr+ws_G+zw h_G+\cdots,
 \qquad f,g\in k[x,y].
\]
Here \(q_F,s_G\) are polynomial coefficient forms, not spectral marks. The mixed second layers under the two line substitutions agree, so cancel when taking the difference of normalized Sylvester determinant variations. The remaining alternating first-layer pairing is the established identity
\[
 \boxed{2M_1=\operatorname{Res}_{f,g}(p s_G-q_F r)}
\]
where the right side is the binary complete-intersection Grothendieck residue in the orientation of the existing theorem, **not** a resultant of three forms. The center restrictions \(f,g\) are coprime since \(L\cap Y=\varnothing\). See [complementary projection resultants](../trace-residue-projection-geometry/projection_resultants.md) and [spectral–Jacobian first-jet bridge](../../arguments/torus/spectral_jacobian_first_jet_bridge.md). The previously reviewed first-jet proof, including generic length weights, owns this identity.

## 6. Reassessment and links to the existing literature

The fixed-carrier argument genuinely uses a missing monomial in a global section. In the unrestricted case the attempt either introduces a factor that conceals the gap, demands false branchwise descent, or produces an allowed pairing of coefficients. The final projection comparison reconstructs the already known source residue, rather than a new independent constraint.

The related [spectral boundary modulus](../../arguments/torus/spectral_boundary_modulus.md) identifies \(M_1\) with the class of the weighted divisor minus \(m[0]\) in \(J(\mathbf P^1,2\infty)\simeq\mathbf G_a\). It already constructs an ordinary product of norms from every actual pair; the aggregate first boundary jet of that norm is the same residue, not an automatically trivial modulus class. The [opposite endpoint moment compatibility](../../arguments/torus/opposite_endpoint_moment_compatibility.md) factors the missing-coefficient determinant on the actual transverse algebra as \(D_1=M_1D_0\), where \(D_0\) is the cyclicity determinant, and records a fixed-cycle family where that cyclicity jumps. Thus neither a bare rank drop nor a presumed flat projection onto a spectral divisor gives the required multiplicity control. Classical norm, Chow-complex, generalized-Jacobian and cusp descent references and their hypotheses are given in those proof owners. This archival synthesis uses their existing literature review, not a fresh independent review of all primary sources.

**Stopping decision:** do not continue comparing projections or computing semigroup layers merely to recover the same scalar. A consequential continuation needs an independently derived restriction on the *global actual homogeneous equation incidence with entire translated support* that annihilates the alternating residue pairing, or an independently derived depressed spectral divisor with the correct weighted multiplicities. The existing [UM1 proof boundary](../../arguments/torus/universal_first_moment_proof_boundary.md) remains authoritative. The semigroup analogy explains the fixed-carrier mechanism and the exact reason its straightforward generalization fails; it does not establish that every possible semigroup or modulus approach is impossible.

**Review scope:** elementary substitutions, weights, the branchwise counterexample and the displayed residual control have been checked in preparing these notes. Earlier chat assertions of automatic extension across the unmodified boundary or automatic flatness on a cusp are explicitly not retained. No independent six-perspective review, repository test suite, or universal proof is claimed; this is a draft preservation of the conversation.
