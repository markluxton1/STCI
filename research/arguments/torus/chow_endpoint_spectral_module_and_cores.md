# Spectral sheaf presentation and the cores of the endpoint ideals

**Scope.** Actual proper homogeneous CI \(Z=V(F_a,G_b)\) in characteristic zero with entire cycle \(\sum_i n_i[C_i]\), \(a\le b\), \(ab=4m\). This continues the [simultaneous-blowup liaison comparison](chow_endpoint_plane_filtrations.md#7-simultaneous-blowup-one-liaison-problem-for-both-endpoints). Retain homogeneous Chow factors \([w_i:u_i:v_i]\), spectral marks \([u_i:v_i]\), and both simultaneous symmetry actions. Local trivializations are used only for local ring and conductor statements. The classical inputs are established; their application here remains subject to independent review.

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
These are primary ideals since the axes meet the support only at the endpoints. The completed local ring is finite free of rank \(m\) over \(k[[r_\epsilon]]\), as established in the [endpoint multiplication-pencil calculation](chow_section_spectral_geometry.md#the-two-longitudinal-pencils-and-their-endpoint-multiplication-pencils). Both \(c_\epsilon,d_\epsilon\) are nonzerodivisors by purity and their nonzero branch restrictions.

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

The important transfer is the core theorem and its explicit bounded generator test in terms of the same spectral polynomial at both endpoints. The polynomial supplies the characteristic relation for \(\theta_\epsilon\); the conductor depends on the actual \(\mathcal A_\epsilon\)-lattice in the generic algebra, not just those eigenvalues. The next question, if useful for UM1, is how the two lattices with the prescribed global homogeneous equations constrain that conductor membership; neither the characteristic relation nor the core formula alone establishes \(h_1=0\) or joint recovery in all degrees. Independent mathematical review of these applications remains outstanding.
