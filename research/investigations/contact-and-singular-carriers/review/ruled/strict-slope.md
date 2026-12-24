# A strict slope on a line-ruled carrier

**New deduction for fresh verification.** Work over an algebraically closed field of characteristic zero. Retain the hypotheses of the ruling reduction in [the proposed argument](../../scrolls/ruled.md). Let an integral surface swept by lines, with equation \(F\), meet a positive-degree form \(G\) set-theoretically in the fixed quartic. Write \(b=\deg G\), \(q=\operatorname{ord}_C G\). Then
\[
 b>3q .
\]
This uses no estimate comparing \(q\) with the covering degree. Together with the interpolation proof it would give \(b\ge3q+1\ge3r+1\).

## What equality would require

Use the original normalization \(B\) of the curve of distinct lines and the one-section conclusion. Thus \(x:B\to C\) has degree \(r\), \(\deg F=4r\) and \(\operatorname{ord}_C F=r\). The quartic exclusion [R-0001](https://github.com/markluxton1/STCI/blob/1132587e7c8522d30556664d9b88dfd2c5e3aec1/research/results/quartic_carrier_exclusion.md) gives \(r\ge2\). Restriction to the smooth quadric gives \(b\ge3q\), since the quadric cannot divide a mate.

Assume \(b=3q\). The direction degree in [R-0077](https://github.com/markluxton1/STCI/blob/1132587e7c8522d30556664d9b88dfd2c5e3aec1/research/results/connected_normal_directions.md) is \(3r(b-3q)=0\). Hence the common zero set of the *actual* two normal symbols on the exceptional surface is a single constant section in the balanced frame. In particular it contains no whole direction fiber. The general ruling direction belongs to this section, since \(F\) vanishes on the line and \(G\) has order \(b>q\) there.

Use the bundle notation of the proposed argument. Put \(M=x^*\mathcal O(1)\), \(x=[s:t]\), and let \(L\) denote the quotient line bundle, of degree zero. The forms \(sX_1-tX_0,sX_3-tX_2,s^2X_2-t^2X_1\) give sections \(p,j,d\) of \(ML^{-1},ML^{-1},M^2L^{-1}\), respectively. Define
\[
 A=s d-2t^2p,\qquad D=2s^2j-t d.
\]
These are sections of \(M^3L^{-1}\). Locally on \(s=1\) with \(x=t/s\) and \(U=(1,x,x^3,x^4)\), take the ruling lift
\[
 W=(0,p,d+x^2p,j+x d+x^3p)
    =pU'+(0,0,A,(D+3xA)/2).
\]
The balanced normal coordinates of \(W\) are \(A,D/2\), by the affine normal frame in [the quartic pair argument](https://github.com/markluxton1/STCI/blob/1132587e7c8522d30556664d9b88dfd2c5e3aec1/research/arguments/normal-geometry/quartic_pair_obstruction.md). Reversal of the four coordinates and exchange of \(s,t\) sends \((p,j,d)\) to \((-j,-p,-d)\) and exchanges \(A,D\).

The constant direction implies either \(D=2\theta A\) for a scalar \(\theta\), or \(A=0\) identically. Write \(f=A\) in the first case and \(f=D\) in the second. The general ruling is nontangent, so this is a nonzero section. Its zero divisor, precisely the tangency divisor, has degree \(3r\).

## Bounds at individual zeros

At a zero choose a base uniformizer \(\tau\), write \(v=\operatorname{ord}_\tau\) and \(\alpha=v(f)>0\). On a finite chart \(p\) is a unit, since the ruling is the tangent there. Divide \(W\) by \(p\), still denoting the result by \(W\). The exact binary restriction is
\[
 G(U+\lambda W)=g(\tau)\lambda^{3q}
\]
with \(g\) a unit. This follows from sole support on each ruling, including the special one.

At \(x=0\), put \(e=v(x)\). If \(\alpha>e\), then \(U+(T-x)W\) reduces to \((1,T,0,0)\) modulo \(\tau^{e+1}\). Comparing coefficients of \(T^{3q-1}\) contradicts the exact order \(e\) of \(-3q\,g x\). Thus \(\alpha\le e\). Reversal gives the same bound at infinity.

Now suppose \(x=x_0\ne0,\infty\) at the zero and \(D=2\theta A\). Put \(a=A/p\), \(H=3x/2+\theta\), \(K=3x(2x-H)\), \(J=4x-H\). On the ruling, use normal coordinates \(Y=X_2-X_1^3\), \(Z=X_3-X_1^4\) in \(X_0=1\). Direct substitution gives
\[
 (Y,Z-HY)=
 \lambda\big(a-3x\lambda-\lambda^2,\,
              -\lambda(K+J\lambda+\lambda^2)\big).
\]
The change of normal coordinates at the closed point has determinant one, even though \(H\) is evaluated at the base parameter. The first expression in parentheses has a unique root \(\lambda_0\in(\tau)\) of order \(\alpha\), since \(3x_0\ne0\).

Suppose \(k_0=v(K)<\alpha\), and put \(n=\alpha+k_0<2\alpha\). Consider the arcs \(\lambda=\lambda_0+c\tau^n\) for general scalars \(c\). Write \(\ell\) and \(K_0\) for the nonzero leading coefficients of \(\lambda_0,K\). After dividing the parentheses by \(\tau^n\), their leading pair is
\[
 (-3x_0 c,-K_0\ell)\quad(k_0>0),\qquad
 (-3x_0 c,-K_0(\ell+c))\quad(k_0=0).
\]
Thus the normal directions of these arcs are dense in the full exceptional fiber. Their curve-ideal order is \(\alpha+n\), whereas their \(G\)-order is \(3q\alpha>q(\alpha+n)\). They lie on \(F\). The two actual leading symbols therefore vanish on that entire fiber, contradicting R-0077. Indeed the initial coefficient along an arc of a form of generic order \(q\) is its degree-\(q\) normal symbol at the special point, evaluated on the initial normal vector. The form belongs to the sheaf power everywhere because the smooth curve is regularly embedded and its successive conormal quotients are locally free.

Consequently \(\alpha\le v(K)\). Since \(K=(3/2)x(x-2\theta)\), the only possible nonendpoint is \(2\theta\), with \(\alpha\le v(x-2\theta)\).

If \(A=0\) identically, take instead \(a=D/(2p)\). The parentheses for \((Y,Z)\) are now \((-3x\lambda-\lambda^2,a-6x^2\lambda-4x\lambda^2-\lambda^3)\). With \(\lambda=c\tau^\alpha\) the leading pair is \((-3x_0c,a_0-6x_0^2c)\), where \(a_0\ne0\). The same contradiction excludes every nonendpoint.

## Exhausting the divisor

The directions \(A=0\) and \(\theta=0\) allow zeros only over the two endpoints, of total degree at most \(2r\). Otherwise the only three possible fibers are \(0,\infty,2\theta\), and the local bounds must be equalities everywhere on all three. Thus \(A\) and \(st(t-2\theta s)\) have the same divisor. Their quotient trivializes \(L^{-1}\). In that trivialization,
\[
 A=st(t-2\theta s),\qquad
 2s^3j-2t^3p=(t+2\theta s)A=st^3-4\theta^2s^3t .
\]
In particular \(s^3(2j+4\theta^2 t)=t^3(2p+s)\). Since \(s,t\) have no common zero, \(2p+s\) is a section of degree \(r\) vanishing along the degree-\(3r\) divisor of \(s^3\). It is zero. Therefore
\[
 p=-s/2,\qquad j=-2\theta^2 t,\qquad d=-2\theta st.
\]
The line direction is determined by the marked parameter \(x\) alone. This contradicts the \(r\ge2\) distinct rulings over a general mark.

## Consequence for the order argument

For \(q\ge2\), if \(q<r\), interpolation gives \(3q+1\le b\le2q+3\). Only \(q=2,b=7\) remains. Transitivity of the matching then gives \(r=4\). The five-contact calculation of the proposed argument eliminates it. The \(q=1\) anti-diagonal argument is unchanged. Neither these inequalities nor the tangency calculation produce a mate for \(q\ge r\).
