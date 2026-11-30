# Two-sided spectral toric boundary jets do not determine source isotropy uniformly in degree

**Scoped independent correctness review (2026-11-30):** reconstructed properness and finite freeness, reducedness of the unperturbed arrangement, both full flat ideals and finite boundary jets, the residue and multiplication traces, and the residual-support calculation. The two-slot strengthening below was independently checked by direct normal-form reduction. This compares actual proper equation pairs, not examples violating UM1. It sharpens the information-loss warning in [relative tropical spectral limits](relative_tropical_spectral_limits.md) and differs from the [fixed center-jet](sole_support_first_jet_gate.md) and [fixed-depth determinant](../../results/fixed_depth_determinant_incidence.md) controls: here both ends of an ambient toric degeneration are fixed to finite order while center jets vary.

## Question and established input

Does the full initial ideal for the spectral-character-preserving projective action, or its finite-order boundary deformations in both directions, force the source residue pairing to vanish? The [spectral–Jacobian theorem](spectral_jacobian_first_jet_bridge.md) identifies that pairing with twice the first moment on the entire translated-cycle locus. It is defined on all proper pairs disjoint from the projection center, but that identification requires the entire-cycle hypothesis. The classical flat regular-sequence degeneration applies when the special forms remain coprime: the relative Koszul resolution is fiberwise exact, or equivalently the initial ideal contains the two leading forms and their CI quotient already has the original Hilbert series. No general tropical intersection theorem identifies the first moment with a stable intersection number. Osserman–Payne, [Lifting tropical intersections](https://arxiv.org/abs/1007.1314), treats intersections of expected dimension and multiplicities; Osserman–Rabinoff, [Lifting non-proper tropical intersections](https://arxiv.org/abs/1109.5733), treats complementary codimension finite intersections with compactification and stable multiplicity. Neither controls this additive source pairing from cycle multiplicities alone.

## A two-sided arbitrarily deep control

Work over an algebraically closed characteristic-zero field. Put \(D=4d\), \(d\ge2\), choose \(1\le j<d\), and \(Q=x_0x_3-x_1x_2\). For scalars \(\lambda,\mu\) define
\[
 \begin{aligned}
 F_\lambda&=x_1^D-x_0^{3d}x_3^d+
 \lambda x_0Q x_1^{D-j-2}x_2^{j-1},\\
 G_\mu&=x_2^D-x_0^dx_3^{3d}+
 \mu x_3Q x_1^{j-1}x_2^{D-j-2}.
 \end{aligned}
\]
Both contain \(C=C_{1,1}\). Their restrictions to \(L=V(x_0,x_3)\) are \(x_1^D,x_2^D\); hence they are coprime and proper, and their finite projection algebra over \(k[x_0,x_3]\) is free. For \(\lambda=\mu=0\) the entire cycle is a reduced arrangement: substitution on the dense torus gives \(v^d=1,\ u^{4d}=v^{3d}=1\), with \(4d^2\) distinct parameters. These components exhaust degree \(D^2\); purity and multiplicity one give reducedness.

Use the spectral-preserving action \(A(t)=\operatorname{diag}(t,t,1,1)\). The weight is total degree in \(x_0,x_1\); the two binomials have weight extremes \(3d,4d\) and \(0,d\). The perturbations have weights \(4d-j,j\), respectively. Consequently the normalized equations for \(A(t)\) are
\[
 \begin{aligned}
 F^+_t&=x_1^D-t^d x_0^{3d}x_3^d+
 \lambda t^j x_0Q x_1^{D-j-2}x_2^{j-1},\\
 G^+_t&=t^d x_2^D-x_0^dx_3^{3d}+
 \mu t^{d-j} x_3Q x_1^{j-1}x_2^{D-j-2},
 \end{aligned}
\]
and for \(A(t)^{-1}\) are
\[
 \begin{aligned}
 F^-_t&=t^d x_1^D-x_0^{3d}x_3^d+
 \lambda t^{d-j} x_0Q x_1^{D-j-2}x_2^{j-1},\\
 G^-_t&=x_2^D-t^d x_0^dx_3^{3d}+
 \mu t^j x_3Q x_1^{j-1}x_2^{D-j-2}.
 \end{aligned}
\]
The special forms in each case are coprime. The full initial ideals are therefore
\[
 I_+=(x_1^D,x_0^dx_3^{3d}),\qquad I_-=(x_0^{3d}x_3^d,x_2^D).
\]
Both are independent of \(\lambda,\mu\), as are the full normalized families modulo \(t^{N+1}\) whenever \(N<\min(j,d-j)\). This holds as schemes, not just cycles. Choosing \(d\ge2N+2,\ j=N+1\) achieves arbitrary prescribed \(N\) by increasing degrees.

The first normal coefficients along the disjoint line are
\[
 p=-\lambda x_1^{D-j-1}x_2^j,\qquad
 s=-\mu x_1^jx_2^{D-j-1},\qquad q=r=0.
\]
Thus the actual center pairing is
\[
 \Omega=\operatorname{Res}_{x_1^D,x_2^D}(ps-qr)=\lambda\mu.
\]
For every prescribed finite boundary depth \(N\) there is therefore one fixed bidegree and a family of actual proper containing pairs with the same full two-sided toric limit jets as a reduced translated CI and arbitrary \(\Omega\). This is not a claim that no finite depth depending on the bidegree suffices.

## The mixed multiplication trace also varies

Write \(E=k[x_0,x_1,x_2,x_3]/(F_\lambda,G_\mu)\), finite free over \(T=k[x_0,x_3]\). The rectangle basis \(x_1^h x_2^k\), \(0\le h,k<D\), follows by reduction in total fiber degree and comparison of the free ranks (or the relatively prime leading monomial criterion). In multiplying by \(x_1x_2\), a diagonal coefficient must reduce total fiber degree by exactly two. The only degree-drop-one substitutions are
\[
 x_1^D\rightsquigarrow \lambda x_0x_1^{D-j-1}x_2^j,
 \quad
 x_2^D\rightsquigarrow \mu x_3x_1^jx_2^{D-j-1}.
\]
All other substitution terms reduce fiber degree by at least three. A diagonal contribution requires one of each substitution, since their exponent shifts sum to \((-1,-1)\); each contributes \(\lambda\mu x_0x_3\). For the first substitution to be an \(x_1^D\) reduction requires \(h=D-1,\ k\ge D-j-1\); for the other order requires \(k=D-1,\ h\ge D-j-1\). There are \(2j+1\) indices in their union, counting the overlapping corner once. The resulting trace is
\[
 \operatorname{Tr}_{E/T}(x_1x_2)=(2j+1)\lambda\mu x_0x_3 .
\]
In particular even the generic mixed trace (the Chow mixed coefficient on the fixed section) is not determined by the two boundary jets uniformly in degree. Its normalized scalar is not \(4M_1\) on the residual pairs, because the entire-cycle hypothesis fails. The distinct ratio between trace and residue also explicitly shows that the translated-cycle Jacobian membership is a genuine extra condition in this family.

## Verify residual support and scope

For \(\lambda\mu\ne0\), substitution on any entire translated quartic gives, after dividing by the intrinsic monomial factors,
\[
 1-v^d+\lambda(v-u)u^{j-1}\,r^{2j-1},\quad
 u^D-v^{3d}+\mu(v-u)v u^{D-j-2}\,r^{1-2j}.
\]
The distinct intrinsic weights force \(u=v\), \(v^d=1\); conversely these \(d\) translates occur. At each such parameter the determinant of the transverse derivatives is a Laurent polynomial in \(r\) with nonzero constant coefficient \(dD v^{d-1}u^{D-1}\): the two perturbation gradient rows are proportional to \(d(v-u)\) at \(u=v\), so their mixed product cancels; cross terms have weights \(\pm(2j-1)\). Hence each translated component has generic multiplicity one. The remaining cycle has positive degree \(D^2-4d\), and is not a union of translated quartics. The construction cannot decide whether the full-support incidence forces \(\Omega=0\).

There is also loss of spectral information even within actual reduced translated CI pairs: replace the two unperturbed binomial coefficients by arbitrary nonzero \(c,e\). The same two full initial ideals occur while the spectral roots and binary polynomial vary (\(v^d=c^{-1}\), \(u^D=e v^{3d}\)). This is not a zero versus nonzero moment counterexample; the moments of all those arrangements vanish by the existing invariant theorem.

## Matching all five low trace values at arbitrary boundary depth

The boundary control can also satisfy every linear and quadratic trace value in the [actual-source compatibility theorem](second_layer_source_compatibility.md#5-uniform-compatibility-on-every-binary-ci-center), including its leading spectral–Jacobian condition. Write \((z,x,y,w)=(x_0,x_1,x_2,x_3)\). For a prescribed \(N\ge0\), choose
\[
j=N+1,\qquad k=N+3,\qquad d=2N+4,\qquad D=4d,
\]
and put
\[
T_h=zQx^{D-h-2}y^{h-1},\qquad U_h=wQx^{h-1}y^{D-h-2}.
\]
For any scalar \(\theta\), define
\[
\begin{aligned}
F&=x^D-z^{3d}w^d+T_j+T_k,\\
G&=y^D-z^dw^{3d}+A U_j+B U_k,\\
A&=\frac{(2k-1)\theta}{2(k-j)},\qquad
B=-\frac{(2j-1)\theta}{2(k-j)}.
\end{aligned}
\]
These are proper containing pairs with the same center \((x^D,y^D)\). Each slot has boundary orders \(h,d-h\); their minimum is \(N+1\), so both full normalized ideals agree with the reduced unperturbed CI modulo \(t^{N+1}\). The center residue is \(\Theta=A+B=\theta\), while
\[
\operatorname{Tr}(x)=\operatorname{Tr}(y)=
\operatorname{Tr}(x^2)=\operatorname{Tr}(y^2)=0,\qquad
\operatorname{Tr}(xy)=\bigl((2j+1)A+(2k+1)B\bigr)zw=2\theta zw.
\]
Here is a direct verification of the trace coverage. There are no second normal layers. The degree-drop-one substitutions for an \(F\)-slot \(h\) and a \(G\)-slot \(\ell\) change fiber exponents by \((-h-1,h)\) and \((\ell,-\ell-1)\). A mixed diagonal contribution when multiplying by \(x^\alpha y^{2-\alpha}\) therefore requires \(\ell-h+\alpha=1\). The separated slots admit only the matched case \(\alpha=1,\ell=h\); it has the already computed weight \(2h+1\). Two substitutions from the same equation cannot contribute to any quadratic diagonal because all slots are positive. The linear diagonals would require slot zero, also absent. All other reductions drop fiber degree at least three. The [leading-class equivalence](second_layer_source_compatibility.md#3-the-leading-spectraljacobian-test-and-its-normalization) consequently gives \(\Delta\in(F,G)+(z,w)^3\).

Residual support persists for every \(\theta\). The restriction of \(F\), divided by its intrinsic monomial, is
\[
1-v^d+(v-u)u^{j-1}r^{2j-1}+(v-u)u^{k-1}r^{2k-1}.
\]
Its distinct powers force \(u=v,\ v^d=1\), and \(G\) contains all those \(d\) translates. At them all perturbation gradient rows are proportional to \(d(v-u)\). Their products cancel, and the cross terms have only the nonzero powers \(\pm(2j-1),\pm(2k-1)\); the transverse determinant retains the same nonzero constant term as above. Thus every translated component has multiplicity one and the remaining degree \(D^2-4d\) lies outside the translated family. Even these five exact low trace values, their equivalent leading Jacobian class, and arbitrarily deep two-sided boundary jets together leave the source residue arbitrary.

## Consequence and reassessment

The spectral-character kernel in the ambient projective cocharacter lattice has rank two, generated by the block action \((1,1,0,0)\) and the intrinsic action \((0,1,3,4)\). Varying the lift of the spectral ray by the intrinsic action can expose the perturbations: their relative intrinsic weights are \(\pm(2j-1)\). Thus the example does not rule out compatibility between the different lifted initial ideals, the full support-recognition identities, or all-degree exact information. But the intrinsic-direction full-ideal framework already exists; a continuation must identify a new relation *between* the lifts, not simply recompute it in another coordinate system.

The result is a uniform-depth negative control for the block-action comparison, even combined with all five low trace tests and the leading spectral–Jacobian class. Ordinary tropicalization, augmentation by the sum, and these boundary jets provide no independent source vanishing mechanism. Exact translated-support incidence and compatibility across the kernel's different lifts remain possible sources of additional relations, but the existing residue, norm and intrinsic-torus identities must be accounted for before such a relation supplies new information. Non-isotrivial families inside actual source moduli are another bounded alternative whose existence and coefficient behavior would require proof. These are open comparisons, not additional selected research tasks.
