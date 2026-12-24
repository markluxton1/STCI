# The last line family and its differential

This is a proposed alternative conclusion to the [line-scroll argument](../../scrolls/all-scrolls.md). It covers \(r=1\) without a separate theorem on quartic surfaces. It arose during the proof audit and needs a different verifier if used.

Work over an algebraically closed field of characteristic zero with the given fixed quartic \(U(x)=(1,x,x^3,x^4)\) on its finite chart. Keep the hypothesis of one actual homogeneous mate \(G\) of positive degree \(b\), with every ruling meeting its zero set solely at the marked point. Use the [ruling reduction](../../scrolls/ruled.md) and allow \(r=\deg x\ge1\) on the normalization \(B\) of the curve of distinct lines.

Sections 2 and 3 on comparing distinct sheets are needed only for \(r\ge2\). For \(r=1\) there are no other points in a marked fiber. In Sections 4 and 5 the calculations with two parameters on the same branch remain valid even for a cone. They only use the following fact on the lifted arc where the marks differ. Proportionality with ratio \(\mu\) in the quotient by the two marked vectors gives
\[
 V_t+c_t U(x_t)=\mu V_c+c_c U(x_c)
\]
over the fraction field of the arc. Applying the binary restriction of \(G\) gives \(G(V_t)=\mu^b G(V_c)\), so \(\mu\) must be a unit. This needs no assumption that general pairs of lines are skew. In each use of a simple leading zero the displayed initial coefficient already ensures that the determinant is nonzero as a series before lifting. The global counts, the fixed-trisecant exclusions and the degree contradictions for a high tangent thus also apply when \(r=1\).

At the end of Section 6, put \(a=2\theta\ne0\). There are tangent rulings above \(x=a\), so \(w=\lambda x\) and \(w(a)=a^3\) imply \(\lambda=a^2\). On the generic ruling,
\[
 a^2x=x^3+\frac{x+a}{2}\alpha,\qquad
 \alpha=-2x(x-a),\qquad \beta=\frac{3x+a}{2}\alpha .
\]
Consequently the ruling is spanned by \(U(x)\) and
\[
 V(x)=(0,1,x^2+2ax,x(x+a)^2).
\]
These two polynomial vectors are independent at every finite \(x\). Their span agrees with the given ruling everywhere on \(x^{-1}(\mathbf A^1)\) since the Grassmannian is separated. In particular there is no exception at \(x=-a\). The map \(x\) is onto and the point of \(V(x)\) differs from the mark. Hence the polynomial \(G(V(x))\) has no affine root, so is a nonzero constant \(c\).

Write \(\Phi(x,T)=U(x)+(T-x)V(x)\). The actual restriction and direct differentiation with \(T\) held fixed give
\[
 G(\Phi(x,T))=c(T-x)^b,\qquad
 \partial_x\Phi=(0,0,2,3x+a)\bigl(T(x+a)-2ax\bigr).
\]
Differentiate the first identity in \(x\) and then set \(T=2ax/(x+a)\) over \(k(x)\). The left derivative vanishes by the second identity. The right derivative is
\[
 -bc\left(\frac{x(a-x)}{x+a}\right)^{b-1}\ne0.
\]
Thus even this last family fails the homogeneous restriction. Geometrically the parametrization has a zero derivative in the base direction away from the marked section, while the required power of the moving linear factor has a nonzero derivative there.
