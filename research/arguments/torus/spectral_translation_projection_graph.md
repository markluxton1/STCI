# Spectral translation and the common projection graph

Adjoining \(h=zw/x\) puts all spectral translations on one quadric threefold. The strict graph retains the actual generic algebra. The pullback of the original equations also contains two exceptional lines. At one endpoint their geometry marks the distinguished spectral zero in the pencil of tangent directions to the strict graph.

## 1. One graph for all translated projections

Let \(k\) be algebraically closed of characteristic zero and \(Z=V(F_a,G_b)\subset\mathbf P^3_{[z:x:y:w]}\) a proper homogeneous CI with entire cycle
\[
[Z]=\sum_i n_i[C_{[w_i:u_i:v_i]}],\qquad
C_{[w_i:u_i:v_i]}=[w_is^4:w_is^3t:u_ist^3:v_it^4],\qquad
w_iu_iv_i\ne0,\quad ab=4m,\quad m=\sum_i n_i.
\]
Use the binary specialization \(\mathcal H(A,B_2)=\prod_i(v_iA-u_iB_2)^{n_i}\) of the homogeneous Chow form, with \(A=xy,\ B_2=zw\). On the finite spectral chart write \(q_i=u_i/v_i\), \(M_1=\sum_i n_iq_i=-h_1/h_0\). The center \(V(z,w)\) is disjoint from \(Z\), so \(E=k[z,x,y,w]/(F,G)\) is finite graded free over \(B=k[z,w]\) by Cohen–Macaulayness.

On \(x\ne0\), the shift \(y\mapsto y+c zw/x\) is invertible by replacing \(c\) with \(-c\). Its graph projections are
\[
\mathscr Q=V(xh-zw)\subset\mathbf P^4_{[z:x:y:w:h]},
\qquad \pi_c:[z:x:y:w:h]\mapsto[z:x:y+ch:w].
\]
In the generic algebra \(E_K\), \(K=\operatorname{Frac}B\), the element \(h=zw/x\) is integral over \(B\). On each reduced component \(h^4=(v_i/w_i)zw^3\); the product of the corresponding monic relations has nilpotent value in the generic algebra. A power therefore vanishes. Thus \(\widehat E=E[h]\subset E_K\) is finite and torsion-free over \(B\). It is the closure of the graph on \(x\ne0\). Its projective curve \(\widehat Z\) is pure since the finite algebra over \(\mathbf P^1_{[z:w]}\) is locally free. Its fundamental degree is \(ab\) with the degree-one polarization.

The centers \(p_c=[0:0:-c:0:1]\) lie on \(V(z,x,w)\), a line disjoint from \(\widehat Z\) by finiteness over the longitudinal base. The projections are finite and are isomorphisms onto their images on \(x\ne0\), where they retain all the original generic lengths. The scheme image \(Z_c\) has homogeneous coordinate ring \(B[x,y+ch]\subset E_K\). On the translated interior, substitution on each normalized branch gives
\[
[w_i:u_i:v_i]\mapsto[w_i:u_i+cv_i:v_i],\qquad
M_1(Z_c)=M_1(Z)+mc .
\]
This realizes the affine translation of the spectral marks and preserves the full generic algebra. The images can have different endpoint lattices and arithmetic genera. The [binomial quartet](spectral_translation_quartet_projection.md) gives explicit projection defects and the resulting flat limit. Parameters with \(u_i+cv_i=0\) leave the translated interior.

## 2. Pull back the original equations

The full pullback \(\Gamma=V(F,G,xh-zw)\subset\mathbf P^4\) is a proper CI of type \((a,b,2)\). Indeed \(x\) is a nonzerodivisor in \(E\) and \(xh-zw\) is a nonzerodivisor after adjoining the indeterminate \(h\). On \(x\ne0\) this agrees with the graph. Over \(x=0\) it has the two extra lines
\[
L_0=V(x,y,w),\qquad L_\infty=V(z,x,y)
\]
through \(p_{c=0}\). They lie over the two endpoints of \(Z\).

At the generic point of \(L_0\) use \(z=1\). The relative Cartier equation is \(xh-w=0\), whose order on each normalized branch over \(k(h)\) is one because the orders of \(x,w\) are \(1,4\). For \(L_\infty\), on \(w=1\) the equation \(xh-z=0\) has order three by the orders \(3,4\). Cartier multiplicity associativity weights these orders by the actual generic lengths. Hence
\[
[\Gamma]=[\widehat Z]+m[L_0]+3m[L_\infty].
\]
At \(c=0\) the rational projection contracts the two lines where it is defined. The original equations exclude the \(y\)-vertex. Hence \(p_{c=0}\) is the only point of the center line on \(\Gamma\), and the center misses the full pullback when \(c\ne0\). The finite projection maps the extra lines isomorphically onto \(V(x,w)\) and \(V(z,x)\) in the target. At interior parameters the pushforward cycle is
\[
(\pi_c)_*[\Gamma]=[Z_c]+m[V(x,w)]+3m[V(z,x)] .
\]
This computes the pushforward of the full original-equation cycle. The strict graph supplies the scheme image \(Z_c\), whose possible CI presentations require separate analysis.

## 3. The marked tangent directions at the endpoint

On \(w=1\) the equation \(z=xh\) expresses the full pullback as the finite plane-projection base change in the chart of the blowup of \((x,z)\) with coordinate \(h=z/x\). Over the endpoint this chart gives the algebra \(L\) of the [cusp trace calculation](marked_cusp_trace_modules.md#the-full-pullback-and-opposite-endpoint-comparison). Its strict graph is obtained by removing \(x\)-torsion. The analogous chart at \(z=1\) is the blowup chart \(w=xh\).

At \(p_\infty\) a normalized branch of the strict graph has
\[
x=(w_i/v_i)h^3,\qquad y=q_i h .
\]
Its tangent direction lies in the pencil \([h:y]\) and has slope \(q_i\). The exceptional line \(L_\infty\) itself has direction \(y=0\), marking the distinguished zero in this pencil.

To include repeated structures, let \(A_\infty\) be the completed local algebra of the strict graph at this endpoint. The function \(h\) is a parameter of order one on every reduced branch, and \(A_\infty\) is finite free of rank \(m\) over \(k[[h]]\). In the blowup chart of the endpoint with denominator \(h\), the elements \(x/h,y/h\) are integral by their reduced values \((w_i/v_i)h^2,q_i\) and the generic nilradical. Thus \(A_\infty[x/h,y/h]\) remains finite free of rank \(m\) over \(k[[h]]\). On its special fiber the characteristic polynomial of \(y/h\) is \(\prod_i(\lambda-q_i)^{n_i}\), by the generic characteristic polynomial and freeness. This realizes the weighted spectral divisor as tangent directions on the original strict graph, with their actual generic lengths. The shear moves the slopes by \(c\).

## 4. The fixed algebra marks the same origin

The [first-order shear comparison](factorable_frame_shear.md)
shows that the one-sided shift cannot descend to a flat
embedded deformation with the given original CI as special fiber.

In \(E\), multiplication by \(U=xy\) is a degree-two operator. Its characteristic polynomial over \(K\) is \(\prod_i(\lambda-q_i zw)^{4n_i}\) and its trace is \(4M_1zw\), since projection to \([z:w]\) has degree four on each component. The spectral relation \(\mathcal H(U,zwI)=0\) holds by the generic local lengths and torsion-freeness. For sole support on the fixed quartic, \(U=zwI+N\) with \(N^m=0\).

There is no linear or quadratic form in the actual ideal. A translated quartic spans \(\mathbf P^3\) and has a unique smooth quadric carrier. A quadratic form in the CI ideal would be a generator and a common carrier. All supported quartics on it have the same ruling class \((1,3)\) up to a common interchange, so their positive sum cannot be the divisor of type \((b,b)\) cut by a second generator. In particular \(E_1,E_2\) agree with the ambient polynomial ring in those degrees.

In the pencil spanned by \(U\) and \(zwI\), the only operators that factor as multiplication by two degree-one elements correspond to \(xy\) and \(zw\). Every other quadratic form in the pencil has rank four. Only the factors of \(xy\) generate \(E\) over \(B\). More explicitly, holding \(X\) equal to multiplication by \(x\), any degree-one \(B\)-linear operator satisfying \(XY_c=U+c zwI\) must equal \(Y+c zwX^{-1}\) over \(K\), where \(Y\) is multiplication by \(y\). It commutes with the regular multiplication algebra. If it extends to \(E\), it is multiplication by its value at the unit. For \(c\ne0\) this would require \(zw\in xE_1\), contradicting the absence of quadratic relations. The same holds with \(Y\) fixed.

Over \(K\), \(K[X,Y+c zwX^{-1}]=K[X,Y]\) by Cayley–Hamilton. The centralizer of \(U+c zwI\), the generic algebra and its cyclic unit are unchanged by the shift, while the trace changes by \(4mc zw\). The distinguished factorable point \([U]\) agrees with the center through both exceptional lines and with slope zero at \(p_\infty\). Balance is the equality with the trace-zero point \([U-(M_1/m)zwI]\). The multiplicities \(m,3m\) of the exceptional lines are fixed by the endpoint orders. The [quartic–quintic counterexample](../../results/quartic_quintic_nonzero_first_moment.md) has \(M_1/m=1/5\), so the two distinguished points can differ on an actual source. For sole support the trace-zero shear sends the one mark to zero, on the boundary of the translated interior.
