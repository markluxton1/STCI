# Conic-bundle normalization and marked Cartier indices

**Reviewed scoped conic-bundle reductions; this does not classify the two-vertex genus-three lane.** The sectional-genus-two conic lane and the one-vertex sectional-genus-three conic lane, under the hypotheses of the [adjunction reduction](normalization_sectional_genus_adjunction.md). These are necessary conditions on actual normalized marks. They do not establish a descending mate.

Source: [commit-pinned frontier proof](https://github.com/markluxton1/STCI/blob/5709f6a6e7d8ac1661ddff16b124b95905780d27/research/investigations/translated-cycle-frontier/sextic-pencils.md). The original proof and unresolved cases are retained. See the [PR #214 independent review](https://github.com/markluxton1/STCI/pull/214#pullrequestreview-6200821431) and the linked Result records for the exact reconstructed proof scopes.

### Two vertices force only index-three points on the normalized mark

In the genus-two conic lane, suppose there are two horizontal
exceptional sections \(E_1,E_2\). They are disjoint, since a
general fiber embeds in its conic and their two fixed image
vertices are distinct. The vertical numerical class
\(V=L-E_1-E_2\) satisfies \(V^2=6-3-3=0\). On the
orthogonal complement of the nef isotropic fiber \(P\),
the intersection form is negative semidefinite with
radical \(\mathbf R P\). Hence \(V\) is proportional
to \(P\), and intersection with either section gives
\[
                       L\sim E_1+E_2+3P
\]
(using rationality to pass from numerical to linear
equivalence). Intersecting with \(C'\) now gives
\(C'\cdot(E_1+E_2)=1\).

For the exceptional block containing the horizontal
curve met by \(C'\), the diagonal entry of the inverse
positive exceptional matrix is at least \(1/3\),
with strict inequality if that \((-3)\)-curve is
attached to any other vertex; this is the Schur
complement of the rest of the matrix.
Since the total horizontal coefficient of \(Z_C\)
is exactly \(1/3\), this block is an isolated
\((-3)\)-curve and the other horizontal block does
not meet the mark, even indirectly through its
vertical exceptional curves. The mark's local
index at the isolated \((-3)\) point is three
(the smooth rational exceptional single-curve
cyclic quotient, or its numerical index since this
singularity is rational). It uses square gap \(1/3\);
the remaining marked points are Du Val and use
total square gap \(4/3\). There can be no \(A_8\)
block: the rational resolution has Picard rank
eight and an ample pullback direction orthogonal
to all exceptional curves. Among the remaining
marked Du Val points, whose indices divide nine,
all local indices therefore divide three.
Consequently in the two-vertex genus-two lane
the normalized Cartier index of the mark is
exactly three. The previous divisibility test
then rules out a clean simple ramification over
such a member as well. The one-vertex conic
lane does not follow from this argument.


### The one-vertex genus-two case has no marked index nine either

Contract vertical \((-1)\)-curves of the conic bundle on
\(Y\) to a relatively minimal ruled surface. There are
six blowups in reverse, since \(K_Y^2=2\).
All components in a reducible fiber are smooth rational
and have square \(-1\) or \(-2\): their \(L\)-degree is
\(2+E^2\), nonnegative. Once a component reaches square
\(-2\) it cannot be blown up again. Therefore a reducible
fiber has one of two forms, directly from the blowup
sequence. Starting with two multiplicity-one \((-1)\)
ends, one may extend the chain between them by blowing
up a smooth point of an end. Its vertical exceptional
block is \(A_j\), using \(j+1\) blowups. Alternatively
one blows up the initial crossing of the two ends,
giving two multiplicity-one \((-2)\) leaves and one
multiplicity-two \((-1)\) curve. Further blowups extend
its multiplicity-two trunk. Its vertical exceptional
blocks begin with two separate \(A_1\)'s, then \(A_3\),
then \(D_j\) for \(j\ge4\), using \(j\) blowups in the
connected \(j\)-vertex cases. A section can meet only
a multiplicity-one component and does so transversely.
This follows by intersection with the full fiber: the sum of
multiplicity-weighted local intersections is one. It also
shows that the horizontal section attaches to at most one
vertical exceptional component in any fiber. The two fiber
shapes exhaust the blowup sequence: after the first blowup
there are two \((-1)\)-curves; blowing up their crossing
creates the double trunk, whereas extending either end
makes that original crossing unavailable for further blowups
without creating a \((-3)\)-curve. After creating the
double trunk there is only one \((-1)\)-curve, so all
further allowed blowups extend it at a smooth point.

There is one horizontal \((-3)\) exceptional section
\(J\), and its coefficient in \(Z_C\) is \(1/3\).
If the mark meets \(J\), the earlier Schur-complement
argument gives an isolated \((-3)\) block and index
three. Otherwise let \(A\) be the positive intersection
matrix of a vertical block attached to \(J\), attached
at vertex \(i\). Its coefficient vector \(z\) solves
\[
                 A z=v+\tfrac13\epsilon_i,
\]
where \(v\) is the mark's contact vector on the block.
The central equation is \(\sum z_i=1\) over the attached
blocks. All coefficients have denominators dividing
nine because \(9C\) is Cartier. If a vertical block's
determinant is prime to three, \(z\) then has denominator
dividing three. The only blocks whose determinant
could raise this to nine in the six-blowup budget are
\(A_2,A_5\) from chains with two ends.

An attached \(A_5\) uses all six blowups, so \(z_i=1\).
The inverse \(A_5\) matrix has diagonal \(i(6-i)/6\)
and entries with denominator six.
Multiplying the attachment equation for \(z_i=1\)
by eighteen gives \(i(6-i)\equiv0\bmod3\).
Thus \(i=3\). The column of \(A^{-1}\) at \(i=3\)
has denominators dividing two, and \(A^{-1}v\)
has denominators dividing six. Thus \(z\) has
denominators dividing six and nine, hence three.

An attached \(A_2\) uses three blowups. Its
\(9z_i\) is \(2\bmod3\) by the inverse matrix with
diagonal \(2/3\) and off-diagonal \(1/3\).
There is room for at most one more attached block
(at least two blowups); its contribution to the
central equation after multiplying by nine is
either \(0\bmod3\) (determinant prime to three) or
\(2\bmod3\) (a second \(A_2\)). Neither gives zero
modulo three in the sum, so no \(A_2\) attaches.
Unattached vertical blocks cannot have a marked
index nine: they are Du Val, of rank at most six,
and the only possible odd local indices beyond
three dividing nine would require at least \(A_8\).

This proves that \(3(C'+Z_C)\) is integral on the resolution.
Apply the [numerical-to-actual Cartier promotion](exceptional_tree_torsion_cartier.md#numerical-to-actual-cartier-promotion)
with \(n=3,m=9\) to the rational exceptional trees. Since \(C^2=8/3\)
excludes index one globally, **every genus-two
normalization has marked Cartier index three**.

In particular neither sectional genus one nor
two can absorb a clean simply ramified point
(\(e=2\)) of the reduced first-symbol map. At
an original \(A_2\) or \(A_5\) fixed point these
normalizations both require \(3\mid e\).
A higher-sectional-genus special member is not
restricted by this argument.

### The one-vertex genus-three conic lane still has no marked index nine

In the genus-three conic lane write \(L=2F-K_Y\), with
\(F\) the rational fiber and \(C'\) a section. Exceptional
curves horizontal over the pencil are again sections:
the general fiber embeds as a conic. Now they have square
\(-4\), since \(K_Y\cdot E=2F\cdot E=2\).
There are at most two vertices, as before. Assume only
one horizontal \(J\). Its coefficient in \(Z_C\) is
\(Z_C\cdot F=(2/3)L\cdot F-1=1/3\).
There are ten vertical blowups of a ruled surface
(\(K_Y^2=-2\)), with the same fiber configurations as
in genus two, because \(L\) is still nef and
\(L\cdot E=-K_Y\cdot E\) on vertical components.
Here \(\Delta=8/3\).

For an attached vertical chain \(A_{n-1}\), attached
at \(i\), let \(z_i\) be its coefficient at attachment.
The equation \(A z=v+\epsilon_i/3\) is unchanged.
The horizontal equation has right side \(4/3-v_J\),
where \(v_J=C'\cdot J\) is zero or one. In units of
ninths this means \(\sum 9z_i=12\) or \(3\).
Chains with determinant prime to three, and all
\(D\)-blocks, have denominator at most three since
\(9C\) is Cartier. The only attached chains which can
raise the index to nine have \(n=3,6,9\), with costs
\(3,6,9\) blowups, respectively. In an \(A_2\) the
attachment contribution \(9z_i\) is \(2\bmod3\).
In an \(A_5\) it is \(1\bmod3\) if the attachment
raises the index: if \(i=3\) the column has denominator
two and cannot raise it; otherwise the inverse
formula gives
\[
         9z_i=\frac{i(6-i)+3M_{ik}}2\equiv1\bmod3,
         \qquad M_{ik}=\min(i,k)(6-\max(i,k)).
\]
The mark is at a single multiplicity-one component
\(k\), or absent, in each fiber.

Thus the chains raising the index must spend at
least nine blowups, by the horizontal equation
modulo three (or the cost of an \(A_8\) alone).
This step uses only the inverse Cartan formula
\((A^{-1})_{ij}=\min(i,j)(n-\max(i,j))/n\) and the
integrality of \(9z\); no classification of the ambient
normalization beyond the stated conic bundle is involved.
The possible combinations are three \(A_2\)'s,
one \(A_2\) and one \(A_5\), or one \(A_8\).
There is then no remaining exceptional block
elsewhere: a single further blowup on a fresh
fiber produces two \((-1)\)'s, and these ordinary
chain fibers already include all their \((-2)\)'s.
Also \(v_J=0\): the minimum attachment sum already
exceeds three in units of ninths, using the inverse
diagonal and integrality (for \(A_8\) integrality
forces \(i=3\) or \(6\)).
Any unattached \(A_8\) supplying index nine on its
own also fails: it leaves just one blowup, so \(J\)
would be isolated with coefficient \(v_J/4\),
not \(1/3\).

None of the attached possibilities gives
\(9\Delta=24\):

- For three \(A_2\)'s the contact contribution on
  each is at most eight; achieving 24 would require
  all three contacts at their attachment vertices,
  which would give attachment sum 24 instead of 12.
- For \(A_2+A_5\), the first contributes at most
  eight. In the \(A_5\) the contact contribution
  \(9z_k\) is at most fifteen: substituting
  \(k=1,2,3,4,5\) in the inverse formula, the only
  larger integral value with \(i\ne3\) is sixteen
  for \(i=k=2\) or \(4\), already too large in the
  attachment sum. Thus the total is at most 23.
- For \(A_8\), take \(i=3\) by reflection.
  The attachment sum 12 gives
  \(\min(3,k)(9-\max(3,k))=6\),
  so \(k=1\) or \(7\). Its contact contribution
  is ten or sixteen, not 24.

As in genus two, apply the [numerical-to-actual Cartier promotion](exceptional_tree_torsion_cartier.md#numerical-to-actual-cartier-promotion) to the reduced rational exceptional tree. This
extends the clean simple-ramification obstruction
to the genus-three **one-vertex conic** lane.
It says nothing about its two-vertex case or the
two generically finite adjoint-map cases.
