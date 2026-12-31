# Upper bound on positive summands from both endpoint attachments

**Source:** *How many summands can move? A bound from both endpoints*, 18 December 2026, pp. 1–5. The intrinsic splitting filtration and coefficient quotient already belong to [R-0072](../../results/torus_quotient_movement_bounds.md) and [mark forcing](orbit_mark_forcing.md); [endpoint interpolation (1)–(3)](orbit_endpoint_interpolation.md#the-interpolation-formula) owns the endpoint measurement. The new argument uses a reduction of the coefficient ideal on one general slice and Artinian Gorenstein duality. It is a necessary condition on an actual characteristic-zero singleton, not a realization criterion.

Over an algebraically closed field \(k\) of characteristic zero, let \(F,G\) be a proper homogeneous defining pair of degrees \(a,b\) with sole reduced support \(C=[s^4:s^3t:st^3:t^4]\), and \(m=ab/4\). In the fixed orbit chart \([1:r:r^3U:r^4V]\) use \(p=(1,1)\), \(R=\mathcal O_{T,p}\), \(\mathfrak n=(U-1,V-1)\). Write \(f,g\) for the stripped, homogenized orbit rows, of widths \(w_F,w_G\), and \(D=w_F+w_G\). Let \(J\subset R\) be the ideal of all their transverse coefficients, and \(v=\min(\operatorname{ord}_C F,\operatorname{ord}_C G)=\operatorname{ord}_{\mathfrak n} J\). Independence of parameter powers gives both this order and \(J=\sum_{r\in k^*}(f(r),g(r))\). It is \(\mathfrak n\)-primary. Set \(d=\ell(R/J)\).

The finite horizontal closure has globally generated algebra \(B=\bigoplus_{i=1}^m\mathcal O(\beta_i)\), \(\beta_i\ge0\). Write \(P=\#\{\beta_i>0\}\) and \(H=\max\beta_i\); \(H\) is not the total splitting degree. For the two full vertical primary schemes \(W_i\) of the *same* raw pair \(V(f,g)\), let \(s_i\) be their fiber lengths over the transverse mark, not the lengths of the separated special fibers. The existing interpolation identity gives \(H=s_0+s_\infty-D\). The intrinsic filtration \(B_{\ge j}\) is multiplicative, so \(B_{\ge i}B_{\ge j}\subseteq B_{\ge i+j}\). The fixed coefficient quotient is precisely
\[
 JB=B_{\ge1},\qquad d=m-P.
\]
Indeed the constant quotient by \(B_{\ge1}\) kills all coefficients by independence of powers; the reverse factorization follows from the constant subscheme \(\operatorname{Spec}(R/J)\times\mathbf P^1\subset X\) and the vanishing of maps from positive line summands to a trivial bundle. These are the fixed-quotient statements of the cited owners, not a new secant estimate.

## Certified positive-degree threshold

For \(P>0\), use any integer \(\gamma\ge1\) known to be at most the smallest positive \(\beta_i\) (in particular \(1\) is valid). If all consecutive occurring weights in *each* row are at least \(\gamma\) apart, then on each summand of degree \(\beta<\gamma\) the coefficient contributions in a stripped row have disjoint exponent intervals \([w,w+\beta]\); all vanish there. Together with the coefficient-ideal equality this certifies the threshold.

There is also an exact two-row test. Set \(E=J/\mathfrak nJ\), reduce the rows in \(E\), and consider their polynomial annihilator:
\[
 \min\{\beta_i:\beta_i>0\}
 =\min\{h\ge0:\ \exists\,0\ne\lambda\in E^\vee\otimes k[s,t]_h,\quad
                   \lambda(f)=\lambda(g)=0\}.
\]
The torsion-free cokernel of the two reduced rows in \(E\otimes\mathcal O\) identifies with \((JB/\mathfrak nJB)_{\mathrm{tf}}\): generation gives a surjection and the generic relation space is exactly \(((f,g)+\mathfrak n J)/\mathfrak nJ\). The right-hand minimum is the least summand degree of this bundle, hence at least the least degree of \(JB\). Conversely project \(JB\) to a least-degree summand and precompose with multiplication by a transverse monomial of maximal total degree for which the composite is nonzero (nilpotence gives a maximum). The composite kills \(\mathfrak nJB\), then kills torsion, and supplies the reverse inequality. This test uses the actual two rows, not just their extreme weights.

## Rank and multiplicity bounds

Put \(q=\lfloor H/\gamma\rfloor\) when \(H>0\); \(H=0\) already implies \(P=0\). In a general transverse slice let \(A=R/(f(r),g(r))\) be the length-\(m\) plane Artin CI, \(L=JA\), and \(e=e_R(J)\) the Hilbert–Samuel multiplicity. Multiplicativity gives \(L^{q+1}=0\), and perfect Gorenstein multiplication pairing gives
\[
 \ell(A/L)=d,\qquad L^q\subseteq\operatorname{Ann}_A L,\qquad
 \ell(\operatorname{Ann}_A L)=d.
\]
For \(v=1\), \(A\simeq k[t]/(t^m)\), and \(L=(t^d)\), giving \(m\le(q+1)d\) immediately. In general, each intermediate layer has length at most \(e\). To prove this using the same actual slice, take \(h=f(r)+c g(r)\) for general \(r,c\). The images of these combinations span \(J/\mathfrak nJ\); for every component of the projective fiber cone \(\operatorname{Proj}\bigoplus_{j\ge0}J^j/\mathfrak nJ^j\) some combination is nonzero identically on it. The complement of the finitely many vanishing conditions is nonempty open in the irreducible \((r,c)\)-space. Since the fiber cone is a projective curve (analytic spread two), a second general \(k'\in J\) avoids the finite zero set of \(h\) there. By the fiber-cone reduction criterion, \((h,k')\) is a parameter reduction of \(J\), and \(\ell(R/(h,k'))=e\). In particular such \(h\) can be chosen in the ideal of a general slice, rather than as an arbitrary element of \(J\).

With \(S=R/(h)\), \(M=JS\), the element \(k'\) is a nonzerodivisor of \(S\), and for every \(i\ge1\)
\[
 \ell(L^i/L^{i+1})\le\ell(M^i/M^{i+1})
 \le\ell(M^i/k'M^i)=\ell(S/k'S)=e.
\]
The last equality follows by the multiplication-by-\(k'\) sequence on \(0\to M^i\to S\to S/M^i\to0\); on the finite-length last module its kernel and cokernel have equal length. Summing the \(q+1\) layers, charging the outer two by \(d\), yields
\[
 m\le 2d+(q-1)e .
\]
Pass to the integral closure of \(J\), preserving its order and multiplicity and only decreasing its colength. The plane multiplicity and Hoskin–Deligne formulas for the complete ideal give \(e=\sum v_j^2\) and \(d\ge\sum v_j(v_j+1)/2\) over the base points. All infinitely-near residue degrees are one over the algebraically closed field. Proximity gives \(0\le v_j\le v\): the order cannot increase at a point of an exceptional line since the lowest-order initial form restricts there to a form of degree equal to the previous order. Termwise \(v_j^2\le(2v/(v+1))\,v_j(v_j+1)/2\), hence \(e\le2vd/(v+1)\). Also \(J\subseteq\mathfrak n^v\) gives \(d\ge\binom{v+1}{2}\). Consequently
\[
 \boxed{P\le m-\max\left\{
     \binom{v+1}{2},\left\lceil\frac{(v+1)m}{2(vq+1)}\right\rceil
 \right\}.}
\]
For \(v=1\) this is \(P\le m-\lceil m/(q+1)\rceil\). At intermediate levels \(i\ge1\), the same layer estimates and \(L^i\subseteq (B_{\ge i\gamma})_\eta\) give
\[
 \#\{\beta_j\ge i\gamma\}\ge \max\{0,m-d-(i-1)e\}.
\]
These apply the actual coefficient ideal to the entire splitting obtained by interpolation. Standard algebra inputs: [Huneke–Swanson, *Integral Closure*, Prop. 8.2.4 and Ch. 11](https://www.math.purdue.edu/~iswanso/book/SwansonHuneke.pdf); [Huneke–Smirnov–Validashti, arXiv:1711.06951, Thms. 4.1–4.3](https://arxiv.org/pdf/1711.06951) for the two plane formulas and proximity.

## The provisional sign comparison

For an actual singleton with \(a\le b\), [R-0072](../../results/torus_quotient_movement_bounds.md)
gives \(c\le m-\lceil(4b-7)/7\rceil\), where \(c\) is the common
quotient length at \(r,-r\) for general \(r\in\mathbf G_m\). The rank bound above and
[the square-zero movement comparison](marked_jet_degree_constraints.md#square-zero-movement-versus-square-zero-nilradical-source-comparison)
do not require a strict half bound. A stronger argument is now available
in [*Why an invariant half cannot occur*](../../investigations/proof-audit/source-recovery/dec07-17/papers/STCI-invariant-half.tex)
(pp. 3–4, 10) and the separate
[interpolation reconstruction](../../investigations/mathematical-simplification/proofs/motion.tex).
It remains [provisional](../../investigations/mathematical-simplification/index.md#review-boundary).

Work over an algebraically closed field of characteristic zero. Suppose
\(J=(F_a,G_b)\) is proper with **entire** cycle \(\sum n_i[C_i]\) of
distinct translates. Let \(\tau\) negate \(x,y\) and fix \(z,w\),
\(J'=\tau J\), and \(R_i\) be the ambient generic local ring at \(C_i\).
The proposed criterion asks at every mark for two finite-colength ideals
(the unit ideal is allowed) satisfying
\[
 Y_i T_i\subset J\cap J',\qquad
 \ell(R_i/Y_i)+\ell(R_i/T_i)\le n_i .
\]
The proposed conclusion is a sign-invariant CI of the same degrees and
cycle, hence \(M_1=0\) by the trace comparison. The ideals in this test
are local. The global step interpolates a graded pairing functional
\(\lambda\) over \(k[z,w]\) with \((-1)^{a+b-2}\lambda\circ\tau\).
All affine combinations retain the binary central reduction, hence a
unit Gram minor of size \(ab\). Orthogonality of \(Y_i,T_i\) on each
separated sheet gives rank at most \(n_i\) there and at most
\(4\sum n_i=ab\) in total. The reconstruction passes to the pairing
radical, uses freeness on the same lifts and lifts the central binary
generators. The midpoint has invariant radical.

For curvilinear factors this argument identifies the criterion with
\(2c_i\ge n_i\), \(c_i=\ell R_i/(J+J')\). The common quotient supplies
the two half lengths rounded down and up. Conversely saturation of the
rank bound forces both colengths to survive in each perfect factor,
hence both are at most \(c_i\). This would cover all simple and double
marks, and require \(2c<m\) for a generically curvilinear singleton.
Then for \(v=1\), \(d\le c<m/2\) would give \(P>m/2,\ q\ge2\).
For general algebras the length test alone fails. The
[local comparison](../../investigations/mathematical-simplification/proofs/residue-interpolation.md)
uses \((u^3,v^5),(v^3,u^5)\), both of colength 15 with common length
9 but incompatible colons \((u^3,v^2),(u^2,v^3)\). The
[actual masses 3 and 2](../../results/quartic_quintic_nonzero_first_moment.md)
still refute unrestricted moment vanishing.

## Projective socle bound on the top splitting degree

Let \(\rho=\min\{j:\mathfrak n^jA=0\}\le m\). Flatness gives \(\mathfrak n^\rho B=0\) on the entire separated line. The saturated socle line \(\mathcal S=\operatorname{Ann}_B\mathfrak n\) has degree \(H\): the top-degree ideal \(B_{\ge H}=\mathcal O(H)^t\) carries the commuting nilpotent actions of the two transverse generators by constant matrices. Their common kernel is nonzero and has generic dimension one by generic Gorenstein duality. It is a saturated \(\mathcal O(H)\) subbundle in \(B\), hence equals \(\mathcal S\). This does not assert Gorenstein special fibers.

The finite modification \(X\to Z\) is generically an isomorphism; purity injects the projective algebra into the separated one. The actual projective socle is \(\operatorname{Hom}_Z(\mathcal O_C,\mathcal O_Z)=\omega_C(4-a-b)=\mathcal O_{\mathbf P^1}(14-4(a+b))\) by CI adjunction and closed immersion duality, with the first twist ambient. At zero use \(t_0=r,\ (u_0,v_0)=(U-1,V-1)\); at infinity use
\[
 t_\infty=r^{-1}U/V,\qquad
 (u_\infty,v_\infty)=(V^2/U^3-1,V^3/U^4-1).
\]
The projective completed local algebra contains \(t_i,t_i^3u_i,t_i^4v_i\). The separated completed algebra is spanned over \(k[[t_i]]\) by transverse monomials of degree \(<\rho\), since the reversed coordinate change is invertible and the longitudinal parameter differs by a unit. Multiplication by \(t_i^{4(\rho-1)}\) puts all these monomials in the original projective algebra; on the socle the unit transition acts as its value one. Therefore each endpoint loses at most \(4(\rho-1)\) in the inclusion of socle lines. Comparing degrees,
\[
 H\le 8(\rho-1)+14-4(a+b)\le8(m-1)+14-4(a+b).
\]
Either upper estimate may replace \(H\) in the rank bound (possibly weakening it). See the [entire finite modification and actual endpoint lattices](tropical_thickenings_and_endpoint_duality.md#the-entire-finite-modification) and [Franco–Kleiman–Lascu, (2.3.2)](https://arxiv.org/pdf/math/0003075).

For \(m>1\), \(P=m-1\) is equivalent to a generically curvilinear family with nonconstant tangent-direction map: \(J=\mathfrak n\) exactly when all first transverse rows span the cotangent plane as the parameter varies, while generically their rank is at most one since length exceeds one. When \(P=m-1\), the two-row test gives the least positive degree equal to the degree \(\delta\) of the primitive tangent map. Its primitive pair generates the polynomial annihilators of the first rows. As \((\mathfrak n A)^{m-1}\ne0\), the multiplicative filtration gives \((m-1)\delta\le H\); hence \(\delta\le \lfloor8-(4(a+b)-14)/(m-1)\rfloor\le7\).

## Conditional powering and shear: bounded fixed colength

Suppose one characteristic-zero proper singleton pair \(F,G\) exists. The ideal \(J_F\) of the transverse coefficients of \(F\) alone is \(\mathfrak n\)-primary. Otherwise a common irreducible transverse curve through \(p\) produces an invariant hypersurface on taking the product with the orbit and its projective closure. Its irreducible homogeneous equation is an eigenform factor of \(F\), impossible by [R-0042, eigenform-factor case](../../results/eigenform_trace_obstruction.md); equivalently use the extreme-gcd theorem of [Hellus–Hübl, Thm. 1.2](https://arxiv.org/abs/1312.7661) on that factor and its mate after subtracting divisible weight components. Put \(h=\ell(R/J_F)>0\). For a sufficiently large common multiple \(N\) of \(a,b\) put \(i=N/a,\ j=N/b\) and form
\[
 \widetilde F=F^i,\qquad \widetilde G=G^j+z^{N-a}F .
\]
This pair of degree \((N,N)\) has exactly the same set-theoretic intersection, even on \(z=0\): on \(F=0\) the second row equals \(G^j\). In the chart \(z=1\) its unstripped second row is \(g_{\rm raw}^j+f_{\rm raw}\). For \(j\ge h+1\), all coefficients of \(g_{\rm raw}^j\) belong to \(\mathfrak n^j\subseteq\mathfrak n J_F\), since \(\mathfrak n^h\subseteq J_F\). Nakayama shows that the coefficients of this second row generate \(J_F\); those of the first row belong to it. Stripping powers does not change any coefficient ideal. Thus the new rank is \(P_N=N^2/4-h\) by the fixed-quotient identity.

If the original pair is generically curvilinear, choose \(F\) of normal order one. The new second row has the same nonzero generic first symbol for \(j\ge2\), so curvilinearity is preserved. Moreover \(h=d\) for the original pair. The fixed scheme \(R/J_F\) is curvilinear because a general \(f(r)\) is smooth. In that smooth transverse germ the two ideals \(J_F\) and \(I_r=(f(r),g(r))\) cut lengths \(h,m\), respectively. If \(h\ge m\), then \(J_F\subseteq I_r\) for general \(r\), so all these fibers are the unique length-\(m\) curvilinear subscheme of \(R/J_F\). This contradicts the positive secant movement in [R-0072](../../results/torus_quotient_movement_bounds.md). Hence \(h<m\), so \(I_r\subseteq J_F\) for all general \(r\). Taking the coefficients of \(g(r)\) modulo \(J_F\) now gives zero by polynomial identity, or equivalently \(J_G\subseteq J_F\). It follows that the joint coefficient ideal is \(J_F\), proving \(d=h\) without the source-only strict sign comparison.

This construction is hypothetical: it starts from an actual singleton if one exists, retains set-theoretic support and changes the homogeneous ideal. It supplies no example or existence evidence. It proves that any uniform \(P\le c m\) with fixed \(c<1\) for all actual singleton pairs, even in sufficiently large equal degrees, would itself imply nonexistence. Stronger bounds restricted to degree-minimal pairs remain logically possible.
