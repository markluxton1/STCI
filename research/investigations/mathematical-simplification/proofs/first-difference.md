# The first differing transverse lift pays for its poles

Provisional global comparison over an algebraically closed field of characteristic zero. Let \(Z\subset\mathbf P^3\)
be a pure generically curvilinear thickening of the fixed quartic \(C\) of
length \(m\), and let \(Z'\) be its image under the sign involution \(\tau\).
Let \(c\) be the generic colength of their ideal sum. Assume \(2\le c<m\).
These hypotheses suffice without first assuming either ideal a CI.

Write \(P_i\subset\mathcal O_Z\) for the saturated generic order flag and
\(Z_i\) for the corresponding length-\(i\) truncations. The quotients
\(E_i=P_i/P_{i+1}\) for \(0\le i<m\) are line bundles on the smooth \(C\).
Put \(L=E_1=\mathcal O_{\mathbf P^1}(-\ell)\), and write
\(E_i=L^i(D_i)\) by the canonical multiplication map, with effective
divisors \(D_i\), \(D_0=D_1=0\).
By the balanced conormal splitting, the kernel line \(M\) of
\(N^*_{C/\mathbf P^3}\to L\) is \(\mathcal O(\ell-14)\).
For \(2\le i\le m\), write \(M(-B_i)\) for the image of
\(\mathcal I_{Z_i}\) in \(N^*_{C/\mathbf P^3}\).
Thus \(B_i\) is the first-normal common zero divisor of that truncation,
which is defined without a chosen set of generators.

Take all maxima and minima coefficientwise. Put
\[
 T_c=\min\{B_c+\max(D_c,\tau D_c),\ D_c+\tau B_m,\ \tau D_c+B_m\}.
\]
Then
\[
 \boxed{\displaystyle (c+1)\ell\le14+\deg T_c\le14+2\deg D_c.}      \tag{1}
\]
More generally compare any two pure generically curvilinear thickenings
of a smooth integral projective curve in a smooth threefold, of lengths
strictly greater than their common colength \(c\ge2\). Replace conjugate
divisors by those of the second thickening and \(B_m\) by the final
first-normal divisor for each. The conclusion is
\(\deg M-c\deg L\le\deg T_c\le\deg D_c+\deg D'_c\).

## Proof

At the generic point any curvilinear quotient of length \(m\) is a
chain algebra with unique truncation of each length below \(m\).
The common quotient of colength \(c\) gives the identical generic
truncation of length \(c\), hence \(Z_c=Z'_c\) by purity. Thus
\(D_i=\tau D_i\) for \(i<c\) and \(B_c=\tau B_c\). The two quotients
\(E_c=L^c(D_c)\) and \(E'_c=L^c(\tau D_c)\) come with embeddings into
\(L^c(\max(D_c,\tau D_c))\) that agree on \(L^c\).

Subtract the two order-\(c\) symbol maps out of the common
\(\mathcal I_{Z_c}\) after these embeddings. Generically this
difference is nonzero. In fact choose formal parameters \(u,v\) at
the generic point, with \(v\) generating the common cotangent line
and \(u\) in its kernel. The two equations are
\(u=\phi(v),v^m=0\) and \(u=\psi(v),v^m=0\) with both series of order
at least two. Their difference has exact order \(c\). The \(v^c\)
coefficients of any element of \(\mathcal I_{Z_c}\) differ by the
linear \(u\)-coefficient times this nonzero scalar. The target
identifications are the canonical ones, since \(v^c\) is the same
chosen rational frame in each. This computation may be made after
completion, which is faithfully flat.

Hence the difference vanishes on the kernel of the first-normal map
globally, since its target is a line bundle. It gives a nonzero map
\[
       M(-B_c)\longrightarrow L^c(\max(D_c,\tau D_c)).
\]
Restrict the same difference to \(\mathcal I_{Z'}\), where the primed
symbol is zero. This gives a map \(M(-\tau B_m)\to L^c(D_c)\).
Restriction to \(\mathcal I_Z\) gives \(M(-B_m)\to L^c(\tau D_c)\).
All three induce the same rational section of \(M^*L^c\). Its pole
divisor is bounded by the pointwise minimum \(T_c\). Taking degrees
gives the first inequality.

For completeness \(B_i\le D_{i-1}\) pointwise for each \(i\).
Work in the length-\(i\) truncation, with nilradical \(N\) and the
induced saturated flag. The torsion of \(N/N^2\) is \(P_2/N^2\)
and its length at a closed point is the coefficient of \(B_i\).
Indeed the conormal sequence presents \(N/N^2\) as \(N_C^*/M(-B_i)\).
Locally lift a generator of \(L\) to \(v\in N\). On the successive layers
of \(P_2/N^2\), the image of \(N^2\) contains the image of \(vP_{j-1}\)
for \(2\le j\le i-1\). The corresponding layer length is therefore at
most the coefficient of \(D_j-D_{j-1}\). Sum and telescope.
Since \(D_{c-1}\) is invariant and contained in both \(D_c,\tau D_c\),
\[
 B_c+\max(D_c,\tau D_c)\le D_c+\tau D_c.
\]
This proves (1). More finely the layer cost at \(j\) is bounded by
\(D_j-\max_{1\le s<j}(D_s+D_{j-s})\), using \(P_sP_{j-s}\) in place
of just \(vP_{j-1}\).

## Sextic scope

For an actual sole-supported sextic pair, the accepted reduction has
\(m=9\), \(\ell=5,6,7\) and
\(\deg D_4=4\ell-17\), \(D_2\le D_3\le D_4\).
The strict sign-overlap argument gives \(1\le c\le4\).
In fact **\(c\le3\)**. If \(c=4\), put \(A=D_2,B=D_3,T=D_4\).
Both \(A,B\) are sign invariant. Since \(A+2B\le2T\),
\[
 \min(T,\tau T)\ge B+\lceil A/2\rceil,\qquad B_4\le B .
\]
Thus (1) gives \(\deg\lceil A/2\rceil\le3\ell-20\). Only
\(\ell=7,\deg A\le2\) survives. The accepted axis calculation
then forces, after reversing coordinates, \(A=2[0]\) with the finite
axis direction.

Use the [doubled-endpoint obstruction](../checks/constant/low.md). In the chart \(z=1\) write \(t=x,v=y-t^3\),
\(u=w-t^4-3tv/2\). In the generic algebra write
\(u=\beta v^2+\gamma v^3\bmod v^4\).
The correction is \(\beta=3/(8t^2)\). Indeed the cubic
\[
 J=y^3-xw^2=-2t^5u+\tfrac34t^3v^2+v^3-3t^2uv-tu^2
\]
gives that correction and has nonzero first symbol at infinity in
the opposite chart, so this correction has only the displayed pole.
Uniqueness follows from \(H^0(\mathcal O(2-7))=0\), as in the accepted
axis calculation. The regular element \(t^2(u-\beta v^2)\) has
order at least three, hence \(\operatorname{ord}_0\gamma\ge-2-B_0\)
where \(B_0\) is the coefficient of \(B\) at zero. The symbol
of \(J\) is \((-1/8-2t^5\gamma)v^3\), so as a section of
\(E_3(3)\) it vanishes to order at least \(\min(B_0,3)\ge2\).
Its degree is \(\deg B-9\le1\), while all later layers have
negative degree in twist three, by the complete sextic profile.
Thus \(J\) vanishes on the actual CI, contradicting injectivity
of restriction below degree six.


At \(\ell=5,c=3\) equality is required throughout
\[
 15\le9+\deg B_3+\deg\max(D_3,\tau D_3)\le9+2\deg D_3\le15.
\]
Thus \(D_3=D_4\), and \(D_2+2D_3\le2D_4\) forces \(D_2=0\).
In particular \(B_3=0\), and the two conjugate degree-three divisors
\(D_3,\tau D_3\) are disjoint. This is a necessary condition only.

## Inputs

* [curvilinear genus and defects](../../../arguments/normal-geometry/curvilinear_genus_and_defects.md) §§2–5.
* [quartic conormal characteristic jump](../../../results/quartic_conormal_characteristic_jump.md), R-0020.
* [sextic pair reduction](../../../arguments/carriers/sextic_pair_reduction.md) §§1–3.
* The strict overlap input is the provisional [overlap theorem](motion.tex), and the
  doubled endpoint argument is given in [the low-degree test](../checks/constant/low.md).
* Compare [formal-normal-intersection](../../../arguments/normal-geometry/formal-normal-intersection.md),
  the embedded ribbon-to-triple obstruction. Here the lower truncation
  may itself be nonprimitive. The construction compares actual pure flags.

## What the full torus would force in the sextic case

This consequence additionally uses the companion provisional exclusion of
primitive triples for \(\ell=6\) in
[the primitive trace calculation](../checks/linear/primitive.md). It gives
\(d\le2\), hence at least seven positive summands in R-0177. This
is about the common quotient of all fibers and does not identify it
with the opposite overlap \(c\).

Indeed if \(d\ge3\), the coefficient quotient in the fixed transverse
chart is a common quotient of every general slice. By the unique
length-three truncation of a chain algebra, the generic triple would
be invariant under the entire intrinsic torus, hence also its pure
closure. In the chart \(z=1\), \(t,v,u\) above have weights \(1,3,4\).
An invariant kernel direction is \(v\) or \(u+\theta tv\) for a constant
\(\theta\). The balanced frame shows degree \(\ell=7\) for the two axes,
interchanged by coordinate reversal, and \(\ell=6\) for \(\theta\ne0\).
On the finite chart choose the latter expression, allowing \(\theta=0\)
for the finite axis. The triple graph has quadratic correction
\(\beta=kt^{-2}\) by weight. Its pole divisor is exactly \(A=D_2\),
using the local contraction calculation of the sextic reduction.

At infinity put \(s=y/w\). On the axis use \(U=(x/w-s^3)/2\) and
\(V=2(z/w-s^4)-3s(x/w-s^3)\), of weights \(3,4\) for the reversed
action. The correction in \(U=\beta' V^2+\cdots\) is a constant times
\(s^{-5}\). Off the axes reversal keeps a nonaxis direction, so use
\(v'=x/w-s^3\) and \(u'=z/w-s^4-3sv'/2\) with the reversed kernel
\(u'+\theta' sv'\). The correction is a constant times \(s^{-2}\).
These weights show that both endpoint corrections cannot be nonzero,
since \(2A\le T\) gives \(\deg A\le5,3\) respectively. On the axis a
nonzero finite correction would give the excluded doubled endpoint,
and \(A=0\) is already impossible. Off the axes \(A=0\) is excluded
by the stated companion result. By reversal when needed, only the case
of zero finite correction and nonzero opposite correction remains.

Put \(h=3/2-\theta\). The quartic
\[
                 Q=z^3w-hz^2xy+(h-1)x^4
\]
has generic order at least three, since on the finite chart it equals
the kernel coordinate. At infinity let \(m',e'\) be the kernel and
free coordinates just used, and write
\(m'=\beta'(e')^2+\gamma'(e')^3\bmod (e')^4\). With
\(a=A_\infty\) and \(b_p=B_\infty\), regularity of
\(s^a(m'-\beta'(e')^2)\) gives
\(\operatorname{ord}_\infty\gamma'\ge-a-b_p\).
The reversed weight of \(Q\) is twelve. Therefore the coefficient
of \((e')^3\) in \(Q\) has the shape
\[
                c_1s^{12-\mathrm{wt}(m')}\gamma'
                          +c_2s^{12-3\mathrm{wt}(e')},
\]
since the contributions from \(m'e'\) and \((e')^3\) have the same
weight after substituting \(\beta'\). On the axis this forces at least
\(\min(4,b_p)=4\) zeros of the \(E_3(4)\) section at infinity, while
its degree is \(\deg B-5\le3\) by \(A+2B\le2T\).
Off the axis it forces at least \(\min(6,3+b_p)\ge5\) zeros, while
the degree is \(\deg B-2\le4\). Either way all later layers in
twist four have negative degree by the sextic profile and \(B\ge A\).
Thus the nonzero quartic vanishes on the sextic CI, impossible.
