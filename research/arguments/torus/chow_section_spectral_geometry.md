# Classical Chow restriction, spectral completion and collision geometry

**Scope.** Characteristic zero; cycles of translated smooth quartics with total multiplicity \(m\). This note organizes the established restriction, interpolation and moment formulas into the current moduli program. **Use homogeneous coordinates throughout the primary formulation:** \([w_i:u_i:v_i]\) for residual Chow factors, \([u_i:v_i]\) for spectral points and all six dual Plücker coordinates for lines. Normalized formulas below are retained as explicitly local or scalar comparisons with earlier results, not as alternative global coordinates. The interpretation of the FM fiber is scoped to distinct retained interior markings. See the [proof boundary](universal_first_moment_proof_boundary.md) for actual CI coverage.

## From the classical Chow form to the spectral polynomial

Write \(R_Z=\prod_i R_{C_i}^{n_i}\), \(\sum n_i=m\), a degree-\(4m\) section of \(\mathcal O_{\operatorname{Gr}(2,4)}(4m)\). The homogeneous auxiliary parametrization \(C_i=[w_i s^4:w_i s^3t:u_i st^3:v_i t^4]\), \(w_i u_i v_i\ne0\), identifies the existing family; it is not a separate coordinate model. When comparing with older formulas written with \(w_i=1\), the two coefficients there are \(u_i/w_i,v_i/w_i\).

Choose the skew axes \(L=\langle e_0,e_1\rangle\), \(L'=\langle e_2,e_3\rangle\). Their joining lines form the Segre surface \(\Sigma=L\times L'\) in the Grassmannian; \(\mathcal O(1)|_\Sigma=\mathcal O(1,1)\). For a line joining \([a:b]\) and \([c:d]\), the two plane equations restrict on \(C_i\) to \(w_i s^3(at-bs)\) and \(t^3(cv_it-du_is)\). The binary resultant gives
\[
 R_{C_i}|_\Sigma\doteq (bc)^3(v_i bc-u_i ad).
\]
The degree-three endpoint contributions are the fixed base divisors of the two projections. The lines through \(e_0\) (\(b=0\)) and \(e_3\) (\(c=0\)) form fixed divisors in \(\Sigma\) with multiplicity three in this restriction, not generic intersection length three for an individual joining line. After removing the base divisors both projections from the quartic have degree one; the moving graph of incidence is a projectivity. This is the reason to choose these axes. The other complementary pairs give different moving degrees, including the degree-three map onto the same spectral graph for \(02|13\). See [the product-model derivation](transverse_chow_product_models.md#relative-projectivities-and-moving-joining-line-surfaces).

The homogeneous moving factor gives
\[
 R_Z|_\Sigma\doteq (bc)^{3m}\mathcal H_Z(bc,ad),\qquad
 \mathcal H_Z(A,B)=\prod_i(v_i A-u_i B)^{n_i}.
\]
For comparison with earlier monic spectral formulas on the translated interior, write \(H_Z=\mathcal H_Z/\prod_i v_i^{n_i}\); \(q_i=u_i/v_i\) is the corresponding scalar expression of the homogeneous spectral mark \([u_i:v_i]\).
The classical form has degree \(4m\) in six Plücker coordinates modulo the Plücker relation; its restriction has bidegree \((4m,4m)\); the binary spectral form has degree \(m\). The spectral polynomial can be the central working object because it is derived from the classical Chow form, not because it is an independent choice of coordinates.

## The intermediate plane zero-cycle Chow form

Fix \(P=[1:1:0:0]\in L\), and \(\Pi=\langle P,L'\rangle=V(x_1-x_0)\). Since the plane equation pulls back to \(w_i s^3(t-s)\), its intersection divisor on each \(C_i\) is \(3[e_3]+[P_i]\), with \(P_i=[w_i:w_i:u_i:v_i]\). In homogeneous plane coordinates \([x_0:x_2:x_3]\), the Chow form of the residual zero-cycle is
\[
 \mathcal C_Z(X,Y,W)=\prod_i(w_iX+u_iY+v_iW)^{n_i}.
\]
Indeed restriction of \(R_Z\) to lines in \(\Pi\) is the Chow form of the proper plane-section cycle, up to scalar, with fixed factor \(W^{3m}\) for \(e_3\); removing it gives \(\mathcal C_Z\). This realizes the [existing paired coefficient polynomial](chow_arrangement_moments.md#the-homogeneous-transverse-chow-form-as-a-section-norm) as a classical zero-cycle Chow form. Each \(P_i\) recovers exactly one translated quartic, including multiplicity of its Chow factor. Thus this plane section, on the given family, loses no cycle information. It does not recover arbitrary embedded CI structures.

The pencil of lines in \(\Pi\) through \(P\) is \(X=0\) in the dual plane. Projection from \(P\) onto \(L'\) maps \(P_i\) to \([u_i:v_i]\), and
\[
 \mathcal H_Z(A,B)=\mathcal C_Z(0,-B,A).
\]
A spectral mark \([u_i:v_i]\) describes an incident joining-line projectivity or, equivalently, the quadric \(Q_{[u_i:v_i]}=V(v_i x_1x_2-u_i x_0x_3)\) containing the quartic. In particular \(\mathcal H_Z(x_1x_2,x_0x_3)\) describes the corresponding weighted union in this quadric pencil. Different curves can have the same root: the fiber of the projection from \(P\) is a line with the disallowed points removed. The spectral roots specify carrier quadrics, not individual quartics. The ternary form recovers their pairing; the existing [paired interpolation theorem](spectral_interpolation_and_polar_saturation.md#2-kh-is-a-partial-fraction-interpolation-function) also recovers each curve from \(H\) and one degree-\((m-1)\) polynomial when the spectral values distinguish the support. Higher information is required at spectral collisions of distinct curves.

This plane realization identifies the interior single-factor space with an open of \(\Pi\). It does not identify the entire normalized orbit Chow surface with \(\Pi\); its boundary and refinements must be kept distinct.

## Homogeneous factors, Plücker restrictions and the special lines

Use homogeneous residual plane representatives \(P_i=[w_i:u_i:v_i]\) (ordered occurrences, so repetitions appear as repeated factors). Then
\[
 {\cal C}_Z(X,Y,W)=\prod_{i=1}^m(w_iX+u_iY+v_iW)
 =\sum_{j=0}^m X^jD_j(Y,W),
 \quad
 D_j=\sum_{|I|=j}\prod_{i\in I}w_i\prod_{k\notin I}(u_kY+v_kW).
\]
This is degree \(m\) in the line coordinates, multidegree \((1,\ldots,1)\) in the marked homogeneous point representatives, and bidegree \((j,m-j)\) in the \(j\)-th summand for the splitting \(X\mid(Y,W)\). The translated smooth-quartic interior is \(w_i u_i v_i\ne0\); homogenization in \(\mathbf P^2\) does not identify the whole compactified orbit Chow surface with that plane or assert that arbitrary boundary tuples represent translated smooth quartics. The \(D_j\) are the normal Taylor coefficients on the dual-plane pencil \(X=0\), using its chosen splitting (divided derivatives in characteristic zero); they retain positions along the projection rays, not embedded scheme-normal jets of the curves. The pencil-preserving ambient action can be represented by \([w_i:u_i:v_i]\mapsto[\lambda^{-1}w_i:u_i:v_i]\), giving weights \(-j\) on \(D_j\). Since representatives can be independently rescaled, the action on the unnormalized coefficient vector is up to common scalar; normalizing the coefficient of \(W^m\) removes this ambiguity on the interior. This recovers the weight-block description below intrinsically in homogeneous Chow coordinates.

**Dual Plücker convention throughout this subsection.** A line is defined by plane rows \(h,k\), with \(p_{ij}=h_i k_j-h_j k_i\); the relation is \(p_{01}p_{23}-p_{02}p_{13}+p_{03}p_{12}=0\). The plane of lines contained in \(\Pi=V(x_1-x_0)\) has rows \((-1,1,0,0),(X,0,Y,W)\), hence Plücker coordinates in the order \(01,02,03,12,13,23\):
\[
 [-X:-Y:-W:Y:W:0].
\]
By the classical proper plane-section restriction of the Chow form,
\[
 R_Z(-X,-Y,-W,Y,W,0)\doteq W^{3m}{\cal C}_Z(X,Y,W).
\]
Thus the normal grading by \(X\) is exactly the \(p_{01}\)-grading on this plane of lines, and the spectral pencil is its line \(p_{01}=0\). The two axis tangent trisecants \(\langle e_0,e_1\rangle,\langle e_2,e_3\rangle\) (intrinsically distinguished by the ramified cubic ruling) give a larger canonical family: all lines joining them, the Segre quadric surface \(\Sigma_{01|23}=V(p_{01},p_{23})\cap\operatorname{Gr}(2,4)\). The above pencil is one ruling line on this surface. With axis coordinates \([a:b]\) and \([c:d]\), use rows \((-b,a,0,0),(0,0,-d,c)\), so the nonzero possible minors are \(p_{02}=bd,\ p_{03}=-bc,\ p_{12}=-ad,\ p_{13}=ac\). The earlier restriction therefore reads
\[
 R_Z|_{\Sigma_{01|23}}\doteq p_{03}^{3m} \mathcal H_Z(p_{03},p_{12}).
\]
This is a homogeneous section of degree \(4m\) in the special Plücker coordinates, with the fixed contribution retained. The normalized spectral form is a degree-\(m\) binary form in \(p_{03},p_{12}\); the Plücker relation on the Segre surface is \(p_{03}p_{12}=p_{02}p_{13}\). The line \(\langle e_1,e_2\rangle=V(x_0,x_3)\), disjoint from every interior translated quartic, is the point \(p_{03}\ne0\) with all other coordinates zero. Its complementary line \(\langle e_0,e_3\rangle\) is the point \(p_{12}\ne0\); it meets the two endpoints. Do not conflate the primal line labels with the dual minor indices. The binary projection \([p_{03}:p_{12}]\) has base points on the Segre surface; use the homogeneous section identity rather than assert an everywhere-defined projection.

### Homogeneous intrinsic invariants and the classical Chow factor

**Notation policy (November 30).** Retain homogeneous coordinates as the primary formulation throughout the Chow, Plücker, spectral, incidence and quotient program. Use affine trivializations only for genuinely local statements (jets, residues, local rings, or a clearly marked comparison with a classical affine configuration construction); never treat a chosen normalization as the global coordinate system. Preserve previously proved local identities with their hypotheses. In particular the single-factor coordinates are \([w_i:u_i:v_i]\), not a permanently normalized representative, and spectral points are \([u_i:v_i]\).

The intrinsic longitudinal torus fixes every individual Chow factor, hence acts trivially on the cycle parameter space, but acts nontrivially by substitution into the Grassmannian argument. In the dual Plücker coordinate order \(01,02,03,12,13,23\), its substitution weights are \((1,3,4,4,5,7)\). Subtract four times the ordinary homogeneous degree to describe the degree-adjusted action, with weights \((-3,-1,0,0,1,3)\). This is the same projective action and makes the Chow sections weight zero. The pencil-preserving action has substitution weights \((0,1,1,1,1,2)\), or degree-adjusted weights \((-1,0,0,0,0,1)\). It acts on the space of arrangements; quotient by the simultaneous action, not by imposing that every arrangement is fixed. Neither action implies invariance of an arbitrary repeated CI ideal.

Retain the six homogeneous invariant generators
\[
 A=p_{03},\quad B=p_{12},\quad U=p_{02}p_{13},\quad V=p_{01}p_{23},
 \quad J_-=p_{01}p_{13}^3,\quad J_+=p_{23}p_{02}^3.
\]
Their ordinary degrees are \(1,1,2,2,4,4\), and their pencil-preserving degree-adjusted weights are \(0,0,0,0,-1,1\). The intrinsic degree-adjusted invariant ring of the Plücker homogeneous coordinate ring is
\[
 k[A,B,U,V,J_-,J_+]/(AB-U+V,\ J_-J_+-U^3V).
\]
Indeed before the Plücker relation, the weight-zero monomials in the four nonzero-weight variables are generated by \(U,V,J_-,J_+\): pair off opposite weight-one or weight-three variables, then the remaining balanced monomials are powers of one of the mixed quartic generators. The sole binomial relation follows from the resulting normal form. Adjoin the two weight-zero variables and impose the invariant Plücker relation (the split torus weight decomposition is exact). This is an invariant homogeneous coordinate ring, not an assertion that its Proj is the Chow quotient for an arbitrary boundary linearization.

For a single factor \([w:u:v]\), use the homogeneous parametrization \([w s^4:w s^3t:u st^3:v t^4]\) on the translated smooth-quartic interior \(wuv\ne0\). The [existing Bézout determinant](../equations/chow_bundle_maps.md#the-explicit-quartic-bézout-representation) is obtained by substituting \(p_{ij}\mapsto d_id_jp_{ij}\), \(d=(w,w,u,v)\). Its common scalar factor \(w^3v\) can be removed on this open; the resulting homogeneous representative is
\[
\boxed{\begin{aligned}
 {\cal R}_{[w:u:v]}={}&wv^3 A^4
 -wuv^2 A^2(U+3V)\\
 &+wu^2v\,V(3V-U)-wu^3 VB^2\\
 &-w^2v^2J_- -u^4J_+ .
\end{aligned}}
\]
Every term has ordinary Plücker degree four and degree four in \(w,u,v\). For direct verification, the determinant of
\[
 \begin{pmatrix}
 a&0&b&P\\
 0&b&c&d\\
 b&c&d&0\\
 P&d&0&e
 \end{pmatrix}
\]
is \((P^2-ae)c^2+ae\,bd+(bd)^2-bd P^2-2bc dP-ad^3-b^3e\). Substitute \(a=w^2p_{01},b=wup_{02},c=wvA+w u B,d=wvp_{13},P=wvA,e=uvp_{23}\) and use \(AB=U-V\), then cancel \(w^3v\). This calculation replaces the previously displayed affine determinant expansion; no Plücker coordinate has been inverted. The cancellation is of a coefficient in the parameter representatives, not a variable on the Grassmannian. The formula is a polynomial extension in the homogeneous parameters, but a boundary point at which it is zero or represents a different cycle must not be identified with a smooth quartic or with a point of the normalized orbit Chow surface without further analysis.

For ordered occurrences, the full classical Chow form is represented by
\[
 {\cal R}_Z=\prod_i {\cal R}_{[w_i:u_i:v_i]}.
\]
It has degree \(4m\) in the Plücker coordinates and multidegree \((4,\ldots,4)\) in the marked parameter representatives. Put
\[
 {\cal H}_Z(A,B)=\prod_i(v_iA-u_iB)=\sum_{j=0}^m h_j A^{m-j}B^j.
\]
This is the homogeneous spectral form, of degree \(m\) in \(A,B\) and multidegree \((1,\ldots,1)\) in the spectral representatives. In particular
\[
 h_0=\prod_i v_i,\qquad h_1=-\sum_i u_i\prod_{k\ne i}v_k.
\]
Thus the moment condition on the translated interior is the homogeneous equation \(h_1=0\); the scalar \(M_1=-h_1/h_0\) is only its usual affine expression. All binary restrictions in the same convention, with their coefficient scalars retained, are
\[
 \left.{\cal R}_Z\right|_{\Sigma_{01|23}}
 =\left(\prod_i w_iv_i^2\right) A^{3m}{\cal H}_Z(A,B),
 \qquad
 \left.{\cal R}_Z\right|_{\Sigma_{02|13}}
 =\left(\prod_i w_i\right) A^m{\cal H}_Z(A,-B)^3 .
\]
Here on the first Segre surface \(V=J_\pm=0\), \(U=AB\), while on the second \(U=J_\pm=0\), \(V=-AB\). The signs use the fixed dual Plücker convention. The residual-plane restriction with \(p=(-X,-Y,-W,Y,W,0)\) is exactly
\[
 {\cal R}_Z(-X,-Y,-W,Y,W,0)
 =\left(\prod_i w_iv_i^2\right)W^{3m}{\cal C}_Z(X,Y,W).
\]
Thus the homogeneous factor form, special-line restrictions and residual-plane polynomial agree with one another without choosing affine coordinates.

The special disjoint line corresponds to the point \([A:B:p_{01}:p_{02}:p_{13}:p_{23}]=[1:0:0:0:0:0]\) of the Grassmannian; denote its ideal sheaf by \(\mathfrak m_L\). Here \(A\) is nonvanishing, \(U,V,B\) vanish to order at least two (the latter by \(AB=U-V\)), and \(J_\pm\) vanish to order at least four. The earlier [projection-resultant computation](../../investigations/trace-residue-projection-geometry/projection_resultants.md#common-center-lvzw) therefore has the following homogeneous form as an identity of sections modulo \(\mathfrak m_L^4\mathcal O(4m)\):
\[
 {\cal R}_Z\equiv
 \left(\prod_i w_iv_i^2\right)
 \left[h_0 A^{4m}+h_1 A^{4m-2}(U+3V)\right].
\]
There are no terms of orders one or three. This expresses the second-order Chow jet using the homogeneous spectral coefficient, without a choice of local affine variables. The first terms sensitive to the relative positions within the quadrics are the fourth-order terms involving \(J_\pm\). In a single factor their homogeneous coefficients are \(-w^2v^2\) and \(-u^4\); relative to the leading coefficient \(wv^3\) their product is \((u/v)^4\) on the interior. This recovers the former normalized coefficient relation, but the homogeneous expression is primary.

Under simultaneous pencil-preserving transformation of the marked representatives \([w_i:u_i:v_i]\mapsto[\lambda^{-1}w_i:u_i:v_i]\), the displayed single-factor polynomial is multiplied by \(\lambda^{-1}\) and its Plücker arguments \(J_-,J_+\) are replaced by \(\lambda^{-1}J_-,\lambda J_+\), respectively. The common scalar does not change the Chow form as a projective section. The homogeneous spectral polynomial is unchanged in these representatives. The second common action rescales the spectral pencil and acts by the corresponding weights on \(h_j\); retain both quotient symmetries without selecting a reference factor globally. The original one-sided grading on the dual plane is the restriction to \(p_{23}=0\), while the full homogeneous Grassmannian ring retains both opposite weight directions. These identities are reformulations of the reviewed determinant and ruling computations, not new CI constraints. The homogeneous expansion still requires independent review.

## Centroid and completion

For the local affine centroid interpretation in the plane chart \(x_3=1\), the residual points have coordinates \((w_i/v_i,q_i)\). Their weighted affine centroid is
\[
 \bar P=\left(m^{-1}\sum_i n_i w_i/v_i,\ m^{-1}\sum_i n_i q_i\right).
\]
Thus \(M_1=0\) means the centroid lies on the distinguished line \(x_2=0\) of this affine plane. Equivalently the spectral divisor minus \(m[0]\) is trivial in the [generalized Jacobian with modulus \(2\infty\)](spectral_boundary_modulus.md#1-depression-is-a-first-order-boundary-trivialization). These are interpretations of the same distinguished coefficient, not consequences of translating the origin arbitrarily.

For ordered occurrences, write \(\mathcal H_{m-1}=\sum_j h_j' A^{m-1-j}B^j\). Adding a final mark \([u_m:v_m]\) gives \(h_1=v_m h_1'-u_m h_0'\). Thus the homogeneous centered-completion equation is
\[
 [u_m:v_m]=[h_1':h_0']
\]
where the retained pair of coefficients does not vanish simultaneously. On the translated interior \(h_0'\ne0\), and the completion belongs to it precisely if \(h_1'\ne0\). Distinctness from a retained mark is the nonvanishing of \(h_1'v_i-h_0'u_i\). If UM1 holds, every actual CI completion must lie over this spectral mark. On the full Chow product the permitted final factors \([w_m:u_m:v_m]\) lie on the projective line \(h_0'u_m-h_1'v_m=0\), restricted to the interior. The spectral mark does not specify a completing quartic or a CI. This is the homogeneous version of the earlier affine section in [diagonal sections and first-moment completion](marked_chow_configuration_boundary.md#diagonal-sections-and-first-moment-completion). On a projective boundary with \(h_0'=h_1'=0\), the displayed equation does not determine a mark; the closure of the graph needs separate analysis. This differs from forgetting the spectral origin.

The research intuition is that CI realization imposes relations on the roots and hence the elementary symmetric coefficients, possibly also on the paired information. UM1 is one distinguished proposed relation, not an assertion that further universal spectral-only equations exist. Fixed bidegree matters: the [quartic realization classification](../../results/quartic_chow_pencil_classification.md) and [complete low-degree spectral images](chow_realization_moment_separation.md#13-complete-quadric-spectrum-projections-in-degrees-34-and-44) show that in \((4,4)\) every depressed quartic with nonzero constant occurs on the invariant locus, although paired realizability is more restrictive. Thus even a full spectral image may fail to distinguish the actual realization locus in the richer Chow space.

## Quotienting simultaneous symmetry

On the translated-family interior the effective diagonal projectivity group of the family is a two-dimensional torus acting simply transitively on individual Chow factors. Its simultaneous action on the marked product preserves actual CI realization, repetitions and the forgetful maps. In homogeneous residual-plane coordinates, \(\operatorname{diag}(1,1,\alpha,\beta)\) sends \([w_i:u_i:v_i]\mapsto[w_i:\alpha u_i:\beta v_i]\), with spectral action \([u_i:v_i]\mapsto[\alpha u_i:\beta v_i]\). This is an action on the Chow coordinates, not a second coordinate language. In the spectral product only the common \(q\)-scaling remains, a one-dimensional action. Consequently the full two-dimensional small diagonal of translated factors and the one-dimensional spectral small diagonal both become single points in their respective interior quotients. The marked interior quotients have dimensions \(2m-2\) and \(m-1\).

The moment is a semi-invariant of weight one for common spectral scaling. Its zero condition survives quotienting, while arbitrary translation of the roots would change the distinguished origin and is not a symmetry of this condition. A marked slice normalizes one selected factor to the original quartic (or one spectral root to 1). This does not impose a permanent distinguished component: use the intrinsic diagonal quotient, and change slices when forgetting the reference label. The map between the quotient products still commutes with label deletion and projection. For a nonempty retained configuration the unique centered spectral completion remains well defined up to the same scaling. On the unordered spectral interior, the degree-\(m\) coefficient vector \([h_0:\cdots:h_m]\in\mathbf P^m\) has action \(h_j\mapsto\mu^j h_j\) under \([u:v]\mapsto[\mu u:v]\). Restrict to \(h_0h_m\ne0\) and take the simultaneous quotient. Its weighted-projective presentation on this open uses weights \(1,\ldots,m\) on the coefficient ratios \(h_j/h_0\); centeredness is the homogeneous equation \(h_1=0\). The full diagonal consists of \([(vA-uB)^m]\), with first coefficient \(-mu v^{m-1}\ne0\) on the interior in characteristic zero.

The action lifts to the FM blowups, because it preserves all diagonals. Over the interior single-factor space the marked action stays free even on collision fibers (use the blowdown and normalize one label). Thus the quotient of the full interior FM model has the same relative collision fibers, including \(T_{2,m}\) over the normalized small diagonal. On that diagonal \(M_1=mq\ne0\), so its entire inverse image is disjoint from the centered locus; the FM boundary does not create a centered limit over an interior small diagonal. This observation concerns the ambient configuration geometry and the closure of centered distinct CIs, not arbitrary actual repeated CIs. On the toric boundary the action need not be free; the choice of projective quotient/compactification remains to be studied. The quotient by common scaling must not be confused with the additive translation splitting of the affine centered locus.

### The pencil-preserving quotient in Chow coefficients

Distinguish the two common one-parameter actions. The ambient projectivity \(g_\lambda=\operatorname{diag}(1,1,\lambda,\lambda)\) preserves every quadric \(Q_q\), sends \((u_i,v_i)\) to \((\lambda u_i,\lambda v_i)\), and fixes each \(q_i=u_i/v_i\). For the classical Chow form in dual Plücker coordinates \(p_{ij}\) (minors of the two hyperplane coefficient rows), it acts by
\[
 R_{g_\lambda Z}(p)=R_Z((\lambda^{\epsilon_i+\epsilon_j}p_{ij})_{i<j}),
 \qquad \epsilon_0=\epsilon_1=0,\quad\epsilon_2=\epsilon_3=1,
\]
up to scalar. The residual-plane ternary Chow form is \(\mathcal C_Z=\sum_j X^jD_j(Y,W)\) with homogeneous coefficient vector \([D_0:\cdots:D_m]\) (blocks of respective binary degrees \(m-j\)). Use the representative action \([w:u:v]\mapsto[\lambda^{-1}w:u:v]\); it gives \(D_j\mapsto\lambda^{-j}D_j\). In particular \(D_0(-B,A)=\mathcal H_Z(A,B)\), and \(D_m=\prod_i w_i^{n_i}\ne0\) on the interior. Over a fixed projective spectral polynomial, the quotient identifies the positive-order blocks modulo common projective scaling and this simultaneous weighted action. After choosing a representative for \(D_0\) solely to describe that fiber, it has a weighted-projective presentation with weight \(j\) repeated \(m-j+1\) times. The factored-polynomial incidence relations must still be imposed. This is the ordinary geometric torus quotient on the indicated open, not a claim identifying its projective completion with a Chow quotient. See [Kapranov](https://arxiv.org/abs/alg-geom/9210002) and [Dolgachev, Lectures on invariant theory](https://www.math.ens.psl.eu/~benoist/refs/Dolgachev.pdf), §3.3.

On the marked interior with \(m\) occurrences, the quotient has dimension \(2m-1\) and maps to the \(m\)-dimensional spectral product, with fiber \((\mathbf G_m)^{m-1}\). The homogeneous polar identity is
\[
 D_1(Y,W)=\sum_i n_i w_i
 (u_iY+v_iW)^{n_i-1}\prod_{k\ne i}(u_kY+v_kW)^{n_k}.
\]
For a spectrally separating support, evaluation after removing the repeated spectral factors recovers the homogeneous relative coefficients \(w_i\) against the corresponding spectral linear forms, up to the common action. Equivalently the meromorphic section \(D_1/D_0\) of \(\mathcal O_{\mathbf P^1}(-1)\) has principal parts \(n_i w_i/(u_iY+v_iW)\). These principal parts give the existing paired interpolation formula in a local trivialization. For distinct curves on the same quadric the higher blocks are needed. Intrinsic simultaneous quotienting retains the forgetful maps without permanently distinguishing a reference label.

The second common action rescales the pencil, e.g. \(\operatorname{diag}(1,1,\mu,1)\), giving \(\mathcal C_Z(X,\mu Y,W)\) and \(\mathcal H_Z(A,\mu B)\), hence \(h_j\mapsto\mu^j h_j\). Quotienting both actions gives the dimension \(2m-2\) marked quotient over the \(m-1\) dimensional spectral quotient, with a residual \(m-1\) dimensional marked fiber. The equation \(h_1=0\) is invariant under both actions. The incidence of actual surfaces, normal structures and their restrictions is equivariant by ambient projectivity; further marked incidence analysis should retain these quotient symmetries.

The spectral polynomial itself is the quotient by *independent* pencil-preserving rescaling of the individual factors, not merely the simultaneous ambient action. The independent operations are not symmetries of the common CI realization problem. In particular the known reduced \((4,4)\) classification gives a control: the four marks \([1:\zeta:1]\), \(\zeta^4=1\), are realized by the invariant binomial pair, but replacing \([1:1:1]\) by \([1:2:2]\) leaves its spectral root unchanged and destroys the necessary collinearity of the four residual points (see [marked arrangement geometry](marked_arrangement_forgetful_geometry.md#2-the-full-ordered-reduced-44-model-including-constant-v-carriers)). Thus the spectral projection forgets genuine relative geometric information even after removing the common symmetry. The reason the moment can be expressed in spectral coordinates alone is its pencil-level trace description; the symmetry makes that descent natural but cannot alone explain universal vanishing. No new realization theorem is asserted.

## Forgetting factors and the already-established first-jet bridge

For a marked occurrence \(i\), deletion gives the full classical Chow factorization \(R_Z=R_{C_i}R_{Z-i}\), the analogous ternary factorization, and the homogeneous spectral identity
\[
 \mathcal H_m=(v_iA-u_iB)\mathcal H_{m-1},\qquad
 h_j^{(m)}=v_i h_j^{(m-1)}-u_i h_{j-1}^{(m-1)}
\]
(with coefficients outside their range zero). The ternary blocks obey
\[
 D_j^{(m)}=(u_iY+v_iW)D_j^{(m-1)}+w_iD_{j-1}^{(m-1)}.
\]
In particular \(h_1^{(m)}=v_i h_1^{(m-1)}-u_i h_0^{(m-1)}\). The earlier scalar identity \(M_1^{(m)}=M_1^{(m-1)}+u_i/v_i\) follows by dividing by the nonvanishing leading coefficients on the interior. This holds at repeated factors and pulls back to the marked FM spaces by the compatible blowdown maps. It is origin-preserving deletion, not recentered deletion. On unordered configurations use the marked add/delete-one correspondence. It does not define a deletion operation on actual homogeneous CI generators or their jets.

The [full Chow-polytope rigidity theorem](../../results/chow_polytope_rigidity.md) identifies \(P_Z=mP_C\) with the entire translated-quartic cycle class. For **every actual characteristic-zero CI in this class**, not just invariant or reduced ones, the independently reconstructed [spectral–Jacobian first-jet bridge](spectral_jacobian_first_jet_bridge.md#4-the-first-moment-is-a-perfect-residue-pairing-of-first-jets) already establishes the following. Put \(A=x_1x_2,B=x_0x_3\) and \(M_{ij}=F_iG_j-F_jG_i\). The full translated-cycle condition gives
\[
 A M_{12}-2B M_{03}\in(F,G),\qquad
 h_0\operatorname{Tr}_{S/(F,G)/k[x_0,x_3]}(A)=-4B h_1.
\]
On the disjoint line \(L=V(x_0,x_3)\), write \(F=f_0+x_0p+x_3q+O(I_L^2)\), \(G=g_0+x_0r+x_3s+O(I_L^2)\). Then the relative trace/residue formula and base change give
\[
 -2h_1=h_0\operatorname{Res}_{f_0,g_0}(ps-qr)=h_0\Omega(v_0,v_3).
\]
The general full-polytope class has thus already been studied at first-jet level: the identity is proved, and isotropy is the remaining question. The spectral factorization makes its cycle-side additivity transparent, but there is no corresponding jet factorization just from deleting a Chow factor. In particular one cannot apply the residue formula to a deleted subcycle without a suitable actual source construction. The disjoint line is the intersection of the two planes of the infinite quadric \(B=0\); on its dense open where \(A\ne0\), the pencil coordinate at infinity is \(B/A=x_0x_3/A\), of normal order two. This relates the two normal jet directions to the distinguished pencil geometry without asserting a new vanishing theorem.

**Research judgment (November 30).** Understand the existing first-jet identity and the actual source incidence before choosing another line of attack. The restriction sequence below is retained as an available standard tool, not an active next task: its potential to establish a new constraint on the first-jet pairing has not yet been demonstrated. Do not embark on a separate induction simply because the spectral factors can be deleted.

### Geometric meaning of the existing symplectic identity

In the finite projection from \(L\), fix \(z=x_0,w=x_3\); the fiber plane has coordinates \(x=x_1,y=x_2\). The quadric pencil cuts out the hyperbolas \(xy=q_i zw\). The function \(xy\) is the Hamiltonian of the action \((x,y)\mapsto(\lambda x,\lambda^{-1}y)\) for \(dx\wedge dy\), using \(\iota_V\omega=d\mu\). Thus a spectral value specifies a Hamiltonian level in the fiber. On a local fourth-root cover of \(zw\ne0\), a translated quartic's four points satisfy \(x=\alpha z^{3/4}w^{1/4},\ y=\beta z^{1/4}w^{3/4}\), with \(\alpha\beta=q_i\). Along \(zw=\mathrm{constant}\) they move by the same symplectic scaling; varying \(zw\) moves them between Hamiltonian levels. Their individual pulled-back form is
\[
 dx\wedge dy=d\log x\wedge d(xy)=\tfrac12 q_i\,dz\wedge dw.
\]
The quartet consequently contributes \(2q_i\,dz\wedge dw\). For reduced arrangements this directly explains the additive symplectic form on the Hilbert scheme; the independently established [Hilbert-scheme identity](chow_hilbert_symplectic_form.md#1-an-exact-pullback-formula) already extends it to actual repeated CIs with their multiplicities. Equivalently the weighted sum of Hamiltonian levels is the multiplication trace \(4zw M_1\). This is an explanation of the existing identity, not a new vanishing argument. The cycle motion alone allows arbitrary nonzero \(q_i\); a repeated Hilbert lift need not be equivariant under the scaling of its cycle. The specific geometric compatibility imposed by a homogeneous lift through a central binary Gorenstein CI remains unexplained. The existing [endpoint-collapse control](chow_hilbert_symplectic_form.md#2-endpoint-collapse-and-a-gorenstein-center-do-not-force-isotropy) shows why collapse of the two axes and central Gorensteinness without the full quartet-cycle condition are insufficient. Understand this compatibility before selecting a proof route.

**Research judgment:** The Hamiltonian picture explains the identity but supplies no new reason for vanishing. Return one level to the actual Hilbert--Chow lift: the quartet-cycle motion is fixed downstairs, while for repeated points the generic lift has punctual Hilbert fibers. Scalar homogeneity requires the lift along every radial line of the base to specialize to the same homogeneous central binary CI; the existing graded Nakayama converse makes this a precise CI requirement, not an extra assumed equation. Study what distinguishes the full quartet motion from the endpoint-collapse countercontrol before choosing a new proof strategy. Merely observing that both axis arcs lie in a punctual Hilbert fiber does not make their tangent pairing zero at its singular point. For existing punctual tangent geometry see [Bejleri--Stapleton, The tangent space of the punctual Hilbert scheme](https://arxiv.org/abs/1604.04915), which gives tangent-space bounds, not the needed compatible-lift theorem. No additional proof route or vanishing theorem is claimed.

## Recovering the two surfaces from normal neighborhoods

Reverse the source-to-cycle map. The full Chow form determines the cycle and reduced union \(Y=\bigcup C_i\). If reduced, \(I_Y=\bigcap I_{C_i}\) determines the possible surface spaces and, if it is a CI, its minimal generator spaces in their degrees. For a pure curve \(Z\) of cycle \(\sum n_i[C_i]\), its generic transverse local algebras have length \(n_i\), hence the \(n_i\)-th maximal-ideal power vanishes. Unmixedness gives
\[
 \bigcap_i I_{C_i}^{(n_i)}\subset I_Z\subset\bigcap_i I_{C_i}.
\]
This is the standard length bound and primary contraction already used in the [exact jet criterion](sole_support_first_jet_gate.md#full-exact-stci-jet-criterion-ideal-powers-and-the-perfect-residue-pairing), now read in the reconstruction direction. At each generic point, the embedded ideal is determined by its image in the normal local ring modulo the \(n_i\)-th power of its maximal ideal, i.e. through normal order \(n_i-1\). For a saturated unmixed ideal these generic embedded ideals determine the global ideal by contraction. The truncated ambient ring and its quotient multiplication, not merely the associated-graded conormal dimensions, must be retained. This is the classical setting of [Bănică–Forster, Multiplicity structures on space curves](https://www.mathematik.uni-muenchen.de/~forster/eprints/multip_struct.pdf). This bound specifies the scheme, not a bound on the order required to recover arbitrary polynomial representatives of the generators.

On \(C_i\) the quadric gives a distinguished normal quotient
\[
 0\longrightarrow N_{C_i/Q_i}\simeq\mathcal O_{\mathbf P^1}(6)
 \longrightarrow N_{C_i/\mathbf P^3}\simeq\mathcal O_{\mathbf P^1}(7)^{\oplus2}
 \longrightarrow N_{Q_i/\mathbf P^3}|_{C_i}\simeq\mathcal O_{\mathbf P^1}(8)
 \longrightarrow0.
\]
Here the known balanced splitting is characteristic zero; the degree-six tangent-to-quadric normal follows from self-intersection of the \((1,3)\)-curve. The homogeneous section \(v_i x_1x_2-u_i x_0x_3\), in a local trivialization, defines \(Q_i\) at the generic point, and is one transverse parameter. A second transverse parameter, cutting the quartic within \(Q_i\), is needed. Even at length two the two local CI ideals \((\alpha,\beta^2)\) and \((\alpha^2,\beta)\), for a local equation \(\alpha\) of \(Q_i\) and a complementary local parameter \(\beta\), have identical cycle but differ as to whether the thickening stays on the quadric or extends normally across it. These are local illustrations, not assertions of globally realizable CIs. The full paired cycle locates the reduced curves but does not determine these local quotients.

Given the embedded generic normal quotients, the degree-\(d\) surface space is the kernel of the simultaneous maps of degree-\(d\) homogeneous forms to those quotients, in local trivializations of \(\mathcal O(d)\). The constraints are linear for fixed quotients; their matrices vary with the arrangement and normal structures. If this ideal is a homogeneous CI, its minimal generators are recovered from its graded pieces (for \(a<b\), the first line \(I_{Z,a}\), then the line \(I_{Z,b}/S_{b-a}I_{Z,a}\); for \(a=b\), the degree-\(a\) plane). This is not a claim that all generic embedded quotient choices give a CI.

Distinguish the above support-normal neighborhoods from the disjoint-line jets of the actual equations. The [established finite source-depth theorem](fixed_surface_and_endpoint_algebras.md#the-whole-characteristic-tower-has-finite-source-depth) gives a precise converse direction from these jets to the spectral coefficients. For the finite free CI projection over \(k[z,w]\), multiplication by \(A=xy\) has characteristic polynomial
\[
 h_0^4\chi_{A}(T)=\mathcal H_Z(T,zw)^4.
\]
Its eigenvalues are \(q_i zw\), each with multiplicity \(4n_i\), so it retains no Jordan information. The coefficient of degree \(j\) below the leading term is determined by the first \(2j\) base-normal layers of \(F,G\) along \(L=V(z,w)\). In characteristic zero the first \(j\) characteristic coefficients determine the projective coefficient ratios \(h_1/h_0,\ldots,h_j/h_0\) recursively by comparison with \(\mathcal H_Z^4\). Thus the first \(2j\) normal layers determine \([h_0:\cdots:h_j]\) on the translated interior. This uses coefficient comparison of homogeneous sections, including the common factor \((zw)^j\) in the characteristic coefficient of order \(j\). The existing spectral--Jacobian bridge improves this for \(j=1\): on the full translated-cycle class just the first normal layers, via the alternating residue pairing, determine \(M_1\). In the reverse direction the \(e_j\)'s determine only the characteristic coefficients, not the source layers themselves or the generic embedded normal algebras. Understanding the geometry of this information loss and of the simultaneous surface-space kernels is the present goal; no new proof of moment vanishing or conjectural jet-depth improvement is proposed.

### Infinitesimal incidence on the single-factor Chow space

A concrete exploration of the inverse reconstruction is to differentiate the *curve incidence map* rather than initially classify multiple structures. On the interior Chow surface \(S^\circ\subset\mathbf P^2\) the universal evaluation is
\[
 ([s:t],[w:u:v])\longmapsto[ws^4:ws^3t:ust^3:vt^4].
\]
On the open \(st\ne0\) this is an isomorphism onto the ambient coordinate torus. For each degree \(d\), restriction to the normalized quartic gives the bundle map
\[
 \rho_d:S_d\otimes\mathcal O_{S^\circ}\longrightarrow
 H^0(\mathbf P^1,\mathcal O(4d))\otimes\mathcal O_{S^\circ}(d),
 \qquad S_d=H^0(\mathbf P^3,\mathcal O(d)).
\]
The twist is required by homogeneous scaling of the Chow factor. The zero locus \(V_F\subset S^\circ\) of the section \(\rho_d(F)\) parametrizes curves contained in the surface \(F\); the scheme structure is the zero scheme of the coefficient sections. At a zero, the derivative is intrinsically a map from \(T_PS^\circ\) to the fiber of the target bundle (no trivialization choice is needed there). For each component \(P_i\) on a fixed actual pair \(F,G\), differentiate these maps in the Chow factor directions. At a longitudinal point \(t\), their evaluation is the conormal matrix on \(T_{P_i}S^\circ\); the dense-open universal evaluation identifies this tangent space with the transverse normal space there. This is the differential of the existing [restriction coefficient map](fixed_surface_restriction_lifts.md#translate-coordinates-constrain-actual-coefficients) and the [reduced incidence](marked_arrangement_forgetful_geometry.md#1-general-configuration-incidence), not a new coordinate model.

For arbitrary multiplicities use Taylor evaluation into the embedded normal quotient over \(k(t)\) through order \(n_i-1\), rather than just the first differential. For a length-two structure the missing data are concretely a line \(\ell_i(t)\subset T_{P_i}S^\circ\otimes k(t)\); both evaluated differential rows must annihilate it. For a curvilinear structure of larger length the first tangent line is still meaningful but does not specify the higher ideal. Higher embedding dimension may give zero first differential rows. The first-order condition for a constant line \(\ell_i\) is coefficientwise annihilation by the restriction differential \(d\rho(F)\) and \(d\rho(G)\); for a moving line \(\ell_i(t)\) it is annihilation only after evaluation at \(t\). Thus being tangent to \(V_F\cap V_G\) (a fixed infinitesimal translate) is stronger than being a normal direction of the actual multiple intersection. Do not identify the two. On a generically length-two CI, the two rows have generic rank one; the normal line can therefore be read as their common kernel. Its projection under \(d\pi_{\rm sp}\), for \(\pi_{\rm sp}([w:u:v])=[u:v]\), distinguishes motion inside the carrier from motion across it, without requiring any preferred complementary splitting.

This suggests studying the variation of these conormal maps and the linear spaces of sections satisfying the corresponding normal conditions, retaining the spectral projection \(\pi_{\rm sp}:S^\circ\to\mathbf P^1\setminus\{[1:0],[0:1]\}\). The same formalism applies to all marked factors and deletion is intersection of fewer such linear conditions, not deletion of actual CI generators. It is motivated by the exact reduced-incidence reconstruction already known, and the nonconstant transverse direction is precisely an embedded datum omitted by the Chow cycle. Classical [Bănică–Forster](https://www.mathematik.uni-muenchen.de/~forster/eprints/multip_struct.pdf), §1–2 (CM filtration and Ferrand doubling), provides the multiple-structure interpretation; [Drézet](https://arxiv.org/abs/math/0605726) treats primitive structures, not arbitrary embedded CI thickness. The length-two illustration explains the geometry of the differential, not a new partition-specific task. The prospective issue is which conormal restrictions can extend as the same homogeneous global sections across all components and the two endpoints, and whether their dependence on the carrier parameter gives a useful relation. No rank condition implying universal moment vanishing has been established; do not commit to this as a proof strategy before assessing its explanatory value.

### The homogeneous restriction map, weight systems and plane-section geometry

For the universal evaluation \(\Phi:\mathbf P^1\times S^\circ\to\mathbf P^3\), the pullback of \(\mathcal O(1)\) is \(\mathcal O(4,1)\), since the four defining sections of that bundle have no common zero on this open. Write \(F=\sum_{|\alpha|=d}c_\alpha x^\alpha\). The bundle map \(\rho_d\) is explicitly
\[
 \Phi^*F=\sum_{r=0}^{4d}s^{4d-r}t^r F_r(w,u,v),\qquad
 F_r=\sum_{\substack{|\alpha|=d\\\alpha_1+3\alpha_2+4\alpha_3=r}}
 c_\alpha w^{\alpha_0+\alpha_1}u^{\alpha_2}v^{\alpha_3}.
\]
This is the homogeneous version of the established [weight evaluation map](transverse_chow_moment_realization.md#3-degreeweight-evaluation-maps-and-coefficient-determinants). A fixed weight space is identified with its indicated monomial linear subsystem \(W_{d,r}\subset H^0(\mathbf P^2,\mathcal O(d))\): given the exponents of \(u,v\) and the weight, the other two exponents in the ambient monomial are uniquely determined. Each nonempty system has no base points on \(S^\circ\). For distinct reduced factor points \(P_i\), the containing-surface space is the direct sum of the kernels of \(W_{d,r}\to\bigoplus_i\mathcal O(d)|_{P_i}\). Forgetting a mark drops its evaluation condition. On fixed-rank strata these are equivariant kernel bundles, as in the existing marked incidence. No repeated scheme is determined by this evaluation alone.

For the already-solved reduced \((4,4)\) case the two possible weight systems (up to swapping the pair) have weights 4 and 12:
\[
 F_4=w^3(a w+b u+c v),\qquad
 G_{12}=e u^4+f wuv^2+g wv^3.
\]
The four residual marks therefore lie on one projective line and one quartic of this special subsystem. The boundary factor \(w^3\) of the first form must be retained when interpreting the full plane section. These are just the two matrices of the existing [reduced realization theorem](transverse_chow_moment_realization.md#explicit-reduced-44-test) in homogeneous coordinates; properness and the stated degree exhaustion are essential. In particular even this small instance retains information beyond the spectral projection.

At a contained factor \(P_i\), the intrinsic differential is
\[
 d\rho_d(F)_{P_i}=
 \sum_r s^{4d-r}t^r\,d(F_r)_{P_i}
 \in H^0(\mathbf P^1,\mathcal O(4d))
       \otimes\Omega^1_{S^\circ,P_i}\otimes\mathcal O(d)|_{P_i}.
\]
The derivative of a section at its zero is well defined without trivialization; this is the standard principal-parts sequence applied to \(\mathcal O(d)\). Higher normal conditions use the higher principal parts of the same weight systems, evaluated into the actual embedded generic normal quotient. A constant double direction in \(T_{P_i}S^\circ\) annihilates every coefficient differential separately; a direction varying over the normalization need only annihilate the full binary combination at each longitudinal point. This is the exact distinction between an infinitesimal configuration in the incidence scheme and an arbitrary embedded double structure.

There is also a useful interpretation of the same map by fixing the longitudinal mark rather than the Chow factor. For \([s:t]\) with \(st\ne0\), \(\Phi_{[s:t]}\) extends to a linear isomorphism \(\mathbf P^2\to\Pi_{[s:t]}=V(sx_1-tx_0)\). Thus for an actual CI of the full translated cycle, the two degree-\(a,b\) homogeneous forms \(\Phi_{[s:t]}^*F,\Phi_{[s:t]}^*G\) on the Chow plane cut a plane CI of length \(ab=4m\), consisting of a fixed endpoint support \([0:0:1]\) of length \(3m\) and residual support at the marked \(P_i\) of respective lengths \(n_i\). This follows by proper Cartier intersection with each normalized quartic, whose plane section is three times the last endpoint plus one transverse point, and by purity of the CI. No constancy of the embedded endpoint scheme or of the residual thickening is asserted. This is the same residual-plane Chow construction with the actual section schemes retained. For reduced cycles the residual scheme is constant; for repeated cycles it can vary. Classical zero-dimensional liaison relates these two disjoint subschemes in a plane CI (Davis–Geramita–Orecchia; see [Cayley–Bacharach and evaluation codes on complete intersections](https://mathcs.holycross.edu/~little/CBsubmitted.pdf), Theorem 1.2). It does not by itself prescribe the variation of the two actual homogeneous sections. The useful geometric question is how the endpoint structure and residual normal incidence are coupled as the longitudinal mark varies, in the prescribed weight systems, not in arbitrary independently chosen plane curves. This is a perspective on the known restriction map, not a new vanishing argument.

### Next geometric comparison: what the endpoint determines

For each longitudinal mark \(\ell=[s:t]\), \(st\ne0\), write the actual plane CI as \(\Gamma_\ell=R_\ell\sqcup E_\ell\), with lengths \(m,3m\). The disjoint supports make these schemes mutually residual in \(\Gamma_\ell\). The established Davis–Geramita–Orecchia theorem (1985), as stated in [Gold–Little–Schenck, Theorem 1.2, p. 3](https://mathcs.holycross.edu/~little/CBsubmitted.pdf) (statement checked in the primary accessible exposition), applies to arbitrary zero-dimensional residual subschemes in a projective complete intersection over an infinite field. For a plane CI of degrees \(a\le b\), it gives
\[
 \dim (I_{E_\ell})_d-\dim (I_{\Gamma_\ell})_d
 =h^1(\mathbf P^2,\mathcal I_{R_\ell}(a+b-3-d)),\qquad d\ge0.
\]
Here the ideals are saturated homogeneous ideals in the residual Chow plane. In degree \(a\), the dimension of the additional possible containing forms beyond the actual CI degree-\(a\) space is exactly
\[
 m-\operatorname{rank}\big(H^0(\mathbf P^2,\mathcal O(b-3))
               \longrightarrow H^0(R_\ell,\mathcal O_{R_\ell}(b-3))\big).
\]
Thus if the residual scheme imposes independent conditions in degree \(b-3\), the endpoint scheme alone recovers the actual first surface restriction up to scalar for \(a<b\), or the actual pencil for \(a=b\). In degree \(b\), the analogous condition is independence in degree \(a-3\). These are direct applications of classical liaison, not assumptions about generic configurations or new universal constraints. For the known reduced \((4,4)\) case the residual points are collinear, so their degree-one evaluation rank is two and the endpoint alone leaves a two-dimensional quotient of additional quartics. In particular independence cannot be taken for granted even on the solved reduced locus.

The concrete next question is not general classification of punctual schemes. The actual \(E_\ell\) comes from one fixed local intersection at \(p_\infty\), by the varying homogeneous linear section \(sx_1-tx_0=0\) and the specified plane identification \(\Phi_\ell\); the residual schemes come from the same global pair. Compare their evaluation spaces, and the complementary-degree deficiencies above, as \(\ell\) varies. The other tangent-trisecant plane pencil gives the analogous comparison at \(p_0\). The source family has the prescribed bihomogeneous weight systems; arbitrary independently chosen plane CIs discard this constraint. First establish what the existing endpoint filtrations and weight-evaluation results say about these paired families, then decide whether they reveal useful spectral dependence. The single-fiber Hilbert-function theorem alone cannot recover the normal structures or imply \(h_1=0\). No new proof route is assumed to succeed; this comparison is motivated by the exact recovery question and the prior linkage work.

### The two longitudinal pencils and their endpoint multiplication pencils

The [opposite-endpoint interpolation systems](marked_chow_endpoint_incidence.md#1-two-sequences-of-projective-maps-supplied-by-contraction) already identify the two residual plane models for reduced configurations. Retain homogeneous coordinates throughout their comparison. The original evaluation and its reversed counterpart are
\[
 \Phi_0([s:t],[w:u:v])=[ws^4:ws^3t:ust^3:vt^4],\qquad
 \Phi_\infty([S:T],[W:U:V])=[VT^4:UST^3:WS^3T:WS^4].
\]
On the common interior their transition is
\[
 [W:U:V]=[u^4:wuv^2:wv^3],\qquad [S:T]=[vt:us].
\]
Direct substitution gives the same projective point (the four representatives of the reversed expression are those of the original multiplied by \(u^4v^3\)). The factor map is an involution on the interior and preserves the spectral mark \([U:V]=[u:v]\). Consequently the two actual residual scheme families on the common coordinate torus are the same embedded scheme, expressed in the two product models; the fibers are not generally identified at a single common longitudinal mark. For arbitrary thickenings the full transition is applied to the normal quotient, not merely to the reduced value of the spectral mark. In the local trivializations \(r_0=t/s,\ r_\infty=T/S\), the transition is \(r_0r_\infty=u/v\). Infinitesimally at fixed \(r_\infty\), the longitudinal displacement is \(d\log r_0=d\log(u/v)\). For an equation containing a component, its derivative in the longitudinal direction is zero on the component, so the first transverse derivatives in the two slice descriptions agree under the differential of the factor map, at corresponding longitudinal marks and up to the section trivializations. At higher normal orders the longitudinal variation of those derivatives also enters. This is why simply applying the opposite factor map to each fixed residual section is not sufficient for a moving repeated structure.

A concrete extension of the known reduced endpoint rank and ordinary norm descriptions uses the actual endpoint local algebras. Let \(Z\) be a proper homogeneous CI with entire translated cycle \(\sum n_i[C_i]\), and denote the completed local rings at the two endpoints by \(\mathcal A_0,\mathcal A_\infty\). In this genuinely local calculation use the uniformizers \(r_0=x_1/x_0\) and \(r_\infty=x_2/x_3\), respectively. Each ring is finite free of rank \(m=\sum n_i\) over the corresponding complete DVR \(k[[r_\epsilon]]\): the parameter has order one on each reduced branch, is a nonzerodivisor by CM purity, and the parameter multiplicity is the sum of the generic lengths by the associativity formula. Completeness gives finiteness and torsion-freeness gives freeness. On the reduced branches at \(p_0\), the other two coordinates \(x_2/x_0,x_3/x_0\) are \((u_i/w_i)r_0^3,(v_i/w_i)r_0^4\); at \(p_\infty\), \(x_1/x_3,x_0/x_3\) are \((w_i v_i^2/u_i^3)r_\infty^3,(w_i v_i^3/u_i^4)r_\infty^4\).

Write \(M_f\) for multiplication by \(f\) in the indicated rank-\(m\) ring. The endpoint schemes of the opposite and original plane pencils have local coordinate algebras
\[
 \mathcal A_0/(Sx_2/x_0-Tx_3/x_0),\qquad
 \mathcal A_\infty/(sx_1/x_3-tx_0/x_3).
\]
In particular their underlying modules are the cokernels of the *linear matrix pencils*
\[
 D_0(S,T)=S M_{x_2/x_0}-T M_{x_3/x_0},\quad
 D_\infty(s,t)=s M_{x_1/x_3}-t M_{x_0/x_3}.
\]
Here \(D_0,D_\infty\) are matrix pencils, not the ternary Chow coefficient blocks. The ordinary finite-algebra norm is determined by the generic cycle with multiplicities, because over the fraction field the local Artinian factors have residue fields \(k((r_\epsilon))\) (the reduced branch parameters have degree one) and multiplication is its scalar value plus nilpotent. Thus, with \(\mathcal H_Z(A,B)=\prod_i(v_iA-u_iB)^{n_i}\), we have the exact identities
\[
 \left(\prod_i w_i^{n_i}\right)\det D_0(S,T)
 =(-1)^m r_0^{3m}\mathcal H_Z(Tr_0,S),
\]
\[
 \left(\prod_i u_i^{4n_i}\right)\det D_\infty(s,t)
 =(-1)^m r_\infty^{3m}
       \left(\prod_i(w_i v_i^2)^{n_i}\right)\mathcal H_Z(tr_\infty,s).
\]
All mark and pencil coordinates remain homogeneous. Only the completed local parameters and trivializations of the original ambient line bundle are local. The identities are applications of the classical norm/trace of multiplication and multiplicity associativity, already used in [spectral boundary modulus](spectral_boundary_modulus.md#2-an-actual-carrier-relation-supplies-an-ordinary-norm) and [finite projection](fixed_surface_and_endpoint_algebras.md#4-the-plane-pencil-converts-every-admissible-pair-into-one-finite-cover). For any fixed pencil mark in the moving-plane interior the determinant has order \(3m\); its remaining factor is a unit in the DVR. Thus the length is independent of the mark, even though the quotient scheme need not be.

The determinant loses precisely the kind of information needed for the next comparison. For a fixed interior pencil mark the Smith factors of its multiplication matrix over the DVR have valuations \(e_1,\ldots,e_m\ge0\), with sum \(3m\); the endpoint algebra as a DVR module is \(\bigoplus_j k[[r_\epsilon]]/(r_\epsilon^{e_j})\). This describes the lengths of its truncations by \(r_\epsilon^\ell\) as \(\sum_j\min(e_j,\ell)\). The determinant of the specified matrix pencil retains the spectral form, but the determinant ideal at a single fixed mark does not even retain its unit factor. Nor do the Smith factors determine the embedded endpoint algebra or its plane Hilbert function. To use the classical liaison comparison one needs the embedded evaluation spaces, not just module lengths. This isolates a concrete distinction between the information supplied by the cycle and the information needed from the actual local rings. The two endpoint matrix pencils are tied by the same global pair and the above transition on the common residual open; no assertion that their arbitrary local bases, Smith factors, or endpoint schemes are canonically identified is made.

The next worthwhile probe is to understand which parts of the endpoint multiplication-pencil filtrations enter the complementary-degree evaluation spaces in the preceding liaison identity, and how the same two global sections restrict that variation at both ends. For this purpose retain the embedded algebra and the images of the three plane coordinates, not only the determinants or normal form over the DVR. This is a bounded continuation of the reconstruction question, not a new claim about universal moment vanishing. The homogeneous transition is the earlier reduced opposite-endpoint map written on the actual common interior; the norm formulas above require independent review as a reformulation of standard finite-algebra facts.

### Crossed endpoint plane filtrations

See [crossed endpoint plane filtrations and recovery of the global source](chow_endpoint_plane_filtrations.md). The next comparison is now concrete: the length-\(m\) parameter section at each endpoint is the residual special fiber in the *opposite* pencil. Classical plane liaison couples its plane-degree evaluation spaces to the length-\(3m\) section at the other endpoint. Full rank in complementary degree \(b-3\) suffices for the moving opposite endpoint sections to recover the actual global degree-\(a\) generator space. This is a sufficient recovery criterion, not a universal rank assertion. The proof retains the actual projective plane bundle at the special marks, where the Chow-plane identifications degenerate. Independent review of this application remains outstanding.

### Outcome and research stopping point

The [complete conversation coverage map](chow_homogeneous_endpoint_conversation_coverage.md) preserves the intermediate developments and the user's final decision. The [crossed plane filtrations](chow_endpoint_plane_filtrations.md) give exact one- and two-endpoint recovery comparisons. The [spectral module and cores account](chow_endpoint_spectral_module_and_cores.md) identifies the universal spectral conductor, the embedded endpoint conditions, and the global dualizing-frame comparison. The latter reduces to adjunction; the logarithmic descent criterion returns to the existing separate-residue condition. **This route is parked**: do not continue conductor bounds or splitting calculations absent a new mechanism linking the actual equations to separate residue vanishing. Retain these results as resources for the Chow realization and forgetful-map geometry. Applications remain pending independent review.

## Available tool: restrictions of the two actual surfaces on the quadric pencil

Write \(A=x_1x_2,\ B=x_0x_3,\ Q_{[u:v]}=V(vA-uB)\). In this section \(Q_q\) abbreviates that homogeneous carrier with \(q=u/v\) on the interior. Keep the same actual equations \(F_a,G_b\) as \([u:v]\) varies, rather than choosing arbitrary pairs of divisors on each quadric. For a nonspectral \(q\ne0,\infty\), the two restricted divisors of types \((a,a),(b,b)\) meet properly only at \(p_0,p_\infty\), each of length \(4m=ab\): on each normalized quartic \(B\) has order four at each endpoint, and the proper Cartier intersection formula includes the fundamental-cycle multiplicities. For a spectral \(q\), the common curve components on \(Q_q\) are precisely the translated support on that quadric (provided neither restriction is identically zero). Use homogeneous Segre coordinates \([a_0:a_1],[b_0:b_1]\) on \(Q_{[u:v]}\), with image \([a_0b_0:a_1b_0:u a_0b_1:v a_1b_1]\). For a factor on this carrier, \(u_i v=v_i u\), its curve equation is \(w_i u\,a_0^3b_1-u_i a_1^3b_0=0\), of type \((3,1)\). Their common divisor may be factored out of the two restrictions; its multiplicity is not in general the original CI generic length, which also depends on the normal direction to \(Q_q\). If the common divisor has type \((3h,h)\), the residual divisors have types \((a-3h,a-h),(b-3h,b-h)\) and proper intersection number \(2ab-4h(a+b)+6h^2\). This is just the standard divisor subtraction on a smooth quadric (compare Fulton, *Intersection Theory*, §9.2); residual points on the common divisor and at endpoints cannot be discarded. See [existing common-quadric comparison](transverse_chow_product_models.md#common-coordinate-planes-and-what-line-data-does-not-see).

The spectral polynomial defines a degree-\(2m\) hypersurface \(D=V(\mathcal H_Z(A,B))\) containing the actual CI **scheme**: at a generic component of length \(n_i\), its quadric equation belongs to the maximal ideal of an Artinian local algebra of length \(n_i\), hence its \(n_i\)-th power vanishes. Purity of the CI extends the generic vanishing globally. This is the established spectral membership from the [proof boundary](universal_first_moment_proof_boundary.md). It gives a natural scheme of carrier quadrics, including repetitions, on which to retain the two actual restricted sections.

For a partial list of spectral occurrences put \(D_r=V(P_r)\), \(P_r=\prod_{j=1}^r(v_j A-u_j B)\). Adding \(Q_q\) gives the exact sequence
\[
 0\longrightarrow\mathcal O_{Q_q}(d-2r)
 \xrightarrow{\cdot P_r}\mathcal O_{D_r+Q_q}(d)
 \longrightarrow\mathcal O_{D_r}(d)\longrightarrow0 .
\]
Here the left map is multiplication modulo \(P_r(vA-uB)\), not restriction of \(P_r\) to \(Q_q\). This follows from the factorization of the hypersurface equation and holds also when \(Q_q\) is a repeated component. The map on global sections is surjective (lift from \(\mathbf P^3\) using its intermediate line-bundle cohomology). For a new distinct spectral value the difference between two extensions, viewed on \(Q_q\), is
\[
 v^r P_r|_{Q_q}\,h=\left(\prod_{j\le r}(v_j u-u_j v)\right) B^r h,
 \qquad h\in H^0(Q_q,\mathcal O_{Q_q}(d-2r)).
\]
The scalar \(v^r\) is nonzero on the smooth-carrier interior. Thus adding a quadric does not give a free choice of the restrictions of the actual equations: their difference must vanish to order \(r\) on the fixed boundary \(B|_{Q_q}=0\). If \(q\) is repeated the correction is instead in the nilpotent normal layer of the thick quadric and must be retained there, not read from its restriction to the reduced quadric. Apply this simultaneously for \(d=a,b\). This is the hypersurface restriction sequence, giving an inductive source-space companion to deletion of a spectral factor. In particular when \(2r>d\) a section on the union has at most one homogeneous degree-\(d\) lift. The useful question is how common quartic factors of the restricted pairs and the endpoint gluing constrain these extensions, rather than whether the smaller deleted arrangement is itself a CI.

This does not by itself force the first coefficient to vanish: the missing result is a compatibility theorem relating the common divisors (and their normal-layer data) on the spectral quadrics to the same two global sections and their endpoint behavior. The previously established [ordinary carrier norm](spectral_boundary_modulus.md#2-an-actual-carrier-relation-supplies-an-ordinary-norm) and [actual first-jet formula](universal_first_moment_proof_boundary.md#stronger-first-jet-refinement-from-the-intrinsic-geometry-november-22) already identify the required first-order trace cancellation. The purpose of the inductive restriction is to give that cancellation a geometric explanation, not to calculate the trace again. No new universal vanishing is claimed. The comparison and the usefulness of the restriction sequence for the active problem remain to be reviewed.

## Collision geometry and the exact remaining question

The [Gelfand–MacPherson and projected-collision comparison](chow_projection_collision_transfer.md) identifies the spectral map with a marked Grassmannian contraction on the projective quotient, and explains why full FM does not resolve spectral-only collisions. The affine mean splits off a translation factor from the full FM space, so the ambient centered locus is smooth and is the closure of centered distinct configurations there. This isolates the actual realization question from the ambient extension of the moment condition. If projected collision directions are needed, retain the simultaneous graph of the projected FM map; its extra information is distinct from full-point collision directions. The same phenomenon yields a candidate negative answer to the CGK/Grassmannian natural isomorphism question.

Use the product \(S^m\) for ordered factors and the FM construction on a smooth model of \(S\) when relative collision directions or scales are relevant. Over distinct retained interior points, the FM forgetful fiber is the blowup of the surface at those points. If the permitted spectral line passes through a retained point \(R_i\), its strict transform meets the exceptional \(\mathbf P(T_{R_i}S)\) in the direction \(\mathbf P(\ker dq_{R_i})\) (on this smooth projection open). The total inverse image of this *fixed-fiber* line also contains the exceptional curve. Do not identify the strict transform of the fixed-fiber line with the restriction of the global closure of the varying centered locus, or presume the entire exceptional curve is attainable by actual CI degenerations. Compare the [FM section discussion](marked_chow_configuration_boundary.md#diagonal-sections-and-first-moment-completion) and the original [Fulton–MacPherson construction](https://annals.math.princeton.edu/1994/139-1/p06).

The purpose of studying FM is to understand how geometry known for distinct translates extends to collisions, not simply to resolve diagonals for their own sake. The relevant spaces include the actual CI parameter space, its marked Chow image, and the reduced-arrangement closure in a suitable collision model. Study their maps and fibers and which embedded data can be recovered from relative position data. A closed centered condition on the reduced arrangement locus already persists at its finite spectral limits; FM can explain that boundary geometry but cannot by itself extend the known vanishing to arbitrary repeated-cycle realizations. In particular distinct curves with a shared spectral root are not a diagonal of the full Chow product.

The precise remaining question is whether the image of **every actual proper homogeneous CI** with entire translated fundamental cycle belongs to the centered spectral hyperplane. Reduced CIs and their Chow limits already satisfy it; several other repeated-cycle cases are established in the [proof boundary](universal_first_moment_proof_boundary.md). What is missing is a general connection between arbitrary embedded CI realizations of repeated cycles and the centered condition (or a counterexample). It is neither necessary nor currently justified to assert that every repeated CI is a limit of reduced translated CIs. The product/forgetful/FM comparison should identify what extends, what additional compatibility is needed, and what lies outside that closure. Investigate the actual spectral images and full Chow fibers at fixed bidegree using existing geometry before inventing new equations or pursuing special partitions. Examples can reveal this geometry and guide the theory.
