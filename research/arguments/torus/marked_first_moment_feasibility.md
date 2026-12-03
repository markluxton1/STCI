# When the weighted mean equals a supported spectral mark

Work in characteristic zero with a proper homogeneous CI of degrees
\((a,b)\) whose entire cycle consists of translates and contains the
fixed quartic \(C\) at \(q_*=1\). Put \(m=ab/4\). In homogeneous
spectral Chow coordinates \(H=\sum_j h_j A^{m-j}B^j\), the target
\(M_1\ne m\) is \(h_1+mh_0\ne0\). The centered sum is
\[
       M_1-m=\sum_{q\ne1} N_q(q-1),
\]
where \(N_q\) is the total component weight over \(q\).
Equivalently it is the additive cusp class of the difference between
the actual spectral divisor and \(m[1]\).

## Which cases test the inequality

With exactly two distinct marks the formula gives a nonzero value. If
there is just one mark, equality holds identically, even when several
quartics lie over it. With three distinct marks \(1,x,y\), of respective
weights \(n,r,s\), equality requires \(y=1-(r/s)(x-1)\).
The weight on the fixed mark drops out. For instance \(7[1]+[1/2]+[3/2]\)
has the same cusp class as \(9[1]\). This is a formal divisor; realizing
it would require two sextic equations or another degree type of product
36. The full binary Chow projection distinguishes the two divisors.

The marked inequality holds whenever the smaller generator degree is at
most four. Degrees one and two cannot occur. For a cubic or quartic,
two distinct quartics cannot share a mark since their combined ruling
class \((2,6)\) cannot be contained in the nonzero restriction of the
generator to their quadric. A generator divisible by that quadric would
give an additional component by the same ruling-class argument. The
[sole-support exclusion](../../results/quartic_carrier_exclusion.md),
[all-degree cubic balance](chow_realization_moment_separation.md#multiple-supports-in-every-mate-degree)
and [quartic balance for three or more supports](../../results/quartic_three_support_vanishing.md)
then cover all cases. If both degrees are at least five, the first
possible product divisible by four is \(36\), of type \((6,6)\).

There the [two sextic restrictions](../../results/sextic_single_spectral_quadric.md)
exclude two distinct quartics over a single mark. Thus on the actual
one-mark locus, \(9[1]\) detects \(9[C]\) once \(C\subset Y\).
The open marked-equality cases in this degree are the singleton and
possible cancellation with at least three distinct marks. The latter
is an extra realization question introduced by passing from the
spectral divisor to its cusp class.

## What the equations can test before factoring the cycle

On the generic projection fiber with \(z=1,\ w=t\), the multiplication
operator by \(xy/t-1\) has trace \(4(M_1-m)\) for entire translated
support. The first derivatives of the equations also give
\(\Theta=2M_1\) under the same hypothesis. Hence either scalar can test
a specified pair. [Spectral trace and residue](spectral_jacobian_first_jet_bridge.md)

For two sextics there is a stronger equation test on this locus. Write
\(J_{ij}=F_iG_j-F_jG_i\) for the indicated partial derivatives and set
\(E=2J_{zw}-J_{xy}\). On the generic fiber of an entire translated CI,
\(E=(xy/t-1)J_{xy}\). On each local Artin factor \(J_{xy}\) generates
the socle, so \(E\) vanishes there exactly when the mark is \(1\).
Freeness over the projection base detects global vanishing on the
generic fiber. With \(C\subset Y\), the sextic result therefore gives
\[
     E\in(F,G)\quad\Longleftrightarrow\quad [Y]=9[C].
\]
The scalar residue of \(E\) is \(4(M_1-9)\), since the residue of
\(J_{xy}\) is \(36\). Full membership of one degree-ten polynomial
retains exactly the one-mark condition, even if the scalar cancels.
This supplies an equation test for sole support in the specified
degree and family. Whether a pair satisfying it exists remains open.
[Jacobian socle and spectral identity](annihilator_spectral_endomorphisms.md#3-the-different-supplies-one-distinguished-regular-spectral-product)

Both scalar tests vary independently even after fixing the restrictions
of the two sextics to the marked quadric. For \(Q=xy-zw\) take
\[
\begin{aligned}
 F&=x^3(z^2y-x^3)+zQ(x^3+x^2y),\\
 G&=y^3(y^3-xw^2)+wQ(\lambda y^3+\mu xy^2).
\end{aligned}
\]
Their restrictions are \(d_C a^5d^3,d_C b^5c^3\) in the Segre
coordinates of the [sextic theorem](../../results/sextic_single_spectral_quadric.md#limitations).
These realize the required residual intersection of length thirty on
\(C\), with fifteen at either endpoint. All the pairs are proper since
their central binary forms are \(-x^6,y^6\). The coefficient of
\(x^5y^5\) in the first-jet numerator is \(\lambda+\mu\). The residue
and the normalized spectral trace are
\[
          \Theta=-\lambda-\mu,\qquad
          \operatorname{Tr}(xy)/(zw)=-3\lambda-5\mu .
\]
For the trace, use the free basis \(x^iy^j,\ 0\le i,j<6\), from the
relatively prime leading monomials \(x^6,y^6\) over \(k[z,w]\).
Multiplication by \(xy\) raises total \(x,y\)-degree by two. A single
reduction of degree drop two cannot return to the starting monomial
since the other variable's exponent has increased. For two drops of
one to return, the replacements must be matched terms
\(x^6\mapsto zx^{5-h}y^h,\ y^6\mapsto-c_hwx^hy^{5-h}\), where
\((c_1,c_2)=(\lambda,\mu)\). There are \(h\) starting monomials on
each edge of the basis square that overflow first in just that
variable and then in the other, and one at the common corner.
These \(2h+1\) contributions give the displayed coefficients.

Thus \((\lambda,\mu)=(-27,9)\) reaches both singleton values,
\(\Theta=18\) and \(\operatorname{Tr}(xy)/(zw)=36\), even though
the line \(x=y=0\) lies in the intersection. This pair tests the
quadric restriction and both scalars simultaneously in the first
open degree type. The residual line places it outside the entire
translated locus.

The fixed quadric restrictions also fail a pointwise test for
sole-support lifts. The [ordinary occupied-quadric cut formula](../carriers/sextic_pair_reduction.md#the-normal-profile-from-cuts-by-powers-of-the-occupied-quadric)
requires every residual local length to be even. It excludes these
length-fifteen endpoint schemes regardless of the choices of lifts.

There are also residual pairs that pass even the full spectral
characteristic-polynomial test. Consider the proper pair through
\(C\) with degrees \((8,6)\) given by
\[
\begin{aligned}
 Q&=xy-zw,\qquad \ell=x+y-z-w,\\
 B&=x^3(x^4-z^3w)+y^3(y^4-zw^3),\\
 F&=Q(x-z)^6+\ell B,\qquad G=Q\ell^4 .
\end{aligned}
\]
At \(z=w=0\), \(g=xy(x+y)^4\) and
\(f=x^7y+(x+y)(x^7+y^7)\) have no common projective zero, so
the projection is finite and the pair is proper. On \(\ell=0\),
\(F=(x-z)^7(y-z)\). Thus every component lies on \(Q\),
and the two ruling lines \(x=z,\ y=w\) and \(y=z,\ x=w\) occur.
The full characteristic polynomial of \(xy/t\) is \((T-1)^{48}\).

The first-jet numerator \(F_zG_w-F_wG_z\) at \(z=w=0\) is
\(24xy(x+y)^3x^6y\). Cancelling \(xy(x+y)^3\) from this numerator
and the second denominator by the residue transformation gives
\(\Theta=24\operatorname{Res}_{f,x+y}(x^6y)=24=2m\).
Indeed \(y=-x\) gives the numerator \(-x^7\) and \(f=-x^8\).
This pair attains both singleton scalar values and the whole
singleton characteristic polynomial while the ruling lines remain in
its support. It explains why the [entire translated support test](full_translated_support_compatibility.md#exact-support-recognition-without-multiplicity-powers)
matters when inferring geometry from these traces.

## An even residual scheme excluded by the first normal symbols

Work in characteristic zero. On the containing quadric \(Q\), write the
sextic restrictions as \(sA,sB\), with \(s\) the equation of the quartic
on \(Q\), and \(A,B\) of class \((5,3)\). Assume their residual scheme
\(R=V_Q(A,B)\) is finite and supported on \(C\). Let \(E\) be the divisor
on \(C\) cut out there by \(A,B\). Its coefficient is the length of
\(R\cap C\), and the residual local length on \(Q\) may be larger.

For a hypothetical sole-support sextic pair, in a completed chart use
normal coordinates \(s,q\) and write the equations modulo \(q^2\) as
\(sA+qU,sB+qV\). Their first normal rows on \(C\) have rank one
generically. At a point choose a primitive generator \((u,v)\) of their
saturated common line over the local DVR, so the rows are
\(f(u,v),g(u,v)\). The two residual restrictions on \(C\) are \(fu,gu\).
In the free normal quotient of rank one the class of \(q\) has order
\(\operatorname{ord}(u)\), since the quotient by the row can be given
by \((s,q)\mapsto(-v,u)\). If \(B_1\) is the common first-normal zero
divisor of the two sextics, this proves
\[
                            E=\Theta+B_1.
\]
Here \(\Theta\) is the divisor in the [first two cut formulas](../carriers/sextic_pair_reduction.md#the-normal-profile-from-cuts-by-powers-of-the-occupied-quadric).
At a point where \(E=\Theta\) one row is nonzero, so that equation
defines a smooth carrier. The multiple curve then has the ordinary
smooth-carrier structure, and the residual length there is
\(8\Theta\) by the first cut formula. In particular a simple point of
\(E\) with residual length greater than eight cannot lie in \(\Theta\).

### A residual with lengths twelve, six, six, six

Use Segre coordinates \((z,x,y,w)=(ac,ad,bc,bd)\), and put
\(u=b/a,\ v=d/c\), so \(C\) has equation \(u=v^3\). Take
\[
\begin{aligned}
 A&=(u-8)^4(u-1)(v^3-1),\\
 B&=7^5(v^3-1)+(u-1)^5\big((v-2)^3-(v^3-1)\big).
\end{aligned}
\]
Homogenize them in bidegree \((5,3)\). On the ruling \(u=8\), \(B\)
restricts to \(7^5(v-2)^3\), giving length twelve at \(P=(8,2)\).
On \(u=1\), \(B\) restricts to \(7^5(v^3-1)\). On each ruling
\(v=\zeta\), \(\zeta^3=1\), it restricts to
\((\zeta-2)^3(u-1)^5\). These contributions add to length six at each
\(P_\zeta=(1,\zeta)\). The homogeneous restrictions have no further
zeros on these rulings. This proves properness and accounts for the
entire length thirty. The restrictions of \(B\) to \(C\) have simple
zeros at all four residual points: the derivative with respect to
\(v\) after \(u=v^3\) is \(-60\cdot7^5\) at \(P\) and
\(3\cdot7^5\zeta^2\) at \(P_\zeta\). Thus \(E=P+\sum P_\zeta\).

The parity and pointwise length conditions of the first cut allow
\(\Theta=P,\ T=2P+3\sum P_\zeta\). Indeed \(\Delta_1=8\Theta+2T\),
\(\deg\Theta=1\), and \(\deg T=11\). They also force \(\Theta=P\),
since \(\deg\Theta>0\) and \(P\) is the only point with length at
least eight, with length below sixteen. But \(E_P=\Theta_P=1\) makes
the carrier smooth at \(P\), which requires length eight there. This
rules out a sole-support lift of these restrictions.

### What the lengths of the doubled cut can already attain

For any lift with generic aligned first normal rows, the local
second-cut length actually satisfies \(\Delta_{2,p}=2\Delta_{1,p}-2\theta_p\),
even without the sole-support hypothesis. To see this, in the quotient
by \(q^2,F,G\), multiplication by \(q\) gives the layer
\[
 R_0/(sA,sB,AV-BU),\qquad R_0=k[[r,s]],
\]
where \(r\) is a uniformizer on \(C\). The relation comes from the
syzygy of \(A,B\) in \(R_0\), a regular sequence. Change rows locally
so \(A=sA_1\), \(B|_C=h\) generates the ideal of \(E\), and \(U=sU_1\)
by alignment. The divided relation \((AV-BU)/s\) acts modulo
\((A,B)\) as \(A_1V\). Multiplication by \(A_1\) injects
\(R_0/(s,B)\) into \(R_0/(A,B)\) because \((A_1,B)\) has no common
factor. The image of the divided relation has length
\(\max(0,\operatorname{ord}(h)-\operatorname{ord}(V|_C))=\theta_p\).
Thus the \(q\)-layer's punctual part has length \(\Delta_{1,p}-\theta_p\).
In the pure quotient of the doubled cut, \(q,s=-(V|_C/h)q\) generate
the normal lattice. The index of the sublattice generated by \(q\) is
also \(\theta_p\). The torsion sequence for the extension by the
\(q\)-layer therefore gives \(\Delta_{2,p}=2\Delta_{1,p}-2\theta_p\).

For the example, even the required length list \((22,12,12,12)\) on
the doubled quadric can be attained by a proper pair with residual
support. The projection of the first normal symbols to the conormal
of \(C\) inside \(Q\) is \(\mathcal O_{\mathbf P^1}(17)^2\to\mathcal O(18)\)
with two independent linear entries, by the balanced conormal of
\(C\). Write \(h_E=h_Pg\) for the section of degree four cutting
\(E\), where \(h_P\) cuts \(P\). Choose a constant vector whose image
under the two linear entries is \(h_P\). Multiply it by
\(g(A|_C/h_E)\) and \(g(B|_C/h_E)\) for the two desired first normal
rows. They project to the prescribed restrictions, align generically,
and give \(\Theta=P\). The quadric restriction sequence gives initial
sextic lifts. Differences from an arbitrary lift are
realized by adding \(q\) times quartics, since quartics restrict onto
\(H^0(C,\mathcal O_{\mathbf P^1}(16))\). The restriction surjectivity
also follows from the quartic parametrization: products of two of
its four coordinates give every degree-eight binary monomial, and
products of two degree-eight monomials give degree sixteen.
Adding \(q^2\) times a general quadric to the second lift keeps both
cuts and ensures properness. Indeed the first equation has no factor
\(q\), and each of its finitely many factors imposes a proper affine
condition on the added quadric.

Thus the two numerical cut lists can agree with the formal sextic
row. The exclusion uses the first normal symbols visible on the
doubled quadric and the consequent smooth-carrier condition at \(P\).
An exact affine check in Singular used \(U=A|_C/(v-2)\) and
\(V=B|_C/(v-2)\). Reduction modulo high powers of \(v-2\), \(v-1\),
and \(v^2+v+1\), after subtracting the rank-two contribution, gave
punctual lengths \(22,12,24\), with the last length distributed over
the two conjugate cube roots.

The [general sextic residual screen](../carriers/sextic_residual_two_cuts.md)
uses the divisor relation and the local syzygy for arbitrary residual
schemes. It gives a finite choice of tangency divisor over each scheme,
and a family realizing the length and first-normal tests.
