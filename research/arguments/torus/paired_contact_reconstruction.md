# Reconstructing a normal direction from two contact divisors

**Scope.** Over an algebraically closed field of characteristic zero, fix the quartic \(C=[s^4:s^3t:st^3:t^4]\) and the balanced product normal frame of the [quadric–paired-secant comparison](paired_secant_resultants.md#balanced-directions-and-the-power-comparison). In \(E=C\times\mathbf P^1\) the two test sections are the diagonal and antidiagonal, of slopes \(u\) and \(-u\) in \(u=t/s\). Their respective ruling parameters record \(u\) and \(k=u^2\). The reconstruction concerns a single normal graph in the fixed frame; it does not reconstruct an entire primary algebra or produce global homogeneous equations. Weighted exceptional cycles and resultant divisors require their separate comparisons below.

## Exact reconstruction on the marked curve

Take a degree-\(d\ge0\) morphism \(\gamma=[A:B]\) to the direction line, with coprime homogeneous binary forms of degree \(d\). Its graph is a Cartier divisor of bidegree \((d,1)\). If it equals one of the two test sections, that full component of contact already identifies the map; otherwise define the finite contact divisors
\[
 \Theta_Q=\operatorname{div}(f),\quad \Theta_K=\operatorname{div}(g),\qquad
 f=sB-tA,\quad g=sB+tA.
\]
Their degrees are \(d+1\). Off the endpoints they cannot share a zero, because a common zero there would force \(A=B=0\). At either endpoint of shared contact the minimum of their vanishing orders equals one, by coprimality and the simple zero of their appropriate difference or sum.

Let \(Y=\sigma_Q\cup\sigma_K\); the two sections meet transversely at the two endpoints. The restriction sequence for the graph equation has kernel \(\mathcal O_E(d-2,-1)\) because \(Y\) has class \((2,2)\). Projective-line cohomology and the Künneth formula (see [Stacks, Tags 01XS](https://stacks.math.columbia.edu/tag/01XS) and [0BEC](https://stacks.math.columbia.edu/tag/0BEC)) give its vanishing in every cohomological degree. Consequently
\[
 H^0(E,\mathcal O_E(d,1))\xrightarrow{\sim}H^0(Y,\mathcal O_Y(d,1)).
\]
The full Cartier intersection on \(Y\) determines the restriction of the graph equation up to a global unit, and all global units on the proper connected reduced \(Y\) are constant. Thus this **full intersection on the nodal union**, including the common trivializations at its two nodes, determines the graph in all degrees. The separated divisors on the two copies of \(C\) forget one relative scalar.

### Two node equations and the complete scalar test

For arbitrary given effective divisors of the same positive degree \(d+1\), take any nonzero defining forms \(f,g\), now independent up to scalars. A graph has those divisors precisely for one of the ratios \(\lambda\in\mathbf G_m\) satisfying
\[
 \lambda g(1,0)=f(1,0),\qquad
 \lambda g(0,1)=-f(0,1)
\]
and the coprimality test for the binary pair
\[
 \boxed{A=(\lambda g-f)/(2t),\qquad B=(\lambda g+f)/(2s).}\tag{1}
\]
The node equations make the quotients polynomials of degree \(d\), including degree zero; substitution proves sufficiency and the contact expressions prove necessity. A common factor cannot be canceled if one wants the specified divisors and their full weights. Distinct admissible ratios give distinct morphisms, since the first contact form is kept fixed and nonzero.

- **At least one endpoint free.** At a realizable free endpoint both forms are nonzero. Its comparison fixes \(\lambda\); check the other equation and coprimality. In particular, compatible data of this kind determine exactly one graph. The definition includes cases of no endpoint contacts or only one shared endpoint contact.
- **Both endpoints contacts.** The node equations impose no scalar restriction. Existence requires no common zero off the endpoints and minimum order exactly one at each endpoint. At each node where both orders equal one, the leading term of the numerator divided in (1) can cancel for at most one nonzero value of \(\lambda\); discard that value, because there \(A\) and \(B\) would both vanish. When one of the orders is greater than one and the other exactly one, no such cancellation can occur. Thus for realizable data the admissible ratios form \(\mathbf G_m\) minus at most two points. For instance \(\gamma(u)=cu\), \(c\ne0,\pm1\), gives both divisors \([0]+[\infty]\).

At a shared node the leading coefficients on the two branches in a common local trivialization suffice to compare the separated equations. Their ratio is retained by the ideal of the full Cartier intersection: any local unit changing a generator restricts to the same nonzero constant at both branches. The compatibility is the ordinary gluing of a function on a node (see [Stacks, Tag 0C1J](https://stacks.math.columbia.edu/tag/0C1J)). Thus one such ratio at either node resolves the remaining scale in the two-contact case. If only the multiple Cartier intersection \(n\Gamma\cap Y\) with \(n>0\) is given, its separated orders multiply by \(n\), and at a node it retains the **\(n\)th power** of that leading-coefficient ratio. The unweighted reconstruction does not assert unique recovery from weighted gluing alone. For a divisor of general bidegree \((d,h)\), the restriction kernel is \(H^0(E,\mathcal O_E(d-2,h-2))\), possibly nonzero (in particular for \(d,h\ge2\)); the graph argument does not extend automatically to several directions.

## What projection to the secant base forgets

For \(\rho(u)=u^2\), a divisor on \(C\) pushes to a divisor whose coefficient at a nonbranch value is the sum of weights of the two square roots. Coefficients at \(0,\infty\) are unchanged, not doubled, by pushforward. Its defining form is the norm; see the [norm comparison](paired_secant_resultants.md#balanced-directions-and-the-power-comparison).

### Generic sign counts for compatible contact data

Assume no endpoints in either contact divisor, and let \(\alpha_i\), \(\beta_i\), \(1\le i\le d+1\), be the roots of their two finite monic forms on \(s=1\). After homogenizing, the second node equation forces \(\lambda=-1\). The first is then exactly
\[
 \prod_i\beta_i=-\prod_i\alpha_i .\tag{2}
\]
Conversely (2) gives the necessary scale, and disjointness of roots ensures coprimality. Keep \(\Theta_Q\) unprojected, assume the \(d+1\) projected cubic marks are simple, distinct and avoid the projected quadric marks, and suppose the data admit a graph. Every sign choice for the square roots of the cubic marks avoids common roots; the two products in (2) permit exactly half of the \(2^{d+1}\) choices since flipping one sign changes the product. These give \(2^d\) distinct maps in the fixed frame. The disjoint-projected-contact regime is vacuous for \(d=0\): a constant direction has opposite contacts on the same secant, and its unprojected quadric contact alone determines it. If **both** contact divisors are projected with \(d\ge1\) and all \(2d+2\) projected marks mutually distinct, simple, off the endpoints and compatible, the same argument gives \(2^{2d+1}\) distinct maps. These are counts for those compatible data, not for arbitrary prescribed divisors; they precede any quotient by reparametrization.

For example, in degree one swapping the two factors of \(E\) sends a Möbius graph to its inverse, fixes the diagonal pointwise and negates the parameter of the antidiagonal. Squaring erases that sign. The two maps

| Normal map | Quadric contacts | Cubic contacts | Projected cubic contacts |
|---|---|---|---|
| \(\gamma(u)=6/u-5\) | \(1,-6\) | \(2,3\) | \(4,9\) |
| \(\gamma^{-1}(u)=6/(u+5)\) | \(1,-6\) | \(-2,-3\) | \(4,9\) |

are distinct but give the same retained contact data (the table follows by solving the two coincidence equations). In degree two the data \(\Theta_Q=\{1,4,9\}\), projected cubic contacts \(\{4,9,36\}\) admit four graph reconstructions: choose signs on \(2,3,6\) with product \(-36\). There is no nontrivial symmetry of the quadric triple of the form \(u\mapsto cu\) or \(u\mapsto c/u\) (a dilation preserving it must be the identity, and an inversion exchanging two entries would require their product equal the square of the fixed entry). Thus the ambiguity need not arise from such a symmetry.

### Repeated roots, branch points and a trace retaining the labels

For every nonbranch mark of weight \(b\) in the projected divisor, distribute \(i,b-i\) over the two preimages for \(0\le i\le b\). Copy endpoint weights unchanged. Disallow shared contacts off the endpoints and use (1), including its exceptional scalar families. This lists the full fiber of the graph contact data under projection; it is not restricted to distinct reduced roots.

One additional scalar can distinguish the two local lengths when the full finite intersection algebra is available. Over each nonbranch base value \(k=a^2\) take its **entire finite primary summand** of the residual intersection algebra, not just the reduced or scheme-theoretic fiber obtained by setting the base coordinate equal to \(a^2\). The two support points have underlying curve coordinates \(u=a,-a\); one may use the ruling-chart coordinate \(x/z\) near these points (well-defined because \(z\ne0\) there) as the lifted \(u\). If their lengths are \(\ell_a,\ell_{-a}\), multiplication by that coordinate has trace
\[
 a(\ell_a-\ell_{-a})
\]
since on each local Artin summand it is the indicated scalar plus a nilpotent. The resultant gives the sum of the lengths, so this trace recovers both lengths in characteristic zero. The full primary summand retains infinitesimal thickness in the base direction; its length need not equal that of the specialized base fiber. The statement recovers the distributed length divisor, not the Artin algebras themselves.

## Reading the two resultants of a singleton CI

Under the hypotheses of the [paired resultant comparison](paired_secant_resultants.md#comparing-the-actual-intersection-cycles-before-pushforward), suppose \(n=m-rj>0\) and the horizontal exceptional cycle is \(n\Gamma\) for one graph. Suppose both residual resultants are nonzero. Write \(P'\) for the two endpoint points of the secant base and denote the unprojected and adjusted projected length divisors by
\[
 X=\operatorname{div}(R_Q)=V+n\Theta_Q,\qquad
 Y_K=\operatorname{div}(R_K)-(2m-rj)P'=\rho_*(V+n\Theta_K).
\]
The common vertical divisor \(V\) is actual intersection multiplicity on exceptional fibers. It is not a common-gradient gcd in a normal row.

Given \(X,Y_K,n\), enumerate all effective \(\Theta_Q\) of degree \(d+1\) with \(n\Theta_Q\le X\); if \(d\) is unknown, include **all nonnegative degrees** allowed by \(\deg X\). For each take \(V=X-n\Theta_Q\), and lift the projected candidate \((Y_K-\rho_*V)/n\) by the root-distribution procedure, provided it is effective and integral of the correct degree. Apply (1) to each lift. This enumerates the solutions of the two stated divisor identities in one-graph form; scalar families can remain, and additional actual CI and endpoint conditions still apply. In contrast, the adjusted resultant ratio records only
\[
 \frac{Y_K-\rho_* X}{n}=\rho_*\Theta_K-\rho_*\Theta_Q.
\]
All common projected divisor factors cancel. If the two contact projections agree, disjointness away from the endpoints implies that \(\Theta_K\) is the reflection of \(\Theta_Q\) with the same weights: a nonbranch fiber having positive weight cannot contain quadric contacts on both preimages, as there would then be no place for the cubic weights. The endpoint weights are equal by projection. The map \(\gamma(-u)\) consequently has the same two unprojected divisors. If at least one endpoint is free, uniqueness gives \(\gamma(-u)=\gamma(u)\). Conversely an even map with finite contacts has equal projected contacts by the two coincidence equations. No converse implication of evenness from a constant quotient is asserted when both endpoints are contacts (e.g. \(\gamma=cu\) above).

## The actual quartic–quintic control

For the [known proper pair R-0089](../../results/quartic_quintic_nonzero_first_moment.md), put \(Q=xy-zw\), \(H=z^2y-x^3\), \(J=y^3-xw^2\), \(K=zy^2-x^2w\), and take
\[
 F=zH-wJ+Q(xy+zw),\qquad G=(x^2+yw)H+(y^2+zx)J.
\]
In characteristic zero its entire cycle is \(3[C_+]+2[C_-]\), with \(C_\pm=[s^4:s^3t:st^3:\pm t^4]\). The weighted ideal fiber is independently determined in [R-0147](../../results/quartic_quintic_ideal_fiber.md). We calculate the two test directions and resultants on the heavier \(C_+\), not the singleton formulas for the whole pair. In the first chart \(z=1,x=u\) use \(U=H,W_0=uH+2Q\) for the balanced linear normal coordinates. Reducing modulo \(I_{C_+}^2\) gives
\[
 J=u^5 W_0,\quad F=(1-u^5)(U+u^4W_0),\quad
 G=u^2(1+u^5)(U+u^4W_0).
\]
For example substitute \(y=u^3+H,w=u^4+uH-Q\) and discard quadratic normal terms. The generic kernel is \([U:W_0]=[u^4:-1]\), so \(\gamma(u)=-1/u^4\), a degree-four graph (use \([t^4:-s^4]\) globally). The quadric and cubic directions are \(u,-u\) respectively, giving the five fifth roots of \(-1\) and the five fifth roots of \(1\) as their contact divisors. There are no endpoint contacts and each secant of the common projected set contains one of each kind. Keeping \(\Theta_Q\) and the projected cubic contacts uniquely determines the cubic labels: off endpoints a quadric contact cannot be a cubic contact, so take the opposite square root. Then (1) recovers the map. Keeping just the quotient of the projected contact forms loses all five locations because those factors cancel.

The residual resultants agree with these contacts on the punctured parameter line. On the quadric ruling \([z:y]\) put \(x=uz,w=uy\); dividing by \(y-u^3z\) in both rows yields
\[
 z^3-u y^3,\qquad (uz^2+y^2)^2.
\]
Their binary resultant is \(R_Q(u)\doteq(1+u^5)^2\): for generic \(u\ne0\) the roots of the first in \(z=1\) are \(y^3=1/u\), and the product of \(u+y^2\) over them is \(u^3+u^{-2}\); the leading-coefficient fourth power cancels the denominator after squaring. Its total degree is 10, the residual intersection of the degree-4 and degree-5 restrictions after one copy of \(C_+\) is removed. Thus there is no additional endpoint weight in \(R_Q\).

On the normalized secant ruling \([Z_0:X_0]\), substituting \([z:x:y:w]=[Z_0:X_0:kX_0:k^2Z_0]\) and dividing both rows by \(X_0^2-kZ_0^2\) yields
\[
 (k^2X_0-Z_0)(X_0-k^3Z_0),\qquad (k^5-1)X_0^3.
\]
The cubic row is a monomial in the fiber variable, so the resultant is \(R_K(k)\doteq k^9(k^5-1)^2\). Its global degree is \((4H_T-\widehat C)(5H_T-\widehat C)=28\) by the ruled-surface classes; hence there are nine additional zeros at infinity (the affine expression has degree 19). After removing the two actual weight-nine endpoint factors, its quotient by \(\operatorname{Nm}(R_Q)\) is constant. These calculations use the displayed equations, not the singleton endpoint correction. The normal horizontal weight on the heavier branch at its generic point is \(3-1=2\), explaining the exponent two on the five nonendpoint roots. Using the singleton weight \(ab/4-1=4\), or applying its endpoint formula to this two-support pair, would be incorrect. This control checks contact reconstruction and cancellation of projected factors without asserting a singleton realization or arbitrary reconstruction of embedded primary structures.
