# One actual collision: reduced support, linkage, jets and spectral weights

Work over an algebraically closed characteristic-zero field \(k\), with
coordinates \([z:x:y:w]\). This control follows the same proper homogeneous
CI through a full paired-support collision. Its purpose is to distinguish
the corrections in the [relative first-jet comparison](relative_chow_source_jets.md),
not to seek another example of vanishing in an already covered family.
The quartic family and its cycle are inherited from the
[fixed-carrier proof](fixed_carrier_chow_arrangements.md#an-actual-partial-collision-in-characteristic-zero).
Independent correctness review reconstructed the additional comparisons
and checked this written state, including the explicit quintic jet.

## The actual source and its Hilbert extension persist

Put \(R=k[[\varepsilon]]\), \(c=-4+\varepsilon\), and
\[
 F=y^4-zw^3,\qquad
 G_c=x^4+c z^2xy-(1+c)z^3w,\qquad
 \mathcal A=R[z,w,x,y]/(F,G_c).
 \tag{CC1}
\]
In the fiber variables \(x,y\), these monic polynomials have coprime
leading monomials \(y^4,x^4\) for a degree order. They form a Gröbner
basis over \(R[z,w]\), so \(\mathcal A\) is free of rank \(16\) on
\(x^iy^j\), \(0\le i,j<4\). The central binary ideal is always
\((x^4,y^4)\). Both first \((z,w)\)-normal equation layers vanish.
Thus the actual cyclic Hilbert family extends through the projection
origin for every parameter value, and its marked residue is zero.

For
\[
 C_q=[s^4:q s^3t:st^3:t^4],
 \qquad [w_i:u_i:v_i]=[q^4:q:1],
\]
the spectral equation is
\[
 P_c(q)=q^4+cq-(1+c)=0.
 \tag{CC2}
\]
All roots near this trait are nonzero. Generic roots are distinct, whereas
\[
 P_{-4}(T)=(T-1)^2(T^2+2T+3).
 \tag{CC3}
\]
Writing \(a_\pm=-1\pm\sqrt{-2}\), the special cycle is
\(2[C_1]+[C_{a_+}]+[C_{a_-}]\). The paired coordinates, not only their
spectral projections, coalesce at \(q=1\).

## Two different closures and the once-linked curve

The generic source is reduced. Since \(\mathcal A\) is \(R\)-flat,
it is itself reduced: a nilpotent maps to zero generically and hence is
parameter torsion. Consequently the flat closure of the whole generic
reduced support is \(\mathcal A\), although \(\mathcal A_0\) is not reduced.
In the relative-jet notation,
\[
 D=\operatorname{Nil}(\mathcal A)=0,\quad C=\mathcal A,\quad
 H=\operatorname{Nil}(\mathcal A_0)\ne0.
 \tag{CC4}
\]
Every projection-filtration Tor correction vanishes here because
\(C/(z,w)^rC\) is \(R\)-free. The special-reduction correction \(H\)
does not vanish.

Let \(Y=(\operatorname{Proj}\mathcal A_0)_{\mathrm{red}}\).
It has three quartic components and degree \(12\). Linking the family
once to its fixed smooth branch \(C_1\) commutes with specialization by the
[relative proper-CI linkage theorem](../residuals/residual_liaison.md#21-the-once-linked-curve-is-flat-through-multiplicity-jumps).
Generically the linked curve consists of the other three simple branches;
at the special fiber its cycle is \(C_1+C_{a_+}+C_{a_-}\).
The linked fibers are pure locally Cohen--Macaulay and generically
reduced, hence reduced. The special once-link is therefore exactly \(Y\).
This once-linked flat family differs from the flat closure of the
*whole* generic reduced support.

Linking the entire special reduced union \(Y\) back in the special CI
leaves the reduced \(C_1\). The fixed-pair linkage identification gives
\[
 \widetilde H\simeq\omega_{C_1}(-4).
 \tag{CC5}
\]
Thus the collision nilpotents have a concrete residual-cohomology source.
This is a special-fiber identification, not a general relative
colon/base-change theorem for a moving reduced union.

Since \(H\subset\mathcal A_0\) has no cone-vertex torsion, its degree-\(d\)
part injects into
\(H^0(C_1,\omega_{C_1}(d-4))=
H^0(\mathbf P^1,\mathcal O(4d-18))\). Thus \(H_d=0\) for \(d\le4\).
This correction cannot add quartic classes; degree five is its first
possible degree.

That first possible degree really does add an effective first jet. The quintic
\[
 K_5=x^3yw+zxy^3+zx^2w^2-3z^2y^2w
\]
restricts on \(C_q\) to
\((q^3+q^2+q-3)s^{10}t^{10}\), so it vanishes on all three reduced
special components. Its center is zero and
\[
 K_5\equiv zxy^3+wx^3y\pmod{(z,w)^2}.
\]
Both coefficients survive in \(k[x,y]/(x^4,y^4)\). Thus its class in
\(H\) has a nonzero effective first jet. An element of \((F,G_{-4})_5\)
with zero center has linear cofactors involving only \(z,w\), whose
effective first jets vanish; hence this class cannot be removed by the
actual CI equations. This is a degree-five support-jet jump. The marked
source generators have degree four and retain zero first jets.

## The missing spectral weight is exactly the collision nilpotent

At the generic projection slice, put \(Q=m_{xy/(zw)}\).
The actual rank-\(16\) characteristic polynomial is \(P_c(T)^4\);
each translated quartic supplies four copies of its spectral value.
At the special fiber, the exact sequence
\[
 0\longrightarrow H\longrightarrow\mathcal A_0
 \longrightarrow(\mathcal A_0)_{\mathrm{red}}\longrightarrow0
\]
becomes an exact sequence of finite-dimensional \(k(z,w)\)-spaces with
operator \(Q\). Hence
\[
 \chi_{\mathcal A_0}(T)
 =\underbrace{(T-1)^4}_{\chi_H(T)}
  \underbrace{\bigl((T-1)(T^2+2T+3)\bigr)^4}
              _{\chi_{(\mathcal A_0)_{\mathrm{red}}}(T)}.
 \tag{CC6}
\]
The actual weighted moment is \(2+a_++a_-=0\). The reduced union instead
has moment \(1+a_++a_-=-1\); the collision nilpotent contributes the
missing \(+1\), or trace \(4\) before quartet normalization.
Discarding it would manufacture a nonzero moment for the replacement
object. The actual source determinant has no specialization correction.

This reconciles the linkage and spectral accounts: the same \(H\) is
visible as \(\omega_{C_1}(-4)\) projectively and as the lost spectral
factor after generic projection. It is not the finite section-hull
quotient at the projection origin.

## The branch map explains the correction locally

Put \(\delta=q-1\). The exact expansion is
\[
 P_{-4+\varepsilon}(1+\delta)
 =\delta(\varepsilon+6\delta+4\delta^2+\delta^3).
\]
At the generic point of \(C_1\), Hensel factorization gives a second
root \(\eta=-\varepsilon/6+O(\varepsilon^2)\). After eliminating the
smooth carrier-normal coordinate and completing, the colliding cluster is
\[
 \mathcal E=R'[\delta]/\bigl(\delta(\delta-\eta)\bigr),
 \qquad R'=k(C_1)[[\varepsilon]].
 \tag{CC7}
\]
It is free on \(1,\delta\). Its map to the two marked branches is
\[
 \mathcal E\hookrightarrow R'\oplus R',\qquad
 a+b\delta\longmapsto(a,a+b\eta).
\]
The cokernel is \(R'/(\eta)\). Tensoring with the residue field gives
the collision kernel
\(\operatorname{Tor}_1^{R'}(R'/(\eta),k(C_1))\), whose image is the
nilpotent line \(k(C_1)\delta\). The ordinary evaluation determinant
is \(\eta\); the divided difference recovers the derivative as the two
values coalesce. This determinant differs from the first-moment detector.

For the fixed-branch ideal \(I=(\delta)\subset\mathcal E\),
\[
 I^j=\eta^{j-1}R'\delta\quad(j\ge1),\qquad
 \operatorname{gr}_I^0\mathcal E=R',\quad
 \operatorname{gr}_I^j\mathcal E\simeq R'/(\eta)\quad(j\ge1).
 \tag{CC8}
\]
After specialization the actual algebra is \(k(C_1)[\delta]/(\delta^2)\);
its associated graded has only degrees zero and one. Thus the relative
normal associated graded loses base-change compatibility from degree two
onward, despite the free source and compatible once-link. Here \(I\) is
the intrinsic ideal of a curve branch. It is **not** the projection-base
ideal \((z,w)\) used in the universal first-layer parity lemma.

The two marked branch sheets normalize the total reduced local family,
but their special map has duplicate sheets over one reduced component.
It is not a simultaneous normalization of the special fiber. The
[literature comparison](../../literature/chow_realization_connections.md)
records why the generically reduced fiber hypothesis cannot be dropped.

## What this control resolves

The source, its Hilbert extension, and its determinant stay compatible.
Reduction introduces a genuine correction, which linkage identifies and
the branch map realizes as Tor; retaining that correction restores the
actual spectral weight. Intrinsic higher normal jets can fail to specialize
even though the once-link does specialize. These phenomena are therefore
not interchangeable evidence for failure of the actual CI source.

Both marked first equation jets are zero throughout this control. It does
not test a nonzero marked alternating pairing or show that all repeated
sources arise from reduced families. The [relative comparison](relative_chow_source_jets.md)
applies more generally and isolates which part of specialization is
already controlled before asking about uncovered actual-image components.
