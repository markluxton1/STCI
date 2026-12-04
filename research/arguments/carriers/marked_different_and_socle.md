# The marked different and the local socle defect

**Candidate synthesis for review.** The local correction here is the
classical different, not a new singularity invariant. This account
connects it to the repository's actual power--socle identity, and
gives a uniform calculation on birational modifications. It does
not establish the three degree-nine local inequalities in all cases.

## Existing inputs and scope

Let \((S,P)\) be a normal characteristic-zero hypersurface surface
germ, \(C\) a smooth marked curve through \(P\), and \(h\) an actual
local equation of the Cartier divisor \(mC\), \(m>1\).
Write \(s\) for the order of the saturated first normal symbol of
the surface along \(C\), and \(D_{m-1}\) for the coefficient of
the top socle defect of the actual thickening \(S/(h)\).
The [power--socle identity](normal_index_socle_and_torsion.md#2026-10-14-generalization-normal-index-socle-theorem)
gives
\[
 \operatorname{ord}_P((z^m/h)|_C)=s+D_{m-1}
\]
for a generator \(z\) of the torsion-free first normal quotient.
The [numerical pullback formula](numerical_surface_pullback.md#the-pullback-defect)
relates the same normal line to the principalization of the curve
ideal. The [ADE adjunction comparison](normal_carrier_divisor_geometry.md#25-the-ade-exceptional-correction-is-the-normal-layer-defect-budget)
was previously a summed crepant identity.

The exact local adjunction input is Kollár, *Singularities of the
Minimal Model Program*, [chapter draft, Claim 87.5, p. 43](https://web.math.princeton.edu/~kollar/book/chap2.pdf#page=43).
For a normal surface and a reduced boundary curve with
\(K_S+C\) Q-Cartier it defines the different by restriction of
the exceptional correction of the log pullback. This definition
does not require log canonicity.

## Pointwise identity by the residue definition of the different

Let \(\pi:Y\to S\) be a log resolution of the marked pair. The
strict transform \(\widetilde C\) is isomorphic to \(C\), by the
valuative criterion on the smooth curve. Write
\[
 \pi^*C=\widetilde C+R,\qquad K_Y=\pi^*K_S+K_{\rm rel}.
\]
Then the coefficient of the different at the mark is
\[
 \delta=(R-K_{\rm rel})\cdot\widetilde C
\]
using the terms over \(P\). Indeed the log pullback is
\(K_Y+\widetilde C+R-K_{\rm rel}\); restrict to \(\widetilde C\).
This is independent of the chosen log resolution.

Choose local ambient coordinates \(t,u,z\) with \(C=(u,z)\),
where \(t\) is its parameter and \(z\) generates the free first
normal quotient. Choose the complementary \(u\) so that
\(\operatorname{ord}_C(F_u)=s\) at \(P\), for the hypersurface
equation \(F\). Such a choice is possible by the saturated relation
over the DVR on \(C\). A generator of the dualizing sheaf is the
hypersurface residue \(\omega=dt\wedge dz/F_u\) on the dense
chart where this expression is defined. The meromorphic
\(m\)-canonical form \(\omega^{\otimes m}/h\) generates
\(\omega_S^{\otimes m}(mC)\). At the generic point of \(C\),
its \(m\)-fold logarithmic residue is
\[
 (dt)^{\otimes m}\left.\frac{z^m}{h F_u^m}\right|_C .
\]
The order of its coefficient at \(P\) is
\(s+D_{m-1}-ms\) by the power--socle theorem.
The adjunction residue identifies this line with
\(\omega_C^{\otimes m}(m\,{\rm Diff}_C)\).
A generator of that twisted line has pole order \(m\delta\).
Consequently
\[
 \boxed{D_{m-1}=(m-1)s-m\delta.} \tag{D1}
\]
This gives the local, noncrepant version of ADE1. It is an identity
for the actual thickening, not a numerical condition sufficient to
make \(mC\) Cartier. In particular the different denominator
divides \(m\) in this setting.

In the sextic singleton application \(m=9\), \(D_8=2T\), so
\[
 2T=8s-9\delta.
\]
The three targeted inequalities in the
[degree-nine review](sextic_degree_nine_gcd.md) become
\[
 \delta\ge 2s/3,\qquad
 \mu_-\ge8s-9\delta,\qquad
 \mu_-\ge36\delta-24s.
\]
Thus the unresolved issue is a quantitative bound comparing
the different of the marked pair, its first-symbol order and
the negative Milnor index, not the calculation of socle ratios
in arbitrary local coordinates. Kollár's Claim 87.5 distinguishes
the log canonical and non-log-canonical regions but does not
supply these quantitative inequalities.

## A transformation formula on a marked modification

Suppose a partial normal modification has a smooth strict marked
curve \(C'\) mapping isomorphically to \(C\). Write
\(\pi^*(mC)=mC'+B\), with the full exceptional Weil divisor \(B\).
Assume the divisors used in the following numerical intersections
are Q-Cartier (as at Du Val residual points), and the relative
canonical divisor \(K_{\rm rel}\) is Q-Cartier. On a common resolution,
the log pullback identity gives
\[
 \delta_{\rm old}=\delta_{\rm new}
      +(B/m-K_{\rm rel})\cdot C'. \tag{D2}
\]
The new different can be computed numerically on that resolution
even if \(mC'\) is not Cartier. The actual mixed Cartier condition
on \(mC'+B\) must still be checked; D2 does not impose separate
Cartierness of either summand.

For a chart \(x=t^a X,y=t^b Y\), \(F=t^dF'\), with \(t\)
a parameter of both marks, the residue Jacobian gives
\(K_{\rm rel}=(a+b-d)\operatorname{div}(t)\) near the mark
when these are the entire local exceptional terms.
The old first-symbol order is
\[
 s=\min(d-a+\operatorname{ord}F'_X,\ d-b+\operatorname{ord}F'_Y),
\]
with derivatives evaluated along \(C'\). If the actual
mate pulls back as \(h=t^\beta h'\), with \(h'\) cutting \(mC'\),
then D1 and D2 imply
\[
 D_{m-1}-D'_{m-1}=(m-1)(s-s')-\beta+m(a+b-d). \tag{D3}
\]
This avoids lifting a chosen saturated first-quotient generator.
The first-symbol order still has to be computed from the actual
derivatives.

For the integral ordinary cubic blowup, \(a=b=1,d=3,\beta=3\)
and \(s-s'=2\). Formula D3 gives \(T-T'=2\).
For the weighted Weierstrass chart \(a=3,b=2,d=6,\beta=9\),
it gives \(T-T'=3\) provided \(s-s'=3\); the required derivative
orders are still part of the local check.

At a node \(UV=t^n\) on a reduced cubic cone, the strict
mark has orders \(p,q\), \(p+q=n\). Its residual numerical
correction (the local different, since the point is crepant)
is \(pq/n\), by the marked \(A_{n-1}\) classification.
With the actual mixed exceptional coefficients \(a,b\) on the
two axes, their numerical intersections with the mark are
\(p/n,q/n\), respectively. Since the cubic blowup has
relative canonical divisor \(-D\) and \(D\cdot C'=1\), D2 gives
\[
 \delta_{\rm old}=pq/n+(ap+bq)/(9n)+1 .
\]
Take \(p\le q\) and \(s=2+p\).
D1 gives
\[
 2T=7-p-b-p(a-b-9p)/n,
\]
the same expression as the mixed crossing calculation, with no
lift of the saturated quotient generator required. The local
class congruence \(n\mid a-b-9p\) remains essential.

## A useful small-symbol bound without classifying tangent cones

At a non-Du-Val normal Gorenstein surface singularity take the
minimal resolution. Its relative canonical divisor is the
negative of a nonzero integral effective exceptional cycle
\(Z_K\). In fact \(K_Y\cdot E_i\ge0\) for every exceptional
component of the minimal resolution by adjunction, since there
are no exceptional smooth rational (-1)-curves; negative
definiteness and the nonnegative inverse of the negative
intersection matrix imply all coefficients of \(Z_K\) are
strictly positive. If \(Z_K=0\) the germ is canonical, hence
Du Val. Thus \(Z_K\cdot\widetilde C\ge1\).

Let \(Z\) be the exceptional part of a general hyperplane
section on the minimal resolution. Its restriction has
\(Z\cdot\widetilde C=1\): the general ambient hyperplane cuts the
smooth marked curve to order one, and every exceptional
coefficient is a positive integer. The strict hyperplane
transform makes a nonnegative contribution, so must miss
the marked point. Two general hyperplane sections have
the same exceptional cycle \(Z\), and numerical pullback
gives \(\operatorname{mult} S\ge -Z^2\), the difference being
the nonnegative intersection of their strict transforms
over the singular point. (No principalization of the
maximal ideal is needed.) By the Cauchy--Schwarz inequality
for the negative definite exceptional intersection form,
\[
 (R\cdot\widetilde C)(-Z^2)\ge (R\cdot Z)^2
      =(Z\cdot\widetilde C)^2=1.
\]
Here \(R\cdot\widetilde C=-R^2\) by numerical orthogonality.
Thus
\[
 \delta\ge 1+1/\operatorname{mult} S. \tag{D4}
\]
The intersection formula for the different on the minimal
resolution agrees with that on a log resolution, by pulling
back through further point blowups. This argument only needs
the marked strict curve to be smooth, which follows from
the extension of its section over the DVR.

For the degree-nine row, multiplicity at most three is already
established. Thus \(\delta\ge4/3\); a non-Du-Val point cannot
have \(s=1\) (D1 would give negative defect). If \(s=2\),
D1 gives \(T\le2\) and the six-direction minimum gives
\(\mu_-\ge2T\). This proves the first two of the three required
inequalities in the small-symbol sector without classifying
its tangent cone. The last inequality, and the cases \(s\ge3\),
are not consequences of this estimate alone.

## Review boundary

The different identity and mixed transformation provide a
short route to several existing calculations. D4 is a
candidate bound to check independently against the standard
minimal-resolution and hyperplane intersection inputs.
These arguments do not yet prove the full local target
or close the degree-nine gcd exclusion. Preserve the detailed
local arguments while testing whether further general estimates
on the different or the marked ideal cycle are available.
