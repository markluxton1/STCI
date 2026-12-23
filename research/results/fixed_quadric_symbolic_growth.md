---
id: STCI-R-0168
type: result
title: "Sharp symbolic growth for fixed quadric section and first layer"
scope: "#scope"
statement: "#statement"
proofs:
  - name: "symbolic lattices, marked cyclic quotient, and degree-a lift interpolation"
    at: "research/arguments/carriers/fixed_quadric_symbolic_growth.md#maximal-slope-with-a-prescribed-first-layer"
    using: [STCI-R-0020, STCI-R-0113]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---
# Sharp symbolic growth for fixed quadric section and first layer

## Scope

Over C, fix the rational quartic C on Q and an effective residual R of
class (a-1,a-3) on Q not containing C. Consider normal integral degree-a
lifts S of C+R for which C is Q-Cartier, with D=R|_C=sum e_p p,
N=4a-6. The scheme Z_n is obtained by dividing the cut of the
(n+1)-st symbolic thickening of C on Q by the ideal of C; it lies on R.
Write ell_{n,p}=length_p Z_n, B=Z_1, b_p=ell_{1,p}, b=deg B,
s_p=e_p-b_p. Attainment with the derivative fixed requires a>=5.

## Statement

The lengths are the actual residual colengths
ell_{n,p}=nb_p+d_{n,p} for the saturated multiplication defects d_{n,p};
a local Cartier multiple yields an additive period. Their total
asymptotic slope lambda is C.R=8-C^2, and a mate exists exactly at
lambda=8-16/a.

For each p with s_p>0 let rho_p be the intersection multiplicity
of R with a general smooth germ meeting C at p to order s_p.
For a>=5 every nonzero B<=D occurs. The maximum slope at fixed B,
attained by general lifts even with the entire first normal derivative
fixed, is
\[
 \lambda_{\max}(B)=b+\sum_{s_p>0}\frac{s_p^2}{s_p+\rho_p},\qquad
 N/2<\lambda_{\max}(B)\le (N+b)/2.
\]
The local upper bound holds in every degree within the stated scope.
At smooth R-contacts with b_p>0 every lift has
ell_{n,p}=nb_p+(e_p-b_p) floor(n/2).
With reduced D every normal lift has actual index k_p, and
ell_{n,p}=floor(n/k_p). For smooth R with reduced D, the same
section and derivative can give identical first m residual schemes
but different slopes if a>=m+4.

## Proof

[Fixed-section symbolic growth](../arguments/carriers/fixed_quadric_symbolic_growth.md)
gives the Cartier period, lattice specialization, marked A-type
calculation, global lift construction and exact reduced-attachment
profile. The maximum is not a lower bound for special lifts.
See also the [weighted residual divisor-class exclusion R-0169](fixed_quadric_residual_jacobian.md).

## Limitations

The hypotheses exclude multiple-C quadric sections, nonnormal carriers, and a degree-independent finite-prefix theorem. The sharp maximum is an upper bound, not a universal lower bound. Simultaneous realization at all attachments and the minimum over special residuals remain unresolved.

## Review

The December 23, 2026 Batch 7 fresh correctness reconstruction checked
actual symbolic/completed primary ideals, cancellation even for nonreduced
R, finite principal-part ranks, general marked Morse model, cyclic
quotient coefficient calculation and index k/gcd(k,s), faithful-flat
Cartier descent, global interpolation and Bertini, visible-contact
rigidity, and degree-controlled critical-value perturbations. The
classical ADE inputs are Jaffe §§4–5 and Brevik–Nollet Thm 2.6;
the Hodge result is R-0113. No priority claim is made. Scope does
not extend to higher quadric multiplicity, nonnormal lifts, or
independent realization of all contact indices. No degree-independent
minimum over special R is established.
