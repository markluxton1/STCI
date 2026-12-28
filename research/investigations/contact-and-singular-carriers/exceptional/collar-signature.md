# A signature bound for the meromorphic comparison

Provisional proof, 24 December 2026. This note strengthens the
[meromorphic splitting comparison](meromorphic-splitting.md). It uses
the same hypotheses, including integrality of the whole exceptional
cut and \(e\ge2\). The component calculations and the numerical
conclusions are separated to make the individual inputs checkable.

## Results

For the transverse plane singularity at a general point of an off-\(C\)
singular curve \(Z\) of \(F\), denote the Milnor number by \(\mu_Z\),
the number of branches by \(r_Z\), and \(2\delta_Z=\mu_Z+r_Z-1\) by
\(\alpha_Z\). Put
\[
 A=\sum_Z\alpha_Z\deg Z=(a-1)(a-2)-4e(e-1)-2g,\qquad k=b-a>0 .
\]
The equality uses the general plane section, with its four ordinary
multiplicity-\(e\) points over the quartic. Here \(g\) is its geometric
genus. The following strengthens the rank comparison for large \(k\):
\[
 \boxed{\quad ec(n-1)\le R(a,e)+(5k/6+1) A .\quad}               \tag{1}
\]
In particular every degree ratio \(a\ge19e\) is excluded, without
any assumption on the smaller multiplier \(P\). Combining (1) with
the normalized genus bound from [strict adjunction](strict_adjunction.md)
excludes **every reduced \(P\)**, including when \(D\) is singular.
The case of arbitrary multiple roots and \(3e\le a<19e\) requires more.

## A positive subspace in each annulus

Use the two compact subsets \(Y_2\subset Y_1\) of a single mixed surface,
as constructed in the companion note. We show that the annulus
\(Y_1\setminus\operatorname{int}Y_2\) contains a positive definite
subspace of 2-cycles of dimension at least
\[
 \sum_Z\sum_{p\in Z\cap L}p_{Z,p}(k) ,
\]
where \(p_{Z,p}(k)\) is the positive index of the Milnor fiber of
\(f_0(u,v)+z^k\) for the actual transverse equation \(f_0\) at the generic plane intersection \(p\) of \(Z\).
For \(k=1\) take \(p_{Z,p}(1)=0\). Only \(k\ge2\) needs to be considered.
Every one of these cycles maps to zero in ambient homology.

Fix one generic plane intersection of \(Z\). Use the coordinates of
(5) in the companion note and a small closed ball in \(u,v\).
The radii of the collar may be chosen after fixing these balls. Choose
them sufficiently small that in each product neighborhood the slice
\(f(s,u,v)\) has its unique critical point at \(u=v=0\) for the indicated
small \(s\), and the sphere boundary in \(u,v\) is transverse to all
nearby levels. The latter holds by choosing a Milnor sphere for
\(f_0=f(0,u,v)\) and then shrinking the \(s\)-disk and the levels.
Use fixed radii \(0<\rho_1<\rho_2\) with the norm \(r=|s|\) on each
of these products, and mixed parameters sufficiently small satisfying
the strict inequalities (6) of the companion note.

On \(\rho_1\le |s|\le\rho_2\), deform (5) by replacing \(f(s,u,v)\)
by \(f(\tau s,u,v)\) for real \(1\ge\tau\ge0\), retaining
\(\eta+\epsilon/s^k\). These compact fibers are diffeomorphic with
their boundary faces. Indeed the only simultaneous zeros of the
transverse derivatives are \(u=v=0\), where the \(s\)-derivative of
the mixed equation is \(-k\epsilon/s^{k+1}\ne0\). The two radial faces
avoid the critical values of \(s\), and on the sphere face and its
corners one uses the transverse slice property. Integrate a horizontal
vector field tangent to each boundary face, as for the companion
comparison. At \(\tau=0\) the substitution \(z=\epsilon^{1/k}/s\)
gives a portion of the smooth fiber
\[
 f_0(u,v)+z^k=-\eta,\qquad
 |\epsilon|^{1/k}/\rho_2\le |z|\le|\epsilon|^{1/k}/\rho_1.       \tag{2}
\]
The inner and outer bounds strictly straddle \(|\eta|^{1/k}\).

Here are details that ensure this annular portion carries the stated
intersection subspace. Work first in the product of the fixed \(u,v\)
ball with a small fixed \(z\)-disk. Choose its radius so that
\(-\eta-z^k\) is within the transverse range at the sphere face.
Choose a Milnor ball for the suspended function in the interior of the
product, and take \(\eta\) sufficiently small. This ordering of the
choices is possible because the two radial bounds in (2) go to zero
with the mixed parameters. In the suspended Milnor fiber inside the
ball, the divisor \(z=0\) is a connected plane curve Milnor fiber,
smooth and properly embedded. The map on \(H_2\) from its complement
is onto. In fact the relevant relative group is
\(H_0(\{z=0\};\mathbf R)=\mathbf R\) by the oriented normal disk
bundle, and the homomorphism into it is intersection with this divisor.
The algebraic intersection with a closed 2-cycle is zero since it
counts zeros of a section of a trivial complex line bundle. This
also follows by pushing a cycle to the interior and taking the
topological degree of the restricted function \(z\) at zero.

Lift positive classes into this complement. Within the punctured
product fiber they can be moved to the interior of (2). Over radii
smaller than the inner bound or larger than the outer bound, projection
to \(z\) is a submersion also on the sphere face. On closed subannuli
this follows by proper submersion with boundary, since the only
critical values solve \(z^k=-\eta\). Thus the omitted collars retract
to the indicated radii by lifting radial paths. One may use slightly
stricter bounds still straddling the critical radii. The cycles are
compact and stay a positive distance from \(z=0\). This procedure
preserves their intersection matrix, computed by interior
representatives inside a common smooth product fiber. Transport back
to the original annulus. The ambient coordinate neighborhoods are
contractible and disjoint for the different plane intersections.

Let \(V\subset H_2(Y_1;\mathbf R)\) be the original negative subspace
of dimension \(ec(n-1)\), and \(J\) the positive subspace just
constructed. Its form is nondegenerate and it is orthogonal to
the image \(W\) from \(H_2(Y_2)\) by disjoint interiors. Replace \(V\)
by its orthogonal projection onto \(J^\perp\), subtracting its component
in \(J\). The restriction of this projection to \(V\) is injective,
and the resulting matrix remains negative definite since one has
subtracted a positive semidefinite matrix. The projected classes
still have zero ambient image. This step is needed since \(V\) itself
need not be orthogonal to \(J\). As \(W\subset J^\perp\) and
\(\dim H_2(Y_1,Y_2)\le kM\), the codimension of \(W\) in \(J^\perp\)
is at most \(kM-\dim J\). The transport to the smooth global smaller
surface therefore yields
\[
 ec(n-1)\le R(a,e)+\sum_Z\sum_{p\in Z\cap L}(k\mu_Z-p_{Z,p}(k)).               \tag{3}
\]

## Estimating the positive index of the suspension

For a reduced plane curve germ \(f_0\) with isolated singularity, let
\(\mu\) and \(r_0\) be its Milnor number and branch count. The needed
uniform estimate is
\[
                    p(k)\ge (k/6-1)(\mu-r_0+1).               \tag{4}
\]
The proof below uses both signs of the intersection form symmetrically.
In particular it is insensitive to an overall sign convention for
the Seifert form.

Take a Seifert matrix \(S\) of the plane germ, of size \(\mu\).
By [Sakamoto, Theorem 2 and Corollary 3](https://projecteuclid.org/journals/journal-of-the-mathematical-society-of-japan/volume-26/issue-4/The-Seifert-matrices-of-Milnor-fiberings-defined-by-holomorphic-functions/10.2969/jmsj/02640714.pdf#page=2),
the suspended Seifert matrix, up to an overall sign and congruence,
is \(S\otimes T\), where \(T\) is bidiagonal of size \(k-1\) with
diagonal 1 and lower adjacent entries \(-1\). The suspended intersection
matrix is its symmetrization up to sign. The plane intersection matrix
is \(S-S^{\mathsf t}\) up to sign, and \(S^{-1}S^{\mathsf t}\)
represents plane monodromy or its inverse depending on conventions.
See [Kauffman, Theorem 2.6, Proposition 2.7 and Corollary 2.8](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/kaufsign.pdf#page=3).
The plane Milnor fiber is a connected surface with \(r_0\) boundary
components, so the skew form has nullity \(r_0-1\). Monodromy has
roots of unity as eigenvalues and is semisimple on its 1-eigenspace,
by the monodromy theorem for isolated plane germs. See the precise
size bound in [Gauss, Theorem 2.1.1(a),(c)](https://madoc.bib.uni-mannheim.de/46160/1/Falko.Gauss_Dissertation.pdf#page=17).
Thus exactly \(m_0=\mu-r_0+1\) eigenvalues counted algebraically differ
from 1.

To diagonalize the cyclic factor, take the full \(k\)-dimensional
cyclic difference matrix \(I-\mathrm{shift}\). Its right and left
kernels are the constant vectors, and deleting its last row and column
gives \(T\). A coordinate complement to the constants and the Fourier
complement give congruent induced forms. Applying the discrete Fourier
transform and complexifying the real symmetric intersection form as
a Hermitian form gives blocks, up to a common sign,
\[
 H(\omega)=(1-\omega)S+(1-\bar\omega)S^{\mathsf t},
 \qquad \omega=\exp(2\pi i j/k),\quad 1\le j<k.               \tag{5}
\]
Complexification in this sense preserves the positive and negative
indices.

Write a nontrivial monodromy eigenvalue as \(\exp(2\pi i\theta)\)
and set \(d_\theta=\min(\theta,1-\theta)\), \(0<\theta<1\).
For \(\omega\) near 1 on the upper semicircle, each sign index of
\(H(\omega)\) is at least \(m_0/2\), by the limiting Hermitian form
proportional to \(i(S-S^{\mathsf t})\) after division by the positive
angle. Along that semicircle away from 1 the matrix can lose index
only at eigenvalues of \(S^{-1}S^{\mathsf t}\), by factoring
\(1-\omega\). The loss through and including such a parameter is
at most its algebraic multiplicity, since the kernel dimension is at
most that multiplicity. The lower semicircle gives the conjugate
bound. Consequently the sum over (5) for either index is at least
\[
 \sum_{\theta}\#\{j\in\mathbf Z:1\le j<k d_\theta\}
 \ \ge\ k\sum_\theta d_\theta-m_0.                            \tag{6}
\]
Indeed at an angle \(0<\theta_0<1/2\) the bound is at least half the
number of eigenvalues with \(d_\theta>\theta_0\), using the conjugate
pairs and the starting bound \(m_0/2\). The point \(-1\) contributes
zero to this lower estimate, as allowed. The strict inequality in
the count avoids assigning a sign to zero eigenvalues.

It remains to check the mean of \(d_\theta\). The integral monodromy
matrix gives complete Galois orbits of primitive roots, with constant
multiplicity per orbit. For \(q\ge2\) the sum of the distances over
primitive \(q\)-th roots is
\[
 \frac{\varphi(q)}4
 -\frac1{4q}\sum_{\substack{h\mid q\\q/h\ {\rm odd}}}
                         \mu_{\rm Mob}(h)h.
\]
Indeed the unrestricted sum over all \(q\)-th roots is
\(\lfloor q^2/4\rfloor/q\), and Möbius inversion gives the formula.
For odd \(q\) the absolute value of the last sum is
\(\prod_{p\mid q}(p-1)\le\varphi(q)\). It vanishes if \(4\mid q\).
For \(q=2u\) with \(u\) odd and \(u\ge3\) its absolute value is
at most \(2\varphi(u)\). For \(q=2\) the distance is \(1/2\).
Thus every such orbit has average distance at least \(1/6\), with
equality for \(q=6\). Equations (5)–(6) prove (4).

For \(k\ge6\), (4) implies
\[
 k\mu-p(k)\le (5k/6+1)\mu+(k/6-1)(r_0-1)
                \le (5k/6+1)\alpha.
\]
For \(1\le k<6\) use \(k\mu\le(5k/6+1)\alpha\). This proves (1).

## Numerical consequences

Set \(K=K(a,e)\), \(J=aK-ec-R(a,e)\). By the strict rank calculation
\(J=G(a,e)+ed>0\), with
\[
 G(a,e)=a^3/3-7a^2 e/2+12ae^2-28e^3/3+
       2(a-e)(a-3e)-(19a-31e)/3+2 .
\]
Equation (1) becomes
\[
                     kK+J\le (5k/6+1)A.                        \tag{7}
\]
For \(a\ge19e\), the plane genus formula gives \(A\le a^2-4e^2\),
since \(4e-3a+2<0\). Then
\[
 6K-5A\ \ge\ a^2-21ae+44e^2>0.
\]
Also \(J>A\) in this range. Indeed the cubic part of \(G\) is at
least \(a^3(1/3-7/38)\) since \(12a\ge28e/3\), and
\(a\ge38\) gives \(a^3(1/3-7/38)-19a/3>a^2\).
This contradicts (7).

Now suppose \(P\) is reduced. From (13) of the strict adjunction
note, \(2g\ge 2+a(c-5)/4+ad/(4e)\), since \(r=c,\ c_*=0\)
in its notation. With \(d=7e-16e^2/a-4e^2 c/(ab)\) and
\(M_0=ad(e-1)/(2e)\), this yields
\[
 \begin{split}
 A&\le M_0+e(e-1)c/b,\\
 K-A&\ge (a-3e)(a-4e)+7a/2-8e+e(e-1)c/b .
 \end{split}                                                  \tag{8}
\]
If the right side of the second line is nonnegative, the elementary
rank comparison already contradicts \(M\le A\). Otherwise
\(3e<a<4e,\ e>10\), since \((a-3e)(4e-a)\le e^2/4\) and
\(7a/2-8e\ge5e/2\). In this range
\(A\le K+e^2/4\le 11K/10\), because \(K\ge5e^2/2\), and
\(K\le6e^2\). The cubic part of \(G\) is minimized on this interval
at \(4e\) and equals \(4e^3\) there. Writing \(a=3e+t\) gives
the remaining part as \(2t^2+(4e-19/3)t-26e/3+2\).
Thus \(J\ge4e^3-26e/3+2>66e^2/10\ge A\).
Together \(K>5A/6\) and \(J>A\) contradict (7).
This proves the reduced-multiplier conclusion. It does not require
the separate local Milnor bound in [the simple-multiplier note](simple-multiplier.md).
