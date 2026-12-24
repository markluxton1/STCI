---
id: STCI-R-0198
type: result
title: "Quartic interpolation through a generic triple and the fivefold numerical layers"
scope: "#scope"
statement: "#statement"
proofs:
  - name: "generic containing-quartic interpolation"
    at: "research/arguments/residuals/triple_quartic_interpolation.md#all-containing-quartics-by-two-normal-coefficients"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "two-chart forced numerical layers"
    at: "research/arguments/residuals/triple_quartic_interpolation.md#the-numerical-specialization-and-its-two-chart-gluing"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "classification and exact rank certificate"
    at: "research/arguments/residuals/triple_quartic_interpolation.md#exact-spaces-of-quartics-under-the-numerical-specialization"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---
# Quartic interpolation through a generic triple and the fivefold numerical layers

## Scope

Over an algebraically closed field of characteristic zero,
with the fixed smooth rational quartic
\(C=[s^4:s^3t:st^3:t^4]\subset\mathbf P^3_{[z:x:y:w]}\).
The general formula concerns the pure closure of a generic curvilinear triple for which the
quadric \(Q=xy-zw\) is a transverse parameter. The subsequent
finite classification concerns triples with two specified
numerical layers, not arbitrary triples or actual fivefold CIs.

## Statement

In the balanced normal frame on \(z=1\), \(r=x\),
\(v=y-r^3\), \(u=w-r^4-3rv/2\), write the first direction
\((u,v)=(R,S)e\) with coprime degree-\(\nu\) binary forms.
Put \(W=R+rS/2\ne0\), \(T=R+3rS/2\), \(m=Rv-Su\),
and \(m=\phi e^2\) on the generic triple. For the scheme
parameters \(h=xy/(zw)-1\), \(\eta=zy^2/(x^2w)\), write
\(\eta-1=c_1h+c_2h^2\) modulo \(h^3\). The coefficients are
\[
 c_1=1-rS/W,\qquad c_2=(c_1-1)^2+r^5\phi/W^3 .
\]
All nonzero containing quartics \(F=LH+MJ+B_2Q\), with \(L,M\)
linear, \(B_2\) quadratic, \(H=z^2y-x^3\),
\(J=y^3-xw^2\), arise from
\(f\in k[r]_{\le9-\nu}\setminus\{0\}\) satisfying the three
coefficient gaps \([r^j]Wf=0\) for \(j=2,5,8\), and
\[
 Wf=L_0+r^6M_0,\quad Sf=(B_2)_0+2r^5M_0,\qquad
 \phi=-\frac{\mathcal E(f)+\lambda W^2}{f}.
\]
Here \(\mathcal E(f)\) is the quadratic normal term computed
by the explicit lift in the proof, and \(\lambda Q^2\) is
its remaining freedom. This is an exact classification of
generic triples on quartics in the specified parameter
chart. For a fixed pair \(c_1,c_2\), the vector dimension is
the nullity of \(f\mapsto f\phi+\mathcal E(f)\) modulo
\(kW^2\) on the gap space; \(\lambda\) is then determined uniquely.

In a hypothetical singleton \((4,5)\) proper CI, the generic
algebra is a curvilinear length-five algebra; its saturated
layers satisfy
\[
 E_1=L=\mathcal O(-7+\nu),\quad E_2=\mathcal O(-11),
 \quad E_2=L^2(\Delta),\quad\deg\Delta=3-2\nu,\quad
 \nu=0,1 .
\]
The two-chart transition, accounting for the moving opposite
parameter, is \(\phi_\infty(1/r)=r^{7-3\nu}(\phi+P)\),
with the explicit normal correction \(P\) in the proof.
Imposing the numerical data on the pure triple only, the
constant-direction case has a two-dimensional quartic space.
The linear-direction cases have exact rank/nullity table:
dimension one at the ordinary interior and two endpoint
types, and dimension four at the exceptional interior and
endpoint types, consisting only of linear multiples of the
indicated cubic. The endpoint at infinity is obtained by
reversal. Every nonzero quartic in the dimension-one or
dimension-two spaces is irreducible. The interior norm gcd is
\(\rho^{22}(\rho+1)^{10}D_0^{34}E_0^6\);
the verified rank proof is uniform on the allowed types,
not a sample calculation.

[Interpolation proof](../arguments/residuals/triple_quartic_interpolation.md#all-containing-quartics-by-two-normal-coefficients),
[numerical specialization and gluing](../arguments/residuals/triple_quartic_interpolation.md#the-numerical-specialization-and-its-two-chart-gluing),
and [complete rank table and exact replay](../arguments/residuals/triple_quartic_interpolation.md#exact-spaces-of-quartics-under-the-numerical-specialization).

## Limitations

The numerical specialization describes an intermediate pure
triple, not an extension to a fivefold or the existence of a
quintic mate. The degree-four singleton carrier is already
excluded ([R-0001](quartic_carrier_exclusion.md); Djaljapayan,
[Theorem 1.1](https://arxiv.org/abs/2612.26121)), and neither the
classification nor the rank computations add an unrestricted
exclusion. The [common-quartic ancestor incidence R-0071](quartic_ancestor_direction_reduction.md)
remains a distinct problem.

## Review

Sources: STCI-triple-quartics.tex and its exact SymPy verifier.
Creative and constructive review isolated the complete generic
interpolation and the narrower forced two-chart classification.
Fresh independent correctness review reconstructed the saturated
layer degrees and middle perfect pairing, all interpolation
normalizations including endpoint reversal, and the rank proof
from the exact norm gcd. The source verifier was replayed twice,
including the independent replay. The endpoint nullities and
the interior exceptional rank-three case are exact. Primary
literature review confirmed FKL linkage, the quasiprimitive
filtration of Bănică–Forster, and the already known characteristic-zero
quartic-carrier exclusion. Editorial review distinguishes these
pure triples from actual fivefold extensions and from the
common-ancestor incidence. The final integrated critic independently reconstructed the key
chart identities and weighted sequence, checked source theorems and
replayed both original scripts; no blocking defect was found.
