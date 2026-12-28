# The fifth coefficient of a curvilinear multiple on the Macaulay quartic

Provisional calculation for independent review, against main 1132587e7c8522d30556664d9b88dfd2c5e3aec1. The finite check uses exact characteristic-zero algebra. The December 21 quintic exclusion is not a premise.

## Claim and scope

Let \(C=[s^4:s^3t:st^3:t^4]\) in projective three-space over an algebraically closed field of characteristic zero. For any pure embedded generically curvilinear multiple of length at least six, take the filtration saturated at the generic point. Let \(L\) be its first line quotient and \(D_i\) the zero divisor of multiplication from \(L^{\otimes i}\) to the \(i\)-th quotient.

Assume \(L=\mathcal O_{\mathbf P^1}(-6)\), \(D_2=0\), and that its triple is distinct from \(3C\) on the containing quadric. Suppose some effective divisor \(T\) on \(C\) of degree seven satisfies
\[
 B=D_3\le D_4\le T,\qquad D_3+D_4+D_5\le 3T.
\]
Then \(B\) has degree five or six and \(D_4=B\). In particular **there is no such extension with \(D_4=T\)**. The proof even gives the possible \(B\) and rational fifth jets up to the ambient torus action.

This statement is independent of a degree bound or an actual CI presentation. Its immediate application is to an actual sole-support pair of sextics. By the accepted [length-nine reduction](https://github.com/markluxton1/STCI/blob/1132587e7c8522d30556664d9b88dfd2c5e3aec1/research/arguments/carriers/sextic_pair_reduction.md), all such pairs are generically curvilinear and when \(\ell=6,D_2=0\) they satisfy
\[
 \deg T=7,\quad D_3=B,\quad D_4=T,\quad D_5=2T-B.
\]
The triple on the quadric would force both sextics divisible by its equation, since \((6,6)-3(1,3)=(3,-3)\). Thus the argument excludes the **whole** \(\ell=6,D_2=0\) row. By the [ADE reduction](https://github.com/markluxton1/STCI/blob/1132587e7c8522d30556664d9b88dfd2c5e3aec1/research/arguments/carriers/sextic_ade_reduction.md) this includes every case with the general normal pencil member Du Val. The other rows in the non-Du-Val sector and generically noncurvilinear pairs in larger degrees remain separate.

## Literature transfer and local determinant

The method combines the [multiplication lattice, Lemma 2.7 and principal-parts gluing, Theorem 2.9](https://hexagonmath.org/pdf/2612.05475v1#page=5) of V. Djaljapayan, December 21, with the repository's [embedded triple charts](https://github.com/markluxton1/STCI/blob/1132587e7c8522d30556664d9b88dfd2c5e3aec1/research/arguments/normal-geometry/intrinsic_fourth_extension.md) §§2,4 and [classification](https://github.com/markluxton1/STCI/blob/1132587e7c8522d30556664d9b88dfd2c5e3aec1/research/arguments/normal-geometry/quartic_pair_obstruction.md) §5. Djaljapayan's Proposition 2.6 treats \(L=\mathcal O(-7)\) through the cubic term. Here the decisive condition is a **minor** in the fifth row for \(L=\mathcal O(-6)\).

Use regular coordinates \((z,y,q)\) adapted to the embedded primitive triple, whose ideal is \((q,y^3)\). Locally the saturated sixth truncation embeds into its generic algebra. In the lower chart write its generic graph as
\[
 q=f(z)y^3+g(z)y^4+h(z)y^5\bmod y^6.
\]
Use an analogous graph with starred letters in the upper chart. Work over the support parameter DVR. The images in rows \(3,\ldots,n\) of all monomials with generic order at least three generate the saturated third ideal modulo the saturated \((n+1)\)-st ideal. Indeed all remaining monomials are \(1,y,y^2\), with independent earlier coefficients. For \(n=5\) the list is \(y^3,y^4,y^5,q,yq,y^2q\). An adapted basis has triangular diagonal of valuations \(-d_3,\ldots,-d_n\), where \(d_i\) denotes the local coefficient of \(D_i\). This follows from the definition of the multiplication divisor, since \(y\) is a local generator of \(L\). The maximum pole of its maximal minors is \(\sum_{i=3}^n d_i\), since they generate the top exterior power over a DVR.

Writing \(\rho\) for pole order truncated at zero, in either chart one obtains
\[
 \rho(f)=d_3,\qquad d_3+d_4=\max(2d_3,\rho(g)),\qquad
 \rho(h),\ \rho(g^2-fh)\le d_3+d_4+d_5\le 3T_p.
 \tag{1}
\]
The last two minors use \((y^3,y^4,q)\) and \((y^3,q,yq)\), respectively. These bounds allow repeated poles and poles at infinity.

## Fixed charts, expansion and transitions

The triple classification at the cited owners leaves the principal choice \(A=1+z,B_0=-2-8z\) or either algebraic choice \(A=rz,B_0=1\) with \(12r^2+4r+3=0\). Write \(A=a_0+a_1z,\ B_0=b_0+b_1z,\ D=a_0b_1-a_1b_0\).
On \(x_0=1\), use
\[
 z=x_1,\quad V_0=x_2-z^3,\quad U_0=x_3-z^4-\tfrac32zV_0,\quad
 y=(b_1U_0-a_1V_0)/D,\quad q=B_0U_0-AV_0+\gamma y^2.
\]
On \(x_3=1\), put
\[
 W=x_2/x_3,\quad u_*=(x_1/x_3-W^3)/2,\quad
 v_*=-6Wu_*+2(x_0/x_3-W^4),\quad y_*=(-b_0u_*+a_0v_*)/D,
\]
\[
 q_*=(b_1+b_0W)u_*-(a_1+a_0W)v_*+\gamma_*(W)y_*^2.
\]
Here \(\gamma=96+192z,\gamma_*=6+3W\) in the principal case and both are zero in the algebraic case. The graph substitution is
\(U_0=Ay-(a_1/D)(q-\gamma y^2),\ V_0=B_0y-(b_1/D)(q-\gamma y^2)\).
Define Laurent polynomials by
\[
 W=z^{-1}+a y+b y^2+\cdots,\quad y_*=z^{-6}y(1+c y+d y^2+\cdots),
\]
\[
 z^8q_*=(f+i)y^3+(g+j)y^4+(h+k)y^5+\cdots .
\]
The coefficients \(a,b,c,i\) are independent of \(f,g,h\). Direct expansion gives \(d=d_0+d_1f,\ j=j_0+j_1f,\ k=k_0+k_1f+k_2g\). The file [transitions.py](large-check/transitions.py) computes these by truncated polynomial arithmetic and reciprocal series. The exact lists are in [jet_p.txt](jet_p.txt) and [jet_q.txt](jet_q.txt).

Set \(\mathcal D_n R=-z^2\partial_zR-nzR\). Thus \(\mathcal D_n(z^{-n}\phi(1/z))=z^{-n}\phi'(1/z)\). For \(\bar f=z^{-10}f_*(1/z),\bar g=z^{-16}g_*(1/z),\bar h=z^{-22}h_*(1/z)\), comparison with \(q_*= f_*(W)y_*^3+g_*(W)y_*^4+h_*(W)y_*^5\) gives
\[
\begin{aligned}
\bar f&= f+i,\\
\bar g&=g+j-3c\bar f-a\mathcal D_{10}\bar f,\\
\bar h&=h+k-3(c^2+d)\bar f-(3ca+b)\mathcal D_{10}\bar f
-\tfrac12a^2\mathcal D_{10}^2\bar f-4c\bar g-a\mathcal D_{16}\bar g .
\end{aligned} \tag{2}
\]
In particular the change of the support parameter contributes at both higher orders.

## Laurent coefficient equations

Use \(B,E\) now for binary forms cutting out \(D_3\) and \(T-D_3\), of degrees \(l,7-l\), dehomogenized at \(s=1\). A missing leading term records a zero at infinity. Let \([R]_+\) denote the part of a Laurent polynomial in exponents \(\ge0\). Define
\[
 F=Bf,\quad G=B^2E g,\quad H=B^3E^3h,\qquad
 U=B\bar f,\quad V=B^2 E\bar g,\quad W_5=B^3 E^3\bar h .
\]
Then \(F,G,H\) are polynomials by (1). The Laurent polynomials \(U,V,W_5\) have highest exponents at most \(l-10,l-9,-1\), respectively, by (1) applied in the opposite chart. This determines each lower numerator uniquely and may also impose equations in the intermediate missing powers of \(z\).

First \(F=-[Bi]_+\), \(U=F+Bi\). Multiplication by the obstruction \(i\) forces
\[
 [z^{-j}]Bi=0 \quad (1\le j\le 9-l).
\]
The Hankel matrix has rank five at \(l=4\) in both cases, excluding every \(l<5\) by multiplication. For \(5\le l\le7\), write
\[
 B=A_1 B_1+A_2 B_2,\quad \deg A_i=l-5
\]
in homogeneous notation, with
\[
 (B_1,B_2)=
 \begin{cases}
 (16z^4+24z^3-28z^2-6z-1,\ 32z^5-16z^3+72z^2+16z+3)&\text{principal},\\
 (1,z^5)&\text{algebraic}.
 \end{cases}
\]
All these forms are in the kernel. They span by the invertible middle Hankel matrix (the smaller matrices consist of initial rows of it extended by columns) and independence from coprimality of \(B_1,B_2\). The two \(A_i\) have no common projective zero. Indeed a common linear factor would still leave a kernel element on division and would divide both lower and upper numerators \(F,U\) in their respective frames, since \(B_i i\) has negative part of highest exponent at most \(-5\). This contradicts the *exact* pole divisor \(B\) in (1).

Next define
\[
 \Xi=B^2E(\bar g-g),\qquad \Phi=B^3 E^3(\bar h-h).
\]
Use (2) sequentially. Compute \(G=-[\Xi]_+,\ V=G+\Xi\), requiring
\[
 [z^{-j}]\Xi=0\quad(1\le j\le 8-l).
 \tag{3}
\]
Then \(H=-[\Phi]_+\), \(W_5=H+\Phi\), with no skipped exponents here. Denominators in \(\Xi,\Phi\) cancel as they involve at most the displayed orders of differentiation. The determinant in (1) requires both
\[
 (FH-EG^2)/B,\qquad (U W_5-EV^2)/B
\]
to be regular in their respective frames. They equal \(T^3(fh-g^2)\) and \(T^3(\bar f\bar h-\bar g^2)\) with the form \(T=BE\). The first must be polynomial and the second must have highest Laurent exponent at most \(21-32=-11\). Therefore the following ten coefficients vanish
\[
 [z^{-j}]\frac{UW_5-EV^2-FH+EG^2}{B}=0\quad(1\le j\le10).
 \tag{4}
\]
Only necessity is used.

The quotient in (4) is Laurent polynomial identically, with no case split on leading coefficients. Write \(D'=aEz^2\partial_zB,\ P=B\mathcal D_{10}U+z^2 U\partial_zB\). Then
\[
 X=E(Bj_0+j_1F-3cU-a\mathcal D_{10}U),\qquad \Xi=BX-UD',
\]
\[
\begin{aligned}
Y={}&E^3\big[B^2k_0+Bk_1F-3(B(c^2+d_0)+d_1F)U-(3ca+b)P\\
    &\hspace{20mm}-\tfrac12 a^2(\mathcal D_{10}P+2z^2(\partial_zB)\mathcal D_{10}U)\big]\\
    &+E^2(k_2G-4cV-a\mathcal D_{16} V)-az^2 E(\partial_z E)V,\\
 \Phi={}&BY-UE(D')^2-2EV D'.
\end{aligned}
\]
These are the product rule in (2). The quotient in (4) is \(iH+UY-2EGX-EBX^2\), by substitution using \(V=G+\Xi\). This formula avoids division even at multiple or coincident roots. [determinant.py](large-check/determinant.py) implements the displayed expressions and asserts the quotient identity.

## Exact finite check

Use ascending powers for the coefficients of \(A_1,A_2\) in the concatenated list \(x,y,u,v,w,t\), taking only the first \(2(l-4)\). Use \(m,n,o\) similarly for \(E\). Over \(\mathbf Q\) or the field \(\mathbf Q[r]/(12r^2+4r+3)\), form the ideal (3),(4). Saturate by the resultant of \(A_1,A_2\) for \(l=6,7\), then by each of the two irrelevant ideals (the full \(A_1,A_2\) coefficient list, and the \(E\) coefficient list). Saturation is necessary on the open being studied and is only used to prove polynomial consequences there. The degrees of (3),(4) in the two lists are \((2,1),(3,3)\). Macaulay2 1.26.11 gives the following ideals.

| Case | \(l\) | Saturated ideal |
|---|---|---|
| Algebraic | 5 | \((xy,xo^3,ym^3,m^3 o^3)\) |
| Algebraic | 6,7 | \((1)\) |
| Principal | 5,7 | \((1)\) |
| Principal | 6 | \((y+2u-3v,\ 2x-6u+v,\ 28uv-13v^2)\) |

For algebraic degree five, (3) alone gives a nonzero scalar times \(xy(o,n,m)\), hence \(xy=0\). Its two possibilities are \(B=1,z^5\) as dehomogenized quintics. The principal degree-six possibilities are projectively
\[
 (x,y,u,v)=(3,-2,1,0),\qquad(25,58,13,28),
\]
with \(B=112z^3\) and \(B=14(4z^2+2z+1)^3\), respectively. For all four possibilities, (3) holds identically for **every** \(E\) of degree \(7-l\). As \(\Xi\) is linear in \(E\) with a factor independent of \(E\), (3) for \(E=1,z,\ldots,z^{7-l}\) forces the coefficients at \(-1,\ldots,-(15-2l)\) of that factor to vanish. Consequently \(G\) and \(V\) are multiples of \(E\), with \(G/E\) polynomial and the highest Laurent exponent of \(V/E\) at most \(2l-16\). This proves \(\rho(g)\le 2D_3\) in *both* charts, even if the extra point is at infinity. By (1) one gets \(D_4=B\), proving the claim.

Replay with SymPy 1.14 and Macaulay2 1.26.11 from a scratch copy of [the source directory](large-check/)

```sh
python3 -B transitions.py
python3 -B determinant.py
for family in q5 q6 q7 p5 p6 p7
do
  M2 --script system_$family.m2
done
```

The six M2 files are generated outputs. The two Python sources specify the calculation. The algebraic coefficient field covers both conjugate embeddings. No finite-field sampling or conjectural lifting is used.
