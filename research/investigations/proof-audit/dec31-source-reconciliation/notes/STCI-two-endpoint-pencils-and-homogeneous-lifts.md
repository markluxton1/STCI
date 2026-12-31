# Two endpoint pencils and a homogeneous lift over \(k(C)\)

Research note · 29 December 2026 · characteristic zero, algebraically closed ground field

Let \(X=V(F_a)\subset\mathbf P^3_{z,x,y,w}\) be integral, with
\[
 C=[s^4:s^3t:st^3:t^4]\subset X,\qquad H=\mathcal O_X(1),\qquad ab=4m.
\]
Write \(A=V(y,w), B=V(z,x)\) and take \(u=x/z,\ v=w/y\). These coordinates agree on \(C\), where they give \(t/s\). They generally generate **different subfields** of \(k(X)\). The opposite convention \(y/w\) replaces \(v\) by \(1/v\).

The \(u\)-planes have axis \(B\), the \(v\)-planes have axis \(A\). The full moving plane cut of \(C\) is \(P+3p_\infty\) and \(P+3p_0\), respectively. Throughout, a plane equation on the actual generic cut means a section of its polarized structure sheaf, with the nonreduced structure retained.

## 1. What the existing results settle

* [Laface–Ugaglia, Proposition 2.1(iii–iv)](https://iris.unipa.it/retrieve/2f62da9e-79b3-4556-919f-fa1ef64fa25a/1708.02797.pdf) gives the vertical kernel for a proper surjection of normal varieties in their setting. On a smooth projective surface fibred over a curve the proof is immediate by closing the horizontal divisors and using the same function field. It needs no genus hypothesis.
* [Hartshorne–Polini, Proposition 7.1](https://arxiv.org/pdf/1301.3222) gives the almost-Cartier relation for a curve meeting the singular locus of a surface in \(\mathbf P^3\) only finitely. The [fixed-carrier result R-0003](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/results/fixed_carrier_conductor_criterion.md) treats all inverse branches and the full conductor, including singularities along the curve.
* The [plane-bundle note, §§1–3](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/arguments/torus/plane_pencil_equation_bundles.md) recovers the global equations from the complete family with trivial minimal generator bundles. The December 29 note on one rational point over \(k(C)\) uses a specially chosen **quadric** pencil with integral members. Its one-point argument has no reducible-fiber correction. The endpoint pencils do.
* [Djaljapayan, Theorem 1.1](https://hexagonmath.org/pdf/2612.05475v1) gives the computer-assisted lower bound of six on both degrees for a smooth rational quartic in characteristic zero. The calculations here do not improve that bound or settle existence.

The gap is the passage from two independently principal generic restrictions to a **single rational section**, then from that section to a polynomial. These operations have different obstructions. The arguments below specialize standard localization and Koszul algebra. No literature priority is claimed.

## 2. One pencil gives more than torsion for integral members

Assume \(X\) normal and \(B\not\subset X\). On a resolution of the pencil take a divisor pushing forward to \(bH-mC\) and principal on the projective generic fiber. Equivalently for the following calculation one may start with a rational section \(g\) of \(\mathcal O_X(b)\) with divisor \(mC\) on the generic cut **off the axis**. The first hypothesis gives the second by restriction and choice of function. These statements do not identify the strict transform of \(C\) with the complete plane cut. The moving point alone has degree one, whereas \(bH\) has degree \(ab\) on the projective generic cut.

Push down after removing the principal part. Every exceptional divisor over a point disappears. Every remaining vertical prime is a component of a plane section. Thus
\[
 \operatorname{div}_X(g)=mC+\sum_{\lambda,i} c_{\lambda i}D_{\lambda i},
 \qquad \sum c_{\lambda i}\deg D_{\lambda i}=0.
\]
If **every** plane has irreducible support, write \(\operatorname{div}_X(\ell_\lambda)=e_\lambda D_\lambda\). Then \(\sum c_\lambda/e_\lambda=0\). Choose \(N>0\) clearing these fractions. The expression
\[
 g^N\prod_\lambda\ell_\lambda^{-Nc_\lambda/e_\lambda}
\]
is regular by normality and has degree \(Nb\) and divisor \(NmC\). For integral members use \(N=1\). This proves the proposed argument in the Weil class group and constructs its correcting function. A general irreducible member alone gives no such conclusion. With a contained axis even the moving part of a plane represents \(H\) minus a fixed divisor.

## 3. Comparing the equations on a joining line

Take sections \(g_u,g_v\) of degree \(b\) on the actual generic cuts off their respective axes, regular and invertible away from \(P\), with colength \(m\) there. For full plane equations also prescribe colength \(3m\) at the fixed endpoint. The off-axis rings at \(P\) are the same local ring \(\mathcal O_{X,\eta_C}\). The sections give rational sections on \(X\).

For \(X\ne V(zw-xy)\), the map to \(\mathbf P^1\times\mathbf P^1\) is dominant. Otherwise its image is the diagonal because of \(C\). On a generic joining line substitute
\[
 [z:x:y:w]=[\lambda:u\lambda:\mu:v\mu].
\]
Delete the fixed powers of \(\lambda,\mu\) from the substituted \(F\). The remaining binary equation describes the generic finite fiber off the axes. Over \(k(u,v)\) it is integral by localization and separable in characteristic zero. Compute \(h=g_u/g_v\) there, using the same local frame. A common rational section up to the allowed base scalars requires \(h\in k(u,v)^\times\). This is just a remainder calculation in one variable, or equality of the ratios at every geometric point of that finite fiber.

**If neither axis is contained, this scalar condition already gives the two rescalings.** In fact a mixed prime curve on the base dominates both factors. At its generic point both extreme coefficients of the binary equation are nonzero, since they come from \(F|_A,F|_B\). Some prime upstairs therefore dominates the curve and is horizontal for both pencils. Along such primes the ratio has zero divisor coefficient, including along \(C\) by equality of the two lengths. A base function of nonzero order would give a nonzero coefficient there, by the local length formula for a parameter. Hence \(h\) has no mixed zero or pole. Factoring its numerator and denominator yields \(h=\alpha(u)/\beta(v)\), and
\[
                         g=g_u/\alpha(u)=g_v/\beta(v).
\]
With contained axes use the factorization test itself. Some mixed base curves can lose their entire off-axis fiber. The quadric is exceptional because the base parameters coincide, so compare directly over \(k(u)\). In all these statements a failure for particular sections concerns those choices. When the prescribed divisors on both projective integral generic curves determine their sections up to scalars, this qualification disappears.

## 4. The polynomial construction, including thick common lines

This part works on the actual integral hypersurface with arbitrary reducible members, fixed axes and singularities. Start with the matched \(g\). On \(z\ne0\) the first generic cut is affine with coordinates \(y/z,w/z\) over \(k(u)\). Express \(g/z^b\) by a polynomial there, clear its coefficient denominators and homogenize, adding powers of \(z\) as needed. Do the same using \(y\) on the other side. This gives
\[
 g=\frac{M}{D(z,x)}=\frac{N}{E(y,w)}\quad\bmod F,
 \qquad \deg M=b+d,\quad\deg N=b+e,\quad (d,e)=(\deg D,\deg E).
\]
Constant denominator on either side finishes the lift. Otherwise \(D,E\) are coprime. In the ambient polynomial ring compute
\[
 R=\frac{EM-DN}{F},\qquad
 \bar R\in(k[z,x,y,w]/(D,E))_{b+d+e-a}.
\]
The numerator is divisible by \(F\) and \(F\bar R=0\).

**If \(\bar R=0\)** write \(R=EU-DV\) by polynomial division. Then
\[
 \boxed{\quad G=\frac{M-FU}{D}=\frac{N-FV}{E}.\quad}
\]
Both divisions are exact since \(E(M-FU)=D(N-FV)\). This gives a homogeneous form of degree \(b\), unique modulo \(F\) for the fixed section. Conversely a lift gives this decomposition by subtracting \(DG,EG\) from \(M,N\). This is the two-element [Koszul calculation](https://stacks.math.columbia.edu/tag/062D).

**Why this can force a lift without solving another global system.** The complete intersection \((D,E)\) has no embedded primes. Its components are precisely the joining lines between roots of the two binary forms. If none of these lines lies in \(X\), multiplication by \(F\) is injective there, so the remainder vanishes automatically. It also vanishes if \(b+d+e<a\). At a pair of roots of orders \(r,s\) the local test is reduction modulo \((\ell^r,k^s)\), with \(\ell,k\) the corresponding plane equations. Indeed \((D,E)\) is the intersection of these ideals by the two independent binary factorizations. Only pairs whose line lies in \(X\) need be checked. Testing just the reduced line can lose the answer.

The lifted section has colength \(m\) at \(\eta_C\). Since \(4m=ab\), Bézout leaves no other curve and purity leaves no isolated zero. This construction uses no smoothness of \(X\). It works unchanged in degree \(Nb\) after taking a common power. If \(g\) is originally obtained only on a normalization, polynomial representatives on the actual affine cuts require the descent discussed in §7.


## 5. Why cycles matter after matching

Suppose neither axis is contained and both **full** plane sections are given, with the two lengths above and no other zeros. The matched rational section has Cartier divisor cycle
\[
 [\operatorname{div}(g)]=m[C]+\sum_{i,j}c_{ij}[L_{ij}],
 \qquad L_{ij}=\overline{A_iB_j}\subset X,
\]
where \(A_i\in A\cap X,\ B_j\in B\cap X\). Indeed any other curve is seen off the axis by at least one pencil. An irreducible curve constant for both maps is the intersection line of the two planes.

Cut this cycle by a generic \(u\)-plane at \(B_j\). Each line incident there contributes its signed coefficient, since a plane cuts a line simply. The \(C\)-term contributes \(3m\) at \(p_\infty\), exactly what the given section contributes there. At every other \(B_j\) both prescribed contributions are zero. The other pencil gives the row equations. Thus
\[
                     \sum_i c_{ij}=0,\qquad \sum_j c_{ij}=0.
\]
This local calculation also works at singular points. Write the rational section as a numerator divided by a denominator, cut both properly by the generic plane and subtract the two local intersection lengths. Associativity of multiplicities gives the same sums on their cycles. Multiplication by a nonzero element of the base field on the generic plane changes none of these lengths.

**On a normal carrier a forest of common lines forces a lift in the original degree.** At a leaf the unique coefficient is zero. Remove that edge and continue. Normality now gives regularity, so the divisions in §4 succeed. More generally only edges in graph cycles can carry nonzero coefficients. The incidence graph bounds the ambiguity of a matched section, without asserting that all balanced assignments occur.

There is a useful simplification specific to this quartic. Any line on \(X\) disjoint from \(C\) already precludes a mate by positive degree on the line. For a joining line to meet \(C\) it must pass through \(p_0\), pass through \(p_\infty\), or have \(u_i=v_j\). Away from the two endpoint vertices the allowed edges therefore form a matching. Every cycle must use both endpoint vertices. If either endpoint is smooth on \(X\), two distinct joining lines through it would span a plane containing the opposite axis. The tangent plane must also contain the tangent to \(C\), which is its own axis. The axes are skew. Hence the smooth endpoint has valency at most one.

Consequently for a normal carrier with neither axis contained and at least one smooth endpoint, after discarding the immediate disjoint-line impossibility, **agreement on the generic joining line suffices** for the full prescribed plane equations to lift. No irreducibility assumption on special planes is needed. If both endpoints are smooth the generic planes are smooth at the fixed marks (the unique tangent plane there is special), and at the moving mark by transversality. In that setting the zero prescriptions determine the two sections up to base scalars. The projective generic cuts are integral by localization, with the rational smooth moving point giving constant field \(K\).

## 6. Two failures of the unqualified inference

### Actual quartic relation with contained axes

Put \(Q=zw-xy\) and
\[
 F=x^2w-zy^2+Q(x+y).
\]
This cubic contains \(C,A,B\). Write \(F=wU-yV\) with \(U=x^2+z(x+y)\) and \(V=zy+x^2+xy\). The smooth conic \(U=0\) has no common component with \(yV=0\), so \(F\) is integral. Away from the projection vertex, a singular point must project to \(U=yV=0\), and at each of these finitely many points the nonzero gradient of \(U\) allows at most one \(w\). Thus the cubic is normal.

In the plane \(x=uz\) the equation is \(z\) times
\[
 T_u= u(u+1)zw-u^2zy+wy-(u+1)y^2.
\]
The conic is smooth generically (the Hessian determinant is \(2u^2(u+1)(u^2+u+1)\)). It meets \(B\) simply at \(E=p_\infty\) and \(J=[0:0:1:u+1]\). Let \(l\) join the moving mark \(P\) to \(E\), and let \(\tau\) be the tangent to the conic at \(E\). For \((a,b,m)=(3,4,3)\) take
\[
           l^3\tau\ \text{on }T_u,\qquad c\,y^4\ \text{on }B,
\]
choosing \(c\ne0\) to agree at \(J\). They agree also at \(E\), hence glue on the actual union. Explicitly, on the axis subtract \(l^3\tau|_B\) from \(cy^4\), divide by \(T_u|_B\), extend that binary quadratic to the plane, and add its product with \(T_u\) to \(l^3\tau\). The resulting plane quartic cuts \(3P+5E\) on the conic and \(4E\) on the axis. The lengths on the union are \(3,9\). The involution \([z:x:y:w]\mapsto[w:-y:-x:z]\) exchanges the pencils, preserves \(C\), and negates \(F\). Powers give the same phenomenon for every multiple.

Yet for \(\rho^2+\rho+1=0\) the line
\[
 [\lambda:\rho\lambda:\mu:(\rho+1)\mu]
\]
lies in \(X\) and misses \(C\). Every positive degree form has a zero on it. There is no mate in any degree. Thus even actual full generic plane equations on both sides do not suffice in general. This is a counterexample to unqualified lifting with fixed axes, not a claim that a conic alone has the full plane degree.

### No contained axis and no common line, in every degree \(a\ge6\)

Here is a distinct issue about the **class groups**. The example concerns a degree-zero class, not a claim about the particular class \(bH-mC\).

Choose general points \(P_A\in A,P_B\in B\) whose join \(J\) misses \(C\), and two general planes \(T_1,T_2\) through \(J\). Each meets \(C\) at four distinct points. On each plane prescribe a union of \(a\) distinct lines. Use one line \(L_i\) joining \(P_A\) to one of the four points, three lines joining \(P_B\) to the others, and \(a-4\) more general lines through \(P_B\). Denote the last \(a-1\) lines together by \(W_i\). The two products restrict on \(J\) to forms with zeros \(P_A+(a-1)P_B\), so scale them to agree.

These cuts occur on a normal degree-\(a\) hypersurface containing \(C\). First extend the two products to one form agreeing on the two planes. Its restriction to \(C\) is divisible by \(T_1T_2|_C\). Subtract \(T_1T_2\) times a lift of the quotient. The lift exists since degree-\(n\) products of \(s^4,s^3t,st^3,t^4\) span all binary forms of degree \(4n\) for \(n\ge2\) (check \(n=2\) and multiply). The freedom left is \(T_1T_2 I_C(a-2)\).

For detail on generality, the ideal sheaf of \(C\) is generated in degrees at most three, from \(Q\) and the three multiples on the quadric of its bidegree-\((3,1)\) equation by the opposite binary quadratics. Bertini gives smoothness off the prescribed lines and \(C\), and this freedom spans the conormal at a general point of \(C\). Away from line crossings the prescribed plane cut is smooth along each line. At \(P_A\) both plane cuts are smooth. At every other crossing on \(L_i\), the point misses \(C\) and the other plane, so varying the normal derivative gives smoothness there too. Thus the singular locus is finite and the surface is smooth along both \(L_i\). A reducible or multiple hypersurface in \(\mathbf P^3\) would have a positive-dimensional singular locus. This proves integrality and normality.

There is no joining line on a general such surface. Inside either plane the only possible join is \(J\), which is not a component. On any other joining line some form of degree at most three in \(I_C\) is nonzero. Multiplying by forms of the remaining degree shows that containing the line imposes at least \(a-4\) independent conditions on the remaining freedom. For \(a=6\) this estimate alone is insufficient for a two-dimensional family. Off \(Q\) use the quadric itself to get \(a-3\) conditions, while the joins on \(Q\) form only a one-dimensional family. Both bounds now suffice. Neither axis is contained, since the cuts at \(P_A,P_B\) can also be varied away from the planes, or by the same nonzero restriction argument on each axis.

On \(X\) one has
\[
                 L_1-L_2\sim W_2-W_1.
\]
The left side is vertical for \(v\) and the right side for \(u\). On any simultaneous resolution the divisor of \(T_1/T_2\) is supported on the two sets of strict transforms and exceptional curves over their union. Every such exceptional curve is vertical for at least one pencil, since the axes are disjoint. Partitioning the divisor accordingly gives a common kernel class upstairs pushing down to \(L_1-L_2\) up to sign. That class is nontorsion even downstairs. The lines are Cartier in the smooth locus, \(L_i^2=2-a\) by adjunction and \(L_1L_2=1\), so the square of their difference is \(2-2a\).

This exhibits the error in intersecting lists of primes before passing to classes. The function \(T_1/T_2\) exchanges the two representatives, even though there is no common vertical line downstairs.


## 7. Normalization and what remains on the conductor

Let \(\nu:S\to X\) be the normalization. A candidate upstairs must account for all branches \(\Gamma_i\) dominating \(C\), with positive orders \(n_i\) and
\[
                 m=\sum_i n_i[k(\Gamma_i):k(C)].
\]
An isolated point of the full inverse support outside these curves excludes a mate. Resolving a pencil upstairs introduces exceptional divisors mapping to points, which disappear on pushdown to \(S\). But distinct primes of \(S\) above a common line survive. Signed orders can cancel after pushforward to \(X\). Thus the row and column calculation for cycles downstairs cannot establish regularity upstairs in the nonnormal case.

Two starting points should be separated.

1. **Actual plane equations.** A matched section is already in the correct local ring at every prime seen off the axis by either generic cut. This includes \(\eta_C\), even if singular. A contained axis is seen by the opposite pencil. Away from \(C\), the only missing local rings are those of common joining lines. The polynomial remainder in §4 tests those rings simultaneously with their scheme structure. Indeed if the section is regular there too, \(S_2\) on the hypersurface extends it everywhere, and the hypersurface sequence lifts it. Conversely the explicit division proves membership. Thus a nonzero remainder can record a pole upstairs or failure of descent of a regular section. It is not solely a conductor invariant.
2. **Only normalized equations.** After agreement, first remove all off-target divisorial orders upstairs. At an off-\(C\) generic conductor point write \(R_0=\mathcal O_{X,\eta}\subset R_1=(\nu_*\mathcal O_S)_\eta\) and \(I=(R_0:R_1)\). In a local frame the unit \(f\in R_1^\times\) must lie modulo \(I\) in \((R_0/I)^\times\). This is necessary and sufficient there because \(I\) is an ideal of both rings. It applies to **every** conductor curve whose actual ring was discarded, including horizontal ones. For some power, its class in \(R_1^\times/R_0^\times\) must be torsion. Characteristic zero powers cannot kill a nonzero additive defect on nilpotents after the residual phase is cleared. At \(\eta_C\) exact-degree descent requires membership, while strict positivity on all branches forces a sufficiently high power into the conductor. A common power then extends by depth two, as in R-0003.

For a concrete local warning, \(1+t\) is a unit of \(K[[t]]\), with matching constant residue in \(K[[t^2,t^3]]\), but its \(N\)-th power has coefficient \(N\) in degree one. The full conductor \(t^2K[[t]]\) sees this for every \(N>0\). Two reduced branch comparisons will never recover it.

If a descended rational section is given as \(M/D\) without two polynomial presentations, its degree-\(b\) ambient representative is obtained by solving \(M=DG+FU\) in the indicated homogeneous degrees. Surjectivity follows from \(H^1(\mathbf P^3,\mathcal O(b-a))=0\). The advantage of §4 is that it produces \(G\) by division and explains which loci can defeat the division.

## Scope

The uniform gain is a constructive passage from matching on a finite joining-line section to an ambient polynomial, with automatic cancellation in the forest situation and an explicit computation on thick common lines otherwise. The independent class kernels can intersect in large degrees even without any common lines. The example in those degrees does **not** prove that the quartic's specific class enters that intersection. Whether its two principal restrictions alone force agreement for carriers containing neither axis in the remaining STCI range is unresolved here. No characteristic-zero mate for this quartic is exhibited.
