# A change of surface can act at old exceptional fibers

The [comparison with a special multiplier](../../results/special_multipliers_and_residual_contact.md)
accounts for changes over the zeros of its restriction to the
quartic. It requires the added term to be deep enough **relative
to the old surface**. Large absolute order can still leave room
for a different change at old singular points, even where the
multiplier is a unit.

## A conditional comparison with an irreducible residual

Suppose the fixed quartic in characteristic zero is an STCI.
By [replacement](general_surfaces_and_deep_jets.md#retaining-a-mate)
take an integral \(V(A)\) of degree \(\kappa\), smooth off \(C\),
with mate \(B\) of degree \(b\). Choose \(M\) large with
\(M+1>\kappa\) and put \(k=(M+1)b\). For general \(H,P_0\)
of degrees \(b,k-\kappa\) set
\[
 F=P_0 A+B^{M+1},\qquad F_0=P_0 A+H B^M,\qquad
 \Theta=F-F_0=B^M(B-H).
\]
Both surfaces are integral and smooth off \(C\).
For \(F_0\) the system varying \(P_0\) gives a Veronese projection
off \(A=0\). Its base off \(C\) is \(A=H=0\), where \(B\ne0\)
and \(P_0\,dA+B^M dH\ne0\) by transversality. For \(F\)
the base lies on \(C\). The same general \(P_0\) works for both.
By [R-0214](../../results/high_order_surface_intersections.md)
the old surface \(V(F_0)\) admits **no mate**, since the cut on
\(V(A)\) by \(H B^M\) has residual degree \(\kappa b>0\).
The neighboring \(V(F)\) has mate \(A\).

Now take \(N\) sufficiently large after these choices,
\(a=N\kappa>k\), and \(P\) general of degree \(a-k\). Then
\[
                 X'=V(PF+A^N)=V(PF_0+J),\qquad J=P\Theta+A^N .
\]
This surface is integral and smooth off \(C\) with mate \(F\).
Moreover \(J\in H^0(\mathcal I_C^M(a))\).
Generically on \(C\) in \(V(F_0)\),
\(\Theta=-A P_0(B-H)/H\) with the factor of \(A\) a unit.
The same is true of \(J\), so the cut of the old surface by
\(X'\) has multiplicity \(M\kappa b/4\) on \(C\), by cutting
with \(A\) instead. Its primary part would require an equation of
degree \(\kappa M/(M+1)\), which is not integral. The
[product test](../../results/factoring_on_the_full_attachment.md)
on the old surface therefore fails.

Here the old residual is integral of multiplicity one. Indeed on
\(V(F_0)\) off \(C\), the conditions \(A=\Theta=0\) are impossible.
If \(A=0\), then \(B\ne0\) and \(H=0\) there. The system
spanned by \(A^N\) and \(\Theta P\) on this surface is therefore
free off \(C\) and projects to a Veronese embedding where
\(\Theta\ne0\). By Bertini the residual away from \(C\) is
irreducible and generically reduced. Taking pure closure gives
the assertion.

## Where the change occurs

Use the common resolution for \(A\), and write
\(z_i=v_i(B|_{V(A)})\), \(c\) for the exceptional order of
\(A\) at a chosen geometric sheet. At a zero of \(P_0|_C\)
the multipliers \(P,H\) are units. The local exponents in
[R-0214, equation (4)](../../results/high_order_surface_intersections.md#resolve-the-old-equation-once)
for \(F_0,F\) are respectively
\[
                          Mz_i-c,\qquad (M+1)z_i-c .
\]
The second is also the exponent of \(X'\) there. Indeed in its
divided equation \(A^N\) adds a multiple of the old strict
equation \(u\) of \(A\) with coefficient divisible by \(w\)
for large \(N\). The change in that coefficient is absorbed into
the parameter \(P_0\) just as in R-0214. Thus the chains grow
at the old zeros, where \(P\) is invertible.

One can see the failed depth estimate directly. Put
\(q_B=\operatorname{ord}_C B\) and take \(N\) large enough that
\(N\operatorname{ord}_C A>M q_B\). The order of \(J\) is
\(s=Mq_B\). In the local model \(w^c(tu+w^r)\) for \(F_0\),
\(r=Mz_i-c\), the ideal of \(C\) pulls back to \((w^{e_i})\).
Each successive point blowup in the \(w\)-chart replaces \(t,u\)
by \(wt_1,wu_1\). At step \(\lfloor r/2\rfloor\) the exceptional
order of \(F_0\) is at least \(Mz_i-1\) and that of the ideal
of \(C\) is still \(e_i\). Since \(s e_i\le Mz_i\), the
threshold fails on this resolution.

The change survives minimal resolution of the normalizations.
On the good open resolve the plane curve of \(A\) using centers
on the strict branches, starting with the marked point. Every
exceptional vertex still of square \(-1\) meets a branch, since
otherwise it would have been blown up again. In the surface
configuration its square decreases by at least one, and the
inserted chains have square \(-2\) throughout. Thus both resolutions
over this point are minimal, and the second has more contracted
curves. One can check [uniqueness of minimal resolution,
Theorem 9.41](https://www.math.uni-hamburg.de/home/riemenschneider/bookchap09.pdf#page=47)
over the complex numbers by descending the finite configurations
to a finitely generated field and embedding it in \(\mathbf C\).
A sufficiently deep addition relative to \(F_0\) with unit
multiplier would keep the exceptional configuration and squares
there, by the unit calculation of R-0214. Contracting exceptional
curves of the first kind would then give equal minimal counts.

One can also see the change on the whole surface. In the notation of
R-0214 the change from \(F_0\) to \(F\) adds
\[
 4(k-\kappa) U^{\mathsf T}
 \left[(\operatorname{diag}(M U z)-Q)^{-1}
       -(\operatorname{diag}((M+1) U z)-Q)^{-1}\right]U
\]
to the corrected intersection matrix. This is positive definite
since all \(z_i>0\). The further change from \(F\) to \(X'\)
is separately governed by R-0214.

This construction uses a hypothetical solution at the start.
Unlike the [successive power comparison](../../results/two_successive_surface_replacements.md)
it makes the old residual irreducible and prevents its removal on
the old surface. It explains why a comparison restricted to **new**
multiplier zeros can miss a change relevant to unrestricted existence.
It supplies no independent way to construct the starting pair.
