# The extension conic of an embedded predecessor

**Rational quartic • 26 December 2026**

Work over an algebraically closed field of characteristic zero, except where indicated. Write \(C=[s^4:s^3t:st^3:t^4]\), \(I=I_C\), and \(E=I/I^2=\mathcal O(-7)^2\). Here \(\mathcal O(j)\) denotes a binary twist on \(\mathbf P^1\), while \((d)\) on an ambient ideal denotes the usual projective twist. An ambient twist by \(d\) adds \(4d\) to degrees on \(C\).

## Main conclusions

* At a three-generator plane ideal admitting a one-step Gorenstein cover, the bad quotients form exactly the exceptional fiber of the blowup of that ideal, scheme-theoretically. For predecessor length greater than three this conic is two lines or a double line. The two lines are distinct precisely when the ideal contains a quadratic leading term with distinct factors.
* **An everywhere reduced extension conic is impossible for a homogeneous endpoint** in the three-generator case. Thus even if the generic ideal is \((xy,x^r,y^s)\), at some point every quadratic initial relation must be a multiple of one square, or all quadratic relations must disappear.
* If generically the predecessor is \((x^2,xy,y^{m-2})\), the drop of the quadratic pencil has a positive divisor \(D\). It is visible directly in the predecessor socle. The vanishing divisor \(P\) of the highest ordinary power on the predecessor satisfies \(P=D+V\), where \(V\) counts the vertical exceptional fibers with their actual cycle multiplicities. For odd \(m\), \(D\) is even coefficient by coefficient. For even \(m\), \(V\) is even coefficient by coefficient. This allows jumps in the Hilbert function.

The fixed-embedding global generator test and its one-quotient determinant already appear in the repository. The arguments below separate those inputs from the varying conic and divisor calculations. No unrestricted STCI exclusion or literature priority claim is intended.

## 1. Existing theory and the question left by it

For a non-Gorenstein local Artin quotient of a power series ring over a field, existence of a Gorenstein cover of colength one is the Teter problem. [Elias–Silva, *On Teter rings*](https://www.cambridge.org/core/journals/proceedings-of-the-royal-society-of-edinburgh-section-a-mathematics/article/abs/on-teter-rings/34A2875BB96E711972604B06D06E94E1) and [Elias–Homs–Mourrain, Prop. 3.11 and Thm. 5.6](https://arxiv.org/pdf/1901.04165) give the inverse-system criterion and open determinantal parameter space. In their notation one seeks \(F\) in the first integral of \(J^\perp\) such that \(\mathfrak m\circ F=J^\perp\). For a finite-colength plane ideal contained in \(\mathfrak m^2\), three generators are necessary and \(e(J)=\ell(R/J)+1\) is then equivalent to existence over an infinite field, by minimal reductions. The latter test is already in the repository.

The [one-step repair note](https://github.com/markluxton1/STCI/blob/main/research/arguments/one_step_boundary_repair.md) and [quasiprimitive extension note](https://github.com/markluxton1/STCI/blob/main/research/arguments/normal-geometry/quasiprimitive_lci_extensions.md) solve the generically curvilinear embedded step by complementary products and a splitting. The more directly overlapping [penultimate equation bundle](https://github.com/markluxton1/STCI/blob/main/research/arguments/normal-geometry/penultimate_equation_bundle.md) already evaluates the rank-three Tor determinant at the unique candidate adjunction quotient and tests the actual sources. [R-0151](https://github.com/markluxton1/STCI/blob/main/research/results/penultimate_coordinate_sections.md) gives the complete fixed-predecessor criterion, including the fact that three generic generators make coprimality sufficient.

The remaining question here is what happens to **all** quotient directions at once, how their degenerations constrain families, and how to see those degenerations on the lower curve. Sections 2–6 give direct arguments. References to the repository are to the main branch as consulted on the date above.

## 2. A plane step and its exceptional fiber

Let \(R=k[[x,y]]\), \(\mathfrak m=(x,y)\), \(A=R/J\) of finite positive length, \(U=J/\mathfrak mJ\), \(g=\dim U\). Parametrize nonzero functionals on \(U\) up to scalar, writing \(\mathbf P(U^*)\) for this space. The new ideal \(J'\) is the inverse image of the hyperplane. Conversely any embedded colength-one step arises this way. It is important that the classification keeps the embedding.

The sequence \(0\to k\to R/J'\to A\to0\) gives
\[
 \operatorname{Tor}_2(A,k)\xrightarrow{\delta_\lambda}
 \mathfrak m/\mathfrak m^2\longrightarrow J'/\mathfrak mJ'
 \longrightarrow U\xrightarrow{\lambda} k\to0.
\]
For a minimal Hilbert–Burch matrix \(B\) of size \(g\times(g-1)\), the columns of \(\delta_\lambda\) are the linear forms in the row \(\lambda B\bmod\mathfrak m^2\). Indeed lift \(\lambda\) on the generators to coefficients in \(R\). Evaluating a syzygy gives an element of \(\mathfrak m\), independent modulo its square of the lifts. Thus
\[
 \boxed{\mu(J')=g+1-\operatorname{rank}\delta_\lambda.}
\]
An Artin quotient of a regular local plane is Gorenstein precisely for two ideal generators. Consequently:

| \(g\) | Good locus |
|---|---|
| 2 | Rank one. For \(J=(x,y^n)\), \(n\ge2\), this means \(\lambda(y^n)\ne0\). For \(J=\mathfrak m\) all points work. For \(J\subset\mathfrak m^2\) none work, by the Koszul syzygy. |
| 3 | The complement of \(\det\delta_\lambda=0\) in the plane, empty if the polynomial is identically zero. |
| \(\ge4\) | Empty. |

Equivalently the Koszul complex gives \(\operatorname{Tor}_2(A,k)=\operatorname{Soc}(A)\otimes\det(\mathfrak m/\mathfrak m^2)\). Up to the standard alternating identification, \(\delta_\lambda\) is the pairing \((v,s)\mapsto\lambda(v\tilde s)\) of the normal variables with the old socle. This follows by lifting the cycle \(s\,e_x\wedge e_y\). A successful quotient pairs the old socle perfectly with the old cotangent space when \(g=3\).

For \(J=\mathfrak m^2\), take columns \((-y,x,0)^t,(0,-y,x)^t\). The determinant is \(\alpha\gamma-\beta^2\). On the conic the rank is one and the new ideal has three generators. Off it the length-four algebra has Hilbert function \((1,2,1)\) and perfect binary multiplication into the socle. This calculation also works in characteristic two.

### Why the bad conic is intrinsic

Suppose \(g=3\) and there is a good quotient. Put \(Q=J'\). Then \(J=Q:\mathfrak m\), since the new socle has length one. Here \(Q\subset\mathfrak m^2\). With \(Q=(F,G)\), write \(F=ax+by,\ G=cx+dy\) and \(h=ad-bc\). Koszul comparison gives \(J=(F,G,h)\) and
\[
 xh=dF-bG,\qquad yh=-cF+aG.
\]
In particular \(\mathfrak m h\subset\mathfrak m Q\). The Hilbert–Burch rows may be taken as \((d,-c),(-b,a),(-x,-y)\). Write each row as a two-by-two matrix times \((x,y)^t\), transposing the row for this notation. The sum of these matrices with coefficients \(F,G,h\) kills \((x,y)^t\), so its determinant is zero in the domain \(R\). Modulo \(\mathfrak m\) on the coefficients this gives the conic relation in the special fiber ring
\[
 \mathcal F(J)=\bigoplus_{n\ge0}J^n/\mathfrak mJ^n.
\]
The coefficient of \(h^2\) is a unit, so \(J^2=QJ\). This also follows from [Corso–Goto–Huneke–Polini–Ulrich, Thm. 2.4](https://arxiv.org/pdf/1409.5481), applied with \(s=1\) to a parameter ideal of order at least two in a power series plane.

There are no more relations beyond multiples of this quadric. Indeed \(J^n=Q^n+hQ^{n-1}\) and \(\mathfrak mJ^n=\mathfrak mQ^n\). The \(n+1\) monomials from \(Q^n\) are independent modulo \(\mathfrak mQ^n\). The additional \(n\) monomials are independent even modulo \(Q^n\), by \(\operatorname{gr}_Q R=(R/Q)[u,v]\) and \(h\ne0\bmod Q\). Hence the Hilbert function is \(2n+1\). This proves
\[
 \operatorname{Proj}\mathcal F(J)=V(\det\delta)\subset\mathbf P(U^*)
\]
with its scheme structure. In particular the double line has geometric meaning.

### The conic for every longer predecessor

Write \(m=\ell(R/Q)>4\). Its socle lies in the cube of the maximal ideal. Otherwise a plane Gorenstein algebra of embedding dimension two and socle degree at most two has length at most four. Thus \(J\) and \(Q\) have the same space \(W\) of quadratic initials. The two quadratic terms \(F_2,G_2\) cannot be coprime, which would give length four.

In the preceding matrix the determinant in the quotient coordinates is \(\det(z\,1+M(u,v))\), after an immaterial choice of signs. As a quadratic in \(z\), its discriminant is the binary discriminant of \(uG_2-vF_2\), up to changing the two parameters or multiplying by a unit. Indeed for \(M=\left(\begin{smallmatrix}p&q\\r&s\end{smallmatrix}\right)\), the form \(\det((x,y)^t,M(x,y)^t)\) has discriminant \((p-s)^2+4qr\), and the two rows of cofactors give \(G_2,-F_2\) up to signs. Completing the square gives the table over a geometric point.

| \(W\) | Bad conic |
|---|---|
| zero or spanned by a square | double line |
| spanned by a square-free quadratic | two distinct lines |
| two-dimensional, necessarily \(h\langle x,y\rangle\) for a linear \(h\) | two distinct lines |

This table assumes a good quotient exists. Without it the determinant can vanish identically. If a square-free quadratic occurs, formal coordinates put one member of \(Q\) in the form \(xy\) by the formal Morse lemma. Modulo it, the other is a sum of pure powers times units. The quotient has length \(r+s\), its two top powers are proportional, and the predecessor is \((xy,x^r,y^s)\), \(r,s\ge2\), over an algebraically closed field. This also follows by counting the two chains of monomials. The quadratic pencil is two-dimensional exactly when one exponent is two and \(m>4\). Conversely for that monomial predecessor the determinant is the product of the two quotient coordinates on the pure powers.


## 3. Globalizing the whole test

Let \(Y\) be a pure embedded predecessor on \(C\) of generic length \(m-1\), \(J=\mathcal I_Y\), \(M=J/IJ\). For any line \(T\) on \(C\), every surjection \(M\to T\) defines an embedded pure extension \(Z\) by the kernel in \(J\). This follows from the depth lemma applied to \(0\to T\to\mathcal O_Z\to\mathcal O_Y\to0\), with pushforwards understood. Conversely an embedded pure step with pure quotient and generic increment one has such a kernel line. The action of \(I\) on the increment vanishes generically and hence everywhere by purity.

At each point take a lift of a uniformizer on \(C\). The completed algebras are free over the resulting DVR by purity, so the exact sequence stays exact on the transverse plane. Minimal generator numbers of the two ideals agree with those on the slice, by regularity of the parameter on their quotients and Nakayama. Consequently the local table must hold at **every** point. It handles generator jumps without discarding the special fibers of \(M\).

If the generic number is two, a noncurvilinear generic algebra cannot pass. For a generically curvilinear predecessor of length at least two the complementary products and splitting of the two linked notes apply. If the generic number is three, any jump to four is fatal. Otherwise \(M\) is a vector bundle of rank three by the DVR structure theorem, and \(J\subset I^2\) since this holds generically and \(\mathcal O/I^2\) is pure.

Put \(S=\operatorname{Ann}_{\mathcal O_Y}(I)\). It is a rank-two bundle whose fibers are exactly the slice socles. Indeed it is the kernel of the two multiplications by local normal variables on a finite free module, of constant kernel dimension two on all fibers. Multiplying ambient lifts gives a canonical map
\[
 E\otimes S\longrightarrow M.
\]
For a proposed \(q:M\to T\), write \(\beta_q:S\to E^\vee\otimes T\) for the induced pairing. Then the complete list of embedded lci extensions by \(T\) is
\[
 \{[q]\in\mathbf P\operatorname{Hom}(M,T):\ \beta_q\text{ is everywhere invertible}\}.
\]
Invertibility forces surjectivity. The relative conic is the determinant-zero locus in the bundle of quotient planes. This description uses the actual multiplication on \(Y\) and no global retraction to \(C\).

On the rational quartic there is an especially short classification **before specifying the degrees**. Write \(T=\mathcal O(t)\). Necessarily
\[
 S=\mathcal O(t+7)^2.
\]
If the socle is unbalanced no line works. Otherwise this fixes \(t\), and all the \(\beta_q\) are constant two-by-two matrices after choosing splittings. Their determinants define a single quadric on \(\operatorname{Hom}(M,T)\). If identically zero there is no extension. Otherwise its projective complement is the entire answer. More explicitly, the image of the linear map from quotients to pairings is a linear subspace of matrices and it suffices to test any one fiber. This is the global version of varying all the quotient directions.

One useful special case is a double line at the generic point, with some successful \(q_0\). Then the relative quadratic equation is a square on every fiber. Normalize its linear factor by its value one on \(q_0\). Polarizing the determinant against \(q_0\) and dividing by two gives that factor globally using \(q_0\) to trivialize the determinant target. Equivalently it gives \(i:T\to M\), with \(q_0 i=1\). In more detail, the factor on \(\mathcal Hom(M,T)\) is \(q\mapsto \frac12\operatorname{tr}(\beta_{q_0}^{-1}\beta_q)\), a section of \(M\otimes T^{-1}\). Its square agrees with the normalized determinant generically, hence everywhere. The good quotients normalize to retractions of \(i\), a torsor under \(\operatorname{Hom}(M/iT,T)\). The image line is intrinsic as the annihilator of the reduced bad hyperplane. If no \(q_0\) is given, the balanced-socle determinant test above decides existence directly.

## 4. Actual homogeneous sources

Let \(a\le b\), \(ab=4m\), and set
\[
 A=a+b,\quad T=\omega_C(4-a-b)=\mathcal O(14-4A),\qquad
 H=\mathcal O(-4a)\oplus\mathcal O(-4b).
\]
The adjunction quotient follows from [Franco–Kleiman–Lascu, Props. 2.1 and 2.3](https://arxiv.org/pdf/math/0003075) for a CM curve linked in a codimension-two complete intersection in a Gorenstein ambient space. The link here can share support. The predecessor is unique because the generic Gorenstein algebra has a unique length-one ideal, and both lower curves are pure.

For any degrees and a candidate quotient use the **actual** spaces
\[
 \ker\big(H^0(\mathbf P^3,J(d))\longrightarrow H^0(C,T(d))\big),\qquad d=a,b.
\]
A proper pair in these spaces cuts out the constructed extension by degree exhaustion and purity. For \(a,b\ge4\) the targets vanish, since their degrees are \(14-4b,14-4a\). Thus the full spaces through \(Y\) apply. Both must be nonzero and have no common fixed irreducible surface. This is equivalent to existence of a coprime pair over an infinite field, by avoiding finitely many proper subspaces twice.

In generic rank three **the latter source criterion alone suffices**. Any two equations through \(Y\) miss at least one minimal generator generically. A proper pair therefore has length at least \(m\) on \(C\), exhausting Bézout. When the generic rank is higher, no such pair exists because a once-linked ideal has at most three generators locally. These are [R-0151](https://github.com/markluxton1/STCI/blob/main/research/results/penultimate_coordinate_sections.md), not additional claims of novelty.

The point of imposing the local and bundle conditions first is to exclude whole families without calculating all the sources. At a genuine rank-three endpoint
\[
 M\simeq H\oplus T,\quad S\simeq E^\vee\otimes T,\quad
 \operatorname{Hom}(M,T)=kq .
\]
Indeed \(F,G\in I^2\), so the cofactor presentation in §2 reduced along \(C\) gives \(0\to H\to M\to T\to0\). It splits by \(H^1(H\otimes T^{-1})=0\), and \(\operatorname{Hom}(H,T)=0\). The splitting need not be canonical. The minimum quotient is canonical up to scale. This explains why a plane of local choices can leave just one global choice.

After these checks, put \(U=\ker q\). The determinant of the two actual source images in \(H^0(\det U(a+b))=k\) must be nonzero for some pair. Conversely with the local test passed, nonzero determinant gives generators along \(C\) by Nakayama. A common factor would meet \(C\), contradicting local height two. This is the [repository wedge test](https://github.com/markluxton1/STCI/blob/main/research/arguments/normal-geometry/penultimate_equation_bundle.md). An entire stratum with the indicated bundle splittings fails if the bilinear wedge vanishes identically there. A calculation on the generic member alone does not test a rank-jumping stratum.

The plane \(J=\mathfrak m^2\) globalizes to \(Y=V(I^2)\) by purity. Now \(M=\operatorname{Sym}^2E=\mathcal O(-14)^3,\ S=E\), so the lci steps have \(T=\mathcal O(-14)\) and are parametrized by the constant smooth-conic complement. With \(m=4\), \(ab=16\) would require \(a+b=7\), impossible. This is an adjunction exclusion even before the homogeneous test.

For context [Djaljapayan, arXiv:2612.26121](https://arxiv.org/abs/2612.26121) gives the characteristic-zero lower bound five for both degrees. The [December 21 follow-up](https://hexagonmath.org/2612.05475v1) reports the bound six by a computer-assisted proof. The arguments below do not require the quintic result. For a rank-three predecessor each equation has order at least two, and restriction to the smooth quadric already forces both degrees at least six. A form of degree less than six vanishing to order two must contain the quadric, since \(C\) has type \((1,3)\). The other form could not cut out only \(C\) on that quadric, by bidegree.

## 5. Why two distinct lines cannot persist everywhere

**Claim.** In the rank-three case of a homogeneous endpoint, at least one fiber of the bad conic must be a double line. Equivalently at some point the quadratic relations of the predecessor span at most a square. In particular an everywhere nodal transverse equation is excluded, even if the equation can be chosen separately at each point.

Write \(W_p\subset\operatorname{Sym}^2 E_p\) for the quadratic images of \(M_p\) on fibers. They equal the span of the two actual quadratic symbols, by §2. At \(m>4\) there are at most two. Assume every \(W_p\) contains a square-free quadratic.

**One generic quadratic.** Then the image is a subbundle of rank one and gives an everywhere square-free family of binary quadratics. In the balanced frame this is a map \(\mathbf P^1\to\mathbf P^2\) missing the discriminant conic, hence constant by projectivity. Each nonzero quadratic symbol is a coefficient section of degree \(4a-14\) or \(4b-14\) times that fixed form. These degrees are positive, so both symbols must occur and their coefficients have no common zero.

On the blowup of \(C\), the strict intersection is supported on the exceptional divisor. Its reduced support consists of the two disjoint constant root sections. This contradicts [R-0077, connectedness](https://github.com/markluxton1/STCI/blob/main/research/results/connected_normal_directions.md), applicable with both orders two and \(a,b\ge6\). Briefly, writing \(B\) for the blowup, \(L\) for the pullback of a hyperplane and \(D_e\) for the exceptional divisor, restriction to the strict quadric proves \(H^{>0}(B,\mathcal O(jL-nD_e))=0\) for \(n\ge0,\ j\ge3n-1\) by induction. Its restriction has bidegree \((j-n,j-3n)\) and the kernel has indices \((j-2,n-1)\). Apply this to \(K_B\) plus each strict transform and their sum. Serre duality and the Koszul resolution give \(H^0(\mathcal O_{\rm intersection})=k\).

**Two generic quadratics.** They have a common linear factor. Let \(R\subset E\) be its saturation, \(R=\mathcal O(-7-d)\), \(L=E/R=\mathcal O(-7+d)\), \(d\ge0\). The symbol map factors
\[
 H\xrightarrow{\psi}R\otimes E\hookrightarrow\operatorname{Sym}^2 E .
\]
Generically the cover is stretched, with a long chain of exponent \(m-2\) in the \(L\) direction. Thus multiplication gives a nonzero \(L^{m-2}\to T\). It is well defined since the next power vanishes by purity and a factor from \(R\) kills the top power generically. Therefore \(d\le6\). The determinant of \(\psi\) has degree
\[
 \deg D=4A-28-2d>0 .
\]
At any point of \(D\) the rank drops. If the remaining quadratic were square-free, it would have a second root distinct from the continued common direction. This is an isolated point in the common zero set on the exceptional divisor, since generically only the common direction occurs and the fiber is finite there. The proper intersection of strict transforms is a pure curve contained in that divisor, an impossibility. Both equations have generic order two by independence. This argument gives more than nonemptiness:

**The support of \(D\) is exactly the set of double-line fibers** in the generically stretched case. The multiplicities are examined next. No constancy of the transverse Hilbert function was assumed.


## 6. The divisor calculation for a generically stretched predecessor

Keep the second case of §5, allowing all specializations. Thus the generic \(Y\) has ideal \((x^2,xy,y^{m-2})\) in formal coordinates. Define the following directly on \(Y\).

1. Project \(S\) to \(I/I^2=E\), using \(J\subset I^2\) and \(S\subset I/J\). Its image is \(R(-D_Y)\) for an effective divisor \(D_Y\).
2. The top power of \(Y\) gives \(L^{m-3}\to S\). It lands in \(S_0=\ker(S\to E)\), a saturated line, and has divisor \(P_Y\) there. This follows generically from the monomial description and then by purity. At an lci step \(\beta_q\) identifies \(S_0\) with \(L^\vee T\), since the long top power pairs only with \(L\). Thus \(P_Y\) also measures \(L^{m-2}\to T\) on the completion.

Let \(V=\sum v_p[p]\) where \(v_p\) is the coefficient of the exceptional fiber over \(p\) in the strict intersection of the two order-two surfaces. We claim, as equalities of effective divisors,
\[
 \boxed{D_Y=D,\qquad P_Y=D_Y+V,\qquad
            (m-1)P_Y+D_Y\equiv0\pmod{2}.}
\]
Here parity is coefficientwise. The first two identities and parity hold locally with a pair of local lci generators. The global degrees for a homogeneous pair are
\[
\begin{aligned}
 \deg D_Y&=4A-28-2d,\\
 \deg P_Y&=(7-d)(m-2)+14-4A,\\
 \deg V&=7m+28-8A-(m-4)d.
\end{aligned}
\]
The last degree agrees with subtracting the graph contribution from the exceptional cycle of [R-0077](https://github.com/markluxton1/STCI/blob/main/research/results/connected_normal_directions.md). The proof below identifies each local coefficient separately.

### Proof over a parameter DVR

Complete at \(p\), put \(D_0=k[[t]]\), \(B=D_0[[x,y]]/(F,G)\). This is a free \(D_0\)-algebra of rank \(m\). Let \(x\) lift the common linear factor \(R\) and \(y\) lift a complement. For the vertical calculation we take the complement general in the precise sense explained below. Write
\[
 F=x^2 a(x)+y b(x,y),\qquad G=x^2 c(x)+y d'(x,y),
 \qquad w=a d'-c b,\qquad \tau=xw .
\]
Coefficients depend on \(t\). The quadratic terms are \(x(A_1x+B_1y), x(A_2x+B_2y)\) where \(A_1=a(0), A_2=c(0)\). Set \(\Delta=A_1B_2-A_2B_1\). Then
\[
 yw=0,\qquad w\equiv\Delta x\pmod{(x,y)^2},\qquad
 (x,y)\tau=0,\qquad w^2=\Delta\tau
\]
in \(B\). The class \(\tau\) generates the socle line over \(D_0\). Indeed it is the Koszul comparison determinant for \(F,G\) against \(x,y\), which generates the socle on every slice by complete-intersection duality. In particular \(w\) represents the functional on \(E\) dual to \(x\), with value \(\tau\). The other dual direction has zero linear projection generically and hence everywhere, since the long-chain socle of the predecessor has order at least two. Thus \(\operatorname{im}(S\to E)=D_0\Delta x\). This proves \(D_Y=D\).

Put \(n=m-2\), \(y^n=u\tau\) and \(y^{n+1}=0\), where \(u\ne0\) and \(\operatorname{ord}_t u=(P_Y)_p\). Denote \(\operatorname{ord}_t\Delta=e\), \(\operatorname{ord}_t u=f\). The lattice calculation will show \(v_p=f-e\).

Choose any \(D_0\)-linear functional \(\ell:B\to D_0\) with \(\ell(\tau)=1\). Its multiplication pairing is perfect by reduction modulo \(t\), since the special fiber is Artin Gorenstein. The quotient \(B/yB\) has free part \(D_0[x]/x^2\) and torsion of length
\[
 v=\ell_{D_0}\big(D_0[[x]]/(a,c)\big).
\]
Indeed the projection modulo \(x^2\) has kernel this last module by multiplication by \(x^2\). It has finite length since \(\Delta\ne0\) generically and the original special slice is finite. Under the perfect pairing, \(\operatorname{Ann}_B(y)\) is the dual of the free part of \(B/yB\). The two elements \(\tau,w\) pair with \(1,x\) by a matrix with determinant one. They form an integral basis of this annihilator.

For exact identification with the vertical multiplicity, start with parameters \(x,y_0\) and take \(y=y_0-zx\) after extending the residue field to \(k(z)\) for an indeterminate \(z\). This does not change \(e,f\). In the \(x\)-chart of the blowup the generic point of the exceptional fiber has completed local ring \(k(z)[[t,x]]\), with \(y_0=zx\). Its two strict equations are exactly \(a,c\). Hence \(v=v_p\), including when one equation becomes a unit.

Write \(N=\ker(B\to D_0[x]/x^2)\), using the same projection, and let \(l\) be the index length of the lattice generated in \(B\) by
\[
 1,x,y,y^2,\ldots,y^n .
\]
These are generically a basis since the ordinary powers from degree two on have rank one in the associated graded and \(y^n\ne0\). The list \(y,\ldots,y^n\) has index length \(l\) in \(N\). In \(B/\operatorname{Ann}(y)\) the list \(1,y,\ldots,y^{n-1}\) has index length \(l+e-f\). Indeed append the integral basis \(w,\tau\) of the annihilator and compare determinants, replacing \(x\) by \(w\) with linear coefficient \(\Delta\), and \(y^n\) by \(u^{-1}y^n\). All remaining terms of \(w-\Delta x\) belong to the generic span of \(y^2,\ldots,y^n\).

Multiplication by \(y\) identifies this latter list with the former, taking \(B/\operatorname{Ann}(y)\) isomorphically onto \(yB\subset N\). Comparing indices gives
\[
 v_p=\ell_{D_0}(N/yB)=l-(l+e-f)=f-e .
\]

Finally use the \(m\) elements \(1,y,\ldots,y^n,w\). The Gram matrix of the first \(n+1\) has antidiagonal \(u\) and zeros beyond it. The last element pairs to zero with positive powers of \(y\) and with itself to \(\Delta\). Its pairing with \(1\) does not affect the determinant, as one sees by expansion along the \(y^n\) row and column. The determinant is therefore \(\pm u^{m-1}\Delta\). A perfect integral Gram determinant changes by a square on passing to a full sublattice. In fact
\[
 (m-1)f+e=2(l+e),\qquad 2l=(m-1)f-e .
\]
This proves the claimed parity. It uses no regularity of the intermediate power quotients.

### Consequences for families

| Generic stratum or degrees | Necessary condition, and hence a family exclusion whenever it fails |
|---|---|
| Stretched, any \(m\) | \(P_Y\ge D_Y\), and \(\deg D_Y=4A-28-2d>0\). A constant stretched Hilbert function is impossible. |
| Stretched, odd \(m\) | \(D_Y\) is twice a divisor. A single odd drop, including a transverse simple drop, excludes the entire candidate. |
| Stretched, even \(m\) | \(P_Y-D_Y\) is twice a divisor. In particular a simple vertical component is impossible. |
| Stretched with no common zero of both quadratic symbols | \(V=0\), so \((m-4)(7-d)=8(A-7)\). This does not rule out square-only fibers. |

For the last row a vertical fiber occurs exactly where both quadratic symbols vanish as forms, by the equations on the exceptional divisor. For instance \((6,6)\) has \(m=9\) and the last equation forces \(7-d=8\), impossible. In fact \(\deg V=63+28-96-5d<0\), so the entire generically stretched \((6,6)\) family was already excluded by the exceptional cycle budget. A less automatic illustration is \((6,10)\), \(m=15\). Here \(\deg V=5-11d\), so \(d=0\), \(\deg D_Y=36\), \(\deg P_Y=41\). The rank drops must occur at at most eighteen distinct points, each with even multiplicity, and the vertical cycle has total weight five. This is a filter on that family, not a claim it survives all other repository tests.

**Local check on the distinction.** Over \(k[[t]]\) take \(F=x^2,\ G=txy+y^s\), \(s\ge3\). This has length \(2s\) on every slice, since the ring modulo \(x^2\) is free of rank two over \(k[[t,y]]\) and the multiplication determinant of \(G\) is \(y^{2s}\). Equivalently use the free basis \(y^i,xy^i\) for \(0\le i<s\) by monic division in \(y\). The quadratic pencil drops simply at \(t=0\), \(y^{2s-2}=-txy^{s-1}\), and \(x y^{s-1}\) is a primitive socle generator. Thus \(e=f=1,\ v=0\), with even length. A requirement that every drop be even in both parities would be false.


## 7. A parity test beyond the stretched case

There is a related exclusion for the other two-line families. Suppose the generic transverse predecessor over an algebraic closure is
\[
                  (XY,X^r,Y^s),\qquad r,s\ge2\ \text{both even},\quad r+s=m>4.
\]
For an actual homogeneous endpoint divide **both** equations on the blowup by the square of the exceptional equation. If one equation has larger order this retains its extra exceptional factor. Then **each vertical cycle coefficient of the resulting intersection is even**. Thus a single odd vertical component also rules out these families, without a stretched hypothesis.

Here is a proof including the case of conjugate axes. At a point use the parameter DVR and the general projection \(y=y_0-zx\) from §6, choosing \(x\) so the pair is a coordinate system. The generic order is two, so the free part of \(B/yB\) has rank two. Writing the restrictions of both equations to \(y=0\) as multiples of \(x^2\) as in §6 proves its torsion length equals the vertical coefficient \(v_p\), using the common division just specified. The form
\[
             (b,c)\longmapsto\ell(ybc)
\]
on \(B/\operatorname{Ann}(y)\) is integral and generically perfect. Its determinant has valuation \(v_p\). Indeed the dual lattice of this quotient under the unimodular original pairing is the saturation of \(yB\) in \(B\), and the image is \(yB\).

Work over the fraction field, extending by a quadratic splitting field if necessary. We can choose a member with square-free quadratic part over the fraction field. In formal parameters on the split node it is \(XY\). The other member gives two chains terminating in proportional nonzero \(X^r,Y^s\). If the branches are conjugate, choose conjugate parameters by factoring the nodal equation into two smooth branch equations exchanged up to units and choosing the second to be the conjugate of the first. In this case \(r=s\).

On the generic quotient by \(\operatorname{Ann}(y)\) use the list
\[
 1,\quad X,\ldots,X^{r-2},\quad Y,\ldots,Y^{s-2},\quad
      X^{r-1}/\ell(yX^{r-1}).
\]
The last vector is well defined since the projection is general. It pairs to one with \(1\) and to zero with all positive powers. Its class is unchanged if one uses the corresponding \(Y\) vector, because multiplying either normalized vector by \(y\) gives the same normalized socle element. Cross-products between the two middle blocks vanish. Each block is anti-triangular with antidiagonal \(\ell(yX^{r-1})\) or \(\ell(yY^{s-1})\). This proves independence, and the list has the required \(m-2\) terms. The determinant up to sign is
\[
        \ell(yX^{r-1})^{r-2}\ell(yY^{s-1})^{s-2}.
\]
It is a square over the split field. In the conjugate case the displayed square root obtained by halving the exponents is invariant, and the basis wedge is invariant because the swapped blocks have even length. Thus the determinant in a ground-field basis is a square up to a constant sign already over the ground field. Its valuation is even. No unramified splitting assumption enters this proof.

A complementary observation for unequal exponents is that the two generic branches are separately defined, since their exponents distinguish them. When there is a unique generic quadratic relation and it is square-free, the two roots therefore give two sections of the balanced direction bundle. If they have degrees \(d_1,d_2\), the collision divisor of the saturated quadratic is twice their intersection divisor when measured by its discriminant, of degree \(2(d_1+d_2)\). Common coefficient zeros are separate. In particular a reduced branch divisor of positive degree for the saturated quadratic requires equal exponents.

## 8. Scope and remaining cases

The conic only records the first derivatives of the syzygies. Once its two lines coincide, it cannot by itself distinguish a square relation from the absence of quadratics, nor does it encode the remaining higher multiplication. The full local quotient test still works in both cases. The homogeneous source test remains decisive after these filters.

In particular the arguments leave open families with generically double-line conic, families with two generic lines and allowed degenerations, and the global existence question in arbitrary degrees. No computation of a generic member suffices to discard a special member of one of these families. The rank-drop and parity conditions apply to all embeddings satisfying their hypotheses.

Further repository overlap includes the [fixed-quadric family and explicit source examples](https://github.com/markluxton1/STCI/blob/main/research/arguments/normal-geometry/penultimate_source_examples.md), [balanced conormal calculation R-0020](https://github.com/markluxton1/STCI/blob/main/research/results/quartic_conormal_characteristic_jump.md), [vertical multiplicity bounds R-0159](https://github.com/markluxton1/STCI/blob/main/research/results/vertical_layer_multiplicity_bound.md), and [paired-secant comparison R-0184](https://github.com/markluxton1/STCI/blob/main/research/results/paired_secant_resultant_comparison.md). The last two study the same exceptional multiplicities by different tests. The stretched normal form also belongs to classical structure theory, for example [Elias–Valla, §3](https://arxiv.org/abs/0709.3182). I did not locate the specific combination of the relative conic, the rank-drop divisor on the predecessor, and the pointwise lattice identities in these sources.

