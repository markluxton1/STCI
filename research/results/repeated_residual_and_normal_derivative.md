---
id: STCI-R-0216
type: result
title: Repeated residual components have a global normal derivative
scope: "#scope"
statement: "#statement"
proofs:
  - name: conormal restriction on a common resolution and a strict contact bound
    at: "#proof"
    using: [STCI-R-0200, STCI-R-0214, STCI-R-0215]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---

# Repeated residual components have a global normal derivative

At a simple attachment of a residual curve, the first normal
coefficient of a new surface can depend on the local coordinates.
At a component occurring more than once there is an intrinsic
derivative. Its zeros in space account for the possible extra local
contact. This makes a difference even when all coefficients of the
new equation may be chosen specially.

## Scope

Use [R-0215](special_multipliers_and_residual_contact.md#scope) for
\(X_0=V(F)\), \(X'=V(DF+J)\) of degrees \(k,a\) through the fixed
quartic \(C\) in characteristic zero. Thus \(X_0,X'\) are integral,
normal off \(C\), \(J\) is sufficiently deep in the ideal of \(C\)
for the stated threshold, and the \(n=4(a-k)\) zeros of \(D|_C\)
are simple and in the specified good open. No generality is imposed
on the transverse derivatives. Suppose
\[
 [V(F,J)]=m[C]+R,\qquad m>0,\qquad \Delta=\deg R=ka-4m>0 .
\]
Write \(R=R_1+R_2\) as cycles, keeping the components of multiplicity
one in \(R_1\) and **all copies** of every other component in \(R_2\).
Write \(\Delta_i=\deg R_i\). Require \(X_0\) smooth off \(C\) for
the global derivative calculation. The first strict inequality below
needs only normality off \(C\).

## Statement

Let \(l_{p,\alpha}\) be the additional chain length on sheet
\(\alpha\) at a zero \(p\) of the multiplier, \(l_p=\sum_\alpha
l_{p,\alpha}\). If \(m>k^2/4\), a positive null vector of the new
corrected matrix \(L'\) requires
\[
                         \sum_p l_p>(a-k)\Delta .                 \tag{1}
\]

With the smoothness assumption, the repeated part contributes
nonnegative integers \(d_{p,\alpha}\le l_{p,\alpha}\) satisfying
\[
                 \sum_{p,\alpha} d_{p,\alpha}\le(a-k)\Delta_2 .
                                                                    \tag{2}
\]
A positive difference \(l_{p,\alpha}-d_{p,\alpha}\) occurs exactly
where the strict transform of \(R_1\) meets that sheet. Thus for
\(m>k^2/4\) a mate requires
\[
            \sum_{p,\alpha}(l_{p,\alpha}-d_{p,\alpha})
                                         >(a-k)\Delta_1.         \tag{3}
\]
In particular some component must have multiplicity one. If every
component is repeated and \(a\ge2k\), no mate is possible even without
the lower bound on \(m\).

## Proof

### Why the required total must be strictly larger

At equality in the necessary bound of
[R-0215](special_multipliers_and_residual_contact.md#statement)
the numbers at each fiber would be \(l_{p,\alpha}=v_i\) on every
sheet of the same branch \(i\), independent of \(p\).
Moreover \(f^{\mathsf T}v=\Delta/4\) and \(L_0(j+v)=0\).
Here \(j\) is the vector of orders of \(J|_{X_0}\) on the old
normalization, \(f\) the cover degrees, and \(L_0=16ff^{\mathsf T}/k-B_0\)
with \(B_0\) the corrected intersection matrix of the inverse curves.
Since \(f^{\mathsf T}(j+v)=ka/4\), the old
[corrected residual contacts](../arguments/carriers/branch_residual_comparison.md#one-residual-is-enough)
are
\[
                           w=4af-B_0j=B_0v .
\]
For every \(v_i>0\) the old residual meets all \(f_i\) sheets above
every one of the \(n\) points. The contacts there are ordinary on
the smooth model, at least one each. Contributions elsewhere are
nonnegative by effectivity of numerical pullback. Thus
\[
        n f^{\mathsf T}v\ \le\ v^{\mathsf T}B_0v\
                        \le\ 16(f^{\mathsf T}v)^2/k
\]
by Hodge index. This gives \(\Delta\ge k(a-k)\), or \(4m\le k^2\),
proving (1). With all components repeated the contacts are at least
two each. Equality would require \(\Delta\ge2k(a-k)\), impossible
for \(a\ge2k\) since \(m>0\).

### Which derivative is globally defined

Use the [common smooth threefold](high_order_surface_intersections.md#resolve-the-old-equation-once)
with strict old surface \(S\) and exceptional fixed part \(E_F\) of
the pullback of \(F\). Since \(X_0\) is smooth off \(C\), this
resolution can be taken unchanged off \(C\). Write \(H\) for the
hyperplane pullback. The two divided equations are sections of
\(\mathcal O(kH-E_F)\) and \(\mathcal O(aH-E_F)\). On \(S\)
the second vanishes to order at least two along the strict transform
of each repeated component.

On such a reduced integral transform the differential of the second
equation lies in the conormal of \(S\), twisted by \(aH-E_F\).
Indeed the differential along \(S\) vanishes generically and hence
everywhere on the component, since \(\Omega_S^1\) is locally free.
Differentiating a line bundle section along its zero set is intrinsic.
The conormal sequence therefore gives a section \(\lambda\) of
\[
                  \mathcal O(aH-E_F-S)=\mathcal O((a-k)H)
\]
on that component. It is nonzero generically by normality of \(X'\)
off \(C\). On each normalized component its zero divisor thus has
degree \(a-k\) times the component degree. At a marked point define
\(d_{p,\alpha}\) to be the orders of these zeros there, summed over
the normalized branches with the original cycle multiplicities.
This proves (2).

### Exact comparison at a marked sheet

Use the local coordinates and equation of R-0215
\[
 f=tu+w^r A(t,w)+u w^{e+1}B(t,u,w),\qquad
 A=P Q .
\]
Here \(P\) contains all the repeated residual factors with their
multiplicities, and \(Q\) the simple ones. Units are immaterial.
Local branches of the reduced curves have multiplicity one as
factors in the completed equation by [reducedness under completion](https://stacks.math.columbia.edu/tag/0C3V)
for these reduced algebraic curves. In these frames
\(\lambda=t+w^{e+1}B(t,0,w)\) on the repeated components.
Write \(\tau(w)\) for its unique formal root. Then
\[
             d_{p,\alpha}=\operatorname{ord}_w P(\tau(w),w),
\]
by intersection with this graph, including multiplicity.

At the critical section \(t_*,u_*\) of R-0215 put
\(d'=\operatorname{ord}_w P(t_*,w)\). This is finite. Otherwise
\(P_t(t_*,w)=0\) too since \(P_t^2\in(P)\), and \(f_t=0\)
gives \(u_*=0\), contradicting finiteness of the critical order.
For the same reason \(\operatorname{ord}_w A_t(t_*,w)\ge d'/2\).
Thus \(f_t=0\) gives \(\operatorname{ord}_w u_*\ge r+d'/2\).
The equation \(f_u=0\) gives
\(\operatorname{ord}_w(t_*-\tau)\ge e+1+r+d'/2\).
For each factor \(g_i^{q_i}\) of \(P\) with \(q_i\ge2\),
the order of \(g_i(t_*,w)\) is at most \(d'/2\). Since
\(g_i(t_*,w)-g_i(\tau,w)\) is divisible by \(t_*-\tau\),
that order is unchanged at \(\tau\). Thus \(d_{p,\alpha}=d'\).

Finally the normalized critical value is
\[
      w^{-r}f(t_*,u_*,w)=A(t_*,w)-w^{e+1-r}u_*^2 B_u(t_*,u_*,w).
\]
The second term has order greater than \(d'\).
The first has order \(d'\) exactly when \(Q\) is a unit.
This proves the local comparison and hence (3). With no simple
components all the extra lengths are accounted for by (2), so
equality is necessary for any mate and the earlier contradiction
applies when \(a\ge2k\).

## Limitations

On a component of multiplicity one the differential along \(S\)
need not vanish. The conormal construction does not assign it a
section of the stated degree. A [local calculation and interpolation
question](../arguments/carriers/critical_values_and_global_lifts.md)
explain which jets of an actual homogeneous equation one must still
control. In particular (3) is a necessary **lower** bound for a
construction, with no general upper bound established here.

## Review

Independent reconstruction checked the common line bundles, extension
of the conormal section over the entire strict residual component,
the factorwise order comparison and the strict inequality from the
old Hodge form. The upper estimate counts only the repeated part.
The contribution still required of a simple component is a lower
bound.
