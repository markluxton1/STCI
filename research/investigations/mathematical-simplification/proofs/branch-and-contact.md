# The sign pencil on its determinant surface

Provisional arguments. Work over an algebraically closed field of
characteristic zero, with an actual proper homogeneous CI \(J=(F_a,G_b)\),
\(a\le b\), whose reduced support is the fixed quartic \(C\) alone. Write
\(m=ab/4\), \(S=k[z,x,y,w]\), \(L=V(z,w)\), and let the prime on a
polynomial denote substitution of \(-z,-w\) for \(z,w\). On ideals this
agrees with negating \(x,y\). Put \(P_\pm=(P\pm P')/2\). Along \(L\)
write
\[
 F=f+zp+wq+\cdots,\qquad G=g+zr+ws+\cdots.
\]
The binary forms \(f,g\) are coprime and the ordered binary residue of
\(ps-qr\) for \((f,g)\) is \(2m\), hence nonzero.

## Integral closure and a plane estimate

No nonconstant sign eigenform divides either equation. Its intersection
with the product of the other equation and its conjugate would be a proper
sign-invariant CI with sole reduced support \(C\), prohibited by R-0084. In particular \(\gcd(F,F')=\gcd(G,G')=1\), and
\(\gcd(F_+,F_-)=\gcd(G_+,G_-)=1\). The gcd of a row and its conjugate
is a sign eigenform up to scalar.

At the generic point write \(R=\mathcal O_{\mathbf P^3,\eta_C}\) and
\(K=J+J'\) locally. On some normalized branch of \(G=0\) in this
two-dimensional regular local ring,
\[
                         v(F')<v(F).
\]
Otherwise \(v(F_+)\ge v(F)\) on every branch. Summing with component
multiplicities and residue degrees gives \(i_C(F_+,G)\ge m\).
The new pair is proper globally by its unchanged restrictions to \(L\).
Bézout then exhausts the degree on \(C\), contradicting R-0084.
In particular \(F'\notin\overline J\), since any valuation with
\(v(G)=\infty\) sends an element integral over \(J\) to order at least
\(v(F)\), directly by the integral equation. Interchanging the rows
and changing homogeneous generators are both allowed. For an entire
translated cycle of nonzero moment the same branch failure holds at
some component for each chosen generator. Indeed if every component's
length weakly increases, degree forces the original cycle unchanged.

There is a quantitative singleton version. Put
\(H=\gcd(F_-,G_-)\), \(h=\deg H\). The nonzero jet determinant implies
\(H|_L\ne0\), since otherwise the two rows of jets are proportional over
the function field of \(L\). Then
\[
 4e(K)\le\min\{a(a-1),(a-1)(b-1)+h\}.                        \tag{1}
\]
In a general plane through \(L\), with \(l=0\) cutting \(L\), write the
restricted odd parts as \(lHB,lHD\), respectively. Each of the four
points of \(C\) on this plane is off \(L\), and the transverse lengths
and multiplicities are the generic ones. One can take the generic plane
\(w=\lambda z\) over \(k(\lambda)\) and split the four separable sheets.
Localizing away from \(z=0\) and then at the generic curve gives the same
local ring before splitting. Coprime surfaces restrict to coprime plane
curves after stripping the common \(L\) where applicable. Indeed any common
curve is a component of the fixed surface intersection contained in a
general plane of the pencil, necessarily \(L\). In the odd pair the
restricted residual forms \(B,D\) do not both vanish on \(L\), by the
nonzero jet determinant.

Intersect \(F_+\) and \(HB\) for the first bound. Both belong to
\(K\) locally at the four points, so each local intersection number is at
least \(e(K)\) by multiplicity monotonicity for a parameter ideal.
The second bound only adds information when \(a=b\).
In that case first replace \(G\) by \(G+cF\) for a general constant
\(c\), preserving \(H\). This ensures the residual odd part of the second
row avoids every factor of \(H\), since the two initial residual odd parts
are coprime. Thus on the general plane \(D\) is coprime to \(HB\).
Intersect \(HD\) with \(F_++tHB\) for a general scalar \(t\), again
using two elements of \(K\). On \(H\) the cost is at most \(ha\).
On \(D\) a general combination has the smaller branch order at each
of the four points, so the cost there is at most the intersection number
of \(D\) with \(HB\), bounded by \((b-h-1)(a-1)\). This proves (1)
including repeated factors. The multiplicity \(e(K)\) may exceed the
common quotient length.

## A surface with a nonconstant unit

Put
\[
 \Delta=FG'-F'G=2(F_-G_+-F_+G_-).
\]
The degree is \(a+b\). Its first coefficients along \(L\) are
\(2(gp-fr),2(gq-fs)\), which cannot both vanish identically by the
nonzero jet determinant. Hence there is one irreducible component \(X\)
of \(\Delta=0\) containing \(L\), of multiplicity one. It is sign invariant.
On the entire surface off \(C\) the ratios
\[
                        \rho=F'/F=G'/G
\]
define an invertible regular function using the two charts. It is one on
\(L\). It is nonconstant on \(X\), since constancy would imply that the
equation of \(X\) divides both odd parts, contradicting \(H|_L\ne0\).
On the normalization of \(X\), its nonzero principal divisor is therefore
supported above \(C\), with both zeros and poles. Indeed a rational
function with no poles on a normal projective integral variety is constant.
The sign involution exchanges the two divisors. In particular \(X\)
has at least two distinct divisorial branches above \(C\).

A precise measurement uses all components with their multiplicities.
For each component \(X_j\) of \(\Delta\) containing \(C\), consider
the valuations \(v\) above \(C\) on its normalization with weights
\(w_v=\operatorname{mult}_{X_j}(\Delta)[\kappa(v):k(C)]\).
For \(t\ne1\) the equations
\[
                       F'-tF,\qquad G'-tG
\]
meet properly, since their restrictions to \(L\) are the original pair
times \(1-t\). Let \(n_t\) be the local length at \(C\).
For general \(t\) this is \(n_*\). Then
\[
 \boxed{\displaystyle
 m-n_*=\tfrac12\sum_v w_v\,|v(\rho)|
       =\sum_{v(\rho)>0}w_v v(\rho)>0 .}                    \tag{2}
\]
Moreover for each finite \(t\ne1\),
\[
 n_t-n_*=\sum_v w_v
       \bigl(v(F'-tF)-\min(v(F),v(F'))\bigr).                \tag{3}
\]
All orders of homogeneous forms here use a common local frame of
\(\mathcal O(1)\) near the generic point. For the proof let
\(u=i_C(F,F')\). By the determinant identity the local
intersection multiplicity of \(F'-tF\) with \(\Delta\) is \(u+n_t\),
and that of \(F\) with \(\Delta\) is \(u+m\). None of these rows shares
a component with \(\Delta\), by coprimality and the properness just
proved. Sum branch orders with their weights. Generic combinations realize
the minimum, giving (3). Subtract the formula for the generic combination
from that for \(F\) to obtain the sum of the negative parts of \(v(\rho)\).
Sign symmetry interchanges the two parts. The distinguished component
through \(L\) gives strictness.

Thus \(4(m-n_*)\) is the exact degree of the generic residual outside
\(C\). Formula (3) accounts for special gains by cancellation at the
branches. For \(t\ne0,1\) these gains cannot restore the entire cycle,
because, on dividing both rows by \(1-t\), their first jets scale by
\(-(1+t)/(1-t)\). The binary residue of a singleton would require
\((1+t)^2=(1-t)^2\), impossible in this range.
The special member \(t=1\) is omitted throughout.

## A visible curve on the surface

The auxiliary curve \(T=V(F,F')\) meets \(L\) in the zero scheme of \(f\).
The components of \(T\) meeting \(L\) differ from \(C\).
They lie on the determinant surface, possibly outside its distinguished component.
In the generic algebra of at least one such component, \(G'/G\ne1\).
In fact if equality held on them all, purity would give
\(G'-G\in(F_+,F_-)\) near \(T\cap L\). Modulo \((z,w)\) the coefficient
of \(F_+\) has to vanish there as \(f\ne0\) in the local domain of the
line. Thus modulo \(f\) the first row \((r,s)\) is a multiple of
\((p,q)\) locally on the full zero scheme of \(f\). Consequently \(f\)
divides \(ps-qr\), impossible by the residue.

If these components are generically reduced, one carries a nonconstant
ratio on its normalization, since the ratio is one at its intersection
with \(L\). This reducedness is available after interchanging the two
roles and making an allowed change of the larger row. In detail, if
\(a<b\), replace \(G\) by \(G+PF\) for a general form of degree \(b-a\).
The new binary restriction \(g+P|_Lf\) has simple zeros, by the
basepoint-free system spanned by \(g\) and all multiples of \(f\) of
the required degree. None is a zero of \(f\). For a fixed general
restriction, the first jets of \(P\) at each of these finitely many
points vary freely, so at none of them do both first coefficients of
the new larger row vanish. If \(a=b\), use \(G+tF\). The binary pencil
is basepoint free, hence a general member has simple zeros. The
condition of both first coefficients vanishing at a zero would require
both \(fr-gp\) and \(fs-gq\) to vanish there, a fixed finite set avoided
by the general member. In either case the intersection of the new
larger row with its sign conjugate is smooth at all its points on \(L\),
by the two independent differentials of its even and odd parts.
All components meeting \(L\) are therefore generically reduced.

On the normalization of any reduced component of \(T\) other than
\(C\), at each branch above \(C\), let
\[
 d_v=m\,v(\mathcal I_C)-v(G)
\]
with the original order of the two rows. This is nonnegative by
\(\mathcal I_C^m\subseteq J\), which follows by generic length and
purity. It vanishes over smooth points of \(F\) on \(C\), since \(G\)
cuts \(mC\) on the smooth surface there. Then
\(v(\rho)=d_v-d_{\tau v}\), where the sign may exchange components.
A nonconstant ratio forces an asymmetric pair of defects and a branch
over a singularity of \(F\). After making the general change above,
interchange the rows in this conclusion. These are conditions on
actual residual curves. Existence of such a curve alone does not
realize a pair.

## Inputs

* [spectral jacobian first jet bridge](../../../arguments/torus/spectral_jacobian_first_jet_bridge.md) §4,
  or [critical degree quadric gluing](../../../arguments/torus/critical_degree_quadric_gluing.md).
* R-0084, [chow acm parity vanishing](../../../results/chow_acm_parity_vanishing.md).
* Compare the crossed parity pencil, which varies the two signs inversely,
  in [sign source controls](../../../arguments/torus/sign_source_controls.md). Here the two signs
  vary together. The generic residual is measured on a fixed surface.
* For local multiplicity compare [valuations and residual contact](../../../arguments/residuals/valuations_and_residual_contact.md)
  and [orbit positive summand bound](../../../arguments/torus/orbit_positive_summand_bound.md).
  For a separate connection to [overlap theorem](motion.tex), equality of the two local
  integral closures suffices for a common product witness by [Lipman, Prop. 3.3](https://www.math.purdue.edu/~jlipman/papers/adjoint.pdf#page=12).
  For a complete primary ideal \(I\) on a regular local surface the colons
  \(J:I\) are identical for all two-generated reductions \(J\), so one
  takes \(I\) and this common colon. Equality of multiplicities for an
  inclusion of primary ideals in this ring is equivalent to equality of
  integral closures by [Rees's theorem, Huneke–Swanson 11.3.1](https://www.math.purdue.edu/~iswanso/book/SwansonHuneke.pdf#page=249).
