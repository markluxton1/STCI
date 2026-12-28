# Eliminating direction degrees and testing the primitive list

*Rational quartic in characteristic zero · 26 December 2026 · Research draft*

There are two separate arguments. The first gives a restriction on entire partition strata for the fixed quartic \(C=[s^4:s^3t:st^3:t^4]\). The second uses the actual equations to test the primitive list for **any smooth rational quartic in \(\mathbf P^3\)**. The second argument is a proposed strengthening of the published numerical list. Its critical-point count is given in detail for verification.

Throughout \(F,G\) have degrees \(a\le b\), their proper intersection \(Z\) has reduced support \(C\), \(m=ab/4\), and \(m>1\). All calculations are over an algebraically closed field of characteristic zero. The analytic calculations can be made over the complex numbers by passing from a finitely generated field of definition to \(\mathbf C\).

## 1. A partition exclusion independent of movement and vertical multiplicity

Use \(q=\min(\operatorname{ord}_C F,\operatorname{ord}_C G)\) and write the partition of the generic plane algebra as \(\lambda_j=\#\{i:h_i\ge j\}\), for \(1\le j\le q\), where \(h_i\) is the dimension of the \(i\)-th power of the maximal ideal modulo the next. Put
\[
 U=7m+7q^2-4q(a+b),\qquad S_j=\sum_{i=1}^j\lambda_i.
\]
The following implication uses only degrees and the partition.
\[
 \boxed{0\le U\le1\quad\Longrightarrow\quad
        \lambda_q\le2,\quad\text{equivalently } S_{q-1}\ge m-2.}       \tag{1}
\]
Use \(S_0=0\). For example, in **every** degree pair \((3q,4q)\) in the order-\(q\) stratum, the largest value \(q\) of the Hilbert function can occur at most twice. This includes arbitrarily large degrees. The statement makes no choice of a local algebra.

### Geometric input and elimination

On the first blowup write \(u=0\) for the exceptional surface \(E=\mathbf P^1_C\times\mathbf P^1_{\rm dir}\) and \(W=V(F/u^q,G/u^q)\). Its cycle has bidegree \((U,m-q^2)\), by intersecting with the hyperplane and the exceptional surface as in [R-0159 §1](https://github.com/markluxton1/STCI/blob/main/research/arguments/normal-geometry/vertical_comparison_layers.md). On the generic fiber of \(W\) over \(C\), write \(B\) for the finite algebra and \(k_i=\dim u^{i-1}B/u^iB\). The first-blowup calculation gives
\[
 \lambda_j=2(q-j)+1+\nu_j,\qquad \nu_j=\#\{i:k_i\ge j\}.
\]
For the last part only, this is particularly elementary. Prepare an order-\(q\) equation as monic in \(x\) and put \(x=yz\). Modulo the prepared equation the other divided equation has a remainder \(g\) of \(z\)-degree below \(q\) over \(K[[y]]\), \(K=k(C)\). The first nonzero \(y\)-degree of \(g\) equals \(\nu_q\), since all \(q\) basis elements survive unchanged until then. Before division the first relation independent of the degree-\(q\) equation and its multiples occurs in degree \(q+\nu_q\). Indeed the remainder multiplied by \(y^q\) realizes that order, and multiplication by any integral series modulo the first equation cannot lower it. Thus the height \(q\) occurs \(1+\nu_q\) times.

Suppose \(\lambda_q\ge3\), so \(k_1=k_2=q\). The two order-\(q\) symbols are proportional, with a common binary form \(Q\) of degree \(q\) in the directions. One symbol may be zero. Removing their common base factors defines a horizontal divisor of type \((D,q)\). Every component of that divisor appears at least twice its indicated multiplicity in the cycle of \(W\), because the first two layers both have the full length \(q\). If \(A\) is the common zero divisor of the two scalar coefficients, the vertical multiplicity over each point is at least its coefficient in \(A\), by reduction modulo \(u\). Hence
\[
                       2D+\deg A\le U.
\]
For \(U\le1\) the polynomial \(Q\) is constant in the balanced normal frame, and \(\deg A\le1\).

The second layer now matters. In each chart write the divided rows through first order in \(u\) as
\[
       fQ+uP_F,\qquad gQ+uP_G.
\]
Since \(k_2=q\), \(gP_F-fP_G=0\bmod Q\) over the function field. This also follows by subtracting the two equations after cancelling their first coefficients. Consequently the first correction \(P_F/f=P_G/g\bmod Q\) is well defined using either nonzero row. At each base point use whichever scalar has smaller vanishing order. The correction can have poles only along \(A\), with orders bounded by \(A\). This is where two actual equations enter.

### Why one pole is insufficient, including multiple roots

Take any root of the constant polynomial \(Q\), of multiplicity \(r\). Write \(v\) for the direction coordinate with this root at zero. Absorb the unit \(Q/v^r\) in the equation. The normalized first correction looks like
\[
 v^r+u(c_0+c_1v+\cdots+c_{r-1}v^{r-1})\pmod {u^2}
\]
up to a unit and terms in \(uv^r\). At the two ends of \(C\), the balanced coordinates have transition
\[
 u'=z^{-7}u\bmod u^2,\qquad v'=v+u h(z,v)\bmod u^2.
\]
Here \(z\) is a coordinate on \(C\). The base change may itself have terms of order \(u\), which do not alter the first correction because the normalized leading term is constant in the base. Substitution and comparison modulo \(v^r\) show that the coefficient of \(v^{r-1}\) must cancel \(r h(z,0)\) by a difference of two local coefficients of \(\mathcal O(-7)\), allowing poles along \(A\). The lower coefficients do not mix at this order because \(u'/u=z^{-7}\) on the entire exceptional chart and \(v'=v\) there.

For this specific quartic, [R-0077, normal bundle of a constant section](https://github.com/markluxton1/STCI/blob/main/research/results/connected_normal_directions.md#the-normal-bundle-of-a-constant-section) computes \(h(z,0)\), up to a nonzero scalar and sign, as
\[
 \theta^3z^{-5}-\tfrac12\theta^2z^{-4}
       +\tfrac14\theta z^{-3}-\tfrac18 z^{-2},
       \qquad\text{or}\qquad z^{-5}
\]
for the remaining direction. Multiplication by any nonzero linear form \(c+dz\) leaves a nonzero term among \(z^{-1},\ldots,z^{-5}\). For finite \(\theta\), the \(z^{-1}\) coefficient first forces \(d=0\) and the \(z^{-2}\) coefficient then forces \(c=0\). The other direction is immediate. But a difference of regular local coefficients of \(\mathcal O(-6)\) has none of these powers. Multiplying by a linear form clearing the possible pole therefore gives a contradiction. The integer \(r\) is nonzero in the field.

This proves (1). Equivalently, a third occurrence of the maximum requires \(U\ge2\). The nonzero transition is indispensable. Pure numerical rearrangement of the weights allows all directions to be constant on \(U=0\).

### Nonredundancy and limits

For \((a,b,q)=(47,56,15)\) one has \(m=658,\ U=1\). The locally admissible partition
\[
       (434,29,27,25,23,21,19,17,15,13,11,9,7,5,3)
\]
has residual parts \((405,2,\ldots,2)\). It passes the first cycle bound, both [linear last-degree bounds](https://github.com/markluxton1/STCI/blob/main/research/results/singleton_extremal_loewy_bounds.md), and the scalar assignment with constant directions and a single vertical unit. Even the order-15 symbols can be prescribed this way. Multiply a fixed power of a linear form by two binary coefficients of degrees \(4a-7q,4b-7q\) with gcd of degree one. They lift since \(d\ge3q+2\) gives \(H^1(\mathcal I_C^{q+1}(d))=0\) by successive restrictions to the quadric, with residual terms \(\mathcal O_Q(d-j,d-3j)\) at order \(j\) and the twist dropping by two at each step. Equation (1) excludes the whole stratum irrespective of these choices.

For comparison, the local example with these residual parts can be formed on \(x=yz\) by taking a monic degree-15 polynomial with distinct roots as first divided equation and interpolating the values \(y^{405},y^2,\ldots,y^2\) at its roots as the second. Multiplying back by \(y^{15}\) gives ordinary plane equations. Only local admissibility is required here. No unrestricted elimination for all \(U\) follows from (1).

## 2. What the finite lists test

[Jaffe's Theorem X and introduction](https://arxiv.org/pdf/alg-geom/9410008#page=2) give fifteen candidates when there is no common singular point. [Ellia's Corollary 16](https://arxiv.org/html/1409.3801v1) gives ten primitive types in characteristic zero. Primitivity means that locally at each point the thickening is contained in a smooth surface. For an actual pair this says precisely that the two gradients do not both vanish anywhere on \(C\). It says nothing about normality of the lower surface.

Here \(q=1,\lambda=(m)\). There is a single direction, with no vertical fibers. In the fixed balanced frame its movement \(e\) is determined by \(U=e(m-1)\). Write \(\ell=7-e\), the degree of the surviving normal line in Ellia's notation. Then
\[
                    \ell(m-1)=4(a+b)-14.                     \tag{2}
\]
This is also immediate from primitive adjunction and holds without a balanced frame. The successive powers of the ideal of \(C\) on \(Z\) are locally powers of one parameter, and their final line is \(\mathcal O(-\ell(m-1))\). Adjunction gives the same line as \(\mathcal O(14-4(a+b))\).

The positive degree of the right side of (2) gives \(\ell\ge1\), and the normal bundle of the fixed quartic gives \(\ell\le7\). For this range, factoring
\[
        (\ell a-16)(\ell b-16)=4((\ell-7)^2+15)
\]
recovers Jaffe's fifteen numerical pairs. Ellia removes \((3,4),(3,8),(4,4),(13,16),(28,33)\) by his additional conditions. The [degree-four exclusion](https://arxiv.org/abs/2612.26121) already removes \((4,7)\). If the intended list is the related normal Du Val quintic range with companion degree at most 672, the [subsequent quintic exclusion, Theorem 1.2](https://hexagonmath.org/pdf/2612.05475v1) covers the whole range.

There is no intermediate partial sum in the primitive test. The following additional comparison uses the actual derivatives and is logically independent of (1).

## 3. A polar inequality for a primitive pair

Let \(a<b\), \(m=ab/4>1\) and suppose the presentation of a smooth rational quartic is primitive. Put
\[
 R=4a-14+\ell,\quad c=b-a,\quad r=a-1,\quad s=b-1.
\]
Assume \(4b-14+\ell>0\), as holds throughout Ellia's ten cases. Let \(f\) be a general plane section of the lower surface \(F=0\), viewed as a homogeneous ternary polynomial, and let
\[
 M=\sum_{p\in\operatorname{Sing}(f)}\mu_p,\qquad
 D=\sum_{p\in\operatorname{Sing}(f)}(\operatorname{mult}_p f-1).
\]
Here \(\mu_p\) is the local intersection length of the two affine derivatives of a reduced plane equation. An empty sum is zero.

The proposed two-sided bound is
\[
 \boxed{
 R(m-1)\le (a-1)^3+(b-a)M,\qquad M+D\le aR/4 .
 }                                                           \tag{3}
\]
In particular, if \(R(m-1)>(a-1)^3\), then \(M>0\), \(D\ge1\) and
\[
 \boxed{
 \left\lceil\frac{R(m-1)-(a-1)^3}{b-a}\right\rceil
                \le M\le \lfloor aR/4\rfloor-1 .}            \tag{4}
\]
The subtraction of one for a singular plane section is important. The bounds apply to a possibly nonnormal lower surface.

### 3.1. Counting zeros on the quartic

The first normal rows span a line subbundle of \(N_C^*\), since they are dependent generically and never both zero. The quotient has degree \(-\ell\), so the subbundle has degree \(-14+\ell\). In that line the two rows give binary coefficients \(\alpha,\beta\) of degrees \(R,R+4c\) without common zeros. The first cannot vanish identically because the second has positive degree. In particular \(F\) has order one along \(C\). It is integral since every factor must contain \(C\) by proper intersection with \(G\), and two factors counted with repetition would give order at least two.

Take a general plane \(H=(x_0=0)\), transverse to \(C\) and avoiding the zeros of \(\alpha\). The plane curve \(f=F|_H\) is integral by Bertini and is smooth at the four points of \(H\cap C\). Take \(G\) general among \(G+F L\) for degree-\(c\) forms \(L\). This keeps the ideal fixed. The plane curve \(g=G|_H\) is smooth by Bertini off \(f=0\), has no points on \(f=0\) outside those four, and can be taken smooth there since \(dF|_H\) does not vanish there. We continue to denote the adjusted coefficient by \(\beta\).

Consider the degree-\(b\) family
\[
                  x_0^c F+tG .
\]
Its normal coefficient on \(C\) is \(x_0^c\alpha+t\beta\). These two sections have no common zero. Thus general small \(t\) gives simple zeros by the separability of a pencil on a smooth curve. Exactly \(R\) of them, counted over disjoint small neighborhoods, approach the zeros of \(\alpha\) in the affine chart \(x_0=1\). The other \(4c\) approach infinity and will not be counted as bounded points.

At any of the \(R\) zeros the mate \(G\) is smooth. Use coordinates \(v=G,w,z\) with \(C=(v,w)\) and \(z\) a parameter along \(C\). On \(G=0\) the equation of \(F\) is a unit times \(w^m\), since the Cartier intersection there is supported on \(C\) with multiplicity \(m\). Absorb the unit by taking an analytic \(m\)-th root. The pencil member is \(w^m+v h\), with \(h|_C\) vanishing simply at the point. We may take \(h\) as the third coordinate. Its critical scheme therefore has length \(m-1\), by the three derivatives of \(w^m+vh\). This produces at least \(R(m-1)\) bounded critical points counted with length.

### 3.2. How many critical points go to infinity?

On \(x_0=1\) write the two polynomials as \(F_{\rm aff},G_{\rm aff}\). For \(t\ne0\), the gradient equations of \(F_{\rm aff}+tG_{\rm aff}\) have leading forms \(t\nabla g\), which have no common point of the plane at infinity because \(g\) is smooth. Their total length is \(s^3\) by Bézout.

Set \(t=\epsilon^c\), rescale the affine coordinates by \(x=X/\epsilon\), and multiply the equations by \(\epsilon^r\). At \(\epsilon=0\) they are
\[
                       \nabla f(X)+\nabla g(X)=0.
\]
Write \(P=\nabla f,\ B=\nabla g\) on the direction plane. Here \(B\) is nowhere zero. The proportionality scheme \(P\wedge B=0\) is finite for the general choice above. On \(f=0\) it is supported on \(\operatorname{Sing}(f)\) and the four common points, by Euler's identity. Off \(f=0\), varying \(L|_H\) varies \(\nabla(fL)\) freely at each fixed point. Indeed the value and two first derivatives of \(L\) there are arbitrary for \(c\ge1\), and Euler supplies the radial derivative. Proportionality imposes two independent conditions. The incidence dimension thus gives a finite or empty general fiber on this open set.

The length of the whole proportionality scheme is \(r^2+rs+s^2\). For an elementary check, choose a general common change of the three vector coordinates. The curves
\[
 P_1B_2-P_2B_1=0,\qquad P_1B_3-P_3B_1=0
\]
have degree \(r+s\) and meet additionally where \(P_1=B_1=0\). Choose the first linear combination so that \(B_1\) is nonzero at the finite proportionality scheme and the additional locus is finite. This last generality follows because away from proportionality, vanishing of both first entries imposes two independent linear conditions on the choice of the first row. At the additional points the remaining two-by-two determinant is invertible, so the extra intersection is exactly the scheme \((P_1,B_1)\) of length \(rs\). Subtract from \((r+s)^2\).

At each singular point of \(f\), \(g\ne0\). In two local plane coordinates Euler's identity identifies the proportionality ideal with the two derivatives of
\[
                             \phi=f\,g^{-a/b}.
\]
These have common length \(\mu_p\). The equality is independent of the unit multiplying \(f\), as verified by the plane calculation in §3.3. Thus exactly \(M\) of the proportionality length is at \(P=0\).

Every other direction has \(P=\rho B\) with \(\rho\) a unit locally on the proportionality scheme. The radial equation in the rescaled affine space is \(z^c=-\rho\) for \(z\ne0\). It contributes \(c\) times the direction length, including at nonreduced directions. This follows by solving with any nonzero component of \(B\). We have found
\[
                         c(r^2+rs+s^2-M)
\]
isolated nonzero solutions counted with length in the special rescaled system. Their lengths persist nearby. One elementary justification is that the homogenized rescaled system has no zeros at infinity for any \(\epsilon\), by smoothness of \(g\). It is therefore finite over the parameter near zero and each fiber has length \(s^3\). Over the parameter DVR this gives freeness, and the disjoint local factors of the special fiber separate after completion. All solutions approaching nonzero \(X\) escape in the original affine coordinates. They are disjoint from the bounded critical points of §3.1.

Subtracting from \(s^3\) leaves \(r^3+cM\) as an upper bound on the bounded contribution. This proves the first inequality of (3). There is no assumption that the gradient of the original \(F\) has isolated zeros.

### 3.3. Charging the plane singularities against one polar surface

For a reduced plane curve germ with local equation \(\phi(x,y)\), take the \(y\)-axis general. The plane polar formula is
\[
               I(\phi,\phi_y)=\mu(\phi)+\operatorname{mult}(\phi)-1 .
\]
For completeness take each parametrized branch of \(\phi_y=0\) with its multiplicity. Along it, differentiation gives \((\phi(x(t),y(t)))'=\phi_x x'\). Comparing orders in characteristic zero, then summing, gives \(I(\phi,\phi_y)=I(\phi_x,\phi_y)+I(x,\phi_y)\). The last term is the multiplicity minus one. The generality of the axis excludes a common component and makes \(I(x,\phi_y)\) finite. Since the left side is unchanged by multiplying \(\phi\) by a unit, so is \(\mu\). This is the usual plane polar lemma.

Choose a general constant direction \(v\) in the vector space underlying the plane \(H\). Cut \(F=0\) by its polar \(F_v=0\), of degree \(a-1\). The resulting curve cycle has degree \(a(a-1)\). Its part supported on the singular curves of \(F\) has degree \(M+D\). Indeed a general plane meets these curves at their general points, off isolated singularities, and Bertini gives no other singularities of \(f\). For clarity about the choice of polar, at such a point the fixed component multiplicity for a general \(v\) is the minimum order of a polar on the transverse branches. A general pair \((H,v\in H)\) realizes this minimum. Equivalently, choose \(v\) first, then take a general plane through its center. That plane avoids the finite intersections of the moving residual polar curve with the singular curves, since the center can be taken off \(F\). In its plane the local intersection is \(I(f,f_v)\) as computed above, by using an affine coordinate with center of projection \(v\) at infinity. Both generality conditions hold on the same dense open incidence of planes and centers.

The remaining polar cycle has degree \(a(a-1)-M-D\). On \(C\), a general polar has degree \(4(a-1)\), of which \(R\) is fixed by \(\alpha\). After removing \(\alpha\) the polar sections are base point free, since the normalized gradient is nowhere zero. Thus there are \(4(a-1)-R\) moving zeros counted with length, all in the smooth locus of \(F\). At each such zero, \(G\) on the smooth surface \(F\) cuts \(mC\). The remaining polar cycle has no common component with \(G\), since \(C\) is not a component of a general polar cut. Bézout gives
\[
       b\{a(a-1)-M-D\}\ \ge\ m\{4(a-1)-R\}.
\]
Using \(m=ab/4\) gives the second inequality of (3).

## 4. The ten cases and the extra plane-curve theorem

Each entry in the last two numerical columns is obtained by (4). For these ten pairs \(R(m-1)>(a-1)^3\), so every surviving lower surface must have a singular curve.

| Degrees | \(m\) | \(\ell\) | \(R\) | Minimum \(M\) | Maximum \(M\) | Outcome |
|---|---:|---:|---:|---:|---:|---|
| (4,7) | 7 | 5 | 7 | 5 | 6 | Already excluded by the quartic theorem |
| (6,26) | 39 | 3 | 13 | 19 | 18 | Impossible by (4) |
| (9,48) | 108 | 2 | 24 | 53 | 53 | Impossible by the double-point bound below |
| (10,28) | 70 | 2 | 28 | 67 | 69 | Remains |
| (12,18) | 54 | 2 | 36 | 97 | 107 | Remains |
| (17,220) | 935 | 1 | 55 | 233 | 232 | Impossible by (4) |
| (18,118) | 531 | 1 | 59 | 264 | 264 | Impossible by the double-point bound below |
| (19,84) | 399 | 1 | 63 | 297 | 298 | Remains |
| (20,67) | 335 | 1 | 67 | 331 | 334 | Remains |
| (22,50) | 275 | 1 | 75 | 404 | 411 | Remains |

For \((9,48)\), \(M=53\) and \(M+D\le54\). For \((18,118)\), \(M=264\) and \(M+D\le265.5\). Thus \(D=1\) in both cases. The general plane section has exactly one singular point, of multiplicity two. Completing the square in a variable of quadratic order two gives the analytic equation \(x^2+y^{M+1}=0\). It is an \(A_M\) point.

[Gusein-Zade and Nekhoroshev, Statement 1](https://arxiv.org/pdf/math/9906147#page=1) prove that an \(A_k\) point on a reduced complex plane curve of degree \(a\) satisfies
\[
      k\le (a-1)^2-\lfloor a/2\rfloor(\lfloor a/2\rfloor-1).
\]
The right side is 52 in degree 9 and 217 in degree 18. Both required singularities exceed it. The published proof uses the negative index of an intersection form. This is the additional non-elementary input for these two rows.

**A common consequence for the five remaining rows.** The same bound applies to the sum of the \(k\)'s if all singularities are double points. Indeed the negative-definite vanishing spaces in the proof of Statement 1 are realized in disjoint local neighborhoods on the same smooth affine double cover. Their orthogonal direct sum injects, since a vector mapping to zero has square zero. For \(a=10,12,19,20,22\) the respective bounds are \(61,91,252,271,331\), all below the required minima. Thus the general plane section must have a point of multiplicity at least three. Consequently the lower surface is singular to order at least three along some curve. For \((19,84)\) this leaves precisely one triple point on the general section with \(M=297\), since \(D\le2\). The corresponding curve of singularities is a line. Isolated singularities on the surface are still allowed.

## 5. Status and overlap

The homogeneous cycle formula, the constant-section transition, and the classical primitive arithmetic are already in the project. The relevant comparisons are [R-0077](https://github.com/markluxton1/STCI/blob/main/research/results/connected_normal_directions.md), [R-0182](https://github.com/markluxton1/STCI/blob/main/research/arguments/torus/normal_direction_contact_cost.md), the [primitive table in §10](https://github.com/markluxton1/STCI/blob/main/research/arguments/normal-geometry/curvilinear_genus_and_defects.md), and the [literature ledger](https://github.com/markluxton1/STCI/blob/main/research/literature/README.md#ellia). The repo also treats [equal-degree supported pencils](https://github.com/markluxton1/STCI/blob/main/research/arguments/carriers/pencil_milnor_budget.md) and [negative indices on normal surfaces](https://github.com/markluxton1/STCI/blob/main/research/arguments/carriers/milnor_negative_index_budget.md). The count here uses unequal degrees, and explicitly keeps the plane singularities of the lower carrier.

The assertions requiring further independent verification are the extension of the constant-direction obstruction to the last part in §1 and especially the two-sided count (3) in §3. The plane polar identity and the bound for \(A_k\) are classical inputs. I found no statement of the combined test or of the four resulting primitive exclusions in the sources checked. This is a proposed proof, with no priority claim. Passing the tests provides no example. In particular the five remaining rows are **primitive candidates** and all four new exclusions in the table are specific to primitive presentations. They do not rule out other presentations in the same degrees.
