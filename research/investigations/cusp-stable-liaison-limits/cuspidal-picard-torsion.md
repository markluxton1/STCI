# Cuspidal Picard torsion and the spectral endpoint

**Status (2026-12-01):** conversation preservation; classical identification and conditional proof strategy, not new UM1 coverage. Companion to [cusp trace modules](cusp-trace.md). The canonical owner of the modulus calculation and all-pair norm construction is [spectral boundary modulus](../../arguments/torus/spectral_boundary_modulus.md). Do not treat the torsion reformulation as a newly established source constraint.

## Normalization and the lost first jet

Let \(k\) be algebraically closed, in arbitrary characteristic. Let \(X\) be the ordinary cuspidal rational cubic with normalization \(\nu:P=\mathbf P^1\to X\), cusp over the marked infinity, and local parameter \(t=B/A\) there on \(P\). For example its parametrization is \([A:B]\mapsto[A^3:AB^2:B^3]\). The conductor is \(t^2k[[t]]\), and the completed local rings are \(R=k[[t^2,t^3]]\subset N=k[[t]]\).

The normalization unit sequence \(1\to\mathcal O_X^\times\to\nu_*\mathcal O_P^\times\to \mathcal Q\to1\), with the quotient supported at the cusp, gives (the global unit groups agree)
\[
0\to N^\times/R^\times\to\operatorname{Pic}(X)
 \xrightarrow{\nu^*}\operatorname{Pic}(P)\to0.
\]
The conductor identifies \(N^\times/R^\times=(1+kt\bmod t^2)\cong(k,+)\), since the coefficient of \(t\) adds under multiplication. A chosen smooth point \(0\) splits the degree map by \(\mathcal O_X([0])\). Thus on \(k\)-points \(\operatorname{Pic}(X)\cong\mathbb Z\oplus k^+\), and the connected Picard group scheme is \(\mathbb G_a\). Every degree-zero line bundle pulls back to the trivial bundle; the remaining invariant is the first-order descent of the trivialization, not a nontrivial bundle on \(P\).

In characteristic zero this group has no nonzero torsion. In characteristic \(p>0\) each nonzero degree-zero \(k\)-point has exact order \(p\). This is the ordinary cusp, not the actual quartic's higher-conductor endpoint singularity. See Rosenlicht, *Generalized Jacobian varieties*, Ann. of Math. 59 (1954), 505–530; Serre, *Algebraic Groups and Class Fields*, Chapter V, Proposition 2 and Theorem 1(b), and the sources in the canonical modulus account. The identification here is the classical \(J(P,2\infty)\simeq\operatorname{Pic}^0(X)\).

## The marked homogeneous Chow divisor

For the full translated cycle \(\sigma=\sum_i n_i[C_{[w_i:u_i:v_i]}]\), put \(m=\sum_i n_i\), with finite marks \(v_i\ne0\), and let \(D_\sigma=\sum_i n_i[u_i:v_i]\) on \(P\). The spectral polynomial is
\[
H_\sigma(A,B)=\prod_i(v_iA-u_iB)^{n_i},\quad
h_0=\prod_i v_i^{n_i},\quad M_1=-h_1/h_0=\sum_i n_i u_i/v_i.
\]
On the smooth locus of \(X\) use the same marks and the fixed origin \([0:1]\), defining \(\mathcal L_\sigma=\mathcal O_X(D_\sigma-m[0])\). Its pullback is principal with the unique normalized rational function
\[
 f_\sigma(A,B)=H_\sigma(A,B)/(h_0 A^m)=1-M_1t\bmod t^2.
\]
The function is a unit at the cusp precisely when its first jet vanishes there (its value is already one). Hence \(\mathcal L_\sigma\simeq\mathcal O_X\) iff \(M_1=0\); with the Abel–Jacobi convention \(-[t]f_\sigma\), its class is \(M_1\). Repeated marks are allowed. The pullback itself is always trivial and cannot distinguish the balanced locus; a normalized trivialization descends iff \(M_1=0\). Changing the origin changes the invariant, so arbitrary recentering is not permitted.

## Both marked points

Classical generalized Jacobians with moduli \(0+\infty,\ 2\infty,\ 0+2\infty,\ 2[0]+2[\infty]\) on \(P\) have groups respectively \(\mathbb G_m,\mathbb G_a,\mathbb G_m\times\mathbb G_a,\mathbb G_m\times\mathbb G_a^2\), using local unit quotients divided by diagonal constants. The two-point constructions apply to degree-zero divisors disjoint from both marked points. In particular \(D_\sigma-m[0]\) cannot be used as written for a modulus containing \(0\); choose a reference divisor away from both points and retain the reference correction to the first moment. For a reference \(m[c]\), \(c\ne0,\infty\), and nonzero finite marks \(q_i=u_i/v_i\), the normalized function \(\prod (T-q_i)^{n_i}/(T-c)^m\) has value at zero \(\prod q_i^{n_i}/c^m\), logarithmic derivative there \(m/c-\sum n_i/q_i\), and first coefficient at infinity \(mc-M_1\). These are auxiliary spectral boundary invariants, not automatically the two physical endpoints of the embedded quartic. In particular endpoint reversal in the actual Chow geometry preserves \(q\), as explained in [marked endpoint incidence](../../arguments/torus/marked_chow_endpoint_incidence.md).

## Torsion as a possible source-level proof and the existing gap

If an actual proper homogeneous CI with entire cycle \(\sigma\) forced \(\mathcal L_\sigma^{\otimes N}\simeq\mathcal O_X\) for an integer \(N>0\), then \(NM_1=0\), hence UM1 in characteristic zero (also if \(p\nmid N\) in characteristic \(p\)). For the small diagonal \(m[C_q]\), the class is \(mq\), nonzero for \(q\ne0\) in characteristic zero, zero when \(p\mid m\). This disappearance of one necessary condition is not itself a construction of a positive-characteristic STCI or proof of the torsion implication.

The existing [all-pair ordinary norm theorem](../../arguments/torus/spectral_boundary_modulus.md#2-an-actual-carrier-relation-supplies-an-ordinary-norm) already supplies the normalized product of norms \(f_\sigma^4\) for every actual pair in characteristic zero. It realizes a principal divisor \(4(D_\sigma-m[0])\) on the normalization, but this does not prove \(\mathcal L_\sigma^{\otimes4}\) trivial on \(X\): the first coefficient is \(-4M_1\), and the canonical account's boundary trace is precisely this coefficient. The missing step is a modulus-compatible norm, descent of a trivialization, or genuinely independent global source relation in \(\operatorname{Pic}(X)\). The torsion-free target makes such a relation sufficient, but merely restating torsion in this target gives no weaker condition in characteristic zero.

There are two concrete connections to preserve:
- [Marked endpoint incidence](../../arguments/torus/marked_chow_endpoint_incidence.md#2-three-markings-the-cusp-appears-intrinsically) obtains a cuspidal cubic from an actual opposite-endpoint map on a special carrier, with the familiar collinearity/additive group law. Its fixed-carrier hypotheses remain essential; [spectral resonance](../../arguments/torus/spectral_resonance_endpoint_interpolation.md) extends the interpolation identity to repeated marks there.
- The [conditional (2,12) root-surface analysis](../../arguments/spectral/conditional_2_12_surface_and_symbol_geometry.md) already uses nonexistence of nonzero additive 12-torsion to exclude particular cuspidal/tangent strata. This is a precedent for the type of source-imposed torsion relation one wants, not an identification of its line bundle with \(\mathcal L_\sigma\).

The meaningful next question is whether the actual global homogeneous equation presentation supplies a relation on the marked cuspidal Picard class that survives the conductor, beyond ordinary norm principality. The [local stable trace investigation](cusp-trace.md) warns that unmarked local CI, freeness, and stable syzygy alone do not impose that relation. No additional computation of \(M_1\), classification of cusp modules, or universal boundary theorem is proposed as a prerequisite. Independent review and integration remain pending.
