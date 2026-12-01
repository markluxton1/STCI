# Spectral sheaf presentation and the cores of the endpoint ideals

The [finite graph on the cusp carrier](finite_graph_cusp_trace.md)
specializes the finite-modification comparison to an explicit order
\(A[s^2,s^3]\subset A[s]\). Its nonflat power-family calculation
proves trace descent through nilpotent directions, but supplies no
general dualizing-frame cancellation. The parked source implication
below remains open. The separate
[spectral-representative geometry](spectral_carrier_genus_and_limits.md)
retains the embedded point created when pure closure fails to commute
with a flat approach to the balanced locus.

**Scope.** Actual proper homogeneous CI \(Z=V(F_a,G_b)\) in characteristic zero with entire cycle \(\sum_i n_i[C_i]\), \(a\le b\), \(ab=4m\). This continues the [simultaneous-blowup liaison comparison](chow_endpoint_plane_filtrations.md#7-simultaneous-blowup-one-liaison-problem-for-both-endpoints). Retain homogeneous Chow factors \([w_i:u_i:v_i]\), spectral marks \([u_i:v_i]\), and both simultaneous symmetry actions. Local trivializations are used only for local ring and conductor statements. The independently reconstructed applications of the classical inputs are identified in the review scope below.

## 1. The relative Sylvester module and its spectral quotient

Let \(X\) be the joining-line bundle over \(B=\mathbf P^1_{[s:t]}\times\mathbf P^1_{[S:T]}\), with projection \(\pi\), hyperplane class \(H\), and base classes \(P,Q\). Use the homogeneous bundle coordinates
\[
 [x_0:x_1:x_2:x_3]=[sh:th:Tk:Sk],
 \qquad h\in H^0(X,\mathcal O(H-P)),\quad
 k\in H^0(X,\mathcal O(H-Q)).
\]
The two pullbacks of the actual equations are
\[
 \widetilde F=\sum_{j=0}^a h^{a-j}k^j F_j(s,t;S,T),\qquad
 \widetilde G=\sum_{j=0}^b h^{b-j}k^j G_j(s,t;S,T),
\]
where the coefficient blocks have bidegrees \((a-j,j)\) and \((b-j,j)\), respectively. This decomposition is by complementary coordinate pairs, not by longitudinal weight. Each block is precisely the corresponding bihomogeneous part of an original homogeneous form: arbitrary sections of these prescribed bidegrees give such forms.

Put \(\mathcal E_n=\pi_*\mathcal O_X(nH)=\bigoplus_{j=0}^n\mathcal O_B(n-j,j)\) for \(n\ge0\). As before let \(\Gamma_X=V_X(\widetilde F,\widetilde G)\), the full pullback CI, and \(W\) its strict transform. Both are finite over \(B\): each reduced support curve is either a graph in the base or a vertical exceptional section over a coordinate line in the base, and no joining line is a support component. The relative Koszul sequence twisted by \(nH\), \(n=a+b-1\), has first term \(\mathcal O_X(-H)\) which is acyclic relative to \(B\). Hence it gives the square presentation
\[
 0\to\mathcal E_{b-1}\oplus\mathcal E_{a-1}
 \xrightarrow{(\widetilde F,\widetilde G)}
 \mathcal E_{a+b-1}\to\mathcal M\to0,\qquad
 \mathcal M=\pi_*\mathcal O_{\Gamma_X}((a+b-1)H).
\]
This is the known Sylvester presentation, a special case of the distinction between a Chow complex and its determinant in [Eisenbud--Schreyer, Resultants and Chow forms via exterior syzygies](https://arxiv.org/abs/math/0111040), and of the [existing prescribed Sylvester bundles](../equations/chow_bundle_maps.md#the-prescribed-sylvester-bundles-already-retain-the-equations). Its determinant is a section of \(\mathcal O_B(ab,ab)\); the established [joining-line restriction](chow_section_spectral_geometry.md#from-the-classical-chow-form-to-the-spectral-polynomial) gives, up to scalar,
\[
 (tT)^{3m}\mathcal H_Z(tT,sS).
\]
The fixed divisors \(t=0,T=0\) support the exceptional components, each with generic length \(3m\). Purity of \(\Gamma_X\) implies that \(\mathcal M\) has no zero-dimensional subsheaf, since it is finite pushforward of an invertible sheaf on a pure curve. At each generic point of a fixed divisor, multiplication by \((tT)^{3m}\) kills the exceptional-primary summand. It is injective on the strict-transform quotient because \(W\) has no associated component in the fixed divisors. Therefore the actual residual sheaf is
\[
 \mathcal M_{a+b-1}^W=
 \mathcal M/\ker\big(\mathcal M\xrightarrow{(tT)^{3m}}\mathcal M(3m,3m)\big)
 = f_*\mathcal O_W((a+b-1)H),
\]
where \(f:W\to B\) denotes the restriction of \(\pi\). The assertion follows also directly by primary contraction in the total-transform ideal. This is the sheaf-level operation corresponding to removing the fixed factors from the determinant; it is not division of a matrix by their product. The quotient is annihilated by \(\mathcal H_Z(tT,sS)\).

The same presentations work for all \(n\ge a+b-1\) with the left Koszul term \(\mathcal E_{n-a-b}\) retained when \(n\ge a+b\) and zero when \(n=a+b-1\). Multiplication by \(h,k\) induces homogeneous maps between these twists, including after the fixed-support kernel is removed. For lower twists use the exact relative coordinate Koszul sequence on \(W\):
\[
 0\to\mathcal M_n^W\to
 \mathcal M_{n+1}^W(-1,0)\oplus\mathcal M_{n+1}^W(0,-1)
 \to \mathcal M_{n+2}^W(-1,-1)\to0,
 \qquad \mathcal M_n^W=f_*\mathcal O_W(nH).
\]
The two maps are multiplication by \(h,k\) and their signed Koszul companion. They are exact because \(h,k\) never vanish simultaneously on \(X\), and \(f\) is finite. Thus all twists, including the one for joint recovery, can be recovered from the high-twist Sylvester modules *with their multiplication maps*. The desired cohomology is \(H^1(B,\mathcal M_{b-2}^W(-1,-1))\). This gives a presentation in terms of the actual two equations, not a claim that the determinant alone specifies these modules.

## 2. The relevant classical theory is the core of an ideal

Let \(\mathcal A_\epsilon\) be the completed local ring of the actual CI at either endpoint. It is a one-dimensional CM (indeed Gorenstein) ring with coefficient field \(k\). Let \(\mathfrak j_\epsilon\) be the restriction of the ideal sheaf of the distinguished tangent trisecant at that endpoint. In local trivializations, write
\[
\begin{array}{c|ccc}
 &r_\epsilon & c_\epsilon & d_\epsilon\\
0&x_1/x_0&x_2/x_0&x_3/x_0\\
\infty&x_2/x_3&x_1/x_3&x_0/x_3
\end{array}
\qquad
 \mathfrak j_\epsilon=(c_\epsilon,d_\epsilon).
\]
These are primary ideals since the axes meet the support only at the endpoints. The completed local ring is finite free of rank \(m\) over \(k[[r_\epsilon]]\), as established in the [endpoint multiplication-pencil calculation](chow_endpoint_coordinate_geometry.md#the-two-longitudinal-pencils-and-their-endpoint-multiplication-pencils). Both \(c_\epsilon,d_\epsilon\) are nonzerodivisors by purity and their nonzero branch restrictions.

Put \(\theta_\epsilon=d_\epsilon/c_\epsilon\) in the total quotient ring. Its reduced branch values at both endpoints are \(r_\epsilon v_i/u_i\). The characteristic polynomial of multiplication on the generic rank-\(m\) algebra is consequently
\[
 \chi_{\theta_\epsilon}(Y)=
 \prod_i(Y-r_\epsilon v_i/u_i)^{n_i},\qquad
 \left(\prod_i u_i^{n_i}\right)\chi_{\theta_\epsilon}(Y)
 =(-1)^m\mathcal H_Z(r_\epsilon,Y).
\]
This uses the ordinary finite-algebra norm/trace and includes nilpotent structure via its generic lengths. Cayley--Hamilton shows \(\theta_\epsilon\) integral over \(k[[r_\epsilon]]\), so \(\mathcal B_\epsilon=\mathcal A_\epsilon[\theta_\epsilon]\) is a finite modification with \(\mathcal A_\epsilon\)-generators \(1,\theta_\epsilon,\ldots,\theta_\epsilon^{m-1}\). It is the local strict-transform ring over the endpoint: all points of the reduced strict transform are in the chart of the blowup with first generator \(c_\epsilon\) (the reduced values of \(\theta_\epsilon\) vanish at the endpoint). The stable powers \(c_\epsilon^{-j}\mathfrak j_\epsilon^j\) give the same algebra, so \(c_\epsilon\) is a minimal reduction. This is a homogeneous blowup construction, not the introduction of another configuration-coordinate model.

The literature supplies the exact ideal needed. [Huneke--Trung, On the core of ideals, Theorem 3.2 and Corollary 3.4](https://arxiv.org/abs/math/0405213), primary statement checked, proves for an \(\mathfrak m\)-primary ideal \(I\) in a one-dimensional CM local ring with characteristic-zero residue field that
\[
 \operatorname{core}(I)=xK=IK,\qquad K=A:B(I),
\]
where \(x\) generates any minimal reduction and \(B(I)\) is the blowup algebra. See also [Corso--Polini--Ulrich, The structure of the core of ideals](https://arxiv.org/abs/math/0210069), on intersections of general reductions, and [Polini--Ulrich, A formula for the core of an ideal](https://arxiv.org/abs/math/0410340). All hypotheses of the one-dimensional theorem apply here. In particular
\[
 \mathfrak c_\epsilon=\mathcal A_\epsilon:\mathcal B_\epsilon
 =\{g\in\mathcal A_\epsilon:g\theta_\epsilon^j\in\mathcal A_\epsilon,\ 0\le j<m\},
 \qquad
 \operatorname{core}(\mathfrak j_\epsilon)=c_\epsilon\mathfrak c_\epsilon .
\]

To identify the core with the actual *constant-coefficient plane pencil* (not an arbitrary family of reductions), one can directly use the following argument. Every \(c_\epsilon-\lambda d_\epsilon\) for finite \(\lambda\in k\) is a minimal reduction because \(1-\lambda\theta_\epsilon\) is a unit in \(\mathcal B_\epsilon\); \(\theta_\epsilon\) is zero on its reduced closed fiber. If \(g\) belongs to these principal ideals for a dense open of the pencil, \(f=g/c_\epsilon\) belongs to \(\mathcal B_\epsilon\), and \(f(1-\lambda\theta_\epsilon)^{-1}\in\mathcal A_\epsilon\) for those \(\lambda\). Choose \(N\) with \(r_\epsilon^N\mathcal B_\epsilon\subseteq\mathcal A_\epsilon\), possible since the quotient is finite length. The element \(\theta_\epsilon\) is nilpotent in the finite algebra \(\mathcal B_\epsilon/r_\epsilon^N\mathcal B_\epsilon\). The inverse is thus a finite geometric series there, and reduction into the vector space \(\mathcal B_\epsilon/\mathcal A_\epsilon\) gives a polynomial in \(\lambda\). Its vanishing on the dense open forces all coefficients \(f\theta_\epsilon^j\) to belong to \(\mathcal A_\epsilon\). Hence \(f\in\mathfrak c_\epsilon\). Conversely that conductor condition implies divisibility in \(\mathcal A_\epsilon\) by every such general pencil member. This verifies equality with the classical core for the pencil we actually use, including the possibility that \(\mathfrak j_\epsilon\) is principal. It does not require normalizing or reducing the actual CI ring.

## 3. Global joint recovery in terms of two cores

A global homogeneous form \(P_d\) is in \(K_{E_\epsilon}(d)\) if and only if its local section at \(p_\epsilon\), in the indicated line-bundle frame, belongs to \(\operatorname{core}(\mathfrak j_\epsilon)\). Membership on a dense open of the pencil suffices by purity of the exceptional residual curve (or flat closure in the one-center family). Consequently joint ambiguity is precisely the kernel of the map
\[
 (S/I_Z)_d\longrightarrow
 \bigoplus_{\epsilon=0,\infty}
 (\mathcal A_\epsilon/\mathfrak j_\epsilon\mathfrak c_\epsilon)
 \otimes\mathcal O_Z(d)|_{\text{local frame}},
\]
where the notation means evaluation of a section in the corresponding finite local quotient with its line-bundle trivialization. Equivalently the kernel is the space of global sections of the subsheaf of \(\mathcal O_Z(d)\) whose endpoint stalks are the respective cores and which equals \(\mathcal O_Z(d)\) off the endpoints. The identification of \((S/I_Z)_d\) with \(H^0(Z,\mathcal O_Z(d))\) uses the ACM CI resolution.

More intrinsically let \(\nu:W\to Z\) be the simultaneous finite modification and \(\mathfrak c=\mathcal Hom_Z(\nu_*\mathcal O_W,\mathcal O_Z)\), the conductor regarded as an ideal on \(W\). Then the joint core subsheaf is
\[
 \nu_*\big(\mathfrak c\otimes\mathcal O_W(dH-D_0-D_\infty)\big)
 \subseteq\mathcal O_Z(d).
\]
Indeed the exceptional ideals become invertible and the conductor formula applies at each disjoint endpoint. Finite duality and the Gorenstein CI identity \(\omega_Z=\mathcal O_Z((a+b-4)H)\) identify the conductor on \(W\) with \(\omega_W\otimes\nu^*\omega_Z^{-1}\), so this recovers exactly the previous simultaneous-liaison identity after Serre duality. Thus the conductor and liaison descriptions are the same reconstruction condition, not two unrelated numerical tests.

A useful quantitative interpretation follows from Gorenstein local duality: \(\ell(\mathcal A_\epsilon/\mathfrak c_\epsilon)=\ell(\mathcal B_\epsilon/\mathcal A_\epsilon)\) (apply \(\operatorname{Hom}_{\mathcal A_\epsilon}(-,\mathcal A_\epsilon)\) to the finite-modification sequence; the CM module \(\mathcal B_\epsilon\) has no \(\operatorname{Ext}^1\) into the canonical module). Since \(c_\epsilon\) is a nonzerodivisor of intersection length \(3m\),
\[
 \ell(\mathcal A_\epsilon/\operatorname{core}(\mathfrak j_\epsilon))
 =3m+\ell(\mathcal B_\epsilon/\mathcal A_\epsilon).
\]
The two complete moving endpoint families thus encode finite jets whose colength is the ordinary length-\(3m\) plane section plus exactly the conductor discrepancy of the finite modification. This is not merely a Smith-factor length of one section.

The important transfer is the core theorem and its explicit bounded generator test in terms of the same spectral polynomial at both endpoints. The polynomial supplies the characteristic relation for \(\theta_\epsilon\); the conductor depends on the actual \(\mathcal A_\epsilon\)-lattice in the generic algebra, not just those eigenvalues. The next question, if useful for UM1, is how the two lattices with the prescribed global homogeneous equations constrain that conductor membership; neither the characteristic relation nor the core formula alone establishes \(h_1=0\) or joint recovery in all degrees.


## 4. Resolve the spectral pencil: the part of the conductor determined by the polynomial

Keep \(B=\mathbf P^1_{[s:t]}\times\mathbf P^1_{[S:T]}\) and \(\Delta_Z=V(\mathcal H_Z(tT,sS))\). The pencil \([tT:sS]\) has two simple base points, \(t=S=0\) and \(s=T=0\). Blow them up (equivalently take the graph of the pencil); over the spectral interior \(uv\ne0\) the graph is isomorphic to the product of the first projective line with the spectral interior, via
\[
 ([s:t],[u:v])\longmapsto([s:t],[vt:us],[u:v]).
\]
On this open each divisor \(v_i tT-u_i sS=0\) has strict transform the fiber over \([u_i:v_i]\). The same statement scheme-theoretically with powers gives
\[
 \Delta_Z^+=\mathbf P^1\times\mathscr D_Z,\qquad
 \mathscr D_Z=V(\mathcal H_Z(A,B))\subset\mathbf P^1_{[A:B]} .
\]
The repeated factors remain repeated; this is not normalization of a nonreduced scheme. The graph of the pencil uses the standard blowup construction (the two local generators form a regular sequence). This intermediate refinement separates spectral marks only, and must not be confused with the previously studied [fully separated transverse model](tropical_thickenings_and_endpoint_duality.md#actual-endpoint-lattices-and-the-full-conductor-boundary).

At either spectral corner use the local uniformizers \(r,\theta\) of the base given by \(r=t/s,\theta=S/T\) or \(r=T/S,\theta=s/t\), respectively. Write \(R=k[[r]]\) and \(\lambda=\theta/r\). In these local frames the polynomial defining the *weighted spectral divisor* has monic representative
\[
 f_r(Y)=\prod_i(Y-r\,v_i/u_i)^{n_i},\qquad
 f_1(Y)=\prod_i(Y-v_i/u_i)^{n_i}.
\]
Let \(C=R[Y]/(f_r)\) with \(Y=\theta\), and \(C^+=R[\lambda]/(f_1)\). The strict transform is the finite birational extension \(C\subset C^+\), \(\theta=r\lambda\). Here birational includes equality of total quotient algebras, not reducedness. Both are free of rank \(m\) over \(R\), and
\[
 C=\bigoplus_{j=0}^{m-1}r^jR\lambda^j\subset
 C^+=\bigoplus_{j=0}^{m-1}R\lambda^j .
\]
Hence the exact elementary divisors of this spectral modification are \(0,1,\ldots,m-1\) and its quotient length is \(\binom m2\). These are universal for the weighted divisor, irrespective of the locations or coincidences of the interior spectral marks. They are not the elementary divisors of an arbitrary actual endpoint algebra.

The classical finite-flat duality and monogenic Frobenius pairing give its exact conductor, including repeated factors:
\[
 C:C^+=r^{m-1}C^+ .
\]
For a short proof, let \(L\) be the coefficient of \(\lambda^{m-1}\) in the monic standard basis of \(C^+\). The product pairing \(L(xy)\) is perfect over \(R\) (its Gram matrix is anti-triangular with units on the anti-diagonal). Similarly \(r^{-(m-1)}L\) is the top-coefficient functional in the \(\theta\) basis of \(C\). Thus \(C\) is self-dual for the latter functional, and the dual of \(C^+\) is \(r^{m-1}C^+\). As in the previous conductor computation, the dual of a finite extension of the self-dual ring is its conductor: test products with all elements of \(C\) to pass from scalar integrality to membership in \(C\). This is the familiar multiplicity-minus-one conductor contribution of a plane blowup, with a direct proof valid also for nonreduced homogeneous spectral divisors. The finite duality input is [Stacks, Lemma 49.16.1](https://stacks.math.columbia.edu/tag/0C16) and the finite relative dualizing module \(\operatorname{Hom}_R(C,R)\); the calculation uses no separable trace pairing. Applying the same description after deleting a marked occurrence changes \(m\) to \(m-1\); the spectral corner discrepancy changes by \(m-1\), independent of the removed value. This describes only the universal spectral modification, not a deletion on actual CI schemes.

## 5. Transfer to the actual endpoint lattices, and isolate the missing information

Use the actual local \(\mathcal A=\mathcal A_\epsilon\), \(\mathcal B=\mathcal A[\theta]\) from Section 2. Its generic Artinian algebra over \(K=k((r))\) has rank \(m\), and Cayley--Hamilton for \(\theta/r=\lambda\) makes \(\lambda\) integral over \(R\). The strict transform of the actual \(W\) after the spectral corner blowup is locally
\[
 \mathcal B^+=\mathcal B[\lambda].
\]
Indeed all reduced slopes \(v_i/u_i\) are finite and nonzero, so the strict transform lies in the \(r\)-chart, and primary contraction describes this ring inside the generic algebra. The actual slope algebra \(R[\lambda]\) need not have rank \(m\): write \(p_\lambda\in k[Y]\) for the minimal polynomial over \(K\), of degree \(\ell\le m\). It has constant coefficients since it is a product of powers of the linear factors of \(f_1\). Its exponent at each distinct slope is the largest nilpotence index there, rather than the sum of the generic lengths. Thus the spectral algebra generated by the actual slope may be a proper quotient of the weighted spectral algebra. In particular, \(\ell=m\) is the precise cyclicity condition for multiplication by the slope on the generic rank-\(m\) algebra. It is equivalent to the whole generic algebra being generated by that one element: the injection of \(K[Y]/(p_\lambda)\) is then between equal-dimensional vector spaces. Distinct spectral marks on a reduced arrangement imply cyclicity, but arbitrary repeated schemes need not satisfy it.

Even this cyclicity condition can vary at a fixed full paired Chow cycle: the [actual fixed-cycle \((8,8)\) family](residue_cycle_and_scheme.md#endpoint-slope-cyclicity-can-change-in-the-same-fixed-cycle-family) has slope minimal-polynomial degree \(12\) at its noncurvilinear member and \(16=m\) at every nonzero-parameter member, while its spectral characteristic polynomial and central binary pair remain fixed. Thus recovering the paired cycle does not determine whether the cyclic conductor comparison applies.

For all actual schemes, \(\mathcal B^+=\sum_{j=0}^{\ell-1}\mathcal B\lambda^j\) and \(r^j\lambda^j=\theta^j\in\mathcal B\). Consequently
\[
 r^{\ell-1}\mathcal B^+\subset\mathcal B.
\]
This bounds the extra spectral-corner modification and is sharp for the monogenic spectral lattice itself. It is not a bound on the full discrepancy between the separated transverse model and \(Z\).

In the generically cyclic case we obtain an exact comparison of the actual and spectral conductors. Regard \(C\), \(C^+\), \(\mathcal A\), \(\mathcal B\), \(\mathcal B^+\) as orders in the same generic algebra \(Q\). We have \(C\subset\mathcal B\), \(C^+\subset\mathcal B^+\), and \(\mathcal A\subset\mathcal B\subset\mathcal B^+\); no containment of \(\mathcal A\) in \(C\), or of \(\mathcal B\) in \(C^+\), is assumed. The Gorenstein local CI \(\mathcal A\) has a relative Frobenius functional \(L_{\mathcal A}\) over \(R\), for example the relative CI residue for the two actual local equations, with the relative plane coordinates ordered. The monogenic ring \(C\) has \(L_C=r^{-(m-1)}L\). On the common generic algebra both are perfect product pairings, so there is a unique unit \(g\in Q^\times\) such that
\[
 L_{\mathcal A}(x)=L_C(gx).
\]
For any common overorder \(D\) of \(\mathcal A,C\), the preceding lattice-dual argument yields
\[
 \mathcal A:D=g^{-1}(C:D).
\]
For \(D=\mathcal B^+\), the already-computed conductor \(C:C^+=r^{m-1}C^+\) gives
\[
 C:\mathcal B^+=r^{m-1}(C^+:\mathcal B^+),\qquad
 \boxed{\mathcal A:\mathcal B^+
   =g^{-1}r^{m-1}(C^+:\mathcal B^+).}
\]
Indeed an element carrying \(\mathcal B^+\) into \(C\) carries it into \(C:C^+\), since \(\mathcal B^+\) is a \(C^+\)-algebra; the converse is immediate. This isolates a completely known spectral factor, an actual change of dualizing frame \(g\), and the residual discrepancy of the actual strict transform from the separated spectral model. For the original one-line blowup conductor use \(\mathcal A:\mathcal B=g^{-1}(C:\mathcal B)\); do not replace it by the refined conductor without the additional modification. The core of the actual trisecant ideal remains \(c_\epsilon(\mathcal A:\mathcal B)\), not \(c_\epsilon(\mathcal A:\mathcal B^+)\).

There is a direct link to the same two global equations. The classical relative residue trace identity for a finite free CI in two variables gives \(L_{\mathcal A}(J_{\mathcal A} x)=\operatorname{Tr}(x)\), where \(J_{\mathcal A}\) is the relative Jacobian determinant in those coordinates. The monogenic version gives \(L_C(f_r'(\theta)x)=\operatorname{Tr}(x)\). Perfection implies
\[
 g J_{\mathcal A}= f_r'(\theta)
\]
in the generic algebra. In the reduced cyclic case this determines \(g=f_r'(\theta)/J_{\mathcal A}\); in the nonreduced cyclic case neither derivative is a unit in the thick factors, and division is invalid. The identity remains valid and determines only the appropriate socle-weighted information about \(g\). These are precisely the classical trace/dualizing identities already used in [the spectral-Jacobian bridge](spectral_jacobian_first_jet_bridge.md); the change of frame explains their role in the core comparison.

The homogeneous first coefficient remains equivalent to \(\operatorname{Tr}(\lambda^{-1})=0\) in the rank-\(m\) generic algebra. The universal spectral corner conductor and its length are independent of that trace. Thus the spectral blowup alone cannot prove UM1: the actual endpoint lattices and their globally compatible residue frames are indispensable. The exact comparison above reduces the cyclic case to those explicit data; it makes no assertion of cyclicity in general, and does not assume the separated spectral algebra equals the actual strict transform. A further proof route should first establish a meaningful relation between the actual frames at the two ends or show how to treat the noncyclic generic algebras, rather than repeat a numerical conductor estimate.


## 6. Global comparison of the dualizing frames

The finite maps \(Z\xleftarrow{\nu}W\xrightarrow{f}\Delta_Z\) of the simultaneous blowup give a single coordinate-free interpretation of the two local comparisons. Write \(\mathfrak c_Z\) for the conductor regarded as an \(\mathcal O_W\)-module, and \(\mathcal D_f\) for the relative dualizing module of \(f\), whose finite pushforward is \(\mathcal Hom_{\Delta_Z}(f_*\mathcal O_W,\mathcal O_{\Delta_Z})\). The strongest classical input is finite duality for proper CM curves with Gorenstein target, with no generic separability or flatness assumption on the finite map: see [Stacks 49.5](https://stacks.math.columbia.edu/tag/0FKW), [49.15](https://stacks.math.columbia.edu/tag/0DWM), and [48.23](https://stacks.math.columbia.edu/tag/0AWQ). Since the dualizing sheaves of the two targets are invertible,
\[
 \omega_W\simeq \mathfrak c_Z\otimes\nu^*\omega_Z
 \simeq\mathcal D_f\otimes f^*\omega_{\Delta_Z}.
\]
For the finite birational map \(\nu\) the relative dualizing module is the conductor by multiplication in the common total quotient ring. For \(f\) this holds only in the generically cyclic case, when the actual generic algebra agrees with the weighted spectral algebra. In that case the map of sheaves of rings is injective by purity of the spectral Cartier divisor. In all cases adjunction for the CI and for the \((m,m)\) Cartier divisor on the product of two projective lines gives the homogeneous comparison
\[
 \boxed{\mathfrak c_Z\simeq\mathcal D_f\otimes
  \mathcal O_W((m-2)(P+Q)-(a+b-4)H).}
\]
In the cyclic case \(\mathcal D_f=\mathfrak c_{\Delta_Z}\); otherwise it is not in general a conductor. The comparison is an isomorphism of modules on \(W\), not equality of embedded ideals in different targets. The local multiplier \(g\) of Section 5 is the ratio of adjunction frames of the pullbacks of the two target canonical bundles at their common generic algebra; its transition is already prescribed by this line-bundle twist. No new relation on the spectral coefficients follows merely from the existence of this comparison. The analogous formula for the further spectral-corner modification replaces the spectral target with \(\Delta_Z^+\) and uses its canonical bundle; one must not mix conductors belonging to different modifications.

## 7. Exact first-moment descent on the weighted spectral divisor

This is a spectral-only instance of the already established [simple-pole conductor gluing](tropical_thickenings_and_endpoint_duality.md#the-simple-pole-part-of-the-conductor-gluing), with the benefit that the universal monogenic lattices give the entire calculation, including repeated spectral factors. It is also the duality version of the [marked boundary class](spectral_boundary_modulus.md#1-depression-is-a-first-order-boundary-trivialization). For the reduced case this is the familiar Rosenlicht residue criterion, cf. [Hyperelliptic Gorenstein curves and logarithmic differentials](https://www.cambridge.org/core/journals/forum-of-mathematics-sigma/article/hyperelliptic-gorenstein-curves-and-logarithmic-differentials/65CD261998F6F4C3A71626FA564D16B5), §3, citing Altman--Kleiman VIII.1.16. The nonreduced calculation below uses finite duality instead of applying the normalization statement to a nonreduced curve.

Keep the separated spectral scheme \(\Delta_Z^+=\mathbf P^1\times\mathscr D_Z\). The first projective factor has distinguished longitudinal endpoints and its logarithmic canonical bundle is trivialized by the homogeneous logarithmic differential \(d\log(t/s)\). On the finite spectral scheme let \(q\) be the regular unit \(A/B\), equivalently \(\lambda^{-1}\) for the local slope coordinate of Section 4. The finite-algebra covector \(x\mapsto\operatorname{Tr}_{\mathscr D_Z/k}(qx)\) determines a logarithmic dualizing section \(\eta\) of \(\Delta_Z^+\) with at worst simple poles over the two longitudinal endpoints. This construction is invariant under projective rescaling of the marked representatives; the common spectral scaling gives the expected weight one.

At either spectral corner use the local DVR \(R=k[[r]]\) and the two orders \(C,C^+\) of Section 4. Put \(p(\lambda)=\prod_i(\lambda-v_i/u_i)^{n_i}\) (here \(p(Y)\) is the monic polynomial, evaluated at the algebra generator), and let \(L\) extract the coefficient of \(\lambda^{m-1}\) in the standard monogenic basis. As there, the canonical lattices in the generic dualizing module are \(C^+L\,dr\) and \(r^{-(m-1)}CL\,dr\). The ordinary monogenic residue--trace identity is \(\operatorname{Tr}(x)=L(p'(\lambda)x)\); it holds for repeated roots, either by the universal polynomial identity checked first on the dense separable locus of the monic coefficient space, or by the relative CI residue trace theorem already used in Section 5. Thus the local expression of \(\eta\), up to sign from reversal of the longitudinal orientation, is
\[
 \frac{\lambda^{-1}p'(\lambda)}{r}L\,dr.
\]
In the \(C\)-canonical frame the coefficient is \(r^{m-2}\lambda^{-1}p'(\lambda)\). For \(m\ge2\), the basis \(1,r\lambda,\ldots,r^{m-1}\lambda^{m-1}\) shows that membership in \(C\) is equivalent to vanishing of the last coefficient of the representative of \(\lambda^{-1}p'(\lambda)\) of degree less than \(m\). All lower coefficients meet their required \(r\)-orders automatically. That last coefficient is exactly
\[
 L(\lambda^{-1}p'(\lambda))=\operatorname{Tr}_{\mathscr D_Z/k}(q)
 =M_1=-h_1/h_0.
\]
For \(m=1\) the sole coefficient has a simple pole and the same equivalence holds (the trace is a nonzero unit on the interior). At the opposite corner the sign changes but the condition is identical. Thus, via the common generic dualizing module,
\[
 \eta\in H^0(\Delta_Z,\omega_{\Delta_Z})\quad\Longleftrightarrow\quad h_1=0.
\]
This equivalence depends only on the cycle and is true for all translated-interior spectral polynomials. It is not a statement that actual CI realizability forces the required descent. Ordinary total residue cancellation gives \(M_1+(-M_1)=0\) for every spectral divisor, which cannot supply the separate vanishing. For example the two distinct spectral marks \([1:1],[2:1]\) give the same universal conductor exponents and the same adjunction degrees as \([1:1],[-1:1]\), but have respective first moments \(3\) and \(0\). These are controls on spectral geometry, not examples of actual CIs.

## 8. Research assessment and stopping point (November 30)

The conductor investigation has served its explanatory purpose. It identifies precisely what is retained by the two moving plane families (cores), their common reconstruction space (simultaneous liaison and its cohomology group), and the separation between the universal spectral discrepancy and the actual embedded lattices. The frame comparison of Section 6 is ordinary adjunction; the first-moment descent test of Section 7 returns to the same missing separate-residue condition already isolated in the prior conductor and first-jet accounts. The calculation does not give a new constraint on the actual two equations ensuring descent. Generic cyclicity also excludes important repeated structures; passing to relative dualizing modules removes that hypothesis in the formal comparison but does not add the missing relation. Recommendation: park this route as a resource, rather than investigate further general conductor bounds, splitting types or higher layers without a specific mechanism that uses the common equation presentation to force separate residue vanishing. This is a stopping judgment, not a proof that all conductor-based arguments are impossible. For further active investigation, return to the lead's UM1/moduli/forgetful-map objective and choose a concrete question about actual realization loci and the full Chow coefficients; the comparison of actual Sylvester presentations with their cycle-valued projections is an available connection, not an automatic new assignment.

## Independent geometric review scope

The integration review independently reconstructed the relative Sylvester presentation and fixed-support quotient, the endpoint constant-coefficient pencil/core identification, the global conductor interpretation and length formula, the monogenic spectral modification with repeated factors, the cyclic dualizing-frame comparison and its stated limits, and the global adjunction and logarithmic descent calculations. It also checked the linked fixed-cycle variation of endpoint slope cyclicity. No separable trace pairing, reduction of the actual endpoint ring, or division by a Jacobian in a thick factor is used. The classical external theorems retain their cited sources. The review establishes neither universal joint recovery nor a source constraint forcing the separate spectral residue to vanish; the parked status and these realization gaps remain unchanged.
