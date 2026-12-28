---
id: STCI-R-0213
type: result
title: A positive residual survives high-power surface replacement quantitatively
scope: "#scope"
statement: "#statement"
proofs:
  - name: relative formal equivalence at the attachments and the fixed total test
    at: "#proof"
    using: [STCI-R-0200, STCI-R-0211, STCI-R-0212]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---

# A positive residual survives high-power surface replacement quantitatively

One can raise the order of a cut indefinitely by putting a high power of
it into the first equation. Could the resulting surfaces get arbitrarily
close to carrying a mate? For a fixed starting pair, with the total
branch weight kept fixed, a positive residual gives a gap bounded away
from zero. This persists even when both original equations are singular
along the entire quartic.

## Scope

Over an algebraically closed field of characteristic zero let
\(X_0=V(F)\) be integral of degree \(k\), normal off the fixed smooth
quartic \(C=[s^4:s^3t:st^3:t^4]\). Let \(G\) of degree \(d\) cut
\(X_0\) properly with multiplicity \(m\ge1\) along \(C\), and put
\(\Delta=kd-4m\). For any cut write \(A_X(G)\) for the length
of the intersection of the **linked residual** with \(C\). Put
\[
 \lambda=\lim_{r\to\infty} A_{X_0}(G^r)/r,\qquad
 X_N=V(DF+G^N),\quad a=Nd,\quad \deg D=a-k ,
\]
where \(N\) is sufficiently large and \(D\) is general.
By [R-0211](residual_attachment_and_socle.md#statement) the limit
exists and is at least \(4\Delta/k\).

Use the [fixed total version of R-0212](optimizing_the_socle.md#varying-the-total-weight)
on \(X_N\), with branch degrees \(f_i\), curve ideal orders \(e_i\)
and corrected intersection matrix \(L_N\). Write
\[
 \Psi_m(X_N)=
 \min_{x_i\ge e_i,\ \sum f_i x_i=m}
                       \max_i (L_N x)_i/f_i .
\]

## Statement

The new surface is integral and normal off \(C\). For **all** \(r\ge1\)
the residuals of \(F^r\) on \(X_N\) and \(G^{Nr}\) on \(X_0\) give
the same intersection **scheme on \(C\)**. Moreover
\[
 \boxed{\qquad \lambda/m-4\Delta/a\ \le\ \Psi_m(X_N)\
                            \le\ \lambda-4\Delta/a .\qquad}       \tag{1}
\]
Thus if \(\Delta>0\), once \(a\ge2mk\) and \(N\) is sufficiently
large, the left side is at least \(2\Delta/(mk)>0\). In particular
there is a pencil giving a positive lower bound uniformly in \(N\)
in the supremum of R-0212, allowing the pencil and its degrees to
vary. If \(\Delta=0\), \(F\) is a mate and \(\Psi_m=0\).

## Proof

### What changes at the points of attachment

Off \(V(F)\), the system spanned by \(G^N\) and all such \(DF\)
maps birationally onto its image by projection to the Veronese
coordinates of \(D\). Its base set consists of \(C\) and the old
residual curves. Bertini gives an integral general member smooth
off the base set. At the generic point of each residual component
\(F\) is smooth, since \(X_0\) is normal off \(C\). There \(D\)
is a unit and the differential of \(DF+G^N\) is \(D\,dF\).
Hence \(X_N\) is regular in codimension one off \(C\) and is
\(S_2\). There can still be isolated singularities away from \(C\).

All the intersections in the statement have reduced support
\(V(F,G)_{\rm red}\). Thus we need compare only at the finite
intersection of \(C\) with the old residual support. Choose \(D\)
nonvanishing there. In the ambient completed local ring at one of
these points set \(f=F+G^N/D\), using affine frames. Near that point
the singular locus of \(F\) lies in \(C\), since the singular points
off \(C\) form a finite set. Thus for some \(c\ge1\),
\[
                       G^c\in(F,\partial_1F,\partial_2F,\partial_3F).
\]
Take \(N>2c+1\) simultaneously at all points in question.

Here is a coordinate change preserving the entire ideal \((G)\).
If the current \(f=F+E\) with \(E\in(G^j)\), \(j\ge N\), then
\(G^c\in(f,\partial_1 f,\partial_2 f,\partial_3 f)\) too.
Substitution in the previous relation changes it by a multiple
of \(G^{j-1}\), absorbed by a unit. Hence
\[
                    E=u f+\sum v_i\partial_i f,\qquad
                      u,v_i\in(G^{j-c}).
\]
Translate each local coordinate by \(-v_i\) and multiply the
resulting equation by \(1-u\). Taylor expansion puts the new error
in \((G^{2(j-c)})\). The substitution is an automorphism, identical
modulo \(G^2\). In particular it preserves \(G\) up to a unit and
fixes \(C\) pointwise. Iteration converges in the maximal-ideal
topology since \(2(j-c)>j\). The limiting automorphism and unit
identify \(f\) with \(F\).

On \(V(f)\) the old equation \(F\) equals \(-G^N/D\).
Consequently the same change identifies \((f,F^r)\) with
\((F,G^{Nr})\) for every \(r\). The residual ideal is obtained by
saturating the complete intersection ideal by \(\mathcal I_C\),
since the pair is pure. This commutes with
[flat completion](https://stacks.math.columbia.edu/tag/00MC) by
writing the stabilized colon as a kernel with finitely many
multipliers. Restriction to \(C\) now proves the asserted equality
including scheme lengths. No commutation of normalization with
the change of surface was needed.

### Effect on the measured minimum

On \(X_N\) put \(z_i=v_i(G)\). Then \(z_i\ge e_i\),
\(v_i(F)=Nz_i\), and \(\sum f_i z_i=m\), since \(D\) is a unit at
\(\eta_C\) and \((DF+G^N,G)=(F,G)\) there. Thus \(z\) is admissible
and \(a\ge4\sum f_i e_i\) for large \(N\). The cut by \(F\) on
\(X_N\) has residual degree \(N\Delta\). With \(\mathcal R_F\)
its remaining divisor on the normalization, put
\[
 w_i=\mathcal R_F^\#\cdot\gamma_i/N
      =(L_Nz)_i+4 f_i\Delta/a\ \ge0
\]
on the smooth strict branches, using the
[residual formula](../arguments/carriers/branch_residual_comparison.md#one-residual-is-enough).
Apply [the pointwise contact formula](residual_attachment_and_socle.md#statement)
to the powers of \(F\) on this fixed \(X_N\), and divide by \(N\).
The preceding scheme comparison gives
\[
 \max_i w_i/f_i\ \le\
       \lim_{r\to\infty} A_{X_N}(F^r)/(Nr)=\lambda
                                  \ \le\ \sum_i w_i .
\]
The pointwise maximum dominates the ramification-weighted average
on each branch and is bounded by the sum of all unnormalized orders.
Taking \(x=z\) gives the upper bound in (1). For every admissible
\(x\), using \(x_i\ge1\), we have
\[
 \max_i(L_Nx)_i/f_i\ \ge\ x^{\mathsf T}L_N z/m
        =\sum_i x_i w_i/m-4\Delta/a\ \ge\ \lambda/m-4\Delta/a.
\]

## Limitations

The [class-group argument](../arguments/carriers/general_surfaces_and_deep_jets.md#retaining-a-mate)
already explains why a positive residual prevents **any** mate on a
general \(X_N\) of this form. Include the boundary primes over every
component of \(V(F,G)\) in that proof. Deleting them still leaves
the complement of \(F\), so the only relation is generated by \(F\),
which uses the residual primes too. This is the arbitrary-support
scope of the [original appendix](../investigations/mathematical-simplification/proofs/surface.tex).
It gives no uniform positive size for the difference in R-0212.

The estimates here compare **a fixed pair** with all its large replacements,
allowing other cuts and pencils on those surfaces. The lower bound
uses the original residual. It cannot prove that the original pair
must have one. Nor does it exclude all weights outside the specified
total, or control how a different high coefficient changes the answer.
For a [general multiplier and an arbitrary sufficiently deep term](high_order_surface_intersections.md)
the full matrix is now available. [Special zeros](special_multipliers_and_residual_contact.md)
can change it. [Two successive changes](two_successive_surface_replacements.md)
explain why the magnitude of that change alone is insufficient.

## Review

Independent reconstruction checked Bertini and normality off the
quartic, the local Jacobian containment, convergence of the changes
fixing the marked curve, completion of linked ideals, and both bounds
including their weight and degree normalizations. No uniform threshold
as the original pair varies follows from the argument.
