# Classical Chow restriction, spectral completion and collision geometry

**Scope.** Characteristic zero; cycles of translated smooth quartics with total multiplicity \(m\). This note organizes the established restriction, interpolation and moment formulas into the current moduli program. The interpretation of the FM fiber is scoped to distinct retained interior markings. See the [proof boundary](universal_first_moment_proof_boundary.md) for actual CI coverage.

## From the classical Chow form to the spectral polynomial

Write \(R_Z=\prod_i R_{C_i}^{n_i}\), \(\sum n_i=m\), a degree-\(4m\) section of \(\mathcal O_{\operatorname{Gr}(2,4)}(4m)\). The auxiliary parametrization \(C_i=[s^4:s^3t:u_i st^3:v_i t^4]\) identifies the existing family; it is not a separate coordinate model.

Choose the skew axes \(L=\langle e_0,e_1\rangle\), \(L'=\langle e_2,e_3\rangle\). Their joining lines form the Segre surface \(\Sigma=L\times L'\) in the Grassmannian; \(\mathcal O(1)|_\Sigma=\mathcal O(1,1)\). For a line joining \([a:b]\) and \([c:d]\), the two plane equations restrict on \(C_i\) to \(s^3(at-bs)\) and \(t^3(cv_it-du_is)\). The binary resultant gives
\[
 R_{C_i}|_\Sigma\doteq (bc)^3(bc-q_iad),\qquad q_i=u_i/v_i .
\]
The degree-three endpoint contributions are the fixed base divisors of the two projections. The lines through \(e_0\) (\(b=0\)) and \(e_3\) (\(c=0\)) form fixed divisors in \(\Sigma\) with multiplicity three in this restriction, not generic intersection length three for an individual joining line. After removing the base divisors both projections from the quartic have degree one; the moving graph of incidence is a projectivity. This is the reason to choose these axes. The other complementary pairs give different moving degrees, including the degree-three map onto the same spectral graph for \(02|13\). See [the product-model derivation](transverse_chow_product_models.md#relative-projectivities-and-moving-joining-line-surfaces).

Normalizing the moving factor on the interior gives
\[
 R_Z|_\Sigma\doteq (bc)^{3m}H_Z(bc,ad),\qquad
 H_Z(A,B)=\prod_i(A-q_i B)^{n_i}.
\]
The classical form has degree \(4m\) in six Plücker coordinates modulo the Plücker relation; its restriction has bidegree \((4m,4m)\); the binary spectral form has degree \(m\). The spectral polynomial can be the central working object because it is derived from the classical Chow form, not because it is an independent choice of coordinates.

## The intermediate plane zero-cycle Chow form

Fix \(P=[1:1:0:0]\in L\), and \(\Pi=\langle P,L'\rangle=V(x_1-x_0)\). Since the plane equation pulls back to \(s^3(t-s)\), its intersection divisor on each \(C_i\) is \(3[e_3]+[P_i]\), with \(P_i=[1:1:u_i:v_i]\). In homogeneous plane coordinates \([x_0:x_2:x_3]\), the Chow form of the residual zero-cycle is
\[
 \mathcal C_Z(X,Y,W)=\prod_i(X+u_iY+v_iW)^{n_i}.
\]
Indeed restriction of \(R_Z\) to lines in \(\Pi\) is the Chow form of the proper plane-section cycle, up to scalar, with fixed factor \(W^{3m}\) for \(e_3\); removing it gives \(\mathcal C_Z\). This realizes the [existing paired coefficient polynomial](chow_arrangement_moments.md#the-homogeneous-transverse-chow-form-as-a-section-norm) as a classical zero-cycle Chow form. Each \(P_i\) recovers exactly one translated quartic, including multiplicity of its Chow factor. Thus this plane section, on the given family, loses no cycle information. It does not recover arbitrary embedded CI structures.

The pencil of lines in \(\Pi\) through \(P\) is \(X=0\) in the dual plane. Projection from \(P\) onto \(L'\) maps \(P_i\) to \([u_i:v_i]\), and
\[
 H_Z(A,B)=\frac{\mathcal C_Z(0,-B,A)}{\prod_i v_i^{n_i}}.
\]
A spectral root describes an incident joining-line projectivity or, equivalently, the quadric \(Q_q=V(x_1x_2-qx_0x_3)\) containing the quartic. In particular \(H_Z(x_1x_2,x_0x_3)\) describes the corresponding weighted union in this quadric pencil. Different curves can have the same root: the fiber of the projection from \(P\) is a line with the disallowed points removed. The spectral roots specify carrier quadrics, not individual quartics. The ternary form recovers their pairing; the existing [paired interpolation theorem](spectral_interpolation_and_polar_saturation.md#2-kh-is-a-partial-fraction-interpolation-function) also recovers each curve from \(H\) and one degree-\((m-1)\) polynomial when the spectral values distinguish the support. Higher information is required at spectral collisions of distinct curves.

This plane realization identifies the interior single-factor space with an open of \(\Pi\). It does not identify the entire normalized orbit Chow surface with \(\Pi\); its boundary and refinements must be kept distinct.

## Centroid and completion

In the plane chart \(x_3=1\), the residual points have coordinates \((1/v_i,q_i)\). Their weighted affine centroid is
\[
 \bar P=\left(m^{-1}\sum_i n_i/v_i,\ m^{-1}\sum_i n_i q_i\right).
\]
Thus \(M_1=0\) means the centroid lies on the distinguished line \(x_2=0\) of this affine plane. Equivalently the spectral divisor minus \(m[0]\) is trivial in the [generalized Jacobian with modulus \(2\infty\)](spectral_boundary_modulus.md#1-depression-is-a-first-order-boundary-trivialization). These are interpretations of the same distinguished coefficient, not consequences of translating the origin arbitrarily.

For ordered occurrences, forgetting the last root in the finite spectral product has a unique centered completion \(q_m=-\sum_{i<m}q_i\), with the admissibility conditions in [diagonal sections and first-moment completion](marked_chow_configuration_boundary.md#diagonal-sections-and-first-moment-completion). If UM1 holds, every actual CI completion must lie over that unique spectral value. It does **not** assert uniqueness or existence of a completing quartic or actual CI. On the full Chow product the permitted completions are points on the corresponding residual-plane line through \(P\), restricted to the allowed open. In particular this line is absent from the interior if the prescribed spectral value is zero. On the unordered polynomial side the addition of a single spectral factor is uniquely specified by the coefficient of the retained monic polynomial. This is different from forgetting the spectral origin.

The research intuition is that CI realization imposes relations on the roots and hence the elementary symmetric coefficients, possibly also on the paired information. UM1 is one distinguished proposed relation, not an assertion that further universal spectral-only equations exist. Fixed bidegree matters: the [quartic realization classification](../../results/quartic_chow_pencil_classification.md) and [complete low-degree spectral images](chow_realization_moment_separation.md#13-complete-quadric-spectrum-projections-in-degrees-34-and-44) show that in \((4,4)\) every depressed quartic with nonzero constant occurs on the invariant locus, although paired realizability is more restrictive. Thus even a full spectral image may fail to distinguish the actual realization locus in the richer Chow space.

## Quotienting simultaneous symmetry

On the translated-family interior the effective diagonal projectivity group of the family is a two-dimensional torus acting simply transitively on individual Chow factors. Its simultaneous action on the marked product preserves actual CI realization, repetitions and the forgetful maps. The residual-plane affine chart \((p,q)=(1/v,u/v)\) makes its action independent scaling of \(p,q\); for instance \(\operatorname{diag}(1,1,\alpha,\beta)\) sends \(p\mapsto p/\beta,\ q\mapsto(\alpha/\beta)q\). This is an action on the Chow coordinates, not a second coordinate language. In the spectral product only the common \(q\)-scaling remains, a one-dimensional action. Consequently the full two-dimensional small diagonal of translated factors and the one-dimensional spectral small diagonal both become single points in their respective interior quotients. The marked interior quotients have dimensions \(2m-2\) and \(m-1\).

The moment is a semi-invariant of weight one for common spectral scaling. Its zero condition survives quotienting, while arbitrary translation of the roots would change the distinguished origin and is not a symmetry of this condition. A marked slice normalizes one selected factor to the original quartic (or one spectral root to 1). This does not impose a permanent distinguished component: use the intrinsic diagonal quotient, and change slices when forgetting the reference label. The map between the quotient products still commutes with label deletion and projection. For a nonempty retained configuration the unique centered spectral completion remains well defined up to the same scaling. On the unordered spectral interior the quotient can also be expressed in the coefficients \(e_j\) with weights \(j\), as the open \(e_m\ne0\) in \(\mathbf P(1,2,\ldots,m)\); centeredness is \(e_1=0\). The full diagonal maps to the class of the binomial coefficient vector of \((A-B)^m\), outside that hyperplane in characteristic zero.

The action lifts to the FM blowups, because it preserves all diagonals. Over the interior single-factor space the marked action stays free even on collision fibers (use the blowdown and normalize one label). Thus the quotient of the full interior FM model has the same relative collision fibers, including \(T_{2,m}\) over the normalized small diagonal. On that diagonal \(M_1=mq\ne0\), so its entire inverse image is disjoint from the centered locus; the FM boundary does not create a centered limit over an interior small diagonal. This observation concerns the ambient configuration geometry and the closure of centered distinct CIs, not arbitrary actual repeated CIs. On the toric boundary the action need not be free; the choice of projective quotient/compactification remains to be studied. The quotient by common scaling must not be confused with the additive translation splitting of the affine centered locus.

## Forgetting factors and the already-established first-jet bridge

For a marked occurrence \(i\), deletion gives the full classical Chow factorization \(R_Z=R_{C_i}R_{Z-i}\), the analogous ternary factorization, and the normalized spectral identity
\[
 H_m=(A-q_iB)H_{m-1},\qquad
 e_j^{(m)}=e_j^{(m-1)}+q_i e_{j-1}^{(m-1)}.
\]
In particular \(M_1^{(m)}=M_1^{(m-1)}+q_i\). This holds at repeated factors and pulls back to the marked FM spaces by the compatible blowdown maps. It is origin-preserving deletion, not recentered deletion. On unordered configurations use the marked add/delete-one correspondence. It does not define a deletion operation on actual homogeneous CI generators or their jets.

The [full Chow-polytope rigidity theorem](../../results/chow_polytope_rigidity.md) identifies \(P_Z=mP_C\) with the entire translated-quartic cycle class. For **every actual characteristic-zero CI in this class**, not just invariant or reduced ones, the independently reconstructed [spectral–Jacobian first-jet bridge](spectral_jacobian_first_jet_bridge.md#4-the-first-moment-is-a-perfect-residue-pairing-of-first-jets) already establishes the following. Put \(A=x_1x_2,B=x_0x_3\) and \(M_{ij}=F_iG_j-F_jG_i\). The full translated-cycle condition gives
\[
 A M_{12}-2B M_{03}\in(F,G),\qquad
 \operatorname{Tr}_{S/(F,G)/k[x_0,x_3]}(A)=4B M_1.
\]
On the disjoint line \(L=V(x_0,x_3)\), write \(F=f_0+x_0p+x_3q+O(I_L^2)\), \(G=g_0+x_0r+x_3s+O(I_L^2)\). Then the relative trace/residue formula and base change give
\[
 2M_1=\operatorname{Res}_{f_0,g_0}(ps-qr)=\Omega(v_0,v_3).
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
Here the known balanced splitting is characteristic zero; the degree-six tangent-to-quadric normal follows from self-intersection of the \((1,3)\)-curve. The pencil coordinate \(A/B-q_i\) is a local defining function for \(Q_i\) at the generic point, and is one transverse parameter. A second transverse parameter, cutting the quartic within \(Q_i\), is needed. Even at length two the two local CI ideals \((\alpha,\beta^2)\) and \((\alpha^2,\beta)\), for \(\alpha=A/B-q_i\) and a complementary local parameter \(\beta\), have identical cycle but differ as to whether the thickening stays on the quadric or extends normally across it. These are local illustrations, not assertions of globally realizable CIs. The full paired cycle locates the reduced curves but does not determine these local quotients.

Given the embedded generic normal quotients, the degree-\(d\) surface space is the kernel of the simultaneous maps of degree-\(d\) homogeneous forms to those quotients, in local trivializations of \(\mathcal O(d)\). The constraints are linear for fixed quotients; their matrices vary with the arrangement and normal structures. If this ideal is a homogeneous CI, its minimal generators are recovered from its graded pieces (for \(a<b\), the first line \(I_{Z,a}\), then the line \(I_{Z,b}/S_{b-a}I_{Z,a}\); for \(a=b\), the degree-\(a\) plane). This is not a claim that all generic embedded quotient choices give a CI.

Distinguish the above support-normal neighborhoods from the disjoint-line jets of the actual equations. The [established finite source-depth theorem](fixed_surface_and_endpoint_algebras.md#the-whole-characteristic-tower-has-finite-source-depth) gives a precise converse direction from these jets to the spectral coefficients. For the finite free CI projection over \(k[z,w]\), multiplication by \(A=xy\) has characteristic polynomial
\[
 \chi_{A}(T)=H_Z(T,zw)^4.
\]
Its eigenvalues are \(q_i zw\), each with multiplicity \(4n_i\), so it retains no Jordan information. The coefficient of degree \(j\) below the leading term is determined by the first \(2j\) base-normal layers of \(F,G\) along \(L=V(z,w)\). In characteristic zero one can recursively extract the \(j\)-th coefficient of \(H_Z\) from the first \(j\) coefficients of its fourth power, so these same \(2j\) layers suffice to determine \(e_j(q)\) (divide the homogeneous coefficient by \((zw)^j\)). The existing spectral--Jacobian bridge improves this for \(j=1\): on the full translated-cycle class just the first normal layers, via the alternating residue pairing, determine \(M_1\). In the reverse direction the \(e_j\)'s determine only the characteristic coefficients, not the source layers themselves or the generic embedded normal algebras. Understanding the geometry of this information loss and of the simultaneous surface-space kernels is the present goal; no new proof of moment vanishing or conjectural jet-depth improvement is proposed.

## Available tool: restrictions of the two actual surfaces on the quadric pencil

Write \(A=x_1x_2,\ B=x_0x_3,\ Q_q=V(A-qB)\). Keep the same actual equations \(F_a,G_b\) as \(q\) varies, rather than choosing arbitrary pairs of divisors on each quadric. For a nonspectral \(q\ne0,\infty\), the two restricted divisors of types \((a,a),(b,b)\) meet properly only at \(p_0,p_\infty\), each of length \(4m=ab\): on each normalized quartic \(B\) has order four at each endpoint, and the proper Cartier intersection formula includes the fundamental-cycle multiplicities. For a spectral \(q\), the common curve components on \(Q_q\) are precisely the translated support on that quadric (provided neither restriction is identically zero). In the Segre chart \(x_0=1,\ x_1=t,\ x_2=w,\ x_3=tw/q\), each has equation \(w=u_i t^3\), of type \((3,1)\) with this ordering of factors. Their common divisor may be factored out of the two restrictions; its multiplicity is not in general the original CI generic length, which also depends on the normal direction to \(Q_q\). If the common divisor has type \((3h,h)\), the residual divisors have types \((a-3h,a-h),(b-3h,b-h)\) and proper intersection number \(2ab-4h(a+b)+6h^2\). This is just the standard divisor subtraction on a smooth quadric (compare Fulton, *Intersection Theory*, §9.2); residual points on the common divisor and at endpoints cannot be discarded. See [existing common-quadric comparison](transverse_chow_product_models.md#common-coordinate-planes-and-what-line-data-does-not-see).

The spectral polynomial defines a degree-\(2m\) hypersurface \(D=V(H_Z(A,B))\) containing the actual CI **scheme**: at a generic component of length \(n_i\), its quadric equation belongs to the maximal ideal of an Artinian local algebra of length \(n_i\), hence its \(n_i\)-th power vanishes. Purity of the CI extends the generic vanishing globally. This is the established spectral membership from the [proof boundary](universal_first_moment_proof_boundary.md). It gives a natural scheme of carrier quadrics, including repetitions, on which to retain the two actual restricted sections.

For a partial list of spectral occurrences put \(D_r=V(P_r)\), \(P_r=\prod_{j=1}^r(A-q_j B)\). Adding \(Q_q\) gives the exact sequence
\[
 0\longrightarrow\mathcal O_{Q_q}(d-2r)
 \xrightarrow{\cdot P_r}\mathcal O_{D_r+Q_q}(d)
 \longrightarrow\mathcal O_{D_r}(d)\longrightarrow0 .
\]
Here the left map is multiplication modulo \(P_r(A-qB)\), not restriction of \(P_r\) to \(Q_q\). This follows from the factorization of the hypersurface equation and holds also when \(Q_q\) is a repeated component. The map on global sections is surjective (lift from \(\mathbf P^3\) using its intermediate line-bundle cohomology). For a new distinct spectral value the difference between two extensions, viewed on \(Q_q\), is
\[
 P_r|_{Q_q}\,h=\left(\prod_{j\le r}(q-q_j)\right) B^r h,
 \qquad h\in H^0(Q_q,\mathcal O_{Q_q}(d-2r)).
\]
Thus adding a quadric does not give a free choice of the restrictions of the actual equations: their difference must vanish to order \(r\) on the fixed boundary \(B|_{Q_q}=0\). If \(q\) is repeated the correction is instead in the nilpotent normal layer of the thick quadric and must be retained there, not read from its restriction to the reduced quadric. Apply this simultaneously for \(d=a,b\). This is the hypersurface restriction sequence, giving an inductive source-space companion to deletion of a spectral factor. In particular when \(2r>d\) a section on the union has at most one homogeneous degree-\(d\) lift. The useful question is how common quartic factors of the restricted pairs and the endpoint gluing constrain these extensions, rather than whether the smaller deleted arrangement is itself a CI.

This does not by itself force the first coefficient to vanish: the missing result is a compatibility theorem relating the common divisors (and their normal-layer data) on the spectral quadrics to the same two global sections and their endpoint behavior. The previously established [ordinary carrier norm](spectral_boundary_modulus.md#2-an-actual-carrier-relation-supplies-an-ordinary-norm) and [actual first-jet formula](universal_first_moment_proof_boundary.md#stronger-first-jet-refinement-from-the-intrinsic-geometry-november-22) already identify the required first-order trace cancellation. The purpose of the inductive restriction is to give that cancellation a geometric explanation, not to calculate the trace again. No new universal vanishing is claimed. The comparison and the usefulness of the restriction sequence for the active problem remain to be reviewed.

## Collision geometry and the exact remaining question

The [Gelfand–MacPherson and projected-collision comparison](chow_projection_collision_transfer.md) identifies the spectral map with a marked Grassmannian contraction on the projective quotient, and explains why full FM does not resolve spectral-only collisions. The affine mean splits off a translation factor from the full FM space, so the ambient centered locus is smooth and is the closure of centered distinct configurations there. This isolates the actual realization question from the ambient extension of the moment condition. If projected collision directions are needed, retain the simultaneous graph of the projected FM map; its extra information is distinct from full-point collision directions. The same phenomenon yields a candidate negative answer to the CGK/Grassmannian natural isomorphism question.

Use the product \(S^m\) for ordered factors and the FM construction on a smooth model of \(S\) when relative collision directions or scales are relevant. Over distinct retained interior points, the FM forgetful fiber is the blowup of the surface at those points. If the permitted spectral line passes through a retained point \(R_i\), its strict transform meets the exceptional \(\mathbf P(T_{R_i}S)\) in the direction \(\mathbf P(\ker dq_{R_i})\) (on this smooth projection open). The total inverse image of this *fixed-fiber* line also contains the exceptional curve. Do not identify the strict transform of the fixed-fiber line with the restriction of the global closure of the varying centered locus, or presume the entire exceptional curve is attainable by actual CI degenerations. Compare the [FM section discussion](marked_chow_configuration_boundary.md#diagonal-sections-and-first-moment-completion) and the original [Fulton–MacPherson construction](https://annals.math.princeton.edu/1994/139-1/p06).

The purpose of studying FM is to understand how geometry known for distinct translates extends to collisions, not simply to resolve diagonals for their own sake. The relevant spaces include the actual CI parameter space, its marked Chow image, and the reduced-arrangement closure in a suitable collision model. Study their maps and fibers and which embedded data can be recovered from relative position data. A closed centered condition on the reduced arrangement locus already persists at its finite spectral limits; FM can explain that boundary geometry but cannot by itself extend the known vanishing to arbitrary repeated-cycle realizations. In particular distinct curves with a shared spectral root are not a diagonal of the full Chow product.

The precise remaining question is whether the image of **every actual proper homogeneous CI** with entire translated fundamental cycle belongs to the centered spectral hyperplane. Reduced CIs and their Chow limits already satisfy it; several other repeated-cycle cases are established in the [proof boundary](universal_first_moment_proof_boundary.md). What is missing is a general connection between arbitrary embedded CI realizations of repeated cycles and the centered condition (or a counterexample). It is neither necessary nor currently justified to assert that every repeated CI is a limit of reduced translated CIs. The product/forgetful/FM comparison should identify what extends, what additional compatibility is needed, and what lies outside that closure. Investigate the actual spectral images and full Chow fibers at fixed bidegree using existing geometry before inventing new equations or pursuing special partitions. Examples can reveal this geometry and guide the theory.
