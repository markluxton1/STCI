# The marked spectral endomorphism and its common projection graph

The fixed-algebra spectral pencil and the ambient spectral translation have different realization conditions. A single projective graph retains the original equations and shows exactly which exceptional cycles persist after translation.

## 1. Actual operator versus support blocks

Let \(k\) be algebraically closed of characteristic zero, \(S=k[z,x,y,w]\), \(B=k[z,w]\), \(E=S/(F_a,G_b)\) for a proper homogeneous CI \(Z\) whose entire cycle is
\[
[Z]=\sum_i n_i[C_{[w_i:u_i:v_i]}],\qquad
C_{[w_i:u_i:v_i]}=[w_i s^4:w_i s^3t:u_i st^3:v_i t^4],
\quad w_i u_i v_i\ne0,\quad ab=4m,\quad m=\sum_i n_i.
\]
Use the full homogeneous Chow form and its spectral specialization
\[
\mathcal H(A,B_2)=\prod_i(v_i A-u_i B_2)^{n_i},\qquad
A=xy,\quad B_2=zw.
\]
On the spectral interior \(q_i=u_i/v_i\), \(M_1=\sum_i n_iq_i=-h_1/h_0\). The [established operator account](transverse_coefficient_realization_synthesis.md#2-the-endomorphisms-arise-from-the-configuration-itself) constructs multiplication by \(T\) on the degree-\(m\) spectral-divisor algebra, whose characteristic polynomial is the monic normalization of \(\mathcal H(\lambda,1)\). That algebra is not the actual CI algebra.

The projection center \(V(z,w)\) misses the entire support, so \(E\) is finite graded free over \(B\) of rank \(ab\) by Cohen–Macaulayness. Multiplication by \(x,y\), written \(X,Y\), commutes and has cyclic unit \(1\). The integral marked operator is \(U=XY:E\to E(2)\). For \(K=\operatorname{Frac}B\),
\[
\det(\lambda I-U)=\prod_i(\lambda-q_i zw)^{4n_i},\qquad
\operatorname{Tr}(U)=4M_1zw.
\]
The factor four is the degree of the projection on each component, not an additional cycle multiplicity. The identities, including the generic nilpotents, are inherited from the existing norm/trace account. Also \(\mathcal H(U,zwI)=0\) by the local generic lengths and torsion-freeness. For sole support on the fixed quartic,
\[
XY=zwI+N,\qquad N^m=0.
\]
The quadratic equation itself cannot vanish in the actual algebra (see §2).

**Why weighted support blocks are secondary.** For \(3[C_1]+2[C_2]+[C_3]\), a weighted support block is one entire distinct Chow factor with its multiplicity, not one occurrence of that factor. Forgetting a single occurrence of a repeated factor reconstructs its location automatically; forgetting an entire block avoids this triviality, but does not preserve CI realizability. If \(q_1=q_2=\alpha,\ q_3=\beta\), the spectral polynomial is \((\lambda-\alpha)^5(\lambda-\beta)\): the first two distinct full Chow factors merge into one spectral block. The primary decomposition \(E_K=\bigoplus_q\ker((U/(zw)-qI)^m)\) is the classical Chinese remainder decomposition; it generally cannot extend to a product decomposition at the common endpoints. For example, even a reduced quartet CI has individual non-ACM rational-quartic components. Recovering full support blocks requires additional commuting operators. The conjectural sole-supported CI has just one support block, so inter-block mechanisms alone cannot cover the target. The [existing collision-stratum comparison](spectral_forgetful_collision_strata.md) remains useful descriptive geometry, not a new prerequisite.

On \(\mathbf P^1_{[z:w]}\), \(\mathcal E=\pi_*\mathcal O_Z\) has two commuting degree-one twisted multiplication maps, whose product is degree two. The geometric precedent is Beauville–Narasimhan–Ramanan, [*Spectral curves and the generalised theta divisor*](https://doi.org/10.1515/crll.1989.398.169) (1989), and Gallego–García-Prada–Narasimhan, [*Higgs bundles twisted by a vector bundle*](https://arxiv.org/abs/2105.05543). For arbitrary nonreduced spectral schemes the basic module correspondence follows from the relative affine spectrum of the symmetric algebra: a twisted operator defines a module, not automatically a rank-one spectral sheaf. No integrality, stability, or generic rank-one hypothesis of a more specialized BNR theorem is assumed. The essential extra structure here is the original cyclic algebra and its two homogeneous equations, not the twisted bundle alone.

## 2. Factorability and the scalar shift on a fixed algebra

The actual ideal has no linear or quadratic form. A translated quartic spans \(\mathbf P^3\) and has unique quadric carrier \(v_i xy-u_i zw=0\). A nonzero quadratic member of the CI ideal would therefore be one of the generators and a smooth common carrier for the whole cycle. On that quadric all translated quartics in the cycle have the same ruling class \((1,3)\) (up to a common interchange of rulings, as seen from their two ruling degrees); the other degree-\(b\) generator cuts a divisor of class \((b,b)\), impossible for a positive sum of these curves. Thus \(E_1=S_1\), \(E_2=S_2\).

The two reducible members of the pencil \(a xy+bzw\) are precisely \(xy\) and \(zw\): when \(ab\ne0\) (here \(a,b\) are pencil coordinates, not CI degrees), the quadratic form has rank four. Since multiplication on the regular algebra is faithful, this also distinguishes the two factorizable operator points **when the factors are multiplication by elements of \(E_1\)**. Only \(xy\) has factors generating \(E\) over the fixed \(B\). This assertion does not classify arbitrary pairs of \(B\)-linear endomorphisms on the underlying free module, which could define different algebra structures.

In particular, with \(X\) held fixed, any degree-one \(B\)-linear endomorphism \(Y_c\) satisfying \(XY_c=XY+c zwI\) must equal \(Y+c zwX^{-1}\) over \(K\). It commutes with the regular multiplication algebra; if it extends to \(E\), it is multiplication by its value at the unit. For \(c\ne0\) this would require \(zw\in xE_1\), contradicting the absence of quadratic relations. The same applies with \(Y\) fixed.

There are consequently two distinguished projective points in the marked pencil:
\[
P_{\rm fact}=[U],\qquad
P_{\rm tr}=[U-(M_1/m)zwI].
\]
They are well-defined because \(xy,zw\) are independent in \(E_2\) and the trace of \(zwI\) is \(4mzw\ne0\). UM1 is equality of these points. In the sole-support case \(P_{\rm tr}=[N]\), a nonzero nilpotent twisted operator. This is a reformulation, not a proof.

## 3. The centralizer limitation and the birational translation

The graded centralizer of \(U+c zwI\) is identical to that of \(U\), since \(zwI\) is a central scalar. Over \(K\), \(X\) is invertible because \(x\) does not vanish at any generic component. The change
\[
X_c=X,\qquad Y_c=Y+c zwX^{-1}
\]
gives \(X_cY_c=U+c zwI\), and \(K[X_c,Y_c]=K[X,Y]\); inverses of invertible finite-dimensional multiplication operators are polynomials in the operator by Cayley–Hamilton. The cyclic unit and generic algebra are unchanged. The trace changes by \(4mc zw\). Generic centralizer, self-adjointness and cyclicity thus cannot force the distinguished trace to vanish. This is consistent with the classical commuting-matrix description of the Hilbert scheme; a global graded CI is a substantially stronger object.

The scalar shift comes from the quadratic birational shear
\[
\Psi_c:[z:x:y:w]\dashrightarrow[zx:x^2:xy+c zw:xw].
\]
On \(x\ne0\) it sends \(y\) to \(y+c zw/x\) and has inverse \(\Psi_{-c}\) on that open. It acts on the homogeneous quadric pencil and Chow factors by
\[
[u:v]\mapsto[u+cv:v],\qquad
[w_i:u_i:v_i]\mapsto[w_i:u_i+cv_i:v_i].
\]
Indeed substitution on a normalized branch gives the same degree-four parametrization with the shifted coefficient. For every parameter \(c\) such that \(u_i+cv_i\ne0\) for all \(i\), all factors remain in the translated interior, and
\[
M_1(Z_c)=M_1(Z)+mc.
\]
The parameters for which a mark hits zero leave this interior and require a separate analysis. This is the geometric realization of the affine origin-forgetting and centering operation already considered in [marked Chow forgetful geometry](marked_arrangement_forgetful_geometry.md) and [product geometry](transverse_chow_product_models.md#3-product-geometry-a-fixed-quadric-and-the-q-translation). It retains the actual generic algebra, not merely shifted cycle coordinates.

Inside \(E_K\) compare the two graded lattices
\[
E=B[x,y],\qquad E_c=B[x,y+c zw/x].
\]
They agree on \(x\ne0\); the difference is global extension across the coordinate boundary and possibly the cone vertex. For a reduced balanced quartet, the shifted images at nonzero interior parameters are pure reduced and invariant, with nonzero moment, so they are non-ACM by the already established [parity theorem](chow_acm_parity_vanishing.md). This does not prove non-ACMness for an arbitrary non-invariant repeated source.

## 4. Resolve the entire translation family in one quadric threefold

In the generic algebra adjoin the degree-one element \(h=zw/x\). On each reduced component its fourth power satisfies
\[
h^4=(v_i/w_i)z w^3.
\]
Consequently a product of the corresponding monic polynomials vanishes on the generic reduction, and a sufficiently high power annihilates the generic nilradical value. This gives a monic homogeneous relation over \(B\) for \(h\). Thus \(\widehat E=E[h]\subset E_K\) is a finite graded \(E\)-algebra, finite and torsion-free over \(B\). It is the closure of the graph on \(x\ne0\), equivalently the quotient by the \(x\)-saturation of the actual pullback ideal below. The induced curve \(\widehat Z=\operatorname{Proj}\widehat E\) is pure: over the smooth base \(\mathbf P^1\) the finite algebra is locally free by torsion-freeness, excluding zero-dimensional associated points. This gives no graded freeness assertion over \(B\). It has the same fundamental degree \(ab\) with the degree-one polarization (its finite projection to \(Z\) is generically an isomorphism on the actual generic algebras).

It lies on the rank-four quadric threefold
\[
\mathscr Q=V(xh-zw)\subset\mathbf P^4_{[z:x:y:w:h]}.
\]
The linear projections
\[
\pi_c:[z:x:y:w:h]\mapsto[z:x:y+ch:w]
\]
have centers \(p_c=[0:0:-c:0:1]\) on \(\ell=V(z,x,w)\). The whole line is disjoint from \(\widehat Z\) by finiteness over the base \(z,w\) (the support has no point with both zero). The homogeneous coordinate ring of the scheme image is \(E_c\), finite over \(B\), and the projections are finite, generically actual-algebra isomorphisms on the translated interior. Hence the images retain multiplicities and have the shifted Chow cycles. No assertion that \(\widehat E\) or \(E_c\) is free over \(B\), or that its projective ideal is a CI, is made.

## 5. Retain the full original equations and the exceptional lines

The full pullback \(\Gamma\) is a proper CI of type \((a,b,2)\). Its cycle is \([\widehat Z]+m[L_0]+3m[L_\infty]\), where \(\widehat Z\) retains the actual generic algebra. The original projection contracts both exceptional lines, and every nonzero shift maps them to lines.

The graph must not be substituted for the full pullback
\[
\Gamma=V(F,G,xh-zw)\subset\mathbf P^4.
\]
Since \(x\) is a nonzerodivisor in \(E\) by purity and generic nonvanishing, \(xh-zw\) is a nonzerodivisor in \(E[h_{\rm ind}]\) where \(h_{\rm ind}\) is an indeterminate. Hence this is a proper CI of type \((a,b,2)\), pure of degree \(2ab=8m\). On \(x\ne0\) it agrees with the graph; on \(x=0\), the original equations imply that the support is above one of the two endpoints (or the vertex of the cone). The only other possible curve components are
\[
L_0=V(x,y,w),\qquad L_\infty=V(z,x,y)
\]
joining the two endpoints to \(p_{c=0}=[0:0:0:0:1]\). We use \(p_{c=0}\) rather than \(p_0\) here to distinguish the projection center from the original longitudinal endpoint.

At the generic point of \(L_0\), work on \(z=1\) and extend scalars to \(k(h)\); the relative equation is \(xh-w=0\) in the actual local curve algebra. Its Cartier intersection multiplicity is the sum of branch orders weighted by \(n_i\). On each normalized branch the orders of \(x,w\) are \(1,4\), hence the order is one; the coefficient \(h\) is generic nonzero. At \(L_\infty\) use \(w=1\), equation \(xh-z=0\); the corresponding orders are \(3,4\), hence three. This is ordinary Cartier multiplicity associativity on the actual CM curve (valid for repeated generic Artin lengths), not a replacement by a reduced equation ideal. Consequently
\[
[\Gamma]=[\widehat Z]+m[L_0]+3m[L_\infty].
\]
The total degree is \(4m+m+3m=8m\), as required. This identifies generic exceptional cycles, not the endpoint intersection schemes or their nilpotent attachments.

At \(c=0\) the center lies on both exceptional lines, and each line is contracted by the rational projection on its domain; there is no globally defined morphism on \(\Gamma\) at this parameter. For \(c\ne0\), the center misses the support of \(\Gamma\): on the center line \(z=x=w=0\), a point with \(y\ne0\) is excluded by the original equations since the \(y\)-vertex is disjoint from \(Z\). The linear projection is then a finite morphism, and the two exceptional lines map isomorphically onto \(V(x,w)\) and \(V(z,x)\) in the target, respectively. For interior parameters,
\[
(\pi_c)_*[\Gamma]=[Z_c]+m[V(x,w)]+3m[V(z,x)].
\]
This is the pushforward fundamental cycle, not necessarily the fundamental cycle of the scheme-theoretic image of \(\Gamma\). The original pullback CI retains its exceptional components even when the shifted graph image itself is pure. It gives no automatic two-equation presentation of \(Z_c\); in particular no assertion that *every* different presentation must carry these residual lines.

## 6. Synthesis and stopping point

Three geometric characterizations of a position on the marked spectral pencil have emerged:
- generating factorability on the original fixed algebra singles out \(xy\);
- the projection center \(p_{c=0}\) is the unique point on the translation center line through which both exceptional lines pass;
- the trace selects the scalar shift by \(-M_1/m\).

The first two are connected by the common graph of the actual equations. The third is the missing connection. The exceptional multiplicities \(m,3m\) depend only on the universal endpoint orders, so the numerical cycle decomposition alone cannot identify the weighted centroid. A consequential next probe, if one exists, must retain the actual equations and the attachments of the graph to the exceptional lines, or an equivalent source constraint on their characteristic polynomial. The question is not general classification of centralizers, nilpotent matrices, support partitions, or all projected images. In particular, for hypothetical sole support the trace-zero parameter sends its only spectral mark to zero, outside the translated interior; do not assume a centered translated-interior realization or use that specialization as a proof.

The new graph is a direct global geometric interface between actual source presentations, spectral translation, and the already established origin-forgetting map. The previous local cusp and liaison examples explain why unmarked module types and generic primary decomposition cannot suffice. The source-based equation comparison remains open. Independent review should check finite graph integrality and purity, the distinction between fixed-algebra and general endomorphism factorizations, Cartier multiplicity and projection scope, and reconcile the canonical research accounts before integration.
