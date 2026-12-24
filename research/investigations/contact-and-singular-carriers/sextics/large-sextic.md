# A triple-root inequality and the rest of the constant-direction sextic row

**Review status.** This extension has not received a complete independent proof check. It is kept for follow-up and is separate from the main conclusions.

Provisional proof for verification, against main 1132587e7c8522d30556664d9b88dfd2c5e3aec1. All polynomial computations below are over the rationals. The geometric ground field is algebraically closed of characteristic zero. The only claim here concerns a proper intersection of two sextics with sole reduced support \(C=[s^4:s^3t:st^3:t^4]\) in projective three-space.

## Claim

No such intersection has \(\ell=7\) with \(\deg D_2=4\) or \(5\). Together with the degree-two and degree-three exclusions in [the earlier note](more-sextic-exclusions.md), this treats the entire constant-direction row of the [sextic-pair reduction](https://github.com/markluxton1/STCI/blob/1132587e7c8522d30556664d9b88dfd2c5e3aec1/research/arguments/carriers/sextic_pair_reduction.md). This note uses the full forced length-nine profile, including \(D_5=2D_4-D_3\). The ambient equations are used at the end via their minimal degree. This argument was suggested by the determinant and gluing method in [Djaljapayan, Lemma 2.7 and Theorem 2.9](https://hexagonmath.org/pdf/2612.05475v1). It uses none of the external quintic computations.

## The local inequality

Put \(A=D_2,\ B=D_3,\ T=D_4,\ R=B-A,\ S=T-2A,\ P=(R-S)_+\). The positive part is coefficientwise. The sextic-pair reduction gives \(A\le B\le T,\ 2A\le T,\ A+2B\le2T\). We strengthen \(2P\le A\) to

\[
                                3P\le A. \tag{1}
\]

In fact the proof works for any such length-nine embedded algebra with the stated profile and \(D_5=2T-B\), independently of \(\ell\). At a point with uniformizer \(\pi\), write \(a,b,t,p\) for the local multiplicities of \(A,B,T,P\). Suppose \(p=a+b-t>0\). Then \(a\ge2p\) and \(b-a\ge p\).

Use regular local normal parameters \(y,q\) with \(y\) an order-one generator and \(q\) in generic order two, writing \(q=fy^2+gy^3+\cdots\) on the generic fiber with \(y^9=0\). In the lattice over the local DVR the saturated basis \(e_i\) has initial terms \(u_i\pi^{-d_i}y^i\), \(u_i\) units, \(d_i=(D_i)_{\rm loc}\). This follows by lifting a basis of each free rank-one quotient. Using a coefficient field for the support parameter on this regular chart is sufficient. Rows two and three of the embedded lattice give \(\rho(f)=a,\ \max(2a,\rho(g))=a+b\), with \(\rho\) the truncated pole order. Hence choose \(e_1=y,e_2=q\), and \(\rho(g)=a+b\). The \(e_2\)-coefficient of \(y^2\) has valuation \(a\) and the \(e_3\)-coefficient is a unit by the leading coefficient \(-g/f\) after subtracting \(q/f\).

Compare the \(e_5\)-coefficients in \((y^2)q=y(yq)\). The left side has valuation \(d_5-b-a=a-2p\). Indeed \(e_3 q\) contributes exactly that valuation, the \(e_2\)-term contributes valuation at least \(a\), and higher terms cannot contribute. On the right \(yq\) has \(e_3\)-coefficient of valuation \(b-a\), and the \(e_4\)-term multiplied by \(y\) contributes valuation at least \(d_5-t=t-b=a-p\). Both are at least \(p\). This proves (1). In particular for \(\deg A=4,5\) there is either no excess or one excess point, necessarily a root of \(A\) of multiplicity at least three.

## Pole bounds and global tests

Keep the two regular chart conventions of [the earlier note, formula (3)](more-sextic-exclusions.md#the-remaining-two-coefficients). In the affine chart \(x_0=1\) set \(z=x_1,\ Y=x_2,\ W=x_3,\ y=Y-z^3,\ q=W-z^4-(3z/2-\theta)y\). In the opposite chart put \(z_*=Y/W\),

\[
 u_*=(z/W-z_*^3)/2,\quad y_*=-6z_*u_*+2(1/W-z_*^4),\qquad q_*=u_*+\theta y_* .
\]

These choices have common linear transition factor \(z^{-7}\). After the ambient torus and coordinate reversal the possibilities are \(\theta=0,1\). For the mixed case \(\theta=1\), reversal followed by ambient scaling by \(4\) preserves the direction and exchanges the endpoints. Indeed reversal sends the lower normal pair \(U=W-z^4-3zy/2,V=y\) to \(y_*/2,2u_*\).

Write \(q=fy^2+gy^3+hy^4+jy^5+\cdots\). The row determinants through degree four in the earlier note give
\[
 \rho(g)\le A+B,\qquad \rho(h)\le\max(B+T,A+2B).
\]
The fifth-row total pole budget is \(A+B+T+D_5=A+3T\). In particular
\[
 \rho(j),\quad \rho(h^2-gj),\quad \rho(f^3j-3f^2gh+2fg^3)\ \le A+3T .
\]
Dividing the last expression by \(f^3\) at poles of \(f\) gives \(\rho(j)\le\max(3T-2A,B+\rho(h),A+3B)\). Off \(A\) use \(\rho(j)\le3T\) directly. All these inequalities hold also in the starred frames.

Set \(D=S+P\), so that \(R\le D\) even when some of \(S\) is unoccupied by \(R\). Use the same symbols for the binary forms defining effective divisors, dehomogenized at the lower chart. The bounds give polynomial numerators
\[
 F=Af,\qquad G=A^2Dg,\qquad H=A^3D^2h,\qquad J=A^4D^3j. \tag{2}
\]
At a point of \(P\) both \(F\) and \(G\) are units in their regular frames by exactness of the first two determinant rows. There \(R=S+P\). The fourth determinant and last fifth determinant above imply
\[
             P\mid FH-G^2,\qquad P^3\mid F^2J-3FGH+2G^3 . \tag{3}
\]
Indeed the respective denominators before canceling are \(A^4D^2\) and \(A^7D^3\), with an extra numerator factor \(F\) in the latter. The first budget is \(A+B+T=4A+2S+P\) there and the second is \(7A+3S\). The divisibilities are imposed in a regular chart containing the point.

Two global consequences turn small polynomial checks into contradictions. Let \(X_n\) denote the pure truncation to length \(n\), so vanishing generically modulo \(y^n\) implies vanishing on \(X_n\). For \(i\ge4\), the degrees of \(E_i(4)=L^i(D_i)(4)\) are
\[
                 -1,\quad 3-\deg B,\quad -4-\deg A,\quad -11,\quad -18.
\]
They are all negative. Likewise \(E_i(5)\) is negative for \(i\ge6\). Thus a nonzero quartic on \(X_4\) in the sense of a quartic **vanishing** there, or a nonzero quintic vanishing on \(X_6\), would vanish on the whole intersection. The saturated proper complete intersection has no equations of degree below six.

## The two-chart calculation

Write \(a=\deg A,\ s=11-2a,\ d=\deg D\), and \(\delta=z(z+2)\) as binary cubic, \(\beta=z^4+8z+16\) as binary quartic. An omitted leading coefficient is a zero at infinity. If \(a=4\), only the mixed case occurs, with \(A=\beta+\delta(x+yz)\). If \(a=5\) the axis has \(A=1+xz^2+yz^3+uz^4+vz^5\) and the mixed case has
\[
 A=\beta(1+vz)+\delta(x+yz+uz^2),\qquad v^2x-vy+u\ne0. \tag{4}
\]
Here and in parameter computations the letters \(x,y,u,v\) denote scalar coefficients, separately from the local normal parameter \(y\).

For clarity, multiply the second-coefficient jump \(i=-3/(8z^2)\) on the axis or \(i=-3/(8z^2)+3/(4z^3)-3/(2z^4)+3/z^5\) in the mixed case by \(A\). Its missing powers are \(-1,\ldots,-(6-a)\). The kernel for the mixed case is generated in these degrees by \(\delta,\beta\) with their homogeneous multiples, by direct substitution and dimensions. If the \(\beta\) coefficient vanishes or both coefficient forms have a common linear factor, dividing gives a lower-degree admissible form. Its induced rational \(f\) also works with the larger denominator, contradicting the exact pole divisor since \(a<7\) makes the coefficient unique. The same argument on the axis excludes degree four and forces \(A(0)\ne0\) for degree five. In mixed degree five, the \(\beta\) coefficient is a nonzero linear form. By exchanging endpoints we may assume \(A(0)\ne0\) and use (4). Its single linear condition on \(A_i=[z^i]A\) is \(A_1-2A_2+4A_3-8A_4=0\).

Here is the reproducible rule for the rest of the calculation. For \(n=2,3,4,5\) put \(B_n=A^{n-1}D^{n-2}\), \(m_n=7(n-1)-\deg B_n\). Let \(f_n=f,g,h,j\) respectively, \(\bar f_n=z^{-7(n-1)} f_{n*}(1/z)\). Compute the Laurent polynomial \(Z_n=B_n(\bar f_n-f_n)\) in order using formula (3) in the earlier note. Denominators cancel by the product rule, as implemented in the source. Require all coefficients at \(-1,\dots,-(m_n-1)\) to vanish. For \(m_n>0\) the lower numerator is the negative of the nonnegative part of \(Z_n\). The upper numerator in coordinate \(\tau=1/z\) equals \(z^{m_n}\) times the sum of this lower numerator and \(Z_n\). The only exception is \(a=4,\deg P=1,n=5\), when \(m_5=0\) and a common arbitrary constant can be added to both numerators. No limit is assumed to remain a complete intersection.

## No excess

Here \(D=S,\ d=11-2a\). Write \(S=w+tz\) for \(a=5\), \(S=w+tz+mz^2+nz^3\) for \(a=4\). In both cases let \(I\) be the ideal of the missing coefficients in the calculation above, after substituting the indicated \(A\). These are two linear forms in the \(S\)-coefficients followed, for \(a=5\), by three quadrics and four cubics. For \(a=4\) they are followed by two quadrics and two cubics.

For \(a=4\) include four more equations. By the determinant \(h^2-gj\), both \(A(H^2-GJ)/S\) and its starred counterpart must be regular numerators. With \(U_n=B_n\bar f_n\), form
\[
   Z=A(U_4^2-U_3U_5-H^2+GJ)/S.
\]
This is a Laurent polynomial identically. The code checks exact division before imposing any equations, by using \(S\) monic in \(w\). The denominator \(A^7 S^3\) has degree \(37\), and the transition exponent is \(42\), so require the four coefficients of \(Z\) at \(-1,\dots,-4\) to vanish. These are cubic in the \(S\)-coefficients.

### The quartic test

For either \(\theta\) take the eight-dimensional kernel of evaluation to orders zero and one on the monomials \(z^iY^jW^k\), \(i+j+k\le4\), using \(Y=z^3+y,\ W=z^4+(3z/2-\theta)y+q\). For each basis vector let \(a_0,b_0,c_0,d_0\) denote the coefficient polynomials of \(q,y^2,qy,y^3\) respectively. Form a column with the coefficients in \(z\) of both
\[
            a_0 F+b_0 A,\qquad
            a_0 G+c_0 F A S+d_0 A^2S.
\]
A nonzero kernel is precisely a quartic vanishing on \(X_4\). Pivoting only on nonzero rational constants reduces this test to a matrix \(N\) with respectively one remaining column on the axis and four for the mixed case. It is enough to check rank strictly smaller than the remaining column count over each minimal prime of \(I\) on our open set. Maximal minors then vanish identically on the union of the corresponding closed sets, including all geometric specializations.

For \(a=5\) saturate \(I\) by \((w,t)\), and in the mixed case also by \(v^2x-vy+u\). Macaulay2 over \(\mathbf Q\) gives the following triples (dimension, degree, rank) on the minimal primes, with multiplicity in this list denoting distinct primes.
\[
\begin{array}{c|l}
\theta=0 &(2,2,0),\ (2,1,0)\\
\theta=1 &(3,1,3),\ (2,2,3),\ (2,2,3),\ (2,1,3),\ (2,3,3).
\end{array}
\]
Every component therefore gives a quartic.

### The degree-four computation in two scalar parameters

Here is an exact reduction keeping the size of the ideal calculations manageable. Write \(L\) for the two by four coefficient matrix of the first two equations in \((w,t,m,n)\), \(Q_1,Q_2\) for the next quadrics, \(C_1,C_2\) for the next cubics. The last four determinant equations are denoted \(C_3,\ldots,C_6\). In the following computation \(x,y\) are the two parameters in \(A\). The two by two minors of \(L\) generate \((x-4,y-4)^2\) by direct expansion or a two-variable Gröbner basis.

For the pivot of columns \(t,m\) write \(\Delta_0\) for its determinant. Parametrize solutions to \(L=0\) by taking \(w=\Delta_0 b,\ n=\Delta_0 c\) and solving polynomially for \(t,m\) by the adjugate. Use columns \(b^3,b^2c,bc^2,c^3\) for the coefficient matrix with rows
\[
      bQ_1,\ cQ_1,\ bQ_2,\ cQ_2,\ C_1,\ C_2,\ C_3,\ldots,C_6
      \tag{5}
\]
after that substitution. For each of the fifteen four-row minors of the first six rows divide by \(\Delta_0^{6-j}\), where \(j\) counts distinct quadrics used. The code divides exactly and the exponents are \(4\) except \(5\) for the two subsets using both rows of just one quadric and both cubics.

These divided minors vanish at every rank-two point of \(L\) admitting the nonzero solution. To see this even when \(\Delta_0=0\), use any local regular frame of the rank-two kernel. The polynomial adjugate parametrization is that frame times a two by two matrix \(M\) with \(\det M\) equal to \(\Delta_0\) times a unit. Indeed its two free rows have minor \(\Delta_0^2\), while the kernel frame has complementary minor a unit times \(\Delta_0\), by the complementary two by two minors of \(L\). In the fraction field, a cubic substitution contributes \(\det(\operatorname{Sym}^3 M)=(\det M)^6\) to the row determinant. Each distinct quadric contributes denominator \(\det M\), once for a pair of coordinate multiples by the determinant of \(M^{-1}\), or once for a single multiple by its adjugate formula. The divided minor is thus a regular linear combination of ordinary determinants of cubics in the local frame. These all vanish because they have the same projective root. Equality of regular functions extends to the point in question.

Let \(E_0,\ldots,E_{14}\) be these divided minors in lexicographic order on four-subsets, numbered from zero. All are divisible by
\[
        \Phi=(x+2y+6)(x^2-2xy+4y^2-24y+48).
\]
Off \(\Phi=0\) take resultants in \(x\) of \(E_0/\Phi\) against \(E_i/\Phi\) for \(i=1,2,3,4,5,7,9,12\). Their gcd, up to scalars, is
\[
 (y-12)(y-4)^{191}(y+4)(2y+1)^{18}(y^2+y+7)^{44}
 (2y^4+31y^3+120y^2+496y+512).
\]

On each factor of \(\Phi\) use ordinary undivided four-row determinants of (5), with row indices starting at zero. If the pivot vanishes, the adjugate parametrization has rank at most one, so the undivided minors vanish there as well. Use the four-subsets
\[
 (0126),(0247),(0158),(0267),(0389),(2359),(3579),(4568),(6789).
\]
On the line set \(x=-2y-6\), and on the quadratic reduce modulo the quadratic and take the norm by \(x\mapsto 2y-x\). The respective gcds up to scalars are
\[
 \begin{split}
 &(2y+1)^4(y^2+y+7)^4(2y^2+2y-67)^4,\\
 &(y-4)^{62}(y^2+y+7)^4(25y^2-110y+148)^4 .
 \end{split}
\]
The rank-drop point \(x=y=4\) is included, and there all divided minors vanish by direct substitution.

For each of the eight irreducible factors in these three gcds impose the factor, all \(E_i\), and all original equations including \(C_3,\ldots,C_6\). Saturate by \((w,t,m,n)\). Only the following factors give nonempty varieties, with (dimension, degree, rank of \(N\)) as before.
\[
\begin{array}{c|l}
 y-12 &(1,1,3)\\
 y+4 &(1,1,3)\\
 y-4 &(4,1,0),\ (1,1,3)\\
 y^2+y+7 &(1,2,3).
\end{array}
\]
Thus every possible point gives the prohibited quartic.

## One excess point

The chart \(A(0)\ne0\) permits \(P=1+rz\) as a binary linear form, including the case \(r=0\), i.e. an excess at infinity. The point has upper coordinate \(\tau=-r\). Use \(D=SP\) and impose (3) by the first one and the first three Taylor coefficients there respectively. All values and Taylor coefficients in this paragraph and below are taken on the **upper** polynomial numerators. In particular \(F_0 G_0\ne0\) denotes nonvanishing at \(\tau=-r\).

For the axis with \(a=5\), scaling gives \(r=0,1\). Impose \(P^2\mid A\), the missing coefficient equations and (3), and saturate by \(F_0G_0\). Both rational ideals are the unit ideal. This test uses just \(2P\le A\).

For mixed \(a=4\), put \(D_0=r(2r-1),\ B_0=1-8r^3+16r^4,\ X=-D_0(24r^2-64r^3)+B_0(1-4r),\ Y=-B_0D_0+rX\). Then
\[
 A=D_0^2\beta+\delta(X+Yz),\qquad
 \alpha=64r^6-96r^5+48r^4-8r^3+12r^2-6r+1=0 .
\]
Indeed the first formula solves \(\tau+r\) squared dividing the upper \(A\), since \(D_0\ne0\) (the roots of \(\delta\) are forbidden by the nonzero \(\beta\) coefficient). The second formula is the extra coefficient required by (1). For the undetermined constant in \(J\), initially set the constant zero, and write \(D_i'\) for the first three Taylor coefficients of \(F^2J-3FGH+2G^3\). Eliminate the constant by imposing \(F_0^2D_i'-(F^2)_iD_0'=0,\ i=1,2\), where subscripts are Taylor coefficients. Together with \(\alpha=0\), the missing coefficients and \((FH-G^2)_0=0\), saturation by \(F_0G_0\) gives the unit ideal over \(\mathbf Q\).

For mixed \(a=5\) write
\[
 \begin{aligned}
 A&=(1+rz)^2\{16+(2v-24+4(1-4r)u)z+vz^2+
                      (6-8r-(1-2r)^2u)z^3\},\\
 u&=6-24r+r(2r-1)x,\\
 v&=40-40r-192r^2+(16r^3-4r+1)x .
 \end{aligned} \tag{6}
\]
The first line describes all double-root forms satisfying the linear condition on \(A_i\) in (4), as \(1-4r\) and \((1-2r)^2\) do not vanish together. The third-root condition is the linear equation
\[
 -(16r^3-4r+1)u+r(2r-1)v-16r^3-24r^2-8r+6=0 .
\]
Its two linear coefficients have no common zero. The last two lines of (6) therefore cover every possibility.

With \(S=w+tz\), use seven equations. Their bidegrees in \(x\) and in \((w,t)\), homogenizing the \(x\) variable to the indicated degree, are as follows.
\[
\begin{array}{c|c}
 \text{Equation}&\text{Bidegree}\\
 \text{missing cubic coefficient}&(2,1)\\
 \text{missing fourth coefficient}&(3,2)\\
 (FH-G^2)_0 &(4,2)\\
 \text{missing fifth coefficient}&(4,3)\\
 (F^2J-3FGH+2G^3)_{0,1,2} &(6,3)\ \text{each}.
\end{array}
\]
Multiply each equation by all monomials reaching bidegree \((6,3)\), giving a \(35\times28\) coefficient matrix in \(r\). The degree in \(x\) is allowed to be smaller, so the actual affine point always gives a nonzero evaluation vector. The eight maximal minors specified by their row lists in [triple5.py](large-check/triple5.py) have gcd
\[
 r^{46}(r-1)^3(2r-1)^{15}(2r+1)^{11}(4r-1)^3(4r^2-2r+1)^{22}.
\]
For each of the six factors impose the original seven equations and saturate by \(F_0G_0\). Only the factor \(r\) survives, with unique minimal prime \((r,w+2t,x+42)\).

Normalize \(S=z-2\). The resulting lower data are
\[
 A=16-4z-2z^2,\quad P=1,\quad
 (F,G,H,J)=(-3/4,-1/4,-3/16,-3/16).
\]
Here \(P=1\) is still a degree-one binary form. A quintic vanishing modulo \(y^6\) follows by direct substitution using (2). In the affine ambient variables \(z,Y,W\) one choice is
\[
\begin{aligned}
 &W^2z+4W^2-4WYz-16WY-24Wz^3-16Wz^2+256Wz-256W\\
 &\qquad-Y^3+40Y^2z-32Y^2+48Yz^3-400Yz^2+640Yz-256Y\\
 &\qquad+144z^5-384z^4+256z^3 .
\end{aligned}
\]
Its homogenization forces the final contradiction as above.

## Reproduction

All sources are in [large-check](large-check). Run [replay.sh](large-check/replay.sh) in a copy of that directory with two arguments, an absolute Python executable with SymPy and the prefix containing the FLINT include and library directories. The script writes generated files in its current directory. The local check used Python with SymPy 1.14, Macaulay2 1.26.11, and FLINT via a C compiler. All elimination here is exact. The helper programs [bires.c](large-check/bires.c) and [polydeg.c](large-check/polydeg.c) compute integer resultants and polynomial matrix determinants and gcds, respectively.

The calculation uses [constant.py](large-check/constant.py) for the actual coordinate substitutions, [mixed.py](large-check/mixed.py) for the chart identities, and [large.py](large-check/large.py) for the Laurent products. In the no-excess calculation [qtmat.py](large-check/qtmat.py) implements the quartic test, [detlarge.py](large-check/detlarge.py) the fifth determinant jump, [clean43.py](large-check/clean43.py) the divided minors, [bires.py](large-check/bires.py) the resultant input, [curves.py](large-check/curves.py) the two curve tests, and [fit43.py](large-check/fit43.py) the remaining exact ideal calculations. In the one-point calculation [p1.py](large-check/p1.py) handles the axis, [shortp1.py](large-check/shortp1.py) handles degree four, and [m5p1.py](large-check/m5p1.py), [triple5.py](large-check/triple5.py), [triplecheck.py](large-check/triplecheck.py) handle the degree-five mixed case. The generated Macaulay2 scripts report dimension \(-1\) for the unit ideal.
