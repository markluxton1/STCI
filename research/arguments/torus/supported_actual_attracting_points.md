# Actual supported attracting points and equation survival

Use the [paired endpoint weight calculation](supported_endpoint_weights.md)
for notation and equations (1)–(4). Work over an algebraically closed
field of characteristic zero with the fixed quartic, coordinates
\([z:x:y:w]\), intrinsic torus and bounded supported incidence
\(H_N\). Write \(r=x/z\), \(u=U-1,v=V-1\), \(q=U/V\),
\(s=q/r\), and \(F_j^\pm\) for its two filtered images in the same
embedded algebra. These are classifications of geometric attracting
points, not smoothness or reducedness assertions about their moduli.
On the specified cubic-square side the sextic family's actual points
have 46 free polynomial coefficients, compared with tangent dimensions
58 or 65; at the exceptional point a necessary CI first-jet test
passes infinitesimally but not on any actual orbit on that side.
The opposite side of that oriented sextic point is not classified.
The quintic–octic control has 37 polynomial coefficients per side.
The numbering continues from the companion proof.

## 4. From first motion to equations in arbitrary degrees

### A degree bound on which fixed relations must survive

Let a moving pure singleton \(Z\) have full limit \(X\) as \(\lambda\to0\), with the above action and first order of motion \(h\). For the lifting argument we test actual equations of the full limit, using purity of the moving source to globalize. The later first-relation and first-jet tests are stated for pure fixed \(X\). Denote by \(I_X(d)_n\) the forms of degree \(d\) and forward monomial weight \(n\) in its saturated ideal.

On \(z=1\), a relation of weight \(n\) in the initial ideal lifts to a relation on \(Z\) with that leading part and lower weights at most \(n-h\). To see the gap, scale a lift by \(\lambda^n\) after substituting the inverse action. Modulo \(\lambda^h\) the family is constant, so each of the intermediate coefficients is an initial relation. Subtract scaled lifts of these in descending weight. This is a finite triangular reduction.

If \(n\le d+h\), all the correction terms have ordinary degree at most \(d\), since affine weights are \(1,3,4\). Homogenization by \(z\) gives a global equation by purity of \(Z\). Independent leading parts stay independent. Consequently a moving CI must satisfy
\[
 \boxed{\sum_{n\le d+h}\dim I_X(d)_n
 \ \le\ S(d-a)+S(d-b)-S(d-a-b),}
 \quad S(j)=\begin{cases}\binom{j+3}{3}&j\ge0,\\0&j<0.\end{cases} \tag{5}
\]
The reverse bound uses opposite weight \(4d-n\) at the other full limit of the same orbit. If the two chosen cutoffs sum to less than \(4d\), one can **add** the two left sides with those cutoffs. The lifted forms have disjoint weight supports. Both cutoffs must be within the respective lifting bounds. This counts equations on one moving ideal.

Let \(c_+\) be the first cost of any nonzero polynomial relation in the normalized variables, before truncation. Let \(e_0\) require in addition a nonzero constant in uncentered \(U,V\). Then
\[
 c_+\ge a,\qquad c_+=a\ \Longrightarrow\ e_0=a
 \text{ and the cost-}a\text{ relation space has dimension one}. \tag{6}
\]
Indeed a relation at cost below \(a\) homogenizes and lifts below \(a\). At cost \(a\), vanishing of the pure \(r^a\) coefficient makes the affine degree at most \(a-1\), so (5) excludes it as well. Formula (5) tests survival under motion, rather than the fixed-ideal CI criterion. The two least weights of a single fixed ideal must be distinguished from the two different full limits of one orbit.

### The extremal case forces a specific character and a specific functional

Suppose \(e_0=a\). Normalize the relation \(f(U,V)\) by \(f(0,0)=1\). The lifted equation \(F\) is a minimal degree generator, with highest weight \(a\). Along \(L=\{z=w=0\}\) one has
\[
 F|_L=x^a,\qquad F_w|_L=0,\qquad F_z|_L=\gamma x^{a-1}.
\]
These are the only possibilities by monomial weight. Complete \(F\) to an actual pair \(F,G\). For a proper translated-cycle CI in characteristic zero, the repository's [first-jet residue formula, equation (13)](spectral_jacobian_first_jet_bridge.md#4-the-first-moment-is-a-perfect-residue-pairing-of-first-jets) pairs the two normal rows along \(L\) to give \(2M_1\). Here \(M_1=m\ne0\), so \(\gamma\ne0\). Thus **\(h=1\)**.

More precisely let \(\epsilon:F_{a-1}^+\to k\) take the uncentered constant coefficient of a representative of cost at most \(a-1\). This is well-defined exactly because no relation there has nonzero constant. The coefficient of the first correction gives, up to the convention for the sign of the tangent map,
\[
 \boxed{\epsilon(\phi([f]))\ne0\quad\text{for the actual }\phi\in T_{-1}.} \tag{7}
\]
Here \([f]\) means the class in \(J\subset R\). The calculation uses the full polynomial for the pure coefficient and its truncated class for the tangent. In particular, rank zero on the entire tangent space rules out the attracting CI family. Positive rank still requires lifting. Without \(e_0=a\), the weaker [one-sign-eigenform theorem](sign_symmetry_and_actual_sources.md#1-one-sign-eigen-equation-is-sufficient) requires some odd attracting exponent at each pure limit. Otherwise the involution fixes the completed attracting fiber, since it fixes its cotangent generators in characteristic zero. Equivariance then fixes the moving ideal, contradicting the existence of a sign eigenvector in its least-degree equation space.

### How the chart computation detects actual points

If the full fixed limit is pure, then the moving geometric point is pure: a pure one-dimensional scheme is Cohen--Macaulay; the CM-fiber locus is open in this flat projective orbit family ([Stacks, Tag 045U](https://stacks.math.columbia.edu/tag/045U), followed by properness) and all nonzero fibers are translates. Conversely the free chart lattices constructed below are pure. Thus the actual-point classifications on these sides cover every geometric point of the indicated attracting fiber in the supported incidence.

A filtered monomial basis of \(B\), scaled by \(r\) to its costs, is a free \(k[r]\)-basis of the fixed affine chart. For a moving chart with this highest-weight initial algebra the same scaled monomials are again a free basis. Spanning follows by decreasing weight, independence by highest weight. In normalized variables a product of cost \(d\) reduces on a basis element of cost \(w\) with coefficient polynomial in \(\xi=1/r\) of degree at most \(d-w\), zero for \(d<w\). Its constant term is the fixed reduction. This follows by dividing the affine reduction by \(r^d\). Under the orbit action replace \(\xi\) by \(\lambda/r\).

For the opposite chart substitute \(\xi=\lambda s V/U\) into the moving relations. Near \(s=0\) use an opposite filtered basis \(b_i\) of costs \(w_i\). When the normalized family is free there, a monomial of cost \(d\) reducing to \(\sum c_i(\lambda s)b_i\) belongs after scaling to the desired lattice if
\[
 \operatorname{ord}_t c_i(t)\ge w_i-d\qquad(w_i>d). \tag{8}
\]
This is simply divisibility of the coefficients in the basis \(s^{w_i}b_i\). In the families below the scaled basis is necessary as well. The projective chart is finite over the longitudinal coordinate and orbit parameter by the power bound. At the special point it is free over the longitudinal coordinate. Flatness in the orbit parameter and lifting a special basis give a free basis near \((\lambda,s)=(0,0)\) by Nakayama, applied also to the kernel. Conversely, exhibiting these free generated lattices on both charts constructs the flat orbit. The linear part of the substitution in (8) is precisely the transported factor in (2).

## 5. The cubic relation and the sextic family

### A persistence argument independent of degree

Suppose the first filtered basis consists of \(1,v,\ldots,v^{p-1}\) and \(u,uv,\ldots,uv^{k-1}\), with \(p\ge k+2,\ k\ge1\), and the fixed relations are
\[
 u^2=uv^k=0,\qquad v^p=\sum_{i<k} A_i(0)uv^i .
\]
For an actual attracting point use the same basis over \(k(r)\). All arguments about nilpotence take place in the local length-\(p+k\) algebra with support at the origin. The weight-six reduction is \(u^2=l u+h v\). If \(h\ne0\), \(v\) is quadratic in \(u\), with nonzero quadratic term. The reduction of \(uv^k\) now has degree \(2k+1\) on the left and at most \(2k\) on the right. This is impossible for the single generator of a length \(p+k>2k+1\) algebra. Thus \(u^2=0\) by nilpotence.

The quotient by \((u)\) has length at least \(\lceil(p+k)/2\rceil>k\), since multiplication by \(u\) squares to zero. Reducing \(uv^k\) modulo \(u\) removes every pure \(v\)-term by independence. Nilpotence on the cyclic \(k(r)[v]\)-module generated by \(u\) now gives \(uv^k=0\). The quotient by \(u\) has length \(p\), so the entire remaining freedom has the form
\[
 v^p=\sum_{i<k} A_i(\xi)uv^i,\qquad \deg A_i\le4p-3-4i . \tag{9}
\]
This is a necessary description before the opposite extension test. It forces the global square \((z^2y-x^3)^2\) by purity. Consequently a moving pure singleton CI with \(a\ge5\) in characteristic zero is impossible on this side. For \(a>6\) the degree is too low, for \(a=6\) it is a sign-eigen generator, and for \(a=5\) we have \(b\ge8\) by \(4\mid ab\), so an irreducible cubic squared would have a degree-five factor. The cubic is irreducible by primitivity and linearity in \(y\).

### All attracting points on the indicated side for \((6,6)\)

Set \(p=7,k=2\) in the family (4). In this orientation, **every** choice
\[
 A(\xi)=A+\sum_{h=1}^{25}a_h\xi^h,\qquad
 B(\xi)=B+\sum_{h=1}^{21}b_h\xi^h \tag{10}
\]
in (9) works. The relation between the constants is imposed only at \(\xi=0\).

Indeed on \(z=1\) put \(Y=r^3u,\ W=r^4v\). The relations
\[
 Y^2=YW^2=0,\qquad
 W^7=r^{25}A(\lambda/r)Y+r^{21}B(\lambda/r)YW
\]
give a free chart in the displayed basis with \(u,v\) replaced by \(Y,W\). Spanning follows by reduction and the basis is independent after inverting \(r\), as is seen from commuting multiplication matrices. On the inverse chart set \(t=\lambda s\). Substitution into (10) replaces the two coefficients by \(A(t), B(t)+tA'(t)\), since they multiply \(u,uv\) and \(u^2=uv^2=0\). The normalized algebra is free in the same nine monomials.

Use the opposite columns and determinant identities established in the [fixed-point classification](supported_endpoint_weights.md#3-classification-for-the-sextic-polynomial). Thus \(\mathcal E,\alpha^4\) is a basis near \(t=0\). Up to cost ten all monomials are already in \(\mathcal E\). The only condition in (8) is divisibility by \(t\) of the coefficient of the cost-twelve basis vector in the cost-eleven column. This follows from the first determinant at \(t=0\). All higher costs extend. This proves sufficiency, including at \(A=0\). Uniqueness of (10) follows from the first chart reductions.

Here are the dimensions per exponent for \(N=9\). The last column counts independent first coefficients of actual orbits with first order \(h\), including zero in the linear space of coefficients. The images of the final relation \(v^7-Au-Buv\) show independence of the two coefficient directions, and setting only parameters of order \(h\) realizes every nonzero linear combination.

| \(h=-\ell\) | \(T_{-h}, A\ne0\) | \(T_{-h}, A=0\) | Actual first coefficients |
|---|---:|---:|---:|
| 1–3 | 4 | 6 | 2 |
| 4 | 4 | 5 | 2 |
| 5–8 | 3 | 3 | 2 |
| 9–21 | 2 | 2 | 2 |
| 22–25 | 1 | 1 | 1 |
| Sum | 58 | 65 | 46 |

At zero exponent the dimensions are \(3,5\). At \(\ell=1,2,3,4\) they are \((3,1,0,0)\) and \((6,4,2,1)\) respectively. Other exponents vanish. Reversing the endpoints swaps signs. No classification of actual orbits in the other direction for the same oriented point is inferred from (10).

**The false positive at the exceptional point.** In (7) use \(f=u^2\). For \(A\ne0\), \(u\) has order seven in \(v\), and the bounded variation with \(v\) fixed sends \(u^2\) into \((v^8)\), disjoint from \(F_5^+\). At \(A=0\) the direct Hom calculation gives rank one for \(\phi\mapsto\epsilon(\phi(u^2))\) on \(T_{-1}\), for either tangent scheme. Every actual orbit in (10) has \(\phi(u^2)=0\). Thus the necessary CI coefficient can occur infinitesimally at this point and still be obstructed on every actual orbit. This is stronger information about the lifting problem than just the sizes of the tangent spaces.

**How the computation is certified.** At \(A\ne0\), solve for \(u=A^{-1}v^7-BA^{-2}v^8\) in \(k[v]/v^9\). With \(v\) fixed, vary \(u\) by \(p\in\mathfrak n\). These are exactly the eight interior directions since \(v^9=0\) is imposed and \(v^8u=0\) forces the constant of \(p\) to vanish. In the displayed nine-element basis one may instead use \(v,\ldots,v^6,u,uv\) for \(p\). All entries then depend polynomially on \(A\). For a Laurent monomial \(U^iV^j\) use \(iU^{i-1}V^jp\) and subtract the variation of its expression in the chosen filtered basis, holding its reduction coefficients fixed. The two frame determinants are \(-1,-14\). Stack the projections in (2) and take Smith forms over \(\mathbb Q[A]\). All nonzero invariant factors are units times powers of \(A\). This certifies constancy away from zero, including at algebraic parameter values.

At \(A=0\) the verifier instead fixes a monomial basis in the deformation and varies multiplication on its border. It imposes linearized commutation and annihilation of degree-nine monomials applied to 1. These suffice because 1 is cyclic and the chosen monomials remain a basis. The same computation with and without the inclusion of \(C\) gives 12 interior dimensions and identical global weights. These certify the table, which records Zariski tangent spaces, including obstructed directions.

## 6. When the second flag removes a moving slope

There is an analogous calculation with the roles of the cheap and expensive variables exchanged, but the second endpoint now imposes a substantive equation. Write \(D=V-U\) of cost four and consider
\[
 D^2=u^kD=0,\qquad u^p=A_0(u)D,\qquad
 \deg A_0<k,\quad A_0(0)\ne0,\quad p\ge k+3,\ k\ge1 .
\]
The basis is \(1,\ldots,u^{p-1},D,\ldots,u^{k-1}D\), with the indicated costs. Its reductions decrease cost. The unit assumption is specific to this example. It is unnecessary in the preceding general results.

**Claim.** All actual points attracting from this side are obtained by keeping the first two relations and putting
\[
 u^p=A(\xi,u)D,\quad A(0,u)=A_0(u),\qquad
 A=\sum_{j=0}^{k-1} A_j^*(\xi)u^j,\quad
 \deg_\xi A_j^*\le 3p-4-3j . \tag{11}
\]
Here the polynomial \(A_0(u)\) denotes the fixed value, not the coefficient with index zero in the sum.

**Why a slope is the only extra possibility on the first chart.** The generic transverse algebra is generated by \(u\), since this holds in the normalized fiber at \(\xi=0\) and the power basis remains independent generically. The reductions of \(D^2,u^kD\) give a conic and a curve of degree at most \(k+1\). Their intersection contains length \(p+k>2(k+1)\), forcing a common component. The conic cannot divide the latter polynomial since their highest cost forms are \(D^2,u^kD\). The conic therefore splits. A factor that is a unit at the origin would force a linear relation, impossible by independence. In the truncated power ring write \(D=\theta u+H\), with \(H\) of order at least two. For \(k\ge2\) both lines through the origin must have slope \(\theta\). Otherwise the other factor has order one and \(H\) has order at least \(p+k-1\), contradicting independence of \(u^{k-1}H\) if \(k\ge2\). For \(k=1\), independence already gives \(H\) of order at most \(p\), and the argument below only needs \(H^2=0\), which holds in either case. Reading the \(uD\) coefficient gives \(\theta=c\xi\) when \(k\ge2\). For \(k=1\), the reduction of \(uD\) itself gives this same slope by comparing the coefficient of \(u^2\) in the power ring.

In all cases \(H^2=0\), so \(H\) has order at least \(\lceil(p+k)/2\rceil>k+1\). The reduction of \(u^k H\) involves at most the powers through \(u^{k+1}\) and \(H,\ldots,u^{k-1}H\). Comparing orders first removes the pure powers and then gives \(u^k H=0\) by nilpotence. Thus \(H\) has order \(p\), using independence of \(u^{k-1}H\).

**Why \(c=0\).** Put \(\bar D=\beta-\alpha\). Test the opposite reduction of \(\bar u^k\bar D\), of cost \(3k+4\), to first order in \(t=\lambda s\). Modulo \(u^p\), \(D=c t u+O(t^2)\) since \(\xi=tV/U\). At order zero \(\bar u=-u/(1+u)\) modulo \(u^p\), and \(\bar D=V^2D/U^4\). Consequently
\[
 \bar u^k\bar D\equiv -c t(\bar u^{k+1}+\bar u^{k+2})
 \pmod{t^2,\bar u^p}.
\]
To read this calculation in a moving basis, work near \(t=0\), where \(u\) is a generator and the normalized ring is the truncated power ring. The column being reduced is zero at \(t=0\), so the derivatives of the basis do not affect its first reduction. The basis elements containing \(\bar D\) vanish modulo \(\bar u^p\) at \(t=0\). The cost of \(\bar u^{k+2}\) is \(3k+6\). Condition (8) requires order at least two, forcing \(c=0\).

**Sufficiency.** After the slope disappears the basis gives (11) by weight. The scaled affine relations give a free chart exactly as in Section 5. At the opposite end \(\bar D=D/U^2\), \(\bar u=-u/U+2D/U^2\), and the coefficient polynomial becomes
\[
 \bar A(t,\bar u)=(-1)^p(1+\bar u)^{p-2}
 A\left(t,-\bar u/(1+\bar u)\right)\pmod{\bar u^k}.
\]
Indeed factors multiplying \(D\) can be simplified modulo \(D\), and \(u^{p-1}D=0\). The opposite relations are again of the same shape, with \(\bar D^2=\bar u^k\bar D=0\), and coefficients regular at \(s=0\). Their reductions decrease cost. The change of variables is invertible on the truncated ambient ring, so these relations present the entire opposite chart after normalization. The scaled free bases glue. The opposite fixed polynomial also has nonzero constant, giving the same description on reversal.

**Quintic–octic example.** Take \(p=8,k=2,A_0=1\), so \(D=u^8\) in \(k[u]/u^{10}\). Each list is \((0,3,4,6,7,9,12,15,18,21)\), giving \(P_{5,8}\). On either side the actual independent coefficients occur once for every order \(1,\ldots,20\) and a second time through 17. In particular the earlier orbits varying the top coefficient alone form a proper subfamily.

| \(h=\lvert\ell\rvert>0\) | Tangent per sign | Actual first coefficients per sign |
|---|---:|---:|
| 1–3 | 4 | 2 |
| 4–6 | 3 | 2 |
| 7–17 | 2 | 2 |
| 18–20 | 1 | 1 |
| Sum per side | 46 | 37 |

Weight zero has dimension four. Every actual orbit in (11) lies on \((zw-xy)^2\), excluding any CI with \(a\ge5\). This also explains geometrically the difference between imposing the two opposite extensions and imposing only the first.


The cohomology test also excludes the same pure hull with finite corrections: at \(d=9\) in (3), only \(i=16,\ldots,20\) need checking. The first flag contains \(u^8,u^9\). Modulo \(u^8\), multiply the sum by \(V^{-9}\); the two summands contain powers of \(1+u\) with exponents \(-9\) through \(-9+\lfloor i/3\rfloor\) and \(-\lfloor(36-i)/3\rfloor\) through \(0\). Their union contains at least eight distinct exponents, so the binomial Vandermonde matrix has full rank in characteristic zero. Thus the sum is all \(B\), and \(h^1(\mathcal O_X(9))=0\).

## Evidence and scope

The [source and replay notes](supported_endpoint_weights.md#evidence-provenance-and-scope)
cover both exact verifiers, including symbolic Smith forms and the
independent direct Hom computation. The proof of actual attracting
points requires the free generated lattices in both charts, not just
the tangent computation. The fixed-point classification and
cohomology obstruction in the companion do not classify impure full
limits. The actual moving equations, remaining opposite full limit,
and its endpoint corrections remain required for a general sextic
incidence test.
