# The individual extreme weights of an actual supported sextic pair

These individual conditions apply to an actual supported source. The isolated tests can have solutions without any known simultaneous extension.

## Statement

Let \(k\) be algebraically closed of characteristic zero, \(C=[s^4:s^3t:st^3:t^4]\) in coordinates \([z:x:y:w]\), and assume an actual proper sextic pair with sole support \(C\). Take its degree \(-10\) functional over \(k[z,w]\) as in R-0155, equivalently its critical degree \(-12\) local cohomology class. Use the R-0157 convention \(\sum_\rho t^{-\rho}P_\rho/4\) at the distinguished sheet. Write \(\rho\) for the largest occupied label, \(\ell\) for its generic cyclic length and \(H\) for a least homogeneous annihilator of that individual coefficient. Then, up to scalar, the only candidates are

| \(H\) | \(\ell\) | \(\rho\) |
| --- | --- | --- |
| \(U=z^2y-x^3\) | 8 | \(26,27,28,29,30,31\) |
| \(U\) | 9 | \(25,27,29,31,33,35\) |
| \(x^4-a z^3w-(1-a)z^2xy,\ a^9=1,\ a\ne1\) | 9 | \(27\) |

The smallest occupied label is obtained by reversing \(z,x,y,w\) to \(w,y,x,z\) and replacing the displayed label by \(40-\rho\). Reversal of all the data is essential.

For the individual tests, projective jet functionals are unique for every length-eight row, for \(U\) at length nine with labels \(25,33,35\), and for each specified surviving quartic. For \(U\) at length nine with labels \(27,29,31\) the projective choices form an affine line. These are solutions of the single-weight tests. They may still be cut down by compatibility with the other weights of an actual source.

## Why these hypotheses apply

The exact polynomial formula of [R-0157](../../../arguments/torus/singleton_weight_availability.md#1-exact-two-endpoint-triangles) gives \(5\le\rho\le35\), the congruence and the two strict inequalities below. The specialized extreme functional has \(\ell\le9\) by specialization of the derivative ranks, as in [the extremal rank argument](../../../arguments/torus/singleton_extremal_rank_bounds.md). The \(6\times6\) central Hankel matrix of [R-0155](../../../arguments/torus/marked_apolar_realization.md#1-statement-and-proof) is invertible. In any nonzero determinant term the six labels \(10+2(i+\pi(i))\), \(0\le i\le5\), average 20. Thus the largest occupied label is at least 20, the smallest at most 20.

The \(k[z,w]\)-linear map of label \(\rho\) has weight \(-\rho\) by the explicit formula. Taking extreme terms of \(F\lambda=G\lambda=0\) shows that the minimum-weight equation components annihilate this largest-label functional. Do this after the independent shears of R-0181 at that end. This supplies the degree-six equations with neither extreme proportional to the other. No identification of the cyclic quotient with a Hilbert limit is required. Arbitrary isolated functionals do not automatically come with these extreme equations.

By the biliaison calculation in [the boundary argument](biliaison.tex), a least annihilator has degree \(e'\le5\), is unique up to scalar, and has only factors through \(C\). For \(c=12-e'\),
\[
 4\ell\ge ce'+2,\qquad
 4\ell\ge ce'+2k+(2c-2)r
\]
where \(k\) in this formula counts factors with repetition and \(r\) counts copies of \(Q=zw-xy\). Thus \(e'=5\) is impossible, and any quadric factor is impossible since the only quadric through \(C\) is \(Q\) and its factor module requires length at least \(c\) (for \(e'=4\) use the simultaneous inequality). No linear form contains \(C\). Hence \(H\) is an irreducible weight form of degree 3 or 4. The length is \(8,9\) or \(9\), respectively.

## The socle frame and parity

The [all-pair sextic reduction](../../../arguments/carriers/sextic_pair_reduction.md#why-every-pair-is-generically-curvilinear) gives generic transverse algebra \(k(C)[v]/(v^9)\). The [saturated flag and socle calculation](../../../arguments/normal-geometry/curvilinear_genus_and_defects.md#5-complete-intersection-duality-fixes-a-top-divisor) gives \(E_8=\operatorname{Ann}_{\mathcal O_Z}(I_C)=\mathcal O_{\mathbf P^1}(-34)\) with multiplication \(E_1^{\otimes 8}\to E_8\) of divisor \(2T\). Only the pointwise even multiplicity is used.

On \(z=1\) put \(R=k[w]\), \(A_0\) the actual CI ring, \(A_0/J=k[\tau]\) with \(w=\tau^4\). The original Frobenius functional \(\lambda\) identifies \(A_0\) with \(\operatorname{Hom}_R(A_0,R)\). Under this identification the annihilator of \(J\) corresponds precisely to the functionals vanishing on \(J\) by perfection of the multiplication pairing. Hence
\[
   E_8\ \simeq\ \operatorname{Hom}_{k[w]}(k[\tau],k[w])
\]
as \(k[\tau]\)-modules on this chart. The coefficient functional \([\tau^3]\) on the basis \(1,\tau,\tau^2,\tau^3\) is a generator since its multiplication matrix is antidiagonal with entries one. At \(w=t^4\) the idempotent for \(\tau=t\) is \(\sum_{j=0}^3(\tau/t)^j/4\), giving coefficient \(1/(4t^3)\). A local frame for \(E_8\) contributes only a unit at \(t=0\). Thus the order correction at this sheet is precisely \(-3\).

One can take the simpler parameters
\[
 u=w-x^4,\quad v=y-x^3,\qquad
 f=u/t^4=1-X^4,\quad h=v/t^3=Y-X^3
\]
on \(x=tX,y=t^3Y\). The original balanced frame works as well, replacing \(f\) by \(f-\tfrac32 Xh\). Both pairs are regular parameters at \(X=Y=1\). Let \(r_u,r_v\) be the orders of the images in \(E_1\) at zero, allowing infinity for a zero image. Their minimum is zero since they generate the first line quotient. Products of eight elements of \(J\) lie in \(E_8\), and their images are products of first classes via the actual multiplication map. For the sheet functional the order of evaluation on \(f^i h^{8-i}\) is
\[
 -3+2T_0+i(r_u-4)+(8-i)(r_v-3),
\]
with the evident convention for zero factors. Here \(T_0\) is the multiplicity at zero. Taking the minimum gives the largest label with nonzero degree-eight symbol
\[
 \rho_{\rm top}=3-2T_0+8\max(4-r_u,3-r_v)
 =\begin{cases}35-2T_0&r_u=0,\\27-2T_0&r_u>0.\end{cases}
\]
This is odd. The identification with the largest symbol label follows because the monomials span the eighth layer and the Laurent coefficients in the fixed sheet are \(P_\rho/4\). Distinct labels have distinct Laurent powers. If an extremum has length nine, its least annihilator below is smooth at the generic mark, so its local quotient is curvilinear of length nine. Its eighth symbol is nonzero and hence this extremum is odd. A length-eight extremum has zero eighth symbol and need not have this parity. Reversal proves the other end. The proof applies to the original perfect pairing and gives no parity exclusion for an isolated length-nine class outside an actual CI.

## One row argument

Write \(A=X^4,\ B=XY\), local coordinates at the mark. Grouping the monomials through degree four by weight gives the following list up to reversal. Put \(D=a+(1-a)B\).

| \(H\) | \(A\) on the surface |
| --- | --- |
| \(z^2y-x^3\) | \(B\) |
| \(zy^2-x^2w\) | \(B^2\) |
| \(x^4-a z^3w-(1-a)z^2xy\) | \(D\) |
| \(z^2y^2-a zx^2w-(1-a)x^3y\) | \(B^2/D\) |
| \(x^3w-a z^2yw-(1-a)zxy^2\) | \(BD\) |

The genuine three-term rows require \(a\ne0,1\), with the additional weight-four possibility \(a=1\). Other boundary coefficients force coordinate factors. Weight eight in degree four gives a binary quadratic in \(zw,xy\), hence factors. Reversal replaces \(A\) by \(B^4/A\) and fixes \(B\). All listed surfaces are smooth at this mark since \(A\) is a regular function of \(B\) there. The length-\(\ell\) jet is consequently \(k[B-1]/(B-1)^\ell\).

The forced tests are \(X^iY^j\) with \(i,j\ge0\), \(i-j\equiv\rho\bmod4\), and \(i+3j<\rho\) or \(3i+j<40-\rho\). Divide all by the same unit \(X^\rho\), which preserves dimension and the nonvanishing of the top action. With \(n=(\rho-i+j)/4\) the tests become
\[
        A^{-n} B^j,\qquad
        \max(0,4n-\rho)\le j\le\max(n-1,9-\rho+3n).                 \tag{*}
\]
Since \(\rho\ge20\), rows \(n=1,\ldots,5\) include every \(0\le j<n\).

**Uniform exclusion.** Except for the direct first cubic and direct weight-four row, every entry including every reversal has \(A=P/R\) in lowest terms with \(p=\deg P\in\{2,3,4\}\), \(\deg R\le p-1\). Write \(S_i=k[B]_{\le i}\). Multiplying the first five rows by \(A^5\) gives \(A^k S_{4-k}\) for \(0\le k\le4\). Then
\[
 R^k\sum_{i=0}^k A^i S_{4-i}=S_{4+k(p-1)}
       \qquad(0\le k\le\min(4,6-p)).
\]
Inductively the left side is \(R S_{N'}+P^k S_{4-k}\) with \(N'=4+(k-1)(p-1)\). Modulo \(P^k\), \(R\) is a unit and the first summand surjects since \(N'\ge kp-1\). The quotient of the remainder by \(P^k\) has degree at most \(4-k\). For \(p=2,3,4\) take \(k=4,2,2\), respectively. All spans contain at least nine independent jets after undoing unit factors. This removes all these rows. The draft’s \(7-p\) upper limit for the division step must be corrected to \(6-p\). Its chosen steps are valid.

**The first cubic.** On \(U\), \(Y=X^3\). Distinct exponents of \(X\) give independent jets up to length \(\ell\), by the Vandermonde determinant in the falling factorial basis. The exact number of distinct forbidden exponents is
\[
 N_\rho=\lfloor\rho/4\rfloor+\max(0,26-\rho)+\mathbf1_{\rho\le27}.
\]
Indeed the exponents \(i+3j<\rho\) give the first term. For \(i+3j=\rho+4k\), \(k\ge0\), minimize \(3i+j\) by choosing the least nonnegative \(i\) in that residue class modulo three. With \(s=\rho+k\), the other forbidden inequality becomes \(s+2(s\bmod3)<30\), equivalent to \(s\le25\) or \(s=27\). This gives the two remaining terms. Requiring \(N_\rho<\ell\) yields \(\rho=26,\ldots,31\) for length eight and \(25,\ldots,35\) for length nine before the actual-source parity restriction. There are \(\ell-N_\rho\) independent functionals, and length exactly \(\ell\) excludes those vanishing on the last jet. The Vandermonde calculation at length \(\ell-1\) shows this exclusion has codimension one, giving the projective families in the statement.

**The weight-four row.** Only odd \(\rho\ge21\) need be tested by the parity proof. Set \(q=\min(9,\lfloor(\rho-1)/3\rfloor)\). Every \(n\le q\), \(n\ge1\), includes \(j=n-1\) in (*). It is unnecessary and in general incorrect to require every smaller \(j\) there. For \(a\ne0,1\), these tests span \(A^{-1},\ldots,A^{-q}\) by triangularity using \(B=(A-a)/(1-a)\). For \(q=9\) this suffices. The following are additional available tests.

| \(\rho\) | \(q\) | additional \((n,j)\) |
| --- | --- | --- |
| 21 | 6 | \((6,6),(7,7),(7,8)\) |
| 23 | 7 | \((7,7),(8,9),(8,10)\) |
| 25 | 8 | \((8,8)\) |
| 27 | 8 | \((9,9)\) |

For \(a=1\) the same chosen tests have at least nine distinct \(j\) in every case, giving exclusion by Vandermonde. Otherwise the extra tests at 21 successively add \(1,A^{-7},A\), and at 25 add \(1\). At 23 the first extra test adds \(1\). Multiply by \(A^8\); the existing span is \(A,\ldots,A^8\). The final two tests are proportional to \((A-a)^9,(A-a)^{10}\), whose remainders modulo \((A-1)^9\) have constant terms \(1-a^9,\ a^{10}-10a+9\). They cannot both vanish for \(a\ne1\). At 27 rows \(1\) through \(8\) have \(j<n\), and the sole other test is \((9,9)\). Multiply by \(A^9\); the existing span is again \(A,\ldots,A^8\), and the new constant is \(1-a^9\). For \(a^9=1\ne a\) the missing constant functional is nonzero on \((A-1)^8\), giving exactly one projective length-nine functional.

The surviving jets extend individually using the R-0157 congruence and two-triangle formula. Their listed annihilator has least possible degree. Indeed a smaller annihilator would be coprime to the listed irreducible form and Bézout would require a pair of degree product at least \(4\ell\), impossible. The surviving weight-four form is irreducible, being primitive linear in \(w\) over \(k[z,x,y]\). The result agrees with the cubic and odd weight-four rows of [the conductor calculation](conductor.md). Its even isolated quartic row is outside the actual full-length extreme scope. No claim of simultaneous interpolation or independent verification of that separate even-weight conductor calculation is made.

One extra check follows directly from the socle calculation. For a largest length-nine \(U\) mark, \(h\) is zero on the tangent and \(f\) is nonzero, forcing \(r_u=0\) and \(T_0=(35-\rho)/2\). For the surviving quartic, \(df=-(1-a)dB,\ dh=a\,dB\) on the tangent. Both are nonzero, forcing \(r_u=1,r_v=0,T_0=0\) by the equality of the scaled orders. The symbol of \(Q/t^4=f-Xh\) is nonzero there, so \(Q\) has first-class order exactly one at zero. These endpoint observations use no identification with a complete-intersection limit.
