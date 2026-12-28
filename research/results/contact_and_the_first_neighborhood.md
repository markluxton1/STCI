---
id: STCI-R-0219
type: result
title: Which critical contacts already force a factor on the old surface?
scope: "#scope"
statement: "#statement"
proofs:
  - name: the normal coefficient on the full attachment and the single inverse curve
    at: "#proof"
    using: [STCI-R-0200, STCI-R-0215, STCI-R-0218]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---

# Which critical contacts already force a factor on the old surface?

At an attachment point we can change the equation of the surface
and measure the extra contact it creates. For a whole initial range,
the missing contact is exactly the failure to lift a product through
the first neighborhood of the old surface. This gives a way to
detect an equation that would already have worked before the change.

## Scope

Use the [special multiplier setting](special_multipliers_and_residual_contact.md#scope)
in characteristic zero. Thus \(X=V(F)\) and \(X'=V(DF+J)\)
have degrees \(k,a\), with \(a>k\), \(J\) sufficiently deep in
the ideal of the fixed quartic \(C\), and \(D|_C\) has simple
zeros in the good open. Both surfaces are integral and normal off
\(C\). Assume further that \(X\) is normal, and write
\[
                       \operatorname{div}_X J=mC+R,
                       \qquad \Delta=ka-4m>0 .
\]
Require every point of \(C\cap R\) to be in the smooth good open
of \(X\), with \(R\) smooth there meeting \(C\) transversely.
This concerns only the attachments. Singularities of \(X\)
elsewhere on \(C\) are allowed. The surface \(X'\) is also
generically smooth on \(C\), hence normal.

There is a single sheet. For \(p\in C\cap R\) write \(l_p\)
for the extra length of [R-0215](special_multipliers_and_residual_contact.md)
if \(D(p)=0\), and put \(l_p=0\) otherwise.

## Statement

Both \(Z=mC\) and \(R\) are Cartier on \(X\). On the full
intersection \(E=Z\cap R\), let \(B\) be the class of \(J\)
from [R-0218](factoring_on_the_full_attachment.md). Each \(E_p\)
has length \(m\), and
\[
       \operatorname{ord}_{E_p}(B+D|_E)=\min(l_p,m),             \tag{1}
\]
where zero has order \(m\). Consequently if all \(l_p\ge m\),
the old cut already factors on \(X\) and \(Z\) has its own equation.

If the new surface admits any mate, then
\[
                 \sum_{p\in C\cap R}\frac{m}{m+l_p}
                              =\frac{4\Delta}{a}.               \tag{2}
\]
In particular, if \(Z\) has no equation on \(X\) cutting it
out by itself, a mate on \(X'\) requires
\[
 \Delta\ \ge\ \frac{am}{4(2m-1)}\ >\ \frac a8,\qquad
 \#\{p:l_p<m\}\ \le\ \frac{4\Delta}{a}\frac{2m-1}{m}.            \tag{3}
\]
The premise here concerns the given primary part. A different
multiple of \(C\) could have its own equation on \(X\).

## Proof

At attachments the two curves are Cartier by smoothness. Elsewhere
there is only one part of a Cartier cut locally. At an attachment
take ambient parameters \(u=F,t,w\) with \(C=(u,w)\), \(R=(u,t)\).
In local frames we may take
\[
                    f=DF+J=uK(u,t,w)+w^m t .
\]
Indeed \(J|_X\) factors that way up to a unit, absorbed into \(t\).
Then \(E_p\) is given by \(u=t=w^m=0\), and \(B+D|_E\)
is \(K(0,0,w)\bmod w^m\). On \(C\) we have \(K=D\)
in these frames since \(J\) vanishes to order at least two.
This proves (1) where \(D\) is a unit.

At a zero, \(K_t\) is a unit. The critical section in \(t,u\)
satisfies
\[
 u_*=-w^m/K_t,\qquad K(u_*,t_*,w)=-u_* K_u(u_*,t_*,w).
\]
Thus \(K(0,t_*,w)\) vanishes modulo \(w^m\), and
\(f(u_*,t_*,w)/w^m\equiv t_*\pmod {w^m}\). Since the difference
\(K(0,t_*,w)-K(0,0,w)\) is \(t_*\) times a unit, (1) follows.
To compare the critical order here with the divided calculation of
R-0215, blow up \(C\) in the chart \(u=wv\) and divide by \(w\).
The critical section becomes \((t_*,u_*/w)\), the critical order
drops by one and the baseline drops from \(m\) to \(m-1\).
This is the transverse resolution on the smooth open. Equivalently
both descriptions give the same extra chain length. The
factorization assertion is now (1) of R-0218.

Write \(C^2\) for the corrected self-intersection on \(X\).
By the projection formula the number of attachments is
\(A=4a-mC^2\). For a mate on \(X'\) the new corrected square
is \(16/a\) by [the numerical criterion](branch_leading_coefficients.md).
The one-sheet formula of R-0215 gives
\[
                C^2-\frac{16}{a}=\sum_{p:D|_C(p)=0}
                                      \frac{1}{m+l_p}.
\]
There are \(4(a-k)\) summands, with \(l_p=0\) off the attachment.
Moving the sum to the \(A\) attachments therefore gives
\(A-4(a-k)+m(C^2-16/a)=4\Delta/a\), proving (2).
Every incomplete interpolation contributes at least \(m/(2m-1)\).
If no factorization exists at least one is incomplete. This gives (3).

## Limitations

Formula (1) needs only the stated smooth transverse situation at
one point. The global binding of all values by the class in R-0218
requires the Cartier hypotheses. Formula (2) additionally uses the
complete one-sheet comparison, including the assumptions at **all**
zeros of \(D|_C\). The orders beyond \(m\) see further coefficients
of the surface. The [successive replacements](two_successive_surface_replacements.md)
explain how very large orders can arise.

## Review

Independent reconstruction covered the ambient and divided equations,
the order at unmarked points, the first-neighborhood class and the
passage from zeros of the multiplier to the full set of attachments.
