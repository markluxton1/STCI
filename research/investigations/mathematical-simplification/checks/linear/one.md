# The moving direction with exactly one second-layer defect

Take \(\ell=6,\deg D_2=1\) and all hypotheses of [the trace test](defects.md).
There is no such singleton \((6,6)\) in characteristic zero. This
statement allows all-order-one pencils. The finite and infinite endpoint
cases were excluded in that test. The special interior point \(\rho=0\)
is covered by [the exceptional cubic argument](exceptional.md).
This leaves the ordinary interior family.

Use [R-0198, (11)](../../../../arguments/residuals/triple_quartic_interpolation.md#linear-direction)
with \(x=\rho\ne0\) and introduce \(y\) by
\[
 D=x^2-x+1,\quad J=x+1,\quad I=x^2+2,\quad K=x^3+3x+1,
 \quad y^2=3D(x-1),\quad s=xy/D .
\]
After projective reversal if needed, and parameter torus and direction
scaling, the entire remaining family is contained in
\[
 a_0=J^2/(2D),\quad b=(1+s)/4,\quad c=(1-s)/2,\quad d=1,
 \quad p=J(x+2+s)/I,\qquad g=t-p .
\]
The quantities \(x,D,J,I,K\) are nonzero, since \(\Delta=3K/(8D)\)
and the remaining restrictions are exactly those used in (11).
The direction \(2A+tB=0\) is excluded because its correction is
primitive, so the auxiliary chart parameter in that classification is
available.

In the sign convention of the trace test put
\[
 P_+=-3(t+2-s)/8,\quad
 \lambda=3(x+2-s)/8,\quad
 L_4=-(6b+3/2)a_0^2,\quad L_5=-3a_0^3 .
\]
Expansion of the cocycle gives
\[
 P=P_+-\lambda (t^{-1}+p t^{-2}+p^2 t^{-3})
          + L_4t^{-4}+L_5t^{-5}.
\]
Thus \(f=\lambda-gP_+\) and in the opposite chart
\(g'=1-pT,\ f'=\lambda p^3+g'(L_4+L_5T)\).
As \(p\lambda\ne0\), use
\[
 h=(m+P_+e^2)/\lambda,\qquad j=\lambda(g h-e^2),
 \qquad H=(M-(L_4+L_5T)E^2)/(\lambda p^3),\qquad
 N=\lambda p^3(g'H-E^2).
\]
Both the finite and opposite charts are regular over this entire open.

Use the trace test with weights 6 through 8. Order the rows by
increasing weight, decreasing exponent of \(N\), then increasing
power of \(T\). Discard all but the first 22 of the 37 rows.
Take the two 21-square minors sharing the first 20 rows. In the
localized quadratic algebra above, form their norms by replacing
\(y\) by its negative and multiplying. Clear denominators and remove
rational content and all factors \(x,D,J,I,K\). The resulting
polynomials have degrees 766 and 766, and their monic gcd is
\[
 (x-1)^6 .
\]
In fact only the gcd and not the degrees matters. Since all cleared or
removed factors are units at the points in question, simultaneous
rank failure at either choice of \(y\) implies \(x=1\).

The exact [NTL checker](one.cpp) implements this calculation by
representing coefficients as pairs of integral polynomials with
denominators in \(2,3,D,I,K,J\), named 2,3,D,E,H,J in code.
A chart series need only be expanded through weight five,
since every test monomial has weight at least six and only two higher
weights can contribute. The continued computations use weight eight.
After clearing each row the fraction-free elimination divides only
when an exact integral-polynomial division has been checked. The final
two entries are the stated minors. One replay command on a system
with NTL and GMP is

    c++ -std=c++17 -O3 one.cpp -lntl -lgmp -o one && ./one

On the checked machine the compiler also uses the flags
-I/opt/homebrew/include -L/opt/homebrew/lib.

At \(x=1\) necessarily \(s=0,\ p=2\) and the direction is
\((2,1/4,1/2,1)\). Include weight five in the same trace test.
There are now 55 rows and still 21 columns. The first 21 rows have
pivot product \(581\bmod 1009\), excluding the last parameter in
characteristic zero. This last calculation is included in
[end1.py](end1.py).
