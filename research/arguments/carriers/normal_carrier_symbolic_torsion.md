# Normal carriers: class-group torsion, symbolic triples, and local indices

**Scoped correctness review (2026-11-23, combined integration):** independently reconstructed the strengthened Picard-saturation consequences, the K3 order-bound application and the almost-Cartier power extension. Inherited inputs are the earlier normal local-index, symbolic-triple and low-degree exclusion proofs.

## Integration guide: class-group torsion, index bounds, and the mate problem

The [carrier torsion investigation](#2026-10-14-generalization-normal-carrier-torsion) distinguishes Cartier and Weil divisor information on possibly singular normal surfaces. The [symbolic-triple certificate](#2026-10-14-generalization-normal-carrier-symbolic-triple-certificate) adds a specific primitive structure and first torsion divisor; its [filtered comparison](#2026-10-14-generalization-symbolic-triple-torsion-comparison-audit) distinguishes actual Cartier indices and the hypotheses of stronger bounds.

The related [normal-index and socle dossier](normal_index_socle_and_torsion.md#2026-10-14-generalization-normal-index-general-scope) records inequalities that do not presuppose a second equation. The [Rees cycle dossier](../normal-geometry/rees_and_vertical_controls.md) makes clear why a global degree budget alone does not control every filtered defect.

The three proof responsibilities are separate. Global Pic/Cl detection
identifies torsion orders through actual local indices using a connected
cyclic cover. The symbolic-triple arguments compare a pure symbolic
quotient with actual Cartier multiples, without assuming that quotient is
a complete intersection. The ordinary-lattice and filtered-compatibility
arguments use free layers and Frobenius duality on the actual local CI
algebras; their pointwise costs feed the bounded-index exclusions. These
full arguments are retained in their respective sections, rather than
replaced by the neighboring normal-index budget.

A normal carrier's symbolic divisor data is **not** by itself a construction of a set-theoretic complete intersection. The local index, actual homogeneous lifting, and residual-support questions remain distinct.

---

---

<a id="2026-10-14-generalization-normal-carrier-torsion"></a>
## Normal carriers: global torsion is exactly the local index obstruction

Status: **NEW PROVED STRUCTURAL RESULTS AND CONDITIONAL ALL-DEGREE
EXCLUSIONS; independent new-proof audits recorded below.**

Accepted input, not recomputed: the fixed characteristic-zero curve
`C0=[s^4:s^3t:st^3:t^4]` has no integral carrier of degree at most four
with a mate of any positive degree. The
[Cartier-ray theorem](fixed_carrier_descent_and_cartier_models.md)
is also an accepted input for this continuation. No claim is made
that all normal carrier classes have now been excluded.

### 1. Immediate torsion-free class-group exclusion

Let `X subset P^3` be a normal integral surface of degree `a`, containing
`C0`, over an algebraically closed characteristic-zero field. Put

```
g = gcd(a,4),  mu = a/g,  v = 4/g,
Delta_0 = mu[C0] - v[H] in Cl(X).
```

Normality makes the carrier generically regular along `C0`, so a mate
of degree `b` has divisor `m C0` and intersection gives `4m=ab`.
Thus every possible pair is `(m,b)=k(mu,v)`. A mate exists on `X`
if and only if `Delta_0` is torsion; if its exact order is `t`, the
mate degrees on `X` are exactly

```
b = k t v,  k=1,2,3,... .
```

There is no normalization/conductor factor, since `X` is normal.
The effective divisor realizing the first relation gives a section
of `O_X(tv)`, which lifts to an ambient form by the hypersurface
sequence and `H^1(P^3,O(tv-a))=0`.

If `Cl(X)` is torsion-free, then `Delta_0=0`; it gives a mate of
degree `v<=4`. That mate is itself an integral carrier of `C0` only
after passing to an irreducible factor: some factor of its defining
form vanishes on the integral curve, and its degree is at most four.
Its intersection with `X` still has support exactly `C0`, because
the factor's intersection is contained in the full mate's support.
The factor cannot divide the equation of the distinct integral
carrier `X`; hence it gives an STCI presentation with an integral
carrier of degree at most four. This contradicts the accepted input.

**Therefore no normal integral carrier with torsion-free `Cl(X)` can
occur, in any carrier degree.** The same factor argument excludes
any mate of degree at most four, regardless of the degree of `X`.

Every normal survivor must have nonzero torsion `Delta_0`, with

```
t >= 2 if g=1;  t >= 3 if g=2;  t >= 5 if g=4.
```

These are exclusions based on an existing hypothetical mate, not a
claim that a torsion class exists on arbitrary normal hypersurfaces.

### 2. A self-contained rational-ample local detection theorem

The [rational-ample local detection theorem R-0112](../../results/rational_ample_curve_torsion_detection.md) applies to a normal integral projective surface in characteristic zero with a smooth rational prime curve C such that some positive multiple mC is ample Cartier. The order of any torsion Weil class equals the least common multiple of its local class orders on C. It uses a connected cyclic cover and connectedness of the pulled-back ample divisor, not a Picard theorem for the whole surface.

#### Proof by a connected cyclic cover

The [complete cyclic-cover proof](../../results/rational_ample_curve_torsion_detection.md#proof) also retains the prime-to-characteristic qualification. A torsion class Cartier along C must be trivial; applying this to the least common multiple of its local orders yields the order formula.

### 3. Exact index formula on every normal `C0` carrier

Assume a mate on a normal degree-`a` carrier exists. For
`P in C0 intersect Sing(X)`, put

```
r_P = order([C0] in Cl(O_X,P)),
R   = lcm_P r_P,
```

with an empty least common multiple equal to one. These local
Cartier indices are finite, because the mate makes a positive
multiple of `C0` Cartier. The local class of `Delta_0` is
`mu[C0]`, since `H` is Cartier. Consequently its local order is

```
q_P = r_P/gcd(r_P,mu).
```

The theorem of section 2 applies because the hypothetical mate makes
a multiple of `C0` ample. It therefore gives

```
t = lcm_P q_P = R/gcd(R,mu),
b_min = v R/gcd(R,mu).
```

The equality between the least common multiple and the last quotient
follows prime by prime: the valuation is
`max(0,max_P ord_l(r_P)-ord_l(mu))`.

**There is no additional invisible global torsion factor.** The
entire order of the primitive normal-carrier class is detected by
the Cartier indices of the smooth curve at the singular points it
actually meets.

This is a necessary formula under existence of a mate. Finite local
indices alone do **not** prove that `Delta_0` is globally torsion:
its residual Cartier class can still have infinite order. One must
not invert this implication without a separate global relation.

### 4. Cartier-index integrality and new all-degree exclusions

**Stronger literature input (included in the scoped correctness review above).** Hartshorne--Polini, Lemma 7.6, already proves hyperplane saturation for all surfaces in projective three-space in characteristic zero. Česnavičius–Scholze, [*Purity for flat cohomology*, Corollary 7.2.3](https://annals.math.princeton.edu/2024/199-1/p02), prove `Pic(X)/Z[H]` torsion-free for any projective complete intersection of dimension at least two over a field. As `RC0` is Cartier and some multiple is linearly equivalent to a multiple of `H`, it follows that `RC0 ~ (4R/a)H`. Thus `a | 4R`, `mu | R`, `t=R/mu`, `b_min=4R/a`, and `m_min=R`, without a rationality or characteristic restriction on the fixed-carrier Picard argument. See the [strengthened exact theorem](normal_carrier_divisor_geometry.md#3-exact-exponent-and-minimal-mate-once-the-boundary-is-reached). The earlier weaker integrality calculation below is retained as an elementary independent necessary condition; applications of the characteristic-zero quartic exclusion remain characteristic-zero.

The global Cartier index of `C0` is exactly `R`: a Weil divisor on
a normal surface is Cartier if and only if it is Cartier at every
point, and its local classes are already zero at the regular points
and away from its support, where the divisor is locally zero. Hence `R C0` is an actual Cartier divisor.
Under a hypothetical mate, `C0` is numerically `(4/a)H` and

```
C0^2=16/a,
deg(O_X(R C0)|C0) = 16R/a in Z.
```

The latter degree is integral because `O_X(R C0)` is an actual line
bundle restricted to the smooth projective curve. Therefore

```
a divides 16R.
```

This is separate from the torsion order `t` of `Delta_0`. The stronger complete-intersection Picard theorem above shows `mu | R`, so `t=R/mu`; it is not in general equal to the global curve index `R`.

#### Index-dividing-degree exclusion

If every local Cartier index of `C0` divides the carrier degree
`a`, then `R|a=g mu`, hence

```
R/gcd(R,mu) divides g.
```

Under a hypothetical mate, the exact index formula gives
`b_min = (4/g)t <=4`, contradicting section 1. Therefore:

**No normal integral carrier of any degree can admit a mate if all
local Cartier indices of `C0` divide its degree.**

It suffices that the actual indices divide `a`; the full local
class groups need not be finite or have exponent dividing `a`.

#### Ordinary nodes along `C0`

At an ordinary double point in characteristic zero, the completed
surface local ring is `k[[x,y,z]]/(xy-z^2)`, whose class group is
`Z/2`. Thus the local index of any Weil curve divides two. The same
bound holds in the algebraic local ring: if the completed reflexive
module becomes invertible, faithful flat descent makes the original
module invertible. This concerns points on `C0`; singularities
elsewhere do not enter the index formula.

For even `a`, every contributing index divides `2|a`. The preceding
all-degree theorem therefore proves:

**Every even-degree normal carrier whose singular points on `C0`
are ordinary nodes is excluded.** Its singularities away from `C0`
can be arbitrary normal surface singularities.

For odd `a`, `g=1` and `mu` is odd. The exact order divides two.
Before using integrality, its only possible nontrivial torsion order
is two and its first mate degree would be eight. But `R<=2` gives

```
a divides 16R divides 32.
```

No odd `a>=5` divides 32, and the smaller carrier degrees are already
excluded. Combining this with the even-degree argument proves:

**Every normal carrier whose singular points on `C0` are ordinary
nodes is excluded, in every carrier degree and every mate degree.**
Its normal surface singularities away from `C0` remain unrestricted.
This is a new structural closure; it is not a rerun of an old
degree-by-degree nodal certificate.

For several distinct translates on one smooth quadric, only the weighted
sum needs to be Cartier. The [ruling and gradient proof](quadric_rulings_and_nodal_carriers.md)
handles that sum in every degree and allows arbitrary singularities away
from its support.

#### A bounded-index carrier class

More generally, if all local indices divide a fixed integer `L`,
then under a mate

```
t divides L/gcd(L,mu),
b_min <= (4/g) L/gcd(L,mu).
R divides L,  a divides 4R,  hence a divides 4L.
```

Thus a carrier class with bounded local index exponent has both a
uniform mate-degree bound and a **finite list of possible carrier
degrees**. Retain only divisor pairs

```
R|L,  a|4R,  a>=5,
4R/a > 4.
```

Elementary exact divisor arithmetic gives:

| Common bound `L` on local indices | Surviving `(a,R,t,b_min)` |
| --- | --- |
| 2 | none |
| 3 | none |
| 4 | none |
| 6 | none |
| 12 | `(6,12,4,8)` and `(8,12,6,6)` |

For `L=12`, the possible `R` are `1,2,3,4,6,12`. The first five
give no survivor: any carrier degree at least five with first mate
degree greater than four would require `5<=a<R` and `a|4R`.
For `R=12`, these restrictions alone give `a=6,8`. The older,
weaker divisor arithmetic and its independent replay are preserved in
`research/computations/normal_carrier_index_reduction_2026_10_14.py`.
The survivor list is unchanged, but far fewer candidates need testing.

Consequently all normal carrier classes with on-curve local indices
dividing `2`, `3`, `4` or `6` are excluded across all degrees.
For indices dividing 12, all degrees reduce to just the carrier/mate
pairs `(6,8)` and `(8,6)`, with actual global curve index `R=12`.
The first mate degree refers to the minimal mate on that chosen
carrier; no existence of either pair is asserted.

The two rows give the **same unordered defining degree pair `(6,8)`**.
A minimal mate form is integral: if it had a proper irreducible
factor vanishing on the integral curve, that factor would be a mate
on the same carrier of smaller degree, contradicting minimality.
The resulting complete-intersection scheme has generic multiplicity

```
(6*8)/deg(C0)=12
```

along `C0`. Thus the entire normal-carrier class with on-curve
indices dividing 12 collapses to this one degree pair and one
generic multiplicity, retaining the true possibility of simultaneous
singular points and nonprimitive structures. At least one defining
surface has the normality and index hypotheses; normality of the
other defining surface is not inferred.

For context, the detailed primary class-group tables in
Brevik--Nollet, Sections 4.1.1--4.1.3, give exponents two or four for
`D_n`, three for `E6`, two for `E7`, and one for `E8`. Thus all
`D/E` rational-double-point singularities along `C0` have indices
dividing 12 and lie in this two-pair reduction. So do mixtures with
`A1,A2,A3`. Primary source:
[*Local Picard Groups*](https://arxiv.org/pdf/1110.1867).
Use its detailed subsections: the introductory Section 4 summary
contains parity and `E6/E7` assignment errors which the detailed
subsections correct.

#### General integral curves, not just the rational quartic

For any integral degree-e curve on a normal degree-a hypersurface
in P3 over an algebraically closed field, the cited flat-cohomological
theorem removes both the rationality and characteristic restrictions
from the fixed-carrier index formula. If a mate exists, then

```
Delta_0 = (a/g)[C] - (e/g)[H],
t = R/(a/g),  b_min = eR/a,  m_min=R,
a divides e R.
```

Here R is the least common multiple of the actual local Cartier
indices, and g=gcd(a,e). Hence if the actual local indices divide L,
then a divides e L. This is a finite list of possible carrier degrees,
not a proof of a uniform index bound. The local socle theorems and
characteristic-zero low-degree exclusions retain their original scope.

### 5. Primary literature and the Pic/Cl distinction

The stronger arbitrary-characteristic input is Česnavičius–Scholze, Corollary 7.2.3, as stated above. The following earlier characteristic-zero argument supplies an independent torsion-freeness proof for Pic(X), without the stronger hyperplane saturation statement.

The exact literature input inspected for projective hypersurfaces is
SGA 2, Expose XII, Corollary 3.5, printed page 120, PDF page 128 in
the recomposed edition. Applied to the ample hypersurface section
inside the regular threefold `P^3`, it identifies its etale
fundamental group with that of `P^3`. In characteristic zero the
Kummer sequence, and divisibility of the constant units, then give
`Pic(X)[n]=0` for every `n`. Thus **Pic(X) is torsion-free**.
Primary source: [SGA 2](https://wstein.org/sga/circle/SGA2.pdf).

For a normal surface, an elementary localization sequence has kernel
`Pic(X)` in

```
Cl(X) -> product_{P in Sing(X)} Cl(O_X,P).
```

Indeed a Weil class is locally trivial at all singular points
exactly when its reflexive sheaf is everywhere invertible. Hence,
with the preceding Picard theorem, localization is injective on
`Tor Cl(X)`. The class `Delta_0` is already Cartier away from `C0`,
so only singular points on `C0` contribute. This is an independent
standard-input route to the index formula. The relevant class-group
sequence is also present in Hartshorne--Polini, Proposition 2.2(c),
specialized to a normal surface; see
[*Divisors class groups of singular surfaces*](https://arxiv.org/html/1301.3222).

The new rational-ample cyclic proof in section 2 gives a broader
statement without assuming the Picard group of the whole surface
is torsion-free. It also makes the localization mechanism geometric.

Torsion-free `Pic(X)` does **not** mean torsion-free `Cl(X)`. A
Kummer quartic is the quotient of an abelian surface by its sign
involution, with sixteen isolated nodes. The connected double cover
is etale over the smooth locus. Its nontrivial order-two eigensheaf
there gives nonzero order-two torsion in `Pic(X_reg)=Cl(X)`; if the
eigensheaf were trivial, the cover would split, since units on the
smooth locus extend to constants on the normal projective surface.
The quotient description is documented, for example, in the primary
paper
[*Birational Geometry of Blow-ups of Projective Spaces Along Points
and Lines*](https://academic.oup.com/imrn/article/2021/9/6442/5930818).
This is a failure shield for the blanket assertion that normal
hypersurface class groups have no torsion. It does not supply a
counterexample to the accepted `C0` exclusions.

### 6. What the cyclic cover does and does not control

For a hypothetical `Delta_0` of exact order `t`, its cyclic cover is
quasi-etale, connected and must fail to be etale somewhere on `C0`.
Its degree is now determined exactly by the local index formula.
The pullback of the primitive relation becomes trivial:

```
mu pi^*C0 ~ v pi^*H.
```

This yields an upstairs section in degree `v<=4`, but the covering
surface maps to `X` with degree `t` and is not itself an embedded
surface in `P^3`. The accepted low-degree carrier exclusion cannot
be applied directly to this upstairs section. Its norm recovers a
degree-`tv` mate on `X`.

No contradiction follows merely from `K_Y=pi^*K_X`: for `a>=5`,
the covering surface can have ample canonical divisor just as the
base does. Likewise a cover can pull back the rational curve to
several components meeting over singular points. Local class order
is not automatically the ramification index of the normalization
of one curve component. A Riemann--Hurwitz argument must retain
that distinction.

There is also no bound on local index from smoothness of `C0` or
surface multiplicity alone. The local normal hypersurface

```
xy-z^r=0,   C=(x,z)=0
```

has multiplicity two, contains a smooth curve, and that curve's
local divisor class has order `r`. One may see this using the quotient
map `x=u^r,y=v^r,z=uv` from the smooth plane by
`(u,v)->(zeta u,zeta^(-1)v)`: the curve corresponds to the character
of exact order `r`. Its indices are arbitrarily large. This is a
local failure shield, not a constructed global `C0` carrier.

### 7. Remaining actual-index obstruction

The [cyclic-cover proof](../spectral/spectral_pushforward_powers.md#focused-cyclic-cover-and-spectral-power-developments) and [Picard/local-torsion argument](normal_index_socle_and_torsion.md#source-2026-10-14-normal-carrier-picard-local-torsion-primarymd) provide the requisite connectedness and local class-group inputs. Nodal classes and local exponents dividing \(2,3,4,6\) are excluded; exponent \(12\) retains the \((6,8)\) case of generic length \(12\). That case still requires compatibility with **actual** index-three/four contributions, without assuming primitive generators. Higher indices and nonnormal carriers lie outside these conclusions.

---

<a id="2026-10-14-generalization-normal-carrier-symbolic-triple-certificate"></a>
## A symbolic-triple defect certificate for unrestricted normal carriers

Status: **PROVED NEW NECESSARY CARRIER-WIDE CERTIFICATE AND STRONGER
POINTWISE-INDEX/DEGREE BOUND.** The all-index-at-most-four exclusion and
the exact local power-socle formula are accepted inputs; they are not
reverified here. The present result does not exclude all normal C0
carriers or resolve C0's STCI status.

Accepted inputs: `2026-10-14-generalization-index12-filtered-compatibility.md`
for the ordinary-layer and local power-socle theorems; the existing
constant-direction pole obstruction for a first relation and its next
normal layer; the already verified C0 apolar kernels and their absence
of degree-zero/one annihilators; and N_C0^* = O(-7)^2. No old symbolic
calculation or accepted nonvanishing statement is rerun.

### 1. Carrier data and an intrinsic normalized budget

Let X = V(F_a) be a normal integral carrier of C0 in characteristic zero,
and suppose a mate G_b exists. Put n = ab/4. The generic CI algebra is
curvilinear. Let B_1 = O(-ell) be the torsion-free first ordinary normal
layer, equivalently the canonical quotient of N_C0^* by the saturated
first-symbol direction of F. Then ell <= 7. Let A_P be the carrier's
first-symbol vanishing order in that saturated line, and let r_P be
the actual local Cartier index of C0 on X. For a local equation h_P
with divisor r_P C0, write D_P^(r) for the full top-power/socle defect
of W_(r_P) = X/(h_P).

These are intrinsic carrier/curve data. Multiplication of h_P by a unit
does not change its local thickening or D_P^(r). Under the hypothetical
mate, r_P divides n, and the accepted exact local formula is

    D_P^(n) = (n/r_P-1)A_P + (n/r_P)D_P^(r).   (1)

The global degrees satisfy

    A = sum A_P = 4a-14+ell,
    D = sum D_P^(n) = (n-1)ell-4(a+b)+14,
    D+A = n(ell-16/a).

Adding A_P to (1), dividing by n, and summing gives the exact
mate-independent necessary relation

    Q := ell-16/a
       = sum_P (A_P+D_P^(r))/r_P.              (2)

In particular the normalized primitive-index defect is

    sum_P D_P^(r)/r_P
       = ell-16/a - sum_P A_P/r_P >= 0.        (3)

This is one simultaneous weighted budget. It neither replaces all
indices by their maximum nor treats distinct singular points as
independent hypothetical presentations.

### 2. Cartier multiples of length two or three are automatically primitive

There is a new useful general fact. A one-dimensional CI supported on
a smooth curve, finite free of generic rank r <= 3 over R = k[[t]],
with curvilinear generic algebra, is primitive everywhere locally.

Its special fiber is a local Artinian CI of length r. An Artinian CI
of embedding dimension two has both defining orders at least two,
and therefore length at least four. Thus the length-two/three special
fiber is curvilinear. Lift a generator z of its maximal ideal. Nakayama
shows that the relative nilradical J is generated by z; purity gives
J^r = 0. The induced surjection R[z]/(z^r) -> A is a map between finite
free R-modules of rank r and is an isomorphism.

Consequently, for actual indices two or three,

    W_r = R[z]/(z^r),
    D_P^(r) = 0.                              (4)

For r=1 the carrier is smooth at P and the same conclusion holds with
the reduced-curve conventions. Thus positive primitive-index defects
can occur only at actual indices at least four. This fact uses lengths
and a relative algebra argument, not a list of Hilbert profiles.

### 3. The global symbolic triple and its first torsion divisor

Suppose ell = 7. The saturated carrier direction is then constant:
the quotient O(-7)^2 -> O(-7) has constant coefficients. Let m be its
fixed first relation and let

    Z_3 = O_X / I_(C0/X)^(3)

be the global symbolic triple. It is pure of dimension one: the
divisorial symbolic ideal is reflexive on the normal surface and has
depth two, so its quotient has depth one. Its generic length is three,
and its ordinary free first layer is the same saturated O(-7).

Let E be the effective divisor measuring its first ordinary layer
torsion. The first actual initial-relation sheaf is

    K_1(Z_3) = O(-7)(-E) tensor k m.           (5)

Its degree-two relation sheaf has rank two and generic span mV. It is
contained in the saturated constant bundle O(-14) tensor mV by generic
vanishing in the torsion-free ambient quotient. Thus precisely the
hypotheses of the accepted constant-direction relation/pole obstruction
apply: rank K_1 = 1, rank K_2 = 2, constant generic first relation, with
the entire divisor E retained.

The resulting necessary condition is

    h_E h_m = 0 in H1(O(deg E-7)).             (6)

The accepted apolar kernels have no nonzero annihilator of degree zero
or one. Therefore

    deg E >= 2.                               (7)

No lci or Gorenstein assumption is placed on Z_3. Those hypotheses are
needed for the local W_r Frobenius identity used below, not for the
first-relation obstruction. In particular the symbolic triple at an
index-two point is generally not a complete intersection.

### 4. Exact index-two periodicity and comparison at higher indices

At an index-two point choose h with divisor 2C. Normal divisorial
valuations give the exact symbolic periodicity

    I_C^(j+2) = h I_C^(j),
    in particular I_C^(3) = h I_C.             (8)

An ambient lift of h belongs to I_C. Hence h I_C has zero first normal
symbols. The symbolic triple's first relation module is exactly the
carrier image R F_1. Its saturation is the fixed line R m. Therefore

    E_P = length(Rm / R F_1) = A_P,  r_P=2.    (9)

This equality retains the actual first-symbol vanishing order A_P and
all higher carrier complexity. From (4), its length-n defect is also
exactly D_P^(n) = (n/2-1)A_P.

For r_P >= 3, the local Cartier multiple W_r surjects onto Z_3 because
h belongs to I_C^(3). Their first relation modules in the same ambient
conormal module V = R^2 satisfy

    M_r subset M_3 subset V.

Both saturate to the same generic carrier relation line L subset V.
Their first-layer torsion modules are consequently L/M_r and L/M_3,
and the first maps onto the second. The accepted pointwise Frobenius
identity for the actual CI W_r gives

    0 <= E_P <= length T_1(W_r)_P
             <= (r_P/2)D_P^(r).              (10)

This direct quotient-of-relation-modules proof avoids any assumption
that the symbolic triple is lci. At r=3, (4) improves (10) to E_P=0.
At r=1 the carrier is smooth and E_P=0 as well.

Combining (7), (9), and (10) gives the new simultaneous certificate

    2 <= deg E
      <= sum_(r_P=2) A_P
          + (1/2) sum_(r_P>=4) r_P D_P^(r).    (11)

Thus every constant-direction normal carrier must have either index-two
contributions or nonzero full primitive-index socle defects at indices
at least four. Index-three contributions are automatically primitive
and cannot clear this first symbolic-triple obstruction.

If no index-two point occurs, at least one D_P^(r)>0. This is also seen
geometrically: if all the W_r were primitive, the symbolic triple would
be primitive everywhere by saturation, with constant first direction,
contradicting the accepted quadratic obstruction.

### 5. Weighted and parity-sensitive forms

The accepted pointwise Frobenius identity gives

    r_P D_P^(r) = 2 sum_i length T_i(W_r)_P.

Thus positive D_P^(r) is at least one for even r_P, and at least two
for odd r_P. If index two is absent, (3) and (11) force

    sum_P D_P^(r)/r_P
      >= min_(actual r_P>=4)
           { 1/r_P if r_P even; 2/r_P if r_P odd }.  (12)

Equivalently, with k_P = n/r_P,

    sum_P k_P D_P^(r)
      >= min_(actual r_P>=4)
           { k_P if r_P even; 2k_P if r_P odd }.     (13)

The more precise first-torsion comparison is

    sum_(r_P>=4) (2n/r_P^2) E_P
       <= sum_P (n/r_P)D_P^(r).               (14)

For an index bound s and no index-two points, (12) is at least 1/s
when s is even and at least 1/(s-1) when s is odd >=5. If all indices
are odd, it is at least 2/s. The s<=3/no-index-two case is impossible
because all Cartier multiples are primitive by Section 2; it is not
a surviving model with a small positive defect.

These are carrier-wide rational and integral certificates. They retain
each r_P and its full D_P^(r), including high D_n corrections at fixed
index. The actual positive term cannot be manufactured by tangent-only
multiplicity reasoning.

### 6. A stronger all-carrier-degree index bound

Let s >= 3 be a bound on every actual on-curve local index. For ell=7,
put A = 4a-7. From (2),

    Q-A/s
      = sum_P A_P(1/r_P-1/s)
          + sum_P D_P^(r)/r_P.                (15)

If any primitive-index defect is positive, the second sum is at least
1/s. If all such defects vanish, (11) forces
A_2 := sum_(r_P=2)A_P >= 2. Then the first sum is at least

    A_2(1/2-1/s) >= (s-2)/s >= 1/s.

Both cases therefore give

    s(7-16/a) >= 4a-6,
    4a^2-(7s+6)a+16s <= 0.                    (16)

This improves the previous coefficient-seven bound by a full unit,
even when index-two points are present. For ell <= 6, the earlier
accepted slope/index inequality is already stronger: monotonicity in
ell yields

    4a^2-(6s+8)a+16s <= 0.

Subtracting (s-2)a shows that it implies (16) for s>=2. Thus (16)
holds for every hypothetical normal C0 carrier of degree a>=5, with
actual indices bounded by s>=3, regardless of ell or mate degree.

In the constant-direction branch with no index-two point, (12) can
improve (16) further by replacing the one-unit payment with s times
the parity-sensitive lower bound. For all odd indices, for example,

    4a^2-(7s+5)a+16s <= 0.                    (17)

The already accepted s<=4 closure is not reverified here. Equations
(16)--(17) are new structural consequences for larger index classes,
and do not themselves exclude unbounded indices.

### 7. Apolar support constraints, not only a scalar payment

The actual divisor E must satisfy (6), not merely have degree at least
two. The accepted apolar kernel description therefore also gives:

* If deg E=2, the constant direction is an endpoint and E is its
  corresponding doubled endpoint divisor.
* If deg E=3, a mixed direction has its unique divisor
  [0]+[-2theta]+[infinity]; an endpoint has its doubled endpoint plus
  one additional point.

The support of E is, by (9)--(10), contained in index-two points or
higher-index points with positive primitive-index defect. Consequently
small-degree E forces these exceptional points to occupy the specific
apolar support positions, simultaneously. A degree-three mixed model
must pay at three distinct curve points; an endpoint model requires
the appropriate doubled point. These are necessary support constraints,
not existence claims for their embedded higher lifts.

### 8. Scope of the symbolic-triple certificate

The normalized budget applies to normal mate-bearing \(C_0\) carriers. The symbolic-triple obstruction requires constant direction \(\ell=7\); for \(\ell\le6\), the earlier scalar index inequality is stronger. Nonconstant directions, higher-index defects, and the parity-sensitive cases retain the stated hypotheses.

---

<a id="2026-10-14-generalization-symbolic-triple-torsion-comparison-audit"></a>
## Symbolic-triple torsion comparison and arithmetic consequences

Status: **PROVED NEW COMPARISON AND ARITHMETIC CONSEQUENCE, CONDITIONAL
ONLY ON THE EXPLICIT ACCEPTED INPUTS BELOW.**

Accepted inputs, not reverified: the fixed C0 normal/conormal coefficients;
the ordinary curvilinear CI free-layer and pointwise Frobenius theorem;
the local power-socle identity; and the fixed constant-direction pole
obstruction forcing `deg E>=2` for the symbolic triple. This assessment
audits the quotient comparison and its new implications, rather than
assuming the symbolic triple is a complete intersection.

Let X be a normal integral carrier of C0, of degree a, with a mate.
At P let r be the actual local Cartier index of C0. A regular local
function h has divisor rC, and `W_r=O_X/(h)` is a local complete
intersection of generic length r. Set

    Z_3 = O_X / I_C^(3),
    L_1(Z_3) = I_C / (I_C^2 + I_C^(3)),
    E_P = length torsion L_1(Z_3).

The symbolic quotient is pure and has generic length three. Its
first-layer relation line has the common saturated F_1 direction;
in the constant-direction branch ell=7 it is
`K_1=O(-7)(-E)`. None of these statements requires Z_3 to be lci.

### 1. Comparison at r>=3

The valuation description of the symbolic power gives
`(h) subset I_C^(3)` when r>=3, and hence a quotient `W_r -> Z_3`.
Complete along the smooth curve parameter and use `R=k[[t]]`.
Let V be the ambient first conormal module, free of rank two over R.
Write

    M_r = kernel(V -> L_1(W_r)),
    M_3 = kernel(V -> L_1(Z_3)).

Then `M_r subset M_3`. Their generic rank-one relation space is the
same F_1 direction, so their R-saturations equal a common line L in V.
Therefore

    torsion L_1(W_r) = L/M_r,
    torsion L_1(Z_3) = L/M_3,

and the map of torsion modules is surjective. In particular

    E_P <= length T_1(W_r)_P
        <= sum_i length T_i(W_r)_P
        = r D_r,P / 2.                         (1)

The perfect Frobenius pairing is used on the actual complete
intersection W_r. It is never used on Z_3. Thus no hidden lci or
Gorenstein assumption on the symbolic triple enters (1).

### 2. Comparison at r=2 and r=1

For r=2, normality and the height-one valuation description give

    I_C^(3) = h I_C.

Indeed division by h subtracts exactly two units of curve valuation
and no valuation at any other prime. The ambient first symbols of
`h I_C` vanish: both factors lie in the ambient curve ideal. Thus
the only first-symbol relation is the carrier F_1, and

    E_P = A_F,P.                               (2)

For r=1, the smooth curve is Cartier on the normal surface; the
surface is smooth there, so `E_P=A_F,P=0`. This is the accepted
smooth-Cartier case, not a new general primitive hypothesis.

Subsequent strengthening, independently reconstructed by `socle_audit`
and the root: the relative CI W_r is automatically primitive when
r<=3. Its special Artinian CI fiber has length below four, hence cannot
have embedding dimension two; Nakayama then makes the whole finite
free algebra R[z]/(z^r). Thus D_2=D_3=0 and E_P=0 for r=3. The full
proof is recorded in
`2026-10-14-generalization-normal-carrier-symbolic-triple-certificate.md`,
Section 2. In (3)--(4), positive defects may therefore be restricted to
r>=4. The s=3/no-index-two case in (5) is impossible; the displayed
2/3 bound is an earlier necessary conditional inequality, not evidence
for a surviving positive-defect index-three model.

Summing (1)--(2), the accepted fixed-direction obstruction gives

    2 <= deg E
      <= sum_(r=2) A_F,P + (1/2) sum_(r>=3) r D_r,P.       (3)

### 3. Positive defects and parity

If there are no index-two points, (3) forces at least one positive
`D_r,P` with r>=3. The pointwise Frobenius identity implies
`r D_r,P` is even; consequently odd r forces `D_r,P>=2` whenever
positive, while even r forces at least one. Thus

    sum_P D_r,P/r >= min_(actual r>=3) delta_r/r,
    delta_r = 1 for r even, 2 for r odd.         (4)

If only r<=s is known and index two is absent, this minimum can be
bounded uniformly by

    eta_3 = 2/3,
    eta_s = 1/s       for even s>=4,
    eta_s = 1/(s-1)   for odd s>=5.              (5)

With no r>=3 available, (3) already contradicts the absence of
index two. The weaker universal estimate from (4) is `1/s`.

### 4. A one-unit improvement of the normal index bound

Let `A=sum_P A_F,P`, `A_2=sum_(r=2) A_F,P`, and retain the accepted
identity

    Q = ell-16/a = sum_P (A_F,P+D_r,P)/r.

Suppose s>=3 bounds all actual indices and ell=7, so the accepted
constant-direction pole obstruction supplies (3). Then

    Q - A/s >= 1/s.                            (6)

There are two exhaustive cases. If a `D_r,P` is positive, it is an
integer at least one and r<=s, so its contribution is at least `1/s`.
If every `D_r,P=0`, equation (3) forces `A_2>=2`, and

    Q-A/s >= A_2(1/2-1/s)
            >= (s-2)/s >= 1/s.

Thus index-two points do not prevent the weaker improvement (6).
In the ell=7 branch, `A=4a-7`, and therefore

    s(7-16/a) >= 4a-6,
    4a^2-(7s+6)a+16s <= 0.                     (7)

When index two is absent, replace `1/s` in (6) by the sharper
`eta_s` of (5), or use the actual-index minimum in (4).

The integer branch ell<=6 is also compatible with (7). The accepted
original bound and its monotonicity in ell give

    4a^2-(6s+8)a+16s <= 0.

For s>=2 the left side in (7) is smaller by `(s-2)a`, so this implies
(7). Hence, after accepting the fixed-direction pole obstruction,
(7) can be used for all ell<=7 with s>=3. The case s<=2 is already
covered by the accepted bounded-index exclusion, and is not inferred
from the new constant-direction argument.

### 5. Scope

The comparison applies to a pure symbolic triple even if it has
special-point non-lci structure. It uses the actual local index and
full CI defect of W_r; surface multiplicity, first-jet smoothness, or
index lcm does not replace those data. This is a stronger necessary
index/degree inequality, not an exclusion of unrestricted normal
carriers, nonnormal carriers, or all STCI presentations of C0.

---

<a id="2026-10-14-generalization-curvilinear-torsion-and-index12"></a>
## A uniform torsion bound on normal K3 carriers

An established surface classification gives another
all-degree tool when a carrier is a normal K3 surface,
including anticanonical K3 carriers on a Fano threefold.
This is not a new classification. Garbagnati--Penegini--Perego,
[*Singular symplectic surfaces* (2026), §4.2.1,
Lemma 4.10 and Proposition 4.11](https://link.springer.com/article/10.1007/s13366-026-00838-w),
describe the possible nonprimitive exceptional ADE
lattices and their cyclic covers, using Nikulin and
the torus quotient classification. In particular,
the order of an individual divisible exceptional
class is at most eight. Its applicability here is
as follows.

Let \(U\) be an integral normal complex projective
surface with only Du Val singularities whose minimal
resolution \(S\) is K3. Write \(\mathcal E\) for
the integral lattice generated by its exceptional
curves. Since \(\operatorname{Pic}(S)\) is torsion-free,
\[
 \operatorname{Cl}(U)=\operatorname{Pic}(S)/\mathcal E,
 \qquad
 \operatorname{Cl}(U)_{\rm tors}
       =(\mathcal E\otimes\mathbf Q\cap\operatorname{Pic}(S))
         /\mathcal E .
\]
The first equality is proper birational strict
transform of Weil divisors modulo exceptional
divisors; the second is the elementary lattice
saturation identity. The quoted classification
is exactly a classification of these divisible
classes. Hence every torsion class of \(\operatorname{Cl}(U)\)
has order at most eight (not necessarily dividing eight).
An equivalent proof uses the cyclic quasi-etale
cover determined by the torsion class, with minimal
resolution K3 or abelian, and the classification
of cyclic symplectic actions; the latter proof
would need to retain the torus translation/inertia
distinction, so the divisible-class theorem is
the simpler existing result.

For an ample Cartier polarization \(H\) and a smooth
marked prime curve \(\Delta\) which has an actual
mate proportional to \(H\), put
\(a=H^2,e=H\Delta\), \(g=\gcd(a,e)\),
\(\mu=a/g,\ v=e/g\).
The primitive class \(\tau=\mu\Delta-vH\) is torsion
since any actual relation is a positive multiple
of this class. If \(t=\operatorname{ord}\tau\), then
\[
 t\le8,\qquad R=\operatorname{lcm}r_P\mid\mu t,
 \qquad r_P/\gcd(r_P,\mu)\mid t.
\]
These are uniform bounds independent of the
mate degree. If \(H\) has saturated primitive
restriction from the ambient Picard lattice and
the only ambient polarization direction is \(H\),
then \(R=\mu t\) by the same Picard-saturation
argument as in the original hypersurface theorem.
Finiteness of local indices alone is still not
sufficient without numerical equality (or an
actual mate).

For the degree-two image carrier \(U\in|2M|\)
in \(V_5\) with the marked rational quintic,
\(a=10,e=5,\mu=2,v=1\). When \(U\) is globally
normal with only ADE singularities, its minimal
resolution is K3 by adjunction and rationality
of those singularities. The ample Lefschetz
input gives primitive \(M\) in \(\operatorname{Pic}(U)\).
Therefore \(R=2t\le16\), and the smallest
\(V_5\)-mate degree is exactly \(t\le8\).
The Cartier relation lifts by the hypersurface
sequence on \(V_5\):
\(H^1(V_5,\mathcal O((t-2)M))=0\) by Kodaira
vanishing for \(t>0\), since \(K_{V_5}=-2M\).
This compresses image mates, but does **not**
automatically preserve the prescribed order
along the conic \(\Gamma\) needed to lift
back to a sole-support pair in \(\mathbf P^3\).
Do not substitute this global-ADE bound for
the weaker local hypothesis in the
[primitive graph-row obstruction](../residuals/k3_marked_lattice.md#a-k3-marked-lattice-obstruction-to-the-primitive-graph-row):
the rank proof there works even with worse
singularities away from the curve.

The classification input is established; its
applications, including precise polarization
and local-index interpretation, were independently reconstructed in the scoped review above. They extend over
algebraically closed characteristic zero by
descent to complex models, not to arbitrary
characteristic without a new torsion argument.

## Curvilinear ordinary normal layers and local index compatibility

The [full filtered compatibility theorem](#2026-10-14-generalization-index12-filtered-compatibility) proves that the torsion-free ordinary layers are powers of the first free line, while retaining torsion and actual top-socle defects. Its pointwise Frobenius-lattice proof yields \(2\sum_i\operatorname{length}T_{i,P}=nD_{n,P}\); for odd \(n\), every local top-socle multiplicity is even. Neither result silently identifies ordinary powers with the saturated Bănică–Forster filtration. The distinct length-twelve pole and first-symbol calculations follow.

### 3. The forced length-twelve pair

The accepted bounded-index normal-carrier theorem reduces all C0
carriers whose local indices divide12 to the unordered pair(6,8).
At least one carrier is normal, so its generic normal order is one;
the generic algebra of the CI is curvilinear of length12. Its Loewy
index is eleven, and

```
deg D=11ell-42,
sum_i length T_i=6(11ell-42).
```

The conormal quotient of `O(-7)^2` gives ell<=7, and D effective
gives ell>=4. Thus the four initially necessary global alternatives
are

| ell | degree of the first direction 7-ell | deg D | total layer torsion |
|---:|---:|---:|---:|
|4|3|2|12|
|5|2|13|78|
|6|1|24|144|
|7|0|35|210|

These are consequences of one full filtered-algebra theorem, not
independent profile enumeration or assertions of existence.

### 4. Local class index controls poles in the first-symbol ratio

Let F define the normal carrier, and let a point P on C have local
Cartier index r_P dividing n. If r_P<n, choose a regular local
function h with divisor r_P C on the normal carrier. A mate's local
divisor is n C, hence its restriction is

```
G=u h^(n/r_P),  u a unit.
```

Normality proves u is a unit: its divisor and the divisor of its
inverse are zero at all height-one primes. Lift h into the ambient
curve ideal and u into ambient local units. Since n/r_P>=2,

```
G=tilde(u) tilde(h)^(n/r_P)+F H,
G_1=(H|C) F_1.
```

Thus the meromorphic first-symbol ratio G_1/F_1 is regular at P.
Any poles are supported at actual local index n points. This keeps
the precise index rather than substituting surface multiplicity.

For C0, the carrier first symbols are two binary forms of degree
4a-7. Their saturated direction has degree 7-ell, so their common
zero divisor has degree

```
deg A_F=4a-14+ell.
```

If no local index12 occurs, the ratio is regular everywhere. The
joint first-symbol image is then exactly the F_1 image. Hence
`length T_1=deg A_F`. In the ell=4 row this exceeds the *total*
torsion twelve: it is fourteen for a=6 and twenty-two for a=8.
Therefore ell=4 is excluded under the no-local-index12 hypothesis.
The remaining first-direction degrees are at most two.

This covers D/E and A1,A2,A3 mixtures, whose individual indices are
at most four; their common exponent can still be twelve. The full
bounded-index12 class also permits an actual index12 point, which
is explicitly outside this last exclusion.

If P is the pole divisor of the first-symbol ratio, the general
formula is `length T_1=deg A_F-deg P`. Thus the ell=4 row could only
survive with `deg P>=2` on a normal sextic carrier or `deg P>=10`
on a normal octic, all supported at genuine local index12 points.
This is necessary pole accounting, not an exclusion of that stratum.

### 5. Global cancellation without dropping simultaneous singularities

When all local indices are less than12, the ratio is a global
section of `O_C(b-a)`. For a normal octic with a sextic mate,
this line bundle has negative degree, so the mate's first symbol
is identically zero. For a normal sextic with an octic mate, the
ratio is a section of `O_C(2)`; the accepted quadratic restriction
surjectivity gives an ambient quadric Q with that restriction.
Replacing G by G-QF makes its first symbol zero and preserves the
entire defining ideal.

Thus this whole index class can be represented with a normal
order-one carrier and a mate of generic normal order at least two.
The replacement remains nonzero; no common surface component is
introduced. This does not make the structure primitive or assume
the two carriers are simultaneously smooth. At D-type points high
jets remain relevant even when the class index is small.

The next task is compatibility of these torsion and pole budgets
with the actual higher local ideals, especially the index-three
and index-four contributions. No exclusion of the positive rows,
the mixed order-one/thick pair, or the unrestricted STCI problem
is established here. An independent review should check the
pointwise Frobenius-lattice argument before relying on the conclusion.

---

<a id="2026-10-14-generalization-index12-filtered-compatibility"></a>
## Filtered compatibility with local Cartier indices

reconstruction of the root's new Jacobian/index argument.
Status: **PROVED NEW STRUCTURAL THEOREMS AND ALL-DEGREE EXCLUSION FOR
NORMAL C0 CARRIERS WITH ACTUAL ON-CURVE LOCAL INDICES AT MOST FOUR.**
Accepted inputs are the normal-carrier torsion/index reduction in
`2026-10-14-generalization-normal-carrier-torsion.md`, the full socle
duality/budget, the splitting N_C0^* = O(-7)^2, the exclusion of integral
carriers of degree at most four, and P-010's nonzero quadratic obstruction
for every constant first direction. Those inputs were not reverified.
Only the new filtered/index compatibility and its consequences are
proved and audited here. No state file is edited.

### Local power-socle identities

#### 1. Ordinary free layers are powers, even in the presence of torsion

Let Y be a complete-intersection thickening of a smooth integral curve C,
whose generic transverse algebra is curvilinear of length n >= 2. Put

    J = I_C O_Y,
    L_i = J^i/J^(i+1),
    T_i = torsion(L_i),
    B_i = L_i/T_i,
    B = B_1.

Purity gives J^n = 0 everywhere. Every B_i for 0 <= i < n is a line
bundle. The direct sum of the T_i is a graded ideal: the product of a
torsion section with any normal-layer section is torsion. The ordinary
associated graded algebra is generated in degree one, hence so is its
torsion-free graded quotient. Therefore multiplication surjects

    B^i -> B_i.

A surjection between line bundles is an isomorphism. This proves

    B_i = B^i,  including J^(n-1) = B^(n-1).    (1)

This concerns the ordinary J-adic filtration. A saturated BF filtration
is a different filtration and may have nonzero multiplication divisors.
There is no conflict with earlier BF defect calculations.

Write deg B = -ell and J^(n-1) = Soc(Y)(-D), with D effective. The
accepted actual socle line gives

    deg D = (n-1)ell + (2g-2) + e(4-a-b),      (2)

where e = deg C and a,b are the defining hypersurface degrees. The
ordinary Euler-characteristic budget, together with (1), yields

    2 sum_i length T_i = n deg D.              (3)

No primitive hypothesis on Y, torsion-free layer hypothesis, or global
retraction to C is used.

#### 2. The Frobenius identity is pointwise

Complete at P in C and choose a lift t of its curve parameter. The
local algebra A of Y is finite free of rank n over R = k[[t]]. Indeed
normal variables are nilpotent, and Cohen--Macaulay purity makes t a
nonzerodivisor. It is a relative complete intersection, so A^vee =
Hom_R(A,R) is free rank one as an A-module.

Choose z in J whose first symbol generates B locally. Its powers
generate each B_i by (1). Thus

    A_0 = R[z]/(z^n) subset A

is a full lattice. Its induced J-filtration is strict: the least
nonzero z-power in a polynomial has nonzero image in the corresponding
free normal layer. Comparing its graded pieces with L_i gives

    length_R(A/A_0) = sum_i length_R(T_i)_P.    (4)

Choose an A-module generator lambda of A^vee. The multiplication
pairing lambda(xy) is perfect over R. Finite duality identifies the
actual socle Ann_A(J) with R via lambda: explicitly,

    Hom_A(R,A^vee) = Hom_R(R,R) = R.

If s generates the socle, lambda(s) is a unit. Write
z^(n-1) = t^(D_P) u s, u a unit. The Gram matrix on
1,z,...,z^(n-1) is anti-triangular and has determinant a unit times
lambda(z^(n-1))^n. Its valuation is n D_P. The perfect Gram determinant
on an R-basis of A is a unit; passage to a full sublattice doubles its
index in the determinant. Therefore (4) proves the stronger identity

    2 sum_i length_R(T_i)_P = n D_P.           (5)

The independent reconstruction checks both the strict filtration and
the socle identification; no trace pairing on a nonreduced algebra is
mistaken for a perfect pairing.

#### 3. The local normal-index theorem

Work in the complete regular ambient ring

    T = k[[t,x,y]],  I = (x,y),
    S = T/(F),

where S is a normal surface domain and C is the smooth curve defined
by I. Suppose a mate has divisor n C on S. Let r be the actual local
Cartier index of C, so r divides n, and put k = n/r. Choose h in S with
div(h) = r C; normality makes such a rational principal representative
regular. The mate is u h^k for a unit u in S. Units do not change its
ideal, so the two relevant local complete intersections are

    W_r = S/(h),  W_n = S/(h^k).

Let A_F,P denote the vanishing order on C of the carrier's first normal
symbol after saturating its rank-one direction. In local normal
coordinates one may write

    F_1 = t^(A_F,P) u_0 y,  u_0 a unit,         (6)

with z = x generating the free first normal quotient. For r >= 2,
W_r and W_n have the same free first-normal quotient: their generic
kernel is the direction of F_1, and taking the torsion-free quotient
saturates that same rank-one direction. Thus this z works for both.

Let D_r,P and D_n,P be their actual top-power/socle defects. The exact
compatibility theorem is

    D_n,P = (k-1) A_F,P + k D_r,P.             (7)

Its proof retains the full embedded algebra, not only the tangent cone.

##### 3.1 Normality gives the colon comparison

For the ideal I in S,

    (h^k : I) = h^(k-1)(h : I).               (8)

To check the nontrivial inclusion, if c I is contained in (h^k), choose
a normal parameter z whose valuation at C is one. Then val_C(c) >=
kr-1. The rational function c/h^(k-1) has C-valuation at least r-1,
and nonnegative valuation at every other height-one prime, because
h has divisor only r C. It is regular by normality. Dividing the
containment by h^(k-1) gives its membership in (h:I).

Modulo h^k, (8) gives the isomorphism of actual socle lines

    Soc(W_n) = h^(k-1) Soc(W_r).              (9)

Also

    w = z^r/h in Frac(S)

is regular: z has C-valuation one, and the divisor of z has only
nonnegative coefficients at other primes. Its restriction to C is
generically nonzero. Writing v = ord_C,P(w), one obtains from
z^(n-1) = h^(k-1) w^(k-1) z^(r-1) and (9)

    D_n,P = D_r,P + (k-1)v.                   (10)

##### 3.2 The relative Jacobian is an actual socle generator

The key standard input is the formal Artinian CI Jacobian theorem:
over a field of characteristic zero, the determinant of the defining
Jacobian generates the socle. A primary formulation, valid more
generally when the characteristic does not divide the length, is
Eisenbud--Ulrich, *Duality and socle generators for residual
intersections*, [Theorem 8.5, PDF pages 50--51](https://arxiv.org/pdf/1309.2050).
This applies to nonhomogeneous formal CI equations, not just graded
ones.

Here W_r is finite free of rank r over R: its generic transverse length
is r and it is a pure one-dimensional CI. Let

    j_r = det(partial(F,h)/partial(z,y)).

Generically j_r belongs to the socle by the standard theorem; purity
therefore shows j_r I = 0 globally. Its reduction modulo t is the
Jacobian of the length-r Artinian CI fiber, and generates that fiber's
socle in characteristic zero.

The actual socle is base-change-compatible in this situation. An
A-module generator of Hom_R(A,R) identifies Hom_A(R,A) with R;
after reduction modulo t it identifies the reduced line with
Hom_(A/tA)(k,A/tA), since the augmentation dual is the socle of the
dual algebra. Consequently j_r generates the actual R-socle by
Nakayama. This is the needed global-over-R justification; being a
generic socle generator alone would not suffice.

##### 3.3 Differentiation identifies the extra defect

In S the exact identity z^r = h w holds. Lift it to T, differentiate
with respect to z,y, wedge with dF, and reduce modulo (F,h). The term
h dw vanishes, and terms from the lifted multiple of F disappear.
One obtains in the actual socle of W_r

    w j_r = r z^(r-1) det(partial(F,z)/partial(z,y)).

The top power z^(r-1) is annihilated by I. Thus the last factor reduces
to its restriction on C, which is a unit times t^(A_F,P) by (6).
Since j_r generates the socle and z^(r-1) generates its top-power
subline, this proves

    ord_C,P(w) = A_F,P + D_r,P.                (11)

Combining (10) and (11) proves (7).

If r=1, then C is Cartier on the normal hypersurface and is smooth.
The hypersurface is smooth at P: a principal quotient by C is a regular
one-dimensional local ring, so the ambient surface has embedding
dimension at most two and is regular. Thus A_F,P = D_r,P = 0, and
(7) remains valid with the evident conventions.

The class index r does not bound A_F,P or D_r,P. For example index-four
D_n singularities may have large higher corrections. Formula (7)
charges those corrections rather than suppressing them.

### Normality is unnecessary: the actual almost-Cartier power theorem

**Status: extension of the reviewed power--socle and symbolic-triple
proofs, independently reconstructed at the scope above.** Let \(S\) be an
integral hypersurface in a smooth threefold, over an algebraically
closed field of characteristic zero, and \(C\subset S\) a smooth
curve such that \(S\) is regular at its generic point. Suppose
\(rC\) is an effective Cartier divisor locally at \(P\in C\),
where \(r\) is the order of the **downstairs almost-Cartier class**
of \(C\) at \(P\). No normality of \(S\) is assumed.

All the local formulas (7)--(11) above continue to hold for any
actual Cartier multiple \(n=kr\). The only two uses of normality in
their proof were extension of \(c/h^{k-1}\) and \(z^r/h\), where
\(h\) defines \(rC\) and \(z\) generates the free first-conormal
direction. Work first in the algebraic local ring of the integral
hypersurface, which is \(S_2\). At its height-one prime \(C\) the
local ring is a DVR, so exactly the same valuation comparisons
give regularity of these fractions. At every other height-one
prime, **\(h\) is a unit**, because its actual Cartier divisor
has support only \(C\). Thus both fractions are regular at every
height-one prime, hence in the local ring by \(S_2\).
This is the same Hartogs argument for rational sections used in
[Hartshorne, *Generalized Divisors and Biliaison*](https://arxiv.org/abs/math/0301162)
and the [fixed-carrier mate lattice](../torus/fixed_surface_restriction_lifts.md#comparing-multiplicities-on-one-fixed-carrier).
The local Cartier equation for \(nC\) is a unit times \(h^k\), by
equality of actual Cartier divisors (or the same argument for the
ratio in both directions). The algebraic fraction identities can
now be completed; no assumption that an arbitrary nonnormal
completion is a normal domain is needed. The generic-order-one
condition, actual effective Cartier multiples, and purity of
complete intersections supply the same finite free Artin algebras
over the smooth curve parameter. The relative Jacobian and
Frobenius arguments of §§3.2--3.3 therefore apply unchanged.
For index one, the effective Cartier divisor is the reduced
smooth curve: it is pure, generically reduced, hence reduced.
A regular quotient by a principal ideal forces the surface to
be regular at \(P\), as before.

The symbolic powers needed for the triple argument are now defined
intrinsically by contraction from the DVR at \(C\):
\[
 I_C^{(j)}=\mathcal O_S\cap I_{C,\eta}^{\,j}.
\]
They are primary to the curve, so their quotients are pure of
dimension one. In the index-two case, \(I_C^{(j+2)}=hI_C^{(j)}\)
by exactly the same \(S_2\) fraction-extension test, because
\(h\) is a unit at other height-one primes. At index \(r\ge3\),
the quotient from the actual local Cartier multiple \(W_r\)
to the symbolic triple still exists; its first relation module
and Frobenius-lattice comparison are unchanged. If \(W_r\) is
primitive, the symbolic quotient of length \(j\le r\) is its
saturated quotient (both ideals agree generically, and the
monogenic quotient is already pure). This justifies the
argument without identifying symbolic powers with ordinary
powers or presupposing normality.

Consequently the complete
[symbolic-triple certificate](#a-symbolic-triple-defect-certificate-for-unrestricted-normal-carriers),
including its first-layer apolar condition, parity bounds and
one-unit improved slope (7) of the later comparison, applies to
every generically regular carrier of \(C_0\) with finite actual
downstairs local almost-Cartier indices and a mate, with precisely
the same formulas. The local arguments are characteristic zero
here; the flat Lefschetz Picard theorem alone does not extend
the relative Jacobian identities to wild indices.

**All-degree consequence, not just an extension of the formula.**
The [almost-Cartier minimum-mate formula AC3](fixed_carrier_descent_and_cartier_models.md#the-normalized-hodge-matrix-and-downstairs-almost-cartier-indices)
gives \(a\mid4R,\ b_{\min}=4R/a,\ m_{\min}=R\). If every local
almost-Cartier index is at most four, then \(R\mid12\).
The accepted quartic theorem excludes \(a\le4\) and
\(b_{\min}\le4\). Thus \(5\le a<R\), \(a\mid4R\), so the only
ordered carrier/mate possibilities are \((6,8),(8,6)\), \(R=12\).
The proof in §§5--6 below then excludes both with no change:
the octic slack is negative; the sextic slack forces the
constant-direction primitive symbolic triple, which is
impossible for the fixed embedding. All of its normality
uses have just been replaced. Therefore

> No integral characteristic-zero carrier, normal or nonnormal,
> generically regular along the fixed rational quartic and with
> all actual local **almost-Cartier** indices at most four, can
> admit a mate of any degree.

In particular the slope bound
\(4a^2-(7s+6)a+16s\le0\) for \(s\ge3\), the full intrinsic
local defect budget, and the low-index exclusion transfer
to this substantially larger class. They cannot be applied
to the indices on the normalization alone, nor when the
carrier is singular at the generic point of \(C\). The
independently reviewed normal statements below are retained;
the extension, including actual Cartier support and the symbolic primary
quotients, is covered by the scoped independent reconstruction above.

### Bounded index exclusion

#### 4. A pointwise index bound gives a linear carrier-degree bound

For C0 let F have degree a, let the mate have degree b, and put
n = ab/4. A normal carrier makes the generic CI algebra curvilinear.
The ordinary first free layer is O(-ell), with ell <= 7. Equations
(1)--(2) give

    deg D = (n-1)ell - 4(a+b) + 14,
    deg A_F = 4a - 14 + ell,
    deg D + deg A_F = n(ell-16/a).             (12)

Let s be an upper bound on the actual local Cartier indices of C0
at points on F. Since k = n/r >= n/s, summing (7) gives

    deg D >= (n/s-1) deg A_F,
    s(ell-16/a) >= 4a-14+ell.                  (13)

For a >= 5, the right side is positive under a hypothetical mate;
therefore ell-16/a > 0. The ratio

    (4a-14+ell)/(ell-16/a)

decreases in ell because its derivative has numerator
14-4a-16/a < 0. Using ell <= 7 in (13) yields the uniform bound

    s >= (4a-7)/(7-16/a),
    4a^2-(7s+7)a+16s <= 0.                    (14)

Thus a pointwise bound on actual curve indices bounds carrier degree
linearly; it is stronger than merely bounding the least common multiple
of many indices and using a | 16R. It imposes no bound on the number of
singular points or their D_n higher-jet complexity.

For s <= 4, (14) forces integer a <= 6. Accepted low-degree exclusions
leave only a=5,6. The actual indices divide12, hence the accepted
Cartier integrality gives a | 192 and eliminates a=5. The [exact index theorem R-0113](../../results/normal_carrier_hodge_and_exact_index.md#exact-mate-degree) then gives the minimal degree pair (a,b)=(6,8),
with R=12 and n=12. Equivalently one can use the accepted index12
reduction first and apply the sharper local formula below.

For a smooth rational degree-e curve with balanced normal bundle
O(2e-1)^2, put lambda = 2e-1. The same proof gives

    deg A_F = ea-2lambda+ell,
    deg D + deg A_F = n(ell-e^2/a),
    s >= (ea-lambda)/(lambda-e^2/a),           (15)

when deg A_F > 0 and the denominator is positive. These conditions are
forced by the preceding inequality for a genuinely non-Cartier carrier
point. The ratio decreases in ell when
ea+e^2/a >= 2lambda; this holds for integer e,a in the balanced rational
setting (strictly for e>=3 by AM--GM). Degenerate smooth line cases
with zero numerator and denominator are outside the non-Cartier
application. The characteristic-zero Jacobian hypothesis remains in
force.

#### 5. Closing the entire actual-index-at-most-four class

Apply the accepted index12 reduction: a minimal mate yields the same
unordered pair (6,8), length12. The other defining surface is not
assumed normal. The four initially possible first-layer slopes are

    ell = 4,5,6,7,
    deg D = 2,13,24,35.

At every point with local index at most four, k = 12/r >= 3. Formula
(7) gives D_P >= 2 A_F,P. For a normal octic,

    deg D - 2 deg A_F = 9ell-78 < 0

for every ell <= 7. Hence the normal octic carrier is impossible.

For a normal sextic,

    deg D - 2 deg A_F = 9ell-62.

Effectivity forces ell=7, deg D=35, deg A_F=17, with total slack one.
Pointwise the exact slack is

    D_P - 2 A_F,P = (k-3)A_F,P + k D_r,P.      (16)

An index-two point has k=6 and A_F,P >= 1, costing at least three; it
is impossible. An index-three point has k=4 and costs
A_F,P+4D_r,P. An index-four point has k=3 and costs 3D_r,P.
Since R=12 requires an index-three and an index-four contribution,
the total slack one forces

    D_r,P = 0 at every index-three/four point,
    sum_(r=3) A_F,P = 1,
    no index-two points.                      (17)

In particular there is exactly one index-three point with first-symbol
vanishing order one. Simultaneous index-four points are all retained;
their total first-symbol vanishing order is sixteen. No classification
or independent bound on their higher local jets has been used.

#### 6. Primitive symbolic triple contradiction

For each index-three/four point, (5) applied to W_r and (17) give zero
ordinary layer torsion. The R[z]/(z^r) lattice is therefore the entire
algebra:

    W_r = R[z]/(z^r).

For j <= r, the image of the symbolic ideal I_(C/X)^(j) is (z^j) in
this algebra. To check this without assuming a primitive hypothesis,
the two ideals agree after inverting t by their C-valuations. The
quotient R[z]/(z^j) is R-torsion-free, so the ordinary ideal (z^j) is
already saturated and equality descends. Consequently the symbolic
triple is locally R[z]/(z^3) at every index-three/four point.

At all remaining points the curve has index one, and the carrier is
smooth by the argument in Section 3; its symbolic triple is likewise
primitive. Thus the global symbolic triple defined by O_X(-3C) is an
embedded primitive triple everywhere along C0. This is a conclusion
from the full filtered compatibility, not an imposed primitive-pair
assumption.

Its free first conormal quotient is the same saturated carrier
direction as B_1 of the length-twelve thickening, namely O(-7).
The map O(-7)^2 -> O(-7) has constant coefficients on P1, so its first
initial relation is a fixed linear form m. Primitivity makes the next
relation space exactly mV. The accepted P-010 quadratic obstruction
for this constant embedded primitive triple is nonzero in every
direction. This is a contradiction.

Therefore:

**No normal integral carrier of C0 in characteristic zero can admit a
mate if every actual local Cartier index of C0 at points of that carrier
is at most four. This is an all-carrier-degree and all-mate-degree
exclusion.**

It includes arbitrary simultaneous D/E rational-double-point
singularities and A1,A2,A3 mixtures along C0, using the accepted class
index bounds. Singularities away from C0 are irrelevant. No normality
of the other defining hypersurface, primitive initial presentation, or
D_n complexity bound is required.

### 7. What survives

The complete class with indices dividing12 still permits actual
index-six or index-twelve points. Those points have k=2 or k=1 in
the length-twelve formula and are not closed by Section 5. In
particular an index-twelve point can support a pole in the first-symbol
ratio and evade the stronger first-layer comparison. The local theorem
now gives the exact simultaneous system

    D_P = (12/r_P-1)A_F,P + (12/r_P)D_(r_P),P,
    2 sum_i length(T_i)_P = 12D_P,
    sum_P D_P = 11ell-42,
    sum_P A_F,P = 4a-14+ell,
    ell in {4,5,6,7},
    lcm_P r_P = 12.

These equations retain all higher primitive-index socle defects and
simultaneous support points. They do not claim that any remaining
system lifts to a global pair or that C0 is non-STCI. The unrestricted
normal, nonnormal, and entirely thick branches remain open.


## Recovering the downstairs index from the entire symbolic multiplication flag

**Status (2026-12-04): proposed deduction, not independently reviewed.**
The actual almost-Cartier power theorem above already works on nonnormal
carriers regular at the generic point of the support. Its top-power
identity is not an open problem. The point here is to recover the actual
local index from *one* existing thickening's saturated multiplication
profile rather than assume the index as an input. The underlying divisor
algebra is the S2 generalized-divisor theory of
[Hartshorne, *Generalized Divisors and Biliaison*, §2](https://arxiv.org/abs/math/0301162);
the complementary pairings are the quasiprimitive case of
[Manolache, *Gorenstein multiple structures on smooth algebraic varieties*,
§2, theorem and Remark 2](https://arxiv.org/abs/0706.2204).
The ordinary-versus-saturated defect comparison is a different question
from the filtered-equation defect R-0030.

### An exact complementary-product criterion

Let \(S=\mathcal O_{X,P}\) be an integral hypersurface surface local
ring, \(C\) a smooth curve through \(P\), \(\mathfrak p\) its prime, and
\(S_{\mathfrak p}\) regular. Suppose \(nC\) is an actual effective
Cartier divisor with equation \(h\), \(n\ge2\). Put
\[
 I_i=S\cap\mathfrak p^iS_{\mathfrak p},\quad I_0=S,\quad
 E_i=I_i/I_{i+1},\quad L=E_1.
\]
These are symbolic ideals on the actual downstairs carrier, not on
its normalization. The quotients \(S/I_i\) are pure because \(I_i\)
is primary; \(E_i\) is a free rank-one \(S/\mathfrak p\)-module
because it is a torsion-free subsheaf of \(S/I_{i+1}\) supported on the
smooth curve. Multiplication gives \(E_i=L^i(D_i)\) through its actual
nonzero map from \(L^i\); put \(d_i=\operatorname{mult}_P D_i\) and
\(d_0=d_1=0\). The saturated flag of \(W_n=V(h)\) gives precisely
these \(E_i\) for \(0\le i<n\). The additional layer \(E_n\) is on
the carrier itself.

Let \(r\) be the actual local almost-Cartier index; \(r\mid n\).
Then for \(0\le j\le n\),
\[
 r\mid j\quad\Longleftrightarrow\quad
 E_j\otimes E_{n-j}\longrightarrow E_n\text{ is an isomorphism}
 \quad\Longleftrightarrow\quad d_j+d_{n-j}=d_n.       \tag{IX1}
\]
To prove this, \(I_n=(h)\) by purity of the Cartier divisor and
agreement at the generic point. S2 extension from height one gives
\(I_{n+1}=h\mathfrak p\), just as in the existing nonnormal power
theorem. If the product map is surjective, then
\(I_jI_{n-j}+h\mathfrak p=hS\); Nakayama gives
\(I_jI_{n-j}=hS\). Thus \(I_j\) is an invertible fractional ideal
with inverse \(h^{-1}I_{n-j}\); over the local ring it is principal.
Conversely, if \(I_j=(f)\), its actual divisor is \(jC\), so
\(fI_{n-j}=I_n\) by the same S2 argument and multiplication on
the layers is onto. Finally the length of the product cokernel is
\(d_n-d_j-d_{n-j}\) by associativity of the three maps from powers
of \(L\). This proves IX1, including \(j=0,n\).
The index criterion itself requires no characteristic-zero Jacobian
theorem.

### Reading the index directly from a length-n lci thickening

Assume characteristic zero for the following use of the existing
relative Jacobian identity. Let \(A=A_{F,P}\) denote the vanishing
order of the first normal symbol of the carrier after saturating its
direction. The saturated top defect \(d_{n-1}\) is the ordinary
top-power/socle defect \(D_{n,P}\) in the earlier power theorem.
Choose an ambient normal parameter \(z\) lifting a generator of
\(L\). Because \(I_n=(h)\), \(E_n\) has generator \(h\), and
\(d_n=\operatorname{ord}_P((z^n/h)|_C)\). The previously proved
relative Jacobian computation (11), now for the actual length \(n\),
gives
\[
 d_n=A+d_{n-1}.
\]
Perfect complementary saturated multiplication for \(W_n\) gives
\(d_i+d_{n-1-i}=d_{n-1}\) for \(0\le i<n\).
This is precisely the quasiprimitive Gorenstein duality, not the
rank-two generic binary CI hypothesis of R-0092. Consequently IX1
can be rewritten using only the saturated layers of \(W_n\) and the
actual first symbol of the carrier:
\[
 \boxed{r\mid j\quad\Longleftrightarrow\quad d_j-d_{j-1}=A}
 \qquad(1\le j\le n).                              \tag{IX2}
\]
Here the final increment is defined using the displayed expression
for \(d_n\), and so equals \(A\). Each increment lies between 0 and
\(A\): the lower bound comes from multiplication by \(L\), the
upper from the effective complementary-product defect in IX1.
If \(A=0\), the carrier is smooth at \(P\), and \(r=1\).
Otherwise the first increment attaining \(A\) is the exact index.
The full sequence of increments is periodic with period \(r\) by
\(I_{i+r}=h_rI_i\) for a generator \(h_r\) of the actual
Cartier ideal \(I_r\): the resulting isomorphisms of symbolic layers
give \(d_{i+r}=d_i+d_r\). Summation recovers the existing formula
\(D_{n,P}=(n/r-1)A+(n/r)D_{r,P}\); the new use is the converse
detection of \(r\) from the individual steps.

No assumption on normalization, conductor invertibility, or singularities
away from C enters this argument. It does not compute the saturated
layers of a hypothetical STCI, and is not a new degree exclusion.
If the carrier is singular at the generic point of C, the rank-one
DVR symbolic flag and actual almost-Cartier index used here need not
exist. In that sector the full primary ideals and generic conductor
membership must replace the single symbolic valuation; IX1--IX2 are
not asserted there.
