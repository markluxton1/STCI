# Which equations give contact on a smooth carrier?

Let \(k\) be algebraically closed of characteristic zero and
\(C=[s^4:s^3t:st^3:t^4]\subset P=\mathbf P^3_k\), with ideal sheaf \(I\).
Fix a degree-\(a\) surface \(S=V(F)\) smooth at every point of \(C\) and
containing \(C\). Then \(C\) is Cartier on \(S\). For a second surface
\(V(G)\) meeting \(S\) properly, its generic intersection multiplicity
along \(C\) is the order of \(G|_S\) in this Cartier ideal. Order at least
\(m\) means that \(V(G)\) contains the whole embedded neighborhood
\(V(F,I^m)\). Indeed the order at the generic point gives divisibility
by the Cartier equation of \(mC\) on the regular surface near \(C\).

## Contact sections when the mate has degree at most the carrier degree

Write \(A_{b,m}=H^0(P,I^m(b))\), using sheaf powers. For \(1\le b\le a\)
and \(m\ge1\), restriction gives a surjection
\[
  A_{b,m}\longrightarrow H^0(S,\mathcal O_S(b)(-mC)).
  \tag{1}
\]
It is an isomorphism except at \(b=a,\ m=1\), where its kernel is \(kF\).
In particular, if \(m\ge2\), a degree-\(b\) equation has contact at least
\(m\) on \(S\) precisely when it belongs to \(A_{b,m}\) for \(b<a\), or
when \(G-cF\in A_{a,m}\) for a unique constant \(c\) for \(b=a\).

Locally on \(C\), complete \(F\) to regular generators \((F,v)\) for \(I\).
Reduction modulo \(F\) sends \(I^m\) to \((v^m)\), with kernel \(FI^{m-1}\).
Off \(C\) this is ordinary hypersurface restriction. Thus the exact sequence is
\[
 0\longrightarrow I^{m-1}(b-a)\xrightarrow{F} I^m(b)
 \longrightarrow\mathcal O_S(b)(-mC)\longrightarrow0. \tag{2}
\]
For \(n\ge1,\ t\le0\), \(H^0(I^n(t))=H^1(I^n(t))=0\).
Indeed the positive-order layers of \((\mathcal O_P/I^n)(t)\) on \(C\)
are \(\mathcal O_{\mathbf P^1}(4t-7j)^{\oplus(j+1)}\), \(1\le j<n\),
by the [conormal splitting](../../results/quartic_conormal_characteristic_jump.md).
They have no sections. Restriction of ambient sections therefore supplies
all sections of the neighborhood, namely constants at \(t=0\) and zero for
\(t<0\). Now use \(H^1(P,\mathcal O_P(t))=0\). For \(m=1\) the left term
in (2) is simply \(\mathcal O_P(b-a)\). This proves (1).

Sequence (2) holds in every degree. When \(b>a\) and \(m\ge b-a+2\),
the same restriction is again an isomorphism. Indeed the quadric flag gives
\(H^0(I^n(t))=H^1(I^n(t))=0\) for \(n>t\ge0\), here
\(n=m-1,\ t=b-a\). The unique representative in \(A_{b,m}\) differs from
the original equation by \(F\) times a degree-\((b-a)\) form.
[Finite quadric-flag bound](../equations/global_equation_jets.md#an-explicit-family-bound-from-a-quadric-flag).

Two surfaces both smooth along \(C\) can consequently have generic contact
of order at least two only in equal degrees. In that case \(c\ne0\), and
\((F,I^m)=(G,I^m)\) exactly when the contact order is at least \(m\)
for \(m\ge2\). Thus (1) compares the two neighborhoods as subschemes
of the same projective space.

## Which leading coefficients occur on the carrier?

Put \(E=I/I^2\), \(L=N^*_{C/S}\simeq\mathcal O_{\mathbf P^1}(4a-14)\),
and write \((b)\) for an ambient twist, of degree \(4b\) on \(C\).
The first symbol \(f\) of \(F\) gives the subbundle
\(\mathcal O_{\mathbf P^1}(-4a)\subset E\) with quotient \(L\).
Whenever the restriction (1) is onto, the order-\(m\) coefficients of
actual degree-\(b\) equations on \(S\) form the image of the composite
\[
 A_{b,m}\xrightarrow{\sigma_{b,m}}H^0(C,\operatorname{Sym}^m E(b))
 \longrightarrow H^0(C,L^m(b)).
\]
In a balanced frame write \(f=(p_0,p_1)\), two binary forms of degree
\(4a-7\) without a common zero. Up to scale the second arrow substitutes
\((-p_1,p_0)\) for the two normal variables. Thus a candidate coefficient
must equal \(\sum_{i=0}^m B_i(-p_1)^i p_0^{m-i}\), with \(B_i\) of degree
\(4b-7m\) and their tuple in the ambient symbol image.
For \(m\ge2\) and \(m-1>b-a\), the second arrow is injective. Multiplication
by \(f\) identifies the kernel sheaf with \(\operatorname{Sym}^{m-1}E(b-a)\),
which has no sections. Thus every condition in the ambient symbol image
still constrains the carrier coefficient. The surface \(S\) is integral.
In a factorization of \(F\), one factor contains \(C\) and any further positive-degree factor meets
\(C\), making their product singular there. Every nonzero coefficient in
this image therefore occurs for a proper pair.

For \(b\ge3m\), \(H^1(C,\operatorname{Sym}^m E(b))=0\). Hence the
codimension of the composite image in \(H^0(C,L^m(b))\) is
\[
 m\bigl(7m-8+4(a-b)\bigr)+\operatorname{codim}\operatorname{im}\sigma_{b,m}
 \qquad(m\ge2,\ 3m\le b,\ m-1>b-a). \tag{3}
\]
The first summand is \(h^1(C,\operatorname{Sym}^{m-1} E(b-a))\).
The second is \(6m-1\) at \(b=3m\), \(2m+1\) at \(b=3m+1\), and zero at
\(b\ge3m+2\). Thus even for two equations of the same degree
\(d\ge3m+2\), precisely \(m(7m-8)\) conditions remain on the coefficient
on \(S\), including twelve for \(m=2\). At the two boundary degrees the
cubic graph gives the actual restrictions on the symbol.
[Boundary coefficient tests](diagonal_and_transverse_contact.md#which-first-normal-symbols-are-actual-equations).
[Ambient symbol images](../equations/global_equation_jets.md#actual-leading-symbols-a-small-degree-margin-removes-the-first-obstruction).

## Sharp range of generic contact

For \(a\ge3,\ 2\le b\le 2a-2\), the generic multiplicities of proper pairs
\((F,G_b)\) containing \(C\) are precisely \(1,\ldots,\lfloor b/2\rfloor\).
Indeed \(A_{b,m}=0\) for \(b<2m\), by the
[quadric flag calculation](../equations/global_equation_jets.md#exact-global-freedom).
At \(m=\lfloor b/2\rfloor+1\), (1) gives the upper bound for \(b\le a\).
For \(a<b\le2a-2\) one has \(m-1>b-a\), so the same conclusion follows
from (2). In particular the unique containing
quadric \(q=x_0x_3-x_1x_2\) has order exactly one on \(S\), since
\(a\ge3\) and \(S\) is integral. For each indicated \(j\), take
\(G=q^j\ell^{b-2j}\) with any nonzero linear form \(\ell\). No plane
contains \(C\), so this proper pair has order exactly \(j\). For equal
degrees and \(j\ge2\), the mate \(F+G\) is itself smooth along \(C\)
and gives the same intersection. A cubic carrier gives maxima \(1,1,2\)
for \(b=2,3,4\). If \(a=2\) the only carrier is \(V(q)\), and no mate of
degree at most two through \(C\) meets it properly. For \(a\ge3\) the
smallest residual degree in the range \(2\le b\le2a-2\) is consequently
\(ab-4\lfloor b/2\rfloor\). The nef divisor \(3H-C\) gives a residual
bound on a smooth carrier for arbitrary mate degree.
[All-degree residual bound](../carriers/normalization_residual_capacity.md#4-a-uniform-residual-floor-when-a-carrier-is-smooth-along-c).
If \(S\) is smooth along its entire quadric section the sharp half-degree
bound holds for every \(b\ge2\). [Intersection matrix and even-degree equality](../curve/normalization_residual_capacity.md#every-carrier-smooth-along-its-entire-quadric-section).

In equal degree \(d\ge3\) all extremizers follow from (1) and the fixed
quadric factors in \(A_{d,\lfloor d/2\rfloor}\). Modulo \(F\), for
\(d=2k\) they are the nonzero multiples of \(q^k\). For \(d=2k+1\) they
are the nonzero classes \(q^{k-1}K\) with \(K\) any cubic through \(C\).
At \(d=3\) this excludes exactly \(K\in kF\).

## A quartic and a quintic at the first unequal twist

Take
\[
 F=x_1^4+x_2^4-x_0^3x_3-x_0x_3^3,\qquad H=x_0^2x_2-x_1^3,\qquad
 G=\frac{x_1^2F-H^2-x_2^2q^2}{x_0}.
\]
At \(x_0=0\) the numerator vanishes identically, so \(G\) is a homogeneous
quintic. The quartic is smooth. Its partials in \(x_1,x_2\) force
\(x_1=x_2=0\) at a singular point, and the other partials then have no
projective common zero in characteristic zero.

The identity \(x_0G=x_1^2 F-H^2-x_2^2q^2\) gives
\(\sigma_{5,1}(G)=s^2t^2\,\sigma_{4,1}(F)\) first on \(x_0\ne0\),
hence on \(C\). The multiplier \(s^2t^2\) is the missing section of the
ambient linear series \(\langle s^4,s^3t,st^3,t^4\rangle\). Thus no
ambient linear form \(M\) gives \(G-MF\in A_{5,2}\). Nevertheless
\(G|_S\) has order exactly two. At \([1:0:0:0]\) the differential of
\(H\) on \(S\) is \(dx_2\), a generator of the Cartier conormal there,
and \(x_2=0\). The coefficient of \(-H^2-x_2^2q^2\) in \(L^2\) is
therefore nonzero at that point. This also verifies properness. The quintic
is singular at the two endpoints of \(C\), where its first symbol vanishes.
At \(b=a+1\) the only order at which restriction can fail to be onto is
two. For \(m=1\) the kernel consists of the linear multiples of \(F\),
and for every \(m\ge3\) the representative is unique by (2).
