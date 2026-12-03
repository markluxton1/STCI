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
