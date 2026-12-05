# Exact power semigroup on a fully supported normalization ray

See the [related proof context](fixed_carrier_descent_and_cartier_models.md).

**Status (2026-12-04): elementary refinement of R-0003, not independently
reviewed.** The all-degree existence criterion and the common conductor
power bound in [§4](fixed_carrier_descent_and_cartier_models.md#4-an-exact-fixed-carrier-criterion-including-thick-support) and [§5](fixed_carrier_descent_and_cartier_models.md#5-finite-lattice-reduction-rather-than-separate-mate-degrees) already treat generically singular carriers. The
following makes their exact power sets explicit, rather than importing
the minimum-index formula of the generically regular case.
The underlying descent framework is
[Ferrand, *Conducteur, descente et pincement*](https://www.numdam.org/articles/10.24033/bsmf.2455/)
and the actual conductor membership and purity in R-0003 and R-0110.
The cofinite additive monoid terminology is standard numerical semigroup
theory (Rosales–García-Sánchez,
[*Numerical Semigroups*](https://doi.org/10.1007/978-1-4419-0160-6)).

In the setting of [§4](fixed_carrier_descent_and_cartier_models.md#4-an-exact-fixed-carrier-criterion-including-thick-support), let \(v=(n_1,\ldots,n_s,d)\in\Lambda\)
be positive on every inverse branch of \(C\), and \(Q\) its
regular section upstairs. Fix this normalization relation; no
generic regularity along \(C\) is assumed. Work in characteristic
zero for the off-support logarithmic test. If any off-\(C\)
generic conductor unit class of \(Q\) has infinite order, no
positive power of \(Q\) descends. By the exact unit quotient and
logarithmic certificate in
[conductor algebra §8](conductor_descent_algebra.md#8-full-unit-quotient-and-its-canonical-torsion-lift),
this happens either because its reduced phase is nontorsion or
because its torsion reduced phase has nonzero additive logarithmic
defect. No change of the power can repair either obstruction.

Otherwise let \(e\) be the least common multiple of the exact
off-\(C\) conductor orders (use \(e=1\) if there are none).
By R-0109 these are exactly the reduced orders once eventual full
descent is known. Every descending positive exponent is divisible
by \(e\); every multiple passes the full off-support tests.

If \(C\) itself is a generic conductor component, write
\(A_C\subset B_C\) for its full Artinian conductor rings and \(q\)
for the class of \(Q\) in \(B_C\), in a pulled-back local frame.
It is nilpotent since \(Q\) vanishes on every inverse branch.
Define
\[
 \mathcal S_{Q,e}=\{j\in\mathbb Z_{\ge0}:q^{ej}\in A_C\}.
 \tag{PS1}
\]
Use \(\mathcal S_{Q,e}=\mathbb Z_{\ge0}\) if \(C\) is not
a generic conductor component. This is an additive monoid,
independent of the local frame. If \(\kappa\) is the nilpotence
index of \(q\) (the least positive integer with \(q^\kappa=0\)),
then every \(j\ge\lceil\kappa/e\rceil\) belongs to \(\mathcal S_{Q,e}\).
The valuation formula in [§5](fixed_carrier_descent_and_cartier_models.md#5-finite-lattice-reduction-rather-than-separate-mate-degrees) gives
\(\kappa\le\max(1,\max_i\lceil c_i/n_i\rceil)\), with \(c_i\)
the conductor valuations along the inverse branches. Thus
\(\mathcal S_{Q,e}\) is a numerical semigroup, with a finite
exceptional set determined by actual membership in the full
Artinian ring, not just its value semigroup.

By purity of the normalization quotient (R-0110), the exact
global set of descending positive powers on the chosen ray is
\[
 \boxed{\{\,e j:j\in\mathcal S_{Q,e},\ j>0\,\}.}       \tag{PS2}
\]
Their ambient degrees for a hypersurface are \(d e j\),
by the usual hypersurface section lifting. When \(v\) is the
first Cartier relation on its ray, every possible section on
that ray is a scalar power of \(Q\). Hence the least mate degree
*on this ray* is \(de\) times the least positive member of
\(\mathcal S_{Q,e}\), and it can be determined by testing
\(j=1,\ldots,\max(1,\lceil\kappa/e\rceil)\).
The fixed-carrier problem may have other rays, which still
need testing by R-0003.

This separates three mechanisms without assuming normality:

- off-support additive defects or nontorsion reduced phases
  eliminate the entire ray;
- finite off-support phases impose a congruence \(e\mid k\);
- the generic conductor on the prescribed support imposes only
  finitely many gaps among those multiples, and may change the
  first successful exponent.

The existing local cusp control \(k[t^2,t^3]\subset k[t]\), \(Q=t\),
illustrates the last mechanism: the power set is
\(\{0,2,3,4,\ldots\}\), not the positive multiples of its least
member. This is a local control, not a fixed-quartic carrier example.
In particular one must not extrapolate the torsion-order formula or
saturation of the actual exponent monoid to a generically singular
carrier. The unit lemma cannot apply at this nonunit conductor.

PS1–PS2 refine the already established existence and bound in R-0003;
they do not determine any new actual nonzero logarithmic obstruction
for the open quintic or entirely-thick carrier families. The remaining
mathematical work in priority 3 is to identify the off-support
logarithmic class on an actual unresolved family, rather than derive
another abstract descent test. This refinement preserves that target
and permits generically singular supports without treating their
nonunit jets as unit defects.
