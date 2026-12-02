# Framed norm torsion when spectral marks coalesce

There are two ways to ask for torsion through coalescence. Holding
one spectral mark at infinity makes a torsion section impossible for
a fixed nonempty cycle. Allowing both marks to approach infinity
gives a finite correspondence whose off-diagonal branches reach the
cusp precisely when the actual norm is ramified there.

## Torsion over the conductor

Work over an algebraically closed field of characteristic zero.
Let \(Z=V(F,G)\) have entire ordered translated-quartic cycle
\(\sum_i n_i[C_i]\), with nonzero finite marks \(q_i\).
Write \(p_j=\sum_i n_iq_i^j\), \(M_1=p_1\), and
\[
 H(t)=\prod_i(1-q_i t)^{4n_i}.
\]
This is the [actual framed determinant](spectral_cusp_pole_and_addition.md#addition-from-the-actual-scheme-to-the-cusp)
of \(1-tq\) along \([z:w]\). For the rank-two modulus \(t(t-\delta)\),
the normalized section is \(1+\beta(\delta)t\), with
\(\beta(\delta)=(H(\delta)-1)/\delta\) taken before specialization.
The group law is \(\beta+\gamma+\delta\beta\gamma\).
The \(N\)-th tensor power has coordinate
\[
 [N]\beta=\beta\sum_{j=0}^{N-1}(1+\delta\beta)^j,\qquad N\ge1.
\]
The factor is a unit along the entire coalescence fiber, where it
equals \(N\). For each fixed \(N\) the torsion locus there is
scheme-theoretically the identity locus. In particular on the cusp fiber torsion means
\(\beta(0)=H'(0)=-4M_1=0\).

For the same nonempty fixed \(Z\), \(H\) is a nonconstant polynomial.
A positive tensor power trivial on the generic node would imply
\(H(\delta)^N=1\), which is impossible. This persists on an arc
with \(\delta=s^e u(s)\), \(u(0)\ne0\). Using only the nodal ratio,
the congruence \(H(\delta)^N=1\bmod s^e\) is automatic, while
\[
 H(\delta)^N=1\bmod s^{e+1}\quad\Longleftrightarrow\quad M_1=0.
\]
The divided difference removes exactly that ramification factor.
More generally, if \(r\) is the first index with \(p_r\ne0\), then
\(\beta(\delta)=-4p_r\delta^{r-1}/r+O(\delta^r)\).
This gives contact length \(r-1\) with every fixed torsion locus
at coalescence, including length zero when the section misses the
identity. Such an \(r\) exists and is at most the number of
distinct marks, by the Vandermonde matrix on the nonzero marks.

## Two moving marks on the same source

Fix the equations \(F,G\) and compare the pencil frames
\(zw-a\,xy,\ zw-b\,xy\), on the open where \(H(a)H(b)\ne0\).
Over the modulus \((t-a)(t-b)\), use the coordinate \(t-a\);
the comparison has nodal ratio \(H(b)/H(a)\) and normalized
coordinate
\[
 K(a,b)=\frac{H(b)-H(a)}{(b-a)H(a)}.
\]
This quotient is regular on the diagonal. The torsion locus of
any fixed positive order near \((a,b)=(0,0)\) has equation
\(K=0\), by the same power formula with parameter \(b-a\).
The numerator divided by \(b-a\) cuts out the closure of the
off-diagonal equal-value correspondence for \(H\). It is finite
over the \(a\)-line before restricting to the unit open, since
its leading coefficient as a polynomial in \(b\) is a nonzero
constant. It shares no component with the diagonal, since its
restriction there is the nonzero polynomial \(H'\).

Consequently there is a formal arc through \((0,0)\) with
distinct generic marks and identity comparison exactly when
\(H'(0)=0\). In fact, write \(H(t)=1+c\,v(t)^r\) for a formal
coordinate \(v(t)=t+O(t^2)\), by taking the \(r\)-th root of
the unit after factoring the first nonzero term. The \(r-1\)
off-diagonal branches then have equations
\(v(b)=\zeta v(a)\) for nonidentity \(r\)-th roots of unity.
They are formal branches of the finite polynomial correspondence.
This characterizes the required comparison as ramification of
the norm at infinity. It uses the same \(F,G\) along each arc.

## What a single actual pair distinguishes

For \(F=z^2y-x^3,\ G=y^4-xyw^2-zw^3\), the spectrum is given
by \(q^3-q-1=0\), with three simple marks exhausting Bézout.
Here \(H(t)=(1-t^2-t^3)^4\). Its one-fixed-mark section has
\(\beta=-4\delta+O(\delta^2)\), so the special class is trivial
and positive multiples are already nontrivial over the first
infinitesimal thickening. The isolated nodal value \(H(-1)=1\)
gives a separate torsion fiber. The two-moving-mark comparison
has exact identity on
\[
 a+b+a^2+ab+b^2=0,\qquad b=-a+O(a^2).
\]
This branch is a comparison of two cuts of the same pair.
The unique cubic generator has a normal term \(z^2y\) on one
endpoint plane and a pure middle power on the other, so a
block-linear exchange of those planes cannot preserve their cuts.

The actual endpoint algebras of \([z:w]\) on this example are
\[
 k[x,y]/(y-x^3,y^4),\qquad k[x,y]/(x^3,y^4-xy).
\]
They have the same length but embedding dimensions one and two.
Any finite locally free algebra descended to a node by identifying
the two longitudinal points would have isomorphic pullback
fibers there. Thus the framed determinant comparison exists even
where the underlying finite algebra cannot be glued in that way.
For finite Gorenstein duality, a local Frobenius pairing is
\((a,b)\mapsto\lambda(ab)\). It identifies multiplication by the
frame ratio with its transpose, giving the same determinant.
The inverse would require an additional comparison.
[Finite flat duality](https://stacks.math.columbia.edu/tag/0BVI)

For general \(F,G\), forcing the off-diagonal correspondence to
meet the cusp is still the source-dependent step. In the exact
[binary cofactor test](plane_pencil_equation_bundles.md#6-an-actual-equation-side-transition-the-koszul-cofactor-torsor),
this means that the determinant of the two first normal rows
belongs to the binary ideal of the same equations. The finite
correspondence gives a geometric form of that condition.
The [middle-coordinate reflection](framed_cusp_middle_reflection.md)
forces the degree-two torsion relation on the cusp for actual
examples beyond the residual bound while fixing both endpoints.
