# The vertical multiplicities of a line scroll

Provisional argument for independent verification. Notation is as in ruled.md, with \(F\) integral line-ruled of degree \(4r\), the normalized ruling curve \(B\), projection \(x:B\to C\) of degree \(r\), incidence \(S\) and marked section \(D_x\). The map of \(S\) into projective space is birational onto \(F=0\). Its general ruling meets \(C\) transversely at just the marked point. The mate \(G\) has degree \(b\) and order \(q\). Let \(H\) be the pullback of a hyperplane. The section has normal bundle of degree \(4r\), by the torsion calculation \(bD_x\sim bH\) and \(H\cdot D_x=4r\).

## Tangencies of the incidence map

Write
\[
 \mathcal I_C\mathcal O_S=\mathcal O_S(-D_x)\mathcal I_Z .
\]
The residual \(Z\) is finite as the marked section is generically transverse and there are no other inverse points. At any point of \(Z\), two generators of the ideal of the smooth curve pull back, after dividing by the marked section, to a regular sequence on the smooth surface. Thus \(Z\) is a local complete intersection. At a point \(z\in Z\) write
\[
 h_z=\operatorname{length}\mathcal O_{Z,z},\qquad
 g_z=\operatorname{length}\mathcal O_{Z\cap D_x,z}.
\]
Here \(z\) also denotes the point of \(B\) below it. If a local equation of \(D_x\) is \(u\) and the divided generators are \(a,c\), then \(g_z\) is the minimum of the two orders on \(u=0\).

The latter orders are precisely the simultaneous zeros of the normal derivative
\[
 N_{D_x/S}\longrightarrow x^* N_{C/\mathbf P^3}\simeq (x^*\mathcal O(7))^2 .
\]
Removing those zeros gives the direction map \(\psi:B\to\mathbf P^1\) in the balanced normal frame. Therefore
\[
 \sum_z g_z=3r-\deg\psi^*\mathcal O(1).
\]
The points of \(Z\) are exactly the rulings tangent to \(C\) at their marked point, including endpoint tangencies. The quoted splitting is [STCI-R-0020](https://github.com/markluxton1/STCI/blob/1132587e7c8522d30556664d9b88dfd2c5e3aec1/research/results/quartic_conormal_characteristic_jump.md).

## The pullback to the first blowup

Blow up \(Z\) on \(S\), with map \(\pi:Y\to S\) and exceptional Cartier divisor \(V\). The universal property supplies a proper birational map from \(Y\) to the strict transform \(X'\) of the scroll on \(\operatorname{Bl}_C\mathbf P^3\). The exceptional divisor \(E\) of the latter space pulls back to \(\pi^*D_x+V\). Over each \(z\) the reduced exceptional fiber maps isomorphically to \(E_{x(z)}\). Indeed the ratios of the two regular sequence generators give the same two homogeneous coordinates on either side. This uses the actual residual ideal. See [the blowup property](https://stacks.math.columbia.edu/tag/0806).

At the generic point of that fiber the coefficients in the Cartier cycles of \(V\) and \(\pi^*D_x\) are \(h_z,g_z\) respectively. To see this without any smoothness assumption on \(Y\), on a chart with generic ratio \(\lambda\) the equation is \(c-\lambda a=0\). Setting \(a=0\) leaves the original length \(h_z\) over \(k(\lambda)\). Setting \(u=0\) leaves the order of the generic combination, namely \(g_z\). The chart equation follows directly from regularity of \(a,c\), or from the Rees algebra of a two-element regular sequence.

The strict cut \(X'\cap E\) thus has horizontal cycle \((x,\psi)_*[B]\). Each vertical fiber over \(P\in C\) has multiplicity
\[
 f_P=\sum_{x(z)=P}(h_z+g_z).
\]
The strict cut has class \((9r,r)\) by the first blowup formula and \(\operatorname{ord}_C F=r\). Its total vertical coefficient is \(9r-\deg\psi^*\mathcal O(1)\), so
\[
 \sum_z h_z=6r.
\]
In particular the ruled surface must have some tangent rulings.

On \(Y\) the strict mate cuts the effective Cartier divisor
\[
 b\pi^*D_x-q(\pi^*D_x+V).
\]
Its vertical coefficient over \(z\) is consequently
\[
 (b-q)g_z-qh_z\ge0 .                                               \tag{1}
\]
These are coefficients of actual Cartier cycles on a possibly singular blowup. The proof does not identify them with each individual valuation on the normalization. By projection of Cartier intersections, the vertical coefficient of the strict intersection over \(P\) is the sum of (1) over \(x(z)=P\). In particular if there is no common vertical component every inequality is an equality.

## Integral full exceptional cut

Suppose the scheme cut out by both symbols on \(E\) is integral of class \((d,e)\). Then [STCI-R-0153](https://github.com/markluxton1/STCI/blob/1132587e7c8522d30556664d9b88dfd2c5e3aec1/research/results/integral_exceptional_cut.md) gives \(q=r=e\), with strict length \(n=b-e\), and the horizontal cycle of the scroll is exactly that integral curve. In particular \(\deg\psi^*\mathcal O(1)=d\). There is no common vertical component. Therefore
\[
 n g_z=e h_z,\qquad
 f_P=\frac{b}{e}\sum_{x(z)=P} g_z,\qquad
 3e-d=\sum g_z=\frac{6e^2}{b-e}.
\]
In particular \(g_z\) must be divisible by \(e/\gcd(e,b)\) at every tangent. For unequal degrees, if the line scroll is the smaller carrier, then \(b>4e\) and each tangent must have \(h_z>3g_z\). Thus arbitrary singularity of a small strict carrier cannot be used as a substitute for the needed local tangencies. A construction must solve an explicit contact requirement at every such fiber on the same ruling family.

This is a geometric realization test for the specified ruled sector. No hypothesis about the singularities of either surface elsewhere is made. The total comparison is compatible with R-0077. Its extra information comprises the per-ruling local lengths and their geometric meaning.

## A contact obstruction on a ruling with zero vertical coefficient

Assume at one tangent ruling \(z\) that (1) is an equality. Write \(h=h_z\), \(g=g_z\), \(n=b-q\), so \(ng=qh\). We prove
\[
 \boxed{\ h\le 2g\quad\text{at an ordinary point of }C,\qquad
          h\le3g\quad\text{at }0,\infty.\ }                       \tag{2}
\]
In fact the entire argument applies to this one tangent on an actual single-section scroll. It does not require the full exceptional scheme to be integral.

Let \(t\) be a uniformizer of the ruling curve at \(z\), and let \(x=x(t)\) specialize to \(x_0\) on the finite parameter chart, reversing the four coordinates at infinity. At a tangent the line admits the expression
\[
 U(x)+u V(t),\quad U(x)=(1,x,x^3,x^4),\qquad
 V=(0,1,3x^2+\alpha,4x^3+\beta)
\]
with \(\alpha,\beta\) vanishing at zero. The mate restriction is the polynomial identity
\[
 G(U(x)+uV)=c(t)u^b,\qquad c(t)=G(V)\in k[[t]]^\times.          \tag{3}
\]
Indeed the point at infinity of this affine line is distinct from its unique mark, also at specialization. Write \(s=v(x-x_0)\) for the valuation in \(t\). The divided residual generators of the marked ideal are
\[
 P=\alpha-3xu-u^2,\qquad Q=\beta-6x^2u-4xu^2-u^3 .
\]
Consequently \(g=\min(v\alpha,v\beta)\) and \(h=\operatorname{length}k[[t,u]]/(P,Q)\). Use the actual polynomial expansion
\[
 G(1,X,X^3+Y,X^4+Z)=\sum_{i+j\ge q} C_{ij}(X)Y^i Z^j .
\]
The absence of lower terms is global along the affine quartic since the coefficients are polynomials and the generic order is \(q\). Substituting in (3) gives
\[
 c(t)u^n=\sum_{i+j\ge q} C_{ij}(x+u)\,u^{i+j-q}P^iQ^j .        \tag{4}
\]

### Endpoint

Set \(x_0=0\). Necessarily \(g\le s\). Otherwise both higher coordinates of \(V\) have order greater than \(s\). The coefficient at \(u^{b-1}\) in (3) gives \(dG_V(U(x))=0\). At \(V_0=U'(0)\) its leading variation would be
\(x\,dG_{V_0}(V_0)=b xG(V_0)\ne0\), a contradiction.

In a finite valued field extension let \(u_1,u_2\) be the two roots of the monic polynomial \(-P\), counted with multiplicities. Both have valuation at least \(g/2\), since \(v x\ge g\). Moreover
\[
 h=vQ(u_1)+vQ(u_2).
\]
Indeed the residual length is the valuation of the determinant of multiplication by \(Q\) in the free rank-two algebra modulo \(P\), equal to the product of the evaluations, including repeated roots. If \(v\beta=g\), both evaluations have order \(g\) and the claim follows. Otherwise \(v\alpha=g\), the two roots have order exactly \(g/2\) and opposite nonzero leading coefficients. Hence \(v(Q(u_1)-Q(u_2))=3g/2\), from the two cubes. On the other hand (4) gives \(q\,vQ(u_i)\le ng/2=qh/2\). Both orders must therefore equal \(h/2\), precluding \(h>3g\).

### Ordinary point

Assume \(x_0\ne0\) and \(h>2g\). Since \(\partial_u P(0,0)=-3x_0\ne0\), there is a unique root \(a=a(t)\) of \(P\) in the maximal ideal. Put
\[
 y=x+a,\qquad \epsilon=Q(a),\qquad v\epsilon=h .
\]
The identity \(\alpha=3xa+a^2\), and the analogous expression for \(\beta\) using \(Q(a)\), imply \(va=g\). Thus the ruling direction equals the divided chord from \(x\) to \(y\), perturbed by \(\epsilon\) in the last coordinate,
\[
 V=\frac{U(y)-U(x)}{y-x}+\epsilon(0,0,0,1).                    \tag{5}
\]

First, if \(s=g\), the leading terms of \(y-x_0\) and \(x-x_0\) cannot be opposite. Otherwise \(V=U'(x_0)\) modulo order strictly greater than \(g\), by (5). As in the endpoint argument, \(dG_V(U(x))=0\) contradicts Euler's identity at the leading varying order.

Second, if \(s=g\), one cannot have \(v(y-x_0)>g\), including \(y=x_0\) identically. Indeed set \(u=a\) in (4). As \(ng=qh\), the term with coefficient \(C_{0q}(y)\) must attain order \(qh\), so \(C_{0q}(x_0)\ne0\). Differentiate (4) in \(u\) and set \(u=a\). Divide by \(\epsilon^{q-1}\). Terms of total degree above \(q\) and derivatives of the coefficient functions have order at least \(h\) after division, and the derivative of the left side has order \(h-g\). Thus
\[
 \frac{6x^2+8xa+3a^2}{3x+2a}
   =-\frac{C_{1,q-1}(y)}{q C_{0q}(y)}+O(t^{h-g}).                \tag{6}
\]
But the left side equals \(2y-a(2x+a)/(3x+2a)\). If \(y-x_0\) had order greater than \(g\), the left side would vary first at order \(g\) with nonzero coefficient, and the right side only at higher order.

It remains to rule out the other possible leading terms. This step uses two nearby members of the *same* ruling family, retaining the unit in (3). Use subscripts \(t,c\) for evaluation of (5) at two independent parameters. In the quotient of \(k^4\) by the secant span of \(U(x_t),U(x_c)\), the direction \(V_t\) has third-coordinate residual
\[
 p_t=(y_t-x_c)(x_t+x_c+y_t),
\]
obtained by subtracting the divided chord to \(x_c\). The corresponding expression is \(p_c=(y_c-x_t)(x_t+x_c+y_c)\). Both parenthesized sums are units near the point. The fourth-coordinate residual of \(V_t\) equals
\[
 (y_t-x_c)\bigl[y_t^2+y_t(x_t+x_c)+x_t^2+x_tx_c+x_c^2\bigr]+\epsilon_t
\]
and the expression for \(V_c\) is obtained by interchanging the subscripts. The determinant of the two residual vectors is therefore of the form
\[
 (y_t-x_c)(y_c-x_t)(y_c-y_t)J + p_t\epsilon_c-p_c\epsilon_t,   \tag{7}
\]
where \(J\) is a unit. For example with \(s_1=x_t+x_c\), \(s_2=x_t^2+x_tx_c+x_c^2\), the coefficient \(J=(s_1+y_t)(s_1+y_c)-s_2\) specializes to \(6x_0^2\).

We produce a zero of (7) over a valued extension with \(x_t\ne x_c\) and \(v p_t>v p_c\). Let \(X,A\) be the nonzero leading coefficients of \(x-x_0,a\).

* If \(g<s\), substitute \(c=t^{g/s}z\) after adjoining a root of the parameter. The three factors of the first term of (7) have generic orders \(g,g^2/s,g^2/s\). Their product has a simple leading zero at any \(z\) with \(Xz^s=A\). The errors have orders at least \(g+hg/s\) and \(g^2/s+h\), both strictly higher than the product's generic order. At that zero the second and third factors retain the indicated orders.
* If \(g=s\), write \(k=(X+A)/X\), so \(k\notin\{0,1,-1\}\) by the preceding arguments and \(A\ne0\). Set \(c=tz\). All three factors have generic order \(g\). Any solution of \(z^s=k\) gives a simple leading zero of the first factor alone, since \(k^2\ne1\) and \(k\ne1\). Both errors have order at least \(h+g>3g\).
* If \(g>s\), set \(c=t+t^{g-s+1}z\). The leading coefficients at order \(g\) of the three factors are \(A-sXz,A+sXz,sXz\). Again there is a simple zero of the first alone and the errors have strictly higher order.

In each case divide by the generic parameter power and lift the simple root by the formal implicit function theorem. The second factor is nonzero, \(x_t\ne x_c\), and \(v p_t>v p_c\). The quotient directions are proportional, with \(V_t\equiv \lambda V_c\) in the secant quotient for \(\lambda=p_t/p_c\) of positive valuation. Therefore for some scalars \(j,l\) in the valued field
\[
 V_t+j U(x_t)=\lambda V_c+l U(x_c).
\]
Evaluating \(G\) and using homogeneity in (3) yields \(c(t)=\lambda^b c(c)\), impossible since both scalar factors in (3) are units. This proves (2).

## Consequences

At every tangent with zero vertical coefficient one has \(h/g=b/q-1\). Thus when \(b>4q\) the strict intersection has a vertical component over **every** tangent of the scroll. When \(b>3q\) the same is true over every ordinary tangent. In particular an integral full exceptional cut with \(q=r=e\) is impossible if the line scroll is the smaller carrier and the degrees are unequal. At equality \(b=4e\), this proof forces its tangencies to lie only at the two marked endpoints. The argument has not assumed that an arbitrary pair is ruled, and does not by itself exclude equality at the endpoint.

### Refinement of the endpoint bound

The endpoint argument also excludes \(2g<h<3g\). In this range \(v\alpha=g\), \(vQ(u_i)=h/2\), and each root has order \(g/2\). Use (4) there. The equality of valuations forces \(C_{0q}(0)\ne0\). Differentiate (4) and divide by \(Q(u_i)^{q-1}\). The left side has order
\[
 (n-1)g/2-(q-1)h/2=(h-g)/2\in(g/2,g).
\]
The terms on the right other than
\[
 C_{1,q-1}(x+u_i)\partial_u P(u_i)
 + q C_{0q}(x+u_i)\partial_u Q(u_i)
\]
have order at least \(h/2>g\). But \(v(\partial_u P)=g/2\), \(v(\partial_u Q)=g\), and \(v(x+u_i)=g/2\). If \(C_{1,q-1}(0)\ne0\) the displayed sum has order \(g/2\), and otherwise it has order at least \(g\). This proves the exclusion.

At the boundary \(h=3g\) the same derivative comparison forces \(v\beta>3g/2\). Indeed first \(v\beta\ge3g/2\) from the valuations of \(Q(u_i)\), and \(C_{1,q-1}(0)=0\) by the derivative comparison. Use a square root of \(\alpha\) and write \(d\) for the residue of \(\beta/\alpha^{3/2}\). The residues of \(u_i/\sqrt\alpha\) are \(\rho=\pm1\). The leading coefficient equations are
\[
 c(0)\rho^{3q}=C_{0q}(0)(d-\rho)^q,\qquad
 3q c(0)\rho^{3q-1}
 =(-2C'_{1,q-1}(0)-3q C_{0q}(0))(d-\rho)^{q-1}.
\]
In particular \(d-\rho\ne0\). Dividing the two equations forces \((d-\rho)/\rho\) to be independent of the sign, hence \(d=0\) and \(C'_{1,q-1}(0)=0\).

Since \(b\ge3q\), a zero vertical coefficient at even one tangent is now possible only if \(b=3q\), or if \(b=4q\) and that tangent lies over an endpoint. In particular an integral full exceptional cut on a line scroll forces \(b=4r\). Indeed \(q=r\ge2\) by R-0153 and the quartic exclusion, and \(b=3q\) would give \(d=0\), which is impossible for an integral divisor of class \((0,r)\). The separate equal-degree strict-carrier test can now be applied if independently verified.

## Every actual line-ruled pair has a common vertical component

The endpoint refinement suffices to settle the remaining equality directly for line scrolls. Suppose there is no common vertical component. Then \((b-q)g_z=qh_z\) for every tangent. The calculation above gives only \(b=3q\) or \(b=4q\).

If \(b=4q\), all tangencies lie over the endpoints and \(\sum g_z=(\sum h_z)/3=2r\). The endpoint bounds \(g_z\le s_z\) therefore force every preimage of each endpoint to be tangent with \(g_z=s_z\), since each of the two fibers has degree \(r\). At a point over zero the second projection on the quadric, from ruled.md, is
\[
 w=V_3-x V_2=x^3+\beta-x\alpha .
\]
The derivative refinement gives \(v\beta>3g_z/2\), so \(vw>s_z\). This contradicts \(\deg w\le r\), since \(w\) is nonconstant by the fixed-trisecant argument. In fact even without the latter argument one can use the two endpoint directions. The two sections \(p,j\) of the same degree-\(r\) bundle giving \(w=j/p\) have \(p\ne0\) at every preimage of zero and \(j\ne0\) at every preimage of infinity, as the respective rulings are the two different endpoint tangents. Thus \(j\) cannot have the required zeros over zero.

For \(b=3q\) the independently derived [strict-slope proof](../review/ruled/strict-slope.md) applies, and in this case R-0077 itself forces absence of common vertical components. Here is a shorter verification of its ordinary-point comparison using (1). The balanced direction is constant by R-0077. If it is \((0,0,1,H)\), \(H=3x/2+\theta\), the affine parameters above satisfy \(\beta=H\alpha\). At an ordinary tangent we have \(v\alpha=g\), \(va=g\), and
\[
 h=vQ(a)=v\big(a[K+(4x-H)a+a^2]\big),\qquad K=3x(2x-H).
\]
The equality \(h=2g\) implies \(vK\ge g\). Thus the ordinary point must be \(x_0=2\theta\) with \(s\ge g\). For the remaining direction \((0,0,0,1)\) we have \(\alpha=0\) identically, so \(P\) cuts \(u=0\) near an ordinary tangent and \(h=v\beta=g\), impossible. Now \(\sum g_z=3r\) forces \(\theta\ne0\) and all three fibers \(0,\infty,2\theta\) to consist of tangencies with \(g_z=s_z\).

The formula for \(w\) at zero gives \(v w=v\beta=s_z\), since \(H(0)=\theta\ne0\), and reversal gives the same pole orders at infinity as \(x\). Consequently \(w=kx\) for a nonzero constant. On the general ruling \(w=x^3+(H-x)\alpha\), with \(H-x\not\equiv0\). This determines \(\alpha\), and hence the ruling direction, from \(x\) alone, contradicting \(r\ge2\). This argument gives the strict slope \(b>3q\) independently of the sheet-interpolation bound.

Thus a ruled factor always forces a common vertical component. In particular its full exceptional cut cannot be integral. This does not exclude entirely thick pairs with those vertical components.
