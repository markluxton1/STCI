# A lower bound on the order of every mate of a line scroll

This provisional argument continues ruled.md. It uses its one-section reduction, the elementary Plücker contact estimate, and the exclusion of an order-one mate. Work over an algebraically closed field of characteristic zero. The only extra project inputs are the balanced conormal coordinates and the zero-direction case of R-0077, cited below.

**Claim.** If the fixed quartic is cut out set-theoretically on an integral line-ruled surface of degree \(4r\), every actual mate of degree \(b\) has generic order \(q\ge r\). Thus \(b\ge 3r\), and both surfaces are generically singular along the curve since \(r\ge2\).

## Projecting the sheets to a common plane

Work along an open subset of \(C\), removing ramification, exceptional coincidences of ruling lines, and special points of the Wronskian. Pass to a common finite splitting field of the ruling sheets. Choose a general affine projection to a plane. The projection of \(C\) is a graph generically, and for each of the \(r\) ruling sheets the line and curve directions project independently. At a general point, any two distinct ruling directions project to distinct directions. We impose these finitely many open conditions simultaneously. Choose the projection direction also outside the order-\(q\) normal tangent cone of the mate. Denote a local parameter transverse to the image of \(C\) in the plane by \(u\), and a height over the plane by \(z\), shifted to vanish along \(C\).

Each ruled sheet is then a formal height graph \(z=f_i\) with \(f_i\in uK[[u]]\), for \(K\) a suitable finite extension of the generic parameter field. This follows from the inverse function theorem on the incidence parametrization using the base parameter and a line parameter. Those line parameters vanish just to order one in \(u\). The actual homogeneous restriction to every ruling is a nonzero scalar times the \(b\)-th power of that parameter. After Weierstrass preparation the mate therefore gives a monic polynomial \(P(z)\) of degree \(q\) over \(K[[u]]\), with
\[
 v_u P(f_i)=b .
\]

For \(i\ne j\), put \(h_{ij}=v_u(f_i-f_j)\). This is precisely the order of the Plücker incidence determinant for the lines \(L_i(t)\) and \(L_j(t+\delta)\) at \(\delta=0\). Indeed their projected crossing has \(u\) of order exactly one in \(\delta\), since the two projected line directions and the projected curve tangent are pairwise distinct. The incidence determinant is the height difference there times a unit, as seen by taking lifts of the crossing and the two direction vectors as frames. Evaluation at this crossing preserves the exact order as the leading coefficient is nonzero at a general point. This reasoning can equally be done in completed local parameters at a general closed point.

It follows from ruled.md that
\[
 1\le h_{ij}\le5,\qquad
 \#\{j\ne i:h_{ij}\ge3\}\le 1.                                      \tag{1}
\]
Order at least two means that the two ruling sheets have the same normal direction in the normal plane of \(C\).

## Divided differences and the small list

Assume \(r>q\). The case \(q=1\) is excluded in ruled.md. On every subset \(J\) of \(q+1\) distinct sheets, the coefficient of \(z^q\) in the interpolation formula gives
\[
 1=\sum_{i\in J}\frac{P(f_i)}{\prod_{j\in J\setminus\{i\}}(f_i-f_j)}.
\]
For some \(i\) the summand must have valuation at most zero. Thus
\[
 3q\le b\le\max_{i\in J}\sum_{j\in J\setminus\{i\}}h_{ij}
 \le 5+2(q-1)=2q+3 .                                             \tag{2}
\]
The first inequality is restriction to the quadric, since its equation cannot divide a mate. In particular \(q\le3\).

The pairs with \(h_{ij}\ge3\) form a matching by (1), and at least one pair exists by (2). The Galois group of the normal closure of the ruling cover acts transitively on the sheets and respects the matching. Therefore every sheet has a unique partner, all partner orders coincide, and \(r\) is even. If \(r>2q\), choose \(q+1\) sheets with no two partners, contradicting (2). We have reduced to
\[
 (r,q,b)=(4,2,6),(4,2,7),(4,3,9),(6,3,9).
\]

In each case the ruling sheets have one common normal direction.
For \(b=3q\), the exceptional direction degree of
[STCI-R-0077](https://github.com/markluxton1/STCI/blob/1132587e7c8522d30556664d9b88dfd2c5e3aec1/research/results/connected_normal_directions.md)
is \(3r(b-3q)=0\). Every ruling sheet determines a direction of the strict intersection, because restriction of the mate to its ruling has order \(b>q\). The theorem therefore gives a single direction, constant in the balanced frame. For \((4,2,7)\), take any partner pair and either one of the remaining sheets. The upper bound in (2) must be attained as \(5+2\). The partner pair has the same normal direction and the third sheet must share it. Applying this to both remaining sheets gives the claim, without constancy in the balanced frame.

In the cases \(b=3q\), partner contact is at least four, by (2). In the other case it is five.

## A differential test on the ruling parameters

Fix the original affine parameter \(x\) of \(C\), and write \(U=(1,x,x^3,x^4)\). In the normal quotient modulo \(U,U'\) take the common direction
\(N=(0,0,1,H(x))\), with the remaining direction \(N=(0,0,0,1)\) treated separately. The direction is rational in \(x\) by Galois invariance. The second vector of each ruling can be normalized uniquely modulo \(U\) as
\[
 N+v_i U' .
\]
The \(v_i\)'s are distinct, conjugate functions of degree \(r\) over \(k(x)\), in the sense that their common minimal polynomial has degree \(r\).

Put \(A=3x\), \(K=6x^2-3xH\), \(L=4x-H\), \(h=H'\). If \(K=0\) the plane is osculating and (1)'s proof forbids any partner. Hence \(K\ne0\). For partner functions \(v,w\), the incidence determinant at \(x,x+\delta\), divided by a constant sign and \(\delta^2\), is
\[
 \begin{aligned}
 &(v\delta(A+\delta)-1)
   \left(\frac{H(x+\delta)-H(x)}{\delta}
           +(2K+3L\delta+4\delta^2)\,w(x+\delta)\right)\\
 &\qquad +\left(w(x+\delta)-v\left[1+(2A\delta+3\delta^2)w(x+\delta)\right]\right)
 (K+L\delta+\delta^2).
 \end{aligned}                                                     \tag{3}
\]
Indeed in the three affine direction coordinates with basis \(U',N,(0,0,0,1)\) the first direction is \((v,1,0)\) and the chord divided by \(\delta\) is \((1,A\delta+\delta^2,K\delta+L\delta^2+\delta^3)\). Differentiating the unscaled chord gives the new curve tangent in the same basis.

The constant term and linear term of (3) vanish. They give
\[
 v+w=-h/K,\qquad
 K w'=-H''/2+(Ah-L)v-2Lw .
\]
The corresponding second equation with \(v,w\) interchanged holds as well, since the incidence order is symmetric. Thus for \(z=(v-w)/2\ne0\),
\[
 \frac{z'}{z}=-\frac{Ah+L}{K}.                                    \tag{4}
\]
When the common direction is constant in the balanced frame, \(H=3x/2+\theta\) for some scalar \(\theta\). These are the coordinates in [the balanced triple calculation, §5](https://github.com/markluxton1/STCI/blob/1132587e7c8522d30556664d9b88dfd2c5e3aec1/research/arguments/normal-geometry/quartic_pair_obstruction.md). In fact the two balanced affine normal coordinates are \(X_2-x^3\) and \(X_3-x^4-\frac32x(X_2-x^3)\). Equation (4) becomes
\[
 z'/z=-1/(3x)-13/(3(x-2\theta)).
\]
Consequently \(z^3 x(x-2\theta)^{13}\) is constant. The constants of the finite algebraic differential extension of \(k(x)\) are \(k\). The same calculation includes \(\theta=0\). Since \(v+w\in k(x)\), this forces \([k(x,v):k(x)]\le3\), contrary to \(r\ge4\).

For \(N=(0,0,0,1)\), take the basis \(U',N,(0,0,1,0)\) instead. The chord divided by \(\delta\) now has entries \((1,6x^2\delta+4x\delta^2+\delta^3,3x\delta+\delta^2)\). The identical constant and linear comparisons use \(h=0,K=3x,L=1,A=6x^2\) and give \(v+w=0\), \(z'/z=-1/(3x)\). This case is also excluded.

In the remaining case \((4,2,7)\), contact five makes the quadratic coefficient of (3) zero. All terms are affine-linear in \(v,w,w',w''\) except for the mixed term \((AL-K)vw=6x^2vw\). To check this directly, the coefficient of \(v w(x+\delta)\) in (3) is
\[
 \delta(A+\delta)(2K+3L\delta+4\delta^2)
 -(2A\delta+3\delta^2)(K+L\delta+\delta^2)
 =6x^2\delta^2+6x\delta^3+\delta^4.
\]
The sum equation and (4) express \(w,w',w''\) as affine-linear functions of \(v\) over \(k(x)\). Substitution gives a polynomial equation in \(v\) of degree two with nonzero leading coefficient \(-6x^2\). This contradicts degree four. All cases of \(r>q\) have now been excluded.

## What the contact test leaves

The proof applies to an actual line-ruled factor, with no smoothness imposed on its companion. The argument has used interpolation on \(q+1\) sheets. Once \(r\le q\), a degree-\(q\) polynomial may interpolate arbitrarily prescribed values on those \(r\) sheets over the generic fraction field. The missing condition is its simultaneous homogeneous realization and the endpoint behavior. No such realization is asserted.
