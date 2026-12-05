# Cartier indices and first-symbol pencil ramification

**Reviewed Cartier-index divisibility (R-0136).** Actual Cartier equations on normal general and possibly nonnormal special fibers, with smooth normalized mark. The divisibility conclusion is independent of the surface degree.

Source: [commit-pinned frontier proof](https://github.com/markluxton1/STCI/blob/5709f6a6e7d8ac1661ddff16b124b95905780d27/research/investigations/translated-cycle-frontier/sextic-pencils.md). The original proof and unresolved cases are retained. See the [PR #214 independent review](https://github.com/markluxton1/STCI/pull/214#pullrequestreview-6200821431) and the linked Result records for the exact reconstructed proof scopes.

### Cartier indices on a nonnormal fiber constrain the reduced pencil ramification

There is a local divisibility test which applies even when
the special member is nonnormal. Suppose a normal general
carrier has marked local Cartier index \(s\mid m\), and
one writes its actual special pencil member as
\[
                  H=u^{m/s}+AF ,
\]
up to a unit, where \(u\) cuts \(sC\) on the normal
carrier \(F=0\), and \(F\) cuts \(mC\) on \(H=0\).
Use the [fixed \(A_2,A_5\) presentation](sextic_pencil_ramification.md#ramification-at-a-fixed-index-three-point-also-costs-extra)
at a fixed index-three point. At a [clean primitive point](sextic_pencil_ramification.md#a-collision-at-a-primitive-point-adds-negative-directions),
take \(s=1\) and \(u=v\) in that presentation. Let the normalized
mark on the special member have local Cartier index
\(r\mid m\) over the point considered. Write \(w\)
for a function cutting \(rC\) on the normalization.
Assume the smooth unique reduced inverse mark maps isomorphically to the original mark and the normalized pullback of \(F\) cuts exactly \(mC\). These hypotheses hold in the reduced first-symbol pencil applications with \(s<m\): \(u\) vanishes on the mark, the term \(u^{m/s}\) has zero first symbol, and \(A|_C\) is generically nonzero, so the special member is regular generically along the mark. The actual mate then has precisely the stated inverse Cartier support. When \(s=m\) the divisibility conclusion is tautological. If \(e=\operatorname{ord}_P(A|_C)\) is finite (the order
on the smooth marked curve, hence the local degree of
the reduced first-symbol pencil in these presentations),
then
\[
                       \frac{m}{\operatorname{lcm}(r,s)}
                                 \ \bigm|\ e .
\]
Indeed the normalized \(F\) is \(w^{m/r}\) times a unit.
The relation \(u^{m/s}=-AF\) has \(A\) nonzero at the
generic point of the mark, so \(u\) has order \(s\) there.
Let \(g=\gcd(r,s)\). On the normal special fiber
\(u^{r/g}/w^{s/g}\) is regular: the two orders along
the marked prime cancel, and the denominator has no
other local divisor. Raising this quotient to
\(m/\operatorname{lcm}(r,s)\) gives \(A\) times a unit.
Restrict to the smooth mark and compare orders.
This uses the actual Cartier equations and their units;
numerical indices of an arbitrarily chosen limit
surface would not imply the divisibility.

In the [genus-one sextic normalization](normalization_sectional_genus_adjunction.md#normalized-sectional-genus-one-for-a-sextic) \(r=1\) away
from its unique on-mark \(A_2\), and \(r=3\) there.
At a clean point \(s=1\), so \(e\le8\) forces it to be
at that \(A_2\) and \(e=3\) or \(6\). Thus no genus-one
nonnormal member can absorb a clean simple ramification
point (\(e=2\)), or a clean collision at a smooth
point of the normalization. At an original fixed
\(A_2\) or \(A_5\) we have \(s=3\), so the genus-one
nonnormal member again requires \(3\mid e\), regardless
of which point on the normalization it hits. In
particular the unramified fixed collision cannot
specialize to a genus-one nonnormal member. These
are restrictions on *where* low-genus fibers can
carry the ramification, not an exclusion of higher
genus nonnormal members or of the marked fixed
\(A_8\) case.
