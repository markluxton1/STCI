---
id: STCI-R-0193
type: result
title: Embedded Jacobian endpoint cuts and conditional recovery of the CI
scope: "#scope"
statement: "#statement"
proofs:
  - name: "weighted endpoint socle and general-slice determinants"
    at: "research/arguments/torus/embedded_jacobian_endpoint_cuts.md#2-one-fixed-socle-line-controls-the-entire-motion"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "moving Fitting degeneration in both endpoint planes"
    at: "research/arguments/torus/embedded_jacobian_endpoint_cuts.md#3-the-log-normal-determinant-as-a-degeneracy-scheme-in-projective-space"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "active-branch torsion filtration and divided cut"
    at: "research/arguments/torus/embedded_jacobian_endpoint_cuts.md#4-where-is-the-extra-dimension-coming-from"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "recovering the original equations from the cut"
    at: "research/arguments/torus/embedded_jacobian_endpoint_cuts.md#5-how-much-of-the-pair-survives"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "uniform divided-cut recovery"
    at: "research/arguments/torus/embedded_jacobian_endpoint_cuts.md#the-divided-cut-when-the-participating-curves-are-given"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---
# Embedded Jacobian endpoint cuts and conditional recovery of the CI

## Scope

Over an algebraically closed field of characteristic zero, let \(Z=V(F,G)\)
be a proper homogeneous complete intersection of
degrees \(a\le b\), with entire cycle \(\sum n_i[C_i]\) on distinct
translated quartics. Set \(m=ab/4\), \(d=a+b-4\), \(e=d+2\),
\(f=zw\), and use the same fixed adjunction normalization at both ends.
For a nonzero coefficient tuple \(\rho\), let \(I\) be the active branches,
\(r=|I|\), \(Y\) their reduced union, \(R=Z:Y\) its pure residual (possibly empty),
and \(\delta_p\) the delta invariant of \(Y\) at endpoint \(p\).

## Statement

Write \(J=F_xG_y-F_yG_x=\sum J_i\) using the weighted trace components.
The branch determinant normalization is \(J_i=4n_i v_i x^3\Delta_i\)
in the plus chart; the analogous formula holds at the opposite end.
For \(J_\rho=\sum\rho_iJ_i\), its restriction to either endpoint
plane is the common socle generator multiplied by
\(\sum n_i\rho_i/m\). Thus \(J_\rho=fH_\rho\) in the homogeneous
CI ring with \(H_\rho\) of degree \(d\) precisely for balanced
tuples. The full ambient Jacobian wedge has the branch-sum expression
in determinant frames proved below; in the singleton case its
ideal is the branch determinant ideal, rather than the ramified
projection minor ideal.

For at least two labels, the moving weighted Jacobian cut over a
stable test family has
endpoint module \(M_p\), fitting into
\[
 0\to L_p\otimes\mathcal O_D\to M_p
 \to(A_p/L_p)\otimes\mathcal O\to0,\qquad
 \operatorname{Fitt}_{ab-1}(M_p)=\mathcal I_D,
\]
where \(A_p\) is the endpoint-plane CI algebra of length \(ab\),
\(L_p\) its fixed socle line, and \(D\) the zero divisor of
the weighted logarithmic form. Both ends give the same condition.

The cuts \(B_\rho=V_Z(J_\rho)\) and, at balance,
\(B'_\rho=V_Z(H_\rho)\) have pure residual \(R\) and added endpoint
torsion lengths respectively
\[
 2\delta_p+3r,\qquad 2\delta_p-r.
\]
There is an actual active-branch DVR filtration of the first
torsion module with lengths \(\delta_p,3r,\delta_p\).
The \(f\)-annihilator length in the first torsion jumps from
\(4r-1\) to \(4r\) at balance, despite constant total length
on a fixed active subset. Given the embedded first cut and
degree \(e\), its equations of degrees below \(e\) generate
the homogeneous CI ideal. Given \(Z\), one endpoint germ of the
first cut also recovers the projective tuple \([\rho]\).
The embedded divided cut,
together with \(Y\) and \(d\), determines the CI by the criterion
\[
 \dim_k\operatorname{Hom}_{\mathbf P^3}(\mathcal I_{B'_\rho},
 \mathcal O_Y(-d))=1,\qquad \ker(\phi)=\mathcal I_Z
 \quad(\phi\ne0).
\]

[Socle and branch determinant](../arguments/torus/embedded_jacobian_endpoint_cuts.md#2-one-fixed-socle-line-controls-the-entire-motion),
[Fitting scheme](../arguments/torus/embedded_jacobian_endpoint_cuts.md#3-the-log-normal-determinant-as-a-degeneracy-scheme-in-projective-space),
[active-branch lengths](../arguments/torus/embedded_jacobian_endpoint_cuts.md#4-where-is-the-extra-dimension-coming-from),
and [embedded-cut recovery](../arguments/torus/embedded_jacobian_endpoint_cuts.md#5-how-much-of-the-pair-survives).

## Limitations

This is recovery from an actual embedded cut and the stated data,
not reconstruction from its abstract torsion lengths or the
logarithmic zero divisor. The fixed-active-subset family is not
asserted flat across changes of the participating reduced union.
The ramified projection minor has an endpoint length contribution
even at a singleton, where there is no balanced nonzero tuple.
No arbitrary-degree singleton exclusion follows.

## Review

Sources: STCI-adjoints-and-endpoint-cuts.md and
STCI-endpoints-by-determinants.md. Creative intake distinguished
the existing full-support different from active-branch filtrations,
the actual Fitting scheme and embedded recovery. Constructive
reconstruction and fresh correctness independently established
the weighted Jacobian identities (including both endpoint signs),
DVR-dual filtration, fixed-support flatness, the divided-cut
torsion and recovery even at small generator degrees. The fresh
checker independently replayed the quartic–quintic example in both
charts using explicit polynomial divided differences. Subtracting
residual free rank times the jet depth, the full active cut has
lengths 7,11,14,14 at depths 1–4; the one-active cut 3,3,3,3;
the balanced numerator 8,11,14,14; its divided cut 3,6,6,6.
These check the exact lattice lengths in the example, not general
proof by computation. The literature reviewer verified Noether
linkage, finite duality, nested-sequence determinants and the
relative syntomic trace specialization. The normalization inclusion
uses finite-morphism rather than closed-immersion duality. Editorial
review preserves the distinct Fitting and recovery mechanisms.
The final integrated critic independently reconstructed the active torsion, exact Fitting presentation, low-degree recovery, Laurent descent and simple-separator valuation; distinguished the evaluated balanced condition from a global differential; and checked the related current owners.
