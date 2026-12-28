---
id: STCI-R-0224
type: result
title: Moving prescribed singularities and the two attachment lengths
scope: "#scope"
statement: "#statement"
proofs:
  - name: divisorial powers on the marked surface and simultaneous interpolation
    at: "#proof"
    using: [STCI-R-0211, STCI-R-0223]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---

# Moving prescribed singularities and the two attachment lengths

One can move the places where both surfaces are singular while
retaining the prescribed thickness on the quartic. In high degree
these positions can even vary independently. What costs degree
is controlling the rest of the residual at the same time.

## Scope

Use the fixed smooth quartic \(C\) in characteristic zero over
an algebraically closed field. On an integral normal surface
\(X=V(F_a)\) suppose \(C\) is in the smooth locus except at
distinct points \(p_i\) with completed marked pair
\[
                      tx=y^{d_i},\qquad C=(x,y),\quad d_i\ge2.
\]
Take \(r\ge1\), and at each point write \(r=n_i d_i+s_i\),
\(0\le s_i<d_i\). Let \(Y\) be the pure divisorial multiple
\(rC\) on \(X\). Take any actual cut \(V(F_a,G_b)\) with that
primary part and residual \(D\) without a common component with
\(Y\). Use \(A=C\cap D\), and let \(H\) be the divisor of
lengths of \(Y\cap D\) recorded on \(C\).

## Statement

For **every** such cut one has
\[
 \begin{aligned}
 C^2&=14-4a+\sum_i(1-1/d_i),\\
 \deg A&=4b-r C^2+\sum_{s_i>0}(1-s_i/d_i),\\
 rA-H&=\sum_{s_i>0} n_i(d_i-s_i)\,p_i .                         \tag{1}
 \end{aligned}
\]
The first number is the rational self-intersection on \(X\).
The last divisor is [the canonical degree of \(Y\)](canonical_degree_and_attachment.md).
In particular at each point with \(s_i>0\) the residual must
meet \(C\), and if \(n_i>0\) there as well, any smooth residual
there forces a shared singularity.

For sufficiently large \(b\) a general cut through \(Y\) gives a
smooth integral \(D\), missing \(p_i\) when \(s_i=0\) and otherwise
giving
\[
                       A_{p_i}=1,\qquad H_{p_i}=(n_i+1)s_i .
\]
For any fixed list of indices, carriers with those marked germs
and smooth elsewhere exist in sufficiently high degree. The
points can vary independently on an open set of distinct tuples,
with actual pairs of the same two sufficiently large degrees and
the same \(r\). When \(n_i s_i>0\) the embedded primary part
varies as that point moves. Such points are available for every
\(r\ge3\), for instance with \(d_i=r-1\).

## Proof

The [marked finite jets and global construction](../arguments/carriers/prescribed_singular_carriers.md#3-global-carriers-with-arbitrary-prescribed-local-index)
give the surfaces. The calculation of
[the correction on the resolution](../arguments/carriers/normalization_residual_capacity.md#3-explicit-correction-on-the-prescribed-a-type-carriers)
gives the first line of (1). The strict transform of \(C\) meets
the end of each exceptional chain. Each chain increases the
self-intersection by \(1-1/d_i\) over the strict-transform value.

Work at one such point and drop subscripts. On \(X\) the equation
\(x\) has divisor \(dC\). The completed ideal of \(Y\) is
\[
                   x^n(x,y^s) \quad (s>0),\qquad
                   (x^n) \quad (s=0).
\]
Indeed \((x,y^s)\) has pure quotient of generic length \(s\)
by the free basis over \(k[[t]]\), and multiplying the ideal
by \(x^n\) adds \(ndC\). Equivalently the quotient is an
extension of the quotient by \((x^n)\) by a copy of the quotient
by \((x,y^s)\). Both are pure. This extends the
[calculation below the local index](../arguments/carriers/prescribed_singular_carriers.md#4-actual-residual-curves-cancel-local-classes).

For \(b\) large the twisted ideal on \(X\) is generated, including
its minimal generators at each marked point. If \(s=0\) the
remaining factor of a general section is a unit. If \(s>0\) the
cut has the form \(x^n(u x+v y^s)\) with both \(u,v\) units.
Set \(h=-v/u\). After the primary part is removed the residual is
\[
                         x=h y^s,\qquad t=y^{d-s}/h .
\]
Indeed \(x-h y^s=0\) on \(X\) reduces the equation to
\(y^s(th-y^{d-s})=0\) after solving for \(x\). The residual is
smooth with parameter \(y\). The restrictions of the reduced
and thickened ideals have the orders claimed. Elsewhere along
\(C\) the primary part is Cartier, so \(H_p=r A_p\). As in
the cited construction an extra hyperplane twist gives a
birational system separating tangent vectors off the marked
points. Bertini gives a smooth integral residual when \(X\) is
smooth elsewhere. If \(X\) has other isolated singularities
the general residual avoids those outside \(C\) by generation.
All sections lift to space by the hypersurface sequence.

For this general cut the rational intersection of \(C\) with the
residual at the point is \(s/d\) since \(d C=(x)\) locally and
\(x|_D\) has order \(s\) for \(s>0\). At smooth surface points
the intersection equals \(A_p\). Comparing with
\(C\cdot D=4b-r C^2\) gives the second line of (1).
The local lengths give the third. Now vary the cut in **any**
degree with this \(Y\). The [socle formula](residual_attachment_and_socle.md#reading-the-socle-from-the-attachment)
makes \(\deg A-4b\) independent of the cut, and
[canonical degree](canonical_degree_and_attachment.md#reading-it-on-the-two-curves)
makes \(rA-H\) independent of it pointwise. When \(s>0\) the
class of \(rC\) is nonzero in the local class group of order
\(d\), so no such cut can miss the point.

Finally take the points to be the generic ordered tuple on
\(C\) and use the simultaneous disjoint jet construction over
its function field. The coordinates, finite linear conditions
and open choices can all be made there, an infinite field.
The smoothness and integrality conditions can be imposed
geometrically. Spread the forms out over a nonempty open set
of tuples, retaining those jets. The generic primary and smooth
residual spread to flat families after shrinking. The primary
inclusions and the linked ideals persist there by flatness and
relative linkage, so these are the claimed actual pairs.
A moving positive coefficient of the intrinsic divisor in (1)
changes the embedded primary part. The smooth residual also
varies when the attachment point varies freely, since a fixed
distinct residual meets \(C\) only finitely often.

The amount of marked contact beyond the compulsory points is
also explicit. It is
\[
        \deg A-\#\{i:s_i>0\}=4b-rC^2-\sum_i s_i/d_i.
\]
This is a necessary numerical condition for a prescribed cut.
It does not provide its global section.

## Limitations

Varying the marked positions is compatible with the equations
in high degree. The same formulas show why the number of
singularities alone is a poor objective. A point where the
index divides \(r\) contributes to \(C^2\) and can cost no
attachment. Other points require attachment and may already
fix a positive difference between the two lengths. The construction
provides no bound on how low the degrees can be made while
keeping these choices, or how to realize a change of the
canonical degree at a collision.

## Review

Independent reconstruction checked the completed ideals and
the unit calculation for arbitrary thickness, the rational
intersection correction, extension from general high-degree cuts
to all cuts with the same primary part and the moving-point
argument. The formulas for a general section use generation at
the marked points. The identities (1) require no such generation.
