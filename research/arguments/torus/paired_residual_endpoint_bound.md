# A paired endpoint bound for mixed residual multiplicities

At each endpoint, a product of equations of the other residual
components can separate an actual thick component. The required
powers depend on the generic nilpotence of the residual. The
orders at the two endpoints bound the residual speciality, and in
the range below they force an eigen-equation in the original
homogeneous ideal. This makes the mixed ramified norm coefficient
vanish in that range.
The [paired conormal refinement](paired_conormal_endpoint_separation.md)
uses the two endpoint frames to improve the uniform bound below.

## The two endpoint costs

Work over an algebraically closed field of characteristic zero.
Assume \(a\le b\), and let \(Z\) be an actual proper \((a,b)\) CI
whose entire cycle is \(\sum_i n_i[C_i]\). Use the standard
representatives \(C_i=[s^4:s^3t:u_i st^3:v_i t^4]\) for the
endpoint calculations. Write \(Y=Z_{\rm red}\) and
\(R=V(I_Z:I_Y)\). The residual is pure and has length
\(r_i=n_i-1\) at the generic point of \(C_i\). Components with
\(r_i=0\) play no role in the residual calculation.
See [the residual-linkage criterion](chow_moment_residual_speciality.md#1-a-low-degree-symmetry-criterion-from-linkage).

Let \(R_i\) be the pure primary component of \(R\) over \(C_i\),
and let \(d_i\) be the nilpotence exponent of its generic maximal
ideal. One may use \(d_i=r_i\) as a bound in all the formulas.
Put \(h_i=v_i^2/u_i^3\) and define
\[
 \alpha_i=\sum_{j\ne i}d_j(3+\mathbf1_{u_i=u_j}),\qquad
 \beta_i=\sum_{j\ne i}d_j(3+\mathbf1_{h_i=h_j}),
\]
where the sums run over the residual components.
Then the sufficient condition is
\[
    4(b-4)\ \ge\
       \max_i\bigl\{\alpha_i+\beta_i+7(d_i-1)\bigr\}-1 .
\]
Under this condition the original smallest-degree equation is an
intrinsic torus eigenform for \(a<b\), and the original ideal is
invariant for \(a=b\). In either case \(M_1=0\).

At \(p_0\), on \(z=1\), the equations \(y-u_jx^3\) and
\(w-v_jx^4\) restrict on \(C_i\) with first nonzero order
\(3+\mathbf1_{u_i=u_j}\) when the one of lower order is chosen.
At \(p_\infty\), on \(w=1\) with parameter \(y/w\), the cubic and
quartic coefficients are \(h_j=v_j^2/u_j^3\) and \(v_j^3/u_j^4\).
They give \(3+\mathbf1_{h_i=h_j}\) in the same way. The parameter
pairs determine the components, so the quartic coefficient differs
when the cubic matches and \(i\ne j\).

## The residual conductor estimate

Purity gives \(\mathcal O_R\hookrightarrow\bigoplus_i\mathcal O_{R_i}\)
and \(\mathcal I_{C_i}^{d_i}\mathcal O_{R_i}=0\). At either endpoint
take the product, over \(j\ne i\), of the chosen equations of
\(C_j\), with exponents \(d_j\). It annihilates the other \(R_j\)
and is a nonzerodivisor on \(R_i\). By multiplying local lifts
from \(R_i\), its principal ideal on \(R_i\) is in the image of
\(\mathcal O_R\) with all other components zero. These two local
principal ideals, together with the unit ideal off the endpoints,
give a Cartier divisor \(D_i\) on \(R_i\) with reduced endpoint
orders \(\alpha_i,\beta_i\). Thus
\[
     \bigoplus_i\mathcal O_{R_i}(-D_i)\ \subseteq\ \mathcal O_R
\]
has finite cokernel. The construction uses the actual thick primary
pieces and retains their scheme-theoretic attachments.

Filter each summand by the powers of \(\mathcal I_{C_i}\).
For \(0\le j<d_i\), the corresponding layer after twist \(b-4\)
is a quotient of
\[
  \mathcal O_{\mathbf P^1}\bigl(4(b-4)-\alpha_i-\beta_i-7j\bigr)^{\oplus(j+1)} .
\]
Here the conormal is \(\mathcal O(-7)^{\oplus2}\), and the chosen
Cartier divisors restrict to the indicated two-point divisors on
the reduced branches. The degree bound makes each layer have
zero \(H^1\), even for layers with torsion. The finite cokernel
then gives \(H^1(\mathcal O_R(b-4))=0\). The linkage criterion
gives the asserted actual equation or invariant ideal.

This also supplies the geometric comparison with the ramified cut.
An intrinsic eigen-equation in the pair has nonzero restriction
to \(L_\infty=V(z,w)\), since the original pair misses that line.
Its weight has the parity of its degree. Terms linear in \(z,w\)
have the other parity, so its first normal row vanishes. The
existing [critical-degree gluing](critical_degree_quadric_gluing.md)
then separates the fixed endpoint socles, and the
[ramified mixed sum](spectral_cusp_pencil_descent.md#cuts-ramified-at-the-crossing)
vanishes.

## Uniform consequence for small collision excess

Set \(e=\sum_i r_i\). Distinct branches sharing both cubic
parameters must have parameters \((u_i,v_i)\) and
\((u_i,-v_i)\). There is at most one such partner for each \(i\).
With \(d_i=r_i\), the quantity inside the maximum is bounded
by \(7(e-1)+r_{j(i)}\), with the final summand zero if there
is no partner. For \(e\le3\), a partner has residual length at
most two. Thus \(b\ge8\) and \(e\le3\) imply the sufficient
inequality. If the residual is empty, the reduced invariant
case applies directly.

The same conclusion holds with spectral collision excess at most
three, since grouping by spectral mark can only decrease the
number of distinct groups. In particular it includes a triple
component together with a double component and any simple
companions in the stated degree range. Using the actual \(d_i\)
can give an eigenform even at larger multiplicity.

Independent proof reconstruction checked the primary closures,
the separator inclusion and the conormal filtration, including
the effect of torsion in its layers.
