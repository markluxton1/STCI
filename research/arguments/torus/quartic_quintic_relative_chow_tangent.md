# The geometric kernel of the quartic–quintic Chow differential

A second proof of the characteristic-zero scheme-fiber assertion in [R-0147](../../results/quartic_quintic_ideal_fiber.md). It retains the full Chow differential proof as independent evidence and does not claim the single-pencil jet tests alone identify the full differential in general.

## Setup and statement

Let \(k\) be algebraically closed of characteristic zero and \(S=k[z,x,y,w]\).
Put \(C_\pm=[s^4:s^3t:st^3:\pm t^4]\), \(Y=C_+\cup C_-\), and
\[
H=z^2y-x^3,\qquad J=y^3-xw^2,\qquad D=x^2y^2-z^2w^2,
\]
\[
F=zH-wJ+D,\qquad G=(x^2+yw)H+(y^2+zx)J,\qquad Z=V(F,G).
\]
The full Chow form of \(Z\) is
\(\operatorname{Ch}_{C_+}^{\,3}\operatorname{Ch}_{C_-}^{\,2}\).
We use the line-resultant morphism on proper homogeneous \((4,5)\) CI
ideals, retaining its scheme-theoretic fiber.

**Theorem.** The tangent space to this fiber at \((F,G)\) is one-dimensional.
On the raw equation space \(S_4\oplus S_5\), the kernel of the differential
of the projective Chow morphism is exactly the span of
\[
\begin{gathered}
(F,0),\ (0,G),\ (0,zF),\ (0,xF),\ (0,yF),\ (0,wF),\\
(zH+wJ,\ x^2H-y^2J).
\end{gathered}                                                     \tag{1}
\]
The first six vectors change the presentation of the same ideal.
The CI normal bundle is \(N_{Z/\mathbf P^3}=\mathcal O_Z(4)\oplus\mathcal O_Z(5)\);
its global sections are the 85-dimensional ideal tangent space. The
91 raw coefficients map onto it with precisely this six-dimensional
presentation kernel.

This result was already proved by the
[full Chow differential minor in R-0147](../../results/quartic_quintic_ideal_fiber.md#the-tangent-space-to-the-chow-fiber).
The present argument explains the dimension through a residual line-bundle
quotient and its return link. Its input is the geometric-point proof of
R-0147 at the normalized weighted pair:
\(I_Y=(H,J,D)\), the residual \(R=Z:Y\) is Cohen–Macaulay, and
\(\mathcal I_Y/\mathcal I_R\simeq\mathcal O_{\mathbf P^1}(-11)\) on \(C_+\).
The extension of these facts to dual numbers is proved below.

## The conormal modification at the branch contacts

Write \(C=C_+\), and let \(\mathcal O(n)=\mathcal O_{\mathbf P^1}(n)\).
The restricted conormal of the union is
\(\mathcal E=\mathcal I_Y\otimes\mathcal O_C\).
The two Hilbert–Burch columns of \(I_Y\) restrict to
\(s^2(t^6,-s^6,st)^t\) and \(t^2(t^6,-s^6,st)^t\).
Since \(s^2,t^2\) have no common zero, the resulting presentation is
\[
0\longrightarrow\mathcal O(-18)
\xrightarrow{(t^6,-s^6,st)^t}
\mathcal O(-12)^2\oplus\mathcal O(-16)
\longrightarrow\mathcal E\longrightarrow0.
\]
The matrix
\[
\begin{pmatrix}s&0&-t^5\\0&t&s^5\end{pmatrix}                       \tag{2}
\]
kills that column and maps onto \(\mathcal O(-11)^2\): its maximal minors
are \(st,s^6,t^6\), up to signs, and have no common zero.
Its kernel is the displayed \(\mathcal O(-18)\). Thus
\(\mathcal E\simeq\mathcal O(-11)^2\).

This bundle has a geometric relation to the ordinary conormal.
Near the endpoint in \(z=1\), put \(u=y-x^3,\ v=w-x^4\). Then
\[
I_C=(u,v),\quad I_{C_-}=(u,v+2x^4),\quad
I_Y=(u,v(v+2x^4)).
\]
The natural map \(\mathcal E\to N_{C/\mathbf P^3}^{\vee}\) is locally
\(\operatorname{diag}(1,2x^4)\). It is injective, with cokernel of length
four at this endpoint; coordinate reversal gives length four at the other.
Elsewhere it is an isomorphism. The ordinary conormal is
\(\mathcal O(-7)^2\) by
[Eisenbud–Van de Ven, Theorem 4](https://eisenbud.github.io/papers/pdfs/1981-001.pdf#page=4).
The contacts account for the degree change \(-14\) to \(-22\);
presentation (2) establishes the balanced splitting.
For the quotient \(q:\mathcal E\twoheadrightarrow L=\mathcal O(-11)\)
defining \(R\), its kernel is another \(\mathcal O(-11)\).
Its quotient tangent space is therefore
\(\operatorname{Hom}(\ker q,L)=H^0(\mathcal O)=k\).
To use this count, we must first show that every Chow-fixed tangent
defines such a quotient and that the return link has no further tangent.

## The necessary local jets of the original equations

Let \(A=k[\epsilon]/(\epsilon^2)\), and deform the equations to
\((F+\epsilon U,G+\epsilon V)\), with \(U\in S_4,\ V\in S_5\).
Consider the generic plane \(x=tz\), over \(K=k(t)\).
Because \(x-tz\) is regular on the central Cohen–Macaulay curve,
the relative Koszul sequence gives a flat plane section, finite by
properness and its zero-dimensional central fiber. It is finite flat over
\(K[\epsilon]/(\epsilon^2)\).
Restricting the full Chow form to lines in this plane gives the Chow
form of that finite plane section. Its affine part \(z=1\) has the two
distinct support points
\((y,w)=(t^3,t^4),(t^3,-t^4)\), of lengths three and two.
The remaining support is at infinity. The disjoint support factors
separate in the local zero-cycle deformation problem: choose an
affine chart containing the finite central support, lift the central
idempotent decomposition, and use a polynomial selector for each
block by the Chinese remainder theorem in the ambient coordinates.
The selectors can be chosen to agree with 1 or 0 to arbitrarily high
finite jet order at the distinct central points, hence act as the
corresponding idempotents on the Artin family. Fixed total traces
therefore imply fixed traces on each block; in characteristic zero
these determine the corresponding local Hilbert–Chow image.
Consequently a fixed full Chow form gives fixed Hilbert–Chow images
for these two local factors. Only this necessary implication is used.

Write \(f,g,U,V\) for the dehomogenized equations on this plane.
At either affine support point \(f_y\) is a unit: its restriction to
either branch is nonzero, as is also seen from \(F_y=1\) at
\([1:0:0:0]\). We may use fixed formal coordinates \(u=f\) and
\(v=w\mp t^4\). Since the local lengths are \(m=3,2\),
the central ideal becomes \((u,v^m)\).
Every embedded first-order deformation then has the form
\[
(u+\epsilon a(v),\ v^m+\epsilon b(v)),\qquad \deg a,\deg b<m.
\]
Hilbert–Chow functions pull back to traces of polarized power sums;
see [Bejleri–Stapleton, §III, Proposition 6 and Remark 9](https://mathweb.ucsd.edu/~dstaplet/TangentPunc.pdf).
The formal coordinate change does not change necessity of the trace
conditions: on an Artin family with one closed support point each such
series evaluates as a finite jet in the original plane coordinates.
For \(b=\sum b_i v^i\), Newton identities give
\[
d\operatorname{Tr}(v^j)=-j b_{m-j}\quad(1\le j\le m),\qquad
d\operatorname{Tr}(u)=-m a(0).
\]
Thus fixed Chow forces \(b=0,\ a(0)=0\). Conversely these conditions
kill every monomial trace differential: \(v\) stays nilpotent and
\(u=-\epsilon a(v)\) has no constant term.

In the original equations the necessary conditions are exactly
\[
\boxed{U|_{C_\pm}=0,\qquad
 f_yV-g_yU=0\ \text{in }K[y,w]_{\mathfrak m_\pm}/(f,g),}
\qquad \mathfrak m_\pm=(y-t^3,w\mp t^4).                         \tag{3}
\]
Indeed write \(g=c(u,v)u+d(v)v^m\), with \(d\) a unit.
Replacing the second generator gives
\(a=U(0,v)\) and \(b=d^{-1}(V-cU)(0,v)\), modulo \(v^m\).
Here \(c(0,v)=g_u(0,v)=g_y/f_y\) along \(u=0\), proving (3).
These are finite normal-jet conditions on the actual equation variations.
The independent [normal-jet replay](../../computations/verify_quartic_quintic_normal_jets.py)
checks their sampled coefficient system. At \(t=2,\ldots,29\) modulo 1013 it finds no
bad samples and verifies the exact lengths three and two. The resulting
196 conditions on 91 coefficients have rank 84; all seven vectors in (1)
are independent and annihilated. The ratio \(g_y/f_y\) is evaluated on
the full truncated graph. The replay certifies the rank of that finite
coefficient system; the proof below does not require a rank calculation
or a general comparison theorem for plane-projective Chow differentials.

## Linking the fixed reduced union over dual numbers

The local criterion gives \(I_{Z_A}\subset(u,v)A\) at both generic
branches. Therefore \(U,V\) vanish generically on the reduced \(Y\),
and hence vanish everywhere on \(Y\). Thus \(Y_A\subset Z_A\).
Define \(I_{R_A}=I_{Z_A}:I_{Y_A}\).
The total \(Z_A\) is Gorenstein, since \(A\) is Gorenstein and the
lifted equations form a regular sequence. The total \(Y_A\) is
Cohen–Macaulay of pure codimension zero in \(Z_A\).
[Local Gorenstein linkage, as in FKL Proposition 2.1](https://arxiv.org/pdf/math/0003075#page=3)
therefore makes \(R_A\) Cohen–Macaulay and gives
\(I_{Z_A}:I_{R_A}=I_{Y_A}\).

The standard relative linkage argument (Hartshorne, *Deformation Theory*, Exercises 7.5 and 9.3) also applies to flat families over a local Artin base with a Gorenstein ambient family and a Cohen–Macaulay subcurve of the same dimension. Here is a direct dual-number verification using the actual hypotheses.
Locally put \(T=\mathcal O_{Z_A}\), \(Q=\mathcal O_{Y_A}\),
\(T_0=T/\epsilon T\), \(Q_0=Q/\epsilon Q\), and
\(D_T(-)=\operatorname{Hom}_T(-,T)\).
Both \(Q,Q_0\) are maximal Cohen–Macaulay \(T\)-modules.
Apply exact Gorenstein duality, as in the proof of FKL Proposition 2.1,
to \(0\to Q_0\xrightarrow{\epsilon}Q\to Q_0\to0\).
Since \(T\) is \(A\)-flat,
\(\operatorname{Ann}_T\epsilon=\epsilon T\simeq T_0\).
Thus, with \(J=D_T(Q)=I_{R_A}/I_{Z_A}\), the dual sequence is
\[
0\longrightarrow J_0\longrightarrow J\longrightarrow J_0
\longrightarrow0,\qquad
J_0=\operatorname{Hom}_{T_0}(Q_0,T_0).
\]
The composite \(J\to J_0\to J\) is multiplication by \(\epsilon\).
Hence \(\ker\epsilon=\epsilon J\), so \(J\) is \(A\)-flat and
\(J/\epsilon J=J_0\). Evaluation at \(1\) identifies its reduced
inclusion in \(T_0\) with the usual central residual inclusion.
Tensoring \(0\to J\to T\to T/J\to0\) with \(k\) now proves that
\(T/J=\mathcal O_{R_A}\) is \(A\)-flat and has special fiber
\(\mathcal O_R\). No flatness of the colon family has been presumed.

## Purity forces the fixed annihilator

Locally the Chow-fixed form is
\((u+\epsilon a(v),v^m)\), with \(a\in(v)\).
The image of the fixed reduced ideal \((u,v)\) is \((v)\), so
\[
I_{R_A}=(u+\epsilon a(v),v^{m-1}).
\]
For \(m=2\) this is exactly \((u,v)\).
For \(m=3\) it is \((u+\epsilon a_1v,v^2)\), and
\((u,v)\bigl((u,v)/I_{R_A}\bigr)=0\).
First, \(I_{R_A}\subset I_{Y_A}\) generically; its image in
\(\mathcal O_{Y_A}\) has finite support and vanishes by purity.
Consequently
\(\mathcal N_A=I_{Y_A}/I_{R_A}\subset\mathcal O_{R_A}\) is defined.
The calculation shows \(I_{C,A}\mathcal N_A=0\) generically:
on \(C\) by the length-three calculation, and on \(C_-\) because
\(\mathcal N_A\) is generically zero. This product is a subsheaf
of the pure \(\mathcal O_{R_A}\), so it vanishes everywhere.

The exact sequence
\(0\to\mathcal N_A\to\mathcal O_{R_A}\to\mathcal O_{Y_A}\to0\)
makes \(\mathcal N_A\) \(A\)-flat, with special fiber \(L=\mathcal O(-11)\).
It is a line bundle on the fixed \(C_A\): a local generator of \(L\)
lifts to a surjection \(\mathcal O_{C_A}\to\mathcal N_A\), whose kernel
vanishes after reduction by flatness, and then vanishes by Nakayama.
We have obtained a genuine quotient \(\mathcal E_A\twoheadrightarrow\mathcal N_A\).

Since \(H^1(\mathbf P^1,\mathcal O)=0\), \(\mathcal N_A\simeq L_A\).
By (2), the quotient is specified, up to a unit, by
\[
H\mapsto\alpha s,\qquad J\mapsto\beta t,\qquad
D\mapsto\beta s^5-\alpha t^5,\qquad
[\alpha:\beta]\equiv[1:-1]\pmod\epsilon.
\]
Both entries are units. The intrinsic torus acts on this pair by
\([\alpha:\beta]\mapsto[r^5\alpha:\beta]\), as in R-0147.
Because \(5\) is invertible, some \(r=1+\epsilon\rho\) makes the
quotient constant. Its kernel is then constant, so \(R_A=R\times A\).

## The return link and the seven raw kernel vectors

Put \(B=xH+zJ,\ E=wH+yJ\), and \(\mathbf U=(F,B,E)^t\).
The quadratic syzygy columns are
\[
\mathbf a=(xz+y^2,xw-z^2,wy-x^2)^t,\qquad
\mathbf a'=(wy+x^2,y^2-xz,w^2-yz)^t.
\]
Their cross product is \(\mathbf U\), and the central resolution is
\(0\to S(-6)^2\to S(-4)^3\to I_R\to0\).
For the constant residual write
\(F_A=f\cdot\mathbf U,\ G_A=g\cdot\mathbf U\),
with \(f\in A^3\) and \(g\) a triple of linear forms.
Set \(n=f\times g\). The vector identity
\[
(\mathbf a\cdot n)\mathbf U
=(g\times\mathbf a)F_A+(\mathbf a\times f)G_A
\]
puts \(\mathbf a\cdot n\) in \(I_{Z_A}:I_{R_A}=I_{Y_A}\).
Restriction to \(C\), with \(z=1,x=t\), gives
\[
(1-t^5)(n_1+t^2n_2)=t(1+t^5)n_0.
\]
The factors \(1-t^5\) and \(t(1+t^5)\) have a Bézout identity
over \(k[t]\), hence over \(A[t]\). Since \(\deg n_0\le4\),
\(n_0=0\). The possible exponents of each \(n_i\) are \(0,1,3,4\);
comparing them after the shift by two gives \(n=c(0,y,-x)\).
Its central value is nonzero, so \(c\in A^\times\).
Now \(f\cdot n=0\) forces \(f_1=f_2=0\), and \(f_0\) is a unit.
The remaining cross-product equations give
\(G_A=\text{unit}\cdot(xB+yE)+L_1F\), with \(L_1\) linear.
Thus the normalized ideal is constant.

Every Chow-fixed tangent therefore comes from the single quotient
parameter. Conversely the known fixed-Chow family
\[
F_\lambda=\lambda zH-\lambda^{-1}wJ+D,\qquad
G_\lambda=(\lambda x^2+yw)H+(\lambda^{-1}y^2+zx)J
\]
has derivative \((zH+wJ,x^2H-y^2J)\) at \(\lambda=1\).
Its quartic component is not proportional to \(F\).
This proves tangent dimension one. Adding the six independent
presentation directions gives exactly (1), a seven-dimensional kernel
in the 91-dimensional raw coefficient space. The geometric-point
classification and equivariance then recover the smooth
\(\mathbf G_m\) scheme fiber of R-0147. The proof uses characteristic zero (in particular the block lengths and 5 are invertible); retain the known nonreduced characteristic-three scheme fiber and the separate geometric-point classification in characteristic different from two.


**Source.** `STCI-R0147-geometric-proof.md`, sections on the relative-linkage tangent proof. The original full-resultant differential minor and geometric-point proof remain in R-0147. General fixed-cycle support and subtraction of a first residual trace are recorded with the [actual Chow deformation geometry](actual_ci_chow_deformation_geometry.md#fixed-origin-and-subtraction-of-a-first-residual-trace), not inferred by repeating linkage on an arbitrary non-Gorenstein residual.
