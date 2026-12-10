# Residual conics on two-support quartic carriers

The quartic carrier's determinantal presentation gives two plane conics on
which to compare the same mate. Away from the two shared endpoints, the
conics measure the two multiplicities separately. At a shared endpoint
they can force the mate to have the same first-order restriction on both.

Work over an algebraically closed field of characteristic zero. Let the
proper homogeneous pair \((F_4,G_b)\) have entire cycle
\(n_1[C_1]+n_2[C_2]\), with positive weights, distinct translates,
\(n_1+n_2=b\), and distinct spectral marks \(q_1,q_2\).
Use the [exact one-character carrier form](two_support_quartic_source_reduction.md#canonical-quartic-forms-on-the-remaining-character-loci)
\[
 F=HL+\lambda Q_1Q_2,\qquad Q_i=xy-q_i zw,\qquad \lambda\ne0.
\]
Here \(F\) is integral, \(H\) is the common cubic, and \(L\) is a nonzero
linear form. Write \(p_z=[1:0:0:0]\), \(p_w=[0:0:0:1]\), and let
\(R_i=V(L,Q_i)\) be the plane conic on \(F\).

## The mate on each conic

No component of \(R_i\) can be a component of \(V(F,G)\): the conic has
degree two and each \(C_j\) has degree four. The restriction \(G|_{R_i}\)
therefore cuts an effective Cartier divisor of degree \(2b\). Its zeros
away from \(p_z,p_w\) lie only on \(C_i\). Indeed \(Q_i\) is nonzero
on the torus part of \(C_j\) for \(j\ne i\). At any point of
\(C_i\cap R_i\) on the torus, \(H=L=Q_i=0\) and
\(dF=\lambda Q_j\,dQ_i\ne0\). The carrier is smooth there. As \(G\) cuts
the weighted entire cycle on \(F\), its contribution on \(R_i\) is
\(n_i\) times the scheme intersection length of \(C_i\) with \(R_i\)
at that point. The latter is the local length of the plane cut \(L=0\)
on \(C_i\), since \(Q_i\) vanishes on \(C_i\).

If \(L=0\) misses both endpoints, all four units of that plane cut are on
the torus. Consequently
\[
 2b=4n_i\qquad (i=1,2).
\]
The weights must be equal. In particular this open part of the
one-character locus is empty in type \((4,5)\). The calculation allows
a reducible conic and a nonreduced plane section of \(C_i\).

## Exactly one endpoint in type \((4,5)\)

Write \(L=Az+Bx+Cy+Dw\). Suppose \(L=0\) contains \(p_z\) and misses
\(p_w\), so \(A=0\) and \(D\ne0\). On \(C_i\) with \(z=1\), the
restriction is \(B x+C U_i x^3+D V_i x^4\), where \(U_i,V_i\ne0\) are
the paired marks. The order at \(p_z\) is one, three, or four.
Exchanging the two ends gives the same alternatives at \(p_w\).

- **Order one.** Each conic is smooth at \(p_z\), and they share the
  tangent line cut by \(L=w=0\) there. This follows from \(B\ne0\)
  and \(dQ_i=-q_i\,dw\) in the chart \(z=1\). The degree of the
  restricted mate away from \(p_z\) is \(3n_i\). A quadruple weight
  already exceeds the total degree ten. For weights \((3,2)\), the
  mate would have to vanish to orders one and four at the common
  endpoint on the respective conics. An ambient section vanishing
  at this point has the same derivative along their common tangent,
  in the same local frame. It has order one on either conic exactly
  when it has order one on the other. Thus \((3,2)\) is also impossible.
- **Order three.** Now \(B=0\), \(C,D\ne0\). Substitution of
  \(w=-(C/D)y\) gives \(Q_i=y(x+(q_i C/D)z)\) on the plane.
  The line \(x+(q_i C/D)z=0\) in that plane misses both endpoints.
  It meets only \(C_i\) at the remaining, simple point of the plane
  section. The same smooth-carrier calculation forces the entire
  degree \(b\) of \(G\) on this line to equal \(n_i\), impossible
  with two positive weights.
- **Order four.** The plane is \(w=0\) in this orientation, and
  \(z=0\) in the opposite one. The coordinate-plane argument below
  applies in every mate degree.

## Both endpoints in type \((4,5)\)

Here \(L=Bx+Cy\). If \(B,C\ne0\), both endpoint plane-cut orders are
one. The conics are smooth at both ends with the same tangent at either
end, by the same derivative check and its reversal. The off-endpoint
degree of the mate is \(2n_i\). For \((4,1)\), the quadruple's conic
therefore has total endpoint degree two, so the mate has order one
at each endpoint. On the companion conic it must also have order one
at both ends, whereas its total endpoint degree must be eight.
Thus this \((4,1)\) locus is empty.

For \((3,2)\) the endpoint totals on the two conics are four and six.
At each endpoint, the orders on the two conics add to five. In fact
the proper plane cut \(L=0\) on the CI has length
\(n_1+n_2=5\) there by intersection with its weighted cycle, and on
that plane the cut is \((Q_1Q_2,G)\). Its length is the sum of the
two conic contributions by additivity of the intersection with a
product. An order one on either conic would give order one on both,
by their common tangent. Thus the triple conic has orders \((2,2)\)
and the double conic \((3,3)\).

At \(p_z\), in the chart \(z=1\), parameterize the conics by \(y\):
\[
 x=-\frac{C}{B}y,\qquad w=-\frac{C}{Bq_i}y^2.
\]
The quadratic coefficient of \(G\) on one conic is nonzero and on the
other it is zero. Their difference is the coefficient of \(w\) in
the linear part of \(G\), multiplied by the difference of the two
displayed coefficients of \(y^2\). It follows that
\(\partial_wG(p_z)\ne0\). The coefficient of \(x\) is zero because
each \(C_i\) has tangent the \(x\)-axis. Vanishing of the linear term
on the conic tangent then gives \(\partial_yG(p_z)=0\). Hence \(G\) is
smooth at \(p_z\) with tangent plane \(w=0\). Reversing the argument gives
a smooth \(G\) with tangent plane \(z=0\) at \(p_w\).

On the smooth surface \(G\) at either endpoint, both \(C_i\) are
smooth prime divisors. The local equation of their weighted sum,
\(F|_G\), has order \(n_1+n_2=5\), since each local prime equation has
order one. At \(p_z\), \(w\) has order at least two on \(G\), so
\(Q_1Q_2\) has order at least four. The term \(HL\) has order two
for \(H_U\) and order three for \(H_\eta\). In the common-\(h\) case,
at \(p_w\) the product \(Q_1Q_2\) again has order at least four, and
\(H_hL\) has order two. These orders contradict order five of \(F|_G\).
This excludes the \((3,2)\) profile on the same both-simple locus.

The conic restrictions alone can satisfy the orders \((2,2)\) and
\((3,3)\). On \(L=0\) the overlap ideal is \((y^2,zw)\) and has
length two at either end. Sections with these endpoint orders and the
prescribed torus divisors vanish on the overlap, glue on the conic
union and lift to a plane quintic by \(H^1(\mathbf P^2,\mathcal O(1))=0\).
The final contradiction uses the local divisor of \(F\) on the smooth
surface \(G\) in the ambient threefold.

## Coordinate planes in every mate degree

Take \(L=x\) or \(L=w\), up to scalar. The line \(B_0=V(x,w)\)
is on \(F\), since \(L,Q_1,Q_2\) vanish there. Its only point on
the entire support is \(p_z\), so \(G|_{B_0}\) has order \(b\) at
\(p_z\). The plane \(\Pi=V(x)\) contains \(B_0\) and cuts each
\(C_i\) at \(p_z\) with order one. It cuts the CI properly, since
no supported curve lies in the plane. The length of the CI cut at
\(p_z\) is therefore \(n_1+n_2=b\).

On \(\Pi\), the restriction of \(F\) is divisible by the line
equation \(w\) and has order at least two at \(p_z\), because
\(H,L,Q_1,Q_2\) all vanish there. The residual factor vanishes
at \(p_z\). Both the line and the residual factor meet \(G\)
properly in \(\Pi\). Additivity of the intersection with their
product gives length at least \(b+1\) at \(p_z\), a contradiction.
Reversal gives the same exclusion for \(L=y,z\), using the line
\(V(y,z)\) and plane \(V(y)\) at \(p_w\).

The [one-generator sign theorem](../../results/chow_acm_parity_vanishing.md)
would force moment vanishing on \(L=z,w\) for common \(\eta\)
and on \(L=x,y\) for common \(U\) or \(h\), since \(F\) is sign-even.
The line comparison gives nonexistence for all four coordinate planes
on every one-character branch.

## Remaining scope

In type \((4,5)\) the conic and line comparisons exhaust the
one-character form (TS3). All realizations have the two-character
form (TS4), with common \(U,h\) and \(q_2=-q_1\). Since their
weights sum to five, \(M_1=(n_1-n_2)q_1\ne0\). The
[quadric residual on the two-character locus](two_support_overlap_quadric_residual.md)
forces endpoint or singular contact on the heavier support. The
[\((3,2)\) realization](../../results/quartic_quintic_nonzero_first_moment.md)
lies on this locus and refutes UM1.

Independent reconstruction checked the conic degrees, the smooth torus
calculation, and the conic and line endpoint arguments during the joint
review of PRs #198 and #199. The earlier
[quartic–quintic partition exclusions](chow_quintic_mate_partitions.md#3-the-characteristic-zero-frontier)
leave \((3,2)\) and \((4,1)\) on the two-character locus. The
simple-contact argument there excludes \((4,1)\) when the
heavier contact divisor avoids the endpoints and has ten simple
points. The [full cycle classification](../../results/quartic_quintic_cycle_image.md)
excludes the remaining \((4,1)\) cases.
