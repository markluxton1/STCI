# When the homogeneous equations require another orbit

Use the [orbit family and interpolation formula](orbit_endpoint_interpolation.md).
Thus the ground field is algebraically closed of characteristic zero,
\(Z=V(F_a,G_b)\) is a proper CI, \(a\le b\), and its entire cycle
consists of the specified translates. Assume \(M_1\ne0\). In particular
a hypothetical singleton satisfies all these hypotheses.

The two ends give a way of measuring, at one candidate \(p\), how many
dimensions of the moving algebra can carry a specified homogeneous
polynomial. The original CI requires a minimum number. **Any shortfall
at a known mark forces another actual mark.** Contacts at the two
projective endpoints constrain what that other mark can contribute.

## The test at one point

Write \(T_p(h)\) for the consecutive drop of the two endpoint
interpolation defects in (2), so it counts summands of \(B_p\)
of degree at least \(h\). Use an eigenform \(P\ne0\) of ordinary degree
\(c\le b\), meaning a polynomial with just one weight. On the torus
remove its power of \(r\) to obtain \(p_P\in R\). Suppose its image in
\(B_p\) belongs to the subbundle \((B_p)_{\ge h}\) spanned by the
summands of degree at least \(h\), where \(h\ge0\).
This holds with \(h=0\) for every such \(P\). Positive levels, often
much more restrictive, are treated below. Then
\[
       7T_p(h)<4(a+b-c)-7
       \quad\Longrightarrow\quad
       \text{some actual orbit other than }p\text{ carries }P.  \tag{6}
\]
Here carrying \(P\) means that multiplication by it is nonzero in
the generic algebra. One does not have to count the total multiplicity
at \(p\) to apply this test. Equal spectral values are allowed for
distinct orbits throughout.

More generally assign a valid \(h_i\) separately at each \(p_i\).
Call indices carrying \(P\) active. Then
\[
 \boxed{\quad 7\sum_{i\ {\rm active}} T_{p_i}(h_i)
                       \ \ge\ 4(a+b-c)-7 .\quad}               \tag{7}
\]
This gives a lower bound on what must occur outside **any** proposed
list of marks. It holds even if opposite pairs are present. The
possibility that their larger contact permits a deficit in (7)
will be ruled out in the proof. Thus a total deficit cannot serve
as a mechanism producing a balanced subcycle.

In (6)–(8) the hypotheses \(M_1\ne0\), weight homogeneity and
\(c\le b\) serve only to guarantee that the polynomial survives.
The bounds hold for any homogeneous polynomial outside the ideal
whose values on the generic algebras have the indicated levels.
In particular \(P=1\) always works, including at zero moment.

## Why small eigenforms survive

Here is a direct argument to make explicit what is being used about
the homogeneous source.

First, a proper pair of weight eigenforms with whole translated cycle
has zero moment. The middle coordinate vertices lie outside the
support. Thus after swapping and scaling, the two forms of degrees
\(u,v\) have weights \(u,3v\) and reduce to \(x^u,y^v\) modulo
\(z^2,w^2\), respectively. For instance every monomial in the first
satisfies \(e_z=2e_y+3e_w\). The residue classes
\(x^i y^j,\ i<u,\ j<v\) with \(i,j\ge0\) form a free basis over
\(k[z,w]\), by reduction modulo \((z,w)\), graded generation and
the CI Hilbert series. The trace of \(xy\) over \(k[z,w]\) is
\(4M_1zw\) by generic lengths. Indeed \(x^4=z^3w/V_p\) gives a
degree-four extension on each component and \(xy=q_pzw\) there.
Modulo \((z^2,w^2)\) multiplication has zero diagonal in the stated
basis. Since \(zw\) survives this proves the assertion.

One eigenform generator suffices. Every irreducible factor is an
eigenform by additivity of weight widths. A factor cuts a nonempty
actual subcycle with the other generator by properness and Bézout,
so is not a coordinate. On its torus quotient curve the other generator
has just one nonzero weight coefficient generically. Otherwise at a
general point a nonmonomial Laurent polynomial would have a nonzero
root, giving common points outside the finite list of marks. All
coefficients cannot vanish generically by properness. Thus all but
one ambient weight component are divisible by the factor, by density.
Replacing the mate by the remaining component gives exactly the same
ideal modulo the factor, so the preceding trace proof applies.
Cartier additivity with repetitions gives zero total moment.
The same proof for just one positive-degree eigenfactor of either
generator gives a nonempty balanced **subcycle**, even when the
other factors have nonzero total moment. This applies if such a
factor occurs in any allowed presentation. Such a factor must be
found separately. The weight expansion alone gives no such guarantee.

Consequently there is **no** nonzero eigenform of degree \(c\le b\)
in \((F,G)\) when \(M_1\ne0\). In degrees below \(b\) a nonzero
member would be divisible by \(F\), forcing \(F\) to have width zero.
In degree \(b\) it either has that property or can replace a generator.
The ideal is saturated and unmixed. Therefore every such \(P\) acts
nontrivially at some generic component of the actual cycle. This last
step would fail if the surviving action could be on a boundary or
moving residual curve.

## How the endpoint contacts enter

For an active \(i\), let \(A_i\) be the generic local algebra and
\(\mathfrak n_i\) its maximal ideal. Define
\[
 \rho_i=\min\{s:\mathfrak n_i^s P A_i=0\},\qquad
 t_i=\operatorname{length}(P A_i).
\]
Use zeros for inactive indices. For \(i\ne j\) set
\[
 \delta_{ij}=6+\mathbf1_{U_i=U_j}
     +\mathbf1_{V_i^2/U_i^3=V_j^2/U_j^3}.
\]
This is the length of the intersection of the two reduced quartics.
At \(z=1\), their graphs differ in orders three and four, giving
contact three unless \(U_i=U_j\), when the contact is four. At \(w=1\),
with parameter \(y/w\), the coefficients are \(V_i^2/U_i^3,V_i^3/U_i^4\).
The curves are disjoint elsewhere. The only cost eight is the opposite
partner \((U_i,-V_i)\).

For **each** active \(i\),
\[
 4(a+b-c)-7 \ \le\ 7\rho_i+\sum_{j\ne i}\delta_{ij}\rho_j,
 \qquad
 \rho_i\le t_i\le T_{p_i}(h_i).                               \tag{8}
\]
For the first inequality, let \(I_i\) denote the ideal sheaf of \(C_i\).
Multiply
\[
 I_i^{\rho_i-1}\prod_{j\ne i} I_j^{\rho_j}
        \xrightarrow{\ \cdot P\ } \mathcal O_Z(c).
\]
This map is nonzero at the generic point of \(C_i\), zero at all
other generic points, and killed by \(I_i\) everywhere by purity.
Its target thus reduces to
\[
 \mathcal H om_Z(\mathcal O_{C_i},\mathcal O_Z)(c)
 =\omega_{C_i}(4-a-b+c)
 =\mathcal O_{\mathbf P^1}(14-4(a+b-c))
\]
by closed-immersion duality and CI adjunction. Pull the product map
back to the tensor of the indicated powers on \(C_i\).
The first factor is the symmetric conormal power, since \(C_i\)
is regularly embedded. Each other factor maps onto the line ideal
of its restriction divisor on \(C_i\), with only torsion kernel.
The target line kills this torsion. The conormal is
\(\mathcal O(-7)^2\). After replacing \(y,w\) by \(y/U_i,w/V_i\), write
\(u=y-x^3,v=w-x^4\) on \(z=1\) and \(u'=x-y^3,v'=z-y^4\) on
\(w=1\). Modulo square terms the frame
\((u'/2,-3(y/w)u'+2v')\) on the second chart is \(r^{-7}\) times
\((v-\tfrac32ru,u)\) on the first. Comparing line degrees proves
(8). Strict descent of the nonzero powers gives \(\rho_i\le t_i\).
The last bound follows because \((B_{p_i})_{\ge h_i}\) is an ideal.

For (6), if only the specified mark carries the action, (8) requires
\(7T_p(h)\ge4(a+b-c)-7\).

## Why opposite pairs cannot reduce the total requirement

In fact \(4(a+b-c)-7\le7\sum_i\rho_i\), which implies (7).
Suppose this stronger inequality fails. Then by (8) every active
\(i\) has an active opposite partner, the only cost exceeding seven.
Choose \(i\) with maximal \(\rho_i\), with partner \(j\), and a
degree-\((\rho_i-1)\) frame monomial \(e^A f^B\) on which the line
map above is nonzero, where \((e,f)=(v-\tfrac32ru,u)\). At the first
end \(f\) is also an equation of \(C_j\). At the other end the matching
first frame vector \(u'/2\) is also an equation of \(C_j\).
In evaluating this same monomial one may omit
\(\min(B,\rho_j)\) local partner factors at the first end and
\(\min(A,\rho_j)\) at the second. The remaining product still kills
all other generic pieces and still maps to the target line by purity.
Restoring the omitted factors multiplies by their restrictions on
\(C_i\), each of order four when chosen with minimal order. The line
map therefore has forced zeros of total degree at least
\(4\min(\rho_i-1,\rho_j)\). Subtract this saving from the right
side of (8). For \(\rho_i\ge2\) it offsets the entire extra
\(\rho_j\) from the partner, a contradiction. If all active indices are
one, (8) forces equality \(4(a+b-c)-7=7\sum_i\rho_i+1\)
and all nonpartner active contacts must cost seven.

The equality gives \(4\mid\sum_i\rho_i\), so there is a second
opposite pair. Its two members have identical cubic coefficients at
both ends. At some end that coefficient differs from the target's,
since a given pair of cubic coefficients determines at most two
marks. Use the same order-three separator for both members at that
end. One copy already kills both pieces, so restoring the other
gives a further forced zero of order three. This contradicts equality.

In the original coordinates, any group with the same \(U\ne U_i\)
needs only the **maximum** of its \(\rho_j\) powers of \(y-Ux^3\)
to kill the group. Thus in (8) one may subtract
\(3(\sum\rho_j-\max\rho_j)\) per such group. Do the same independently
at the other end with \(V^2/U^3\ne V_i^2/U_i^3\). These savings are
compatible with the partner saving. In fact the shared \(f^B\)
simultaneously supplies \(\min(B,\rho_j)\) factors for **each**
other \(j\) with \(U_j=U_i\), and likewise for the second end
with \(A\) and equality of \(V^2/U^3\). Restore the omitted factors
as above, gaining four times their total number.

## Getting positive levels from the actual equations

The subbundle \(B_{\ge h}\) on any component is the image of evaluation
of \(H^0(B(-h))\otimes\mathcal O(h)\) in \(B\). This description
does not depend on a splitting. Multiplication sends
\(B_{\ge h}B_{\ge l}\) into \(B_{\ge h+l}\) by the degrees of maps
between line bundles. The level of an eigenform can be tested directly
on (1). Its coefficient lies in \(B_{\ge h}\) exactly when multiplication
by it on \(B/B_{\ge h}\) is zero. Equivalently use the splitting
of the bundle recovered from the pencil (4), or the following bounds.

* For a coefficient of weight \(w\) in one equation, let \(g\) be its
  distance to the nearest **other occurring weight of that equation**.
  It belongs to \(B_{\ge g}\) on every component. Indeed on any summand
  \(\mathcal O(\beta)\), the coefficient maps to a polynomial of degree
  at most \(\beta\) on the \(r\)-chart. In the equation the exponents
  from this summand of that coefficient are in \([w,w+\beta]\).
  For \(\beta<g\) they cannot cancel against any other weight. This
  argument also works for a block separated on both sides, interpreted
  as the sum with its powers of \(r\) on the punctured chart.
  Choose a smallest-width nonzero form in the degree-\(a\) ideal
  space. Either block at any cut between successive weights of gap
  \(g\) survives, by minimality of width. Hence \(7\sum T_{p_i}(g)
  \ge4b-7\). For a fixed \(F\), take a least-width degree-\(b\)
  generator among its mates in the same ideal. Neither block belongs
  to the ideal. Otherwise one of the two blocks can replace the mate,
  by taking classes modulo \(F\). Thus \(7\sum T_{p_i}(g)\ge4a-7\)
  for every such cut in that mate. These choices need not minimize
  the two endpoint weights independently.
* One may remove an eigenfactor which is a unit at the mark without
  losing this inclusion, since multiplication by a unit in the constant
  local Artin source preserves the ideal. Products add guaranteed levels.
  More generally the common coefficient ideal maps to \(B_{\ge1}\).
  In fact its local quotient has length precisely \(T_p(0)-T_p(1)\).
  The quotient \(B/B_{\ge1}\) is constant and all coefficients vanish
  there. Conversely the product of the coefficient scheme with the
  parameter line lies in \(X\) by schematic closure from the punctured
  chart. Its constant algebra quotient kills the positive summands.
  The two quotients therefore have the same kernel in the constant source.
  For a singleton the [joint coefficient-ideal bound](orbit_positive_summand_bound.md) refines this description via an exact least-positive-degree binary syzygy and the plane multiplicity of that ideal.
* For a proposed singleton, take any stripped nonzero weight component
  of degree \(c_0\) as above, with gap \(g\). For every \(l\ge1\) with
  \(lc_0\le b\), (6) requires
  \[
       7T_p(lg)\ge4(a+b-lc_0)-7,\qquad
       s_0(p)+s_\infty(p)\ge D+lg .                            \tag{9}
  \]
  The second inequality follows from (3) and \(4a-7>0\) by
  nondegeneracy. These hold simultaneously for every such choice in every
  presentation. Existence of large gaps is not required. For \(g=1\)
  and an unstripped component of \(F\) this recovers the singleton
  [splitting bound (1)](../../results/torus_quotient_movement_bounds.md).

## How much can one mark carry?

One can apply (7) **using just fibers of the two contracted endpoint
schemes** together with the local coefficient ideal. At \(p_i\)
take a gap \(g_i\ge1\) and suppose the local ideal generated by
coefficients of gap at least \(g_i\) contains \(\mathfrak m_i^{d_i}\)
in \(\mathcal O_{T,p_i}\), \(d_i\ge1\). At \(g_i=1\) such a \(d_i\)
always exists, since the common zero set consists exactly of the
actual marks. Larger gaps need this explicit check. Local denominators
are units on \(B_{p_i}\).

Multiplicativity gives
\(\mathfrak m_i^{d_i t}B_{p_i}\subseteq (B_{p_i})_{\ge g_i t}\)
for \(t\ge0\). Therefore, for a probe of level \(h_i\),
\[
  \rho_i\le d_i t+T_{p_i}(h_i+g_i t).
\]
Indeed the remaining powers after \(d_i t\) decrease strictly to
zero in a space of dimension at most the stated drop. Using \(P=1\)
and \(b_i^*=s_0(p_i)+s_\infty(p_i)-D\), this gives
\[
 \boxed{\quad
 \left\lceil\frac{4(a+b)-7}{7}\right\rceil
 \le\sum_i\min_{t\ge0}\big\{d_i t+T_{p_i}(g_i t)\big\}
 \le\sum_i d_i\big(1+\lfloor b_i^*/g_i\rfloor\big).
 \quad}                                                        \tag{10}
\]
Use \(t=1+\lfloor b_i^*/g_i\rfloor\) in the last inequality.
The left bound uses the stronger \(\rho_i\) version of (7).
The rightmost expression needs only the two fiber lengths at each mark.
The [ambient degree bound](orbit_resultant_bounds.md) can replace
even those lengths using the two extreme gcds. Computing the sharper
middle expression may require higher endpoint jets.
Each mark contributes at most \(n_i\) to the middle expression
by \(t=0\). A shortfall on a proposed list thus bounds from below
the total multiplicity required **outside** that list.

For a singleton, (10) puts the burden jointly on the thickness
of the coefficient scheme and the excess of the two contracted
endpoint fiber lengths over the combined widths. Its proof allows
arbitrary generic embedding dimension. The common coefficients
retain all the actual points but can lose length.
In particular, even a reduced coefficient point can carry a long
actual thickening only with sufficient excess. The choices of gaps
use a presentation. The bound holds for each one, and the excess
and the drops themselves are intrinsic by (1)–(3).

The proof develops the single-support multiplier argument and the
[paired conormal separators](paired_conormal_endpoint_separation.md)
for the image of a specific homogeneous probe on a possibly reducible
cycle. The point of the endpoint formula is that all the quantities
\(T_p(h)\) come from the same two generic endpoint schemes, before
assuming any list of other marks. The [examples](orbit_endpoint_examples.md)
illustrate the distinction between a local shortfall and a total one.
No assumption of smooth carriers, a fixed generic normal order or
arithmetically Cohen–Macaulay torus limits is made.

The remaining question is whether, with the original homogeneous
source and its entire degree, all required drops can be concentrated
at one mark. The estimates do not prove they cannot. For the stronger
question one needs a nonempty balanced selection passing the
[truncated tests](orbit_endpoint_interpolation.md#testing-a-proposed-multiplicity-without-computing-the-full-family)
simultaneously. Coefficient-scheme lengths alone are insufficient.

The [pooled homogeneous coefficient gap ideals](pooled_equation_gap_certificates.md) extend the coefficient tests to all degree-b equation choices and give an exact uniform powered-family limitation of the fiber-only method; the intermediate ranks remain independent necessary input.

The [five-contact last-layer comparison](five_contact_last_layer.md) sharpens the contact inequality for the specified generic curvilinear direction, including the local separator adjustment and hidden quintic of the nonzero-shear powered control.
