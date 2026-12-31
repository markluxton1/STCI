---
id: STCI-R-0070
type: result
title: Endpoint fibers and embedded points in the intrinsic torus limits
scope: "#scope"
statement: "#statement"
proofs:
  - name: relative-image
    at: research/arguments/torus_hilbert_boundary.md#endpoint-fibers-in-the-two-intrinsic-limits
    using: [STCI-R-0051, STCI-R-0052]
    review:
      state: accepted
      basis: reconstructed
      at: "#statement"
---
# Endpoint fibers and embedded points in the intrinsic torus limits

## Scope

Let \(Z\subset\mathbf P^3\) be a pure curve with reduced support
\(C=[s^4:s^3t:st^3:t^4]\) over an algebraically closed field of any
characteristic. Use the chart \([1:r:ur^3:vr^4]\) on the coordinate torus
\(\Omega\). Let \(W\) be the full closure of \(Z\cap\Omega\) in
\(\mathbf P^1_r\times\mathbf G_m^2\), and let \(B_i\), \(i=0,\infty\),
be its two embedded endpoint fibers with their named coordinates \(u,v\).
Write \(m\) for its finite flat rank and \(h=\deg(\pi_*\mathcal O_W)\).
Let \(\delta_j\) be the lengths at \(p_j\) of the cokernel of
\(\mathcal O_Z\to\rho_*\mathcal O_W\) under the finite map \(\rho:W\to Z\).
For an embedded fiber \(B\), let \(D_j(B)\) be the corresponding length
for the projective image of the constant family \(\mathbf P^1_B\).

For the distinction from two physical endpoint completions see [endpoint motion](../arguments/torus/endpoint_motion_and_lifts.md).

## Statement

Let \(L_i\) be the full projective Hilbert limit with equation pullback
\(r\mapsto\lambda r\) for \(i=0\) and \(r\mapsto\lambda^{-1}r\) for
\(i=\infty\), as \(\lambda\to0\). On \(\Omega\), \(L_i\) is the constant
family of the embedded algebra \(B_i\). Its pure one-dimensional quotient
is the projective image \(Y_i\) of \(\mathbf P^1_{B_i}\). If \(T_i\) is the
kernel of \(\mathcal O_{L_i}\to\mathcal O_{Y_i}\) and \(j\) is the other
endpoint, then

\[
\operatorname{Supp}T_i\subset\{p_i,p_j\},\qquad
\ell(T_{i,p_i})=D_i(B_i)-\delta_i,\qquad
\ell(T_{i,p_j})=D_j(B_i)-\delta_j+h.
\]

At \(p_i\), \(T_{i,p_i}\) comes from the \(\lambda\)-annihilated part of the
cokernel of the relative weighted image inclusion. In particular, image
formation commutes with specialization on that chart exactly when
\(D_i(B_i)=\delta_i\).

## Additional restrictions for CI origin

If \(Z\) is a CI of type \((a,b)\), each pure quotient \(Y_i\) also
satisfies
\[
h^1(\mathcal O_{Y_i}(d))\ge
h^1(\mathcal O_{X_{a,b}}(d))\qquad(d\in\mathbf Z).
\]
The endpoint correction cannot change \(H^1(\mathcal O)\). The
[section-cohomology theorem R-0115](pure_boundary_section_cohomology.md)
expresses the pure cohomology as the cokernel of one two-endpoint
interpolation map for \(d\ge0\), or by the whole splitting profile of
the free section hull for every integer \(d\). Neither follows just from
the sum of the endpoint indices. This additional consequence has its own
scoped independent reconstruction in the linked account; it is not an
alternative proof of the endpoint-image theorem above.

In every characteristic the diagonal endpoint algebra
\(B_n=k[\epsilon]/(\epsilon^n)\), \(u=v=1+\epsilon\), with
\(n=ab/4\), is excluded whenever \(a,b\ge2\), \(n\ge2\), and
\(n\le a+b-3\). Its pure image is \(nC\subset Q\), whose
\(H^1\) vanishes at the CI canonical twist \(a+b-4\), whereas the CI
has \(h^1=1\) there. Among \(a\le b\), \(a,b\ge5\), this excludes
\(B_9\) for \((6,6)\) and \(B_{10}\) for \((5,8)\), even with finite
endpoint corrections of lengths 63 and 80 respectively. The
[diagonal exclusion](../arguments/torus/boundary_section_cohomology.md#3-diagonal-endpoint-algebras-can-fail-despite-finite-correction)
includes its independent reconstruction and exact scope.
Its complete section-hull profile passes every cohomology inequality
when \(n\ge a+b-2\); there are no further diagonal exclusions from
testing more twists. Passing these necessary conditions does not realize
the full limit or its two homogeneous generators.

## Limitations

The formulas determine the pure quotient and both embedded lengths. The
actual algebra at the opposite endpoint and the degree-wise generator
incidence still require the full ideal. The comparison uses the action
preserving \(C\). A transverse one-parameter subgroup moves \(C\) and
requires a different limiting support.

For the quadratic conductor, the [simultaneous selected-graph comparison](../arguments/linkage/toric_limit_conductor_comparison.md)
uses these embedded lengths together with the graph's own embedded correction.
The finite-modification indices in this result are not themselves quadratic
conductor lengths; the additional comparison is required.

The [involutive-boundary theorem R-0116](involutive_weight_limits_and_endpoint_contact.md) separately identifies the finite endpoint conormal map that must vanish for contact. Its vanishing is not implied by the length formula.

The [pure fixed sextic classification R-0154](pure_fixed_sextic_exclusion.md) rules out every pure full limit of a hypothetical sextic CI by this first-cohomology comparison. Both full limits must have embedded structure. The [actual-point calculation](../arguments/torus/supported_actual_attracting_points.md) also separates one-sided supported orbits from their tangent spaces. The impure incidence remains open.
