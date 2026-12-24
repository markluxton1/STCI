# The first loss of the fifth coordinate: cubic, linkage and degree bound

## Setting and exact tests

Work over an algebraically closed field of characteristic zero. Use
\(C=[z:x:y:w]=[s^4:s^3t:st^3:t^4]\), \(h=s^2t^2\),
\(q=zw-xy\), \(Q=V(q)\), \(C\sim(1,3)\), \(H=(1,1)\) on \(Q\).
Suppose \(X=V(F_a,G_b)\) is a proper CI with sole support \(C\),
\(5\le a\le b\), \(m=ab/4\), \(\sigma=a+b-4\), \(d=\sigma-1\).
The degree bound follows from the [quartic exclusion](../../results/quartic_carrier_exclusion.md).
For any pure \(C\subseteq Y\subseteq X\), let
\(J_Y=\mathcal I_{C/Y}\), \(N_j=H^0(Y,J_Y(j))\), and let
\(\delta_Y(h)\in H^1(Y,J_Y(1))\) be the lifting boundary.

**Cubic and Tor test.** The section \(h\) lifts precisely when
\[
 T=x^2w-y^2z\in wN_2+zN_2.
\]
Indeed the pencil \(z,w\) has no base point on \(Y\). Corrections
\(T=wA-zB\) with \(A,B\in N_2\) glue \((x^2-A)/z\) and
\((y^2-B)/w\) to a lift; conversely any lift gives those corrections.
The boundary in the pencil sequence
\(0\to J_Y(1)\to J_Y(2)^2\to J_Y(3)\to0\) is \(\delta_Y(h)\)
with a consistent sign.

Set \(R=k[z,w]\), \(N=\Gamma_*J_Y\), \(A_Y=\Gamma_*\mathcal O_Y\).
The finite projection to \(\mathbf P^1\) makes both pushforwards
vector bundles by purity, so both section modules are graded free over
\(R\) by splitting on the line. The image \(B=A_Y/N\) lies in the free
section module of \(C\) with basis \(1,x,y,h\) over \(R\). The first three
basis elements lift and \(zh=x^2,wh=y^2\) lift. Thus \(B\) is their free
span plus \(Rh\) or \((z,w)h\), according as \(h\) lifts or not. In
\[
 \ker(N/(z,w)N\to A_Y/(z,w)A_Y)=\operatorname{Tor}_1^R(k,B)
\]
the failing case has exactly one generator, in degree three, represented
by \(T\) (the syzygy of \(zh,wh\)). Multiplication by \(x,y\) kills this
kernel by degree. The two endpoint planes therefore test one obstruction.

Write \(S_j\) for the ambient degree-\(j\) forms and \(\Gamma_*\) for
the section module in every integral twist. For a quadric \(P\), the class \(v_Y(P)=[P/(zw)]\in H^1(\mathcal O_Y)\)
has a unique preimage in \(H^1(J_Y)\) because constants lift and
\(H^1(\mathcal O_C)=0\). In the fixed representatives
\(x^2,xy,y^2\) modulo \((z,w)S_1\), multiplication in the nilpotent
cohomology gives rows \((0,0,-\delta_Y(h))\) and
\((\delta_Y(h),0,0)\) for \(z,w\) respectively. This follows from the
local lifts \(x^2/z,y^2/w\), subtracting their reductions as in the
cubic test; for \(xy\), subtract \(1\) to obtain \(-q/(zw)\).
The two rows have rank zero or two. The trace on the full finite CI
of \(P/(zw)\) is \((0,4M_1,0)\), where \(M_1=m\) here, by the
four longitudinal conjugates. Adding \(czw\) changes the trace by
\(4mc\) without changing the cohomology: the trace row needs fixed
representatives. The additive period is the [spectral cusp period](../torus/spectral_cusp_pole_and_addition.md),
not the genus-one curve on \(Q\). With the fixed trace row the
three-row ranks on a singleton are one and three before and after loss.
For translated cycles the trace of \((A x+B y)^2/(zw)\) is
\(8ABM_1\) by the same conjugate calculation, so if \(M_1\ne0\)
the isotropic lines are exactly \(x,y\). On the full singleton
\(N_2(X)=kq\) by Koszul and the unique containing quadric.

**Complementary test.** Write \(W=X:C\), \(Z'=X:Y\); residuals are taken
inside the Gorenstein CI. The dual of \(H^1(J_X(1))\) is
\(H^0(W,\mathcal O_W(d))\): dualize the ideal sequence using
\(\mathcal Ext_X^1(\mathcal O_C,\mathcal O_X)=0\) by local CM duality.
The [once-linked calculation](incoming_coordinate_sections.md#the-boundary-in-every-twist)
identifies its quotient modulo ambient degree-\(d\) sections with the
dual missing coordinate line. Fix \(\tau\) pairing to one with \(h\).
The dual of the quotient \(J_X\to J_Y\) embeds as sections on \(W\)
vanishing on \(Z'\): a multiplier factors exactly when it kills
\(\mathcal I_{Y/X}\). Naturality then gives
\[
 \delta_Y(h)\ne0\iff (\tau-P)|_{Z'}=0
 \quad\text{for some ambient form }P\text{ of degree }d.
\]
In particular \(H^1(\mathbf P^3,\mathcal I_{Z'}(d))=0\) suffices.
In the one-block case \(X:X_i=X_{m-i}\), so \(i_*=m-\nu\), with
\(\nu\) the largest \(j\) for which \(\tau\) agrees with an ambient
form on \(X_j\) (allow \(X_0=\varnothing\)).
This is linkage duality for pure unmixed CM curves, not an ACM assertion
on the intermediate curve (Migliore--Nagel, [Corollary 5.11](https://arxiv.org/abs/math/0205161)).

## Uniform bound by residual interpolation

Let \(X_i\) be the pure truncation by the \(i\)-th nilradical power
as in [R-0170](../../results/early_fifth_coordinate_loss.md), and let
\(i_*\) be the first index at which \(h\) does not lift. Put
\[
 k_0=\left\lfloor\frac{3a+2b-11}{6}\right\rfloor.
\]
Then \(2\le i_*\le m-k_0\). If the generic transverse embedding dimension
is two or \(q\) is zero in the generic first conormal quotient, the pure
second truncation contains \(2C\subset Q\): this holds generically and hence globally
by purity of \(2C\). All its linear sections are ambient, since
\(H-2C=(-1,-5)\) is acyclic. In the remaining case \(q\) is a generic
parameter of the generically curvilinear algebra. In that case the stronger
conclusion is \(H^0(X_{m-k_0},\mathcal O(1))=\langle z,x,y,w\rangle\).

For this case the saturated successive layers have degree \(-n_i\)
on \(\mathbf P^1\), with \(n_0=0,n_1\le7\),
\(n_{u+v}\le n_u+n_v\) when \(u+v<m\), and
\(n_j+n_{m-1-j}=n_{m-1}=4\sigma+2\) by
[perfect saturated pairing](curvilinear_genus_and_defects.md#2-direct-proof-of-the-saturated-duality-and-effective-defects)
and the balanced conormal. Manolache's [duality theorem and Remark 2](https://imar.ro/journals/Revue_Mathematique/pdfs/2023/1-2/10.pdf)
supply the same free-type quasiprimitive duality. For \(1\le j\le k_0\),
write \(m-1=pj+r\), \(0\le r<j\). Then \(4\sigma+2\le pn_j+7r\)
forces \(n_j>0\), since \(k_0\le\sigma/2\) and \(p>0\).

The pure residual to \(Q\) in \(X_v\) is \(X_{v-1}\) by generic
calculation and purity (\(X_0=\varnothing\)). The trace ideal is
\(c\mathcal I_{Z_v/Q}\) with \(c\) cutting \(C\), and \(Z_v\) finite.
The residual sequence
\[
 0\to\mathcal I_{X_{v-1}}(e-2)\xrightarrow{q}
 \mathcal I_{X_v}(e)\to\mathcal I_{Z_v/Q}(eH-C)\to0
\]
gives \(\ell Z_v=8(v-1)-n_{v-1}\) by subtracting Hilbert polynomials
\(\chi(\mathcal O_{X_v}(e))=\sum_{i<v}(4e+1-n_i)\). Moreover
\(Z_v\subset(v-1)C\) from the inclusion of the ordinary power ideal.
The full finite trace \(Z_m=V_Q(f,g)\), with \(F|_Q=cf,G|_Q=cg\),
is a CI of classes \(A=(a-1,a-3),B=(b-1,b-3)\); neither restriction
vanishes identically (the other could not cut an equal-bidegree divisor
supported on \(C\)). The single-block complementary trace colon is
already proved, more generally, in
[occupied-quadric residual linkage](../torus/occupied_quadric_residual_linkage.md#complementary-residual-schemes).
It is not needed for the following estimate.

We prove \(H^1(\mathcal I_{X_{k_0}}(d))=0\) by the residual sequence,
at stages \(v=k_0-j,e=d-2j\), \(0\le j<k_0\).
For \(e\ge3v-1\), successively residualize \(Z_v\) against \(C\).
Trace lengths on \(C\) are nonincreasing (multiplication by \(c\) gives
the surjections on the respective graded quotients), hence the \(l\)-th
trace has length at most \(8(v-1)/l\). The line bundle on \(C\) at this
step has degree \(4e-6l\), and
\[
 8(v-1)\le l(4e-6l+1)\qquad(1\le l\le v-1)
\]
by concavity and checking the two endpoints. Thus each trace has zero
first cohomology. The final bundle \(\mathcal O_Q(e-v,e-3v)\) has zero
first cohomology too (also when \(v=1\)).

Put \(J=\lfloor(a-5)/2\rfloor\).
Since \(k_0=\lfloor(d+2+J)/3\rfloor\), this easy range includes
\(j>J\). Otherwise set \(\alpha=a-3-2j\ge2\), so
\(e=\alpha+b-2\) and \(D=eH-C\).
Suppose \(H^1(\mathcal I_{Z_v/Q}(D))\ne0\).
The bidegrees give \(H^1(Q,D)=H^1(Q,D-A)=H^1(Q,D-B)=0\).
The Koszul boundary for \(Z_m\) and Serre duality identify the dual
of its evaluation cokernel as the image of sections of
\(K_Q+A+B-D=(2j+2,2j)\) under the adjunction trace. The functional
on the smaller evaluation cokernel pulls back by restriction from
\(Z_m\). Perfect finite Gorenstein duality (equivalently the
Cayley--Bacharach residue pairing) supplies a section \(U\) of that
bidegree, nonzero on \(Z_m\), annihilating \(\mathcal I_{Z_v}/\mathcal I_{Z_m}\).
Consequently multiplication by \(U\) on the finite CI has image length
\(\ell(Z_m:U)\le\ell Z_v\).

On \(Q\) cancel \(P=\gcd(f,U)\), putting \(f'=f/P,U'=U/P\).
Coprimality of \(f,g\) makes \(P\) regular on the Cartier divisor
of \(g\); thus \(Z_m:U=V_Q(f',g):U'\).
If \((u,l)\) is the bidegree of \(f'\), then
\(\alpha\le u\le a-1,\alpha\le l\le a-3\).
The length difference removed by the colon is at most
\(f'\cdot U'\) because these have no common curve. Hence
\[
 \ell(Z_m:U)\ge u(e-1-l)+l(e+1-u)\ge 2\alpha(b-2).
\]
The bilinear expression minimizes at a corner of the indicated
rectangle; relative to the lower corner its other values differ by
\((a-1-\alpha)(b-3-\alpha)\), \((a-3-\alpha)(b-1-\alpha)\),
and \(2(b-a)(a-2-\alpha)\), all nonnegative.
Finally \(6(v-1)\le2b+3\alpha-8\) and
\(2\alpha(b-2)-\frac43(2b+3\alpha-8)=(2\alpha-\frac83)(b-4)>0\).
This contradicts \(\ell Z_v\le8(v-1)\). The residual induction ends
at the ideal of the empty curve, proving the vanishing.
The residual linkage \(X:X_{k_0}=X_{m-k_0}\) follows at the generic
point and by purity; the ideal of \(X_{k_0}\) in \(X\) is
\(\omega_{X_{m-k_0}}(-\sigma)\).
The vanishing implies injectivity on first cohomology of its inclusion
in \(\mathcal O_X(d)\); duality gives surjectivity of the degree-one
restriction from \(X\), as claimed. (The inequalities \(k_0<m-1\)
and \(k_0\le\sigma/2\) follow immediately for \(5\le a\le b\).)

This is a conditional arbitrary-degree bound, weaker than the
third-stage bound in the two bidegrees of R-0170. It does not assume
primitive layers at special points, nor exclude a pair. The
\(\mathcal O_X\)-dual section test applies without the one-block
assumption; the uniform vanishing uses the one-block case only.

## Provenance

Original version-0 Library note `STCI-rank-jump.tex`, pages 1--6.
The cubic, Tor and complementary tests are distinct from the early graph
relation; the stronger existing finite trace linkage replaces the original
ancillary colon proof. The quantitative residual interpolation is the new
bounded application of standard duality, not a new duality theorem.
