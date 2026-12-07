# Finite exceptional jets and the endpoint flag model

The curve blow-up reads contact over the generic supporting curve. The coordinate-stratum model distinguishes the two endpoints, the supporting quadric, and old boundary curves that intersect the next exceptional divisor. Neither requires normal carriers.

## Finite exceptional-support test

Let two Cartier divisors of degrees \(a,b\) in \(\mathbf P^3\) meet properly, containing a smooth integral curve \(C\) of degree \(c\). Blow up \(C\) with exceptional divisor \(E\), and write \(W\) for the proper intersection of the strict transforms. Let \(p,q\) be their original normal orders. Put \(n=\lfloor ab/c\rfloor-pq\). For a component of \(W\cap E\) dominating \(C\), weight its local length by its generic degree over \(C\), and add.

If \(n\ge1\), the horizontal length of \(W\cap nE\) is exactly \(m_C-pq\), where \(m_C\) is the original generic multiplicity of \(C\). In particular, when \(c\mid ab\), sole support is equivalent to this length being \(n\). A zero budget already gives \(m_C=pq\); if \(c\nmid ab\), sole support is impossible.

Indeed, the pushforward of the strict intersection cycle is the original cycle minus \(pq[C]\). Intersecting with the pullback hyperplane leaves weighted degree \(ab-cpq\). Exceptional fibers have degree zero; a horizontal curve of degree \(d\) over \(C\) spends \(cd\) per unit of multiplicity, and curves outside \(E\) spend positive degree. Every Artinian block at a horizontal generic point has length at most \(n\), so the \(n\)-th power of the exceptional parameter kills it. This also computes the residual degree downstairs as \(ab-c(pq+h_n)\), where \(h_n\) is the weighted length. For smaller \(j\), replacing \(h_n\) by \(h_j\) gives an upper bound for the residual degree, not equality in general.

For a local equation \(e\) of \(E\), the \(j\)-th layer is presented on \(E\) by
\[
e^j\mathcal O_W/e^{j+1}\mathcal O_W
\simeq \mathcal O_E/(((I_W:e^j)+(e))/(e))\otimes\mathcal O_E(-jE).
\]
The pairs on \(nE\) must come from the two global strict-transform section spaces. In the mixed sextic case \(n=7\), and the first strict equation is linear with nonzero derivative in the direction coordinate at the common generic root. Eliminating it makes the test the vanishing of the first seven coefficients of the second equation in the exceptional parameter. This is a finite incidence reformulation, not an emptiness proof. Compare the established [residual test on reduced \(E\)](../../results/connected_normal_directions.md) and [nef degree bound](../../results/sole_support_blowup_inequality.md).

## What the coordinate flags change

Use coordinates \([z:x:y:w]\) and resolve the six ratios by blowing up the coordinate points then the strict coordinate lines. Along the lifted quartic at \(p_0\), use \(t=x/z,\ Y=y/x,\ S=w/y\). A translated quartic \([1:t:Ut^3:Vt^4]\) has \(Y=Ut^2,\ S=(V/U)t\). The reversed chart gives \(\widehat U=V^2/U^3,\ \widehat V=V^3/U^4\), retaining \(\kappa=V/U=\widehat V/\widehat U\), and \(w/z=tYS\). The first jet of \(S\) reads the quadric parameter; the second jet of \(Y\) separates marks within it. The endpoint jets of a collision are not independent, since \(\widehat U=\kappa^2/U\).

For the fixed curve put \(A=Y-t^2,\ B=S-t\). The original normals \(u=y/z-t^3,\ v=w/z-t^4\) become
\[
u=tA,\qquad v=t^2A+t^3B+tAB.
\]
The normal determinant loses four degrees at each endpoint, leaving total normal degree six. The normal line inside the strict supporting quadric has degree four: the original self-intersection is six, each point blow-up subtracts one, and the tangent line centers are Cartier on the strict quadric. The other normal line has degree two, and the extension of \(\mathcal O(2)\) by \(\mathcal O(4)\) splits. Thus the lifted normal bundle is \(\mathcal O(4)\oplus\mathcal O(2)\).

## Boundary correction

On the dictionary threefold let \(h_F,h_G\) be the strict surface degrees on the lifted \(C\). For degree \(a\), start at \(4a\) and subtract each endpoint multiplicity and twice the generic order along each tangent coordinate line. The factor two is the contact of the point-blown-up \(C\) with the strict tangent line: its ideal restricts as \((t^2,t^3)\). The other coordinate centers do not meet the lifted curve.

Blow up this lifted \(C\). For sole support downstairs, write \(\Xi\) for the intersection with the new exceptional divisor coming from the strict transforms of old boundary curves outside it. The strict-intersection product is \(qh_F+ph_G-6pq\) on this divisor. The horizontal part can supply at most \(4(ab/4-pq)\); new vertical fibers contribute negatively. Thus
\[
\Xi\ge qh_F+ph_G-6pq-4(ab/4-pq).
\]
Replacing \(7\) by \(4\) in the original bound without \(\Xi\) is not valid.

In [R-0089](../../results/quartic_quintic_nonzero_first_moment.md), \(F\) is smooth in the \(y\)-direction at \(p_0\), and \(G|_F\) is a unit times \((w-x^4)^3(w+x^4)^2\). The strict \(F\) has \(Y=t^2\) times a unit at the generic point of \(t=Y=0\). Thus \(w\) has order three there, giving order fifteen for \(G|_F\) before dividing by the point-exceptional factor \(t^3\). The resulting coefficient is twelve; neither carrier contains the tangent coordinate line generically. The reversed chart gives another twelve. These fibers are detected by \([w:y]\) and \([z:x]\) respectively and are both missed by \([z:w]\).

On blowing up the lifted \(C_+\), each old fiber contributes twelve to the exterior term, and the other translated branch contributes weight two at each end; the total exterior term is \(28\). Here \(h_F=h_G=14\) and \(p=q=1\), so the total exceptional degree is \(22\), leaving degree \(-6\) for the cycle inside the new exceptional divisor. This check distinguishes the horizontal residual of the curve blow-up from boundary contributions created earlier.

## Scope of the next comparison

The finite test asks for the image of global sections on an exceptional thickening; the degree bound does not describe that image. Compare the first failing coefficients for the **same actual** lifts on the common refinement with the existing [sextic cubic and slice test](../carriers/sextic_cubic_compatibility.md). Matching the lengths of two cuts does not identify their multiplication maps or certify a lift. For nonnormal carriers [the full conductor criterion](../../results/fixed_carrier_conductor_criterion.md) remains a separate test; exceptional directions do not determine the conductor.
