# The filtered defining ideal on the broken quadric: exact gluing and cancellation

30 December 2026 · Research note · characteristic-free in the split-quadric local model

## Conclusion

The possible failure of flatness on an individual thickened component does not prevent exact gluing of the **actual pulled-back module and embedded ideal**. In the local equation \(q=x_1x_2x_3\), partition monomials into strings joined by multiplication by \(q\). On each string there is an attachment component where the entire string survives. The augmented thickened-component gluing complex is consequently locally split over the original normal-parameter ring before any coefficients are chosen. It remains exact for the pullback of an arbitrary module, including nonfree ideal modules, and for the images and induced normal filtrations of maps between them.

We obtain a canonical separation at every normal step. Genuine new initial equations are the successive jumps of the **original colon ideals restricted to the quadric**. On a component, the additional normal-action kernel is precisely the next actual normal layer tensored with the boundary line bundle forced by the intersection geometry. Thus it is not a fixed length that can be subtracted from every defining pair. The all-order discrepancy of the embedded ideal is also the familiar Tor/cancellation module, and its graded pieces are successive differences of the same colon filtration. These results address the nonflat-module comparison left open in the preceding note without imposing a degree or multiplicity bound, or seeking an STCI obstruction.

## 1. Inputs and what is already known

Use \(e:Y\to\mathbf P^3\), the flat universal joining-line evaluation of STCI-moving-axes-universal-base-scheme.md. Put \(\mathcal L=e^*\mathcal O(1)\), \(D=e^*Q=\sum_i D_i\), where the four \(D_i\) are the two endpoint and two ruling components, and \(B_i=(D-D_i)|_{D_i}\) is their attachment boundary. On the affine charts proved there, the two target coordinates along the quadric are independent of the three source normal coordinates, and the third target coordinate is the product \(q=x_1x_2x_3\). Some factors may be units locally. We use the entire map, not merely the associated graded of its normal cone.

Classical exact gluing for a distributive family of submodules or ideals is treated by Maszczyk, [Distributive lattices and cohomology](https://arxiv.org/abs/0811.3997): the alternating complex built from the sums of a finite distributive lattice of subgroups resolves their intersection. Monomial ideals give a standard instance. That theorem explains the structure-sheaf gluing used in the previous note. Exactness after arbitrary base-module tensor products is the usual notion of purity (e.g. Dauns, [Modules and Rings, ch. 18, Purity](https://www.cambridge.org/core/books/abs/modules-and-rings/purity/4730E24F37B882EFC602B79C14628202)); a split exact complex certainly has this property. The two-periodic resolution with maps \(q^\ell,q^{n-\ell}\) is the elementary rank-one matrix factorization of \(q^n\), within Eisenbud's [Homological algebra on a complete intersection](https://ssather.people.clemson.edu/fa11/790-3/eisenbud.pdf), Theorem 6.1 and the matrix factorization construction. It computes the usual Tor discrepancy of an ideal inclusion after reduction. No new general purity or hypersurface-resolution theorem is claimed here.

The project's existing [occupied quadric colon filtration and residual layers](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/arguments/torus/occupied_quadric_residual_layers.md), with [R-0165](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/results/occupied_quadric_layer_budget.md) and R-0166–0167, already identifies colon restrictions, their divisorial and finite residual parts, and genuine degree and linkage constraints in its stated actual-pair scope. The [actual-column normal-action defect](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/arguments/normal-geometry/punctual_quadric_extensions.md), §6, already gives an explicit top quotient for a hypothetical sole-supported pair. The [higher-order pencil attachments](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/arguments/torus/quadric_higher_order_attachment.md) concern a different pencil family and retain its entire persistent component and actual attachment. We do not identify that pencil's parameter with the present global evaluation normal coordinate. The preceding note STCI-degree-filtration-on-broken-quadric.md gives an explicit simultaneous-ruling multiplication law in characteristic zero, and the free-module reference defect of an individual thickened component.

The gap addressed now is the actual nonfree-module gluing over the broken quadric, and the precise relation of its boundary contributions to the already established colon data. These statements are structural, not a new restriction on the existence of homogeneous pairs.

## 2. Work with the actual ideal and its quotient

Let \(F,G\) be an actual homogeneous pair, \(I=(F,G)\subset S=k[x_{00},x_{01},x_{10},x_{11}]\). No assumption of sole support on \(C\) is needed. At a finite normal order \(n\ge1\) put
\[
 B=S/(q^n),\quad J=(I+(q^n))/(q^n)\subset B,\quad P=B/J.
\]
Use the corresponding sheaves on \(nQ\) when passing to the geometric model. If \(q^n\in I\), this retains the entire actual intersection scheme. Otherwise it retains its order-\(n\) neighborhood along \(Q\); it is not claimed to recover curves disjoint from \(Q\).

Define the increasing ideals on \(Q\)
\[
 \mathcal C_r=\big((\mathcal I:q^r)+(q)\big)/(q),\quad 0\le r<n,
 \qquad \mathcal C_n=\mathcal O_Q
\]
(the final convention is imposed by truncation; it need not be the true next colon for the untruncated pair). Locally use the same definition for \(J\) in \(B\). For \(r<n\), the results agree: if \(q^r h\in I+(q^n)\), subtract a multiple of \(q^{n-r}\) from \(h\) without changing \(h\bmod q\), to get an actual element of \(I:q^r\). Set
\[
 J_r=J\cap q^r B,\qquad J^{[r]}=q^rJ.
\]
The former is the **induced** filtration on the embedded ideal; the latter is its internal power filtration. They are not interchangeable. The normalized induced grade of the ideal and normalized \(q\)-power grade of the quotient are
\[
 \mathcal C_r=(J_r/J_{r+1})(2r),\qquad
 P_r=(q^rP/q^{r+1}P)(2r)=\mathcal O_Q/\mathcal C_r .
 \tag{1}
\]
Here twists use the ambient hyperplane bundle, with \((2r)\) meaning removal of the normal factor. Locally a trivialization of \(q\) suppresses the twists. The identifications follow by division by \(q^r\) in the original regular ring, or its truncated ring with \(r<n\). Dividing a homogeneous combination of degree \(d\) by \(q^r\) leaves degree \(d-2r\), just as in the previous note.

Multiplication by the normal parameter, in these normalized symbols, is
\[
 \mathcal C_r\ \hookrightarrow\ \mathcal C_{r+1},\qquad
 P_r\ \twoheadrightarrow\ P_{r+1}.
\]
For \(r+1<n\) set
\[
 \boxed{E_r=\mathcal C_{r+1}/\mathcal C_r.}\tag{2}
\]
It is both the cokernel of the first map and the kernel of the second. It measures the **new initial equations** appearing after one more division which are not just a normal multiple of an earlier one. It is intrinsic to the actual ideal, not the order of particular chosen generators. The previously studied colon residual schemes are exactly the ideals \(\mathcal C_r\) in their actual-pair scope; (2) is a comparison of them, not an independent sequence of auxiliary schemes. At a homogeneous degree, keep the indicated twists; a sheaf colon symbol alone is not a reconstruction of a particular degree-compatible combination of the generators.

## 3. The thickened gluing complex is locally split over the base

On a polynomial chart write \(A=k[U,V]\), \(B=A[q]/q^n\), \(R=A[x_1,\ldots,x_s]\), where \(s=2\) or \(3\) in the relevant collision charts (additional smooth parameters, or a chart with one nonunit factor, cause no change). Let \(q=\prod_i x_i\). The union at thickness \(n\) has coordinate ring \(R/(q^n)\), and the intersection of the thickened components indexed by \(T\ne\varnothing\) has ring
\[
 R_T=R/(x_i^n:i\in T).
\]
The full normal-crossing gluing complex
\[
 0\to R/(q^n)\to\bigoplus_i R_{\{i\}}\to
 \bigoplus_{i<j}R_{\{i,j\}}\to\cdots
 \tag{3}
\]
has the alternating restriction maps.

Partition the monomials into strings
\[
 x^\alpha,\quad qx^\alpha,\quad q^2x^\alpha,\ \ldots,
 \qquad \alpha_i\ge0,\quad \min_i\alpha_i=0.
\]
This is merely a local way of following the original common normal parameter; it is not a new choice of transverse algebra or a claim of a global monomial splitting. Every monomial has a unique such expression. In each string the full term of (3) is \(B\). The term \(R_T\) is
\[
 R_T\big|_\alpha\simeq B/(q^{\ell_T}),\qquad
 \ell_T=\max(0,\min_{i\in T}(n-\alpha_i)).
 \tag{4}
\]
Take \(\ell_\varnothing=n\). If \(\ell_T=0\) the term is zero. All maps are the obvious quotient maps on this string.

Choose \(i_0\) with \(\alpha_{i_0}=0\). Then \(\ell_{\{i_0\}}=n\) and
\(\ell_{T\cup\{i_0\}}=\ell_T\) for every \(T\). The restriction from \(T\) to \(T\cup\{i_0\}\) is literally an isomorphism. The standard simplex contraction with vertex \(i_0\) therefore gives a contracting homotopy **over \(B\)** for this augmented complex (insert or remove that vertex with the alternating sign). Summing the string complexes proves local \(B\)-split exactness on these polynomial charts. If there are units or further localizations, tensor first and then localize the resulting exact complexes of \(R\)-modules; exactness persists. We do not assert a globally defined \(B\)-linear homotopy on all the chosen charts.

This strengthens the previous structure-sheaf exactness result in precisely the needed direction. For every module \(N\) on \(nQ\),
\[
 0\to e_{nD}^*N\to
 \bigoplus_i N|_{nD_i}\to
 \bigoplus_{i<j}N|_{nD_i\cap nD_j}\to\cdots
 \tag{5}
\]
is exact, where all displayed restrictions are ordinary tensor pullbacks from \(nQ\), and terms are pushed forward to the union. On a string, simply replace \(B/(q^{\ell_T})\) by \(N/q^{\ell_T}N\). The same contraction proves exactness even if \(N\) is nonfree.

Moreover, for any map of base modules, the string complex formed by the **images**, kernels or cokernels of the maps on the component quotient modules is still contractible: the distinguished restriction is still an isomorphism of the relevant image, kernel or cokernel. Thus (5) and the exact image complexes apply to the actual map with columns \(F,G\), not just to its coherent cokernel. Higher Tor modules also have exact augmented gluing complexes on these charts, by applying the additive functor to the \(B\)-split complex. These are assertions about local sheaf exactness, not about exactness of an arbitrary global sections functor.

For example, the image ideal on a component or overlap at a string of length \(\ell\) is
\[
 J^{(\ell)}=(J+q^\ell B)/q^\ell B\simeq J/J_\ell,
\]
whereas the tensor pullback of \(J\) is \(J/q^\ell J\). Their distinction is addressed below. The image ideals themselves glue exactly to the embedded ideal on the whole thickened union. A compatible collection of truncated images on the pieces does not lose a lower-layer cancellation: for every string one of the components retains its full length \(n\).

## 4. Intrinsic comparison of each filtered layer with its component restrictions

On a string of length \(\ell\), the induced \(q^r\)-filtration of the image ideal is precisely the image of \(J_r\); it is \(J_r/J_\ell\) for \(r<\ell\), and zero for \(r\ge\ell\). This follows from the nesting of the ideals \(q^rB,q^\ell B\). The graded layer is therefore the corresponding actual full symbol for \(r<\ell\) and zero beyond the cutoff. For the quotient module \(P/q^\ell P\) the power-graded statement is identical. Thus (3)–(5) also glue the full induced filtration strictly, not merely the unfiltered ideals.

There is a coordinate-independent geometric interpretation of the cutoff. On a component or overlap indexed by \(T\) define
\[
 U_{T,k}=D\cap\bigcap_{i\in T} kD_i\quad (k\ge 1),\qquad
 U_{T,0}=\varnothing.
\]
Intersections of thickenings are scheme-theoretic. Define \(U_{\varnothing,k}=D\) for \(k\ge1\). Locally its ring is
\[
 \mathcal O_{U_{T,k}}=A[x_1,\ldots,x_s]/(q,\ x_i^k:i\in T),
\]
flat over \(A=\mathcal O_Q\) on the indicated chart (a monomial quotient has an \(A\)-free monomial basis). Let \(P_r^{(T)}\), \(\mathcal C_r^{(T)}\) be the respective normalized power-grade of the restricted quotient and induced grade of the image ideal on \(\bigcap_{i\in T} nD_i\). There are natural isomorphisms
\[
 \boxed{\begin{aligned}
 P_r^{(T)}&\simeq P_r\otimes_{\mathcal O_Q}\mathcal O_{U_{T,n-r}},\\
 \mathcal C_r^{(T)}&\simeq \mathcal C_r\otimes_{\mathcal O_Q}\mathcal O_{U_{T,n-r}},
 \qquad 0\le r<n .
 \end{aligned}}\tag{6}
\]
All pullbacks and normalized twists are implicit in this notation. To prove the first, multiplication of a lift of a full grade by a function on the chart defines a natural map to the restricted grade. It factors by \(q\) and \(x_i^{n-r}\), because \(q^r x_i^{n-r}\) vanishes on \(nD_i\). The string description proves bijectivity: precisely the base monomials with some normal exponent zero and all the chosen \(\alpha_i<n-r\) survive. The second follows from the induced-filtration calculation and the same map into the ambient grade; it is an inclusion into the free-reference grade because \(\mathcal O_{U_{T,n-r}}\) is flat over \(Q\). Hence these identifications glue canonically; they are not reliant on a chosen global string basis.

Under (6), normalized normal multiplication is the original map of symbols **tensored with the restriction**
\[
 \mathcal O_{U_{T,n-r}}\twoheadrightarrow
 \mathcal O_{U_{T,n-r-1}}.
 \tag{7}
\]
A normal step both advances the original filtration and removes one order of the component's thickened attachment region. All component and overlap maps are the usual quotient restrictions. In particular, for \(r+1<n\), the cokernel of normal multiplication on the **ideal** on a component or overlap is exactly
\[
 \boxed{\operatorname{coker}(\mathcal C_r^{(T)}\to\mathcal C_{r+1}^{(T)})
 \simeq E_r\otimes_{\mathcal O_Q}\mathcal O_{U_{T,n-r-1}}.}\tag{8}
\]
There is no extra source of new initial generators here. The existing new equations have merely been restricted to the part of the next layer which survives that boundary. This is also valid for the union \(T=\varnothing\).

One can interpret the *individual* component-normal order without confusing it with the common quadric-normal order: on a given string the exponent of \(x_i\) after \(r\) common normal steps is \(\alpha_i+r\). Thus a threshold for its individual normal direction is just the corresponding shifted threshold in the original filtration on that string. This is the same forced boundary phenomenon as the normal-symbol formula of the preceding note.

## 5. The exact attachment contribution to a normal-layer kernel

For an individual component \(i\), put \(k=n-r\ge2\) (that is, \(r+1<n\)). The restriction of the boundary regions in (7) has kernel
\[
 A_{i,k}=\ker(\mathcal O_{D\cap kD_i}\to\mathcal O_{D\cap(k-1)D_i})
 \simeq \mathcal O_{B_i}(-(k-1)D_i).
 \tag{9}
\]
Indeed locally \(q=x_i b\), where \(b\) is the product of the other factors. The kernel is generated by \(x_i^{k-1}\) modulo \((x_ib,x_i^k)\), with annihilator \((x_i,b)\), and the twist records the power of its defining line. This is the actual scheme \(B_i\), including the intersections of its boundary curves or divisors; it is not a sum of disjoint copies of the pairwise attachments. All terms of the restriction sequence, including \(A_{i,k}\), are flat over \(Q\) by the local monomial model (smooth parameters cause no change).

Let \(K^{i}_r=\ker(P_r^{(i)}\to P_{r+1}^{(i)})\), the measured normal-action kernel on this component, using normalized grades. Factor the map by first applying \(P_r\twoheadrightarrow P_{r+1}\), then restricting the \(U\)-region of the next layer. The two kernels and flatness yield the exact sequence
\[
 \boxed{
 0\longrightarrow E_r\otimes_{\mathcal O_Q}\mathcal O_{D\cap kD_i}
 \longrightarrow K^{i}_r
 \longrightarrow
 P_{r+1}\otimes_{\mathcal O_Q}\mathcal O_{B_i}(-(k-1)D_i)
 \longrightarrow0 .}\tag{10}
\]

This is a canonical separation, rather than an assertion that the two terms split. The first is the genuine new initial equation module of the original pair. The second is the **universal way that the next actual normal layer is cut off at this attachment boundary**. Its geometry and twists are prescribed, but its coefficient module \(P_{r+1}\) comes from the actual equations. Thus subtracting the boundary contribution measured for a free reference module is not justified for an arbitrary nonfree quotient. Formula (10) specifies the correct contribution, including nonreduced and finite structure already in \(P_{r+1}\).

The analogous kernel on the ideal side has only the geometric term \(\mathcal C_r\otimes A_{i,k}\), since \(\mathcal C_r\to\mathcal C_{r+1}\) is injective; its cokernel is (8). For multiple overlaps replace (9) by the kernel of restriction of the corresponding \(U_{T,k}\); this is a fixed monomial module over \(Q\), and the same two-step factorization gives (10) with that kernel. At the terminal step \(r=n-1\) the full truncated module has no next layer by convention, and all symbols terminate; this is not evidence for additional cancellation in the untruncated ideal.

At the level of the local strings, (10) just says that until the cutoff the kernel of a normal transition is the original one, and at the last surviving term the entire \(P_r\) is killed, fitting into \(0\to E_r\to P_r\to P_{r+1}\to0\). Formula (9) places those last surviving terms intrinsically on the boundary. Because the full complexes and the complexes of images/kernels contract as in (3)–(5), the attachment terms cannot generate spurious surviving full-union kernels on gluing. This is also visible by applying the same string contraction to the boundary-kernel complexes of (7).

## 6. True cancellation discrepancy for the entire ideal, including coefficient relations

For \(0<\ell<n\), define
\[
 \boxed{\mathscr K_\ell=(J\cap q^\ell B)/q^\ell J.}\tag{11}
\]
This is the genuine difference between induced and internal power filtrations. (Use \(\mathscr K_0=\mathscr K_n=0\) for the trivial truncations.) The standard ideal exact sequence gives
\[
 0\to\mathscr K_\ell\to J/q^\ell J\to
 (J+q^\ell B)/q^\ell B\to0
\]
and
\[
 \mathscr K_\ell\simeq \operatorname{Tor}^{B}_1(P,B/(q^\ell)).
\]
Equivalently, with local choices of normal frame,
\[
 \operatorname{Tor}^{B}_1(P,B/(q^\ell))
 \simeq \operatorname{Ann}_{P}(q^\ell)/q^{n-\ell}P
\]
using the alternating resolution \(q^\ell,q^{n-\ell}\); insert the degree \(-2\ell\) twist on the Tor expression globally. At the string truncation \(\ell_T\), this is precisely the kernel of the map from the tensor restriction of the ideal to its image in the restricted ambient ring. It is the true base discrepancy at that truncation, not an arbitrary module supported on an attachment.

There is an especially useful concrete formulation directly in the homogeneous equation columns. Let \(\varphi:E\to B\) be the map with columns \(F,G\) modulo \(q^n\), \(E=B(-a)\oplus B(-b)\), so \(J=\operatorname{im}\varphi\). Then for every \(\ell\) there is an exact sequence
\[
 \boxed{
 0\to\operatorname{im}(\ker\varphi\to E/q^\ell E)
 \to\ker(\varphi\bmod q^\ell)
 \xrightarrow{\ [u]\mapsto[\varphi(u)]\ }
 \mathscr K_\ell\to0 .}\tag{12}
\]
An element in the middle is a pair of coefficients whose lower normal layers have canceled. Lift its coefficients and evaluate the same actual defining map before reducing. The output lies in \(J\cap q^\ell B\); changing the lift changes it by \(q^\ell J\). If the indicated class is zero, subtract coefficients in \(q^\ell E\) and obtain an actual relation in the full module. Conversely every element of \(J\cap q^\ell B\) has coefficients giving a relation modulo \(q^\ell\). This proves exactness, with the stated homogeneous degree twists. At \(\ell=n\) a relation in \(B\) is of course only a relation modulo \(q^n\) in the original ambient ring; keep arbitrary larger truncations or the actual polynomial identities when tracking it farther.

The harmonic simultaneous-contraction rule in the preceding note computes the components of \(\varphi(u)\) from the actual homogeneous coefficient pair: to cancel all orders below \(\ell\) the corresponding layer expressions must vanish, and the first surviving one is its divided image. Formula (12) identifies exactly what of those relations remains after quotienting by genuine relations and by internal powers, without assuming that any combination of symbols has a degree-compatible lift.

The genuine all-order defect (11) itself has induced graded layers
\[
 \boxed{
 \operatorname{gr}_{\rm ambient}^{t}\mathscr K_\ell
 \simeq(\mathcal C_t/\mathcal C_{t-\ell})(-2t),
 \qquad \ell\le t<n .}\tag{13}
\]
The left side is the quotient filtration induced by the ambient \(q\)-orders, not the internal powers on \(\mathscr K_\ell\). To check it, the grade of \(J\cap q^\ell B\) at order \(t\) is \(\mathcal C_t(-2t)\). The grade of \(q^\ell J\) in that numerator is \(\mathcal C_{t-\ell}(-2t)\), because \(q^\ell h\in q^tB\) with \(t<n\) implies \(h\in q^{t-\ell}B\); the annihilator of \(q^\ell\) is already contained in this power. Taking the difference under the induced filtrations proves (13). It describes the graded pieces, not a splitting or a reconstruction of the extensions between them.

In particular the prior actual-column normal-action module is the top case
\[
 D_q(J)=\operatorname{Ann}_J(q)/q^{n-1}J
       =\mathscr K_{n-1}
       \simeq(\mathcal C_{n-1}/\mathcal C_0)(-2(n-1)).
\]
More generally \(\operatorname{Ann}_J(q^j)/q^{n-j}J=\mathscr K_{n-j}\) for \(0<j<n\), using that \(q\) is a single Cartier normal parameter before truncation. The known two-column formula for \(D_q(J)\) is therefore exactly the difference of the extreme colon ideals in this normalization. This relates our gluing account to the older genuine divisorial/finite normal-action defect without equating it to a reference boundary defect.

Equations (11)–(13) are elementary exact sequences and filtered ideal identities, not new positivity results. None depends on degrees being equal, on a curvilinear generic transverse algebra, or on the absence of embedded structure in a colon grade. The local statements for actual homogeneous combinations retain the full map of equations.

## 7. Full normal-action defects and gluing

For completeness, at a component string of length \(\ell\) and a general module \(N\) over \(B\), write \(V=N/q^\ell N\). Use the old full-\(n\) normal-action defect
\[
 D_{j,n}(V)=\operatorname{Ann}_V(q^j)/q^{n-j}V
\]
with \(0<j<n\). Set \(s=\min(j,\ell)\) when \(\ell>0\). There is a tautological exact sequence
\[
 0\to q^{\ell-s}V/q^{n-j}V\to D_{j,n}(V)
 \to \operatorname{Ann}_V(q^s)/q^{\ell-s}V\to0 .
 \tag{14}
\]
The numerator in the first term contains the denominator because \(n-j\ge\ell-s\). The right term is the genuine normal-action discrepancy for the truncation \(V\) of length \(\ell\), with value zero if \(s=\ell\). The first term is the universal cutoff effect applied to the actual module \(V\), not a fixed copy of the free-reference artifact. It reduces to the old calculated reference contribution when \(N=B\). Formula (14) is local on strings and not a globally asserted direct sum decomposition of the full defect.

More intrinsically all the full-\(n\) defects, including the genuine \(D_{j,n}(N)\) on the entire union, have exact augmented component/overlap complexes by (3)–(5): on a string the distinguished restriction from an overlap to its enlargement by the uncut component is an isomorphism, even after applying this additive kernel/quotient functor. On the full union \(R/(q^n)\) is flat over \(B\) and the defect equals the base one pulled back. Thus a collection of component defects can only represent a genuine full-union defect via compatible gluing. For a free reference module the full defect is zero although its individual component terms may be nonzero, so their complexes on the pieces have no residual homology. For a general module (14) and (10) clarify why blindly subtracting that fixed reference is not correct.

## 8. What is now understood and what is not

There is a uniform exact answer to the earlier question about restricting the actual filtered ideal to nonflat thickened components. On the entire broken quadric the usual component/overlap complex is base-pure in the local normal-crossing model, by the explicit string contraction. It recovers the actual ideal and all its filtered images, and separates the true new symbols (2), the true normal-action extensions (11)–(13), and the universal geometric loss of the next layer at the boundary (9)–(10). The comparison respects the original homogeneous column map and the actual degree loss when dividing by the common quadric equation.

It does not show that the colon jumps must obey a new numerical bound, be Cartier, or lead to residual curves. It also does not prove that every abstract family of component ideals descends to a homogeneous pair. We have used actual pullbacks of the single ambient module throughout. For an arbitrary non-descended sheaf on the union, the split-base-complex argument does not justify tensoring with it over the union itself. The induced associated graded does not determine the full ideal without its extensions. The exact gluing retains these when the full maps and modules are kept.

The next conceptual development is to compare the **genuine** adjacent colon jumps and the higher discrepancy filtration with the degree-limited source columns and the simultaneous-ruling multiplication law, and with the existing occupied-quadric linkage and residual length identities. That comparison can be made without treating artificial boundary terms as additional degree or assuming a first nonzero Taylor coefficient already determines the full ideal. No new uniform incompatibility or STCI obstruction is obtained here.
