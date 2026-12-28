---
id: STCI-R-0220
type: result
title: How two successive changes of surface concentrate contact
scope: "#scope"
statement: "#statement"
proofs:
  - name: the exact exponent at a new zero and the curve carrying the high contact
    at: "#proof"
    using: [STCI-R-0214, STCI-R-0215]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---

# How two successive changes of surface concentrate contact

A single homogeneous equation can produce enormous extra contact at
selected points while the original residual survives. The contact
is accounted for by a second curve, which moves and grows in degree.
This gives an exact comparison for attempts to control high
coefficients by looking only at the old residual.

## Scope

Fix the smooth quartic \(C=[s^4:s^3t:st^3:t^4]\) in characteristic
zero over an algebraically closed field. Take \(X=V(F)\) integral of
degree \(k\), smooth off \(C\), and \(G\) of degree \(b\) cutting
\(X\) properly through \(C\). Use
\[
 [V(F,G)]=m_0[C]+[R_G],\qquad
 \Delta_0=kb-4m_0,\qquad z_i=v_i(G|_X)
\]
in the notation of [R-0214](high_order_surface_intersections.md).
Fix a general form \(L\) of degree \(k\). For sufficiently large
\(N\) with \(d=Nb\) divisible by \(k\), set
\[
 a=d+k=\lambda k,\qquad U=PF+G^N,\qquad X'=V(F^\lambda+LU)
\]
with \(P\) general of degree \(d-k\). This is a special multiplier
as in [R-0215](special_multipliers_and_residual_contact.md),
\[
      X'=V(DF+J),\qquad D=F^{\lambda-1}+LP,\qquad J=LG^N .
\]
On \(X\) the cut by \(J\) has multiplicity \(m=Nm_0\) on \(C\)
and residual cycle \([V(F,L)]+N[R_G]\) of degree
\(\Delta=k^2+N\Delta_0\).

## Statement

The zeros of \(D|_C\) are simple and in the good open. On every
sheet \(\alpha\) of branch \(i\) the additional lengths are
\[
 l_{p,\alpha}=
 \begin{cases}
 0 & P(p)=0,\\
 (\lambda-1)N z_i & L(p)=0 .
 \end{cases}                                                     \tag{1}
\]
Thus, writing \(l_p\) for the sum on that fiber,
\[
 \sum_{p:D|_C(p)=0}\frac{1}{m+l_p}
    =\frac{4b(1-1/\lambda)}{m_0}
    \ \ge\ \frac{16(1-1/\lambda)}{k}.                            \tag{2}
\]
The inequality is **strict** if the original residual was nonempty.
Consequently \(X'\) admits a mate if and only if \(G\) was a mate
on \(X\). When it was, \(U\) is a mate on \(X'\).

The sum of all the extra lengths in (1) equals the part over \(C\)
of the zero divisor of \(F^{\lambda-1}\) on the moving curve
\(V(L,U)\). The part away from \(C\) has degree
\((\lambda-1)Nk\Delta_0\).

In particular if unrestricted STCI holds, these changes can be
made with the **same** reduced residual \(V(F,L)\) on the old
surface for all large divisible \(N\), with \(\Delta=k^2\), and
\[
                          \sum_p l_p=k d^2 .
\]
This realizes equality in the [bound using the number of affected
points](special_multipliers_and_residual_contact.md#what-the-placement-of-the-zeros-already-decides).
It is a conditional construction. It does not presume that a
starting pair with \(\Delta_0=0\) has been found.

## Proof

Choose \(L\) first. Its zeros along \(C\) are simple and avoid
the bad fibers and \(C\cap R_G\). It contains no component of \(R_G\)
and is transverse to \(X\) off \(C\) by Bertini. Its curve on \(X\)
is generically reduced, hence reduced by purity. Choose \(P\) with
the same avoidance, also avoiding the zeros of \(L|_C\).
The new surface is integral by Bertini. Off \(V(LF)\) the linear
system spanned by \(F^\lambda+LG^N\) and the multiples of \(LF\)
projects to a Veronese embedding there, and has no fixed surface.
It is smooth off the base for a general member. At generic points
of \(V(F,L)\) the differential is \(G^N dL\), and on \(R_G\)
generically it is \(LP\,dF\). Both are nonzero. Thus \(X'\)
is normal off \(C\). The depth threshold on \(J\) holds for large
\(N\) since \(F\) is fixed.

Over a zero of \(P\) there is no old residual, giving zero extra
length. Over a zero of \(L\) use the transverse resolution of
R-0214. In local frames \(F=w^c h u\) with \(h\) a unit,
\(u=0\) the strict old surface and \(w=0\) exceptional. On \(u=0\)
the restriction of \(G\) is \(w^{z_i}\) times a unit. Hence
\[
 v=U/w^c=(Ph+T)u+w^{Nz_i-c}g,\qquad g\text{ a unit},\quad
                                    T\in(w)
\]
by lifting the restriction and using the high exceptional order
of \(G^N\). The ambient order of \(G\) need not be \(z_i\).
Now \(t=L,v,w\) are parameters and \(u\bmod v\) has order
\(Nz_i-c\) in \(w\) with unit coefficient. The divided equation is
\[
 tv+w^{(\lambda-1)c}h^\lambda u^\lambda
     =tv+w^{\lambda Nz_i-c}H(t,w)+v w^{(\lambda-1)c}B(t,v,w),
\]
with \(H\) a unit. Divide by \(H\) and absorb the last term into
the first coordinate, preserving the marked axes. This gives the
chain exponent \(\lambda Nz_i-c\) instead of \(Nz_i-c\), as in (1).

There are \(4(d-k)\) zeros of \(P\) and \(4k\) of \(L\). Their
summands in (2) are respectively \(1/m\) and \(1/(\lambda m)\).
The right side of (2) is precisely the **upper** bound required
by R-0215 for a mate. If \(\Delta_0=0\), the ideal
\((U,F^\lambda+LU)=(U,F^\lambda)\) gives sole support directly.

Finally \(V(L,U,F)=V(L,F,G^N)\) is finite. The length is \(Nm_0\)
at each of the \(4k\) points on \(C\) by the general transverse
slice, and \(Nk\Delta_0\) in total off \(C\). On the complete
intersection curve \(V(L,U)\), the nonzerodivisor \(F\) raised
to power \(\lambda-1\) multiplies every length by \(\lambda-1\).
This proves the moving-curve interpretation.

Given any solution, [one preliminary replacement](../arguments/carriers/general_surfaces_and_deep_jets.md#retaining-a-mate)
gives the required integral \(X\) smooth off \(C\) and its mate.
Then \(m=kd/4\), the number of affected points is \(4k\),
and the threshold \(4(a-k)\Delta/(ka)\) is \(4k(1-1/\lambda)\).
Substitution gives the claimed equality.

## Limitations

These equations separate the effect of adjoining an ambient factor
from that of eliminating the old residual. They carry an initial
solution through two changes of surface. Using them to produce
a solution from a positive \(\Delta_0\) is ruled out by (2).
Bounds that would exclude even the fixed positive residual in
the conditional construction would have to explain why such an
initial pair cannot exist. The large orders use actual moving
intersections, even though \(L\) stays fixed.

## Review

Independent reconstruction checked the two Bertini steps, the good
open on every sheet, the restriction of \(G\) before division,
the exact chain exponent, the harmonic inequality and the two
lengths on the moving curve. Reducedness of the old section does
not assert smoothness at its attachments.
