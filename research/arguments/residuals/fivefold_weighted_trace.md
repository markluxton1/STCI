# The weighted connecting map from the embedded double to the fivefold

Over an algebraically closed field of characteristic zero,
let \(C=[s^4:s^3t:st^3:t^4]\subset\mathbf P^3\), and hypothetically
let \(Z\) be a proper singleton \((4,5)\) complete intersection
supported on \(C\). This degree pair is already excluded:
[R-0001](../../results/quartic_carrier_exclusion.md) governs the
quartic carrier, and Djaljapayan's [Theorem 1.1](https://arxiv.org/abs/2612.26121)
covers any smooth rational quartic with either equation of degree
at most four in characteristic zero. The independent contribution
here is an **early** obstruction: it uses only the embedded double,
with its forced numerical quotient, before any quartic classification
or final extension coefficient. The underlying ambient-ideal
connecting-map test also applies in arbitrary degrees.

## Numerical and linkage inputs

The [triple interpolation and layer classification](triple_quartic_interpolation.md)
establishes the curvilinear generic algebra \(k(r)[e]/(e^5)\)
using irreducibility of the quartic and restriction to \(Q\), and
the numerical consequences
\[
 E_i=P_i/P_{i+1},\quad L=E_1=\mathcal O(-7+\nu),\quad
 E_2=\mathcal O(-11),\quad E_4=\omega_C(-5)\simeq E_2^{\otimes 2},
 \quad E_2=L^2(\Delta),\quad \deg\Delta=3-2\nu,\quad\nu=0,1.
\]
Here \(P_i\) are saturated generic powers on \(Z\); the line
bundles use the quasiprimitive filtration
([Bănică–Forster, §3.5](https://www.math.lmu.de/~forster/eprints/multip_struct.pdf)).
The perfect multiplication pairing follows by relative CI
duality as in the [paired-layer argument](triple_quartic_interpolation.md#the-numerical-specialization-and-its-two-chart-gluing).
The twists in parentheses are ambient, of degree four per twist
on \(C\); bare degrees \(\mathcal O(n)\) below refer to \(\mathbf P^1\).
These numerical consequences are not additional hypotheses on the
generic-triple interpolation outside the fivefold setting.

Write \(D,Y\) for the double and triple cut out by \(P_2,P_3\).
They are linked in \(Z\) by generic annihilation and saturation.
The Noether sequence
([Franco--Kleiman--Lascu, Prop. 2.3](https://arxiv.org/pdf/math/0003075))
gives
\[
 H^0(\mathcal I_Y(3))\simeq H^0(\omega_D(-2))
 \simeq H^1(\mathcal O_D(2))^*=0.
 \tag{1}
\]
Indeed the CI Koszul sequence gives
\(H^0(\mathcal I_Z(3))=H^1(\mathcal I_Z(3))=0\),
and the two layers of \(\mathcal O_D(2)\) have degrees \(8,1+\nu\).
No ideal cohomology vanishing on \(Y\) is assumed.

## Intrinsic sequence on ambient ideals

Let \(I=\mathcal I_C,\ J=\mathcal I_D\). In local normal
coordinates \(e,m\) one has \(I=(e,m), J=(e^2,m)\).
Put weight one on \(e\) and weight two on \(m\). Set
\[
 W_3=IJ,\quad W_4=J^2,\quad W_5=IJ^2,\quad
 U=J/IJ=N_{D/\mathbf P^3}^*|_C .
\]
Multiplication identifies \(W_3/W_4=L\otimes U\) (generators
\(e^3,em\)) and \(W_4/W_5=\operatorname{Sym}^2U\) (generators
\(e^4,e^2m,m^2\)). The triple gives a quotient \(q:U\twoheadrightarrow E_2\).
The boundary of the sequence with middle term \((W_3/W_5)(5)\)
has zero composite
\[
 H^0((L\otimes U)(5))\xrightarrow{\partial}
 H^1((\operatorname{Sym}^2U)(5))
 \xrightarrow{H^1(\operatorname{Sym}^2q(5))}H^1(\omega_C).
 \tag{2}
\]
Proof: differences of local lifts lie in \(W_4(5)\).
By generic order and purity, \(W_5\) vanishes on \(Z\), and \(W_4\)
maps into \(P_4\). Their cocycle there is computed by
\(\operatorname{Sym}^2q\) via \(E_2^{\otimes2}=P_4\).
As a cocycle in \(\omega_Z=\mathcal O_Z(5)\) it is a coboundary.
The inclusion \(H^1(\omega_C)\to H^1(\omega_Z)\) is injective
by duality because \(H^0(\mathcal O_Z)\to H^0(\mathcal O_C)\)
is onto constants. This proves (2).

In fact **the entire map \(\partial\) must vanish**, a condition
depending only on \(C\subset D\subset\mathbf P^3\).
The generators give
\[
 0\to L^2\to U\to\ker(N_C^*\to L)\to0.
\]
Thus \(\deg U=-21+\nu\); the kernel of \(q\) has degree \(-10+\nu\).
The extension of \(E_2\) by \(\ker q\) splits since
\(H^1(\mathcal O(1+\nu))=0\):
\[
 U\simeq\mathcal O(-11)\oplus\mathcal O(-10+\nu).
\]
The quotient \(q\) is unique up to scalar, since
\(\operatorname{Hom}(\mathcal O(-10+\nu),\mathcal O(-11))=0\).
The three degrees of
\((\operatorname{Sym}^2U)(5)\) are \(-2,-1+\nu,2\nu\);
\(H^1(\operatorname{Sym}^2q(5))\) is an isomorphism. This also
clarifies why retaining only the cubes of the conormal quotient
does not suffice. The middle term of the connecting sequence
lives on the ambient scheme, not necessarily on \(C\).

## Shared chart computation and residue criterion

Use the balanced charts, \(R,S,e,m\), \(V=R+3rS/2\), \(W=R+rS/2\),
and transition correction \(P\) of the
[triple interpolation owner](triple_quartic_interpolation.md).
In particular on \(z=1\), \(r=x,\ v=y-r^3,\ u=w-r^4-3rv/2\);
on \(w=1\), \(X=y/w,\ u'=(x/w-X^3)/2,\ v'=2z/w+X^4-3(x/w)X\).
The quotient on the generic triple gives \(m=\phi e^2\);
if \(g\) is the affine defect polynomial, trivialize \(E_2\)
so that \(q(e^2)=g,\ q(m)=g\phi\). The poles of \(\phi\)
on each chart give the defect with multiplicity. The shared
gluing calculation reads
\[
 P=r^{7+\nu}[e^2]m'\big|_{u=Re,v=Se},\qquad
 \phi_\infty(1/r)=r^{7-3\nu}(\phi+P),
\]
where \(X\) varies in the reversed forms defining \(m'\) and
\(e'=r^{\nu-7}e\) modulo \(J\).

Take polynomial local lifts \(s_0,s_\infty\) of weight at
least three of the same section of \((W_3/W_4)(5)\). First
cancel their weight-three part in \(w^5s_\infty-s_0\), *before*
passing to the triple. If the weight-four part is
\(a_0e^4+a_1e^2m+a_2m^2\), the necessary vanishing (2) is
\[
 [r^{-1}]\,g^2(a_0+a_1\phi+a_2\phi^2)=0.
 \tag{3}
\]
This is the ordinary two-chart description of \(H^1(\mathcal
O(-2))\); \(g,g\phi\) are regular and the coefficient is
unchanged by polynomial changes of lift. This trace is the
Serre-dual trace on \(H^1(\omega_C)\), not the global Euler–Jacobi
residue formula. In particular one need not calculate any
fourth-order extension of the embedded triple.

## Moving direction: three tests, exact elimination, cubic

For \(\nu=1\), write \(R=a+br,\ S=c+dr,\ \delta=ad-bc\ne0\).
Take
\[
 e=(du-bv)/\delta,\quad e'=(-cu'+av')/\delta,\quad
 m'=(b+aX)v'-(d+cX)u'.
\]
Reverse the endpoints if needed so the single defect \(p\)
is finite; \(g=r-p\). With \(A=2ad,\ B=2b+c,\ t=2b-c\),
let \(X_j=8[r^{-j}]P\) for \(j=1,2,3\):
\[
 X_1=d(A+t^2-3Bt+5B^2),\quad
 X_2=B(4A+t^2+2B^2),\quad
 X_3=2a(A+t^2+3Bt+5B^2).
\]
The gluing condition \(\phi+P=O(r^{-4})\) gives
\(X_1\ne0,\ pX_1=X_2,\ pX_2=X_3\), so \(d\ne0\).
Normalize \(d=1\), keeping \(B\) arbitrary, and then
\(\phi=-3(r+2B-t)/8-X_1/(8g)\).
This includes \(p=0\) and \(B=0\).

Use \(s_0=r^i e^3,\ s_\infty=X^{2-i}e'^3\), \(i=0,1,2\).
Let \(J_1=-W/r^5\) and let \(T\) be the coefficient of \(e^2\)
in \(r^6(-cu'+av')\) on the straight displacement
\(u=Re,v=Se\). Expanding the displayed chart coordinates gives
\[
 X=r^{-1}+J_1e+\cdots,\qquad
 r^6e'=e+(Te^2+m/r)/\delta+\cdots
\]
in weighted order. Then (3), multiplied by \(16\delta\), is
\[
 16[r^{-1-i}]g^2\left(
 \delta(5V/r^4+(2-i)rJ_1)+3T+3\phi/r\right)=0,\quad i=0,1,2.
 \tag{4}
\]
Substitute \(a=A/2,\ b=(B+t)/4,\ c=(B-t)/2\).
The lexicographic Gröbner basis over \(\mathbb Q\) of the
three polynomials (4), the two gluing equations, and \(hX_1-1\),
in variable order \(h,A,p,t,B\), is, up to constant normalization,
\[
 (6B^2h-1,\ A-B^2,\ p-B,\ t).
 \tag{5}
\]
The exact computation is reproduced by the accompanying checker,
including direct substitution verifying all input equations
at the displayed solutions. No restriction to the interior
classification or to an irreducible interpolating quartic is made.

Thus \(B\ne0\); rescaling \(r\) and the frame yields
\(A=B=p=1,\ t=0\) and \(\phi=-3r(r+1)/(8(r-1))\).
Put \(K_0=zy^2-x^2w,\ H=z^2y-x^3,\ J_0=y^3-xw^2\).
The cubic
\[
 K=H+J_0-2K_0+(z+x-y-w)Q
\]
has expression modulo \(W_3\) on \(z=1\)
\[
 2(r^3-1)((r-1)m+3r(r+1)e^2/8).
\]
It vanishes on the generic triple and hence everywhere on the
pure closure \(Y\), contradicting (1). This uses only the trace
conditions and a cubic check, not the quartic rank classification.

## Constant direction: a mixed section

For \(\nu=0\), \(L^3(5)=\mathcal O(-1)\) has no sections.
The gluing calculation for \(R=a,S=c\) is
\[
 P=\frac{3(2a+cr)(4a^2+c^2r^2)}{8r^5}.
\]
As in the triple classification, \(g\) is a binary cubic
with \(g\phi\) polynomial, \(g(\phi+P)=O(r^{-4})\).
The coefficients at degrees \(2,3,4\) of
\(g(2a+cr)(4a^2+c^2r^2)\) vanish. Multiplication by
\(2a-cr\) implies \(a^4[r^3]g=c^4g(0)=0\).
If \(ac=0\) the actual defect is degree two, inconsistent
with the fivefold data. Otherwise normalize
\[
 R=1,\quad S=2,\quad g=r(1-r),\quad
 \phi=3/g,\quad P=3(1+r)(1+r^2)/r^5.
\]
The third zero of the binary cubic \(g\) is at infinity.
Take \(e=u,\ m=v-2u\) and the analogous primed frame.
Use the mixed section
\[
 s_0=em,\qquad s_\infty=X^6e'm'-3(X+X^2+X^3+X^4)e'^3.
\]
In weight three \(w^5s_\infty\) starts with
\(em+Pe^3-Pe^3=em\). For weight four substitute
\(u=e,v=2e+m\) in the chart formulas, using weight one for
\(e\), two for \(m\). Applying \(\operatorname{Sym}^2q\)
as in (3) gives
\[
 \frac{(r-1)(9r^6+4r^5+9r^4-4r^3-2r^2+2)}{2r^7}.
\]
Its \(r^{-1}\) coefficient is \(-5/2\), contradicting (2).
No endpoint smoothness assumption is required. This obstruction
is missed by testing pure powers alone.

## Arbitrary-degree ambient-ideal criterion

Let \(Z\) be a proper CI of degrees \((a,b)\) with
sole reduced support a smooth connected curve \(C\). Write
\(k=a+b-4\) and let \(\ell\ge2\) be the largest exponent
with nonzero \(\ell\)-th power of the generic transverse maximal
ideal. The power is the one-dimensional Artin CI socle; in the
curvilinear case \(\ell\) is one less than the generic multiplicity.
Let \(I=\mathcal I_C\), \(J\) be the ambient inverse image of
the saturated square in \(\mathcal O_Z\), and define
\[
 I^2\subset J\subset I,\qquad
 W_{2j}=J^j,\quad W_{2j+1}=IJ^j.
\]
The end quotients \(W_i/W_{i+1}\) are sheaves on \(C\)
since \(I W_i\subset W_{i+1}\). Generic order and purity imply
\(W_{\ell+1}\) vanishes in \(\mathcal O_Z\) and \(W_\ell\)
maps into \(\operatorname{Ann}_{\mathcal O_Z}(I)=\omega_C(-k)\).
Denote the induced map by \(\mu:W_\ell/W_{\ell+1}\to\omega_C(-k)\).
It need not be an everywhere-surjective sheaf map. The same
cocycle and trace argument as (2) gives
\[
 H^0((W_{\ell-1}/W_\ell)(k))\xrightarrow{\partial}
 H^1((W_\ell/W_{\ell+1})(k))
 \xrightarrow{H^1(\mu(k))}H^1(\omega_C)
 \quad\text{with zero composite}.
 \tag{6}
\]
Here the connecting sequence has middle term
\((W_{\ell-1}/W_{\ell+1})(k)\). In particular \(\partial\)
cannot be surjective: ordinary powers \(I^\ell\subset W_\ell\),
\(I^{\ell+1}\subset W_{\ell+1}\) induce a map
\[
 \operatorname{Sym}^\ell N_C^*\to \omega_C(-k)
\]
which is nonzero generically. Serre duality gives an onto
map on \(H^1\) after twisting by \(k\), since the dual map
on \(H^0(\mathcal O_C)\) is nonzero. More precisely the image of
\(H^1((\operatorname{Sym}^\ell N_C^*)(k))\) in the middle
space of (6) is not contained in \(\operatorname{im}\partial\).
This tests only \(I,J,\ell,k\).

For a curvilinear structure and \(\ell=2j\), \(\mu\) factors
through \(\operatorname{Sym}^j q\) and the product
\(E_2^{\otimes j}\to\omega_C(-k)\); for \(\ell=2j+1\) also
include a factor \(L\). The last multiplication can have
an unknown zero divisor. The perfect middle self-pairing
eliminates this ambiguity at \(\ell=4\), with the stronger
full boundary vanishing proved above for the specified fivefold.
Transverse embedding dimension two gives \(J=I^2\) (this
square is already pure and equals the generic saturated-square
preimage), so the general filtration becomes ordinary powers.
The test may be inconclusive (e.g. zero source in (6)); it is
not a classification of arbitrary-degree CI structures.

## Exact quartic count and verification

For the hypothetical fivefold set \(m_D=h^1(\mathcal I_D(1))\).
Noether linkage gives
\[
 h^0(\mathcal I_Y(4))=1+h^1(\mathcal O_D(1))
 =2-\nu+m_D.
\]
Here \(h^0(\mathcal O_D(1))=4+m_D\) and
\(\chi(\mathcal O_D(1))=3+\nu\). In particular the missing
linear section on \(C\) need not lift to \(D\); do not set
\(m_D=0\) without a separate argument, since the lower bound is all
that the earlier dimension count needs.

Source: STCI-fivefold-trace.tex, "From the double to the fivefold."
Exact checker: [verify_fivefold_trace.py](../../computations/verify_fivefold_trace.py)
uses SymPy exact arithmetic in characteristic zero. Run
`python3 research/computations/verify_fivefold_trace.py` from the
repository root. It verifies the chart coefficients, ideal
equality (5), cubic through order two, and mixed residue \(-5/2\);
these computational identities are confirmed by exact replay.
The [multiplicity-five notebook](quasiprimitive_multiplicity_five.md)
records other numerical and terminal obstructions; the present
one is independent of those terminal conditions.
