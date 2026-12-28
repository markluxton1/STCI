# The square of a quartic and its socle residue

Assume an actual proper intersection of two sextics supported only on the fixed quartic in characteristic zero, with first line of degree \(-7\) and \(\deg D_2=3\). This argument allows every pencil order. The local identities can be checked using [three.py](three.py) with the constant group of [the replay](../README.md).

## Direct proof on the original complete intersection

Let \(P\) denote the homogeneous quartic of [the low-degree test](low.md), \(P_i\) the saturated layers on \(Z\), and \(E_i=P_i/P_{i+1}\). We use only [the low-degree test](low.md) up to the end of “The three simple poles”. On \(z=1\) take \(t=x\), \(v=y-t^3\), \(m=w-t^4+(1-3t/2)v\), \(D=t(t+2)\), \(a=t+4\). Then
\[
 p=P/z^4=-2D^3m+\tfrac34D^2v^2-3Da mv+a v^3-a^2m^2.
\]
This equality is exact. In the opposite coordinates \((w,4y,64x,256z)\) the homogeneous polynomial satisfies \(P'=2^{16}P\). On both charts \(m=3v^2/(8D)\) modulo generic order three. The low-degree test yields
\[
 A=[0]+[-2]+[\infty],\quad D_2=A,\quad D_3=A+B',\quad
 D_4=2A+B',\quad D_8=4A+2B',\quad A\cap B'=\varnothing.
\]
The class of \(P\) in \(E_3(4)\) has zero divisor \(A\). The uniformization of the support by these charts is understood throughout. Superscript primes refer to opposite chart expressions on the same scheme, with no invariance of \(Z\) assumed.

Use the following rational sections of \(\mathcal O_Z(8)=\omega_Z\), retaining \(P^2\) as a **homogeneous** section of degree eight.
\[
 f=\frac{v^2 P^2}{D^4},\qquad s_0=\frac{vP^2}{D^3},\qquad
 h(t)=\frac{9a}{4D},\qquad s=s_0-h(t)f .
\]
Since \(v\) frames \(E_1\), the divisor of \(v^2 P^2\) in \(E_8(8)\) on the finite chart is
\(D_8-2D_3+2A=4A\) there. Thus \(f\) is a regular frame of \(E_8(8)=\omega_C\), a constant nonzero multiple of \(dt\). A decisive point is that **\(s\) is regular in \(P_7(8)\)**. Regularity of \(s_0\) alone would be false.

### The correction at a pole

Work at either finite zero of \(D\). Here \(D\) is a nonzerodivisor restricting to a uniformizer, and \((D_2,D_3,D_8)=(1,1,4)\) coefficientwise. If a product of elements from \(P_{i_j}\) has total order eight, then it belongs to \(D^{4-\sum (D_{i_j})_p}P_8\) by the multiplication divisors. A product of total order nine vanishes. Put
\[
 n=v^2-\tfrac83 Dm\in P_3,\qquad
 X=\tfrac34 D n-\tfrac a3 mv\in P_3,\qquad
 Y=a v n-a^2m^2\in P_4 .
\]
Directly \(p=DX+Y\). After trivializing by \(z^8\), one obtains
\[
 s_0/z^8=vX^2/D+2vXY/D^2,\qquad f/z^8=v^2X^2/D^2.
\]
The first summand of \(s_0/z^8\) is regular. Its only questionable term is a multiple of \(v^3m^2/D\), which is regular because \(v^3m^2=\tfrac83D vm^3+v m^2 n\) and \(v m^2 n\in DP_8\). For the others the rule above gives
\[
 2vXY\equiv\tfrac{2a^3}3 v^2m^3\pmod {D^2P_8},
 \qquad
 v^2X^2\equiv\tfrac{a^2}9v^4m^2
 =\tfrac{8a^2}{27}D v^2m^3\pmod {D^3P_8}.
\]
Indeed the discarded products in the first congruence are multiples of \(v^2X n\) or \(D v n m^2\), of divisibilities at least two. In the second they are multiples of \(D v^3mn\) or \(D^2 v^2 n^2\), of divisibilities at least three and four. The last equality uses \(v^2=\tfrac83 Dm+n\) and \(v^2 m^2 n\in P_9=0\). As \((9a/4)(8a^2/27)=2a^3/3\), the two principal parts cancel. This proves regularity of \(s\), and its order gives membership in \(P_7(8)\) by saturation. The identical proof treats \(s'\).

### The two-chart residue needs only the triple

At the generic point, \(P^2\in P_6(8)\), so only the substitution modulo \(v^3\) matters. Write \(Y_0=t^3+v\), \(W=t^4+(3t/2-1)v+3v^2/(8D)\pmod {v^3}\), \(T=4Y_0/W\), \(V=64t/W-T^3\) and \(D'=T(T+2)\). Then
\[
 \frac{V}{(D')^3}
 =\frac{tW^2-Y_0^3}{8}\left(\frac{W}{Y_0(2Y_0+W)}\right)^3
 =-\frac{t^2}{4}\left(\frac v{D^3}+c(t)\frac{v^2}{D^4}\right)\pmod {v^3},
 \qquad
 c(t)=-\frac{3t^2+2t+28}{4t^3}.
\]
For example, with \(\ell=3t/2-1\) the first factor's numerator starts with \(-2t^5v+(t\ell^2+3t^5/(4D)-3t^3)v^2\). The ratio inside the cube has relative linear coefficient \(\ell/t^4-1/t^3-(2+\ell)/(t^3(t+2))\). Also \(D'\equiv 8D/t^3\) on \(C\). Using \(P'=2^{16}P\) gives
\[
 f'=2^{34}t^{-2} f,\qquad
 s_0'=-2^{30}t^2(s_0+c(t) f).
\]
In \(h(T)f'\) one may substitute \(T=4/t\), since \(P_8\) is killed by the nilradical. Hence
\[
 s'+2^{30}t^2s
 =-2^{30}t^2\left(c(t)+h(t)+16t^{-4}h(4/t)\right)f
 =-2^{30}t^2\left(\frac3{2t}+\frac4{t^2}+\frac2{t^3}\right)f.
\]
This generic identity extends on the whole overlap by regularity and purity, in particular at \(-2\). In \(H^1(\omega_C)\) the displayed cocycle is nonzero by its \(t^{-1}dt\) coefficient. It maps to zero in \(H^1(\omega_Z)\), being a difference of regular local sections of \(\omega_Z\). This contradicts functorial duality. Indeed \(H^1(\omega_C)\to H^1(\omega_Z)\) is dual to restriction of functions to \(C\), which surjects onto constants. Equivalently by [Stacks, Lemma 53.4.1(5)](https://stacks.math.columbia.edu/tag/0E31), its dual sends the identity of \(\omega_Z\) to the nonzero socle inclusion, spanning the one-dimensional target.

Thus the same obstruction can be computed without a change of ambient variety, an exceptional-divisor analysis, a choice of \(\gamma,\delta\), or fourth-order transition formulas. The term \(h\) records the necessary simple-pole correction to the rational lift obtained by squaring the quartic.
