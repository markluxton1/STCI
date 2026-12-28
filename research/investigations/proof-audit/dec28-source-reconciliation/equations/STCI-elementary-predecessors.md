# Adjunction and the last embedded layer

*An elementary proof for embedded predecessors of the rational quartic*

Let \(C=[s^4:s^3t:st^3:t^4]\) and suppose two surfaces of degrees \(a,b\) meet properly in a curve \(Z\) supported on \(C\). Write \(ab=4m\). Removing one layer gives the residual curve \(Y=Z:C\) of generic length \(m-1\). Adjunction identifies the line we must put back as
\[
 \boxed{T=\mathcal I_Y/\mathcal I_Z
       \simeq\omega_C\otimes(\omega_Z|_C)^{-1}
       =\mathcal O_{\mathbf P^1}(14-4(a+b)).}
\]
Indeed \(\omega_Z=\mathcal O_Z(a+b-4)\), \(\omega_C=\mathcal O_{\mathbf P^1}(-2)\), and each ambient twist adds four on the parameter line. The first identification is the [Noether linkage sequence, Proposition 2.3](https://arxiv.org/pdf/math/0003075). Sections 2–3 also verify it directly with a two-by-two determinant.

Given the embedded \(Y\), we ask which quotients of its equations onto \(T\) have a kernel generated locally by two equations, and which kernels come from two homogeneous forms of the prescribed degrees.

For the rational quartic, if the generic slice is noncurvilinear and a homogeneous pair exists, the bad conic must be a double line at some point. Sections 1–4 prove this using multiplication, binary forms and two affine charts. Section 5 keeps the separate multiplicity calculation. We work over an algebraically closed field of characteristic zero.

## 1. Counting generators after one extension

Let \(R=k[[x,y]],\ \mathfrak m=(x,y)\) and let \(J\) have finite positive colength. Write \(M=J/\mathfrak mJ\), \(E=\mathfrak m/\mathfrak m^2\), and \(g=\dim M\). A nonzero functional \(\lambda:M\to k\) specifies one additional dimension by taking its kernel \(J'\) in \(J\).

Choose minimal generators \(f_1,\ldots,f_{g-1},h\) adapted to the quotient, with \(\lambda(f_i)=0,\ \lambda(h)=1\). Then
\[
             J'=(f_1,\ldots,f_{g-1},xh,yh).
\]
The first \(g-1\) remain independent modulo \(\mathfrak mJ'\), since they were already independent modulo \(\mathfrak mJ\). The only question is how many of \(xh,yh\) are redundant.

Take any relation \(b_1 f_1+\cdots+b_{g-1}f_{g-1}+b_g h=0\). All coefficients vanish at the origin. The linear part of \(b_g\) records a combination of \(xh,yh\) that vanishes modulo \(\mathfrak mJ'\). Conversely every such dependence gives a relation by writing the error in \(\mathfrak mJ'=\sum_{i<g}\mathfrak m f_i+\mathfrak m^2 h\).

In any basis, let \(K\) be the module of relations among the generators and write \(\lambda_i=\lambda(f_i)\), with \(f_g=h\) in the adapted basis. The map is
\[
 D_\lambda:K/\mathfrak m K\longrightarrow E,\qquad
 (b_i)\longmapsto \sum_i\lambda_i b_i\bmod\mathfrak m^2.
\]
We have proved
\[
 \boxed{\mu(J')=\mu(J)+1-\operatorname{rank}D_\lambda.}
\]
In a plane the extension is a complete intersection exactly when this number is two. This is also the Gorenstein criterion for a finite plane algebra.

For \(J=\mathfrak m^2\) take the ordered generators \(x^2,xy,y^2\). The relations \((-y,x,0),(0,-y,x)\) give
\[
 D_\lambda=\begin{pmatrix}\beta&\gamma\\-\alpha&-\beta\end{pmatrix},
 \qquad(\alpha,\beta,\gamma)=\lambda(x^2,xy,y^2).
\]
The good points are precisely the complement of \(\alpha\gamma=\beta^2\).

For \(J=(x^r,xy,y^s)\) with \(r,s\ge2,\ r+s>4\), use \((-y,x^{r-1},0)\) and \((0,-y^{s-1},x)\). These generate all relations by successively canceling the pure powers. At least one of the powers \(x^{r-1},y^{s-1}\) has zero linear part. The determinant up to sign is \(\lambda(x^r)\lambda(y^s)\). Both pure powers must reach the new line.

### How many relations are there?

Here is an elementary count used below. A relation has the form \(xP+yQ\) for two coefficient vectors. Writing \(f\) for the list of generators, coprimality gives
\[
             P\cdot f=yw,\qquad Q\cdot f=-xw .
\]
Changing the decomposition changes \(w\) by an element of \(J\). The class of \(w\) runs over \((J:\mathfrak m)/J\), since the two equations can be solved whenever \(xw,yw\in J\). If \(w\in J\), subtract a representation of \(w\) times \((y,-x)\) from \((P,Q)\). Both vectors then become relations, so the original relation is in \(\mathfrak mK\). Conversely relations in \(\mathfrak mK\) give zero class.

To count this quotient, put \(A=R/J,\ n=\dim A\). Pairs \((p,q)\in A^2\) with \(xp+yq=0\) form a space of dimension \(n+1\). Sending a pair to \(x\tilde p+y\tilde q\bmod\mathfrak mJ\) maps onto \(M\). Its kernel consists of \((-yz,xz)\) for \(z\in A\), by correcting the lifts by elements of \(J\) and canceling \(x,y\). The kernel has dimension \(n-\dim((J:\mathfrak m)/J)\). Thus
\[
          \dim K/\mathfrak mK=\dim((J:\mathfrak m)/J)=g-1 .
\]
In particular there are two independent relations modulo \(\mathfrak m K\) for three generators. For two generators \((J:\mathfrak m)/J\) is a line and is the unique ideal of length one in \(A\), since every ideal of length one is killed by \(\mathfrak m\).

## 2. The complete local test

Four or more generators cannot pass. For \(J=(x,y^n)\) with \(n\ge2\), the test is \(\lambda(y^n)\ne0\). For \(J=\mathfrak m\) all choices work. For the noncurvilinear case \(J\subset\mathfrak m^2\), a successful extension requires exactly three generators. Here is a direct proof which also explains how the two quadratics of an actual pair determine the bad conic.

Suppose \(J'=(F,G)\) is successful. Write
\[
 F=ax+by,\quad G=cx+dy,\quad h=ad-bc.
\]
Then \(xh=dF-bG,\ yh=-cF+aG\). Moreover \(h\notin(F,G)\). Otherwise write \(h=PF+QG\). The two identities and coprimality of \(F,G\) imply \(d=xP+uG,\ c=-yP+vG\). Substitution gives \(G=(vx+uy)G\), impossible. By §1, \(h\) therefore generates the unique line \(((F,G):\mathfrak m)/(F,G)=J/(F,G)\). This is the local adjunction determinant. Since all four coefficients are in \(\mathfrak m\),
\[
 J=(F,G,h),\qquad \mathfrak mJ=\mathfrak m(F,G).
\]
So these three generators are minimal. This proves the remaining assertion for two-generator predecessors as well.

For three generators the bad locus is the determinant of a two-by-two matrix of linear forms, possibly identically zero. To identify its shape when a good point exists, write
\[
 F=ax^2+bxy+cy^2,\qquad G=dx^2+exy+fy^2
\]
with new coefficients in \(R\). Put
\[
 u=(af-cd)x+(bf-ce)y,\qquad v=(ae-bd)x+(af-cd)y,\qquad h=yu.
\]
The preceding determinant construction gives this \(h\) by grouping \(F=x(ax+by)+y(cy)\) and similarly for \(G\). Direct multiplication gives
\[
 xv=h+eF-bG,\quad xu=fF-cG,\quad yv=-dF+aG,\quad yu=h.
\]
The identities \(y(xv)-x(yv)=0\) and \(y(xu)-x(yu)=0\) give two relations among \(F,G,h\). Their \(h\) coefficients are \(y,-x\), so they are independent modulo \(\mathfrak m K\). For \((p,q,z)=\lambda(F,G,h)\), rotate the two rows of \(D_\lambda\) by \((A,B)\mapsto(B,-A)\) to obtain the equivalent matrix
\[
 \begin{pmatrix}z+ep-bq&fp-cq\\-dp+aq&z\end{pmatrix}.
\]
The discriminant of its determinant as a quadratic in \(z\) is just the discriminant of \(pG_2-qF_2\), where subscripts denote quadratic terms.

If the length \(m\) upstairs exceeds four, the two quadratics have a common linear factor whenever they are independent. Otherwise their linear multiples span all cubics, and the quotient has length four. The last nonzero power of the maximal ideal upstairs equals the adjunction line, by uniqueness in §1. It is in the cube for \(m>4\), since if the cube vanishes, the square has dimension at most one and the whole length is at most \(1+2+1\). Hence the predecessor and the extension have exactly the same space of quadratic terms. Completing the square now gives the whole list.

| Quadratic terms in the predecessor, \(m>4\) | Bad conic if a good point exists |
|---|---|
| None, or just multiples of a square | A double line |
| One square-free quadratic up to scale | Two distinct lines |
| Two independent quadratics with a common factor | Two distinct lines |

Indeed in the last row \(\operatorname{disc}(l(\alpha x+\beta y))\) is the square of a nonzero linear form in \(\alpha,\beta\). In the first row it vanishes identically.

## 3. Adjunction along the quartic

Let \(I=\mathcal I_C,\ J=\mathcal I_Y\) for a pure predecessor of generic length \(m-1\). Write \(E=I/I^2,\ M=J/IJ\), and use \(\mathcal O(j)\) for degree \(j\) on the parameter line. The added line sits in
\[
 0\longrightarrow\mathcal I_Z\longrightarrow J
   \xrightarrow{q} T\longrightarrow0 .
\]
Since \(I\) kills \(T\), the quotient factors through \(M\). Conversely any surjection \(M\to T\) defines an embedded extension by taking the kernel in \(J\). It stays pure because both \(T\) and \(\mathcal O_Y\) have no parameter torsion.

**The degree of the quotient.** For homogeneous \(F,G\) of degrees \(a,b\), put \(H=\mathcal O(-4a)\oplus\mathcal O(-4b)\). The determinant \(h\) of §2 computes adjunction in coordinates. Changing the pair of equations multiplies \(h\) by the determinant of the change. Changing \(x,y\) divides it by the determinant of their change. The ambiguity in writing \(F=ax+by\) adds a multiple of \((-y,x)\) to the row, so changes \(h\) by a multiple of \(G\), and likewise for the other row. Hence
\[
       T=\det H\otimes(\det E)^{-1}
          =\omega_C\otimes(\omega_Z|_C)^{-1}
          =\mathcal O(14-4(a+b)).
\]
Here \(E=\mathcal O(-7)^2\) as checked in §4. All the degree constraints on the added dimension come from this formula.

**The local test in families.** Use a parameter \(t\) along the curve. Purity makes the completed algebras finite and torsion-free over \(k[[t]]\), hence free. Reduction modulo \(t\) preserves the extension sequence, the generators and their relations. Indeed \(t\) is regular on the quotient and on its ideal, so reducing their two presentation sequences stays exact.

In the generically noncurvilinear case \(J\subset I^2\) everywhere, since the linear terms vanish generically on \(C\). A successful predecessor therefore has three generators at every point. A jump to four fails §1. In the three-generator case \(M\) is a rank-three bundle, and the relations restricted to \(C\) give a rank-two bundle \(\mathcal K\). Concretely, take the local relation module \(K\) modulo \(IK\). These spaces glue under changes of minimal generators. Any ambiguity in lifting a change of generators has columns in \(K\), and acts trivially on \(K/IK\) since the coefficients of every relation lie in \(I\). Both bundles have constant fiber dimensions by §1.

Contract the linear coefficients of the relations with \(q\), exactly as in §1. With the line twists restored, this gives
\[
               D_q:\mathcal K\longrightarrow E\otimes T .
\]
The kernel ideal is locally cut out by two equations precisely when \(D_q\) is invertible everywhere. Invertibility already forces \(q\) to be onto.

Thus before specifying the degrees, \(\mathcal K\) must be two copies of the same line. For a pair of degrees \(a,b\) the required splitting is
\[
 \mathcal K\simeq\mathcal O(7-4(a+b))^2,\qquad
 \mathcal K\otimes(\det E)^{-1}\simeq E^\vee\otimes T
                 \simeq\mathcal O(21-4(a+b))^2 .
\]
The second formula expresses the same condition in the multiplication coordinates \(w\) of §1. In fact a relation \(xP+yQ\) corresponds to \(w\otimes(x\wedge y)\), with \(P\cdot f=yw,\ Q\cdot f=-xw\). Changing the normal frame multiplies \(w\) by the inverse determinant. Equivalently, multiplication on \((J:I)/J\) followed by \(q\) gives the same matrix up to the alternating identification \(E\otimes(\det E)^{-1}=E^\vee\). Once the required splitting holds, every \(D_q\) is a constant two-by-two matrix in these frames. Its determinant can be tested at one point.

The local generators \(F,G,h\) give \(0\to H\to M\to T\to0\). For \(a,b\ge4\) every map \(H\to T\) vanishes by degrees. So the last quotient is unique up to scale. The sequence also splits since the two degrees in \(H\otimes T^{-1}\) are nonnegative, but no splitting is needed.

**The actual equations.** Given \(ab=4m\) and three generic generators, all that remains for a fixed \(Y\) is to find coprime homogeneous forms through \(Y\) of the prescribed degrees. Indeed two forms cannot generate the old ideal at the generic point. Their intersection therefore has length at least \(m\) there. This uses up all \(ab\) degrees by Bézout. By §1 the length-one ideal at the generic point is unique, so \(Y=Z:C\) there and hence everywhere by purity. Equivalently both spaces of forms must be nonzero with no common fixed surface. First choose one form avoiding the fixed factors of the other space, then choose the second avoiding the finitely many factors of the first.

For a specified quotient, the forms must map to zero under \(q\). This is automatic in degrees \(a,b\ge4\) because their images have degrees \(14-4b,14-4a\). In generic rank two one must still check strict containment at the generic point, equivalently dependence of the chosen classes in the old two-dimensional generator space.

For example \(Y=V(I^2)\) has \(M=\operatorname{Sym}^2 E\). The quotient is a symmetric product \(E\otimes E\to T\), perfect by the conic test in §1. Taking determinants of \(E\simeq E^\vee\otimes T\) forces \(T=\mathcal O(-14)\). The simultaneous requirements \(a+b=7\), \(ab=16\) are impossible.


## 4. Two distinct lines cannot persist everywhere

Suppose a homogeneous endpoint has noncurvilinear generic slice and two distinct bad lines at every point. By §2, a square-free quadratic term is available everywhere, possibly from different equations.

The two surfaces vanish to order at least two along \(C\). On the smooth quadric \(Q\) containing \(C\), their restrictions have bidegree \((a,a),(b,b)\) and contain \(2C\) of type \((2,6)\). Neither surface can contain \(Q\), since the other would have to cut out a multiple of \((1,3)\) in equal bidegree. Hence \(a,b\ge6,\ m\ge9\).

**A local observation.** Near any point take a local combination with square-free quadratic term. Over the completed parameter ring this term factors into two independent coordinates, since the distinct roots lift successively by solving linear equations with nonzero derivative. In these coordinates the whole equation can be written \(XY\). Indeed after the quadratic term, any error of degree \(j\) is \(XU+YV\), which is absorbed to that order by replacing the factors by \(X+V,Y+U\). Only finitely many orders matter for length \(m\).

Modulo \(XY\) the other equation is a sum of a series in \(X\) and a series in \(Y\). If their first exponents are \(r,s\), the length is \(r+s\). There are two chains with a common unit and proportional last powers. Neither exponent can decrease on specialization, and their sum is fixed. So neither changes. In particular the dimension of the quadratic space is constant, two if one exponent is two, one otherwise.

**Case 1. Two independent quadratics everywhere.** They share a unique linear factor spanning \(R\subset E\). Write \(R=\mathcal O(-7-d)\), \(d\ge0\). Dividing both symbols by their common factor gives a basis in every fiber, so
\[
 H\simeq R\otimes E,\qquad
              4(a+b)=28+2d .
\]
Thus \(d\ge10\). But the long chain gives a nonzero map
\[
       (E/R)^{m-2}\longrightarrow T.
\]
Indeed the next power is zero and a factor from \(R\) kills a product of this length, as one sees in the two chains. The source has positive degree \((d-7)(m-2)\) and the target has negative degree. Impossible.

**Case 2. One square-free quadratic everywhere.** In a balanced frame its three coefficients, up to scale, are binary forms of the same degree with no common zero. Their discriminant never vanishes. A binary form of positive degree has a zero, so the three coefficients are constant. Write the quadratic as \(w\ell\) with two independent constant linear forms.

Here is where the second-order geometry of this embedding enters. Along at least one axis, say \(w=0\), the chain has length exponent at least four since \(r+s=m\ge9\). It suffices to choose this axis generically. In a local equation normalized to begin with \(w\ell\), the coefficient of \(\ell^3\) is then **forced**. In fact the difference of any two normalized equations has order at least three. In the coordinates \(XY=0\) just constructed, no such difference has a pure cubic on the long axis. This assertion about the leading cubic is unchanged by higher coordinate corrections. It holds everywhere by equality of regular functions on a dense open set.

On the first chart of the quartic write a nearby point as
\[
 [1:z:z^3+A:z^4+B],\qquad u=B-\tfrac32zA,\quad v=A .
\]
On the other chart put
\[
 Z=\frac{z^3+A}{z^4+B},\quad A'=\frac z{z^4+B}-Z^3,\quad
 B'=\frac1{z^4+B}-Z^4,\quad
 u'=A'/2,\quad v'=-3ZA'+2B'.
\]
Keeping linear terms gives \(u'=z^{-7}u,\ v'=z^{-7}v\), verifying the balanced frame. Normalize \(w=u+\theta v,\ \ell=v\) when possible for the computation on the axis. The complementary factor of the quadratic may differ from \(v\) by a multiple of \(w\) after rescaling, which has no effect on the pure cubic. Modulo cubic and higher terms, on \(w=0\) direct expansion gives
\[
 z^7w'=h_\theta(z)\ell^2,\qquad
 h_\theta=3\theta^3z^{-5}-\tfrac32\theta^2z^{-4}
             +\tfrac34\theta z^{-3}-\tfrac38z^{-2}.
\]
For \(w=v,\ell=u\) it gives \(h_\infty=3z^{-5}\).

Let \(c_0(z),c_\infty(Z)\) be the forced pure cubic coefficients of the normalized equation on the two charts. They are regular, hence polynomials, since at every point one can divide by a nonvanishing quadratic coefficient. Multiply the second equation by \(z^{14}\) to match the quadratic terms and compare the pure cubics on \(w=0\). The result is
\[
              c_0(z)-z^{-7}c_\infty(1/z)=h_\theta(z).
\]
The left has powers at least zero or at most \(-7\). The right has a nonzero term strictly between those ranges for every direction. This is impossible.

**Conclusion.** Somewhere on \(C\) all quadratic terms are multiples of one square, or they all vanish. That is precisely a double bad line. No analysis of the manner of collision is used.

## 5. Optional. The multiplicity calculation in one basis

Assume the generic predecessor is \((x^2,xy,y^{m-2})\). Keep \(R\) for the saturated common factor of its generic quadratic terms. Work over \(D=k[[t]]\) near a point and let \(B\) be the free rank-\(m\) algebra of the completed endpoint. Put \(n=m-2\). Choose \(x\) lifting \(R\), and \(y\) a general complementary variable. Define

* \(e\) as the vanishing order of the determinant of the two quadratic terms after dividing by \(x\).
* \(f\) as the vanishing order of \(y^n\) in the adjunction line.
* \(v\) as the length of the torsion in \(B/yB\).

Denote the corresponding divisors by \(D_Y,P_Y,V\), respectively. Here are the details that make the identification and the parity check elementary.

Write
\[
 F=x^2a(x)+yb,\quad G=x^2c(x)+yd,\quad w=ad-cb,\quad \tau=xw.
\]
All coefficients can depend on \(t\). Then \(yw=0\), and §2 shows that \(\tau\) generates the adjunction line even on the special slice. Modulo \((x,y)^2\), \(w=\Delta x\), where \(\Delta\) is the divided quadratic determinant. Thus \(w^2=\Delta\tau\). Write \(y^n=u\tau\), so \(e=\operatorname{ord}\Delta,\ f=\operatorname{ord}u\).

Both \(e\) and \(f\) are visible on the predecessor. Project \((J:I)/J\) to \(E\) by taking linear terms. Multiplication identifies this rank-two space with \(E^\vee\otimes T\) by §3. The class of \(w\) is dual to \(x\) with value \(\tau\). The class dual to \(y\) has zero linear part generically and hence everywhere. Thus the image is generated by \(\Delta x\), with vanishing order \(e\). Multiplying by \(y\) identifies the kernel line with \(T\), so \(f\) is also the vanishing order of \(y^{n-1}\) in that kernel.

The torsion in \(B/yB\) is \(D[[x]]/(a,c)\) via multiplication by \(x^2\), with free quotient \(D[x]/x^2\). To read it geometrically put \(y=y_0-zx\) for an indeterminate slope \(z\), extending scalars to \(k(z)[[t]]\). Then \(a,c\) are exactly \(F(x,zx)/x^2,G(x,zx)/x^2\). Their intersection length is the multiplicity of the vertical exceptional fiber. If only the arithmetic test is wanted, the torsion definition suffices.

Take a linear functional on \(B\) sending \(\tau\) to one. Its product pairing is perfect. Modulo \(t\), every nonzero ideal contains a line killed by \(x,y\), obtained by multiplying the ideal by the maximal ideal until the last nonzero power. By §§1–2 that line is generated by \(\tau\). Hence the pairing matrix is invertible modulo \(t\).

For a full list of vectors call the order of its determinant in an integral basis its index. Let \(l\) be the index of \(1,x,y,\ldots,y^n\), a basis over the fraction field. Two observations finish the proof.

1. The annihilator of \(y\) has basis \(\tau,w\). These pair with \(1,x\) by a matrix of determinant one, and the free part of \(B/yB\) has rank two. The list \(1,y,\ldots,y^{n-1}\) modulo the annihilator therefore has index \(l+e-f\), by appending \(w,\tau\) in place of \(x,y^n\). Multiplication by \(y\) takes that list to \(y,\ldots,y^n\), of index \(l\) in the kernel of \(B\to D[x]/x^2\). The missing index is exactly \(v\). Thus \(v=f-e\).
2. On \(1,y,\ldots,y^n,w\) the product pairing has determinant \(\pm u^{m-1}\Delta\). The powers have antidiagonal \(u\) and zeros beyond it. The last vector pairs to zero with all positive powers and with itself to \(\Delta\). A change of basis multiplies a pairing determinant by a square. Thus \((m-1)f+e\) is even.

Consequently \(P_Y=D_Y+V\) point by point. For odd \(m\) every coefficient of \(D_Y\) is even. For even \(m\) every coefficient of \(V\) is even. This calculation needs no assumption of constant transverse Hilbert function.

## Sources and scope

The general cover problem is treated by [Elias–Silva](https://www.cambridge.org/core/journals/proceedings-of-the-royal-society-of-edinburgh-section-a-mathematics/article/abs/on-teter-rings/34A2875BB96E711972604B06D06E94E1) and [Elias–Homs–Mourrain, §5](https://arxiv.org/pdf/1901.04165). The local adjunction determinant in §2 is the plane case of [Wiebe’s criterion](https://arxiv.org/abs/math/0703880). The fixed-source criterion is [R-0151](https://github.com/markluxton1/STCI/blob/main/research/results/penultimate_coordinate_sections.md). The two-chart calculation uses the repository’s [constant-direction obstruction](https://github.com/markluxton1/STCI/blob/main/research/arguments/equations/global_lifting_interfaces.md#4-applying-accepted-p-010-data-to-c0). The point here is the elementary proof and its application, with no novelty claim.

The exceptional-fiber interpretation of the conic and the additional parity statement for two even exponents are independent of this main argument. They are retained in the longer companion note. This exclusion leaves open the families with the required degenerations.
