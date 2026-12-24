---
id: STCI-R-0196
type: result
title: "Stable logarithmic zero scheme: residue duality and trace discriminant"
scope: "#scope"
statement: "#statement"
proofs:
  - name: "normal determinant and exact cokernel"
    at: "research/arguments/torus/logarithmic_zero_scheme_duality.md#the-normal-determinant-and-its-cokernel"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "perfect stable residue pairing"
    at: "research/arguments/torus/logarithmic_zero_scheme_duality.md#the-fixed-pairing-on-sections-at-the-moving-zeros"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "universal log Kodaira-Spencer quotient and trace discriminant"
    at: "research/arguments/torus/logarithmic_zero_scheme_duality.md#the-trace-algebra-of-the-zeros-and-logarithmic-kodairaspencer"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "critical value coframe"
    at: "research/arguments/torus/logarithmic_zero_scheme_duality.md#critical-values-compute-the-volume-on-the-simple-zero-locus"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "actual equation comparison"
    at: "research/arguments/torus/logarithmic_zero_scheme_duality.md#comparison-with-the-two-original-equations"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---
# Stable logarithmic zero scheme: residue duality and trace discriminant

## Scope

The stable genus-zero universal marked curve \(\pi:\mathcal C\to B\),
\(B=\overline M_{0,N+1}\), with \(N\ge2\) finite labels and one
infinity label, over an algebraically closed field of characteristic zero;
positive integral weights \(n_i\), \(m=\sum n_i\ne0\).
Use the relative log-canonical line \(\mathcal L=\omega_\pi(\Sigma)\),
its weighted residue
section \(\Omega\), finite flat zero scheme \(p:D\to B\) of
degree \(N-1\), and \(U=\ker(\sum n_i b_i)\subset k^N\).
The universal family is independent of any actual translated CI.

## Statement

The relative logarithmic normal quotient \(\mathcal N_{\log}\)
has the square injective map with precise cokernel
\[
 0\to U\otimes\mathcal O\to\mathcal N_{\log}
 \to\mathcal O_D\to0 .
\]
Restriction of the residue forms \(\alpha_b=\sum n_i b_i\,d\log(T-\tau_i)\)
(extended on stable trees by the node residues) identifies \(U\otimes\mathcal O_B\simeq p_*(\mathcal L|_D)\).
The perfect pairing in these sections is
\[
 -\sum_{\zeta\in|D|}\operatorname{Res}_\zeta
  \frac{\alpha_b\alpha_c}{\Omega}=\sum_i n_i b_i c_i ,
\]
where the full residues include jets at multiple zeros and the
formula extends to stable broken curves by node-residue cancellation.

The universal log Kodaira–Spencer quotient gives
\[
 0\to\mathcal O_B\to p_*\mathcal O_D\to
 T_B(-\log\partial B)\to0 .
\]
It splits by normalized trace. The ordinary trace discriminant
of the finite algebra is thus a section of
\(\omega_B(\partial B)^{\otimes2}\), vanishing precisely on
nonreduced zero fibers. This differs from the always-perfect
residue pairing, and pole collision after stable reduction does
not automatically cause discriminant vanishing.

On the simple-zero smooth locus the critical value ratios
of \(P(T)=\prod(T-\tau_i)^{n_i}\) give a logarithmic coframe
\(\beta_j=d\log(P(\zeta_j)/P(\zeta_r))\), \(1\le j<r=N-1\).
The trace discriminant in the resulting determinant identification
is \((\bigwedge_j\beta_j)^{\otimes2}\). The formula for individual
one-forms can be pulled back to actual marked pencil curves;
wedges of degree above one vanish there. For an actual homogeneous
pair the branch trace comparison uses its common fixed-pair
adjunction frame.

[Normal determinant](../arguments/torus/logarithmic_zero_scheme_duality.md#the-normal-determinant-and-its-cokernel),
[residue pairing](../arguments/torus/logarithmic_zero_scheme_duality.md#the-fixed-pairing-on-sections-at-the-moving-zeros),
[trace discriminant](../arguments/torus/logarithmic_zero_scheme_duality.md#the-trace-algebra-of-the-zeros-and-logarithmic-kodairaspencer),
[critical-value coframe](../arguments/torus/logarithmic_zero_scheme_duality.md#critical-values-compute-the-volume-on-the-simple-zero-locus),
and [actual equation comparison](../arguments/torus/logarithmic_zero_scheme_duality.md#comparison-with-the-two-original-equations).

## Limitations

The tangent quotient is for the universal base; an arbitrary
classifying map pulls back that bundle rather than identifying it
with the tangent bundle of the source. The critical point coframe
requires simple zeros. The scheme pairing, finite algebra and
discriminant still make sense at repeated zeros. The construction
is automatic from a marked configuration of positive weights,
so it alone does not impose simultaneous CI realization or
exclude singleton support (which has only two punctures).

## Review

Source: STCI-log-normal-determinant.md. Creative intake
identified the universal stable test geometry beyond the prior
weighted finite flat divisor. Constructive reconstruction and fresh
independent correctness checked the normal-map quotient, perfect
residue pairing (including node cancellation and multiple zeros),
base-pushforward exact sequence, the universal logarithmic
Kodaira–Spencer quotient and normalized trace splitting, distinct
trace discriminant and critical-value coframe. The latter was
also verified directly by the polynomial numerator of a tangent
motion modulo the critical algebra. Independent primary-literature
review confirmed Keel–Tevelev log-canonical evaluation, Varchenko
residue and critical-algebra tangent comparison on the smooth
configuration locus, Hacking's universal log KS, and finite trace
discriminant criterion. The stable extension and square
discriminant identity are distinguished from the established smooth
comparison. Editorial review centralizes the universal normal
cokernel proof here; the actual endpoint Fitting comparison is
retained separately. Final independent critic reconstructed the integrated proofs, checked
source hypotheses, replayed exact controls, and found no blocking
mathematical or integration defect.
