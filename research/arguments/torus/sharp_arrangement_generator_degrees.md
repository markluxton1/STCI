# Sharp generator degrees for a general translated-quartic arrangement

**Scope.** Over an algebraically closed field of characteristic zero, let the full paired Chow polynomial be
\[
 \mathcal C(X,Y,Z)=\prod_i(w_iX+u_iY+v_iZ)^{n_i},
 \qquad w_iu_iv_i\ne0,\qquad \sum_i n_i=m\ge1 .
\]
First take \(n_i=1\) and distinct general marks in the two-dimensional parameter torus. A second statement concerns a specified constant, curvilinear, common-logarithmic-slope scheme for an arbitrary partition \((n_i)\), not all schemes with this cycle. No complete-intersection hypothesis enters either result. Use affine quotient coordinates on the torus by normalizing each \(w_i=1\). The corresponding quartic is \(C_i=[s^4:s^3t:u_i st^3:v_i t^4]\) in \(\mathbf P^3_{[z:x:y:w]}\). For the homogeneous ideal \(I\) of either general arrangement in the stated scope, its first nonzero degree and largest degree of a minimal homogeneous generator are, respectively,
\[
 \boxed{\alpha=\left\lceil\sqrt{12m+4}\right\rceil-2,qquad
 D=\left\lceil\sqrt{24m+16}\right\rceil-4.}\tag{1}
\]
The first degree arises from a populated middle weight; the last is detected by the first relation containing a pure power of \(x\) (or \(y\)). These are all-\(m\) statements; the finer generator counts below stop at \(m=9\).

## Weight evaluation, existing theory, and the specified jet model

Give \(z,x,y,w\) respective weights \(0,1,3,4\). The existing [degree/weight evaluation](transverse_chow_moment_realization.md#3-degreeweight-evaluation-maps-and-coefficient-determinants) for reduced arrangements groups the degree-\(d\) forms into weights \(\ell\) and uses the monomial basis
\[
 M_{ab}=z^{d-\ell+2a+3b}x^{\ell-3a-4b}y^a w^b,\qquad
 (a,b)\in\mathbf Z_{\ge0}^2,\quad
 3a+4b\le\ell,\quad 2a+3b\ge\ell-d.
\]
Write \(N_{d,\ell}\) for the number of such columns (zero for absent weights). Their homogeneous restrictions are \(s^{4d-\ell}t^\ell u_i^av_i^b\). Thus the containing forms in each block have kernel of the evaluation matrix \((u_i^av_i^b)_{i,(a,b)}\); a reduced union has the intersection ideal of its component ideals. This computes the whole projective ideal, not merely conditions at selected points along the curves.

For background, Buczyńska--Buczyński, [Theorem 2.12](https://arxiv.org/html/2601.19558v1), prove that a general set of points on a smooth projective toric variety has maximal possible Hilbert function simultaneously for all its line bundles. Cox--Little--Schenck, [*Toric Varieties*, Proposition 4.3.3](https://pi.math.cornell.edu/~tsh/cornell-only/cox-little-schenck-toric.pdf#page=212), identify the character bases using the lattice points of the associated polyhedra. A smooth projective toric refinement with the four primitive normals of the displayed inequalities among its rays gives this interpretation for the weight blocks: on each extra ray choose an integral bound redundant on the polygon, so the corresponding divisor has precisely the displayed polyhedron. For (1), the specific degree combinatorics and generation argument below provide a direct finite proof of generic rank, including the chosen nonreduced model to which the point theorem does not apply.

For the prescribed lengths \(n_i\), keep distinct support marks and choose a scalar \(\lambda\). In quotient coordinates \(U=z^2y/x^3\), \(V=z^3w/x^4\), impose the truncated arcs
\[
 (U,V)=\big(u_i(1+\epsilon),v_i(1+\epsilon)^\lambda\big)
 \quad\text{in }k[\epsilon]/(\epsilon^{n_i}).
\]
The binomial series truncates. The map onto each Artin factor is surjective because \(U/u_i-1=\epsilon\). Together with the longitudinal torus coordinate \(r=x/z\), this gives a product of constant transverse algebras along the open torus. Take schematic closure, or equivalently use the [pure primary contraction](full_chow_scheme_fibers.md#exact-classification-by-generic-ideals-and-finite-quotients). In the torus each factor is primary: the Laurent ring over \(k[\epsilon]/(\epsilon^{n_i})\) has nilradical \((\epsilon)\), and an element with nonzero reduction is a nonzerodivisor by the \(\epsilon\)-filtration. Contracting these primary ideals retains precisely the generic length \(n_i\) at each quartic and no embedded components. The closure ideal is homogeneous and saturated. Hence its degree-weight blocks are exactly the kernels of the coefficient matrices
\[
 E_{(i,h),(a,b)}=u_i^av_i^b\binom{a+\lambda b}{h},
 \qquad 0\le h<n_i.\tag{2}
\]
Indeed the longitudinal factor \(r^\ell\) is a unit and different weights cannot cancel in the Laurent polynomial ring over the transverse algebra. For the reduced model, (2) is the original evaluation matrix.

In both cases, consider evaluation of a weight block into
\(A=\prod_i k[\epsilon]/(\epsilon^{n_i})\) after removing the longitudinal factor, a vector space of dimension \(m\). Its columns are evaluated characters, and multiplication by ambient variables acts through the units \(1,1,U,V\) on \(A\), in addition to the degree and weight shifts. For all degrees through \(D\), maximal rank of every block, even independence of every subset of at most \(m\) columns, holds on a single nonempty open set. To see this choose an integer \(L>D\), specialize \(\lambda=L\) and \((u_i,v_i)=(t_i,t_i^L)\) with distinct positive rational \(t_i\). The exponents \(a+Lb\) in each degree at most \(D\) are distinct because \(0\le a\le D\). A relation among \(p\le m\) columns in this specialization would give a polynomial with at most \(p\) nonzero monomials vanishing to total multiplicity at least \(m\) at the positive \(t_i\). These multiplicity conditions follow by substituting \(t=t_i(1+\epsilon)\). Descartes' rule of signs bounds its positive roots with multiplicities by \(p-1\), so the real evaluation has no such relation. The evaluation matrix has rational entries, so its full-column-rank minor is nonzero over any field of characteristic zero. There are only finitely many blocks and column subsets in these degrees; the finite intersection of their open minor conditions contains this witness. The higher-degree proof below propagates the block maximal ranks (not necessarily independence of all column subsets in higher degrees). Thus
\[
 b_{d,\ell}:=\dim I_{d,\ell}=\max(0,N_{d,\ell}-m)\tag{3}
\]
for all degrees on a nonempty open set of marks and slope.

## Counting the monomials and the first degree

Put
\[
 A_0(r)=\#\{(a,b)\ge0:3a+4b\le r\},\qquad
 B_0(r)=\#\{(a,b)\ge0:2a+3b\le r\}.
\]
For \(r\ge0\),
\[
 A_0(r)=\left\lfloor\frac{(r+4)^2+8}{24}\right\rfloor,\qquad
 B_0(r)=\left\lfloor\frac{(r+3)^2+3}{12}\right\rfloor,
 \qquad B_0(-1)=0.\tag{4}
\]
For example, splitting off the terms with \(b=0\) gives the recurrences \(A_0(r)-A_0(r-4)=\lfloor r/3\rfloor+1\) for \(r\ge4\) and \(B_0(r)-B_0(r-3)=\lfloor r/2\rfloor+1\) for \(r\ge3\). The floors satisfy these recurrences by taking residues modulo \(12\) and \(6\) respectively, with initial values \((1,1,1,2)\) and \((1,1,2)\). Similarly \(A_0(r)-A_0(r-3)=\lfloor r/4\rfloor+1\) for \(r\ge3\) by splitting off \(a=0\).

Reversal of the variables sends weight \(\ell\) to \(4d-\ell\). For \(0\le\ell\le d\), \(N_{d,\ell}=A_0(\ell)\). Also
\[
 N_{d,d+s}=A_0(d+s)-B_0(s-1),\qquad 0\le s\le d+2,\quad d\ge1.
\]
Indeed each excluded lattice point has \(2a+3b\le s-1\), so \(3a+4b\le3(s-1)/2\le d+s\) over the stated range. The three-step recurrences now give, for \(0\le s\le d-1\),
\[
 N_{d,d+s+3}-N_{d,d+s}
 =\left\lfloor\frac{d+s+3}{4}\right\rfloor
 -\left\lfloor\frac{s+2}{2}\right\rfloor\ge0.\tag{5}
\]
Here the last inequality follows from \(s\le d-1\); the \(B_0\) recurrence also holds from \(s=0\) since \(B_0(2)-B_0(-1)=2\).

For \(d\ge2\), the maximum through weight \(2d\) is attained among \(2d-2,2d-1,2d\): weights through \(d\) increase weakly, and each earlier weight in \([d,2d]\) can be advanced by steps of three by (5). Since \(N_{d,2d-2}\le N_{d,2d+1}=N_{d,2d-1}\), only \(2d-1,2d\) need be checked. Substituting (4) at these two weights, the excess of twelve times the maximum over \((d+2)^2\) for \(d=0,1,2,3,4,5\pmod6\) is \(8,3,8,-1,0,-1\), respectively. The same count holds directly for \(d=0,1\). Equivalently,
\[
 \max_\ell N_{d,\ell}=\left\lfloor\frac{(d+2)^2+8}{12}\right\rfloor.
\]
By (3) the first nonzero degree is the first \(d\) for which this integer exceeds \(m\); solving gives \(\alpha\) in (1). In particular a degree-\(d\) equation cannot contain \(m\) general reduced translates if \(m\ge\lfloor((d+2)^2+8)/12\rfloor\). A sextic can contain five general translates but any sextic through a set of six distinct translates requires special incidence in their parameter space. No such restriction on the marks is claimed without the generality hypothesis.

## Generation by overlapping multiplication spaces and sharpness at the last degree

Define \(D=\min\{d:A_0(d)>m\}\), giving the second expression of (1) from (4). Assume \(d>D\) and maximal block ranks in degrees below \(d\). For \(\ell<d\), every monomial in the block is divisible by \(z\); evaluation rank and every kernel element reduce to degree \(d-1\) by division by this variable. For \(d\le\ell\le2d\), every monomial is divisible by \(z\) or \(x\) (monomials only in \(y,w\) have weight at least \(3d\)). Their overlap is
\[
 zS_{d-1,\ell}\cap xS_{d-1,\ell-1}=zx S_{d-2,\ell-1}.
\]
Its evaluation is surjective onto the full algebra \(A\). To see the dimension required for this, put \(e=d-2\). For \(e\ge4\), weights \(\ell-1\) range from \(e+1\) to \(2e+3\); reflect across \(2e\) as needed, so the weight for counting lies in \([e+1,2e]\). Iterating (5) lower-bounds each count by the smallest of the counts at \(e+1,e+2,e+3\) (advance from one of these initial weights). These are \(A_0(e+1)-1,A_0(e+2)-1,A_0(e+3)-2\), all at least \(A_0(e+1)-1\) by monotonicity and representability of \(e+3\ge7\) by \(3,4\). Since \(A_0(e+1)=A_0(d-1)>m\), this lower bound is at least \(m\). For the only smaller possibilities \(e=2,3\), direct counts on the unreflected interval give minima \(1,2\) respectively; \(d>D\) gives \(m\le1,2\) respectively from \(A_0(d-1)>m\). By induction the overlap block has rank \(m\); the unit \(zx\) preserves surjectivity.

Write any relation of the degree-\(d\) block as \(zF+xG\). Choose \(H\in S_{d-2,\ell-1}\) so that evaluation of \(zxH\) agrees with evaluation of \(zF\). Then
\[
 zF+xG=z(F-xH)+x(G+zH),
\]
and both parenthesized terms vanish separately upon evaluation because the evaluations of the exterior variables are units. They are lower-degree equations. The same proof on the reversed half uses \(w,y\): the dimensions agree by weight reversal, and their evaluations are units in the original algebra (we do not require the same mark configuration or slope after reversing coordinates). Thus every higher-degree relation comes from the preceding degree. The argument also propagates rank: in exterior weights all evaluation reduces by one variable and in the middle the overlap evaluates surjectively. This proves (3) and the generation bound simultaneously by induction from the finite open rank conditions.

Sharpness of \(D\): the block \((D,D)\) contains \(x^D\) and at least \(m\) other monomials. By the finite all-subsets rank condition above these other columns span \(A\). Express the evaluation of \(x^D\) by a linear combination of them, giving a relation with nonzero coefficient of \(x^D\). For all \(d<D\) the block \((d,d)\) has \(A_0(d)\le m\) columns and zero kernel. Therefore every lower-degree homogeneous equation has zero coefficient of \(x^d\), by weight decomposition; no product of such an equation with a polynomial contributes \(x^D\). The new relation survives modulo the ideal generated by lower degrees, so \(D\) is attained. Weight reversal and the same all-subsets condition give the corresponding pure \(y^D\) relation.

This supplies the sharper degree bound in the arrangement-generators source compared with the earlier \(3m-2\) bound in the generic-ideal note (for reduced general marks, \(m\ge2\)). The generation mechanism is the same overlap argument, but the exact lattice counts replace the older coarser interpolation interval.

A finite generating set is now explicit. For \(\alpha\le d\le D\), \(d\le\ell\le3d\), skip blocks with \(N_{d,\ell}\le m\), choose \(m\) independent columns in (2), append each remaining column separately, and append the corresponding monomials as a last row. The \((m+1)\)-row determinants give a basis of each kernel. Weights outside \([d,3d]\) reduce by \(z,w\). Minimizing degree by degree amounts to retaining a basis modulo
\[
 \sum_{h\in\{z,x,y,w\}}h I_{d-1,\ell-\operatorname{wt}(h)}.
\]
No further assumptions on multiplication ranks are necessary for the finite construction.

## Two and five general reduced marks

For two marks, the seven quartic generators have weights \(4,6,7,8,9,10,12\); their blocks each have three monomials. The weight-four generator is the pullback of the parameter line through \([1:u_i:v_i]\):
\[
 \det\begin{pmatrix}1&u_1&v_1\\1&u_2&v_2\\
 x^4&z^2xy&z^3w\end{pmatrix}.
\]
The weight-eight generator is \((xy-q_1zw)(xy-q_2zw)\) for \(q_i=u_i/v_i\), showing that the binary quadric spectrum accounts for just one of the seven equations.

For five marks, \(\alpha=6,D=8\). The unique sextic has weight twelve, with monomial basis
\[
 (zw)^3,\ (zw)^2xy,\ zw(xy)^2,\ (xy)^3,\ z^2y^4,\ x^4w^2 .
\]
Normalizing by the unit \((zw)^3\) on the torus identifies the characters \(1,q,q^2,q^3,q^2\eta,q^2/\eta\), where \(q=xy/(zw)\) and \(\eta=zy^2/(x^2w)\). The general marks impose precisely five independent conditions. In degree seven the block counts at weights \(9,\ldots,19\) are \(6,6,6,7,7,6,7,7,6,6,6\); the other blocks have size at most five. The four coordinate multiples of the sextic occur at weights \(12,13,15,16\), so there is one new septic at each weight \(9,\ldots,19\). The degree-eight blocks at weights \(9\le\ell\le23\) reduce by the same overlap proof because \(N_{6,j}\ge5\) for \(8\le j\le16\) and the reflected weights agree. The two octics at weights 8 and 24 are new by the pure-power test. They are conic pullbacks along the opposite quartic-net maps
\[
 \phi_+=[x^4:z^2xy:z^3w],\quad
 \phi_-=[y^4:w^2xy:w^3z],
\]
with conics through the five marks \([1:u_i:v_i]\) and \([1:v_i^2/u_i^3:v_i^3/u_i^4]\) respectively. These are actual homogeneous polynomials, including at the base loci of the nets. Thus one sextic, eleven septics and two octics generate the general reduced five-mark arrangement. This is a generic ideal statement, not a classification of special five-mark carrier incidences or a CI realization.

## Exact bounded minimal-generator counts

For either general model, let \(g_{d,\ell}\) denote the new minimal-generator count in block \((d,\ell)\), and let \(g_d=\sum_\ell g_{d,\ell}\). By counting the available preceding kernel dimensions, one always has
\[
 g_{d,\ell}\ge
 \max\left(0,b_{d,\ell}-\sum_{j\in\{0,1,3,4\}}b_{d-1,\ell-j}\right),
\]
where absent blocks have dimension zero. Equality does not follow merely from the evaluation rank. For \(1\le m\le9\), the finite source verifier [verify_arrangement_generators.py](../../computations/verify_arrangement_generators.py) checks that the span of the coordinate multiples has the maximal possible dimension, separately in every weight through \(D\) and for every one of the 96 partitions of these \(m\). The resulting nonzero \(g_d\) are:

| \(m\) | Minimal homogeneous generators by degree | Total |
|---:|---|---:|
| 1 | \(g_2=1,g_3=3\) | 4 |
| 2 | \(g_4=7\) | 7 |
| 3 | \(g_5=7,g_6=2\) | 9 |
| 4 | \(g_6=10,g_7=2\) | 12 |
| 5 | \(g_6=1,g_7=11,g_8=2\) | 14 |
| 6 | \(g_7=4,g_8=8,g_9=2\) | 14 |
| 7 | \(g_8=10,g_9=4,g_{10}=2\) | 16 |
| 8 | \(g_8=1,g_9=16,g_{10}=2,g_{11}=2\) | 21 |
| 9 | \(g_9=7,g_{10}=10,g_{12}=2\) | 19 |

Unlisted degrees give zero.

Run `python3 research/computations/verify_arrangement_generators.py` from the repository root (Python 3.8+, standard library). The certificate uses \(L=D+1\), \(t_i=2,3,\ldots\), and the coefficient matrix (2) modulo \(1{,}000{,}000{,}007\), checking evaluation ranks and the ranks of rows obtained from all preceding kernel vectors by multiplying by each coordinate. A nonzero evaluation pivot minor modulo the prime gives a characteristic-zero chart on which a kernel basis is rational in the evaluation entries with invertible pivot denominator. A nonzero multiplication minor on this chart modulo the prime, after clearing those denominators, is nonzero at the integer witness and hence generically in characteristic zero. The verified maximal ranks therefore hold on a finite intersection of nonempty open sets for each prescribed partition. Generation above \(D\) is already proved, so no further finite check in higher degrees is needed. The equality in the lower bound is asserted only within this checked range \(m\le9\), rather than extrapolated to general \(m\).

## Scheme choice and its slope-independent envelope

The homogeneous Chow form retains all mark pairings and multiplicities. Its binary projection retains multiplicities individually when the spectral points are distinct, but not the embedded primary structure. The canonical fat envelope \(\bigcap_i I(C_i)^{(n_i)}\) studied in the [full Chow pullback](full_transverse_chow_pullback_envelope.md) has transverse length \(\binom{n_i+1}{2}\) at \(C_i\), not \(n_i\) (except at length one); a regular local ring of dimension two has that colength modulo the \(n_i\)-th maximal ideal power. The specified logarithmic jets instead have the exact prescribed lengths.

Their slope matters even at fixed cycle and tangent. At mark \((1,1)\), the triple with \(U=1+\epsilon,V=1+2\epsilon\) satisfies \(x^4-2z^2xy+z^3w=0\). Replacing \(V\) by \((1+\epsilon)^2\) gives nonzero residue \(\epsilon^2\) after division by \(x^4\), while keeping generic length three and the same tangent. Thus arbitrary curvilinear and arbitrary moving schemes do not automatically have (2) or the above generator counts.

There is nevertheless an exact relation to the canonical envelope: with the support and partition fixed, the intersection over all common slopes \(\lambda\) of the logarithmic-jet closure ideals is precisely \(\bigcap_i I(C_i)^{(n_i)}\). Work first at a curve generic point. The first nonzero transverse term of normal order \(h<n_i\) is a homogeneous binary form over \(k(C_i)\); its evaluation in the direction \((u_i,\lambda v_i)\) is a nonzero polynomial in \(\lambda\), since \(u_i,v_i\) are nonzero. For some \(\lambda\in k\) this detects the nonzero leading \(\epsilon^h\) term. Terms of normal order at least \(n_i\) vanish on every such truncated arc. Hence intersection over slopes gives the generic normal maximal ideal power at each component. Intersection and contraction commute, identifying the projective ideal as claimed. The same argument works over any infinite subset of slopes. No conclusion for an arbitrary prescribed CI can be drawn from the generic logarithmic model without comparing its actual transverse algebra and extension.
