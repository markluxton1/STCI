---
id: STCI-R-0195
type: result
title: "Contact-forced adjoints and homogeneous lifts of logarithmic zero tests"
scope: "#scope"
statement: "#statement"
proofs:
  - name: "smooth endpoint contact and orbit count"
    at: "research/arguments/torus/contact_forced_adjoints.md#smoothness-at-both-ends-determines-the-contact-of-any-pair"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "signed saturation and gradient test"
    at: "research/arguments/torus/contact_forced_adjoints.md#slope-bounds-and-a-gradient-only-sufficient-test"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "opposite-pair determinant"
    at: "research/arguments/torus/contact_forced_adjoints.md#a-determinant-constructs-an-adjoint-from-the-opposite-pair"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "occupied-direction normalized lift"
    at: "research/arguments/torus/logarithmic_adjoint_lifting.md#the-occupied-direction-lift"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "independent plane test"
    at: "research/arguments/torus/logarithmic_adjoint_lifting.md#an-independent-endpoint-plane-degree-test"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "whole-pencil identity and explicit controls"
    at: "research/arguments/torus/logarithmic_adjoint_lifting.md#whole-pencil-homogeneous-identity-for-the-two-boundary-choices"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---
# Contact-forced adjoints and homogeneous lifts of logarithmic zero tests

## Scope

Over an algebraically closed field of characteristic zero, let \(Z=V(F,G)\)
be a proper homogeneous CI of ordered degrees \(a\le b\) with
entire translated-quartic cycle. Put \(d=a+b-4\), \(e=d+2\). Use one
common adjunction normalization of the branch Jacobian classes
\(J_i\), the residue-balance hyperplane and the actual homogeneous
ideal. The smooth endpoint, first-normal order and occupied
quadric hypotheses below are specific to the indicated tests.

## Statement

If the first carrier is smooth at both endpoints then every pair
of its distinct translated branches has the same contact
\(c=6+\mathbf1_{F_y(p_0)\ne0}+\mathbf1_{F_x(p_\infty)\ne0}\).
Any branch on which the carrier is everywhere smooth has weight
\[
 n_{\rm sm}=(cm-4b)/(4a+c-14),\qquad m=ab/4 .
\]
Consequently, with \(l\) singular orbits and their actual transverse
lengths \(n_i\), the number of labels is
\[
N=l+(m-\textstyle\sum_{\rm sing}n_i)/n_{\rm sm}.
\]
For normal orders \(r,s\) along a branch of weight \(n\), put
\(A_0=4(as+br)-14rs,\ M=m-rs\). If its common horizontal
normal roots have direction-to-base slope at least \(\rho\ge0\),
and \(n\ge n_0\ge rs\), the signed balance gives
\[
 n_{\rm opp}\ge A_0-7M+\rho(n_0-rs)+n_6,
\]
where \(n_{\rm opp}\) is the opposite label's weight and \(n_6\)
the total weight of contact-six labels. In particular, if the
right side without \(n_6\) reaches \(m-n_0>0\), all remaining
weight belongs to the opposite label. If the scheme \(V(F,G,\nabla F)\)
is finite of length \(g\), the existing first-normal slope bound gives
\[
 g< b(4a^2-14a+16)/(ab-4)\quad\Longrightarrow\quad N>1.
\]
When the opposite pair occurs, express \(xF,yG\) in the two cubics
\(z^2y-x^3,y^3-xw^2\) after diagonal normalization. The determinant
of their coefficient matrix is a nonzero degree-\(d\) logarithmic
adjoint supported on that pair. Its coefficients are determined by
the actual local trace lengths, not just by reducedness.

For marks \([1:u_i:v_i]\), put \(q_i=u_i/v_i,\ h_i=1/v_i\).
For a cluster on the occupied quadric \(q=c\), let \(J_c=\sum_{i:q_i=c}J_i\),
\(Q_c=czw-xy\), \(K_\xi=\xi z^3w-x^4\). Away from the cluster poles
\(\xi=h_i\), the exceptional logarithmic form vanishes precisely
when a degree-\(d\) homogeneous class satisfies
\[
 Q_cH=0,\qquad K_\xi H=z^2J_c .
\]
The equivalent first-order simultaneous lift
\[
 (z^2Q_c+\epsilon K_\xi)(H_0+\epsilon H_1)=
 \epsilon z^2J,\quad \epsilon^2=0,\ H_0\ne0
\]
requires the two classes in the balanced adjoint space (or the
specified nilradical-annihilator restriction); it is not an
unrestricted homogeneous first-order correction. The ordinary
and exceptional reciprocal-power coefficients recover that
space even at multiple logarithmic zeros. The independent
\(x=z\) plane-residue test puts \(Z'=z/w,\ Y'=y/w\) on \(w=1\),
and lets \(j\) be the plane CI Jacobian. Take the class equal to
\(j/(T-Y')\) on all interior factors (ordinary direction), or
\(j/(\xi-Z')\) on the selected cluster factors (exceptional
direction), and zero on all remaining factors including the
endpoint. Away from the selected poles, its minimum polynomial
degree is exactly \(e-1\) at a zero of the corresponding log form
and \(e\) otherwise. This is distinct from the earlier \(w=z\)
degree tests.

Over the entire quadric pencil the degreewise actual adjoint map
has a quotient line. For distinct spectral marks \(q_i\) of total
weights \(m_i\), set \(R_i(T)=\prod_{j\ne i}(T-q_j)\),
\(L=\sum m_iR_i,\ K=\sum m_iq_iR_i\) and
\(\mathcal N=2(F_zG_w-F_wG_z)\). The joint homogeneous identity is
\[
 L(T)\mathcal N-K(T)J=(xy-Tzw)S(T)\pmod{(F,G)},
\]
with a polynomial of balanced degree-\(d\) classes \(S(T)\).
This retains the identity even at occupied members without
dividing by their zero divisors. Explicit reduced sextic–octic
and quartic–quintic controls illustrate the two kinds of lifts;
in the latter the displayed identity lifts already modulo \(F\).

[Contact](../arguments/torus/contact_forced_adjoints.md#smoothness-at-both-ends-determines-the-contact-of-any-pair),
[slope](../arguments/torus/contact_forced_adjoints.md#slope-bounds-and-a-gradient-only-sufficient-test),
[determinant](../arguments/torus/contact_forced_adjoints.md#a-determinant-constructs-an-adjoint-from-the-opposite-pair),
[net lifting](../arguments/torus/logarithmic_adjoint_lifting.md#the-occupied-direction-lift),
[plane test](../arguments/torus/logarithmic_adjoint_lifting.md#an-independent-endpoint-plane-degree-test),
and [whole-pencil identity](../arguments/torus/logarithmic_adjoint_lifting.md#whole-pencil-homogeneous-identity-for-the-two-boundary-choices).

## Limitations

The sufficient gradient and slope tests use existing contact
budgets and need not detect singleton support. No balance tuple
need exist for a singleton. Constancy of the polar ratio records
a single supporting quadric, not necessarily one translate.
None of the ordinary or exceptional tests suffices for simultaneous
homogeneous CI realization.

## Review

Sources: STCI-forcing-logarithmic-adjoints.md,
STCI-log-zeros-and-adjoints.md, and STCI-logarithmic-differentials.md.
Creative intake and constructive reconstruction separated these
actual source tests from free marked-moduli geometry. Fresh
independent correctness reconstructed the contact and signed
saturation, gradient test, nested-sequence determinant, degreewise
net map, exceptional lift with annihilator restriction, reciprocal
basis, independent plane Euler–Jacobi cutoff, and whole-pencil
identity even at occupied marks. The explicit opposite-pair
determinant identity was independently checked by exact Gröbner
reduction; the sextic–octic division and branch values and the
quartic–quintic lift modulo F were independently replayed by
polynomial expansion. Literature review confirmed the residue
transformation law, Euler–Jacobi hypotheses and the scope of the
prior singleton carrier exclusion. Editorial review preserves the
known slope and weighted compression results rather than presenting
them as independent obstructions. Final independent critic reconstructed the integrated proofs, checked
source hypotheses, replayed exact controls, and found no blocking
mathematical or integration defect.
