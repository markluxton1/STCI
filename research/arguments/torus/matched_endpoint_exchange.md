# Exchanging the matched endpoint cuts forces spectral vanishing

The two endpoint cuts can have a joint symmetry even when neither
cut admits an independent scaling. Exchanging \(z,w\) and keeping
\(x,y\) fixed preserves the spectral coordinate and reverses the
sign of the mixed residue. If this exchange preserves the embedded
cut by \((zw)^\ell\), the original equations force the first
\(\ell\) weighted power sums to vanish.

## The sign of the joint comparison

Work over an algebraically closed field of characteristic zero.
Let \(Z=V(F_a,G_b)\) be actual with entire translated-quartic cycle
\(\sum_i n_i[C_i]\). Use \(A=xy,\ B=zw\), homogeneous spectral
marks \([u_i:v_i]\), and write \(p_j=\sum_i n_iq_i^j\) on the
finite chart \(q_i=u_i/v_i\). Write \(Q_t=V(B-tA)\).
The [full mixed endpoint response](quadric_pencil_endpoint_residues.md#exact-endpoint-responses-including-repeated-components)
at \(p_0\) is
\[
 R_0(t)=2\sum_i\frac{n_iq_i}{1-tq_i}.
\]
The residue at \(p_\infty\), with the projective orientation,
is \(-R_0(t)\).

The [thick-cut comparison](two_endpoint_cut_frames.md#thicker-cuts-determine-higher-jets)
first gives equality of *formal endpoint residues*, before using
the ordered translate hypothesis to interpret their coefficients.
Indeed the ordered plane cuts on \(z=1,w=txy\) agree modulo
\(t^\ell\) after matching the frames. The potential change in
the mixed minor in degree \(t^{\ell-1}\) has degree at most
\(a+b-3\) on the special plane. Its residue is zero by
Euler–Jacobi. This part applies to two proper pairs with the
same embedded thick cut, with the same special fixed endpoint
supports and coprime binary restrictions. The formal residue is
that of the whole block above the given special point.

For a general block monomial point action \(\Gamma\), write
\(N\) for its action on \((z,w)\), \(M\) for its action on \((x,y)\),
\(A\circ\Gamma=\alpha A\), and \(B\circ\Gamma=\beta B\).
Suppose \(\Gamma\) preserves the embedded cut by \(B^\ell\).
Transport both equations by \(\Gamma^{-1}\). Then for \(1\le j\le\ell\)
\[
       \left(1-\frac{\det M}{\det N}
                         \left(\frac{\alpha}{\beta}\right)^{j-1}
       \right)p_j=0 .
\]
To see the sign, \(\Gamma\) maps \(Q_{(\alpha/\beta)t}\) to
\(Q_t\). Its pullback of the standard quadric residue form
multiplies it by \((\det M)(\det N)/\beta\), while its pullback
of the transported \(M_{03}\) multiplies the original minor
by \(1/\det N\). The transported residue at \(p_0\) is therefore
\(\det M/\beta\) times the original residue at
\(\Gamma^{-1}p_0\) at \(t\alpha/\beta\). If \(N\) exchanges the
ends, the opposite-end residue supplies an extra negative
sign. Since \(\det N\) is \(\beta\) or \(-\beta\) accordingly,
the result is \((\det M/\det N) R_0(t\alpha/\beta)\) in both
cases. The thick-cut comparison now gives the formula.
Only the original pair needs the ordered translate hypothesis
for this argument.

At thickness one the [middle-coordinate reflection criterion](framed_cusp_middle_reflection.md)
allows an arbitrary binary linear action even when it changes
\(xy\). It gives a separate sufficient condition fixing both ends.

For \(z\leftrightarrow w\) with \(x,y\) unchanged, \(\alpha=\beta=1\)
and \(\det M/\det N=-1\). This proves the claimed vanishing,
including \(M_1\) at thickness one, without requiring either
plane cut to be fixed by a scaling. Any such source with
nonempty interior spectrum has more than \(\ell\) distinct marks:
otherwise the first power sums form an invertible Vandermonde
system on the nonzero total weights at the distinct nonzero marks.

## Actual examples with neither plane cut scaling

For any \(n\ge1\), let \(r,s\ge2\) be integers and put \(d=rs\),
\(k=4n(r-1)\) and \(h=4n(d-r)\). Use the pair
\[
 \begin{aligned}
 f&=x^{4n}-(z^3w)^n,& g&=y^{4n}-(zw^3)^n,\\
 K&=(z+w)(x+y)y^{k-2}+ B^n z x y^{k-2n-2},&
 H&=(z+w)(x+y)y^{h-2},\\
 V&=g^r+Kf,& F&=f^d+HV,\qquad G=V^s .
 \end{aligned}
\]
It is a proper \((4nd,4nd)\) pair with radical \((f,g)\).
The latter has \(4n^2\) distinct translated quartics, obtained
by choosing \(x^4=\xi z^3w,\ y^4=\eta zw^3\) with
\(\xi^n=\eta^n=1\), and including all four translate branches
on each such pair. On \(z=1\) their spectra satisfy
\(q^{4n}=1\). The functions \(f,g\) are transverse parameters
generically. The functions \(H,K\) are units there: on a
branch parametrized by \(x=\rho\), the asymmetric term of
\(K\) has order \(3k-2n-5\), less than the first order
\(3k-5\) of its symmetric term. Eliminating \(f\) using
\(F=0\) gives \(f\) of order \(r\) in \(g\) and \(V=-f^d/H\)
of order \(rd\). Thus each actual block is curvilinear of
length \(d^2\) and has residual index \(d^2-1\). This lies
outside the paired residual estimate.

Modulo \(B^n\) the two forms are invariant under the
longitudinal exchange: \(f,g\) become pure middle powers,
and the asymmetric term of \(K\) disappears. The full
ordered support itself changes under that exchange because
the orders of \(x,y\) at the first endpoint are interchanged.
On either individual cut, write \(Z_0\) for its endpoint
coordinate \(z\) or \(w\). On the common line the rows are
\(x^{4nd},y^{4nd}\). Any diagonal stabilizer must therefore
act on the two degree-\(4nd\) rows by the respective binary
scalars. The two linear-\(Z_0\) terms in the first row are
\(Z_0xy^{4nd-2}\) and \(Z_0y^{4nd-1}\). Their required
weights force the \(x,y,Z_0\) scales to be equal. Thus neither
plane cut has an individual nontrivial projective diagonal
symmetry. The original minimum generator plane also has
neither intrinsic sign eigendirection: modulo \(f\) the even
part of \(G\) and odd part of \(F\) survive, whereas the two
other parity parts vanish and are nonzero before reduction.
For the odd part of \(G\) this follows from its term linear
in \(f\). The root-family cycle is already balanced. The
example exhibits the separate mechanism of the joint cut.

In fact the displayed exchange stops at thickness \(n\) for
this pair. Divide \(V^\Gamma-V\) by \(B^n\) and evaluate on
\(w=0\). The change in \(f,g\) gives terms divisible by
\(z^{2n}\); the asymmetric term gives
\(-z x^{4n+1}y^{k-2n-2}\). Consequently \((G^\Gamma-G)/B^n\)
is nonzero modulo \(B\). A row change
stabilizing the degree-\(4nd\) ideal modulo \(B^{n+1}\)
would have to be the identity on the binary frame, so
the next thick cut is not preserved by the exchange.

Independent review reconstructed the covariance, including
the sign from the opposite endpoint, the formal thick-cut
comparison and the weighted actual example.
