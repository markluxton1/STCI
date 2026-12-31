# What deletion retains in an embedded translated arrangement

Work over an algebraically closed field of characteristic zero, in one
ambient frame. Mark the occurrences of \(\sum n_i[C_i]\) separately.
[Deleting Chow factors](marked_arrangement_forgetful_geometry.md) is
canonical for ordered labels. A deletion of embedded curves requires a
subscheme. Here the flag and collision constructions of the
[moduli manuscript](../../investigations/proof-audit/dec28-source-reconciliation/moduli/paper/STCI-moduli.tex)
and the [signed examples](../../investigations/proof-audit/dec31-source-reconciliation/notes/STCI-signed-triples-and-CI-extensions.md)
are provisional. The established [pure-lift description](full_chow_scheme_fibers.md)
and [subcycle linkage](spectral_subcycle_linkage.md) explain the need for choices.

## Which flags are bounded?

For a fixed top polynomial \(4mt+\chi\), consider pure curves \(Y_I\)
for all subsets of the labels, nested under inclusion. On each edge
\(W\subset Y\) adding one copy of a smooth quartic \(C_i\), purity kills
the finite image of \(\mathcal I_{C_i}(\mathcal I_W/\mathcal I_Y)\).
The quotient is a torsion-free rank-one sheaf on \(C_i\). Thus with
\(\ell=\chi_Y-\chi_W-1\) the extension requires an actual surjection
\[
 \mathcal I_W/\mathcal I_{C_i}\mathcal I_W
 \twoheadrightarrow\mathcal O_{\mathbf P^1}(\ell)
\]
up to scalar. Conversely its kernel upstairs defines a pure extension.
Degrees on the right use the parameter line. When all maximal deletions
coincide the fiber for fixed quotient is the **surjective locus** in
the projectivized Hom space. Nonzero tuples of binary forms can have
a common zero. The space of maps can jump in dimension, as in the
manuscript's degeneration from curvilinear to square-zero triples
with next equation-module rank changing from two to three (§06).

The [square-zero triple](../normal-geometry/embedded_deletions.md)
\(V(\mathcal I_C^2)\) has polynomial \(12t-11\) and contains ribbons
of polynomial \(8t+d-5\) for every \(d\ge0\), via \((s^d,t^d)\).
These cannot all fit in a finite-type flat flag family. The two
curvilinear minimizers have polynomial \(12t-16\).

The manuscript (§§04–05) instead constructs **some** bounded flags
covering pure tops of prescribed polynomial. Refine generic powers by
monomial flags in the two balanced frame directions, then contract.
At step \(j\), adding the \(q\)-th copy on its branch, the monomial
cost is at most \(7(q-1)\). Separators for the other branches cost at
most four per end per copy, giving
\(\ell\ge-7(q-1)-8(j-q)\ge-8(j-1)\). Summing above and below a given
subset bounds its polynomial. Every individual polynomial choice has
nested Hilbert incidence with edge conditions
\(\mathcal I_{C_i}\mathcal I_W\subseteq\mathcal I_Y\subseteq\mathcal I_W\)
and the purity open. Coverage by this construction does not identify a
canonical compatible system or establish flat deletion through collisions.

## Recovery of a given top and the correction in a family

Two **distinct** pure one-copy deletions \(D,E\) of the same pure \(X\)
give \(X=D\cup E\) as schemes. The two kernels in \(\mathcal O_X\) have
generic length one in total apiece. Equal generic kernels would give equal
pure deletions by contraction. Their intersection is therefore supported
on finitely many points and zero by purity. Existence of a common top,
all the remaining flag incidences and descent through the simultaneous
torus quotient are additional conditions.

In a flat nested DVR family over \(V\) with parameter \(\pi\), residue
field \(\kappa\) and generic union equal to \(X_\eta\), flatness of
\(X\) gives injectivity into \(\mathcal O_D\oplus\mathcal O_E\).
Reduce the [union sequence](https://stacks.math.columbia.edu/tag/01QX)
and use flatness of both deletions. The missing ideal is
\[
 \mathcal I_{D_0\cup E_0\,/X_0}
 \simeq \operatorname{Tor}_1^V(\mathcal O_{D\cap E},\kappa)
 =\mathcal O_{D\cap E}[\pi].
\]
Here the intersection on the right is relative. If the special deletions
coincide on a pure top with one copy lost, this is a line on the missing
quartic whose embedding still matters. See the
[DVR comparison, §4](https://github.com/markluxton1/STCI/blob/646f41ff9af9ca408aa710eaff3a64c74e193280/research/investigations/proof-audit/dec31-source-reconciliation/reviews/STCI-linked-research-plan.md)
and the separate [primary-component specialization](../residuals/primary_specialization.md).

For an actual CI of known type \(4\le a\le b\) one embedded deletion
already suffices. The edge inside the CI is \(\omega_{C_i}(4-a-b)\)
by linkage, of degree \(14-4a<0\) after twisting by \(b\). Thus all
equations in both generating degrees are unchanged. The manuscript's
\(k\)-copy version for \(7k\le4a-8\) also uses a separator bound
when the residual has several supports (§08). Neither statement tests
a predecessor specified only by its cycle. Compare the
[one-equation criterion](../../results/one_equation_realization.md).

## A coefficient invisible to every proper subcluster

Even a common Fulton–MacPherson screen and all doublets can miss the
triple. In a local plane take \((0,0),(h,k),(2h,4k)\), with
\((h,k)=(t,ct^2)\) or \((t^2,t^3)\), \(c\ne0\). The limit ideals
are \((y-cx^2,x^3)\) and \((x,y)^2\). For embedded graph limits
on the specified finite-flat torus stratum the
[three-mark calculation, §§1, 6](../../investigations/proof-audit/dec28-source-reconciliation/moduli/STCI-three-colliding-marks.md)
keeps the limiting evaluation kernels at **both** ends in weights
below \(4(m-1)\). These are additional to the transverse scheme.

For the signed examples use the local coordinates \(q=u/v,\ x=q-1,\ y=u-1\)
in the mark chart \([1:u:v]\). The triple \((x^3,y-\kappa x^2)\)
has the two values \(\kappa=\pm5\) over the same refined pair data
\((1,3,11)\) of §§2–3. The endpoint determinants in a common normalized
frame give \([-\kappa:3+\kappa]\). In degree five, weight eight, the
actual relation is
\[
 Xw(z^2Y-X^3)-\kappa z(XY-zw)^2
\]
in coordinates \([z:X:Y:w]\). The quintic kernels have dimension seven
and intersection dimension one. Neither triple alone is CI. Curvatures
\(0,-3\) change endpoint lengths and the ratio alone can miss limiting
kernels on other slopes (§5).

For \(n\ge3\) start with the proper pair
\[
 P=z^2X^5Y-X^8-5z^4(XY-zw)^2,\quad
 G=\prod_{j=1}^n(Y^4-c_jXYw^2+(c_j-1)zw^3)
\]
for general distinct \(c_j\). In §1 its transverse equations give \(7n\)
other reduced translates and one cluster \((x^n,y-\phi(x))\) with
\(\phi=5x^2+O(x^3)\). Add \(\lambda x^{n-1}\) to \(\phi\) and take the
pure closure with all outside translates fixed. Every proper truncation
**of the cluster** is unchanged. An outside deletion still sees the
entire cluster. The common one-copy predecessor forces all equations
through degree \(4n\) to be those of the original pair. Below \(4n\)
they are multiples of \(P\), while \(P\) fails on any modified cluster
with \(\lambda\ne0\). A CI would require \(ab=32n,\ a\ge8,\ b\le4n\),
hence is possible only at \(\lambda=0\). This distinguishes lifts above
one realizable cycle. It assumes no smoothing in a specified Hilbert
stratum.

## Tests using actual plane sections

Compare [apolar recognition](../../results/marked_apolar_realization.md)
with the provisional alternative in §§10–12 of the moduli manuscript.
For \(2\le a\le b,\ ab=4m\), take \(a+b-1\) distinct nonzero planes
\(w=t_j z\) in the pencil. At the four points of each branch in each
plane choose punctual schemes of length \(n_i\). On \(L=V(z,w)\)
the joint evaluation kernel in degree \(a\) must restrict nontrivially
and that in degree \(b\) must be basepoint-free. The proposed converse
chooses a pair avoiding \(L\), uses Bézout on each plane, then interpolates
the traces of a free basis of degrees at most \(a+b-2\) over \(k[z,w]\).
Idempotent traces recover lengths in characteristic zero. The resulting
identification concerns the reduced test locus. The shorter interpolation
uses perfect pairing and vanishing at both ends.

For a \((6,6)\) singleton the shorter test uses nine planes and 36
length-eight punctua. The \(288\times84\) matrix must have rank 82,
the pencil must have no base points on \(L\), and at every punctum its
images must fail to span the local ideal modulo the maximal ideal times
that ideal. The last requirement forces a ninth unit of length. The
[computational models](../../investigations/proof-audit/dec28-source-reconciliation/moduli/paper/README.md)
include a separate test by truncated multiplication ranks and an inverted
binary resultant. The ten checks via `python3 -B run_checks.py` in
that directory were replayed in source review. Their examples and the
40 numerical profiles do not show simultaneous feasibility. The reported
parameter bound seven depends on additional sextic reductions.
