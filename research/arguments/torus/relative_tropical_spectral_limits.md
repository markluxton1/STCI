# Relative tropical arrangement fibers and spectral toric limits

The [resolved spectral endomorphism](resolved_spectral_endomorphism.md) retains the first normal terms and their determinant under the opposite block action. It also gives a particular local ideal whose unmodified special fiber retains mixed spectral coefficients.

**Scoped independent correctness review (2026-11-30):** reconstructed the spectral differential, relative unit counts, toric common refinement and contraction, augmented determinant, constant-character degeneration, and residue pullback on the punctured source family and its resolved center line. Characteristic zero unless explicitly qualified. The object is the Chow cycle of the fixed quartic's translates, not the embedded CI. The question is whether a relative tropicalization of an appropriate toric limit detects the distinguished first Chow moment, and whether this helps explain its vanishing for actual homogeneous pairs (UM1).

## 1. Spectral configurations, special endpoints, and balancing

Use the paired Chow coefficient polynomial and its binary projection
\[
 P_\sigma(X,Y,Z)=\prod_{i=1}^m(w_iX+u_iY+v_iZ),\quad
 H_\sigma(A,B)=\frac{P_\sigma(0,-B,A)}{\prod_i v_i}
 =\prod_i(A-q_iB),\qquad q_i=u_i/v_i .
\]
Here the \(m\) ordered occurrences include repetitions, and \([w_i:u_i:v_i]\) are homogeneous paired coefficient coordinates; their original interior normalization is \(w_i=1\). The first moment is \(M_1=-[A^{m-1}B]H_\sigma=\sum_i q_i\). Alternatively group occurrences with integral multiplicities \(n_i\). The full Chow form is still the product of the actual component Chow forms; the binary projection can lose paired information.

The spectral configuration compactification modulo simultaneous spectral scaling is the Losev–Manin space \(\overline{\mathrm{LM}}_m=\overline M_{0,(1,1,\epsilon^m)}\), \(0<\epsilon\le 1/m\). It retains ordered heavy endpoints \(0,\infty\), allows light coincidences, and is the permutohedral toric variety. Its dense torus is \((\mathbf G_m)^m/\mathbf G_m\). This is a **spectral** quotient, not the full paired Chow configuration, nor the longitudinal Losev–Manin fiber in [marked boundary](marked_chow_configuration_boundary.md). Before quotienting, the original spectral scale is fixed by the coordinate pencil in projective space. \(M_1\) has weight one under common scaling; its zero locus descends, but its numerical value requires a scale.

Kapranov's tropical hypersurface theorem identifies the tropicalization of the zero-moment locus in this torus, over a trivially valued ground field, with the projectivized Bergman fan of \(U_{m-1,m}\) (for \(m\ge2\)): the minimum among the \(m\) valuations is attained at least twice. For grouped multiplicities, use the valuations of \(n_iq_i\) instead. In the permutohedral compactification, the closure is the strict transform of the projective hyperplane \(\sum_i Q_i=0\) under the usual toric blowdown. On the boundary stratum with ordered valuation blocks \(I_1,\dots,I_k\), smallest valuation first, the strict transform imposes \(\sum_{i\in I_1}a_i=0\) on leading coefficients, with the remaining block tori unrestricted: on that stratum the initial equation contains exactly the terms of minimal valuation. One must not impose a separate trace-zero equation on each block. The small diagonal is in the dense torus, and its valuations alone do not distinguish it from generic centered configurations.

There is a complementary field-valued residue flow. In homogeneous probe coordinates \([A:B]\),
\[
 \omega_\sigma=\sum_i\frac{u_i(B\,dA-A\,dB)}{B(v_i A-u_i B)} .
\]
Its residue at a moving spectral mark is the sum of its occurrences' \(q_i\), its residue at zero is zero, and at infinity it is \(-M_1\). It has at most simple poles, so \(M_1=0\) exactly when it is regular at infinity. On a tree, give each oriented cut edge the sum of the residues on one side, with opposite sign at the other end. The vertex conservation equations are automatic; setting the infinity flow to zero is the additional constraint. This is algebraic residue conservation, not the usual integral tropical balancing of a cycle. For a degenerating family, componentwise leading residues can have different scales; do not identify this formal cut flow with the reduction of a differential without checking those scales. The relevant enriched reduction theory is Temkin–Tyomkin (residue characteristic zero). At total collision \(q_i=q\ne0\), the merged mark has residue \(mq\), which vanishes iff the characteristic divides \(m\). This recovers the additive boundary modulus already in [spectral boundary modulus](spectral_boundary_modulus.md); it is not a second independent source identity.

## 2. Relative intrinsic tori from forgetful fibers

The universal Losev–Manin curve is the forgetful map \(\overline{\mathrm{LM}}_{m+1}\to\overline{\mathrm{LM}}_m\) deleting an additional light probe. Over the dense base it has fiber the marked spectral \(\mathbf P^1\). Remove the heavy sections and the \(m\) loci where the probe equals a moving mark, but allow the original marks to collide. Over a fixed base point the fiber is the punctured spectral line. The base torus is dimension \(m-1\); after choosing a common scaling gauge, the total open coordinate ring is a localization of a Laurent polynomial ring in \(m\) variables, inverting the \(m\) distinct prime polynomials for probe-mark incidence. Its units modulo constants give an intrinsic torus of dimension \(2m\). The map to the base intrinsic torus is split surjective, with kernel dimension \(m+1\). Equivalently use the projective probe sections \(A,B,v_iA-u_iB\) and normalize them by nonzero base coefficients as appropriate. Their graph in the torus gives the relative embedding. The fixed fiber is a linear \(\mathbf P^1\) intersected with the projective dense torus.

The full paired analogue uses the ordered base \(T^m\), the dense torus of the product of single-factor normalized Chow surfaces, and one additional probe factor. On that probe torus, remove the zero divisors of the same paired linear factors. The open total space is
\[
 \mathcal U=\{(a_1,\ldots,a_m;[X:Y:Z])\in T^m\times T:
    \ell_i=w_iX+u_iY+v_iZ\ne0\ \forall i\}.
\]
The two copies of the torus are identified using the chosen homogeneous coefficient coordinates and the dual probe coordinates; this is a choice of duality, not an intrinsic self-duality of the Chow quotient. For the fixed base use \(w_i=1\), \(X=1\) to check units: the \(m\) polynomials \(1+u_iY+v_iZ\) are distinct nonassociate irreducibles in the total Laurent polynomial ring, since the labels are independent. Localizing gives a free unit lattice modulo constants of rank \(2m+2+m\). The base rank is \(2m\), so the relative kernel has rank \(m+2\), identified with \(\mathbf Z^{m+3}/\mathbf Z\mathbf1\) by the homogeneous graph embedding
\[
 [X:Y:Z]\longmapsto[X:Y:Z:\ell_1:\cdots:\ell_m].
\]
A common diagonal transverse rescaling can also be quotiented after choosing a gauge and giving the dual probe the inverse action; this preserves the relative description. The unordered construction is a correspondence, not a canonical deletion on a symmetric power. For distinct full factors the fixed fiber intrinsic torus is the relative kernel up to a translation/trivialization. Repeated factors lower the intrinsic rank of the individual fiber, but keep the labeled relative ambient torus to compare all configurations.

In either dimension, the tropicalization of the fixed fiber is in an affine translate of the relative cocharacter kernel. A linear projective embedding gives a rank-two (respectively rank-three) valuated matroid by its minors. For trivial valuation this is the ordinary matroid's Bergman fan, with unit maximal weights. At collisions parallel sections merge rays; at nontrivial valuation the minors determine the metric tropical linear space. The tropical fiber of the map between tropicalizations need not equal the tropicalization of a fixed algebraic fiber: it can include fibers of other algebraic points of the same valuation.

This is a visible-contour analogy, not an identification with the original family of quartics in projective three-space or a theorem about its embedded CI structures. The full probe recovers the dual hyperplane arrangement, from which the paired Chow factors can be read. A spectral probe recovers only the binary divisor.

## 3. Extend the sections and contract at the spectral boundary

Use the authoritative [four-ray fan](chow_quotient_fan_and_blowup_comparison.md#2-explicit-complete-fan-of-the-chow-quotient) of \(S=(\mathbf P^3//_{\rm Ch}H)^\nu\), in the lattice dual to the two paired coefficient ratios. Its rays are \((1,0),(2,3),(0,1),(-3,-4)\) in cyclic order. The auxiliary plane has rays \((1,0),(0,1),(-1,-1)\). Insert \(\rho_*=(-1,-1)=((0,1)+(-3,-4))/3\) into the fourth cone. This gives the common refinement \(S'\to S,\ S'\to\mathbf P^2\). No smoothness assertion is needed. The new divisor \(E_*\) maps isomorphically to the coordinate line \(X=0\) of the probe plane: the two star fans agree in the same quotient lattice. Its torus character is the ratio of the two surviving coordinates; its two endpoints are the toric fixed points. In coefficient coordinates the same divisor is \(w=0\), with ratio \(q=u/v\). On the probe the root of \(q_iY+Z\) has spectral coordinate \(-Z/Y=q_i\), not \(Y/Z=q_i\).

The linear forms extend on \(S'\) as sections of the pullback of \(\mathcal O_{\mathbf P^2}(1)\). In Cox coordinates \(z_0,\dots,z_3\) of the original four-ray fan they are combinations of \(z_1^4,z_0^2z_1z_2,z_0^3z_3\), of class \(4[E_1]\), since their ratios are the paired characters. On \(S\) this yields a divisorial sheaf; do not presume it invertible or basepoint free. Passing to \(S'\) and using the projective plane map is the direct line-bundle construction. The form on the product of coefficient and probe spaces is bilinear, a section of the exterior product of the two pulled-back hyperplane bundles.

Normalize on the base chart \(v_i\ne0\):
\[
 \widehat\ell_i=(w_i/v_i)X+q_iY+Z,\quad
 \Sigma=\sum_i\widehat\ell_i.
\]
Include \(X,Y,Z\) as labeled sections. The rank-three representation by these forms restricts to \(X=0\), i.e. takes their images modulo the vector \(X\); it is the represented matroid contraction by \(X\). On extended tropical projective space the closure of the rank-three tropical linear space meets the infinite-\(X\) stratum in the tropical linear space of the contraction (Fink–Olarte §2.2; use finite remaining coordinates for the open spectral complement). This is an extended tropical stratum, not an intersection with a finite affine hyperplane. The usual rank-two balancing for the spectral line is \(\sum e_i+e_Y+e_Z=0\), grouping labels of coincident marks.

Augment the linear representation with \(\Sigma\). On the spectral divisor,
\[
 \Sigma|_{E_*}=M_1Y+mZ,\qquad
 M_1=0\ \Longleftrightarrow\
 \Sigma|_{E_*}\text{ and }Z\text{ are parallel nonzero sections}
\]
provided \(m\ne0\) in the field. In characteristic dividing \(m\), vanishing instead makes \(\Sigma|_{E_*}\) zero (a loop). In the augmented contracted tropical line the ray for \(Z\) merges with that for \(\Sigma\) exactly in the nonloop parallel case; extra coincident labels are allowed. For valued fields the exact stronger numerical statement is
\[
 \operatorname{val} M_1=
 p_{X,Z,\Sigma}-p_{X,Y,Z}
\]
where \(p\) denotes valuation of the labeled determinant in the augmented rank-three representation (with the sections normalized as above, \(\det(X,Z,\Sigma)=-M_1\)); the valuation of zero is \(+\infty\). This follows from the usual valuated-matroid description, not a new general theorem. The value of \(M_1\) in the field is not determined by its valuation.

Without augmentation, trace zero implies containment of the tropical spectral line in the tropical hyperplane \(\sum Z_i-mZ_0=0\) in the previous sign convention \(\ell_i=A-q_iB,\ Z_0=A\), but the converse fails. The unaugmented tropical line over a trivially valued field is the same standard fan for all distinct nonzero marks. Even the full unaugmented rank-three arrangement can fail to distinguish zero and nonzero moment: take \(m=2\), with normalized forms \(X+Y+Z,2X-Y+Z\) versus \(X+Y+Z,3X+2Y+Z\). Every three of the five forms including \(X,Y,Z\) are independent in each case, but the moments are \(0\) and \(3\). These are configurations, not asserted CI realizations. Thus augmentation is essential for a general exact detection statement.

## 4. The toric limit that preserves the moment

The ray \(\rho_*\) is in the relative interior of \(\langle(0,1),(-3,-4)\rangle\), corresponding to the lower hull \(0,3,4\). The one-parameter action is
\[
 [w_i:u_i:v_i]\mapsto[tw_i:u_i:v_i].
\]
Equivalently, in the original orbit parameters it comes from the projective diagonal transformation \(\operatorname{diag}(t,t,1,1)\). For every nonzero \(t\) it takes an actual homogeneous CI to an actual homogeneous CI of the same degrees and preserves the entire binary polynomial exactly: \(q_i(t)=q_i\). The common scaling of both paired ratios is deliberately chosen in the kernel of the spectral character, not the subgroup scaling the spectral parameter.

On the **original** Chow surface all components have the same fixed limit \(3[L_{02}]+[L_{23}]\). Thus the ordinary Chow cycle limit is \(m(3[L_{02}]+[L_{23}])\), irrespective of the moment, even for repetitions. Its tropicalization (or the zero cycle on the original quotient) cannot recover the moment in general. This does not assert equality of their embedded Hilbert limits or of their actual equation degenerations. On \(S'\), by contrast, the limit is \([0:u_i:v_i]\) on \(E_*\), and the limiting spectral divisor retains every \(q_i\) with multiplicity. Both the chosen boundary ray and the binary specialization are forced by retaining the spectral ratio: the two opposite rays in the kernel of that character are \(\pm(1,1)\); the negative ray is distinguished by the plane projection \([w:u:v]\mapsto[u:v]\).

In the probe construction the same family has regular normalized sections
\[
 \widehat\ell_i(t)=t(w_i/v_i)X+q_iY+Z.
\]
Consequently the relative rank-three graph has a limit of constant rank (it contains the coordinate basis) with \(\widehat\ell_i(0)=q_iY+Z\). Its spectral contraction is unchanged. The augmented determinant remains \(-M_1\) even at \(t=0\). The tropicalization of this **resolved, augmented** limit therefore detects \(M_1=0\) exactly, or gives its valuation over a valued field, with the normalization stated in §3. Over a trivially valued field it does not determine nonzero numerical values. No claim is made that this linear graph degeneration is the full-ideal initial degeneration of the original CI.

For more general paths the order and leading coefficient of the sum must be distinguished: if different valuation blocks occur, the minimum may cancel and expose higher-order coefficients. A special fiber's leading moment can vanish without the generic moment vanishing. The above constant-character degeneration avoids this problem exactly, not merely to leading order.

## 5. Source comparison and its remaining scope

The original [source-level identity](spectral_jacobian_first_jet_bridge.md) is \(2M_1=\operatorname{Res}_{f_0,g_0}(ps-qr)\) for an actual proper homogeneous pair with entire translated support; [proof boundary](universal_first_moment_proof_boundary.md) records the proved scope and open first-jet isotropy question. The relative construction preserves the target. A comparison with a full flat CI degeneration would additionally need a canonical spectral divisor and an actual source constraint forcing the augmented sections to be parallel. Naive initial forms of the two generators need not generate that full flat ideal. The pullback calculation and two-sided controls below show precisely what the chosen isotrivial degeneration already supplies and what remains to be explained.

### The first-jet residue under this one-parameter action

There is an exact source comparison using the already established first-jet pairing, before trying to compute any initial ideal. In the notation of the source theorem write \(x=x_1,y=x_2\), \(h=ps-qr\) for the numerator. For \(t\ne0\) take transformed equations
\[
 F_t=c_F(t)F(x_0/t,x_1/t,x_2,x_3),\qquad
 G_t=c_G(t)G(x_0/t,x_1/t,x_2,x_3).
\]
Here the nonzero scalar powers can be chosen independently to clear negative powers. Let \(\phi_t(x,y)=(x/t,y)\). Their binary restrictions are \(c_F\phi_t^*f_0,c_G\phi_t^*g_0\); the first jets in the \(x_0\)-direction have an extra factor \(t^{-1}\), whereas those in the \(x_3\)-direction do not. Therefore
\[
 h_t=c_Fc_Gt^{-1}\phi_t^*h,\qquad
 \frac{h_t\,dx\wedge dy}{f_{0,t}g_{0,t}}=
 \phi_t^*\left(\frac{h\,dx\wedge dy}{f_0g_0}\right).
\]
The ordinary Grothendieck residue change-of-variables formula gives exactly
\[
 \operatorname{Res}_{f_{0,t},g_{0,t}}(h_t)
 =\operatorname{Res}_{f_0,g_0}(h)=2M_1.
\]
Residue equivariance holds for every proper pair avoiding the center line. Its identification with \(2M_1\) requires that the entire cycle be translated quartics, with arbitrary multiplicities; invariance or reducedness is not required. The calculation holds on the punctured family without a flatness assumption at \(t=0\).

On the projective disjoint line the same comparison is the pullback of the two-open Koszul/Serre residue cocycle \(h(x,y)(x\,dy-y\,dx)/(f_0g_0)\). The graph of the inverse scaling on \(\mathbf P^1_L\times\mathbf A^1\) is the blowup of \((x/y,t)=(0,0)\); the special exceptional line carries the original coordinate \([x/t:y]\), and the strict transform of the old special fiber maps to the opposite fixed point. On the exceptional line the pulled-back *cocycle* is the original one, not a new vanishing condition. This is a standard graph/deformation-to-normal-cone computation; no ordinary global differential with that expression is asserted. One may read it on the pulled-back cover determined by \(f_0,g_0\), which covers the inverse-scaled line because the restrictions are coprime. Thus merely resolving the isotrivial scaling on the source line recovers the original residue, with no reason for it to vanish. This is not a proof that a full ambient log model cannot impose further restrictions.

The resolved source cocycle and its full-ideal compatibility are resources for a future comparison. A non-isotrivial degeneration inside the actual realization locus would instead require proof of existence and survival of the normalized spectral coefficient before a limit in a covered stratum could explain its vanishing. A common diagonal automorphism provides neither fact. Neither comparison is selected here as an additional active task.

The [two-sided toric boundary jet control](spectral_toric_boundary_jet_control.md) supplies proper containing pairs with the same full block-action limits and arbitrarily many matching boundary jets in both directions as a known reduced translated CI, yet arbitrary first-jet pairing. Its two-slot strengthening also matches all five linear/quadratic trace values and the leading spectral–Jacobian class. These pairs have residual support. Thus neither those tests nor those boundary jets together recover the pairing uniformly in degree. A source-compatible boundary argument would have to use a further full-support or cross-lift relation.

### Moving a finite slice to a physical endpoint with its slopes marked

At \(p_0\) set \(s=w/z\), \(U=xy/z^2\), and let \(E\) be the completed
actual endpoint algebra. The finite projection \([z:w]\) makes \(E\)
free of rank \(ab=4m\) over \(k[[s]]\). On the punctured base let
\(Q=U/s\). The [spectral polynomial identity](spectral_translation_projection_graph.md#4-the-fixed-algebra-marks-the-same-origin)
gives a monic annihilator of degree \(m\) for \(Q\), and its characteristic
polynomial is \(\prod_i(T-q_i)^{4n_i}\). Thus adjoining the ratio gives a
finite, torsion-free algebra \(E^+=E[Q]\subset E[1/s]\). It is free over
the same DVR and has the same generic algebra. Its special fiber carries
\(Q\) with the same characteristic polynomial. This is a finite slice
specialized to the endpoint on the graph of the ratio. It keeps the
weighted slope divisor; it may separate blocks that meet at a single
point before the graph construction. The same construction works at
\(p_\infty\) with \(s=z/w\), \(U=xy/w^2\).

One can compute the entire new special algebra by exact division in the
old endpoint algebra. If \(e\) is at least the degree of a monic
annihilator minus one, put
\[
 J=s^eE^+=\sum_{j=0}^e s^{e-j}U^j E\subset E.
\]
The algebra is \(J/sJ\) with unit \(s^e\), product \((u,v)\mapsto uv/s^e\)
and marked multiplication by \(Q\) given by \(u\mapsto Uu/s\). The divisions
exist in \(E\) for the indicated inputs and are unique since \(E\) is free
over the DVR. The marked truncation \(E/(s^{2e+2})\) suffices for this
calculation. In fact \(s^{e+1}E\subset sJ\), so determine the results
of division modulo \(s^{e+1}\) before quotienting by \(sJ\). Errors of
order \(2e+2\) stay past that threshold after dividing by \(s^e\) or \(s\).
This is a sufficient depth, including \(e=0\), with no minimality claim.

An action on that marked truncation which sends \((s,U)\) to
\((a s,b U)\) for nonzero scalars induces the action on \(J/sJ\) by
\(u\mapsto a^{-e}\sigma(u)\). It therefore scales \(Q\) by \(b/a\) on
the specialized graph. The entire weighted spectrum must be invariant
under that scaling. For the first moment alone the
[trace test modulo \(s^2\)](nilpotent_endpoint_reflections.md#the-longitudinal-thickening-gives-a-different-test)
is enough. The comparison explains the danger of requiring that the
short marked action lift to all these layers. A sign action on \(Q\) in
the specialized graph would make all odd moments vanish. The actual
cubic–quartic source with polynomial \(q^3-q-1\) has a nonzero third
moment despite its [first-order moving-quadric reflections](nilpotent_endpoint_reflections.md#an-actual-pair-with-both-local-framed-reflections).
The two reflection tests use distinct families.
The intrinsic torus itself gives both \(s\) and \(U\) weight four on this
chart, so its action on \(Q\) is trivial. To obtain a nontrivial
spectral scaling by this method one needs an additional marked endpoint
action.

For a full flat intrinsic torus limit, write \(u\) for its base parameter
and use \(s\) for the longitudinal parameter as before. On the finite
projection chart let \(\mathscr E\) be the total algebra and set
\(\mathscr E^+=\mathscr E[Q]\subset\mathscr E[1/s]\). The spectral
annihilator holds on the whole punctured longitudinal chart because
it holds for \(u\ne0\) and the full family is \(u\)-flat. Adjoining \(Q\)
is thus finite. If \(E_0=\mathscr E/u\mathscr E\), the comparison map
\[
 \mathscr E^+/u\mathscr E^+\longrightarrow E_0[1/s]
\]
has image \((E_0/\ker(E_0\to E_0[1/s]))[Q]\). After inverting \(s\)
it is an isomorphism, since adjoining \(Q\) had no effect there and
localization commutes with reduction modulo \(u\). Its kernel is
therefore exactly the \(s\)-power torsion. In this sense adjoining the
slope and taking the full intrinsic limit commute after removal of the
endpoint torsion. The full comparison keeps a possible torsion module
at the physical endpoint. It gives a specific module to retain in the
limit as well as the slope data on the saturated part.
Independent review checked the exact divisions, the marked action on
the finite truncation and the kernel and image of the torus-limit map.

There is also an exact length comparison for this torsion. Write
\(C=\mathscr E^+\), \(D=C/\mathscr E\), and \(C_0=C/uC\). The total algebra
\(\mathscr E\) embeds after localizing in \(s\), since it is flat over \(u\)
and has no longitudinal torsion for generic \(u\). The inclusion
\(s^e C\subset\mathscr E\) makes \(D\) finite over \(k[[u]]\).
Let \(T_E,T_C\) be the longitudinal torsion of \(E_0,C_0\), respectively,
and \(D_0^{\rm pur}=(C_0/T_C)/(E_0/T_E)\). Tensoring the quotient sequence
with \(k[[u]]/(u)\), then comparing the torsion and pure quotients, gives
\[
 0\to D[u]\to T_E\to T_C\to D/uD\to D_0^{\rm pur}\to0.
\]
Indeed \(D/uD\) maps onto the pure quotient, and a representative in the
kernel can be changed by an element of \(E_0\) to lie in \(T_C\). Thus
\[
 \ell(T_C)-\ell(T_E)=\operatorname{rank}_{k[[u]]}(D)-\ell(D_0^{\rm pur}).
\]
The difference in endpoint torsion lengths is the difference between
the required ratio extension on the generic fiber and on the pure
limit. This is a length comparison. A comparison of the marked action
still requires the actual modules and operators.

### The tangent vector and the characteristic equation

At \(p_0\) in the chart \(z=1\), the marked first-order family consists of
the two rows \(F(1,x,y,s),G(1,x,y,s)\) modulo \(s^2\) and the marked
function \(U=xy\). The rows of order zero form the ideal \(I_0\) of the
finite endpoint cut. The classes of \(F_w,G_w\) at \(s=0\) define the
embedded tangent map \(I_0/I_0^2\to E/(s)\), in the convention of varying
equations. Both the embedded tangent vector and the marked element are
part of the family.
The variation of the matrix trace of multiplication by \(U\) on that
vector is \(4M_1\). In particular its first-order value uses no choice of
splitting of the special algebra. The other endpoint uses \(w=1\) and
the first variations in \(z\). Compare the [moving-quotient tangent map](transverse_neighborhood_motion_and_conormal.md#2-the-derivative-of-the-moving-quotient-is-the-same-motion).

Write \(H(T)=\prod_i(T-q_i)^{n_i}\) for the monic spectral polynomial.
Multiplication by \(U\) on \(E\) has characteristic polynomial
\[
 \prod_i(T-sq_i)^{4n_i}
   \equiv T^{ab}-4sM_1T^{ab-1}\pmod{s^2}.
\]
This equality follows over the fraction field from \(U=sQ\) and over
the DVR by freeness. Rescaling the eigenvalue by \(s\), or adjoining
\(Q\) before specialization as above, preserves the full polynomial
\(H(T)^4\). On the [separated degree-one longitudinal model](separated_longitudinal_cusp_cut.md#the-normalization-and-the-two-weighted-cuts),
the generic ranks are \(n_i\), and the characteristic polynomial of
\(Q\) on either finite endpoint cut is \(H(T)\). This follows from the
same free-algebra specialization on that longitudinal chart.

The characteristic equation belongs to the distinguished multiplication
operator. An action scaling \(s\) by \(a\) is semilinear over the
longitudinal base. If it scales \(U\) by \(b\) on the marked truncation
of sufficient depth, it conjugates the specialized slope operator to
\(cQ\), where \(c=b/a\). Thus \(H(T)=c^mH(T/c)\), since the weighted
multisets of roots agree. The characteristic polynomial of the action
itself on the closed fiber is separate data.
Already the first-order trace forces \((a-b)M_1=0\) under such a marked
action modulo \(s^2\).

## Literature and scope

- Losev–Manin, *New moduli spaces of pointed curves and pencils of flat connections*; [Nabijou, Toric configuration spaces: the bipermutahedron and beyond](https://doi.org/10.1007/s00209-024-03608-3), universal curve via the permutohedral forgetful map. [Ulirsch, Tropical geometry of moduli spaces of weighted stable curves](https://doi.org/10.1112/jlms/jdv032), weighted tropical skeleton and tautological maps. These supply the spectral compactification with special endpoints, not a CI realization theorem.
- [Kapranov, Chow quotients of Grassmannians I](https://arxiv.org/abs/alg-geom/9210002), visible contours; KSZ and Cox toric geometry for the quotient fan and homogeneous sections (the repository fan calculation is the explicit input).
- [Speyer, Tropical linear spaces](https://doi.org/10.1137/080716219), valuated-matroid description; [Fink–Olarte, Presentations of transversal valuated matroids](https://doi.org/10.1112/jlms.12505), §2.2, contraction and infinite coordinates. These apply to the actual linear graph embeddings, not arbitrary embedded CI initial ideals.
- Maclagan–Sturmfels, *Introduction to Tropical Geometry*, fundamental theorem and tropical hypersurfaces; [Payne, Analytification is the limit of all tropicalizations](https://arxiv.org/abs/0805.1916), extended tropicalization and the need for a sufficiently rich collection of embeddings to recover analytic information. Our finite augmentation detects one specified coefficient's valuation.
- [Temkin–Tyomkin, Reduction and lifting problem for differential forms on Berkovich curves](https://math.huji.ac.il/~temkin/papers/Reduction_Lifting.pdf) (author preprint), differential reduction with residue data in residue characteristic zero. No lifting theorem is applied to the actual CI here.

The configuration calculations allow arbitrary ordered interior factors, including repeated occurrences. The projective action and residue pullback also apply to actual source pairs; the residue is identified with \(2M_1\) precisely on the entire translated-cycle locus. The full flat embedded limit, source constraints beyond the stated trace and jet tests, and unrestricted residue vanishing remain open.
