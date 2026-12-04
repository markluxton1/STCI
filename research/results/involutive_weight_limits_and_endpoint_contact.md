---
id: STCI-R-0116
type: result
title: Involutive weight limits and the finite endpoint contact obstruction
scope: "#scope"
statement: "#statement"
proofs:
  - name: homogeneous bracket, saturation and constant-orbit localization
    at: "#proof"
    using: [STCI-R-0037, STCI-R-0051]
    review:
      state: accepted
      basis: inherited
      at: "research/investigations/proof-audit/phase-a-extraction-review.md#r-0116"
---

# Involutive weight limits and the finite endpoint contact obstruction

## Scope

For the weight-limit statement take the homogeneous coordinate ring of \(\mathbf P^3\) with the actual quartic symplectic bracket, ordinary bracket degree \(-2\) and intrinsic weights \((0,1,3,4)\), bracket weight \(-4\). Work in characteristic zero for the sole-support application. An involutive ideal here means \(\{I,I\}\subset I\), not a Poisson ideal stable under bracketing with all ambient functions. For the pure orbit image take a finite embedded transverse quotient \(B=k[u^{\pm1},v^{\pm1}]/J\) supported at \((1,1)\) as in R-0051, over an algebraically closed characteristic-zero field.

## Statement

The full saturated weight initial ideal of a homogeneous involutive ideal is involutive, for either intrinsic direction. The pure constant-orbit image \(Z_B\) is automatically involutive in characteristic zero.

If \(L\) is a full sole-supported torus boundary with pure quotient \(Y\) a constant orbit image and \(T=I_Y/I_L\) finite, then its remaining involutivity condition is exactly vanishing of the finite sheaf map
\[
 \kappa_L:\bigwedge^2(I_L/I_L^2)\longrightarrow T(-2),\qquad
 \bar f\wedge\bar g\longmapsto\{f,g\}\bmod I_L.
\]
The bracket degree determines the twist. The two finite lengths of R-0070 alone do not determine this map.

## Proof

### Saturated weight limits and endpoint conormal map

**Independent geometry review accepted the weight-initial and saturation
argument, the constant-orbit comparison, and the endpoint-map formulation
with its projective twist.** Combine the [supported
Hilbert-limit theorem R-0037](supported_hilbert_full_limits.md) with the
[actual contact identity](../arguments/torus/contact_jacobians_and_hamiltonian_actions.md).
In characteristic zero, if a sole-supported complete intersection
\(J=(F,G)\) existed, then **both full intrinsic torus limits** would be
torus-fixed, sole-supported, involutive schemes with the same Hilbert
polynomial \(P_{a,b}\).  The special fibers need not remain complete
intersections and may acquire additional generators.

The point requiring proof is preservation of involutivity by the full
weight limit.  For the intrinsic weights
\[
 w=(0,1,3,4),
\]
the Poisson bracket is homogeneous of weight \(-4\):
\[
 \{S_p,S_q\}\subset S_{p+q-4}.                         \tag{HB-P1}
\]
Let \(I\) be any homogeneous involutive ideal and
\(\operatorname{in}_w I\) its full weight initial ideal.  If
\(f^\circ,g^\circ\) are leading weight forms of \(f,g\in I\), then either
\(\{f^\circ,g^\circ\}=0\), or it is the leading form of
\(\{f,g\}\in I\).  Hence
\[
 \{\operatorname{in}_wI,\operatorname{in}_wI\}
 \subset\operatorname{in}_wI.                         \tag{HB-P2}
\]
This is the elementary ideal version of the standard fact that an
associated graded of a compatible filtered Poisson algebra is again
Poisson.

The projective full limit uses the saturated initial ideal.  Saturation
does not destroy self-involutivity.  Indeed, localization of an involutive
ideal is involutive: in the bracket of \(a/s^m\) and \(b/s^n\), the only
term without an explicit factor \(a\) or \(b\) is a unit multiple of
\(\{a,b\}\).  Contraction from the localization preserves involutivity, and
\[
 I^{\rm sat}
 =\bigcap_i (I S_{x_i})\cap S.
\]
Intersections of involutive ideals are involutive.  Therefore
\[
 \boxed{\
 \bigl(\operatorname{in}_w I\bigr)^{\rm sat}
 \text{ is involutive whenever }I\text{ is involutive}.
 \ }                                                   \tag{HB-P3}
\]
The opposite torus limit is identical with \(w\) replaced by \(-w\).

For a hypothetical STCI pair, the contact theorem gives
\(\{J,J\}\subset J\); the already-proved closed supported incidence gives
both full saturated limits with unchanged Hilbert polynomial and reduced
support \(C\).  Hence (HB-P3) supplies the asserted two involutive boundary
points.

The
[constant-orbit theorem](#constant-orbit-involutivity)
shows that this extra boundary condition is **automatic on the pure
constant-orbit image**, even when its transverse algebra is not a complete
intersection.  Consequently contact can distinguish a full sole-supported
torus boundary only through

1. the finite embedded endpoint correction by which the full Hilbert limit
   differs from its pure orbit image, or
2. the global homogeneous presentation of that full ideal.

This prevents a false shortcut: one cannot combine contact with the
eigenform trace obstruction merely by taking a torus limit, because the
limit may require more than two generators and its pure thick curve is
already involutive.  The sharpened boundary problem is to impose
(HB-P3) on the **embedded endpoint correction module** together with the
known Hilbert and source constraints.

There is a finite exact formulation of that last condition.  Write
\(L\) for a candidate full limit, \(Y=L^{\rm pure}\) for its pure
constant-orbit quotient, and
\[
 I_L\subset I_Y,\qquad T=I_Y/I_L.
\]
If \(Y\) is sole-supported then the constant-orbit theorem makes \(I_Y\)
involutive.  Hence the bracket defines
\[
 \kappa_L:\bigwedge\nolimits^2(I_L/I_L^2)
 \longrightarrow T(-2),\qquad
 \bar f\wedge\bar g\longmapsto\{f,g\}\bmod I_L.        \tag{HB-P4}
\]
Here \(I_L/I_L^2\) and \(T\) denote projective sheaves. The homogeneous
ambient bracket has ordinary degree \(-2\), so its degree-zero sheaf
map has target \(T(-2)\). On ungraded affine-cone modules the same
formula takes values in \(T\); local trivializations of the twist
give the displayed bracket formula. This map is well defined and
\(\mathcal O_L\)-linear: replacing either
argument by an element of \(I_L^2\) inserts an explicit factor from
\(I_L\), and the Leibniz correction in multiplying an argument by a
function likewise vanishes modulo \(I_L\).  Because
\(\{I_Y,I_Y\}\subset I_Y\), the class lies in the indicated endpoint
quotient. Moreover
\[
 \boxed{\quad L\text{ is involutive}\iff\kappa_L=0.\quad} \tag{HB-P5}
\]
For the intrinsic limits of R-0070, \(T\) is supported at the two
endpoints and its two lengths are already known.  Thus (HB-P4) converts
the remaining contact condition into a **finite endpoint conormal map**.
The existing length formulas alone do not determine this map; one needs
the actual endpoint algebra or the weight-graded minimal generators of
the full ideal.  This identifies exactly which extra datum R-0070 would
have to retain for contact to produce a new boundary exclusion.

### Constant-orbit involutivity

**Scoped independent reconstruction (2026-11-23):** the explicit chart
brackets, localization/contraction argument and endpoint reversal below
were checked, using the stated characteristic-zero Scheja--Storch theorem.
This does not re-certify the earlier historical proof routes.  Retain the [constant
embedded quotient construction R-0051](constant_embedded_orbit_image.md) and assume
\[
 B=k[u^{\pm1},v^{\pm1}]/J
\]
is supported only at \((u,v)=(1,1)\).  In characteristic zero, the pure
projective image \(Z_B\) is automatically involutive for the quartic
symplectic bracket.  Thus involutivity places no additional restriction on
the finite transverse algebra \(B\) or on the [pure endpoint lattices (2)--(5)](../arguments/torus_embedded_quotients.md#finite-image-and-purity); the [completed lattices (5)](../arguments/torus_embedded_quotients.md#endpoint-defects-and-hilbert-polynomial) are the actual endpoint inclusions.

On the dense orbit, the
[explicit transverse calculation](../arguments/torus/contact_jacobians_and_hamiltonian_actions.md#dense-orbit-contact-is-automatic-after-sole-support-collapse)
gives, up to an invertible factor,
\[
 \{f,g\}_{\rm tr}
 =(u-v)(f_u g_v-f_vg_u).                              \tag{9}
\]
Scheja--Storch implies that the \(2\times2\) Jacobian-minor ideal of the
finite local algebra \(B\) is its socle if \(B\) is a complete intersection
and is zero if it is not.  Since \(u-v\) belongs to the maximal ideal,
\[
 (u-v)\mathfrak D_K(B/k)=0,
\]
so \(J\) is involutive for (9).

It remains to check that no new obstruction appears when the orbit is
closed across an endpoint.  On \(x_0\ne0\), put
\[
 r={x_1\over x_0},\qquad
 U={x_0^2x_2-x_1^3\over x_0^3}=r^3(u-1),\qquad
 V={x_0^3x_3-x_1^4\over x_0^4}=r^4(v-1).              \tag{10}
\]
For degree-zero rational functions the ambient bracket is, up to the
invertible factor \(x_0^{-2}\), determined by
\[
 \boxed{\quad
 \{r,U\}_0=-\tfrac12,\qquad
 \{r,V\}_0=-r,\qquad
 \{U,V\}_0=-U .
 \quad}                                                \tag{11}
\]
Equivalently
\[
\begin{aligned}
 \{f,g\}_0={}&-\tfrac12(f_rg_U-f_Ug_r)
 -r(f_rg_V-f_Vg_r)\\
 &-U(f_Ug_V-f_Vg_U).                                  \tag{12}
\end{aligned}
\]

Let \(K_0\subset k[r,U,V]\) be the kernel of the first-chart image map
\[
 r\longmapsto r,\qquad U\longmapsto r^3(u-1),\qquad
 V\longmapsto r^4(v-1)
\]
into \(B[r]\).  Because \(B[r]\) has no \(r\)-torsion,
\[
 K_0=(K_0)_r\cap k[r,U,V].                             \tag{13}
\]
After inverting \(r\), the coordinate change recovers \(u,v\), so
\((K_0)_r\) is just the extension of \(J\).  Formula (12), transformed
back to \(u,v\), has the transverse term (9); all other terms in the
bracket of two elements of the extended ideal retain one of the two ideal
factors.  Hence \((K_0)_r\) is involutive.  Its contraction (13) is
therefore involutive as well, since the bracket of two polynomial elements
of \(K_0\) remains polynomial.

The opposite chart follows from the coordinate reversal
\[
 (x_0,x_1,x_2,x_3)\longleftrightarrow(x_3,x_2,x_1,x_0),
\]
which preserves \(C\) and changes the symplectic form only by sign.
The two charts cover \(Z_B\), proving involutivity of its ideal sheaf.

This theorem concerns the **pure constant-orbit image**.  A full flat
Hilbert limit can contain additional finite embedded endpoint structure
even when its pure image is \(Z_B\).  The theorem says precisely that the
contact condition cannot distinguish the pure image: any residual
quartic-specific contact obstruction at a torus-fixed sole-support boundary
must live in that finite endpoint correction or in the global presentation
of the full ideal.

## Limitations

The actual contact identity for sole-supported CIs is a separate input, linked in the proof. The characteristic-zero Scheja--Storch input and endpoint reversal are essential to the pure-image claim as stated. The saturated weight-limit argument itself is the homogeneous-bracket and localization calculation, not a claim that arbitrary torus limits preserve the two-generator presentation. The finite endpoint map is an exact additional condition, not an exclusion without further actual endpoint or generator information. The pure-image theorem does not give Hamiltonian stability of the radical.
