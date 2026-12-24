# The fixed two-target problem with quartic multipliers

## Claim and scope

Let \(k\) be algebraically closed of characteristic zero and use coordinates \([x:y:z:w]\), quartic \(C=[s^4:s^3t:st^3:t^4]\), \(q=xw-yz\), \(B=xz^2-y^2w\), \(I=I_C\) in \(S=k[x,y,z,w]\). There are no degree-four forms \(F,G\) and \(\alpha\in H_I^2(S)_{-7}\) with
\[
 F\alpha=xz/(qB),\qquad G\alpha=yw/(qB).
\]
Both targets have degree **minus three**. Minus seven is the ancestor degree. This excludes the quartic step of this particular common-ancestor question. Higher multiplier degrees, the full quasi-cyclicity question and unrestricted STCI are unaffected by this exclusion alone.

The finite reduction in [direction and apolarity](../../../../arguments/local-cohomology/direction_and_apolarity.md) and [quartic ancestor direction reduction](../../../../results/quartic_ancestor_direction_reduction.md) already puts a putative pair in \(I_4\), with \(I^4\alpha=0\), nonzero pure cubic top and primitive direction of degree at most two. The old constant and quadratic direction exclusions are inputs. For degree one the torus and reversal preserve the target plane. The two component forms are independent by projective primitivity. If one component is nonzero at both endpoints, take it as \(p\) by reversal and normalize to \(1+t\). Then \(r=b+ct\), \(b\ne c\), with either coefficient possibly zero. Otherwise the two supports are opposite endpoints, giving \((p,r)=(bt,1)\), \(b\ne0\), or \((1,t)\). The first parameter survives common scaling and the torus. For \((1,t)\) algebraic closure supplies the required square root.

## Smaller proof using the two charts

Let \(W=V(\mathcal I_C^4)\). The local-cohomology class annihilated by \(I^4\) gives a section of \(\omega_W(-3)\) by the same codimension-two Ext identification as in R-0071. Indeed \(\mathcal Ext^2(\mathcal O_W,\mathcal O(-4))=\omega_W\), and \(-7+4=-3\). Thus \(\alpha\) is a linear functional on \(H^1(W,\mathcal O_W(3))\). Multiplication acts by precomposition. This is the same duality as in [marked apolar realization](../../../../arguments/torus/marked_apolar_realization.md) §1, with the twist here equal to three. Functoriality follows from [duality for proper curves, Stacks Lemma 53.4.1(5)](https://stacks.math.columbia.edu/tag/0E31). The scheme \(W\) is locally Cohen–Macaulay by its locally free conormal layers. This use of duality requires only the map from an ancestor to a functional.

On \(x=1\) take \(t=y,\ V=z-t^3,\ U=w-t^4-3tV/2\). On the overlap with \(w\ne0\) define
\[
 \mu_{ij,n}=\left\langle\alpha,[t^{-n-1}U^iV^j]\right\rangle,\quad i+j\le3.
\]
Set \(\mu_{ij,n}=0\) for \(n<0\) since the corresponding term is regular on \(x=1\). For reversed coordinates \(\tau=z/w,U',V'\), put \(A=U/t^4,\ D=V/t^3\) and, truncating in \((A,D)^4\), put
\[
 C_1=1+A+3D/2,\quad J=(1+D)/C_1,\quad K=C_1^{-1}-J^3,\quad H=C_1^{-1}-J^4-3JK/2.
\]
Then \(w=t^4C_1,\ \tau=t^{-1}J,\ U'=t^{-4}H,\ V'=t^{-3}K\). The second chart is polynomial in \(\tau,U',V'\) with the normal monomials truncated after degree three. Pairing its monomials \(w^3\tau^\ell(U')^a(V')^d\) with \(\alpha\) gives
\[
 \sum_{i+j\le3}[A^iD^j](C_1^3J^\ell H^aK^d)\,
 \mu_{ij,\,\ell+4a+3d+4i+3j-13}=0.
\]
At order \(k=a+d\) only \(i=d,j=a\) occurs, with coefficient \(2^{d-a}\) and index \(n=\ell+7k-13\), because \(H=D/2+\cdots,\ K=2A+\cdots\). Higher-order indices exceed this \(n\) by at least \(3-k\). Descending on \(k\) proves all \(\mu_{ij,n}=0\) for \(n\ge8\). Thus \(\ell=0,\ldots,20-7k\) suffices, an empty range at \(k=3\). The resulting 70 by 80 rational matrix has rank 50 and its kernel has dimension 30. Projection to the 32 cubic coordinates has rank 29 and precisely the three R-0071 relations. This gives the top and every lower correction without storing an Ext basis.

Write \(\mu_{ij}(t)=\sum_{n=0}^7\mu_{ij,n}t^n\). Multiplication by a polynomial in \(t,U,V\) on the first chart acts by convolution on these moments, with terms of normal order greater than three omitted. The top coordinates are the usual dual conormal coordinates by pairing with the third layer, so \(\mu_{i,3-i}=h p^i r^{3-i}\) with \(h\ne0\) of degree at most four. On the socle the two targets correspond to \(1,t^2\) in \(H^0(C,\omega_C(1))=H^0(\mathbf P^1,\mathcal O(2))\), up to the common residue scalar. This uses the determinant \(t^3\) of \(q,B\) in \(U,V\).

For a quartic mapping to the target plane the first symbol is \(f(rU-pV)\). At least one \(f\ne0\), since the first-symbol kernel is \(kq^2\) and the targets are independent. Applying \(rU-pV\) to that product, the cubic contribution vanishes and the quadratic one forces
\[
 r^2\mu_{20}-2pr\mu_{11}+p^2\mu_{02}=0.
\]
Take all three top rows and the first six coefficients here as the nine rows of \(N\) in \((h_0,\ldots,h_4,\ell_0)\), with \(\ell_0\) the free lower correction. The other coefficients vanish for the chosen lift. This \(N\) extends the six-row determinant matrix of R-0071. It is unnecessary to factor its minors.

For any quartic \(F\) in the compatible source, define
\[
 A_i=\langle F\alpha,[t^{-i-1}]\rangle,\qquad
 B_j=\langle F\alpha,[t^{-j-1}U]\rangle
\]
on the overlap in the \(x=1\) frame of \(\mathcal O_W(-1)\). The ten rows \(A_1,B_0,\ldots,B_8\) vanish for either target, and \(A_0,A_2\) detect the two target coordinates. Only necessity of these ten equations is used. This removes the full projected multiplication tensor. The seven quartic columns are the six explicit first-symbol lifts from [the direction reduction](../../../../arguments/local-cohomology/direction_and_apolarity.md) and \(q^2\). In the \(p=1+t\) chart use
\[
 f=t^j-\tfrac c2t^{j+2}\quad(j=0,3,6),\qquad
 f=t^j-(1+b/2)t^{j+1}\quad(j=1,4,7).
\]
Indeed the forbidden coefficients \(2,5,8\) of \((p+tr/2)f\) vanish and the corresponding three equations solve for disjoint coefficients with unit pivot. The other charts use the same formula with the appropriate constant and linear terms, except \(p=bt,\ r=1\), where \(f_1=f_4=f_7=0\) away from \(b=-1/2\). At this exceptional value \(\operatorname{rank}N=6\) already rules out a nonzero ancestor.

For \(b=2,\ p=1+t,\ r=2+ct\) the following polynomial identities hold on the full kernel of \(N\), verified directly after solving rows \(0,1,3\). Write \(D_0=B_0-B_1+B_2-B_3\). Then
\[
\begin{aligned}
 A_1-2A_0+(c-5)D_0-B_4-B_5&=0,\\
 2A_2-c A_0+(8-4c)D_0+(8-2c)B_4-8B_5&=0 .
\end{aligned}
\]
This includes \(c=8\). For the four endpoint charts the ten projected rows plus \(N\otimes1_7\) contain the parameter times both target rows, with no parameter needed for \((1,t)\).
In the interior assume \(bc(b-c)(b-2)\ne0\). Solve rows \(0,1,3\) of \(N\) for the last three coordinates, clearing the pivot determinant \(-384b\). Denote the resulting six-by-three kernel parametrization for these rows by \(Q\). Write \(P,T\) for the ten vanishing and two target rows. The program checks exact divisibility of \(NQ\) by \(b-2\). Saturate the row module of \(K=NQ/(b-2)\) by \(b(b-c)\) and tensor the result with the identity of size seven. All these rows vanish on a candidate tensor. Indeed if a power of the nonzero scalar \(b(b-c)\) takes a row into the original module, that row still evaluates to zero.

The exact module test over \(\mathbf Q[b,c]\) places each row of
\[
 (bc(b-c)(b-2))^2 T(Q\otimes 1_7)
\]
in the sum of this module and the row span of \(P(Q\otimes 1_7)\). Thus both target coordinates vanish, a contradiction. This test works even before imposing tensor decomposability. Together with the endpoint and line calculations it covers every remaining primitive degree-one direction.

## Reproduction

Run the ancestor group of [the checks](../README.md). [cech.py](cech.py) builds the chart expansions and the Macaulay2 assertions. The ten rows test necessary vanishings only. The established finite reduction, including exclusion of the constant and quadratic directions, is an input.

## What the same question asks of a fixed embedded triple

The preceding ten-row proof does not need this alternative formulation. It explains how much freedom remains once the triple itself is known.

Let \(L=(F,G)\) be a proper equal-degree pair through \(C\), of degree \(\ell\) in each equation, and \(J_T=L S_I\cap S\) its full \(C\)-primary component. For \(\beta\in H_I^2(S)\), one has \(I L\beta=0\) exactly when \(I J_T\beta=0\), by primariness of the annihilator of every nonzero such class and equality after localization at \(I\). For the primariness statement embed the cyclic module in a regular-pair quotient using sufficiently high powers of \(q\) and \(x^2z-y^3\) as in [the colon formula](../../proofs/rank.tex). Write \(B_0=V(I J_T)\). Finite embedded parts do not affect \(H^1\). The entire degree-\((-\ell-3)\) source for a pair of socle targets is \(H^1(\mathcal O_{B_0}(\ell-1))^\vee\). The target map is dual to \(H^1\) of the map
\[
          \mathcal O_C(-1)^2\longrightarrow\mathcal O_{B_0}(\ell-1)
\]
given by \(F,G\). Thus the two targets must jointly annihilate the kernel on cohomology, which suffices as well.

For the remaining quartic case consider the embedded triples \(T\) from [the direction reduction](../../../../results/quartic_ancestor_direction_reduction.md) and [the necessary conormal splitting](../../../../arguments/local-cohomology/local_cohomology_conormal_geometry.md#intrinsic-conormal-splitting-required-by-every-common-quartic-ancestor). Here the three layers are \(\mathcal O,\mathcal O(-6),\mathcal O(-12+d_2)\) on \(\mathbf P^1\), \(d_2\in\{2,3,4\}\), with the required conormal quotient to \(\mathcal O(-14)\). By [the determinant of the triple contact module](../../../../results/quasiprimitive_triple_contact_module.md) the rank-two bundle \(V=(\mathcal J_T/\mathcal I_C\mathcal J_T)/{\rm torsion}\) has degree \(-26\). The kernel of the quotient has degree \(-12\), so \(V=\mathcal O(-12)\oplus\mathcal O(-14)\) by vanishing of the extension group. Its quotient \(\pi\) to \(\mathcal O(-14)\) is unique up to scalar.

On a fixed such triple only two conditions remain.

1. The connecting map from \(H^0(\mathcal O_T(3))\) to \(H^1(V(3))\) given by the sequence of \(\mathcal J_T/\mathcal I_C\mathcal J_T\) in \(\mathcal O_{B_0}\) vanishes.
2. The image of \(H^0(\mathcal J_T(4))\to H^0(V(4))\to H^0(\mathcal O_{\mathbf P^1}(2))\) via \(\pi\) contains the pencil spanned by \(s^2,t^2\).

Indeed finite torsion has zero \(H^1\). The three layers of \(\mathcal O_T(3)\) have degrees \(12,6,d_2\), while \(H^1(V(3))\cong k\) via \(\pi\). Thus the source has dimension at most one and attains one precisely under the first condition. Its generator takes each quartic to \(\pi(F)\) up to one common nonzero scalar by functorial duality on \(C\). The second condition supplies actual preimages of the two targets. Scaling the two forms independently realizes the ordered values. Conversely prescribed forms must have the correct two images up to a common scalar. Any common factor could be absorbed into the ancestor, contradicting the preceding lower-degree exclusion. The inherited generic length then forces the primary component to be exactly \(T\).

A successful triple would have no cubic equation. A general member of the proper quartic pencil would meet such a cubic properly, and the resulting complete intersection of degree twelve would equal \(T\) by purity. Its genus 19 differs from \(16-d_2\) by the three layers. Thus one may first impose \((J_T)_3=0\). The connecting map kills the twenty ambient cubics, leaving just \(d_2+1\) dimensions to test. This alternative still needs the actual embedded triple and its gluing.
