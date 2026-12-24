---
id: STCI-R-0184
type: result
title: Actual paired-secant endpoint correction and the two-resultant power test
scope: "#scope"
statement: "#statement"
proofs:
  - name: "finite-flat paired-secant endpoint correction"
    at: "research/arguments/torus/paired_secant_resultants.md#comparing-the-actual-intersection-cycles-before-pushforward"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "balanced frame and cancellation of vertical cycle weights"
    at: "research/arguments/torus/paired_secant_resultants.md#balanced-directions-and-the-power-comparison"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "sextic power and parity constraints"
    at: "research/arguments/torus/paired_secant_resultants.md#the-sextic-eighth-power-and-parity-tests"
    using: [STCI-R-0091]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---
# Actual paired-secant endpoint correction and the two-resultant power test

## Scope

Characteristic zero over an algebraically closed field. Actual proper
homogeneous pair of degrees \(a,b\) supported **only** on the fixed
quartic \(C\), with \(m=ab/4\), exact positive normal orders \(r,j\),
\(n=m-rj\), and first strict-intersection cycle \(B+\sum v_p[f_p]\)
on the exceptional product. Here B is horizontal of relative degree
n, and \(V=\sum v_p[p]\) records genuine vertical multiplicities.

## Statement

On the smooth quadric \(Q=xy-zw\) and on the normalization of the
paired-secant cubic \(K=zy^2-x^2w\), divide the restricted rows by
the lifted curve equations to orders \(r,j\). Whenever the respective
residual pairs meet properly, their local length divisors on C satisfy
\[
 D_Q=V+B[\sigma_Q],\qquad
 D_K=V+B[\sigma_K]+(2m-rj)(p_0+p_\infty),
\]
where \(B[\sigma]\) is the Cartier-intersection divisor of B with the
extended test section. The respective binary resultant divisors are
\(D_Q,\rho_*D_K\), \(\rho(u)=u^2\). The correction \(2m-rj=m+n\) is
at **each** endpoint of the normalized cubic cut: it follows from a
local finite-flat deformation splitting a transverse cut of length m
from a horizontal contact degeneration of extra length n. It includes
vertical components even at those endpoints. Pushforward does not double
branch point multiplicities.

For one horizontal graph \(B=n\Gamma\), \(n>0\), write
\(\Gamma=[A:B_0]\) of degree d in the balanced frame whose two test
sections have slopes \(u,-u\). Put \(\phi_Q=sB_0-tA\),
\(\phi_K=sB_0+tA\). When both resultants are nonzero,
\[
 \frac{R_K}{(U_0U_1)^{2m-rj}\operatorname{Nm}(R_Q)}
 \doteq\left(\frac{\operatorname{Nm}(\phi_K)}{\operatorname{Nm}(\phi_Q)}\right)^n,
 \qquad [U_0:U_1]=[s^2:t^2].
\]
This cancels all vertical coefficients; the unprojected minimum of the
adjusted two length divisors is V off the endpoints, and has extra n at
each shared contact endpoint.

For sextic singleton support choose a general basis of the pencil
with \(r=j=1\), so \(n=8\), \(0\le d\le2\), \(\deg V=22-8d\).
A nonzero \(R_K\) has degree 64 and order at least 17 at both endpoints.
Its adjusted divisor agrees modulo eight with the norm of the quadric
resultant divisor. The existing saturated profile \(D_Q=8\Theta_Q+2D_4\)
identifies \(V=2D_4\) pointwise, so the adjusted secant resultant is also
a square up to scalar. The alternative \(R_K=0\) forces \(\Gamma=\sigma_K\),
\(d=1\) and \(\Theta_Q=p_0+p_\infty\), and is not excluded.

[Full comparison and proof](../arguments/torus/paired_secant_resultants.md).

## Limitations

The endpoint correction assumes singleton support. With multiple
supports other strict curves may contribute. One graph is automatic
when at least one normal order equals one and n is positive, but not
in arbitrary higher orders. The power test does not imply realization
by a CI or a general sextic exclusion.

## Review

Source `STCI-paired-secant-resultants.md`. Independent exploration
compared the first blowup budgets with the canonical normalization and
sextic divisor profile. Constructive and fresh correctness reconstruction
checked finite-flatness at the normalized endpoint, the two generic loci,
the Cartier cut and homogeneous horizontal specialization, and the
balanced transition and correction at each end. Literature checked CM
parameter lengths, flatness, ruled normalization, and norm pushforward;
the direct local Sylvester determinant argument avoids replacing a
projective boundary calculation by a torus-only resultant theorem.

Editorial and final integrated criticism verified the distinction between
unprojected length divisors and resultant norms, the finite-flat local
cut including the vertical contribution, and the prior sextic normal
profile. The power test does not resolve the separate third-normal-layer
slice criterion and warrants no strategic priority change.
