# The endpoint limit of the elliptic line section

Follow the three translated quartics of the [Weierstrass line section](elliptic_line_and_translated_quartics.md#one-line-and-one-quartic-surface)
over an algebraically closed field of characteristic zero, with
\(1+\lambda\ne0\). Their plane divisor is always linearly equivalent to
\(3O\). Their prescribed weighted cycle is the entire cycle of a complete
intersection precisely at \((\delta,\lambda)=(0,0)\). Near that parameter
the three roots \(q_i\) stay distinct. Their branches acquire extra
contact at one endpoint, where the Hilbert limit retains the path of approach.

## Three loci in the parameter plane

The normalized first spectral coefficient vanishes on \(\delta+2\lambda=0\),
since \(M_1=-(\delta+2\lambda)/(1+\lambda)\). To retain the complete
translated curves, fix their affine Chow representatives
\([1:u_i:v_i]\), with \(u_i=(q_i+1)/q_i^3,\ v_i=u_i/q_i\).
The [classification over cubic spectra](low_degree_ci_chow_fibers.md#cubic-spectra-two-families-and-unique-schemes-over-each-full-cycle)
requires centering and gives two possibilities for the full marks, including
repeated roots. On the centered line \(q^3=q+d\) with \(d=(1+\lambda)^{-1}\).
At least two roots are distinct since all are nonzero in characteristic
zero. The first CI family requires constant \(u_i=(q_i+1)/(q_i+d)\).
This fractional linear function separates distinct roots unless \(d=1\).
The second requires constant \(v_i^2/u_i^3=q_i/(q_i+1)\), which always
separates them. Hence only \(d=1,\ \lambda=\delta=0\) is possible,
and the central cubic and quartic do give the first family.
Thus every point has the plane Picard relation, the
line \(\delta=-2\lambda\) has centered spectra, and only its origin has the
specified three translates as an entire CI. Other lifts of a centered
spectrum are described by the classification.

## How one endpoint accounts for the genus

For the rest of the calculation assume the three roots are distinct.
The three smooth rational components meet only at
\(p_z=[1:0:0:0]\) and \(p_w=[0:0:0:1]\). Write \(d_z,d_w\) for the
lengths of the normalization quotients there. The normalization sequence
gives \(p_a=d_z+d_w-2\). This specializes the
[endpoint evaluation formula](arrangement_endpoint_delta.md) for a
translated arrangement.

At \(w=1\), \(G\) eliminates \(z\). The branches are
\(x=(q_i/(q_i+1))y^3\), so every pair meets to order three in this smooth
plane chart and \(d_w=9\). At \(z=1\) the branches have
\((y,w)=(u_ix^3,v_ix^4)\). In the normalization \(k[[x]]^3\) the curve
ring is generated over \(k[[x]]\) by \(x^3\mathbf u,x^4\mathbf v\),
where the vectors list the three evaluations and \(\mathbf1=(1,1,1)\).

- If \(\mathbf1,\mathbf u,\mathbf v\) are independent, then
  \(\mathbf1,x^3\mathbf u,x^4\mathbf v\) are a module basis. Their span
  contains \(x^4 k[[x]]^3\) and every higher product. Thus \(d_z=7\).
- If the marks lie on a nonvertical line, \(v_i=a+bu_i\) and the three
  \(u_i\) are distinct. A module basis is
  \(\mathbf1,x^3\mathbf u,x^6\mathbf u^2\), so \(d_z=9\).
- If all \(u_i\) agree, the three \(v_i\) are distinct. The basis becomes
  \(\mathbf1,x^4\mathbf v,x^8\mathbf v^2\) and \(d_z=12\).

The collinearity equation in the parameter plane is
\(\delta+\lambda-\lambda^2=0\). Indeed, a linear relation on
\(1,u_i,v_i\) means that
\[
 a q^4+bq(q+1)+c(q+1)
\]
is divisible by \(P=\mathcal H(q,1)=\ell q^3+jq^2+kq-1\).
A nonzero such polynomial is a scalar multiple of \((q-j/\ell)P\),
by the missing cubic term. Comparing the two middle coefficients with
the constant term gives \((\ell+j)(k+1)-j^2=0\), which is the claimed
equation. A vertical configuration here makes \(q_i^3=(q_i+1)/u_1\)
for all three distinct roots. Its cubic is centered, so the preceding
comparison places it at the origin. Consequently the genera of the reduced
unions are
\(14\) off that parabola, \(16\) on it away from the origin, and \(19\)
at the origin. In particular the centered line meets the parabola in
this open only at the origin. Here the first moment and the arithmetic
genus detect two different features of the same moving configuration.

## The flat limit on the nodal arc

Set \(\lambda=0\), work over \(R=k[[\delta]]\), and take the schematic
closure of the generic reduced union of the three quartics. Their simple
central roots lift over \(R\). Each branch is a relative copy of
\(\mathbf P^1_R\) with the displayed unit Chow parameters. On each
affine chart their union embeds on coordinate rings into the product of
the branch rings. Its ring is \(R\)-torsion-free, so this union is flat
and is the schematic closure of its generic fiber. Its special fiber has the reduced central
\((3,4)\) union as its reduction. The curves are disjoint off the
endpoints, and the equation at \(p_w\) is the product of the three
distinct branches just computed, also after specialization.

Only \(p_z\) can carry additional structure. The generic genus is \(14\)
and the reduced central genus is \(19\), so constancy of the Hilbert
polynomial gives a kernel of length five in the map from the structure
sheaf of the special fiber to that of its reduction. All five units of
length are embedded at \(p_z\). Along the collinearity parabola
\(\lambda=s,\ \delta=s^2-s\) the same argument gives length three.
The central \((3,4)\) curve is the
Chow limit of both paths, while their Hilbert limits retain different
endpoint structure. The flat \((4,5)\) family that keeps \(8L\) is a
third object.
[Specializing the actual once-link](elliptic_line_residual_specialization.md#the-two-specializations-of-the-once-link)
shows how the complementary line acquires embedded lengths five and
three at the same endpoint, although its special colon is pure on
both arcs.
[Other genus corrections under passage to the pure curve](spectral_carrier_genus_and_limits.md)

The endpoint bases, parameter strata and flat-limit lengths have independent
proof review. As a check over \(\mathbf Q\), Singular's
\(\texttt{hilbPoly(sat(ideal(G,F),ideal(w)))}\) gives \(12n-13,\ 12n-15,\
12n-13,\ 12n-18\) at \((1,0),(0,1),(-2,1),(0,0)\), respectively. These
are the polynomials of the fiberwise torus closures. The full \((4,5)\)
intersection has polynomial \(20n-50\) at all four parameters.
