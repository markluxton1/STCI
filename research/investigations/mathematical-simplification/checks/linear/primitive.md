# No primitive triple when the first line has degree minus six

Let \(Z\) be a proper sextic intersection with sole reduced support
\(C=[s^4:s^3t:st^3:t^4]\), over an algebraically closed field of characteristic
zero. Assume \(L=E_1=\mathcal O_{\mathbf P^1}(-6)\) and \(D_2=0\).
There is no such \(Z\). In particular a general normal pencil carrier
cannot have only rational double points, by the established
[sextic ADE reduction](../../../../arguments/carriers/sextic_ade_reduction.md).
We do not assume that any particular pencil member has generic order two.

The obstruction is already visible on the neighborhood
defined by cubing the ideal of the embedded triple. The last three weights
have 32 possible Laurent coefficients modulo the elementary chart changes.
Forty-one further chart changes constrain the canonical
trace. In the two conjugate cases we use the rank-one condition on its top
coefficients as well. This uses the actual Gorenstein duality and sole support
of the given pair.

## Input charts

The [all-pair sextic reduction](../../../../arguments/carriers/sextic_pair_reduction.md)
gives generic algebra \(k(C)[e]/(e^9)\) and the saturated ideals \(P_i\).
The triple \(Y=V_Z(P_3)\) is primitive by \(D_2=0\).
Use the [classification of primitive orbits](../../../../arguments/carriers/sextic_ade_reduction.md#three-remaining-primitive-triple-orbits)
and the chart coefficients in [the primitive triple proof](../../../../arguments/normal-geometry/mf6_and_nonnormal_structures.md).
These conclusions use no ADE assumption. The direction of the containing
quadric would give \(3C\) on that quadric, forcing every containing sextic
to be a quadric multiple. This leaves precisely the cases below.

On \(z=1\) in coordinates \([z:x:y:w]\), use
\[
 t=x,\quad v=y-t^3,\quad u=w-t^4-3tv/2.
\]
On \(w=1\) use
\[
 T=y/w,\qquad U=(t/w-T^3)/2,\qquad V=2/w+T^4-3tT/w
\]
on the overlap. The local ideal of \(Y\) is \((n,e^3)\) in the first
chart, \((N,E^3)\) in the second.

* For the principal orbit take
\[
 m=n-96(1+2t)e^2,\quad u=(1+t)e+m/6,\quad v=(-2-8t)e-4m/3,
\]
\[
 E=-U/3-V/6,\qquad N=(-8-2T)U-(1+T)V+(3T+6)E^2.
\]
* For the conjugate orbits \(12r^2+4r+3=0\), take
\[
 u=n+rt e,\qquad v=e,\qquad E=U/r,\qquad N=T U-rV.
\]

These are regular chart coordinates. Give \(e,n\) weights one and three.
Their generic orders on \(Z\) are at least these weights. Every monomial
of weight at least nine vanishes there by purity. In the overlap expansions
the first terms have the form
\[
 T=t^{-1}+O_{\rm wt}(1),\quad w=t^4+O_{\rm wt}(1),\quad
 E=t^{-6}e+O_{\rm wt}(2),\quad
 N=t^{-8}n+c(t)e^3+O_{\rm wt}(4).
\]
In particular all substitutions through weight eight need only Laurent
polynomials in \(t\). The vanishing of the quadratic term of \(N\) is
the identified triple transition.

## A necessary functional

The canonical bundle is \(\omega_Z=\mathcal O_Z(8)\).
For each Laurent combination of the nine monomials
\[
 b_{a,j}=e^{a-3j}n^j,\qquad 6\le a\le8,\quad j=2,1,0,
\]
multiply by \(z^8\) and take its cohomology class on the two-chart overlap
in \(H^1(\omega_Z)\). Compose with the trace, normalized so that on the
socle \(P_8(8)=\omega_C\) it gives the usual coefficient of \(t^{-1}dt\).
This normalization is possible by duality, since restriction of functions
from \(Z\) to \(C\) is onto constants. Denote the resulting linear functional
by \(\lambda\).

It kills all monomials with nonnegative powers of \(t\), and all opposite
sections
\[
 Q_{k,a,j}=w^8 T^k E^{a-3j} N^j\pmod {\operatorname{wt}\ge9},
 \qquad k\ge0 .
\]
Both assertions follow from regularity in the stated chart. On the first
affine line define polynomials \(p_j\) by
\(z^8 b_{8,j}=p_j(t)\,dt\) in the socle. Then
\[
 [t^i]p_j=\lambda(t^{-1-i}b_{8,j})\quad(i\ge0),\qquad
 p_0\ne0,\qquad p_0p_2=p_1^2 .
\]
Indeed generically \(e\) is a parameter and \(n=\gamma e^3+O(e^4)\)
for one rational function \(\gamma\), so \(p_j=\gamma^j p_0\).
The rank-one equality concerns the scalar **coefficients** in the socle,
without multiplying two socle elements in the ring.

## The finite calculation

Order the pairs by increasing \(a\), then decreasing \(j\).
The leading monomial of \(Q_{k,a,j}\) is
\(t^{d-k} b_{a,j}\) with \(d=32-6a+10j\), coefficient one.
All other terms lie in strictly later pairs in this order. Thus every
negative exponent \(i\le d\) in this pair can be removed by subtracting
a scalar multiple of \(Q_{d-i,a,j}\). Discard nonnegative exponents
throughout. The only remaining monomials have \(d<i<0\), numbering
\(3+9+5+15=32\). Keep their functional values as unknowns.

For each \(d\ge0\), take the additional sections \(Q_{k,a,j}\)
for \(0\le k\le d\) and perform this same reduction. This gives
\(17+7+11+1+5=41\) linear equations on the 32 values. Also reduce the
fifteen probes \(t^{-1-i}b_{8,j}\) for \(0\le i\le4\).
No claim that those equations exhaust all relations is needed.

The [standard-library checker](primitive_gaps.py) implements these
instructions by substituting \(n=Xe^3\) with indeterminate \(X\), retaining
\(e^0,\ldots,e^8\). Run `python3 primitive_gaps.py`. The computation is
over \(\mathbf F_{1009}\), with \(r=486\) in the algebraic case.
In the principal orbit it gives 32 pivots, product \(455\), proving that
the characteristic-zero functional is zero, contrary to \(p_0\ne0\).
In the algebraic case 31 independent rows have pivot product \(50\).
The free coordinate set to one gives
\[
 p_0=0,\qquad p_1=929t^2,\qquad p_2=0\pmod {t^5}
\]
in the residue field. The fourth coefficient of the determinant
\(p_0p_2-p_1^2\) is \(663\ne0\).

For the characteristic-zero inference, retain **only** the 31 selected
rows in the algebraic case. Their pivot minor is a unit at the chosen
prime. Hence their one-dimensional kernel has a generator normalized at
the same free coordinate and regular there. The determinant coefficient
of this generator specializes to \(663\) and therefore is nonzero over
\(\mathbb Q(r)\). Every nonzero multiple fails the rank-one identity,
even after field extension. Conjugation covers the other root. This
argument does not require an upper bound on the characteristic-zero rank
of the full matrix. All denominators of the transition and gap reductions
are units at this prime.

Thus no primitive triple can be the third stage in the stated
\(\ell=6\) singleton sextic problem. The computation uses no unproved
extension of generic data to homogeneous equations.
