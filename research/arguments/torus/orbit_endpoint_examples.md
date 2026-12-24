# How the extra copy and the lost orbit appear at the boundary

These are tests of the [endpoint comparison](orbit_endpoint_interpolation.md)
and the [homogeneous lower bound](orbit_mark_forcing.md), in characteristic
zero. Their purpose is to distinguish what the endpoint curves, the
thickenings on those curves, and the whole projective intersection
each determine.

## A leading coefficient with actual multiplicities

First consider arbitrary degrees. At the zero end take a smooth point of
the initial curve \(f(1,0)=0\) where its differential does not vanish.
This is an additional hypothesis for this local recipe. Near this point
the surface \(f=0\) is smooth and \(r=0\) cuts a smooth reduced curve
\(H_0\) on it. Write \(k\) for the generic order of \(g\) along
\(H_0\) on this surface. On the smooth open in question the function
\[
                 (r^{-k}g\bmod f)|_{H_0}
\]
has divisor \(\sum_{p\in H_0} n_p[p]\) there. Indeed, divide out the
endpoint divisor. The only other divisors of the mate here are the
vertical orbits, by the entire-support hypothesis. They intersect
\(H_0\) transversely since \(r\) is their parameter. This also gives
\(W_0=(f,r^k)\) locally when \(k>0\). The same applies at infinity.
Repeated or singular initial factors need the full interpolation
argument, which makes no differential assumption.

This explains why a relation modulo one generator can expose an extra
copy. It computes the first surviving coefficient on the **surface**
after division by the boundary multiplicity. Premature specialization
of both equations at \(r=0\) loses it. The leading function is local
on the indicated open. Counting zeros on a compactification requires
checking the missing points and poles.

## The quartic and quintic

In coordinates \([z:x:y:w]\) set
\[
 \begin{gathered}
 H=z^2y-x^3,\qquad J=y^3-xw^2,\qquad Q=xy-zw,\qquad Q_-=xy+zw,\\
 F=QQ_-+zH-wJ,\qquad G=(x^2+yw)H+(y^2+zx)J .
 \end{gathered}
\]
The restrictions at \(z=w=0\) are \(x^2y^2,y^5-x^5\), so the pair
is proper. The auxiliary intersection \(H=J=0\) has two torus orbits
of length one and the line \(x=y=0\) of length one. The cubics are
independent parameters generically on that line and on both orbits.
The degrees add to nine. For \(x^2H,y^2J\) the same line has length
\(1+6+6+4=17\) by Cartier additivity. Only the two interior marks
enter the proposed balanced zero-cycle.

On the torus put \(h=U-1,\ j=U^3-V^2,\ q_0=U-V,\ \tau=r^5\).
After stripping powers \(r^3,r^5\) the forms are
\[
 f=h+\tau(U^2-V^2)-\tau^2Vj,\qquad
 g=(1+\tau UV)h+\tau(1+\tau U^2)j.
\]
There is an exact identity
\[
 (1+\tau U^2)^2 f-(1+\tau q_0-\tau^2 U^2V)g=\tau q_0 h^2 .
                                                               \tag{11}
\]
Both \(p_\pm=(1,\pm1)\) are actual, by the coefficients.
On \(f=0\) near \(\tau=0\), \(h/\tau\) restricts to \(-j\)
at \(U=1\). Thus the first nonzero coefficient of \(g\) there
is at order three in \(\tau\), and is
\[
                      -(1-V)(1-V^2)^2 .
\]
The two vertical curves have lengths three and two. This calculation
is also valid before knowing that support is entire. Locally on the
smooth surface \(f=0\), (11) gives \(g\) up to a unit as
\(\tau q_0 h^2\). After removing \(\tau^3\), the factor \(h/\tau\)
cuts exactly the two vertical sections near the end, since
\(h=0\) gives \(f=\tau(1-\tau V)(1-V^2)\).
The factor \(q_0\) cuts exactly \(p_+\) there, since \(f|_{U=V}\)
is \(h\) times a unit at \(\tau=0\). Returning to \(r\) multiplies
the endpoint order by five and leaves these section lengths unchanged.
The two curves use up \(4(3+2)=20\), excluding every residual
component. On the \(V\)-line the displayed polynomial has no zero
at zero and a pole of order five at infinity.

The compressed resultant is \(h^3j^3\). Reversing (11) at
\(\sigma=1/\tau\) gives \(g_{\rm rev}|_{f_{\rm rev}=0}\) equal
to \(\sigma^3 q_0 h^2\) times a unit near \(\sigma=0\). Thus
the two contracted schemes on \(T\) are
\[
 (f,\tau^3),\qquad (f_{\rm rev},\sigma^3).
\]
In the original parameter both have fiber length fifteen at each
mark. This information already forces a second mark **starting from
either one alone**. The widths are ten each, so the excess at the
first mark tested is \(15+15-20=10\). The isolated outside
coefficients give \(h,j\) up to units, with gaps five. They generate
the maximal ideal at that point. The right-hand contribution in
(10) is at most \(1+\lfloor10/5\rfloor=3\), whereas the entire pair
requires at least \(\lceil(36-7)/7\rceil=5\). Thus at least two
copies are required elsewhere. No generic length at the tested mark
was used in this inference.

For a direct check of multiplicities from endpoint interpolation,
use the compressed parameter first, with \(D=4\). The entries are
the dimensions of the reductions of \(E_j\) modulo
\(\mathfrak m_p^k\), **after** contracting the two end schemes.

| Pair of charts | \(k\) | \(j=2\) | \(j=3\) | \(j=4\) | \(j=5\) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Both marks separately | 1 | 3 | 2 | 1 | 0 |
| \(p_+\) | 2 | 5 | 3 | 1 | 0 |
| \(p_+\) | 3 | 6 | 3 | 1 | 0 |
| \(p_-\) | 2 | 4 | 2 | 1 | 0 |
| \(p_-\) | 3 | 4 | 2 | 1 | 0 |

The first row detects the balanced pair. Already at depth three the
two drops differ. Depth three suffices here for the full modules,
since the generic algebras have length at most three and purity
extends the annihilation. The splitting degrees in \(\tau\) are
\(0,1,2\) and \(0,2\) respectively. Pullback by the degree-five map
of parameter lines multiplies them by five. Indeed the vertical
families stay flat, hence remain the schematic closures from the
punctured chart. This compression is special to these equations.

## Changing one middle coefficient

Replace \(F\) by \(F-Q^2\). Then \(f\) becomes
\(f-\tau q_0^2\). The initial and terminal coefficients are identical
to the previous ones. But on the new surface at zero the first
coefficient of \(g\) after substituting for \(h\) is now
\((1-V)^2\) at order **one** in \(\tau\), by (11).
At infinity the same computation gives order one generically on
\(j=0\), since the correction after reversing is
\(-\sigma q_0^2\) and the multipliers in (11) reverse to units.
Both endpoint schemes therefore have fiber length one in \(\tau\)
at the two candidates. The resultant has an extra factor after
\(hj\) is removed. For instance \(U=1,V=-3,\tau=-1\) gives a
common torus point with \(j\ne0\), outside every common orbit.

The new pair is proper. The nonzero resultant excludes a common
component dominating \(T\), and a common surface above a curve in
\(T\) would require \(h=j=0\) along it. There is no coordinate
factor of \(G\). At \(p_-\) the new middle coefficient is nonzero.
At \(p_+\), on \(g=0\) over \(k(\tau)\), \(h=-\tau j\) to first
order and \(q_0=(1+\tau)j/2\) to first order. Thus (11) gives
order three for \(f\), while the correction has order two. The
remaining projective degree is twelve. None of its curves lies in
a coordinate plane. The exact replay below checks the four pairs
of plane restrictions for common factors. The endpoint formula for
entire support no longer applies even at \(p_+\). Its proof would
have required that the whole punctured family be vertical.

## A change of thickening with fixed cycle

For \(A_c=F^2+z(Q+cz^2)G\) and \(G^2\), the radical is unchanged.
Intersect twice with \(G\), then restrict \(A_c\) modulo \(G\).
Cartier additivity gives \(4[Z]\) for every \(c\), hence lengths
\(12,8\). The normalized first equation comes from
\[
   r^6 f^2+r^9 q_0 g+c r^5 g.
\]
Its three groups have disjoint weights modulo five. For \(c\ne0\)
two coefficients give \(ch,cU^2j\). For \(c=0\) they include
\(h^2,V^2j^2,q_0h,U^2q_0 j\). At \(p_+\) these generate
\((h,j)^2\) locally since \(q_0=(j-U^2h)/(U+V)\) and all the
other coefficients vanish quadratically. At \(p_-\), \(q_0\)
is a unit. Thus the common coefficient lengths and the first
two interpolation drops in the original parameter are

| Parameter | Common coefficient lengths | \(T(0)\) | \(T(1)\) |
| --- | --- | --- | --- |
| \(c\ne0\) | \(1,1\) | \(12,8\) | \(11,7\) |
| \(c=0\) | \(3,1\) | \(12,8\) | \(9,7\) |

The last column follows from the constant-quotient identity.
Both cycles contain eight pairs
of opposite marks. The complete common coefficient zero-cycle can
itself be unbalanced, whereas the endpoint tests for eight copies
at each point must pass. A common coefficient scheme supported at
both marks always retains at least the reduced balanced pair here.

This is a check on the **limits** of the
[test from the extreme factors](orbit_resultant_bounds.md).
For \(c\ne0\) the two weight ranges are \([5,26]\) and \([10,30]\).
The extreme gcds are \(x^2 H\) and \(J^2\) up to scale. At \(p_+\)
the two ratios are \(1/3\), the degree sums are \(190,180\), and
the upper bound \(L_+\) from (12) is \(63+60-41=82\).
With gap one the local coefficients generate the maximal ideal,
so \(K_+=83\), \(v_+=1\). The right side of (14) for this single
mark is zero. Thus even on an actual nonzero-moment pair, a positive
shortfall for the displayed data does not follow from the hypotheses.

In fact, even using the **true** fiber excess in the rightmost bound
of (10) and optimizing the individual coefficient gaps for these rows
cannot force a second mark at \(p_+\). Near zero the stripped rows are
\[
 A=r f^2+(c+r^4q_0)g,\qquad g^2
\]
with \(\tau=r^5\). Modulo \(A\), substitute
\(g=-rf^2/(c+r^4q_0)\) into (11). Thus \(f\) times a unit equals
\(r^5q_0 h^2\). First \(f\in(r^5)\), hence \(h\in(r^5)\) by the
formula for \(f\), so \(f\in(r^{15})\) and \(g\in(r^{31})\).
The pair is contained in \((A,r^{62})\), primary locally at
\((h,r)\) since \(A\bmod r=ch\). Containment survives contraction
from that prime. This gives \(s_0(p_+)\ge62\).

At \(u=1/r\) write \(f',g'\) for the degree-ten reversals. Reversing
(11) gives \(f'\in(g',u^{15})\). Hence the reversed rows
\((f')^2+(u^7q_0+cu^{11})g'\) and \((g')^2\) lie in
\((g',u^{30})\), again primary locally because \(g'\bmod u=U^2j\).
Thus \(s_\infty(p_+)\ge30\) and \(b_+^*\ge62+30-41=51\).
All individual gaps are at most five. The only coefficients of order
one at \(p_+\) come from \(cr^5g\), each of gap one. For gap one
the resulting \(K_+\) is at least \(52\). Any larger feasible gap
requires \(d_+\ge2\), hence \(K_+\ge2(1+\lfloor51/5\rfloor)=22\).
Both exceed the entire length twenty. This limitation concerns the
fiber estimate for the displayed rows. The intermediate drops in (10)
retain more information, and a change of generators may change the gaps.
However, the pooled full-equation test below proves that no homogeneous
generator choice yields a strict terminal-only bound for nonzero shear.

## Reproduction

From the repository root with SymPy available, run

~~~sh
python3 research/arguments/torus/orbit_endpoint_examples.support/check.py
~~~

The [script](orbit_endpoint_examples.support/check.py) was replayed over
the rationals. It checks (11), the resultant and residual factor, the
extra torus point, the four boundary gcds, and the interpolation table
by the ranks of the two truncated endpoint multiplication matrices
together with binary evaluation. It checks the coefficient quotients
at \(c=0,1\). The all-\(c\)
argument and the inference from global degree are the proofs above.

The [full equation-space rank-window test](pooled_equation_gap_certificates.md#the-powered-quartic-quintic-control-for-every-nonzero-shear-parameter) handles every nonzero scalar shear and all homogeneous choices of generators. It does not recover the earlier withdrawn exact splitting tables.

The [hidden quintic recovery](five_contact_last_layer.md#the-length-six-truncation-determines-the-hidden-quintic) uses the actual embedded length-six generic truncation of the nonzero-shear powered pair. This is not recovery from its fixed cycle alone.
