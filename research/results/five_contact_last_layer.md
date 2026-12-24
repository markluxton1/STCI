---
id: STCI-R-0197
type: result
title: "Five-contact last-layer bound and recovery of a hidden quintic"
scope: "#scope"
statement: "#statement"
proofs:
  - name: "last layer of the chosen curvilinear direction"
    at: "research/arguments/torus/five_contact_last_layer.md#last-nonzero-power-of-the-quadric"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "endpoint separator and opposite partner"
    at: "research/arguments/torus/five_contact_last_layer.md#endpoint-separators-force-the-opposite-partner"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "unique hidden quintic from length-six truncation"
    at: "research/arguments/torus/five_contact_last_layer.md#the-length-six-truncation-determines-the-hidden-quintic"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---
# Five-contact last-layer bound and recovery of a hidden quintic

## Scope

Characteristic zero, a proper homogeneous CI of degrees \(a,b\)
whose entire support consists of translated quartic orbits. The chosen branch
\(C=[1:r:r^3:r^4]\) has generic curvilinear algebra of length
\(n\ge2\) and first transverse relation prescribed by the
explicit quartic–quintic example:
\[
 D_1=(1+r^5)h+2r^4Q=0\bmod\mathfrak m^2,\quad
 h=y-r^3,\quad Q=xy-zw.
\]
Other transverse factors need not be curvilinear.

## Statement

The last power \(Q^{n-1}\) retains the five interior contacts
\(r^5=-1\) with order at least \(n-1\) apiece. Multiplication by
the product of the powers of ideals of the other components
gives a nonzero map from the endpoint separator ideal restricted
to \(C\) into the socle line \(\omega_C(4-a-b)\) twisted by
\(2(n-1)\). For remaining branches \(C_i\) of
weight \(n_i\) and total contact \(\delta_i=\ell(C_i\cap C)\),
\[
 4(a+b)-14\le3(n-1)+\sum_i n_i\delta_i .
\]
A singleton of length \(ab/4\) with this specific first
normal relation must therefore satisfy
\(5(n-1)\le8(n-1)+14-4(a+b)\).

For \((4,5)\), the inequality with \(n\ge3\) forces exactly
the weighted opposite pair \(3[C]+2[C_-]\),
where \(C_-=[1:r:r^3:-r^4]\). For \(n=2\),
if the opposite label is absent, a local adjustment of the
quadric at an endpoint saves one separator factor of order
three. Restoring that factor forces too many zeros of the
same last-layer map. Thus the opposite label must occur,
without this test alone asserting the full cycle at \(n=2\).

For the actual powered pair, using the explicit
[R-0089](quartic_quintic_nonzero_first_moment.md) equations \(F,G\),
\[
 A_c=F^2+z(Q+cz^2)G,\qquad G^2,\quad c\ne0,
\]
of degrees \((8,10)\) with cycle \(12[C]+8[C_-]\),
the length-six generic truncation at \(C\) lies in the
quintic \(G\). It determines that quintic up to scalar:
this \(G\) is irreducible, and any independent
quintic through the truncation would cut \(6C\) with one
residual line. For a plane equation \(\pi\) through the line, the degree-eleven
product \(\pi Q^5\) is a nonzero socle section on \(C\), of
line-bundle degree 18 but with five contact zeros of order five
(total at least 25), impossible.

[Last-layer bound](../arguments/torus/five_contact_last_layer.md#last-nonzero-power-of-the-quadric) · [Opposite partner](../arguments/torus/five_contact_last_layer.md#endpoint-separators-force-the-opposite-partner) · [Hidden quintic recovery](../arguments/torus/five_contact_last_layer.md#the-length-six-truncation-determines-the-hidden-quintic).

## Limitations

These constraints use the prescribed embedded generic first
relation and curvilinearity at the chosen branch. They do not
apply to an arbitrary singleton of the same bidegree or recover
a quintic from its Chow cycle alone. The singletons with
generator degree at most four are already excluded by
[Djaljapayan's characteristic-zero Theorem 1.1](https://arxiv.org/pdf/2612.26121); the new observation
here is the information retained by the last layer of this
actual family and its embedded truncation.

## Review

Sources: STCI-five-contacts.tex, STCI-normal-determinant-45.md,
and the actual powered quartic–quintic example. Creative review
isolated the last-layer contact bound and recovery of a lower
degree quintic from the embedded generic truncation. The
constructive and fresh correctness reviews independently
reconstructed the socle degree, five intrinsic factors, local
separator saving at a contact-three endpoint for n=2, and
hidden-quintic uniqueness (including Segre bidegrees and residual
line). Primary literature review distinguished ordinary
adjunction/Noether linkage from the conditional embedded
curvilinear application and the existing general degree-four
singleton exclusion. Exact symbolic checks of the first-normal
and Segre identities support the explicit example. Editorial
review retains the prescribed direction and nonzero shear
conditions. No general singleton exclusion or priority change
follows. The final integrated critic reconstructed the prescribed-direction
proof and hidden-quintic recovery, replayed exact symbolic identities,
and found no blocking defect.
