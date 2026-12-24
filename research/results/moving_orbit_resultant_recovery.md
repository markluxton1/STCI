---
id: STCI-R-0183
type: result
title: Moving orbit resultant and exact recovery of the paired cycle
scope: "#scope"
statement: "#statement"
proofs:
  - name: "scalar endpoint divisor and two quotient-blowup graph tests"
    at: "research/arguments/torus/moving_orbit_resultant.md#the-scalar-determinant-its-exceptional-coefficient-and-a-moving-direction-test"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "pole-corrected moving factorization and length recovery"
    at: "research/arguments/torus/moving_orbit_resultant.md#one-moving-resultant-without-knowing-the-marks"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "Chow extraction, log zeros and endpoint derivatives"
    at: "research/arguments/torus/moving_orbit_resultant.md#extracting-one-mark-all-marks-and-endpoint-divisors"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "same-scalar different-cycle controls and exact replay"
    at: "research/arguments/torus/moving_orbit_resultant.md#actual-pair-controls-and-exact-replay"
    using: [STCI-R-0182]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---
# Moving orbit resultant and exact recovery of the paired cycle

## Scope

Over an algebraically closed field of characteristic zero, a proper
homogeneous pair \(F_a,G_b\) with entire support on interior translated
quartics. The affine marks \(p_i=(u_i,v_i)\) have nonzero coordinates
and weights \(n_i\), \(\sum n_i=m=ab/4\). The affine quotient plane
includes its coordinate axes in the calculations below. The recovered
object is the existing paired cycle, not a primary algebra.

## Statement

For the weight-stripped binary rows \(f,g\) of widths \(d,e\),
\(R=\operatorname{Res}(f,g)\doteq R_0R_\infty\), where the two factors
are the endpoint cycle divisors, including coordinate-boundary factors.
After blowing up a chosen actual mark with orders \(r,s\) and length
\(n_p\), the exceptional cycle of the divided pair has projection
degrees \((\lambda,n_p-rs)\) to direction and base, where
\(\lambda=\operatorname{ord}_p R-re-sd\). Its intersection with a
general test graph of degree \(k\) has length
\(L_k=\lambda+k(n_p-rs)\); in particular \(n_p=rs+L_1-L_0\).

Choose a parameter coordinate \(x\) with pole at a general interior
value \(t_*\), keeping original binary widths. Write the old endpoint
positions as \(x_0,x_\infty\), and the total quotient degrees as
\(A_f,A_g\). For general direction \(Q\), affine shift \(P\), form
\[
 R_h(p)=\operatorname{Res}_x(f(p+h(P+xQ),x),g(p+h(P+xQ),x))
\]
in degrees \(d+A_f,e+A_g\). Up to a nonzero scalar depending only on
\(Q\) for fixed chart and rows,
\[
 h^{-A_fA_g}R_h(p)\doteq_Q
 R_0(p+h(P+x_0Q))R_\infty(p+h(P+x_\infty Q))
 \prod_i\det(Q,p+hP-p_i)^{n_i}.
\]
Thus for any test point, with general \(P,Q\),
\[
 n_p=\operatorname{ord}_h R_h(p)-\operatorname{ord}_p R-A_fA_g,
\]
including zero at false candidates. Before specializing \(p\), divide
the coefficient of \(h^{A_fA_g}\) by \(R(p)\). Its factors recover
the paired Chow polynomial
\(\prod_i(T-u_i/v_i-S/v_i)^{n_i}\) using \(Q=(T,1),p=(-S,0)\),
removing direction-only content. This alternative factorization retains
both endpoint divisors and recovers the canonical full plane Chow form.
Logarithmic differentiation with \(P=0\), together with the scalar
resultant, separates the two endpoint directional derivatives. The
existing stable log-zero formula then yields ordinary and exceptional
counts \(j-1,N-j\) for a nonempty cycle with \(N\) distinct marks and
\(j\) distinct spectral points.

Explicit degree-\((b,b)\) controls, \(12\mid b\), have the same scalar
resultant and the same first rows **at the selected mark** but different
numbers of distinct marks and ordinary logarithmic zeros. For \(b=12\)
those zero counts are one and seven. The quartic–quintic control recovers
lengths three and two and zero at two test false candidates.

[Full proofs and bounded exact replay](../arguments/torus/moving_orbit_resultant.md).

## Limitations

The scalar resultant contracts the mark lines. The moving factorization
recovers the cycle but neither an arbitrary primary scheme nor a new
cycle invariant. Existing proper plane-section and endpoint-scheme
reconstruction routes are not replaced. It gives an exact singleton
criterion, not a proof that the criterion cannot hold.

## Review

Source `STCI-normal-directions-and-the-moving-resultant.md` and
`verify_moving_orbit_resultant.py`. Independent exploration and
constructive reconstruction tracked the exceptional bidegree, the
widened binary degrees and pole correction, false candidates and
coordinate-boundary factors. Literature comparison separated the
sparse resultant product/initial-part results from the specialized
positive-dimensional incidence here. Correctness review reconstructed
the determinant-length and generic pole arguments, independently
replaying the bounded source script.

Editorial and final integrated criticism checked the enlarged widths,
pole factor, coefficientwise division, canonical plane Chow ownership,
and scope of the equal-scalar example (first rows at one mark only).
The proof diagnoses the information lost by the scalar determinant;
no strategic priority change was warranted.
