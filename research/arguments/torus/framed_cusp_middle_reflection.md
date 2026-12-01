# Middle-coordinate reflection forces framed cusp descent

A symmetry of the embedded cut by \(zw\) can reverse the common
residue while fixing both physical endpoints. It may mix \(x,y\)
and change the quadric \(xy\). The equation-side residue transforms
before it is identified with the spectral coefficient, so the
conclusion uses the original \(xy\) frame.

## The first normal rows before spectral interpretation

Work over an algebraically closed field of characteristic zero.
Let \(F,G\) be a proper pair with entire ordered translated-quartic
cycle. Along the disjoint binary line \(z=w=0\), write
\[
 F=f_0+zp+wq'+O((z,w)^2),\qquad
 G=g_0+zr+ws+O((z,w)^2).
\]
The [embedded cut](two_endpoint_cut_frames.md#matching-the-two-equation-frames)
determines
\(\Theta=\operatorname{Res}_{f_0,g_0}(ps-q'r)\).
The [spectral bridge](spectral_jacobian_first_jet_bridge.md#4-the-first-moment-is-a-perfect-residue-pairing-of-first-jets)
identifies \(\Theta=2M_1\) for the original pair.

Suppose a point action with \(M\in\mathrm{GL}_2\) on \((x,y)\) and
\(N=\operatorname{diag}(\gamma,\eta)\) on \((z,w)\) preserves
the embedded \(zw\)-cut. Transport the equations by the inverse
point action. The two normal columns are pulled back by \(M^{-1}\)
and scaled by \(1/\gamma,1/\eta\), respectively. Changing variables
in the binary residue contributes \(\det M\). Thus equality of
the cuts gives
\[
                   \Theta=\frac{\det M}{\det N}\,\Theta .
\]
This uses the entire translated support only when interpreting the
residue of the original pair. In particular it does not require
the transformed equations to have the same type of support. If
the ratio is different from one, the framed cusp class is zero.
For ratio \(-1\), the comparison gives \([2]\beta(0)=0\) for
\(\beta(0)=-4M_1\), or equivalently \(H(\delta)^2=1\bmod\delta^2\)
for the original framed norm. This is torsion of the cusp class.
The [one-fixed-mark section](framed_norm_torsion_coalescence.md#torsion-over-the-conductor)
over the full coalescing family is a different condition.

## An actual cut fixed by reflection with no endpoint exchange

Put \(\rho=\sqrt{2}-1\), \(L_+=x+\rho y\) and \(L_-=y-\rho x\).
Take the middle-coordinate reflection
\[
 M(x,y)=2^{-1/2}(x+y,x-y),
\]
which has determinant \(-1\) and takes \(L_+\) to itself and
\(L_-\) to \(-L_-\). Set
\[
 \begin{aligned}
 f&=x^4-z^3w,&g&=y^4-zw^3,\\
 P&=f^2+14fg+g^2,&Q&=fg(f-g)^4,\\
 K&=z L_+^{15},&J&=z L_+^{23}+wL_+^{21}L_-^2,\\
 V&=Q+KP,& F&=P^6+JV,\qquad G=V^2.
 \end{aligned}
\]
Both generators have degree \(48\). The radical is \((f,g)\):
successive removal of powers and multiples reduces the support to
\(P=Q=0\), and on \(f=0,\ g=0,\ f=g\) the restriction of \(P\)
is \(g^2,\ f^2,\ 16f^2\), respectively. The binomial pair is
generically transverse on each of its four ordered quartics.
In the generic local ring of each branch, \(f,g\) are regular
parameters and the local length of \((P,Q)\) is \(12\).
Indeed the factors \(f,g,f-g\) of \(Q\) contribute \(2,2,4\cdot2\).
Since \((P,V)=(P,Q)\) and \(F\bmod V=P^6\),
multiplication of Cartier divisors gives length \(2\cdot6\cdot12=144\)
for \((F,G)\) on each branch. These branches exhaust Bézout.

Modulo \(zw\), \(P,Q\) become the binary forms
\[
 P_0=x^8+14x^4y^4+y^8,\qquad Q_0=(xy(x^4-y^4))^4.
\]
The reflection fixes \(P_0\) by expansion and fixes
\(xy(x^4-y^4)\) using \(xy\mapsto(x^2-y^2)/2\) and
\(x^4-y^4\mapsto 2xy(x^2+y^2)\). It fixes \(K,J\) as well.
Consequently it preserves the full embedded \(zw\)-cut and
acts with the required determinant ratio \(-1\).

The binary generator rows \(P_0^6,Q_0^2\) are independent.
Their first normal rows on the two planes are
\[
 \begin{array}{c|cc}
 &F&G\\ \hline
 z & Q_0L_+^{23}& 2Q_0 L_+^{15}P_0\\
 w & Q_0L_+^{21}L_-^2&0 .
 \end{array}
\]
The ranks two and one are preserved by linear coordinate changes
and constant row changes in the minimum generator space. Each
endpoint block spans its plane, since its saturated plane ideal
has no linear equations. A projective stabilizer of the cut
must preserve or exchange these planes and their support points.
It acts block-linearly on the longitudinal span and the binary
line. The ranks rule out exchanging the endpoints.

The greatest common divisor of the \(z\)-normal row space is
\(Q_0 L_+^{15}\), since \(P_0(-\rho,1)=\rho^8+14\rho^4+1\ne0\). The
\(w\)-normal row has \(L_+^{21}\). In both cases \(L_+\) is the
unique root of highest multiplicity. A diagonal action on either
plane must therefore scale \(x,y\) equally. Comparing the normal
and binary rows forces the same scaling on the endpoint
coordinate, so the projective action is trivial. A monomial
action fixing the endpoints and interchanging \(x,y\) is also
excluded. The zero-normal line on the \(w\)-plane forces it
to preserve \(Q_0\), so for \(x\mapsto a y,\ y\mapsto b x\)
one has \((a/b)^4=1\). Preserving \(L_+\) gives
\(a/b=\rho^2\), which is incompatible. The original degree-\(48\)
generator space also has no eigenline for the intrinsic sign
\((x,y)\mapsto(-x,-y)\): the independent binary rows are even,
and the independent \(z\)-normal rows are odd.

Each generic residual has length \(143\) in a quotient of a
two-dimensional regular local ring. Its nilpotence exponent
\(d_i\) is at least \(17\), since \(d_i(d_i+1)/2\) bounds that
length from above. The right side of the
[paired residual inequality](paired_residual_endpoint_bound.md#the-two-endpoint-costs)
is therefore at least \(6\cdot3\cdot17+7\cdot16-1=417\),
while its left side is \(4(48-4)=176\).

The weighted spectrum has the four fourth roots of unity with
equal weights, so \(H(t)=(1-t^4)^{576}\) on this same pair.
The two-moving-mark path \(b=-a\) gives exact identity. With one
mark fixed, \(H(\delta)-1\) has order four and its divided
difference has order three.
For a general cut without the reflection or another relation on
the mixed normal rows, the source implication remains open.
The [first-order endpoint test](nilpotent_endpoint_reflections.md)
can instead use an involution of a single completed local pencil
algebra carrying the ordered residue and marked Jacobian minor.

Independent review checked residue covariance, the entire
scheme cycle, both normal row spaces and the stabilizer analysis.
