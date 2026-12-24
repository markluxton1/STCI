---
id: STCI-R-0199
type: result
title: "Early weighted fivefold obstruction and arbitrary-degree connecting-map test"
scope: "#scope"
statement: "#statement"
proofs:
  - name: "weighted sequence and duality"
    at: "research/arguments/residuals/fivefold_weighted_trace.md#intrinsic-sequence-on-ambient-ideals"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "moving direction"
    at: "research/arguments/residuals/fivefold_weighted_trace.md#moving-direction-three-tests-exact-elimination-cubic"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "constant mixed section"
    at: "research/arguments/residuals/fivefold_weighted_trace.md#constant-direction-a-mixed-section"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "arbitrary-degree connecting-map criterion"
    at: "research/arguments/residuals/fivefold_weighted_trace.md#arbitrary-degree-ambient-ideal-criterion"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---
# Early weighted fivefold obstruction and arbitrary-degree connecting-map test

## Scope

Over an algebraically closed field of characteristic zero,
a hypothetical proper singleton \((4,5)\) CI supported on the
fixed rational quartic \(C=[s^4:s^3t:st^3:t^4]\). Its generic
curvilinear algebra and forced numerical layers are as in the
[triple interpolation proof](../arguments/residuals/triple_quartic_interpolation.md#the-numerical-specialization-and-its-two-chart-gluing).
The first part is an independent obstruction from the embedded double, before imposing final
extension coefficients. The final connecting-map criterion
applies to a proper homogeneous CI of arbitrary degrees with
sole reduced support a smooth connected curve.

## Statement

Let \(D,Y\) be the embedded double and triple defined by the
saturated second and third powers on the hypothetical CI.
For the ambient ideals \(I=\mathcal I_C,J=\mathcal I_D\) of the
curve and double, put \(W_3=IJ,W_4=J^2,W_5=IJ^2\),
\(U=J/IJ\), and \(L=E_1\).
Here \(W_3/W_4=L\otimes U\) and
\(W_4/W_5=\operatorname{Sym}^2 U\). The triple quotient
\(q:U\to E_2\) is unique up to scalar because
\[
 U\simeq\mathcal O(-11)\oplus\mathcal O(-10+\nu),\quad
 E_2=\mathcal O(-11),\quad\nu=0,1 .
\]
The ambient weighted connecting map after twisting by five
must vanish:
\[
 \partial:H^0((L\otimes U)(5))\to
 H^1((\operatorname{Sym}^2U)(5)),\qquad \partial=0 .
\]
The composite with \(H^1(\operatorname{Sym}^2q(5))\)
is zero by actual CI duality, and the latter map is an
isomorphism by the forced degrees. This is not the global
Euler–Jacobi residue statement.

For the moving direction, the three pure-cube tests and
two-chart gluing force the exact Gröbner basis
\((6B^2h-1,A-B^2,p-B,t)\), with the
[normalizations and auxiliary inverse](../arguments/residuals/fivefold_weighted_trace.md#moving-direction-three-tests-exact-elimination-cubic)
specified in the proof. The resulting specific cubic
contains the pure triple, contrary to linkage and
\(H^0(\mathcal I_Y(3))=0\). In the constant direction the
mixed section \(em\), not a pure cube, has residue
\(-5/2\), contradicting the connecting map vanishing.
Both exact calculations are replayed by the source checker.
Linkage also gives the exact quartic count
\(h^0(\mathcal I_Y(4))=2-\nu+h^1(\mathcal I_D(1))\).

More generally set \(k=a+b-4\) and let \(\ell\ge2\) be the
top nonzero generic maximal-ideal exponent. Take \(J\) to be
the ambient preimage of the saturated generic square, put
\(W_{2j}=J^j,\ W_{2j+1}=IJ^j\). The actual map into the
socle line
\(\mu:W_\ell/W_{\ell+1}\to\omega_C(-k)\) gives
\[
 H^0((W_{\ell-1}/W_\ell)(k))\xrightarrow{\partial}
 H^1((W_\ell/W_{\ell+1})(k))
 \xrightarrow{H^1(\mu(k))}H^1(\omega_C)
\]
with zero composite; the last map is onto by the nonzero
ordinary-power multiplication and Serre duality. Thus
\(\partial\) cannot be surjective. For transverse embedding
dimension two the saturated-square preimage is \(I^2\),
so the criterion uses ordinary powers.

[Proof and exact replay](../arguments/residuals/fivefold_weighted_trace.md),
including [the arbitrary-degree criterion](../arguments/residuals/fivefold_weighted_trace.md#arbitrary-degree-ambient-ideal-criterion).

## Limitations

The fivefold obstruction is an independent early proof
mechanism in an already excluded degree pair
([R-0001](quartic_carrier_exclusion.md); Djaljapayan,
[Theorem 1.1](https://arxiv.org/abs/2612.26121)). The arbitrary-degree
connecting map is a necessary test depending on the embedded
square preimage and top order; it may be inconclusive and is
not an unrestricted STCI exclusion or a classification of
extensions to actual homogeneous equation pairs.

## Review

Sources: STCI-fivefold-trace.tex and its exact SymPy verifier.
Creative and constructive review isolated the early embedded-double
obstruction and arbitrary-degree top connecting map. Fresh
independent correctness reconstructed the saturated generic powers,
relative perfect middle pairing, uniqueness of q and the H¹
symmetric-square isomorphism, and Serre-dual surjectivity even for
transverse embedding dimension two. Independent exact replay
checked the moving ideal equality, resulting cubic and constant
mixed residue −5/2. Primary literature review confirmed FKL
linkage and Bănică–Forster numerical filtration hypotheses;
Djaljapayan's known quartic-carrier theorem remains authoritative.
Editorial review distinguishes the Serre trace from global
Euler–Jacobi, and the early obstruction from the existing terminal
Fitting argument. Final integrated critic disposition is recorded
in the integrated PR.
