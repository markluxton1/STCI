# Toric Euler–Jacobi, endpoint mixed-volume defect and presentation dependence

A plane section puts length \(3m\) at the common endpoint and length \(m\) in the torus. A generic pair with the same monomial supports puts length \(\nu\) at the endpoint and mixed volume \(\operatorname{MV}\) in the torus. Comparing these two Bézout counts gives \(\operatorname{MV}-m=3m-\nu\). This defect depends on the generators. The degree-four projection always attains its mixed-volume bound, but that count alone gives no residue vanishing.

## 1. Setup and the two intersection counts

Use ambient coordinates \([z:x:y:w]\), homogeneous spectral factors \(v_iA-u_iB\), \(A=xy,\ B=zw\), finite marks \(q_i=u_i/v_i\), weights \(n_i\), and \(m=\sum n_i=ab/4\). Work with an actual proper homogeneous CI of degrees \((a,b)\) whose entire cycle consists of the translated quartics, over an algebraically closed field of characteristic zero.

For each actual pair in the stated translated-cycle scope, the Newton defect of its degree-one section equals the difference between the actual and generic endpoint lengths for its monomial supports.

On the local chart \(w=1\), set \(s=z/x\), now a longitudinal parameter. Work over \(K=k(s)\). The plane \(z=sx\) meets each translated quartic at \(p_\infty\) with multiplicity three and at a unique torus point \((z,x,y)=(\alpha_i s^4,\alpha_i s^3,q_i s)\) with multiplicity one. It misses \(p_0\) and all other points at infinity. Intersecting the actual pure CI cycle with this plane, the polynomials
\[
 f=F(sx,x,y,1),\qquad g=G(sx,x,y,1)
\]
have degrees \(a,b\), no common component, and plane intersection multiplicities
\[
 I_0(f,g)=3m,\qquad \deg V_{\mathbb T}(f,g)=m,
\]
with no other boundary intersection in the affine/projective plane. This argument uses the entire translated support and Cartier intersection additivity; the plane section is a zero-dimensional actual CI even if the original scheme is thick. Removing any common monomial factors from individual generators is permitted only on the torus; it is not a replacement of the full endpoint algebra.

Let \(\nu\) denote the origin intersection multiplicity of a generic independent pair with the same monomial supports as the full \(f,g\), before removing monomial factors. Their generic projective intersection avoids infinity because the actual top binary forms have no common projective root and their resultant is an open condition. For either axis, if both restricted supports are nonempty, independent generic coefficients give no simultaneous nonzero root (dimension count on the one-dimensional torus). If one restriction is identically zero, the other actual restriction must be a nonzero monomial since there are no nonzero axis roots; the support fixes this property generically. Both restrictions cannot vanish identically on the same axis, since the actual pair is proper. The generic independent pair therefore has only the possible origin and torus roots, and no common component. BKK and Bézout give
\[
 \operatorname{MV}(P_f,P_g)=ab-\nu.
\]
Translation of either polygon by extracting its monomial factor leaves mixed volume invariant. Hence the exact presentation-dependent identity
\[
 \boxed{\delta_{\rm Newt}(F,G)=\operatorname{MV}(P_f,P_g)-m=3m-\nu.}
\]
Saturation in this projection is equivalent to the endpoint having the generic local intersection length for its supports. This is not a Chow-cycle invariant. The degree-one trace target is multiplication by \(y/s\) on the length-\(m\) torus algebra.

## 2. Degree-four projection: saturation and the residue numerator

For Laurent polynomials \(f,g\), Newton polygons \(P_f,P_g\), and a finite intersection in the two-dimensional torus, put \(P=P_f+P_g\), and define the logarithmic Jacobian
\[
 J_{\log}=\det\begin{pmatrix}xf_x&yf_y\\xg_x&yg_y\end{pmatrix}.
\]
The torus residue uses \(dx/x\wedge dy/y\); for a reduced intersection it is the sum of \(h/J_{\log}\) at the roots. In characteristic zero, the residue–trace formula \(\operatorname{Res}^{\mathbb T}(hJ_{\log})=\operatorname{Tr}(h)\) includes multiplicities. In the degree-one section this gives \(M_1=\operatorname{Res}^{\mathbb T}_{f,g}((y/s)J_{\log})\); recompute \(J_{\log}\) if monomial factors are removed.

Bernstein's theorem bounds the length by the normalized mixed volume \(\operatorname{MV}(P_f,P_g)=\operatorname{Area}(P_f+P_g)-\operatorname{Area}(P_f)-\operatorname{Area}(P_g)\). Saturation with a finite torus intersection is equivalent to absence of common zeros of the nonzero-weight initial forms (the usual BKK nondegeneracy at infinity). Under the no-boundary-intersection hypothesis toric Euler–Jacobi gives zero residue on Laurent polynomials supported in \(\operatorname{int}(P)\). Soprunov, [*Global Residues for Sparse Polynomial Systems*](https://arxiv.org/abs/math/0511684), Thm. 3.1, also gives a converse for generic sparse systems with full-dimensional Newton polytopes: every zero-sum function on the finite reduced root set is represented by \(h/J_{\log}\) with interior support. Mondal, [*Intersection multiplicity, Milnor number and Bernstein's theorem*](https://arxiv.org/abs/1607.04860), gives the broader local Newton-diagram and generic-versus-actual intersection perspective.

Fix generic nonzero \(z,w\) in the established finite projection. The length of its torus intersection is \(4m=ab\). Since \(P_F\subseteq a\Delta,P_G\subseteq b\Delta\), monotonicity and BKK give
\[
 ab\leq \operatorname{MV}(P_F,P_G)\leq ab.
\]
Thus saturation holds. Using the established [spectral–Jacobian bridge](spectral_jacobian_first_jet_bridge.md), write \(M_{ij}=F_iG_j-F_jG_i\). In the actual CI ring,
\[
 A M_{xy}=2B M_{zw}.
\]
Consequently the torus residue with \(q=A/B\) satisfies
\[
 4M_1=\operatorname{Res}^{\mathbb T}(qJ_{\log})
      =2\operatorname{Res}^{\mathbb T}(xy M_{zw}).
\]
The numerator has total degree at most \(a+b\), with degree-\((a+b)\) part \(xy(ps-qr)\) for the first normal coefficients \(p,q,r,s\) of the existing binary CI jet formula. These letters are jet labels. A nonzero term on \(i+j=a+b\) cannot be strictly interior to \(P_F+P_G\subseteq(a+b)\Delta\). However, the displayed representative need not even be supported in the actual Minkowski sum: the equality used to obtain it holds in the CI quotient and does not preserve Newton support.

For an actual example, put \(F_0=x^4-z^3w,\ G_0=y^4-zw^3\), \(K=F_0^2+zx^3G_0\), and take
\[
 F=K^2,\qquad G=G_0^4+wy^7K.
\]
This is a proper \((16,16)\) CI with the binomial quartet as its entire support: \(\sqrt{(F,G)}=\sqrt{(K,G_0)}=\sqrt{(F_0,G_0)}\). At \(z=w=0\), the restrictions are \(x^{16},y^{16}\), and the first normal terms are
\[
 p=2x^{11}y^4,\quad s=x^8y^7,\quad q=r=0.
\]
The degree-32 face of the actual Minkowski sum is the single point \((16,16)\), whereas \(xy(ps-qr)=2x^{20}y^{12}\) lies outside it. Thus the total-degree face and the actual Newton face must be distinguished. Finding an interior representative of the spectral residue requires information about its quotient class beyond saturation.

## 3. Known balanced quartet and generator-change counterexample

Use the known actual reduced quartet
\[
 F=x^4-z^2xy-z^3w,\qquad G=y^4-xyw^2-zw^3.
\]
In the plane, \(f=x^3(x-s^2y-s^3)\), \(g=y^4-xy-sx\). Removing the \(x^3\) unit on the torus, write \(f_1=x-s^2y-s^3\). Then \(x=s^2(y+s)\) and
\[
 P(y)=y^4-s^2y^2-2s^3y-s^4
\]
is the residual polynomial; substituting \(y=sq\) gives the spectral polynomial \(q^4-q^2-2q-1\). It has four distinct roots in characteristic zero, none zero or \(-1\), and the corresponding components are actual torus translates by the quartic parametrizations. The endpoint multiplicity is exactly \(3I_0(x,g)=12\); \(f_1\) is a unit at the origin. The polygons of \(f_1,g\) are the triangles with vertices \((0,0),(1,0),(0,1)\) and \((1,0),(1,1),(0,4)\). The Minkowski sum has vertices \((1,0),(2,0),(2,1),(1,4),(0,5),(0,4)\), area 5; both summands have area \(1/2\), so mixed volume is 4.

The ordinary Jacobian of \(f_1,g\) is \(J=4y^3-x-s^2(y+s)\), and modulo the torus ideal
\[
 yJ=2s^2y^2+6s^3y+4s^4.
\]
The numerator \((y/s)J_{\log}=(xy/s)(yJ)\) therefore has a representative with exponents \((1,1),(1,2),(1,3)\), strictly inside the above sum. The toric Euler–Jacobi argument proves balance for this already-known example.

Now replace the homogeneous generators by \(F'=F+G,\ G'=F-G\), an invertible change in characteristic zero. The actual CI is unchanged, including its endpoint length. Both new plane equations have Newton polygon
\[
 Q=\operatorname{conv}\{(1,0),(4,0),(0,4)\}.
\]
Its area is 6, hence \(\operatorname{MV}(Q,Q)=12\), and \(\delta_{\rm Newt}=8\), \(\nu=4\). For weight \((4,1)\) taking the minimum, the two face polynomials are \(y^4-sx\) and its negative, with a common torus zero. The excess mixed volume is caused by changing generators alone. An adapted presentation theorem or presentation-independent formulation would be needed before a universal saturation assertion could be made.

## 4. Saturation is not a moment condition: plane control

The plane system
\[
 f=x^3(x-y-1),\qquad g=y^4+x^3y+x
\]
also has degrees \((4,4)\), endpoint length 12, and no intersections at projective infinity (top forms \(x^3(x-y),y^4+x^3y\) have no common projective root). Removing the monomial leaves \(f_1=x-y-1\). The residual polynomial is
\[
 2y^4+3y^3+3y^2+2y+1.
\]
It has degree four, nonzero constant, and value 1 at \(y=-1\), so all four roots with multiplicities belong to the torus. Its Newton mixed volume is four: intersecting a generic affine line with the degree-four sparse second polynomial gives four torus intersections (nonzero axes and projective infinity are generically avoided). Yet \(\operatorname{Tr}(y)=-3/2\). This is a plane-only countercontrol, **not** a homogeneous translated-quartic pair or a counterexample to UM1. It separates accounting for the endpoint excess from forcing the residual first coefficient.

## 5. The conditional interior-representative converse

D'Andrea–Dickenstein, [*Toric Euler-Jacobi vanishing theorem and zeros at infinity*](https://arxiv.org/html/2601.13977v1) (Jan. 2026), Thm. 6.4(i–ii), identifies the image of the critical-degree restriction to the full finite intersection on a complete toric variety as a codimension-one hyperplane of local dual coordinates; on the simplicial locus the defining relation is the sum of local residues. Their hypotheses include nef Cartier divisor degrees with indecomposable polytope sequence, and a finite intersection in the complete toric variety. Thm. 1.4 applies to nonempty finite torus intersection with zero-dimensional compactified intersection, under indecomposability. The results are stated over \(\mathbb C\); use over \(k(s)\) in this note is understood via a characteristic-zero finitely generated field of definition embedded in \(\mathbb C\), and descent of linear identities, or via the classical algebraic theorem when sufficient. No assumption of simple roots in Thm. 6.4.

Under these finite compactified intersection and indecomposability hypotheses, the complete toric surface is already simplicial. Theorem 6.4(ii) identifies the critical-degree image on all local algebras by the sole sum-of-residues relation. A nonzero residue functional on one boundary factor can offset any prescribed sum on the torus factors. Projection of the residue hyperplane therefore gives the following conditional dichotomy:

- If every intersection lies in the torus, the image of interior Laurent polynomials is the kernel of the torus residue.
- If any compactified intersection is on the boundary, its nonzero local residue functional can supply the missing scalar, so projection of the critical-degree hyperplane to the torus factors is surjective.

In the second case the existence of an interior representative for an arbitrary torus-algebra element is not a vanishing certificate. In the first, the existence of an interior representative for \((y/s)J_{\log}\) is equivalent to \(M_1=0\). Do not use the converse without checking compactified finiteness (a torus-finite intersection alone does not guarantee it for arbitrary supports). The theorem concerns the full local dualizing algebras and includes nonreduced roots.

## 6. Synthesis and follow-up

The exact defect formula, its change-of-generators example, and the unbalanced saturated plane control are the substantive gains of the bounded probe. No new case of UM1 is obtained. Pure Newton counts and unrestricted interior-representative searches should be deprioritized: even an adapted saturated presentation requires extra geometric input to force the trace.

A more focused open transfer from D'Andrea–Dickenstein is the full critical-degree restriction to local dualizing algebras. Seek an actual-CI-induced global representative with the prescribed spectral torus trace and independently controlled boundary residues, rather than reconstructing an arbitrary interior polynomial. Compare the [longitudinal cusp and stable trace](marked_cusp_trace_modules.md), the [BM6 boundary norm](spectral_boundary_modulus.md), and the [first-jet residue](spectral_jacobian_first_jet_bridge.md); a re-expression of the same scalar is not a new argument. A valid bridge must use the original global equations and entire translated cycle, not merely endpoint multiplicity, generic Newton supports, or local Gorenstein structure.
