# The single-section line scroll cannot carry the fixed quartic

**Proposed theorem for fresh verification.** Work over an algebraically closed field of characteristic zero. No integral surface swept out by lines in projective three-space can carry the fixed rational quartic \(C\) as the sole reduced support of a hypersurface section. Consequently no factor of either equation of a hypothetical STCI pair can be line-ruled. This concerns surfaces actually swept by lines in the given embedding. It asserts nothing about a birational ruling whose fibers have higher projective degree.

## Inputs and proof structure

Use the first three sections of [the ruling reduction](ruled.md), up to and including “The remaining single section”, the two fixed-trisecant exclusions in that note, and the established [exclusion of quartic carriers](https://github.com/markluxton1/STCI/blob/1132587e7c8522d30556664d9b88dfd2c5e3aec1/research/arguments/carriers/quartic_carrier_proof.md). For the count on the first blowup one can use the beginning of [the vertical calculation](ruled-vertical.md), up through the equality \(\sum h_z=6r\). We give a direct alternative to that count below. No other case exclusions, general-carrier conjectures or preprint quintic computations are needed.

Suppose an actual mate \(G\) of degree \(b\) exists. Let \(B\) be the smooth normalization of the curve of distinct ruling lines. Write \(x:B\to\mathbf P^1\) for the marked parameter map and \(r=\deg x\ge2\). The carrier has degree \(4r\). Every line meets \(C\) as a set just at its mark \(U(x)\), with \(U(X)=(1,X,X^3,X^4)\) in affine notation. Its restriction of \(G\) has order exactly \(b\) there. A general ruling is nontangent. Distinct local ruling sheets at a general mark are permitted to have coincident normal directions.

Let \(i\in B\) have finite mark \(x_0\) and choose a uniformizer \(t\). Use reversal of the coordinates for infinity. Write \(s_i=\operatorname{ord}_t(x-x_0)\). At a tangent choose a frame for the line
\[
 U(x),\qquad V=(0,1,3x^2+\alpha,4x^3+\beta),\qquad \alpha(0)=\beta(0)=0.
\]
Put
\[
 g_i=\min(v\alpha,v\beta),\quad
 h_i=\operatorname{length} k[[t,u]]/(P,Q),\qquad
 P=\alpha-3xu-u^2,\quad Q=\beta-6x^2u-4xu^2-u^3 .                  \tag{1}
\]
These are the normal derivative zero order and the residual length after removing the marked section, since in \(U(x)+uV\) the two affine normal coordinates are \(uP,uQ\). Set \(g_i=h_i=0\) at a nontangent. Write \(v\) for the displayed parameter valuation or its extension. The unit identity
\[
 G(U(x)+uV)=c(t)u^b,\qquad c(t)=G(V)\in k[[t]]^\times             \tag{2}
\]
holds also on a tangent line. More generally every local choice of the second vector, regular and independent of the first, gives the analogous homogeneous identity.

The proof has three parts. The total length forces at least one tangent with \(h_i>2g_i\), except for a constant-direction case dealt with at the end. A comparison between any two points over a common mark controls the other sheets when one such tangent occurs. We show that all those sheets would then make the residual projection to a ruling of the quadric have too many zeros.

## 1. Three global counts

On the incidence surface use lines in the rank-two bundle of ruling vectors \(E\), with the marked subline \(A=x^*\mathcal O(-4)\). Put \(M=x^*\mathcal O(1)\) and \(L=E/A\). The ruling reduction gives \(L^b\simeq\mathcal O_B\). In coordinates \(x=[s:t]\), evaluation on the quotient line of the three forms
\[
 sX_1-tX_0,\qquad sX_3-tX_2,\qquad s^2X_2-t^2X_1
\]
gives sections \(p,j,d\) of \(ML^{-1},ML^{-1},M^2L^{-1}\). All three forms kill \(A\), and their restrictions to \(k^4/A\) are a basis at every point. In the affine chart \(s=1\) we can use
\[
 V=(0,p,d+x^2p,j+xd+x^3p)
\]
before normalizing its second coordinate. Thus where the tangent frame is available,
\[
 w:=j/p=x^3+\beta-x\alpha.                                      \tag{3}
\]
For a general ruling this ratio is the second factor of the residual point on the quadric \([1:X:Y:XY]\), when the two quadric points are distinct. More importantly, for every scalar \(w_0\), a nonzero section \(j-w_0p\) has just \(r\) zeros with multiplicities. Reversal exchanges \(p,j\) up to a common sign.

The balanced normal coordinates of a line, prior to removal of their common divisor, are
\[
 A_1=sd-2t^2p,\qquad A_2=s^2 j-td/2 .
\]
Indeed on the finite chart their ratios by \(p\) are \(\alpha,\beta-3x\alpha/2\), the balanced frame of [the quartic pair proof](https://github.com/markluxton1/STCI/blob/1132587e7c8522d30556664d9b88dfd2c5e3aec1/research/arguments/normal-geometry/quartic_pair_obstruction.md). Reversal sends \((A_1,A_2)\) to \((2A_2,A_1/2)\). They are sections of \(M^3L^{-1}\), and their common orders are exactly \(g_i\). Hence
\[
 \sum_i g_i\le3r,
\]
with equality precisely for constant balanced direction.

For the residual count, introduce a second point of the quartic with parameter \([u:v]\). Its divided chord to \([s:t]\), including the tangent limit, has the three coordinates in the displayed quotient frame
\[
 u^3,\quad v^3,\quad uv(sv+tu).
\]
This follows by substituting the quartic vector at \([u:v]\) and dividing by \(sv-tu\). The plane cubic of these directions has equation
\[
 R=s^3 p j^2+3st p j d+t^3 p^2 j-d^3.
\]
Indeed substitution gives zero, and the parametrization has no base point, is nondegenerate, and has degree three. This is the equation of its image. The displayed polynomial is a section of \(M^6 L^{-3}\), nonzero because a general ruling is neither tangent nor a secant with distinct endpoints. All its zeros occur at tangent rulings.

For completeness its order at such a ruling is exactly \(h_i\). On \(s=1,p\ne0\), normalize to \(p=1\) in the formula for the direction. The two chord equations for the affine second parameter \(y\) are \(d=y^2+xy\), \(j=y^3\). For \(y=x+u\) they give \(P=0,Q=0\) up to sign and a triangular change. The resultant of \(y^2+xy-d\) and \(j-y^3\) is \(j^2+3xjd+x^3j-d^3\), as seen from the two quadratic roots. Its order is the sum of the local lengths by the determinant of multiplication in the free quadratic algebra. Only the root \(y=x_0\) contributes, since any other root would be a different point of \(C\) on the same ruling. Reversal supplies the infinity calculation. Thus
\[
 \sum_i h_i=6r.                                                  \tag{4}
\]

## 2. A comparison between two fibers of the marked line map

We first recall two simple properties of the orders of incidence on the generic ruling sheets. For sheets \(k,l\) over a variable parameter \(x\), let \(c_{kl}\) be the order at \(\delta=0\) of
\[
 \det(U(x),V_k(x),U(x+\delta),V_l(x+\delta)),\qquad k\ne l .
\]
The entire family of lines cannot be pairwise incident, since this forces a plane or concurrence, and \(r\ge2\) distinct lines pass through a general mark. A Plücker hyperplane restricting nontrivially to the curve of lines therefore has order at most five at a general point of that curve. Indeed a basis of the restricted coordinate system has size at most six and nonzero Wronskian in characteristic zero. One sees nonvanishing by choosing distinct initial orders of a basis at an unramified point and taking the leading Vandermonde determinant. A general mark avoids the images of the finitely many exceptional points. Thus \(1\le c_{kl}\le5\).

Order at least two means the same normal direction. For each fixed sheet there is at most one other with order at least three. Indeed then \(V_l=V_k+\lambda U'\) after normalization and addition of multiples of \(U\), an identity over a splitting field. The quadratic coefficient is
\[
 \det(U,V_k,U',V_k')+\tfrac12\lambda\det(U,V_k,U',U'').
\]
This selects at most one \(\lambda\), unless the second determinant is zero. In that case the first determinant is nonzero, since \(V_k\) is proportional to \(U''\) modulo \(U,U'\) and \(\det(U,U',U'',U''')=72x^2\). These are the Wronskian and uniqueness calculations in ruled.md.

Now fix **distinct points** \(i,j\in B\) over the same mark \(x_0\). The \(s_i,s_j\) sheets over a punctured neighborhood form the two respective sets \(I,J\), after a Puiseux splitting. Define
\[
 M_{ij}=\frac{1}{s_i s_j}\sum_{k\in I,l\in J}(c_{kl}-1),\qquad
 H_i=h_i/s_i,\qquad T_i=g_i/s_i .
\]
In particular \(0\le M_{ij}\le1+3/s_i\) by the preceding estimates applied to each sheet in \(J\).

**Comparison.**
\[
 H_i-H_j=M_{ij}(T_i-T_j).                                         \tag{5}
\]
To prove this, use the completed regular surface with coordinates \(t,c\) at \((i,j)\in B\times B\). Project both second ruling vectors to the quotient by the span of \(U(x_t),U(x_c)\), extended by the tangent when \(x_t=x_c\). This gives two regular two-vectors \(P_i,P_j\). Explicitly subtract the first two coordinates using \(U(x_t)\) and the divided chord with second coordinate one. For a tangent-frame vector at \(i\), its two residual entries are the polynomials \(P,Q\) in (1) with \(u=x_c-x_t\). Thus the colength of \(P_i\) is \(h_i s_j\), by the finite flat base change of local parameters \(x_c-x_0\) of degree \(s_j\). For a nontangent the vector is a unit at the closed point in one component, giving the same formula. Interchanging the roles gives colength \(h_j s_i\).

Set \(D=\det(P_i,P_j)\), nonzero by the nonincidence of a general pair. For a general constant linear functional \(l\), write \(a=l(P_i), b'=l(P_j)\). Each is nonzero on every branch of \(D\), since neither vector has a divisorial zero. The intersection multiplicities satisfy
\[
 (D,a)-(D,b')=h_i s_j-h_j s_i.
\]
In coordinates with first component \(l\), reduction of the determinant modulo \(a\) gives minus the product of \(b'\) and the other component of \(P_i\). Additivity gives the formula since the common term \((a,b')\) cancels. Units give zero in this calculation.

On any branch of \(D\) away from the equal-mark equation, the quotient vectors are proportional, say \(P_i=\lambda P_j\). By the definition of the quotient there is a vector written both as \(V_i+kU(x_t)\) and \(\lambda V_j+l' U(x_c)\). Identity (2) gives \(G(V_i)=\lambda^b G(V_j)\), so the valuation of the ratio \(a/b'\) on that branch is zero. The identity uses the two actual lines and their unit restrictions.

Along \(x_t=x_c\), write \(d_0=\gcd(s_i,s_j)\). Choosing local parameters so the two mark functions minus \(x_0\) are pure powers, there are \(d_0\) branches, with valuations of \(t,c\) respectively \(s_j/d_0,s_i/d_0\). On one such branch the two-vector orders are \(g_i s_j/d_0,g_j s_i/d_0\). The coefficient of this branch in \(D\) is \(c_{kl}-1\) for any of the corresponding generic sheet pairs, because forming the secant quotient removed one factor of the mark difference from the original determinant, and the projections are generically unramified. Each of the \(d_0\) branches represents \(s_i s_j/d_0\) pairs, by the common mapping degree to the punctured mark line. The average of these coefficients is therefore \(M_{ij}\). Summing valuations of \(a/b'\) on the branches, with their multiplicities, proves (5) by the local intersection formula. Equivalently one may compute the length on each reduced irreducible branch by normalization and cancel its finite normalization defect for the two multiplications.

## 3. Relations for partner sheets

Where two sheets have contact \(c_{kl}\ge3\) and the shared normal projects nontrivially to the third coordinate, write them as
\[
 V_k=N+v_k U',\quad V_l=N+v_l U',\quad
 N=(0,0,1,H(x)),\quad K=6x^2-3xH .
\]
Here \(H\) may be algebraic on a finite cover. Then
\[
 v_k+v_l=-H'/K .                                                  \tag{6}
\]
If \(c_{kl}\ge4\) and \(z=(v_k-v_l)/2\), then
\[
 z'/z=-(3xH'+4x-H)/K .                                           \tag{7}
\]
The osculating case \(K=0\) cannot give contact three, as above. For direct verification take the affine basis \(U',N,(0,0,0,1)\) of directions. The divided chord to \(x+\delta\) has coordinates
\( (1,3x\delta+\delta^2,K\delta+(4x-H)\delta^2+\delta^3)\).
The direction \(V_k\) has coordinates \((v_k,1,0)\). Use the derivative of the unscaled chord for the tangent at \(x+\delta\), and \(N(x+\delta)=N+(H(x+\delta)-H(x))(0,0,0,1)\). After division of the determinant by \(\delta^2\), the constant and linear coefficients up to the same sign are
\[
 -H'-K(v_k+v_l),\qquad
 -H''/2-Kv_l'+(3xH'-(4x-H))v_k-2(4x-H)v_l.
\]
Interchange the sheets in the latter equation and subtract for (7). All calculations are in characteristic zero, including differentiation of fractional powers.

## 4. A high ordinary tangent forces too many zeros

Call a tangent high if \(h_i>2g_i\). For an ordinary point \(x_0\ne0,\infty\), we first show that a high tangent must satisfy
\[
 s_i=g_i,\qquad v(y-x_0)>g_i,\quad y=x+a,
 \quad \alpha=3xa+a^2,\quad v a=g_i.                              \tag{8}
\]
Here \(a\) is the unique root of \(P\) in the maximal ideal. From (1) \(v Q(a)=h_i\), so \(v a=g_i\) and (5) of ruled-vertical.md expresses the second vector as the divided chord to \(y\) plus a last-coordinate error \(\epsilon\) of order \(h_i\). Write \(s=s_i,g=g_i,h=h_i\). If \(s=g\) and \(y-x_0\) has leading coefficient opposite to \(x-x_0\), this divided chord equals \(U'(x_0)\) modulo order \(>g\). Comparing the coefficient of \(u^{b-1}\) in (2), namely \(dG_V(U(x))=0\), contradicts \(dG_{U'(x_0)}(U'(x_0))=bG(U'(x_0))\ne0\) at order \(g\).

For the other cases consider two nearby rulings of this branch at parameters \(t,c\). The first residual coordinates in the secant quotient are
\[
 p_t=(y_t-x_c)(x_t+x_c+y_t),\qquad p_c=(y_c-x_t)(x_t+x_c+y_c).
\]
The determinant of the residual vectors is
\[
 (y_t-x_c)(y_c-x_t)(y_c-y_t)J+p_t\epsilon_c-p_c\epsilon_t,          \tag{9}
\]
where \(J=(x_t+x_c+y_t)(x_t+x_c+y_c)-(x_t^2+x_t x_c+x_c^2)\) is a unit as \(x_0\ne0\). This follows by subtracting the divided chord to the opposite mark and expanding the two by two determinant.

Let \(X,A\) denote the leading coefficients of \(x-x_0,a\). Each of the following substitutions into (9) gives a simple leading zero in \(z\) of the first factor alone, with both error terms of higher order.
* If \(g<s\), take \(c=t^{g/s}z\). The three generic orders of the factors are \(g,g^2/s,g^2/s\). Take \(Xz^s=A\). The errors have orders at least \(g+hg/s,g^2/s+h\), strictly higher than the sum.
* If \(g=s\) and \(k=(X+A)/X\notin\{0,-1\}\), take \(c=tz\). The product has generic order \(3g\) and \(z^s=k\) gives the required zero because \(k\ne1\) and \(k^2\ne1\). The errors have orders at least \(g+h\).
* If \(g>s\), take \(c=t+t^{g-s+1}z\). The three coefficients at order \(g\) are \(A-sXz,A+sXz,sXz\). The errors have orders at least \(g+h\).

After any necessary root extension in \(t\), lift the simple zero by the formal implicit function theorem. Then \(x_t\ne x_c\), \(p_c\ne0\), and \(v p_t>v p_c\). By (2) the ratio of the two proportional residual vectors must be a unit, exactly as in the proof of (5). This contradiction leaves only (8). Crucially, this step does not use the derivative test (6) in ruled-vertical.md, which required zero vertical coefficient.

Suppose now that \(i\) is such a high ordinary tangent. Put \(X=x-x_0\) in the following expansions. On every sheet issuing from \(i\), use (8) to obtain
\[
 H=\beta/\alpha =2x_0+\tfrac43 X+o(X),\qquad
 v_k=1/\alpha\sim-1/(3x_0 X).
\]
Indeed \(\beta=(6x^2+4xa+a^2)a+\epsilon\), with \(a=-X+o(X)\) and \(v\epsilon>2g\). Equation (6) then gives every partner
\[
 v_l\sim-1/(3x_0 X),
\]
since \(-H'/K\sim-2/(3x_0X)\). Such a pole forces \(T_j=1\) at the point \(j\) of the partner. In these coordinates the line vector normalized with first affine direction one is \(U'+(0,0,1,H)/v_l\).

If some other \(j\) over \(x_0\) had \(T_j<1\), (8) shows \(H_j\le2T_j\) (also true for a nontangent). Since \(H_i>2,T_i=1\), equation (5) forces \(M_{ij}>2\). Some sheet of \(i\) must therefore have a partner in \(j\), impossible by the preceding pole computation. We have proved \(g_j\ge s_j\) at every point of this fiber. In particular they are all tangent. By (3), the section \(j-x_0^3 p\), using now the letter \(j\) for the global section, vanishes to order at least \(s_j\) at each, and at \(i\) to strictly higher order. For this last assertion substitute (8) in (3), or use \(w=y^3+\epsilon\) from (5) of ruled-vertical.md. A nonzero section of degree \(r\) cannot have these zeros. The case \(w\equiv x_0^3\) is excluded by the fixed nonendpoint trisecant argument in ruled.md. This proves there is no high ordinary tangent.

## 5. A high endpoint tangent also forces too many zeros

By reversal take \(x_0=0\). Every tangent over zero satisfies \(g\le s\). Otherwise \(V=U'(0)\) modulo order \(>s\), contradicting \(dG_V(U(x))=0\) by Euler's identity as in the ordinary reflection case. If \(v\beta=g\) then \(h=2g\). In fact the two roots of \(-P\), counted with multiplicities, have order at least \(g/2\) and at each the evaluation of \(Q\) has order \(g\). The length in (1) is the sum of these orders by the free quadratic algebra calculation. In particular a high endpoint tangent has \(v\alpha=g\) and \(v\beta>g\).

**Sharper estimate at a high endpoint tangent.** We have
\[
 v\beta\ge s+g,\qquad h=3g.                                    \tag{10}
\]
Suppose \(g<d=v\beta<s+g\). Use two parameters \(t,c=t^{g/(2s)}z\) of that same branch, after a finite root extension. Write \(P_t,Q_t\) and \(P_c,Q_c\) for the two residual vectors in the quotient by the secant of the marks, as in the proof of (5). Thus \(P_t=\alpha_t+3x_t^2-(x_t^2+x_tx_c+x_c^2)\), and \(Q_t=\beta_t+4x_t^3-(x_t^3+x_t^2x_c+x_tx_c^2+x_c^3)\), with the corresponding expressions for \(c\). Put \(\eta=g/(2s)\le1/2\). The generic orders and leading terms satisfy
\[
 \begin{array}{c|cc}
   &P&Q\\\hline
 t&g&\ge\min(d,3g/2)\\
 c&\eta g&\eta d
 \end{array}
\]
because \(\eta d<3g/2\). The leading coefficient of \(P_t\) is \(A-X^2z^{2s}\) with \(A,X\ne0\) the leading coefficients of \(\alpha,x\). Both \(c\)-entries have nonzero leading coefficient at every nonzero \(z\). Since
\[
 g+\eta d<\eta g+\min(d,3g/2),
\]
the initial coefficient of the determinant is the product of the initial coefficients of \(P_t,Q_c\). At a simple root of \(A-X^2z^{2s}\), lift the determinant zero as before. The marks are distinct, and \(v P_t>v P_c\), contradicting (2). This proves the valuation bound. Each root of \(-P\) has order exactly \(g/2\), and \(v\beta\ge s+g>3g/2\), so \(Q\) has order \(3g/2\) there by its cubic term. This gives (10).

Suppose \(i\) is high over zero and some \(j\) over zero is nontangent. Equations (5) and (10) force \(M_{ij}=3\). As \(M_{ij}\le1+3/s_i\), we get \(s_i=1\), and therefore \(g_i=1\). Some sheet over \(i\) has contact at least four with a sheet over \(j\). In (6)–(7) we have \(v_k=1/\alpha\) with a simple pole in \(x\), and \(H=\beta/\alpha=O(x)\), regular in \(x\). On the partner sheet \(v_l\) is regular. Indeed a pole would make the direction specialize to the curve tangent, as \(H\) is regular. If \(H\) has a nonzero linear coefficient, \(-H'/K\) has a pole of order at least two, contrary to (6). Otherwise (7) gives residue \(-2/3\) for \(z'/z\), whereas \(z=(v_k-v_l)/2\) has a simple pole and hence residue \(-1\). This eliminates every nontangent in that fiber.

Finally if \(i\) is high over zero and \(j\) over zero is tangent with \(v\beta_j=g_j\), repeat the determinant substitution using \(c=t^{g_i/(2s_j)}z\) on the second branch. Then \(P_t\) has order \(g_i\) with leading coefficient \(A_i-X_j^2 z^{2s_j}\), and \(Q_t\) has order \(>g_i\) by (10). The second entry \(Q_c\) has order \(g_i g_j/(2s_j)\le g_i/2\), with nonzero leading coefficient at nonzero \(z\), and \(P_c\) has at least this order. As before the determinant has a simple leading zero with distinct marks. The residual vectors at the resulting zero cannot be proportional by a unit, because \(v Q_t>v Q_c\). This is the required contradiction. Therefore at every point over zero \(v\beta_j>g_j\). Such a tangent is high: \(v\alpha_j=g_j\), and each quadratic-root evaluation of \(Q\) has valuation strictly greater than \(g_j\). Thus (10) applies to them all.

Formula (3) gives \(v w\ge s_j+g_j>s_j\) for every point over zero. This is impossible for a degree-\(r\) section \(j\) unless it vanishes identically. The fixed endpoint trisecant argument in ruled.md excludes the latter possibility. More directly, \(w\equiv0\) places every ruling through a second point on the fixed endpoint tangent and gives the same contradiction by comparing \(T^{b-1}\) on the tangent family, as proved there. Hence no high endpoint tangent exists.

## 6. Exhausting the tangency divisor

We have \(6r=\sum h_i\le2\sum g_i\le6r\). Consequently \(h_i=2g_i\) everywhere and the direction is constant in the balanced frame. This last case can be treated without any new contact estimates.

Suppose first \(A_1=0\) identically. At an ordinary tangent one has \(\alpha=0\) and \(P=0\) cuts \(u=0\) simply, so \(h=v\beta=g\), impossible. The two endpoint fibers contribute at most \(2r\) to \(\sum g_i\), a contradiction.

Otherwise \(A_2=\theta A_1\) and \(\beta=H\alpha\) with \(H=3x/2+\theta\). At an ordinary tangent the root \(a\) of \(P\) in the maximal ideal has order \(g\). Direct substitution gives
\[
 2g=h=v\big(a[K+(4x-H)a+a^2]\big),\qquad K=3x(2x-H).
\]
Thus \(vK\ge g\), forcing \(x_0=2\theta\) with \(s_i\ge g_i\). Since \(\sum g_i=3r\), we must have \(\theta\ne0\) and equality of \(g_i,s_i\) everywhere over all three values \(0,\infty,2\theta\). At zero (3) gives \(v w=s_i\), since \(H(0)=\theta\ne0\). Reversal interchanges the balanced coordinates up to nonzero constants, so the pole orders at infinity are also exactly \(s_i\). The degree-\(r\) sections \(j,p\) therefore give \(w=\lambda x\) for a nonzero scalar. The formula
\[
 w=x^3+(H-x)\alpha
\]
on the general ruling determines \(\alpha\) and hence the whole ruling from \(x\) alone. This contradicts the \(r\ge2\) distinct lines through a general mark and completes the proposed exclusion.

## Dependencies and independent checks requested

The two fixed-trisecant exclusions can be included directly from ruled.md and are independent of the auxiliary order-one and higher-order arguments there and in ruled-thick.md. The present argument needs no inequality relating the mate order to \(r\). It does not invoke the polar theorem, the potential, or any stronger degree bound than the quartic exclusion. The final equality calculation is shared with the [strict slope note](../review/ruled/strict-slope.md). The key steps for independent reconstruction are the local determinant length comparison (5), passage through the partner differential relations on Puiseux sheets, and the three leading-term comparisons at ordinary and endpoint tangencies.

The comparison with prior results in ruled.md applies here. The method uses the fixed parametrization and its two hyperosculating points essentially. No analogue for every smooth rational quartic, or for arbitrary higher-degree rulings, is claimed.

The independent verifier supplied an [elementary alternative conclusion](../review/all-scrolls/elementary-endgame.md). It permits \(r=1\) throughout, bypassing the quartic theorem. For that degree Sections 2 and 3 are vacuous. The same-branch arguments still apply even for a cone, since each nonzero initial coefficient of the candidate determinant already guarantees it is not identically zero. The remaining explicit line family has a zero derivative in the base direction away from the mark, impossible for the required pure power on that line. I checked the displayed coordinates, polynomial extension and differentiation in this alternative.

In particular [Hartshorne–Polini, Remark 7.21(3)](https://arxiv.org/pdf/1301.3222#page=31) reports an exclusion for generic projections of smooth rational scrolls of degree at least four, assuming the curve is not contained in the singular locus. The case treated after the reductions here has at least two local sheets through a general point of the marked curve. It is singular there, and its base curve and projection need not be rational and generic, respectively. The two scopes are complementary.
