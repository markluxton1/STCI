# Characteristic-two quartic intersection: explicit conormal filtration

**Status:** independently checked local algebra and transition of the first normal direction; mathematical working note, not a new obstruction in characteristic zero. 2026-10-28.

## Construction

Let \(k\) have characteristic 2, and let
\[
C=\{[s^4:s^3t:st^3:t^4]\}\subset\mathbb P^3,
\quad F=x_1^4-x_0^3x_3,\quad G=x_2^4-x_0x_3^3.
\]
On \(U_0=\{x_0\ne0\}\), set \(T=x_1/x_0\), \(u=x_3/x_0-T^4\), and \(v=x_2/x_0-T^3\). Then \(F/x_0^4=-u\), while modulo \(u\),
\[
G/x_0^4=(T^3+v)^4-T^{12}=v^4.
\]
Hence \(Z=V(F,G)\) has coordinate ring \(k[T,v]/(v^4)\) on \(U_0\). On \(U_3=\{x_3\ne0\}\), put \(S=x_2/x_3\), \(u'=x_0/x_3-S^4\), \(w=x_1/x_3-S^3\); then \(G/x_3^4=-u'\) and \(F/x_3^4=w^4\) modulo \(u'\). Thus \(Z\cap U_3=\operatorname{Spec}k[S,w]/(w^4)\).

Since \(V(F,G)\) cannot meet \(x_0=x_3=0\) (then \(x_1=x_2=0\)), these charts cover \(Z\). The reduced support is \(C\), and the generic multiplicity is four. There is no residual curve.

## Graded pieces

Let \(J=I_{C/Z}\). Locally \(J=(v)\) or \((w)\), and \(J^4=0\). On the overlap, writing \(T=t\) on the reduced curve, \(x_3=t^4\), and \(x_2=t^3+v\), we have modulo \(v^2\):
\[
S=\frac{x_2}{x_3}=t^{-1}+t^{-4}v,
\quad w=\frac{x_1}{x_3}-S^3
\equiv t^{-3}-(t^{-1}+t^{-4}v)^3
\equiv t^{-6}v\pmod{v^2}.
\]
Here the coefficient of the linear term is \(3=1\) in characteristic 2. Consequently \(J/J^2\cong\mathcal O_{\mathbb P^1}(-6)\), and multiplication gives
\[
J^j/J^{j+1}\cong \mathcal O_{\mathbb P^1}(-6j),\quad j=0,1,2,3.
\]
There is no torsion in these graded pieces. Therefore
\[
\chi(\mathcal O_Z)=\sum_{j=0}^3(1-6j)=4-36=-32,
\qquad p_a(Z)=1-\chi(\mathcal O_Z)=33.
\]
This agrees with the complete-intersection genus \(p_a(4,4)=1+\tfrac12(4\cdot4)(4+4-4)=33\).

## Interpretation and limitation

The degree budget is \(-6-12-18=-36\), realized entirely by the torsion-free graded pieces. The characteristic-two splitting \(N^\vee_{C/\mathbb P^3}\simeq\mathcal O(-6)\oplus\mathcal O(-8)\) makes this especially transparent. In characteristic zero \(N^\vee\simeq\mathcal O(-7)^2\), so this particular globally defined order-one normal direction cannot be transported unchanged. **This is not an obstruction to other characteristic-zero thickening structures, nor to STCI in other bidegrees.**

## Further work

1. Describe the extension data of the filtered algebra \(\mathcal O_Z\), not just its associated graded, from the nonlinear transition between \(v\) and \(w\).
2. Compare the degree \(-36\) budget with hypothetical characteristic-zero \((4,4)\) curvilinear filtrations, tracking torsion and the inability to split \(\mathcal O(-6)\) off \(N^\vee\).
3. For larger degrees, separate the genus of the complete intersection from the genus and intersection corrections of residual curves; do not assume support only on \(C\).
