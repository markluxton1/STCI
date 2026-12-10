# Hilbert image and flat transform of the actual source

The [Hilbert symplectic comparison](chow_hilbert_symplectic_form.md)
defines the actual lift and its trace form (HF2). This account follows
that lift to a Hilbert image and to an equivariant flat transform.

## 4. Why a hypothetical lift need not be a symplectic resolution

The [central length and socle criterion](chow_fiber_ci_recognition.md#arbitrary-multiplicity-and-the-first-moment-question)
recognizes actual CI lifts of a translated cycle. The
[quartic–quintic counterexample](../../results/quartic_quintic_nonzero_first_moment.md)
passes it with nonzero first-moment pairing.
For the Euler field \(E=z\partial_z+w\partial_w\), (HF2) gives
\[
 \tfrac12\iota_Ef^*\omega_H=M_1(z\,dw-w\,dz).
\]
This horizontal weight-two form descends to
\(\Omega^1_{\mathbf P^1}(2)\simeq O_{\mathbf P^1}\), not to an
ordinary differential. Every scalar is compatible with regularity in
this twisted bundle. This is the already established
[projective duality-trace calculation](plane_pencil_equation_bundles.md#9-closure-of-the-transition-comparison-and-its-precise-limit),
now read directly from (HF2).

There is a further distinction between a Hilbert lift and a birational
resolution of its cycle image. Consider sole support \(m[C]\), after
fixing diagonal coordinates with \(C=[s^4:s^3t:st^3:t^4]\). Its
quartet-cycle surface is
\[
 S=\operatorname{Spec}k[U,V,T]/(UV-T^4),\qquad
 p:\mathbf A^2\longrightarrow S,\quad
 (z,w)\longmapsto(z^3w,zw^3,zw).                              \tag{HF5}
\]
The cycle map into \(\operatorname{Sym}^{4m}\mathbf A^2\) retains
\(U,V,T\): the power sums of \(x^4,y^4,xy\), divided by \(4m\),
recover them. On the torus,
\(z^2=U/T\) and \(w=T/z\), so \(p\) has generic degree two,
with fibers \(\{(z,w),(-z,-w)\}\).

A hypothetical homogeneous CI with this sole support has \(M_1=m\ne0\),
so \(df_0\) is injective. More generally, every homogeneous finite-flat
cyclic Hilbert family (all four coordinates of weight one) with nonzero
constant pullback form embeds as a
closed subscheme of a suitable affine Hilbert chart. Indeed choose a
standard-monomial basis of the central Artin quotient. Homogeneity and
flatness make it a \(k[z,w]\)-basis of the entire quotient, so the
whole map lies in the corresponding affine, scaling-stable basis chart.
Its multiplication-matrix coordinates pull back to homogeneous
polynomials. Only coordinates of weight one have nonzero linear parts;
injectivity of \(df_0\) therefore makes these linear pullbacks span
\(z,w\). The map on affine coordinate rings is surjective, proving the
assertion. In fact injectivity of \(df_0\) alone suffices for this
graded-chart argument. Into the full Hilbert scheme this is only a **locally closed**
immersion; it does not assert properness or global closedness.

In particular the hypothetical sole-support Hilbert image is an affine
plane mapping with generic degree two to \(S\), not a birational
resolution. Its two axis images lie in the proper punctual Hilbert--Chow
fiber, and their closures necessarily add points outside this affine
chart. Those boundary points cannot be omitted from a proper model.

Nor can the same symplectic form be assumed nondegenerate after adding
the boundary. The normalization of \(S\) in \(k(z,w)\) is ramified
over both smooth boundary axes. At the prime \((U,T)\), the valuation
of \(U/T\) is \(3\); at \((V,T)\), it is \(-1\). Both are odd,
so adjoining its square root has ramification index two. These axes
are absent from \(p(\mathbf A^2)=S_{T\ne0}\cup\{0\}\). On the
smooth locus of \(S\), use
\(\omega_S=dU\wedge dT/U\); its pullback is
\(p^*\omega_S=2\,dz\wedge dw\). Although nondegenerate on the
original affine plane, the pullback vanishes along the divisors over
the smooth branch axes on a proper smooth model. Thus the original
Hilbert lift does not supply the hypotheses of a symplectic resolution.

These are conditional consequences at every multiplicity, not an
existence construction. They explain why the cycle symmetry and a
symplectic differential at the central Gorenstein point cannot simply
be converted into a birational-resolution contradiction. The remaining
question is still whether such an actual full-support lift can exist.

## 5. A flat transform retaining the actual degeneration

In characteristic zero, start with a proper homogeneous pair \((F,G)\)
whose entire cycle is translated. For the intrinsic weights \((0,1,3,4)\), let
\(F_t=t^{-\nu(F)}F(z,tx,t^3y,t^4w)\), and similarly for \(G_t\),
where \(\nu\) is the minimum weight. Retain the **full** ideal
\[
 \mathscr I=(F_t,G_t):t^\infty,\qquad
 \mathscr A=k[z,w,t,x,y]/\mathscr I.                    \tag{HF6}
\]
Its parameter and induced character are part of the data. Put
\(T=\operatorname{Spec}k[z,w,t]\), \(n=ab\). Over \(t\ne0\)
this actual finite-flat cyclic algebra defines
\(\Phi:T[t^{-1}]\to\operatorname{Hilb}^n(\mathbf A^2_{x,y})\).
The intrinsic torus fixes the entire cycle, so its Hilbert--Chow image
is a map \(c(z,w)\) independent of \(t\).

Take the integral graph closure in
\[
 T\times_{\operatorname{Sym}^n\mathbf A^2}
                \operatorname{Hilb}^n(\mathbf A^2).
\]
Projectivity of Hilbert--Chow makes this proper birational over \(T\).
An equivariant resolution, unchanged over \(t\ne0\), gives
\(\rho:W\to T\) and \(\Psi:W\to\operatorname{Hilb}^n\mathbf A^2\).
One can use a log resolution of the central pair when smooth central
components are needed. Functorial resolution in characteristic zero
respects the action; see Włodarczyk,
[*Simple Hironaka Resolution*](https://www.math.purdue.edu/~wlodarcz/singularities/Resolution.pdf),
Theorems 1.0.1--1.0.3. The Hilbert--Chow/quiver presentation is described
in Ginzburg, [*Lectures on Nakajima's Quiver Varieties*](https://arxiv.org/pdf/0905.0686),
§5.6, together with the projective morphisms in §4.3.

The tautological algebra \(\mathscr Q\) on \(W\) is finite flat
of rank \(n\) and cyclic under the retained \(x,y\). In fact
\[
 \mathscr Q=\rho^*\mathscr A\big/
                  H^0_{(t)}(\rho^*\mathscr A).          \tag{HF7}
\]
Every actual relation vanishes on the dense open and hence in the
locally free \(\mathscr Q\) on integral \(W\). This gives a
surjection from \(\rho^*\mathscr A\); its kernel vanishes after
inverting \(t\), and all parameter torsion maps to zero. Thus (HF7)
is the flat transform of the actual source, with no added algebra
generators. ACMness of the original pure hull is not required.
The graph and torsion-quotient construction uses only a finite-flat
cyclic family over \(t\ne0\) and an extending cycle map; it is
not special to two-equation sources. Thus existence of this model
does not itself extract an additional CI-specific constraint.

The total differential form, including the parameter direction, is
\[
 \Psi^*\omega_H=2M_1\,\rho_B^*(dz\wedge dw).           \tag{HF8}
\]
To prove the absence of \(dt\)-terms, use the basis-independent
\(\operatorname{Tr}(X\,dY)\) on the generic field. A separable
splitting extension simultaneously triangularizes the commuting
operators; the trace is the sum over diagonal characters with local
Artin multiplicities. Those characters depend only on \(z,w\),
even when the generic algebra is nonreduced. Differentiation gives
(HF8) on the dense open, and regularity on smooth \(W\) extends it.

The strict central component maps birationally to the projection
plane: a proper birational map to smooth \(T\) is an isomorphism
at the generic point of \(t=0\). It therefore retains the two base
directions. It is equivariant, not pointwise fixed; their weights zero
and four can pair in a form of weight four. Exceptional isotropy is
also insufficient. Already on the blowup chart \(w=hz\),
\[
                2M_1\,dz\wedge dw=2M_1z\,dz\wedge dh.
\]
The exceptional vanishing occurs for every scalar. For the
[quartic–quintic CI](../../results/quartic_quintic_nonzero_first_moment.md#statement)
with cycle \(3[C_+]+2[C_-]\), (HF8) has coefficient \(2M_1=2\).
The trace two-form is nonzero on the dense open of its flat transform.
On the displayed blowup chart of the projection plane, the base
two-form for this source pulls back to \(2z\,dz\wedge dh\).

The construction preserves cyclicity and the full degeneration data on
the modified base. The central-CI converse requires the original
homogeneous affine plane. A sole-support pair with cycle \(m[C]\) would
give coefficient \(2m\) in (HF8). Existence of that pair remains open.
Independent review on November 30 reconstructed the graph, flat-transform
quotient, total-form identity and central-component interpretation.

The [marked-duality comparison](chow_flat_transform_marked_duality.md)
now constructs the regular inverse-residue map supplied by the actual
equations. On the exceptional quartic family, the marked residue has
an exact pole even where the flat transform remains a CI. Its Jacobian
numerator has precisely the reciprocal zero, so this degeneration gives
no automatic extra order or scalar vanishing.
