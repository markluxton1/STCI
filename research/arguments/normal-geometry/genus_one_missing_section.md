# Genus-one quadric sections: the two halves and the residual determinant

## Two divisors on the varying quartic

Use the [singleton setup](first_loss_rank_jump.md#setting-and-exact-tests),
including \(5\le a\le b\). For a general plane \(L=\sum l_i x_i\)
in coordinate order \((x_0,x_1,x_2,x_3)=(z,x,y,w)\), fix
\(D=V_C(L)\). Put
\[
 R_L=l_0x^2+l_1zy+l_2xw+l_3y^2,quad R_L|_C=Lh,qquad
 S=R_L+LM+\lambda q.
\]
Here \(M\) is an ambient linear form and \(\lambda\in k\).
On \(Q\), let \(e_S=S|_Q\), \(E=V_Q(e_S)\), and
\(D'=V_C(h+M)\). Then \(E\cap C=D+D'\).
Restriction from \(H^0(Q,2H)\) to binary octics on \(C\) is
an isomorphism (difference \((1,-1)\) is acyclic).
These sections describe the affine chart of the system through \(D\)
away from its hyperplane of sections divisible by \(L\) on \(Q\).
For general \(M\) the intersections on \(C\) are simple and disjoint;
the system is basepoint free off \(D\), and general members are smooth
by Bertini and simplicity at \(D\). Integral singular members will
also be useful.

Remove the maximal common power of the equation \(c\) of \(C\) on
\(Q\) from the two restrictions: \(F|_Q=c^r f,G|_Q=c^r g\).
Neither restriction vanishes identically (otherwise the other cuts
an equal-bidegree divisor supported on \(C\)). As in the [multiple-quadric trace](punctual_quadric_extensions.md#6-an-all-order-defect-dictionary-for-a-hypothetical-supported-pair),
\(r\) is the generic trace length, not necessarily both individual
orders. Here
\(1\le r\le\lfloor a/3\rfloor\) and \(Z=V_Q(f,g)\) is finite supported
on \(C\), of length \(2ab-4r(a+b)+6r^2\), by intersection on \(Q\).
On integral \(E\), multiplication by \(c^r\) is regular, giving
\[
 \mathcal I_{X\cap E/E}=\mathcal O_E(-r(D+D'))\mathcal I_{Z\cap E/E},
 \qquad \ell(X\cap E)=8r+\ell(Z\cap E).
\]
The length equality follows by the quotient onto the Cartier divisor
\(r(D+D')\) with finite kernel \(\mathcal O_{Z\cap E}(-rC)\).
If \(r=1\), \(\mathcal O_{X\cap Q}\to\mathcal O_C\) has finite
kernel so \(h\) lifts there. If \(r\ge2\) the trace contains
the double on \(Q\), where \(h\) fails to lift. For fixed general
\(D\) missing \(\operatorname{Supp}Z\), excess can occur at \(p\in Z\)
only if \((h+M)(p)=0\), and its length is \(\ell(\mathcal O_{Z,p}/e_S)\).
Collision of the two cuts alone does not change length.

On the general smooth conic \(\Gamma_L=Q\cap V(L)\), \(e_S\) has
exact zero divisor \(D\) by degree. Thus \(D=V_E(L)\); the ideal of the Cartier cut of \(c\) on \(E\)
is divisible by that of \(L\), and cancelling it gives the residual
cut \(D'\) (also when the two cut divisors collide, by restriction
to the ideals on \(C\)). The bundles
of the two halves on integral \(E\) are
\[
 \mathcal O_E(D)=\mathcal O_E(H),\quad
 \mathcal O_E(D')=\mathcal O_E(0,2),\quad
 \eta=\mathcal O_E(D'-D)=\mathcal O_E(-1,1).
\]
The restriction sequence gives \(H^0(E,\eta)=0\) because its left bundle
\(\mathcal O_Q(-3,-1)\) is acyclic. This recovers the distinct degree-two
rulings of [Bhargava--Ho, §6.1, Lemma 6.1](https://arxiv.org/abs/1306.4424)
on smooth members; the cohomology holds also on integral singular members.
At an integral node or cusp the normalization units sequence identifies
the degree-zero Picard group with \(\mathbf G_m\) or \(\mathbf G_a\),
respectively. The quotient \(c/L\) on \(E\) is a regular section of
\(\mathcal O_E(0,2)\) not coming from \(Q\): otherwise \(c-Lu\)
would vanish on \(E\) and \(H^0(Q,C-2H)=0\) would force \(c=Lu\).
The two missing-section cokernels on \(C\) and \(E\) are
\(H^1(Q,\mathcal O(0,-2))\) and \(H^1(Q,\mathcal O(-2,0))\),
Serre dual since \(K_Q=(-2,-2)\), generated respectively by the
classes of \(h\) and \(c/L\). The quotients \(e_S/c,c/e_S\)
on \(\Gamma_L\) give reciprocal trivializations by cancellation of
their common zero divisor.

For fixed \(r>0\), \(\eta^r\) is nontrivial on the general member:
degenerate to \(\Gamma_L\cup\Gamma_M\), with \(\Gamma_M\) another
smooth conic, their nodes off \(C\). These conics are graphs of ruling
isomorphisms; choose ruling coordinates making the first the diagonal
and the second the graph of \(z\mapsto\alpha z\). The two trivializations
of \(\mathcal O(1,-1)\) have gluing ratio \(\alpha^{\pm1}\) from the
eigenvalues at the two fixed points. Choose \(\alpha^r\ne1\), so
a nonzero constant on each component cannot glue. Semicontinuity
gives the claim in the system through \(D\).

## The full Cartier cut and its rank test

This is different from intersecting with \(E\). When \(D,D'\) are
disjoint, the full Cartier divisor of \(S\) on \(X\) splits uniquely
as \(A+B\) supported over \(D,D'\). Both lengths are \(4m=ab\) by
CM parameter length associativity (or the Euler complexes of the
nilradical filtration). The class
\(P=\mathcal O_X(A-H)=\mathcal O_X(H-B)\) lies in the kernel of
restriction to \(\operatorname{Pic}C\); finite nilpotent logarithm in
characteristic zero identifies this kernel with \(H^1(J_X)\), since
constants lift (compare the square-zero sequence in [Stacks 0C6Q](https://stacks.math.columbia.edu/tag/0C6Q)).
It is nontrivial: otherwise a linear section would cut \(B\) on \(X\),
but all its linear sections are ambient and \(D'\) is not an ambient cut.

If \(E\) is integral then \(S\) is irreducible. A degree-\(d'\) form
through either half not divisible by \(S\) cuts with it a curve
of degree \(2d'\), none of whose components is \(C\). A general degree
\(b\) form through \(X\) (from \(G\) and multiples of \(F\)) avoids
each component. Bézout gives \(ab\le2d'b\). Thus for \(2d'<a\) the form
must be divisible by \(S\); in particular the unique quadric through
either half is \(S\) up to scale. Multiplication by the defining
section of the other half embeds \(H^0(\mathcal O_X(A))\) or
\(H^0(\mathcal O_X(B))\) into \(H^0(\mathcal O_X(2))\) as precisely
the sections vanishing on that other half. All quadratic sections are
ambient by Koszul. Both spaces have dimension one. Hence \(P\) recovers
the two halves and \(S\); varying \(\lambda\) gives distinct classes
with the same trace on \(Q\).

On an intermediate pure \(Y\), triviality of \(P|_Y\) implies \(h\)
lifts, by using the defining section of \(B\) and subtracting \(M\).
When restriction of linear sections to \(C\) is injective, triviality
is equivalent to factorization \(S|_Y=L(M+u)\) for a lift \(u\) of
\(h\), since the factor over \(D\) must be proportional to \(L\); also
\(H^0(\mathcal O_Y)=k\) under the injectivity hypothesis, by multiplying
a nilpotent function by a regular linear form.

For a test without this injectivity, specialize to \(LM+\epsilon T\),
\(\epsilon^2=0\), with \(T=R_L+\lambda q\) and disjoint plane cuts.
The tangent class of the half over \(D\) is \(v_Y(T)=[T/(LM)]\in
H^1(\mathcal O_Y)=H^1(J_Y)\), up to choice of sign. On the charts
\(U_L,U_M\) it is represented in \(J_Y\) by
\(T/(LM)-\widetilde h/M\), where \(\widetilde h\) is any lift on
\(U_M\). Multiplication gives
\[
 Lv_Y(T)=0,\qquad Mv_Y(T)=\delta_Y(h)
 \quad\text{in }H^1(J_Y(1)).
\]
The first product extends over \(U_M\), the second is the difference
of two lifts. Both products always vanish in \(H^1(\mathcal O_Y(1))\),
which would lose the test.

Write \(S_j\) for ambient degree-\(j\) forms. The three-dimensional
quotient \(K=S_2/(LS_1+MS_1)\), quadratic
forms on the intersection line, maps to the two node smoothing
parameters of \(\Gamma_L\cup\Gamma_M\) by evaluation, kernel
\(k[q]\). The trivializations \(R_L/c,R_M/c\) on the two conics
have gluing ratio
\(R_L(p_1)R_M(p_2)/(R_M(p_1)R_L(p_2))\ne1\)
(the nontriviality of the ruling ratio also follows by the restriction
sequence for the reducible \((2,2)\) member).
Hence \([R_L],[R_M],[q]\) form a basis. On every pure \(Y\)
the two multiplication rows in \(H^1(J_Y(1))\) have columns
\((0,\delta_Y(h)),(-\delta_Y(h),0),(0,0)\) with fixed Čech orientation by interchanging planes.
On the full \(X\) the pencil cohomology and Koszul identify \(K\)
with the common kernel of \(L,M\) on \(H^1(\mathcal O_X)\).
The smoothing-direction rank is zero before loss and two afterwards,
even if the class itself is already nonzero.

## Determinant separates ruling torsion from finite excess

On integral \(E\), put \(\Delta=C-2H\), \(t=a+b-2r\), \(W=Z\cap E\).
Consider the map
\[
 H^0(E,(b-2r)H)\oplus H^0(E,(a-2r)H)
 \xrightarrow{(f,g)}H^0(E,tH-rC).
\]
Both sides have dimension \(4(a+b-4r)\) by positive degree and
adjunction \(\omega_E=\mathcal O_E\). The relation sheaf is
\(\mathcal Hom_E(\mathcal I_{W/E},\mathcal O_E(r\Delta))\):
a rational multiple of \((-g,f)\) is regular in both entries
exactly when it is such a homomorphism. At least one restriction is
nonzero since the finite \(Z\) cannot contain \(E\).
Serre duality for **coherent** sheaves on the Gorenstein curve
([Stacks 0BS2, Lemma 53.4.1(5)](https://stacks.math.columbia.edu/tag/0BS2))
identifies kernel dimension with \(h^1(E,\mathcal I_W\otimes\eta^{-r})\).
The Euler characteristic is \(-\ell W\); a degree-zero line bundle
on an integral projective curve has a nonzero section only if trivial,
and that section cannot vanish on a nonempty \(W\).
Consequently the corank is \(\ell W\) if \(W\ne\varnothing\);
otherwise it is one or zero according as \(\eta^r\) is trivial or not.
When \(W\ne\varnothing\) the corank is its length even if the ruling
torsion factor also vanishes; the two corank contributions are not additive.
No Cartier assumption on \(W\) or smoothness of \(E\) is needed.

For \(i=0,2\), let \(B_i\) be the section cokernel of the analogous
map on \(Q\) with \(iH\) subtracted from all twists.
The Koszul relation bundle \(\mathcal O_Q(r\Delta-iH)\) has
zero \(H^0,H^2\); both inputs have zero \(H^1\), since
\(a-2r\ge2\). Thus
\[
 0\to H^1(Q,r\Delta-iH)\to B_i\to
 H^0(Z,tH-rC-iH)\to0.
\]
Multiplication by \(e_S\) is compatible with these exact sequences.
The square map \(B_2\to B_0\) has cokernel the displayed cokernel on
\(E\) by restriction and \(H^1(Q,tH-rC-2H)=0\)
(\(a+b-5r-2\ge-1\)); input restriction is onto as well.
In fixed bases and trivializations its determinant up to nonzero scalar is
\[
 \det[H^1(Q,-r-2,r-2)\xrightarrow{e_S} H^1(Q,-r,r)]
 \prod_{p\in\operatorname{Supp}Z} e_S(p)^{\ell Z_p}.
\]
The first block has size \(r^2-1\), including the empty determinant
for \(r=1\), and its kernel is \(H^0(E,\eta^r)\) by restriction.
The second factor is the finite multiplication norm, by filtration
of each local algebra by its maximal ideal. These factors separate
the intrinsic ruling-torsion locus from the finite excess of the
actual two-equation trace. They impose no torsion requirement on
general \(E\) or independent moment condition.

## Provenance

Original version-0 Library note `STCI-genus-one-sections.tex`, six pages.
This varying genus-one quartic is not the spectral cusp/marked
genus-one comparison in the Chow realization program. The exact
rank test concerns the missing section on a specified intermediate
curve, and the determinant concerns the actual restricted pair.
