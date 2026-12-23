# Actual equation spaces and compatible lifts

The existence problem asks for two homogeneous equations, with proper
intersection and sole reduced support on the fixed embedded curve. Several
useful models first prescribe lower normal data or a section upstairs. The
remaining question is then an image, compatibility, or descent problem. This
note states one elementary lifting lemma and distinguishes its applications
from comparisons that have no proved connecting map.

## A fixed-symbol lifting lemma

Let \(V,S,T\) be finite-dimensional vector spaces over a field, let
\(\sigma:V\to S\) and \(\tau:V\to T\) be linear, and fix a subspace
\(A\subset T\). For \(s\in\operatorname{im}\sigma\), choose any
\(v\in V\) with \(\sigma(v)=s\). Then
\[
\operatorname{ob}(s)=[\tau(v)]\in T/(A+\tau(\ker\sigma))
\]
is well-defined and vanishes if and only if some \(v'\in V\) satisfies
\(\sigma(v')=s\) and \(\tau(v')\in A\). When nonempty, the set of such
lifts is an affine space under \(\ker\sigma\cap\tau^{-1}(A)\).

**Proof.** All lifts of \(s\) are \(v+K\), where \(K=\ker\sigma\).
Their \(\tau\)-values are \(\tau(v)+\tau(K)\). This affine space meets
\(A\) exactly when \(\tau(v)\in A+\tau(K)\). Replacing \(v\) by another
lift does not change the quotient class. The difference of any two successful
lifts belongs to \(K\cap\tau^{-1}(A)\), and adding any member of that
subspace preserves success. \(\square\)

The lemma is about a **fixed** linear source and a **fixed** permissible
correction subspace. If the root, embedding, or correction subspace varies,
one must impose the corresponding incidence and handle rank changes; this
lemma supplies neither flatness nor a uniform quotient bundle automatically.
It also supplies no properness or residual-support test for a pair of forms.

A failed chosen lift gives an obstruction only modulo \(A\). To exclude
**every** lift, one must work modulo \(A+\tau(K)\). A nonzero functional
on \(T/A\) is an all-lifts obstruction only when it annihilates
\(\tau(K)\) as well. This distinction can produce constructions by finding
a correction, or exclusions by proving the larger quotient class nonzero.

## The sextic illustration

In the conditional moving-quadratic-root calculation, the actual degree-six,
normal-order-two source has dimension 23 and its symbol map has rank 22.
The kernel is \(kq^3\). At a fixed nonzero root \(f\), the permissible cubic
corrections form the rank-16 image of multiplication by \(f\) in the
40-dimensional cubic-jet space. The correct varying-lift obstruction therefore
is the affine-target class
\[
[F_{c,3}-\alpha G_0]\in T/(\operatorname{im}\mu_f+k\tau(q^3)).
\]
Here \(\alpha G_0\) is the prescribed cubic target; subtracting it
turns the lifting equation into the linear membership test of the lemma.
Its dimension is 23 on the actual-pair-admissible open \(f(-z/2,1)\not\equiv0\). The only projective root where it is 24 in this bounded coefficient model is \([f]=[(u+zv/2)^2]\), outside that necessary open. The [varying-source proof](../spectral/rank_strata_and_sextic_lifts.md) classifies this rank drop and proves that a compatible actual sextic is unique once the root, multiplier and cubic target are fixed. These are the actual maps of the
[conditional sextic calculation](../carriers/normalization_conductor_phase2_addendum.md),
not dimensions inferred from an abstract conormal bundle.

A nonzero fixed-lift pairing is insufficient unless it kills the \(q^3\)
direction. For the specified seed, that check is completed: the exact row
giving \(-384\) pairs with \((q^3)_3=(u+zv/2)^3\) as
\(3-2(3/2)=0\). It therefore excludes every lift of that fixed seed.
The separate exact free-orbit certificate also includes the free parameter
and excludes its specified chart. The remaining strata, actual mate,
and full support conditions stay separate. This general lemma packages an
existing correction; it is not a new exclusion theorem.

## A constructed source with a global correction obstruction

The [quadric elementary modification](../residuals/quadric_modification_and_global_corrections.md)
supplies an actual rank-two bundle and the complete affine space of lifts of
a specified divisor section. For its nonzero first-cancellation branch, the
required next correction is \(4s^{11}t^{11}\). The image of every allowed
ambient correction is contained in
\[
s^{12}H^0(\mathcal O_{\mathbf P^1}(10))+
t^{12}H^0(\mathcal O_{\mathbf P^1}(10))
\subset H^0(\mathcal O_{\mathbf P^1}(22)).
\]
The middle monomial is absent from this subspace, so the quotient class is
nonzero in characteristic different from two. This is a concrete realization
of an obstruction in an actual source quotient. The complete proof separately
handles failed first cancellation and the zero-cancellation branch to obtain
positive residual degree throughout this source. The construction does not
exhaust all sextic pairs, or all sections of the bundle.

## How the realization problems differ

| Mathematical object already supplied | Remaining actual question | Current mathematical home |
| --- | --- | --- |
| A normal symbol or finite jet | Is it in the image of the prescribed-degree homogeneous source, with all allowable higher lifts? | [Actual equation spaces](global_equation_jets.md#exact-homogeneous-equation-spaces-and-fixed-quadric-restrictions), [normal filtrations](../../frameworks/formal-normal-geometry/normal_filtration_boundaries.md) |
| An abstract lower multiple structure | Does the extension exist for this embedding, and do actual forms generate the required quotient? | [Infinitesimal geometry](../../frameworks/formal-normal-geometry/from_symbols_to_equations.md), [marked deformation](../residuals/marked_deformation_and_absorption.md) |
| A section/divisor on the normalized carrier | Does the section glue through the full conductor, including nilpotents and all inverse branches? | [Carrier descent](../../frameworks/carrier-normalization/carrier_descent.md), [conductor algebra](../carriers/conductor_descent_algebra.md) |
| Componentwise polarized elliptic covers | Do the chosen line-bundle identifications agree at the actual nodes and yield the prescribed projection? | [Elliptic gluing](../carriers/projection_and_elliptic_gluing.md) |
| Affine equations at both ends | Do they define a single compatible homogeneous presentation of the chosen projective thickening? | [Global equations](global_equations_and_constructions.md), [contact and descent](../../frameworks/embedded-torus-quotients/contact_and_global_descent.md) |
| A full local transverse algebra | Is the pair globally proper and does its degree exhaust the intersection cycle? | [Two surfaces](../../frameworks/residual-construction/two_surfaces.md), [Chow and complement criteria](global_equations_and_constructions.md) |

These rows share a pattern of compatibility, but are different mathematical
problems. No theorem here identifies a conductor obstruction with a
normal-filtration defect, a node-gluing class, or an obstruction to lifting
coefficients. An asserted identification would need a map and a proof.

## What calculations measure

An exact matrix rank can measure the image of an actual global linear system;
it is useful only after its domain and specialization argument are established.
A determinant can measure the wedge of actual contact directions, or the Chow
cycle of a proper intersection; these are different determinants. A conductor
unit-power computation measures descent of a particular normalized section,
not existence of the carrier. An exceptional intersection matrix measures
numerical pullback or independent contracted curves; its entries are not
controlled by Cartier index alone.

The [quartic-pair proof](../normal-geometry/quartic_pair_obstruction.md) is a complete example of
calculation becoming geometry: the exact first-symbol fixed divisor determines
local surface equations, direct blowups produce independent exceptional
classes, and the global Hodge/Noether bound gives a contradiction. The
[numerical pullback lemma](../carriers/numerical_surface_pullback.md) explains a different
matrix: integral ideal vanishing versus rational numerical orthogonality.
The shared use of exceptional curves does not make these the same obstruction.

## Filtered relation-lifting interfaces

The characteristic-free fixed-symbol lemma has separate fixed-data restrictions; the sextic source/kernel computation uses characteristic zero. For a regular full initial sequence, the generator filtration is controlled by its actual filtered module, not by two displayed symbols. Lifting a first relation depends on the quadratic normal transition, its multiplicity in the ground field, and the **entire** next relation space. Defect-divisor repair further requires a correction in the image of the global homogeneous source. [R-0033](../../results/constant_first_relation_lifting.md), [one-step boundary lifting](../torus/toric_torsion_and_endpoint_contacts.md#one-step-boundary-repair-and-the-final-gorenstein-obstruction), and [weighted principal-parts repair](../normal-geometry/normal_boundary_weighted_initials.md#normal-boundary-weighted-initials-and-lifting) have different hypotheses; none alone excludes unrestricted STCI.

---

<a id="source-2026-10-13-generalization-thick-equality-extensionmd"></a>
## Uniform generator filtration and strict equality obstruction

The socle-budget and constant-graded-algebra theorem, normal transition, and constant-direction obstruction are inputs. The argument proves necessary structure and a strict quartic equality-boundary obstruction, not an unrestricted STCI exclusion.

## 1. Inputs and scope

Let `C=C0=[s^4:s^3t:st^3:t^4]` in characteristic zero, and suppose

    Y=V(F_a,G_b),  Y_red=C.

The complete intersection has no common surface component. Put
`J=I_C O_Y`, `n=ab/4`, and let `d` be its generic Loewy index. The
accepted theorem in
`2026-10-13-evening-entirely-thick-rees-progress.md` gives

    mu=7d+14-4(a+b),
    n mu=7 Asym+2 Delta,
    Asym>=0, Delta>=0, mu>=0.

Here the quantities retain all normal layers and their special-point
torsion. On `mu=0` the full global associated graded algebra is

    gr_J O_Y = direct_sum_j O_P1(-7j) tensor B_j,
    B=k[x,y]/(f_r,g_s),

where `f_r,g_s` are a homogeneous regular sequence over the ground
field. The normal frame and the graded quotient map have constant
coefficients. The accepted equality identities are

    ab=4rs,  d=r+s-2,  4(a+b)=7(r+s).           (1)

The degrees `r,s` belong to the full initial ideal, rather than merely
to the first symbols of the chosen hypersurface pair. All higher
cancellations remain allowed.

The previously verified P-010 quadratic transition gives the
defect-free primitive-triple obstruction for every constant linear
normal relation `m=U+theta V`:

    h_theta=3(theta^3 z^-5 - theta^2 z^-4/2
                 +theta z^-3/4-z^-2/8)
              in H^1(O_P1(-7)).               (2)

It is nonzero for every finite `theta`. The missing direction has
class `3z^-5`, also nonzero. This is imported from
`2026-10-06-localcoh-constant-direction-apolar.md` and the accepted
constant-direction primitive-multiple-curve frontier. No new verification
of (2) is needed.

The new arguments below use (2) only after constructing and testing the
appropriate obstruction for an arbitrary-degree binary relation.

## 2. The actual generator filtration

Write `I=I_C`, `Q=I_Y` in the ambient smooth threefold, and

    M=Q/IQ,
    F^j M=image(Q intersect I^j -> Q/IQ).

For any full initial ideal `K=in_I(Q)` locally generated by a
homogeneous regular sequence of positive degrees `r,s`, there is a
canonical identification

    gr_F M=K/(S_+K),  S=Sym N_C^*.             (3)

In particular, when `r<s`, the degree-`s` relation bundle is a line
subbundle of the actual generator bundle and the degree-`r` relation
bundle is its quotient. Under the equality model this proves

    0 -> O(-7s)
      -> O(-4a) + O(-4b)
      -> O(-7r) -> 0.                         (4)

For `r=s`, one instead gets `O(-4a)+O(-4b)=O(-7r)^2`.

The complete proof is in the independently derived companion
`2026-10-13-generalization-thick-generator-filtration-audit.md`.
Its essential local step is a finite Koszul cancellation algorithm:
for lifts `f,g` of the regular initial symbols,

    Q intersect I^j
       =I^max(j-r,0) f + I^max(j-s,0) g,
    in_I(IQ)=S_+K.                             (5)

Krull intersection first proves that these local lifts generate the
whole ideal. Every cancellation of their leading terms is a Koszul
syzygy of the regular initial symbols, so it can be removed without
losing the indicated coefficient orders. This proves (5) including
arbitrary higher normal terms.

Thus (4) neither assumes a global change of homogeneous generators nor
assumes that the embedded formal neighborhood splits. Its quotient
coefficients are actual global sections

    alpha in H^0(O(4a-7r)),
    beta  in H^0(O(4b-7r)),

with no common zero. It follows that `7r<=4a,4b<=7s`.
This interval condition alone supplies no contradiction: at `(a,b)=(6,8)`
and `(r,s)=(2,6)`, the exact sequence has numerical form

    0 -> O(-42) -> O(-24)+O(-32) -> O(-14) -> 0.

The crucial additional obstruction comes from the ambient second
formal neighborhood.

## 3. A direction-support theorem for arbitrary binary relations

The following structural statement is independent of `a,b`.

**Binary relation obstruction.** Let a smooth curve have balanced split
conormal `H^-1 tensor V`, with `dim V=2`. Assume an embedded ideal has
full constant initial ideal generated by a homogeneous regular sequence
`f_r,g_s`, where `r<s` and `s>=r+2`. For each constant linear relation
`m in V`, let `h_m in H^1(H^-1)` be the obstruction to a defect-free
primitive triple in that direction. In characteristic zero, every
linear factor of `f_r` must have `h_m=0`.

Here a constant binary relation means compatibility with the natural
map from the symmetric conormal algebra, so that its relation direction
is globally constant after twisting by `H^r`. This hypothesis is
available on the accepted equality boundary.

To prove the statement, choose local normal frames with scalar linear
transition, and let `D` denote the quadratic part of the ambient
transition. Acting on a homogeneous degree-`r` polynomial by the chain
rule gives the degree-`r+1` discrepancy

    D(f_r).

Local higher-order corrections to a lift of `f_r` change this by a
Cech coboundary. A change in the unit used to glue the relation
generator changes it by `f_r` times a linear normal form. Base-coordinate
motion changes the leading scalar transition by the same kind of
multiple and disappears in this quotient. Since `s>=r+2`, the only
degree-`r+1` initial relations are `f_r V`. Consequently existence of
the actual ideal requires vanishing of the class

    [D(f_r)] in
       H^1(H^-1) tensor (Sym^(r+1)V / f_r V).  (6)

This constructs the obstruction for the actual relation; it does not
infer it merely by analogy with the already known linear case.

Now factor `f_r=m^t H_0(m,ell)` with `t>=1`, where
`H_0(0,1)!=0` and `(m,ell)` is a constant basis of `V`. Define a
constant linear functional on degree-`r+1` binary forms by extracting
the coefficient of

    m^(t-1) ell^(r+2-t).

Every form in `f_r V` is divisible by `m^t`; therefore this functional
descends to the quotient in (6). The Leibniz rule gives

    D(f_r)=t m^(t-1) H_0 D(m) + m^t D(H_0).

The second term is annihilated by the functional. In the first term,
the only contribution to the designated coefficient is

    t H_0(0,1) times the coefficient of ell^2 in D(m).

The induced map on cohomology thus sends (6) to

    t H_0(0,1) h_m.                            (7)

In characteristic zero the scalar multiplying `h_m` is nonzero.
Vanishing of (6) implies `h_m=0`. Apply this argument to each distinct
linear factor, with its actual multiplicity. No simplicity of the
roots is assumed. This proves the direction-support theorem.

Its geometric content is that the quadratic ambient transition must
preserve every divisor direction of the lowest constant normal
relation. The test remembers the next normal order. It is not a
tangent-only intersection-multiplicity estimate and does not compare
generic and special ruling-root multiplicities.

The detailed embedded gluing and coefficient extraction proof is in
`2026-10-13-generalization-thick-equality-geometry.md`. Independent
review is being recorded separately.

## 4. The entire quartic equality boundary is excluded

For `C0`, every constant direction has nonzero obstruction (2).
Every nonzero degree-`r` binary form over the algebraically closed field
has a linear factor. Therefore the direction-support theorem excludes
the constant graded-CI model whenever `s>=r+2`.

The equality arithmetic forces exactly that gap, in every degree.
Indeed from (1),

    16(a-b)^2
       =49(r+s)^2-256rs
       =49(s-r)^2-60rs >=0.                   (8)

If `s=r`, the right side is negative. If `s=r+1`, it is at most
`49-60*1*2<0`. Thus positive `r,s` satisfying (1) have

    s-r>=2.                                  (9)

The sharper real inequality is

    s/r >= (79+16 sqrt(15))/49 approximately 2.877.

For an entirely thick pair `r>=2`, this gives an even larger gap; the
weaker (9) is all the proof needs. Combining (2), (6)--(9) proves the
new proposed uniform conclusion

    mu>0 for every characteristic-zero C0
    complete-intersection thickening with reduced support C0. (10)

In particular the accepted budget becomes strict:

    7d+14-4(a+b)>=1,
    n mu=7 Asym+2 Delta>0.                    (11)

Equivalently,

    d >= ceil((4(a+b)-13)/7).

This excludes the constant `(2,6)` Loewy-six equality algebra for a
`(6,8)` presentation. This proof alone required `d>=7`; [R-0157](../../results/singleton_extremal_loewy_bounds.md) now strengthens this to `d>=8`.
The statement does not exclude the higher-Loewy branch or place a
uniform upper bound on `d`.

## 5. The generalization and the remaining gap

The generator theorem (3) works for any smooth support curve and any
regular initial complete intersection. If the normal bundle is
`H tensor k^2` and the full graded normal algebra is constant, its
minimal relation bundles are `H^-r,H^-s`, giving the global sequence

    0 -> H^-s -> O_C(-a)+O_C(-b) -> H^-r -> 0.

The direction-support theorem uses only the quadratic embedded
transition and has no hypersurface-degree bound. It reduces the
constant initial-relation problem to the zero locus of the line
obstruction `m -> h_m`. If that locus is empty, a constant graded-CI
model with a generator gap of at least two is impossible. If it is
nonempty, the theorem confines every factor of the lower relation to
that locus, yielding a structural classification target instead of
an enumeration of hypersurface degrees.

In characteristic `p`, the coefficient `t` in (7) can vanish. A pure
`p`-th power relation is therefore not excluded by this derivative
argument. The theorem is deliberately restricted to characteristic
zero; it does not transfer the quartic conclusion to positive
characteristic.

The unsolved branch has positive global defect or Gorenstein
asymmetry. The accepted equality theorem does not make its first
relation constant, and meromorphic normal corrections can acquire
poles. Extending the argument beyond equality requires a theorem that
charges those poles and moving relation directions to the nonnegative
budget `Delta`, rather than treating the new strict inequality as a
complete STCI obstruction.

Thus the global STCI problem remains open. The progress is a uniform
filtered-generator theorem and a degree-independent exclusion of the
zero-defect quartic boundary, subject to the recorded independent audit
of the new obstruction argument.

## 6. Beyond equality: the first relation pays a global defect

There is a useful extension that requires neither `mu=0` nor a generic
Gorenstein initial algebra. Define the actual initial-relation sheaves

    K_j=ker(Sym^j N_C^* -> L_j).

They are torsion-free subsheaves of vector bundles on the smooth curve,
so they are vector bundles, even when `L_j` has torsion. Exactness gives

    deg K_j=-7j rank K_j-Delta_j.              (12)

Suppose the first generic relation occurs in degree `r`, is unique,
and has no independent relation in degree `r+1`:

    rank K_r=1, rank K_(r+1)=2,
    (K_(r+1))_eta=(K_r)_eta times V.          (13)

If `Delta_r=0`, twisting its inclusion into `Sym^r N_C^*` produces a
degree-zero line subbundle of a trivial bundle. The inclusion is
constant, so `K_r=O(-7r) f_r` for a fixed binary form. Multiplication
then injects

    O(-7(r+1)) tensor f_r V -> K_(r+1).

Its determinant is a nonzero section of a line bundle of degree
`-Delta_(r+1)`. Since that defect is nonnegative, it must vanish, and
the injection is an isomorphism. The quadratic obstruction of Section 3
therefore applies and yields a contradiction. Thus

    Delta_r>=1 under (13).                    (14)

This is a uniform exclusion of a zero-defect first relation even when
the rest of the normal algebra has defects or Gorenstein asymmetry.
Its hypotheses involve the first two relation ranks, rather than the
hypersurface degrees.

An even stronger statement holds if the first generic relation
direction is constant and its entire failure to extend as the saturated
constant line occurs in a divisor `D`. Precisely, suppose (13) and

    K_r=O(-7r) f_r(-D),  delta=deg D.

The constant saturated line `O(-7r) f_r` lies in the ambient symmetric
conormal bundle. Formula (12) gives `delta=Delta_r`, including possible
torsion in `L_r`; no torsion is silently discarded.

The generic span of `K_(r+1)` is `f_r V`. Since this is a constant
subbundle of the ambient degree-`r+1` symmetric conormal bundle, the
entire sheaf `K_(r+1)` lies in it: compose its inclusion with the
torsion-free constant quotient and use generic vanishing. In symbols,

    K_(r+1) subset O(-7(r+1)) tensor f_r V.    (15)

This is the saturation argument needed when the actual degree-`r+1`
relation sheaf is modified at special points. Equality with `f_r V`
is unnecessary, because the obstruction is tested in the larger
quotient killing the whole saturated span.

On a chart, let `h` be the local defining function of `D`, and lift
the local initial generator `h f_r` to an actual ideal element. Modulo
the saturated span `f_r V`, its degree-`r+1` discrepancy is

    h D_ambient(f_r).

The moving-base derivative of `h` contributes only a multiple of
`f_r`; the same is true of the gluing unit. Both disappear in the
quotient in (15). Local higher corrections are Cech coboundaries.
The corresponding global obstruction therefore lies in

    H^1(O(delta-7))
        tensor (Sym^(r+1)V / f_r V).           (16)

The twist `O(delta)` is the dual of the divisor factor in `K_r`.
Equivalently, the class in (16) is obtained from the untwisted quadratic
transition class by multiplication by the global section defining `D`.
Applying the factor coefficient functional from Section 3 gives the
new necessary condition

    D times h_m=0 in H^1(O(delta-7))
      for every linear factor m of f_r.       (17)

This extends the accepted scalar-divisor contact condition from a
linear relation to an arbitrary-degree binary relation, with every
factor and every factor multiplicity retained. Characteristic zero is
again essential when the coefficient functional multiplies by that
multiplicity.

The accepted apolar kernel description of (2) now yields a structural
classification of the small-defect possibilities, uniformly in `r`:

- `delta<=1` is impossible for a constant generic relation direction.
- At `delta=2`, all factors of `f_r` must be the same pure endpoint
  direction. The divisor is respectively `2[0]` or `2[infinity]`.
- At `delta=3`, all factors still have one and the same constant
  direction. For a finite mixed direction `m=U+theta V`, `theta!=0`,
  the divisor is exactly `[0]+[-2theta]+[infinity]`; for an endpoint,
  the divisor has the corresponding doubled endpoint plus one point.
- If a constant `f_r` has at least two distinct linear factors, then
  `Delta_r=delta>=4`.

To see the last two claims without repeating the earlier apolar rank
calculation, use its already established kernels. A degree-three
divisor annihilating a mixed direction is

    D_theta=st(t+2theta s).

For distinct nonzero `theta` these divisors differ. An endpoint needs
a doubled `t` or doubled `s`, whereas `D_theta` has both endpoints
simple. A divisor killing both endpoints would be divisible by
`s^2t^2` and have degree at least four. Thus a common annihilating
divisor of degree at most three cannot serve two distinct directions.

These are necessary conditions. They do not assert that an allowed
power relation and divisor lift to a flat thickening, or that their
higher obstruction vanishes. They sharply reduce the constant generic
relation branch without proceeding one hypersurface degree at a time.
The new sheaf obstruction (16)--(17) is being independently reviewed;
its later audit status must be preserved.

## 7. Moving relations pay a quadratic gap cost

The positive-defect first relation also admits a structural reduction.
Retain a unique first generic relation in degree `r`, and let `s>r`
be the degree of the next independent generic relation. This means
that throughout `r<=j<s` the generic relation space is generated by
the first relation and its normal multiples, of dimension `j-r+1`.

Let `W` be the saturation of `K_r` in `Sym^r N_C^*`. It is a line
subbundle, so its fibers never vanish. Write

    W=O(-7r-epsilon),
    K_r=W(-D),  delta=deg D.

The twisted inclusion `W(7r)=O(-epsilon)->Sym^r V tensor O` is a
basepoint-free tuple of binary-form coefficients. Consequently
`epsilon>=0`, and it is exactly the degree of the relation-direction
map

    phi:C=P1 -> P(Sym^r V).

The relation is constant exactly when `epsilon=0`. Exactness and
torsion accounting give

    Delta_r=epsilon+delta.                    (18)

For `t=j-r>=0`, multiplication of `W` by degree-`t` conormal forms is
fiberwise injective: multiplication by a nonzero binary form over a
field is injective. Its image is therefore a subbundle

    A_j=W tensor Sym^t N_C^*
       =O(-7j-epsilon)^(t+1)
       subset Sym^j N_C^*.

It is the saturation of `K_j`, since their generic spans agree.
Moreover multiplying the actual `K_r=W(-D)` gives the sandwich

    A_j(-D) subset K_j subset A_j,  r<=j<s.   (19)

Thus `A_j/K_j` is a torsion sheaf of length `t_j` with

    0<=t_j<=(j-r+1)delta,
    Delta_j=(j-r+1)epsilon+t_j.               (20)

At `j=r`, `t_r=delta`. Summing these exact defects, with the remaining
normal-layer defects nonnegative, proves the new uniform lower bound

    Delta >= epsilon (s-r)(s-r+1)/2 + delta.  (21)

This is a quadratic cost in the gap before the next independent
relation. It holds with arbitrary layer torsion and does not rely on
the equality model or a generic Gorenstein associated graded algebra.
The degree of the moving relation and the divisor where the actual
relation fails to saturate are separated and retained.

The full socle budget, retaining `Asym` rather than assuming it vanishes,
turns (21) into

    n mu >= 7 Asym+epsilon(s-r)(s-r+1)+2delta. (22)

For a moving relation, `epsilon>=1`; for a constant relation the
pole theorem in Section 6 imposes `delta>=2`, and `delta>=4` when the
constant binary form has two distinct factors. This produces a
degree-independent choice: relation movement pays a quadratic
gap cost, while a constant relation pays a prescribed pole divisor.
Neither branch can be omitted.

The argument works on any smooth curve with `N_C=H tensor k^2`.
Write the saturated first-relation line as

    W=H^-r tensor A^-1,

where `A` is the pullback of `O(1)` under the relation-direction map.
It is globally generated and has nonnegative degree. Replacing
`epsilon` by `deg A` gives exactly (19)--(21). Thus the structural
gap cost is not specific to a rational quartic. Neither generic
Gorensteinness nor symmetry of the normal Hilbert function is required
for (21) or (22).

## 8. The next-order operator for a moving relation

The cubic fixed-direction obstruction must not be evaluated on a
moving relation without retaining the base derivative. The accepted
embedded chart identities, expanded once to derive this new operator,
give

    W=z^-1+epsilon_base+O(normal^2),
    epsilon_base=-z^-5 u-(1/2)z^-4 v,

    z^7 u'=u+D_u+O(normal^3),
    D_u=-(5/2)z^-4 u^2-3z^-3 uv-(3/8)z^-2 v^2,

    z^7 v'=v+D_v+O(normal^3),
    D_v=3z^-5 u^2-z^-4 uv-(9/4)z^-3 v^2.

For a basepoint-free moving relation of degree one, write its leading
binary form on the first chart as

    f(z;u,v)=A(u,v)+z B(u,v),  deg A=deg B=r.

On the other chart it is `w A+B`. Expanding at the moving coordinate
and discarding only multiples of `f V` yields the exact additional
term `-z^2 epsilon_base B`. Thus the degree-`r+1` obstruction operator
is

    D_u partial_u f + D_v partial_v f
       +(z^-3 u+(1/2)z^-2 v) B,
       modulo the moving span f(z)V.          (23)

The last term survives because `B=partial_z f` need not be a multiple
of `f`. This is the precise reason the constant-direction zero-locus
theorem cannot simply be applied pointwise to a moving direction.

The exact fractional expansion is preserved in
`research/computations/generalization_moving_first_relation_operator.py`
and its JSON output. It uses only standard-library fractions and
truncates every normal polynomial at order two. This is a new
calculation of the moving-relation operator, rather than a repeated
verification of the accepted normal bundle or fixed-direction class.

For a basepoint-free degree-one relation, the saturated degree-`r+1`
relation bundle is `O(-7(r+1)-1)^2`, and the quotient obstruction
bundle fits into

    0 -> O(-7)^2 -> O(-6)^(r+2) -> Q -> 0.

Equation (23) must vanish in `H^1(Q)`. One may express this as a
uniform binary-polynomial recurrence, with five cohomology
coefficients and six linear-form unknowns, independently of the
hypersurface degrees. The theorem below proves nonvanishing in every
relation degree at least two for the specified saturated degree-one
movement and next-relation span. The geometric order-one zero locus and positive
first-relation defect divisors remain separate; (21)--(22) charge
movement to the exact global budget.

### A uniform nonvanishing theorem in relation degree at least two

**Theorem.** In characteristic zero, let the saturated degree-one moving
relation be
\[
f(z;u,v)=A(u,v)+zB(u,v),\qquad \deg A=\deg B=r\ge2,
\]
with \(A,B\) linearly independent, so the coefficient vector is
basepoint free on the base \(\mathbf P^1\). Then the class of (23)
in \(H^1(Q)\) is nonzero. In particular this relation cannot lift
through the next normal order when the allowed generic next relations
are only \(f\langle u,v\rangle\). Testing modulo that entire saturated
span allows more corrections than a modified actual next-relation sheaf,
so nonvanishing also obstructs those smaller correction spaces.

This is a theorem about the specified saturated first relation and its
next-order operator. It does not cover a positive first-relation defect
divisor, a second independent relation in degree \(r+1\), or arbitrary
normal initial ideals. The case \(r=1\) has the geometric zero locus described below.

#### The Laurent gaps retain the shared corrections

The sequence displayed above and \(H^2(\mathbf P^1,\mathcal O(-7)^2)=0\)
show that the class vanishes exactly when its representative in
\(H^1(\mathcal O(-6))^{r+2}\) comes from
\(H^1(\mathcal O(-7))^2\). Use the Laurent gaps
\(z^{-1},\ldots,z^{-5}\) in the target and
\(z^{-1},\ldots,z^{-6}\) in the source. There must then exist linear
binary forms \(L_1,\ldots,L_6\) such that
\[
E_k=A L_k+B L_{k+1}\quad(1\le k\le5),                 \tag{24}
\]
where expansion of (23) gives
\[
\begin{aligned}
E_1&=-\tfrac38v^2 B_u,\\
E_2&=-\tfrac38v^2 A_u-3uv B_u-\tfrac94v^2 B_v+\tfrac12v B,\\
E_3&=-3uv A_u-\tfrac94v^2 A_v-\tfrac52u^2 B_u-uv B_v+u B,\\
E_4&=-\tfrac52u^2 A_u-uv A_v+3u^2 B_v,\\
E_5&=3u^2 A_v.
\end{aligned}                                                     \tag{25}
\]
These are the coefficients of \(z^{-k}\). The same \(L_k\) occurs
in adjacent equations; separate coefficientwise ideal membership is
weaker than the cohomological vanishing test.

#### A fixed binary factor cannot survive

Suppose \(A,B\) have a common linear factor \(\ell\), with common
multiplicity \(t\ge1\). Write \(f=\ell^t g\), choosing \(t\) maximal,
and choose a fixed complementary normal coordinate \(n\). The
coefficient functional at \(\ell^{t-1}n^{r+2-t}\) annihilates
\(f\langle u,v\rangle\), so it descends from the obstruction quotient
to \(\mathcal O(-6)\). Applied to (23), it keeps only the derivative
of \(\ell^t\); every other term is divisible by \(\ell^t\).
The resulting class is, up to a nonzero fixed scalar,
\[
t\,c(z)h_\ell\in H^1(\mathcal O(-6)),                \tag{26}
\]
where \(c(z)=g|_{\ell=0}\) is a nonzero section of \(\mathcal O(1)\)
after its normal monomial is removed, and \(h_\ell\) is the accepted
constant-direction quadratic class in \(H^1(\mathcal O(-7))\).
The base-derivative term is among the terms killed by the functional.

Section 6's fixed-direction apolar result says that no nonzero
section of degree at most one annihilates \(h_\ell\), for any
constant direction. Characteristic zero makes \(t\ne0\). Thus (26)
cannot vanish. Any putative zero of (23) therefore has
\[
\gcd(A,B)=1.                                         \tag{27}
\]
Geometrically, its \((1,r)\) root is then the smooth integral graph
\(z=-A/B\) over the normal-direction projective line, rather than a
pencil with fixed binary factors.

#### The only candidate pencils would be polar pencils

Assume now that (24) holds, (27) is satisfied, and \(r\ge3\). Put
\[
I=(A,B)\subset k[u,v],\qquad
W=vA_v+2uB_v,\quad V=vA_u+2uB_u.
\]
Euler's identities and (25) give, modulo \(I\),
\[
E_3\equiv\tfrac34vW,\qquad
E_4\equiv\tfrac32uW,\qquad
E_2\equiv-\tfrac38vV.                                \tag{28}
\]
Because \(A,B\) are coprime, \(k[u,v]/I\) is an Artinian complete
intersection with socle concentrated in degree \(2r-2\). Equations
(24) and (28) make the degree-\(r\) class of \(W\) a socle element.
For \(r\ge3\), \(r<2r-2\), so \(W\in I\).
The identity
\[
uV+vW=r(vA+2uB)
\]
then gives \(uV\in I\); (28) gives \(vV\in I\). The same argument
puts \(V\in I\). Both are constant linear combinations of \(A,B\).

Set \(C=vA+2uB\). Its two partial derivatives
\(C_u=2B+V\) and \(C_v=A+W\) therefore lie in the span of \(A,B\).
Write \(C_u=\alpha A+\beta B\), \(C_v=\gamma A+\delta B\).
Euler's identity for \(C\) gives
\[
[\alpha u+(\gamma-r-1)v]A+
[(\beta-2r-2)u+\delta v]B=0.
\]
Coprime forms of degree \(r\ge2\) have no nonzero linear syzygy.
Consequently
\[
C_v=(r+1)A,\qquad C_u=2(r+1)B,
\qquad A_u=2B_v.                                    \tag{29}
\]
Thus the only possible zero would come from the specified polar pencil
of a squarefree binary form \(C\) of degree \(r+1\). Squarefreeness
follows from the coprimality of its two partial derivatives.
This is an intermediate necessary locus, not an existence assertion.

#### Adjacent orders require incompatible corrections

Substituting (29) and Euler's identities into (25) gives
\[
E_4=-ruA,\qquad
E_3=-\tfrac{9r}{4}vA+(1-\tfrac{5r}{2})uB.            \tag{30}
\]
Representation by \(A\) and \(B\) with linear coefficients is
unique, again because there is no linear syzygy. The fourth equation
of (24) therefore requires \(L_4=-ru\), while the third requires
\(L_4=(1-5r/2)u\). These requirements would give \(r=2/3\),
impossible for an integer \(r\ge3\) in characteristic zero.
This proves the theorem.

#### The two low relation orders

The Artinian socle step above does not apply at \(r=2\), where \(r\)
equals the socle degree. Here the overlapping corrections themselves
force the polar identity. Write
\(A=a u^2+buv+cv^2,\ B=d u^2+euv+fv^2\).
For coprime \(A,B\), the coefficient map for \(uA,vA,uB,vB\),
in descending powers of \(u\), is the isomorphism
\[
 M=\begin{pmatrix}
 a&0&d&0\\ b&a&e&d\\ c&b&f&e\\ 0&c&0&f
 \end{pmatrix},\qquad R=\det M\ne0.
\]
Put \(Z_k=\operatorname{adj}(M)\operatorname{coeff}(E_k)\) in the
same ordering. Let \((U,V)\) be the last two entries of \(Z_2\) minus
the first two of \(Z_3\), and \((W,X)\) the analogous difference from
\(Z_3,Z_4\). The shared-correction equations make all four zero.
Substituting the displayed \(E_2,E_3,E_4\) gives the two coefficient
identities
\[
\begin{aligned}
 3R(a-e)&=(2b-4f)U-2aV+aW-2dX,\\
 3R(b-4f)&=4cU-8fV+4fW+(2a-4e)X .
\end{aligned}
\]
These can be checked by multiplying out the indicated four-column
coefficient map; no rank-locus elimination is needed. Thus \(a=e\)
and \(b=4f\), which is \(A_u=2B_v\). The same overlap contradiction
as for higher order now excludes \(r=2\).

For \(r=1\), write \(A=a u+bv,\ B=c u+dv\), with
\(ad-bc\ne0\). The quotient by \(fV\) at normal degree two is the
line-bundle quotient obtained by evaluating at
\[
 u=-(b+dz),\qquad v=a+cz.
\]
Both entries are linear in the base, so this is a map to
\(\mathcal O(-4)\); its kernel is the indicated relation bundle.
Only Laurent exponents \(-1,-2,-3\) then contribute to cohomology.
Substitution in (23) shows that, up to nonzero constant factors,
the three gap coefficients are
\[
\begin{aligned}
 &c(9a^2-16ad-2bc+12d^2),\\
 &(a-2d)(3a^2-4ad-8bc+12d^2),\\
 &b(3a^2-16ad-2bc+36d^2).
\end{aligned}
\]
The solutions, up to simultaneous scaling, are exactly
\[
\begin{array}{ll}
 b=c=0, & (a-2d)(3a^2-4ad+12d^2)=0,\quad ad\ne0;\\
 bc\ne0, & a=2d,\quad bc=8d^2,\quad d\ne0.
\end{array}
\]
Indeed if both \(b,c\) are nonzero, subtracting the two outer
quadratics gives \(a^2=4d^2\); the middle coefficient excludes
\(a=-2d\), and \(a=2d\) leaves \(bc=8d^2\).
If exactly one of \(b,c\) is zero, the other outer quadratic
is incompatible with either factor of the middle coefficient:
when \(c=0\) subtraction of the two quadratics would force \(a=2d\);
when \(b=0\) subtraction of three times the middle quadratic from
the outer one would force \(a=-6d\), which does not satisfy it.
The case \(a=2d\) makes either outer quadratic nonzero in these
one-zero cases. Here \(ad\ne0\) follows from the determinant.
When both vanish, only the stated middle condition remains.
This includes the actual quadric's symbol \(u+zv/2\). It classifies
geometric zeros of **this first next-order operator**, not lifts
through all higher orders or a scheme structure of the parameter locus.

The obstruction is the incompatibility of a **shared next-order
correction**, not a dimension count or a sampled rank. At \(r=2\),
the explicit coefficient identities replace the unavailable socle step.
At \(r=1\), the geometric zero locus includes the actual quadric's
first symbol \(u+zv/2\); a zero of this operator alone is not a higher lift.
Positive-defect first relations and later global equation realization
also remain outside this theorem.

## 9. Dependencies and unresolved moving-relation boundary

The equality argument assumes the complete socle budget and constant graded algebra, together with the nonzero P-010 quadratic obstruction in constant directions. The filtered generator-bundle theorem, quadratic transition/factor extraction, and first-relation defect bound are proved separately below. The [exact moving-relation operator](../../computations/generalization_moving_first_relation_operator.py) implements the stated next-order calculation; the [uniform nonvanishing proof](#a-uniform-nonvanishing-theorem-in-relation-degree-at-least-two) now excludes saturated degree-one movement in relation degrees at least two with no independent next relation. The order-one geometric zeros do not settle higher lifting, and positive-defect cases are not excluded. In particular, two displayed symbols cannot substitute for the full initial ideal when invoking [R-0033](../../results/constant_first_relation_lifting.md).

---

<a id="source-2026-10-13-generalization-thick-equality-geometrymd"></a>
## Quadratic formal-neighborhood obstruction to zero-defect thickenings

The equality and socle theorems and P-010 quadratic direction obstruction are inputs. The argument excludes the stated zero-defect equality case for \(C_0\); positive-defect thickenings remain unresolved.

### 1. Statement and antecedents

Let C be a smooth rational curve with balanced conormal bundle

    N_C^* = O_P1(-lambda) tensor V,  dim V=2.

Suppose an embedded thickening Y of C has constant normal algebra

    gr_J O_Y = direct_sum_j O_P1(-lambda*j) tensor B_j,
    B = k[u,v]/(f,g),  deg f=r, deg g=s, r+2<=s.

Here the isomorphism includes the actual quotient map from
`Sym N_C^*`; f and g are constant polynomials in one fixed balanced
frame, not merely a pointwise abstract description of each fiber.

For every constant linear direction m in V, let h_m be the quadratic
obstruction class to the embedded primitive triple with constant ideal
`(m,ell^3)`, where ell is any complementary constant direction. It is a
class in H1(O(-lambda)), up to nonzero scalar changes of m and ell.

**Direction-support theorem.** In characteristic zero, every linear
factor m of f must satisfy h_m=0. More generally, in positive
characteristic this conclusion holds for every factor whose multiplicity
in f is nonzero in the field. Consequently, if every h_m is nonzero,
no such constant graded complete-intersection thickening with r+2<=s
can exist.

For C0=[s^4:s^3*t:s*t^3:t^4] in characteristic zero, the accepted P-010
calculation gives lambda=7 and h_m!=0 for every m. Therefore the
zero-defect equality boundary in the accepted full socle theorem is
empty, in every hypersurface degree pair.

The P-010 coefficients are recorded, with the full balanced charts, in
`2026-10-05-typea-audit.md`, Section 1. The socle/equality theorem is
`2026-10-13-evening-entirely-thick-rees-progress.md`, Sections 2--7.

### 2. The obstruction to lifting the smallest initial relation

Write X=P3 and K=I_Y. Work modulo I_C^(r+2). On each standard affine
chart of C, choose normal parameters u,v lifting the fixed balanced
conormal frame, together with a local parameter on C. The completed
local ambient algebra on that chart has the form O_U[[u,v]]. On the
overlap the first-order normal transition is scalar z^(-lambda), and
through quadratic degree it has the form

    u' = z^(-lambda) (u+q_u) mod I_C^3,
    v' = z^(-lambda) (v+q_v) mod I_C^3,

where q_u,q_v are quadratic in u,v with Laurent-polynomial coefficients.
The other chart's base parameter W equals 1/z modulo I_C; its deviation
from 1/z is of normal order at least one. Define the quadratic
derivation on constant normal polynomials by

    delta = q_u*d/du + q_v*d/dv.

Because f is the unique lowest-degree relation and s>=r+2, the actual
initial ideal in degrees r and r+1 is

    in(K)_r = k f,
    in(K)_(r+1) = f V.

On each affine chart choose a lift in K of the leading relation f.
Modulo I_C^(r+2) it can be written

    P_U = f(u,v)+R_U(z,u,v),
    P_V = f(u',v')+R_V(W,u',v'),

with R_U,R_V homogeneous of normal degree r+1. The choices exist
locally by the definition of the initial ideal. They exist on the full
affine chart as well: the short exact coherent sequence for the relevant
truncated ideals has vanishing first cohomology on that affine chart.

Expanding the second lift in the first chart gives

    z^(lambda*r) P_V
       = f + delta(f) + z^(-lambda) R_V(1/z,u,v)
         mod I_C^(r+2).

Replacing W by 1/z in R_V is valid at exactly this stage: R_V already
has normal order r+1, so the resulting error has order at least r+2.
This argument does not freeze the moving base coordinate at an order
where it contributes.

The difference of these two ideal elements has order at least r+1.
Its symbol therefore belongs to fV. Passing to

    Q = Sym^(r+1) V / f V

gives

    [delta(f)] + z^(-lambda)[R_V(1/z)] - [R_U] = 0.

Thus the Cech class

    o_f = [delta(f)] in H1(O(-lambda)) tensor Q

must vanish. Changing local lifts changes it by a Cech coboundary.
Multiplying an ideal lift by a unit with a first-normal correction
changes the expression by fV, already zero in Q. Changes in the lift of
the scalar conormal transition, including moving-coordinate changes,
likewise contribute only fV. No global retraction of Y to C or splitting
of its filtered algebra is assumed.

### 3. A constant factor extracts an accepted line obstruction

Over the algebraically closed field, take a linear factor m of f with
multiplicity t>=1. Choose a complementary linear form ell and write

    f = m^t H,
    H mod m = c ell^(r-t), c!=0.

The homogeneous polynomial delta(f) has degree r+1. Take the constant
linear functional on Sym^(r+1)V extracting the coefficient of

    m^(t-1) ell^(r+2-t).

It descends to Q because every element of fV is divisible by m^t. The
Leibniz rule gives

    delta(f)= t m^(t-1) H delta(m) + m^t delta(H).

The extracted coefficient is therefore

    t c times the ell^2 coefficient of delta(m) mod m.

But the latter coefficient is exactly the quadratic line-obstruction
cocycle h_m: modulo m, the normalized normal transition for m has the
form

    m' = z^(-lambda)(m+h_m ell^2) mod (m,I_C^3).

The constant linear functional commutes with both Cech restrictions and
the scalar transition z^(-lambda). Hence it takes o_f to t c h_m in
H1(O(-lambda)). If o_f=0 and t is invertible, then h_m=0. This proves
the direction-support theorem.

This is also the elementary logarithmic factor argument: a derivation
delta(f) divisible by f can occur only when each factor of f with
invertible multiplicity is preserved by the derivation. The coefficient
extraction makes that argument valid directly in the cohomological
quotient, including repeated factors.

### 4. Applying accepted P-010 data to C0

Use the accepted balanced frames

    u=b-(3/2)za, v=a,
    u'=a'/2, v'=-3Wa'+2b',
    W=(z^3+a)/(z^4+b),
    a'=z/(z^4+b)-W^3,
    b'=1/(z^4+b)-W^4.

For m=u+theta*v and ell=v, the accepted quadratic line-obstruction is

    h_theta = 3 theta^3 z^(-5) - (3/2) theta^2 z^(-4)
            + (3/4) theta z^(-3) - (3/8) z^(-2).

For the missing direction m=v, ell=u, it is

    h_infinity = 3 z^(-5).

In H1(O(-7)), z^(-1),...,z^(-6) are the usual Cech basis. In
characteristic zero, h_theta is nonzero for every theta because its
z^(-2) coefficient is -3/8. The missing-direction class is also
nonzero. The direction-support theorem consequently excludes every
constant graded CI(r,s) with s>=r+2, regardless of the size of r and s.

### 5. Every C0 zero-defect equality has the required gap

The accepted socle/equality theorem gives, for any hypothetical
zero-defect complete intersection Y=V(F_a,G_b) with support C0,

    ab=4rs,
    4(a+b)=7(r+s),
    d=r+s-2.

We order r<=s. The discriminant of a,b is nonnegative. Substitution
gives

    49(s-r)^2 >= 60rs.

This immediately excludes r=s. It also excludes s=r+1 because then
the left side is 49 and the right side is at least 120. Hence s>=r+2.
No generator-filtration theorem is needed for this gap deduction.

In the order-one case the constant algebra may have embedding
dimension one; it can still be written as k[u,v]/(f,g), with r=1 and
f linear. The same argument applies whenever it occurs on equality:
the two displayed degree relations again imply s>=r+2. In the entirely
thick case r>=2, so the result applies directly to the branch requested.

Therefore every hypothetical complete-intersection thickening of C0
in characteristic zero has the strict full-normal budget

    mu = 7d+14-4(a+b) > 0,
    n mu = 7 Asym + 2 Delta,
    n=ab/4.

Since mu is integral, mu>=1. If arithmetic forces mu to be a multiple
of four, its smallest permitted value is four. This strict inequality
uses the full higher-normal algebra through d and its initial relation;
it is not a tangent-only cap on horizontal multiplicity.

For the formerly retained thick pair (a,b)=(6,8), the socle theorem had
d>=6 and equality d=6 forced graded degrees (r,s)=(2,6). That equality
model is now excluded; this proof implies d>=7 and mu>=7. The [extremal inverse-system bound R-0157](../../results/singleton_extremal_loewy_bounds.md) strengthens these to d>=8 and mu>=14.

### 6. Limits and continuation

There is a useful extension that does not assume equality or a complete
intersection. Define the actual normal relation bundles

    K_j=ker(Sym^j N_C^* -> J^j/J^(j+1)).

They are vector bundles because they are subsheaves of vector bundles
on the smooth curve. With the accepted normal defects Delta_j,

    deg K_j = -7j rank K_j - Delta_j.

This formula includes the torsion length of the quotient. Suppose the
generic first relation is unique in degree r, and there is no independent
relation in degree r+1. Thus rank K_r=1 and rank K_(r+1)=2. If
Delta_r=0, then K_r(7r) is a degree-zero line bundle with an injection
into a trivial bundle. Its inclusion is constant and its cokernel is
locally free, so K_r=O(-7r)f for a constant f.
Multiplication gives a rank-two injection

    O(-7(r+1)) tensor fV -> K_(r+1).

Its torsion cokernel has length

    deg K_(r+1) + 14(r+1) = -Delta_(r+1).

Nonnegativity of both this length and Delta_(r+1) forces
Delta_(r+1)=0 and makes this injection an isomorphism. The relation
lift and factor extraction therefore apply verbatim. Consequently, on
C0 in characteristic zero,

    Delta_r >= 1

whenever the generic first relation is unique and there is no independent
adjacent relation. This obstruction is local in the normal filtration;
it does not require zero defects in any higher layer, Gorenstein
duality, or a bounded hypersurface degree.

The result excludes the entire zero-defect boundary uniformly. It does
not bound d from above. Positive-defect thickenings can have variable
graded relation subbundles, normal-layer torsion, and effective defects;
those may kill or modify the obstruction. The accepted budget records
their total cost but does not currently exclude them.

The natural extension is to make the obstruction cost quantitative for
a nonconstant lowest relation line in Sym^r N_C^*, including its
coefficient divisor and possible order-(r+1) extra initial generators.
Any such theorem must preserve the moving-coordinate terms and all
special points; an abstract generic Artin model does not supply a
global two-hypersurface representation.

The cohomological proof applies to other smooth rational curves with
balanced conormal bundle if their quadratic direction obstructions are
known. It places the support of the first homogeneous relation in the
zero locus of the direction-obstruction map. C0 has empty zero locus,
which is the structural reason its equality boundary disappears.

More explicitly, over the direction projective line P(V), write M for
the tautological line O(-1). The quadratic derivation induces

    h in H1(O_C(-lambda)) tensor Hom(M,Sym^2(V/M)).

Since V/M=det(V) tensor M^(-1), choosing a determinant normalization
identifies this with a vector-valued cubic section of O_P(V)(3).
Changing the normal coordinate lifts changes the cohomology class by
a coboundary; radial terms are zero after projection to V/M. Thus,
unless this vector-valued cubic is identically zero, its common zero
set consists of at most three direction points. Every constant first
relation with an adjacent-degree gap has to factor over those points.

For C0 the accepted coefficients homogenize to

    h(A,B)=3B^3 z^(-5)-(3/2)AB^2 z^(-4)
          +(3/4)A^2B z^(-3)-(3/8)A^3 z^(-2).

Its four coordinates are the four cubic monomials with nonzero scalar
coefficients, so they have no common zero in P1. This identifies the
C0 mechanism with a general finite-direction reduction rather than a
separate degree-by-degree exclusion.

Characteristic-zero multiplicities are essential in this proof. If the
characteristic divides all factor multiplicities, delta(f) may vanish
for Frobenius reasons; moreover the displayed C0 coefficients use 2 and
3. No positive-characteristic exclusion is claimed.

---

<a id="source-2026-10-13-generalization-thick-generator-filtration-auditmd"></a>
## Actual generator bundle from a constant graded complete intersection

The [general strict-filtration theorem R-0096](../../results/strict_initial_ci_generator_filtration.md) is the canonical standalone entry point for the regular-initial-pair argument. The original reconstruction below retains its local generators, strictness and quotient calculation, followed by the distinct balanced rational and actual homogeneous generator applications.

Assuming equality rigidity for the globally constant initial complete intersection, the filtered-module argument identifies the actual generator bundle. This is a necessary structural bridge, not an STCI exclusion.

## 1. Statement and canonical filtration

Let `X` be a smooth threefold, let `C` be a smooth curve regularly
embedded in `X` with ideal `I`, and let `Y` have ideal `Q subset I`. Suppose `Q` is
locally a complete intersection of codimension two. Put

    S = gr_I O_X = Sym_(O_C)(I/I^2),
    K = in_I(Q) = ker(S -> gr_J O_Y),
    J = I O_Y,
    M = Q/IQ.

The initial ideal uses the **entire** ideal `Q`, rather than just the
initial symbols of a chosen pair of generators. Give `M` the decreasing
filtration

    F^j M = image(Q intersect I^j -> Q/IQ).

Assume locally on `C` that `K` is generated by a homogeneous regular
sequence of positive degrees `r,s`, with `r<=s`. Then there is a
canonical identification of graded `O_C`-modules

    gr_F M = K/(S_+ K),                         (1)

where `S_+` is the ideal of positive-degree elements of `S`.
In particular the right side is the bundle of minimal homogeneous
relations of the full associated graded algebra.

If `r<s`, let `W_r` and `W_s` denote its rank-one degree-`r` and
degree-`s` pieces. The filtration has exactly two jumps and gives the
canonical exact sequence

    0 -> W_s -> M -> W_r -> 0.                 (2)

If `r=s`, the filtration has one jump and identifies `M` with the
rank-two degree-`r` relation bundle. Neither statement asserts that the
filtered algebra `O_Y` or the embedded formal neighborhood splits.

The formulation (1) applies to any smooth support curve. A balanced
normal bundle is needed only to identify the relation bundles below.

## 2. Local standard generators without a completion hypothesis

Work at a point of `C`. Let `R=O_(X,p)` and retain `I,Q` for the local
ideals. The associated graded ring is a polynomial ring in two normal
variables over `O_(C,p)`. Choose homogeneous generators

    f_0 in K_r,  g_0 in K_s,

forming a regular sequence. By the definition of the initial ideal,
they have lifts

    f in Q intersect I^r,  g in Q intersect I^s

with precisely these initial symbols. We first show `Q=(f,g)` in `R`.

Given `q in Q`, its leading symbol lies in `(f_0,g_0)`. Lift the
homogeneous coefficients of that expression and subtract the
corresponding multiples of `f,g`. The resulting element is still in
`Q`, and its `I`-order increases. Repeating finitely, for every integer
`N` one obtains

    q in (f,g)+I^N.

Apply the Krull intersection theorem to the finite local module
`R/(f,g)` and the image of `I`, which lies in its maximal ideal. It
gives

    intersection_N ((f,g)+I^N) = (f,g).

Thus `Q=(f,g)`. This argument uses a separate finite elimination for
each `N`; it never assumes that an infinite coefficient series already
belongs to the algebraic local ring. One could instead use the
completion and faithfully flat descent, but neither is needed.

Because `Q` has codimension two and `R` is regular, these two generators
form a regular sequence. Their only syzygies are multiples of
`(-g,f)`. Since `f,g in I`, their classes freely generate `M` over
`R/I`.

## 3. Strictness and all higher cancellations

For integers `t<=0`, set `I^t=R`. The precise local formula is

    Q intersect I^j = I^(j-r) f + I^(j-s) g.   (3)

The inclusion from right to left is immediate. For the converse, write
`h=alpha f+beta g` and suppose `h in I^j`. Give the two coefficients
weighted orders `ord_I(alpha)+r` and `ord_I(beta)+s`.

If their minimum `ell` is less than `j`, the degree-`ell` leading
terms cancel. Therefore their leading symbols satisfy a homogeneous
syzygy

    alpha_0 f_0 + beta_0 g_0 = 0.

Since `(f_0,g_0)` is a regular sequence, that syzygy is Koszul:

    alpha_0 = c_0 g_0,  beta_0 = -c_0 f_0,
    degree c_0 = ell-r-s.

In particular a nonzero cancellation at `ell<r+s` cannot occur. Lift
`c_0` to `c in I^(ell-r-s)` and replace the coefficients by

    alpha' = alpha-cg,  beta' = beta+cf.

This leaves `h` unchanged and increases their minimum weighted order.
After at most finitely many such corrections, both weighted orders
are at least `j`. Then

    alpha' in I^(j-r),  beta' in I^(j-s),

which proves (3). The argument includes arbitrary higher-order terms
of `f,g`; it uses the regularity of their initial symbols, not an
assumption that the generators are homogeneous in normal coordinates.

## 4. Quotienting by `IQ`: why minimal initial relations survive

We also need the strictness statement

    in_I(IQ) = S_+ K.                          (4)

The inclusion `S_+K subset in_I(IQ)` follows by lifting products of
positive-degree normal symbols and symbols of elements of `Q`.
For the other inclusion, start with a presentation

    h=alpha f+beta g in IQ,  alpha,beta in I.

Apply the same cancellation algorithm as in section 3. Every Koszul
correction preserves `alpha,beta in I`, because the correction terms
`cg,cf` belong to `I` and `r,s>=1`. At the leading order of `h`, its
symbol is therefore a sum of positive-degree coefficients times
`f_0,g_0`. It lies in `S_+K`, proving (4).

The intersection filtration on `Q` identifies its graded module with
`K`; the induced image filtration on `M=Q/IQ` is its strict quotient.
Consequently (4) proves (1). The filtration and these identifications
are intrinsic, so the local calculations glue without choosing a
global filtered basis.

For `r<s`, formula (3) reads particularly simply after quotienting:

    F^j M = M                   for j<=r,
    F^j M = (R/I)[g]            for r<j<=s,
    F^j M = 0                   for j>s.

Thus `F^sM` is the line subbundle `W_s`, and the quotient is `W_r`.
This proves the exact sequence (2).

## 5. The balanced rational equality model

Suppose now `C=P1`, `N_(C/X)=O(lambda)^2`, and the full graded algebra
is the accepted constant model

    gr_J O_Y = direct_sum_j O(-lambda j) tensor B_j,
    B = k[x,y]/(f_r,g_s),

compatibly with the natural surjection from `Sym N_C^*`. The forms
`f_r,g_s` are a homogeneous regular sequence over `k`. Flat scalar
extension makes them a regular sequence over each `O_(C,p)` too.
The minimal relation bundles are exactly

    W_r = O(-lambda r),  W_s = O(-lambda s).

Consequently, when `r<s`,

    0 -> O(-lambda s) -> M -> O(-lambda r) -> 0. (5)

For an actual global complete intersection in `P3` of degrees `a,b`,
with `degree C=e`, restriction of its Koszul presentation identifies

    M = O_C(-a) + O_C(-b)
      = O_P1(-ea) + O_P1(-eb).

Indeed the Koszul map has coefficients `(-G,F)`, which vanish on `C`,
so its restriction is zero. Right exactness gives the identification
with `Q/IQ`; no vanishing of a Tor term is being assumed.
Thus (5) is precisely

    0 -> O(-lambda s)
      -> O(-ea) + O(-eb)
      -> O(-lambda r) -> 0.                    (6)

This establishes the proposed generator sequence under the accepted
global constant graded-CI hypothesis. It does not identify `(r,s)`
with the normal orders of the original two homogeneous equations.

## 6. Concrete numerical and symbol consequences

Taking determinants in (6) gives

    e(a+b) = lambda(r+s).                      (7)

Write the quotient map as `(alpha,beta)`. Its entries are the actual
degree-`r` initial coefficients of `F,G` against the unique constant
minimal relation direction, and satisfy

    alpha in H^0(O(ea-lambda r)),
    beta  in H^0(O(eb-lambda r)).

Surjectivity means that they have no common zero on `P1`. Both numbers
`ea,eb` must satisfy

    lambda r <= ea,eb <= lambda s.             (8)

For example, if `ea<lambda r`, then `alpha=0`; surjectivity would force
`beta` to be nowhere zero, hence `eb=lambda r`. The kernel would then
be `O(-ea)=O(-lambda s)`, contradicting `ea<lambda r<lambda s`.
The other lower bound is symmetric, and the upper bounds follow from
(7). Thus (8) retains even the cases in which one entry is zero.

For `C0`, `(a,b,r,s,lambda,e)=(6,8,2,6,7,4)` gives

    0 -> O(-42) -> O(-24)+O(-32) -> O(-14) -> 0,
    alpha in H^0(O(10)),  beta in H^0(O(18)),
    alpha and beta have no common zero.

The line kernel is locally represented by `(-beta,alpha)`. Its
interpretation as an order-six generator belongs to the filtered
ideal. The sequence does **not** supply a global homogeneous
combination of the original sextic and octic whose normal order is
six: that would require an additional ambient lifting statement.

For `r=s`, the conclusion is stronger in a different way:

    M = O(-lambda r)^2.

The splitting uniqueness on `P1` forces `ea=eb=lambda r`. On a smooth
rational curve in `P3` the balanced normal value is `lambda=2e-1`.
Combining `ab=e r^2` with `ea=eb=lambda r` gives `lambda^2=e^3`.
For integral `e>1`, this is impossible because

    e^3-(2e-1)^2 = (e-1)(e^2-3e+1) != 0.

Thus equal initial-generator degrees cannot occur on this equality
boundary for a balanced smooth rational curve of degree greater than
one. This final arithmetic consequence assumes the equality length
identity `ab=e rs`, already established by the accepted graded model.

## 7. Scope and continuation

The theorem proves a uniform filtered-generator bridge; it has no
degree bound and permits arbitrary higher-order terms. The full global
initial-CI hypothesis is essential. A merely generic initial algebra
does not guarantee that these relation bundles extend without torsion
or modified degrees at special points.

The next useful step for the quartic equality model is to combine the
now-proved basepoint-free pair `(alpha,beta)` with the actual ambient
normal-image subspaces and the obstruction to lifting the order-`s`
kernel. Any such further condition must be proved separately. The
extension itself can be non-split and does not yield an STCI
contradiction for `(6,8)`.

The imported mathematical input is the explicitly accepted constant graded-CI equality model.

## 8. A divisor-twisted obstruction at arbitrary first relation degree

Added 2026-10-14. Status: **PROVED necessary condition under the
constant generic direction and adjacent-rank hypotheses**. This
extension uses the accepted quadratic ambient transition and its line
obstruction classes. It does not recompute their coefficients or
apolar ranks.

For the full normal algebra of a hypothetical `C0` thickening, set

    L_j=J^j/J^(j+1),
    K_j=ker(Sym^j N_C^* -> L_j),
    Delta_j=degree(L_j)+7j rank(L_j).

Here `degree(L_j)` means `degree(L_j/T_j)+length(T_j)`, so all torsion
is included. Suppose `r` is the first generic initial-relation degree,
`rank K_r=1`, and its generic relation direction is a fixed nonzero
binary form `f in Sym^r V`, in the balanced frame `N_C^*=O(-7) tensor V`.
Assume also

    rank K_(r+1)=2.                            (9)

This excludes an independent adjacent-degree generic relation. No
global complete-intersection hypothesis on the initial ideal is needed
for this part.

The saturation of `K_r` in `Sym^r N_C^*` is the constant line
`O(-7r) f`. Consequently there is a unique effective divisor `D` with

    K_r=O(-7r) f(-D),
    delta:=degree D=Delta_r.                   (10)

Indeed `K_r` is torsion free as a subsheaf of a vector bundle; on the
smooth curve it is a line bundle. Its generic direction determines
the displayed saturated line. From the full exact sequence
`0->K_r->Sym^r N_C^*->L_r->0`, including torsion in `L_r`, one gets

    degree K_r=-7r rank K_r-Delta_r=-7r-Delta_r,

which proves the degree assertion. Torsion in a normal quotient is
therefore charged to `D`, rather than discarded in passing to the
saturation.

Multiplication by the two normal directions gives
`fV` as the generic degree-`r+1` relation space. By (9), that is its
entire generic relation space. Hence its saturation is exactly

    overline K_(r+1)=O(-7(r+1)) tensor fV.      (11)

This follows directly by intersecting the constant generic subspace
`k(C) tensor fV` with the ambient bundle. Choose a constant complement
of `fV` in `Sym^(r+1)V`; its projection detects any section outside
the stated saturation. Special-point torsion or elementary
modifications can make `K_(r+1)` smaller than (11), but cannot add an
element outside (11).

Let

    Q_f=Sym^(r+1)V / fV,
    o_f=[delta_ambient(f)] in H^1(O(-7)) tensor Q_f,

where `delta_ambient` is the quadratic derivation of the accepted
normalized normal transition. Choose the nonzero section `h_D` of
`O(delta)` with zero divisor `D`, determined up to a scalar. The
necessary obstruction condition is

    h_D o_f=0 in H^1(O(delta-7)) tensor Q_f.    (12)

In particular, the twist is `delta-7`, independent of `r`.

Here is a direct local lift and gluing proof. On the two standard
affine charts let the local coefficients of `h_D` be `h_U(z)` and
`h_V(W)`, with

    h_V(1/z)=z^(-delta) h_U(z).

These coefficients generate the inclusion of (10) into its
saturation. Locally choose ideal lifts, through normal degree `r+1`,

    P_U=h_U(z) f(u,v)+R_U(z,u,v),
    P_V=h_V(W) f(u',v')+R_V(W,u',v'),

where each `R` has homogeneous normal degree `r+1`. Such lifts exist
by the definition of `K_r`. They can be taken on each entire affine
chart: after choosing the chart's normal coordinates, the relevant
truncated ideal is a coherent module over that affine base, and the
surjection to `K_r` lifts its section because first cohomology
vanishes there. The lifts are required only modulo `I^(r+2)`.

Use the accepted scalar first normal transition
`(u',v')=z^(-7)((u,v)+quadratic terms)` and the moving base coordinate
`W=1/z+epsilon`, where `epsilon` has positive normal order. Multiplying
the second lift by `z^(7r+delta)` and expanding gives, modulo `I^(r+2)`
and multiples of `f` by normal linear forms,

    z^(7r+delta) P_V
       =h_U f+h_U delta_ambient(f)
          +z^(delta-7) R_V(1/z,u,v).          (13)

The additional term from the moving coefficient is
`z^delta h'_V(1/z) epsilon f`, of normal degree `r+1`;
it belongs to `fV` and is exactly why it disappears in this quotient.
Corrections to the scalar gluing unit likewise multiply `f` by a
normal linear form and disappear. Substituting `1/z` for `W` in
`R_V` changes it only in normal degree at least `r+2`, since `R_V`
already has degree `r+1`.

The difference between the expression (13) and `P_U` is an actual
ideal element with normal order at least `r+1`. Its symbol lies in
`K_(r+1)`, and hence in the saturation (11). Passing to `Q_f` gives

    h_U [delta_ambient(f)]
       +z^(delta-7)[R_V(1/z)]-[R_U]=0.

This is precisely the Cech coboundary equation for (12). The scalar
transition `z^(delta-7)` proves the asserted line-bundle twist.
The proof retains the actual divisor, possible torsion in `L_r` and
`L_(r+1)`, and the moving base parameter. It needs neither an ambient
retraction valid on all charts at once nor a formal splitting of the
thickening.

Finally factor `f=m^t H(m,ell)` over the algebraically closed field,
where `(m,ell)` is a constant basis and `H(0,1)=c!=0`. The coefficient
of `m^(t-1) ell^(r+2-t)` defines a constant functional on `Q_f`.
As in the binary factor calculation, the Leibniz rule sends the
quadratic discrepancy to

    t c h_m,

where `h_m in H^1(O(-7))` is the accepted line obstruction for `m`.
The same functional commutes with multiplication by `h_D`. Therefore
in characteristic zero (12) implies, for **each** linear factor,

    h_D h_m=0 in H^1(O(delta-7)).              (14)

Thus the already accepted divisor/pole annihilation condition for a
linear direction is forced for every factor of an arbitrary-degree
constant lowest relation. This generalizes the obstruction in normal
order without repeating hypersurface-degree cases. It is a necessary
condition; annihilation of these extracted line classes is not asserted
to suffice for lifting the full binary relation.

For a balanced conormal `O(-lambda) tensor V` on another rational
curve the identical proof replaces `7` by `lambda` throughout, giving
`h_D o_f=0` in `H^1(O(delta-lambda)) tensor Q_f`.

The two structural hypotheses remain essential. If the lowest generic
relation moves in `P(Sym^r V)`, its base derivative need not be a
multiple of `f` and contributes an additional term. If an independent
degree-`r+1` generic relation exists, (11) and the factor extraction
quotient must be modified. Neither stratum is excluded by this note.

## 9. Quadratic gap cost for a moving first relation

Added 2026-10-14. Status: **PROVED necessary defect inequalities**.
This argument has no constant-direction hypothesis and does not
require the generic initial ideal to be a graded complete intersection.

Retain `N_C^*=O(-7) tensor V` and the full kernels `K_j` and defects
`Delta_j` from Section 8. Suppose the first generic relation has degree
`r` and `rank K_r=1`. Its saturation is a line subbundle

    W=overline K_r subset Sym^r N_C^*,
    W=O(-7r-epsilon),  epsilon>=0.

After twisting by `O(7r)`, this subbundle gives the map of relation
directions

    phi:P1 -> P(Sym^r V),
    phi^* O(1)=O(epsilon).

The saturation ensures that the defining vector of degree-`epsilon`
sections has no common zero. Thus `epsilon` is exactly the degree of
this map, and a nonconstant relation direction has `epsilon>=1`.
For a unique effective divisor `D` one has

    K_r=W(-D),  delta:=degree D,
    Delta_r=epsilon+delta.                    (15)

Let `s>r`. Assume for every `j` with `r<=j<s` that the generic relation
space has no independent generator beyond the first one; explicitly,
with `t=j-r`,

    (K_j)_eta=(W)_eta Sym^t(N_C^*)_eta,
    rank K_j=t+1.                            (16)

The first equality is the precise generic-span hypothesis; it follows
when `s` is the degree of the next independent minimal generator of
the generic initial ideal. The range stops **before** degree `s`.
In this range the generic normal-layer rank is `r`, so these layers
are nonzero and their indices occur in the full defect budget.

Consider multiplication of symmetric normal forms:

    W tensor Sym^t N_C^* -> Sym^j N_C^*.

At each point of `C`, the line `W` is represented by a nonzero binary
form of degree `r`. Multiplication by that form is injective on the
space of degree-`t` binary forms, since the binary polynomial ring is a
domain. The map therefore has constant rank `t+1` on all fibers. Its
image is a saturated subbundle

    A_j= W tensor Sym^t N_C^*
       = O(-7j-epsilon)^(t+1).                (17)

By (16), the composition `K_j -> Sym^j N_C^* -> Sym^j N_C^*/A_j`
vanishes at the generic point. Its target is locally free, hence
torsion free; a generically zero morphism into that target is zero.
Consequently `K_j subset A_j`. Ideal multiplication of the actual
first relation `K_r=W(-D)` also gives

    A_j(-D) subset K_j subset A_j.            (18)

In particular `overline K_j=A_j`. The quotient `A_j/K_j` is a finite
torsion sheaf, of length `t_j`. The inclusions (18) imply

    0<=t_j<=(t+1)delta,
    t_r=delta.                               (19)

All torsion in the normal quotient `L_j` is still retained. Taking
degrees in the full kernel exact sequence gives
`degree K_j=-7j rank K_j-Delta_j`. Taking degrees in
`0->K_j->A_j->A_j/K_j->0` and using (17) therefore gives the exact
formula

    Delta_j=(t+1)epsilon+t_j,   r<=j<s.       (20)

Hence, writing `k=s-r`, the full nonnegative defect budget satisfies

    Delta >= sum_(j=r)^(s-1) Delta_j
          = epsilon k(k+1)/2 + sum_(j=r)^(s-1) t_j
          >= epsilon k(k+1)/2 + delta.        (21)

The final `+delta` uses `t_r=delta`; omitting it gives the proposed
weaker bound `Delta>=epsilon k(k+1)/2`. Thus a moving first relation
forces at least `k(k+1)/2` units of global defect across a gap of length
`k` before the next independent generic relation. This is uniform in
the hypersurface degrees and in the first normal relation degree.

The mechanism distinguishes two costs: moving the generic direction
charges `(t+1)epsilon` at every layer in the gap, whereas the actual
coefficient divisor is represented by the torsion lengths `t_j` and
need not be charged at its maximum possible value in every layer.
No assertion `t_j=(t+1)delta` is made.

For a balanced conormal `O(-lambda) tensor V` on another rational
curve the same proof replaces `7` by `lambda`; formulas (15)--(21)
are unchanged. The result requires the rank-one first relation and
the generic-span range (16). It supplies a lower defect bound rather
than an exclusion of every positive-defect thickening.

---

<a id="source-2026-10-13-generalization-thick-relation-obstruction-independent-auditmd"></a>
## Constant initial relations and the strict C0 socle budget

The relation-lifting and factor-extraction argument assumes the established P-010 nonzero quadratic direction classes. Its positive-defect theorem requires the constant conormal-algebra quotient and the next-order relation hypothesis stated below.

### 1. Verdict

The argument is valid. It excludes every zero-defect equality model for
C0 in characteristic zero simultaneously, and proves a positive degree
defect for a unique first initial relation whenever no independent
initial relation appears at the next normal order.

The essential hypothesis is the constant quotient map from the actual
conormal algebra, rather than an abstract isomorphism of graded fibers.
The earlier equality theorem supplies that hypothesis. No assertion
that the filtered embedded neighborhood splits is needed.

### 2. General relation-obstruction theorem

Let C = P1 be smoothly embedded in a smooth threefold, with

    E = N_C^* = O(-lambda) tensor V, dim V=2.

Let K be the ideal of an embedded thickening Y with reduced support C.
Suppose its initial ideal has

    in(K)_r = O(-lambda r) tensor k f,
    in(K)_(r+1) = O(-lambda(r+1)) tensor fV,

for a fixed nonzero binary form f of degree r >= 1. Thus f is the unique
first relation, and the next normal order has only its linear multiples.
Let h_m in H1(O(-lambda)) denote the quadratic embedded obstruction
associated to a constant linear direction m in V.

Then for every factor m of f of multiplicity t whose image in the field
is nonzero,

    h_m = 0.                                   (A)

In characteristic zero every factor satisfies this conclusion. Hence
if every h_m is nonzero, the displayed initial-relation pattern is
impossible for every r simultaneously.

### 3. Relation lifting in the two-chart normal frames

Choose the two usual affine charts of P1 and ambient formal normal
parameters u,v lifting its fixed balanced conormal frame. On the overlap
write the transition through quadratic order as

    (u',v') = z^(-lambda)[(u,v)+(q_u,q_v)] mod I_C^3.

Let delta = q_u partial_u + q_v partial_v. The second chart base
coordinate W equals 1/z modulo I_C; it need not equal 1/z in the
embedded neighborhood.

The definition of the initial relation and affine coherent lifting
provide local ideal elements

    P_U = f(u,v)+R_U(z;u,v),
    P_V = f(u',v')+R_V(W;u',v') mod I_C^(r+2),

where R_U,R_V have normal degree r+1. Multiplying P_V by the chosen
unit z^(lambda r) preserves membership in K. Its expansion is

    z^(lambda r)P_V
      = f + delta(f) + z^(-lambda)R_V(1/z;u,v)
        mod I_C^(r+2).

The moving base coordinate creates no omitted term: substituting 1/z
for W changes R_V by normal order at least r+2. The polynomial f is
constant, so there is no derivative of a coefficient function in its
degree-r symbol. A first-normal correction to the scalar transition or
to the chosen leading lift produces a multiple of f by a linear form.

Subtracting P_U from the normalized P_V gives an ideal element of
normal order at least r+1. Its degree-(r+1) symbol belongs to fV.
Therefore

    [delta(f)] = 0
       in H1(O(-lambda)) tensor [Sym^(r+1)V/fV].  (B)

Changing either local lift only changes its representative by a Cech
coboundary. This proves (B) for the actual embedded ideal, with every
moving-coordinate contribution accounted for at the relevant order.

### 4. Repeated-factor extraction

Factor f = m^t H, with H mod m = c ell^(r-t), c != 0, and ell a
constant complement to m. Take the coefficient functional extracting

    m^(t-1) ell^(r+2-t)

from Sym^(r+1)V. It kills fV because every element of fV is divisible by
m^t. Applying the Leibniz rule gives

    delta(f) = t m^(t-1) H delta(m) + m^t delta(H).

The extracted coefficient is t c times the coefficient of ell^2 in
delta(m) modulo m. That is exactly the quadratic direction cocycle h_m.
All spaces have the same scalar transition z^(-lambda), so this constant
coefficient functional induces a map on the Cech cohomology in (B).
Its image is t c h_m. For t nonzero in the field, (A) follows.

This argument handles every repeated factor. It does not assume that
the root set is reduced or infer a bound on higher contact from the
first tangent cone. In positive characteristic, a factor with
multiplicity divisible by the characteristic is invisible to this
first derivative; no exclusion is claimed there.

### 5. Uniform consequence for C0 equality

The accepted P-010 premise says h_m != 0 for every constant direction
m on C0 in characteristic zero. The accepted full socle equality gives
the actual constant graded CI

    k[u,v]/(f_r,g_s), r <= s,
    ab = 4rs,
    4(a+b) = 7(r+s),
    d = r+s-2.

Its ordinary hypersurface degree discriminant implies

    49(s-r)^2 >= 60rs.

Thus r=s is impossible. If s=r+1, the left side is 49 while the right
side is at least 120. Hence s >= r+2, so the first two initial relation
spaces are precisely k f_r and f_r V. Every f_r has a linear factor
over the algebraically closed field. The theorem above contradicts the
accepted nonzero direction class.

Therefore every complete-intersection thickening of C0 in
characteristic zero has

    mu = 7d+14-4(a+b) > 0,
    n mu = 7 Asym + 2 Delta, n=ab/4.             (C)

This applies to the entirely thick and order-one branches. It excludes
all equality models at once, independently of the degrees of their
hypersurfaces or the degree of the first relation. For the retained
entirely thick (a,b)=(6,8) pair, d=6 is excluded and hence d >= 7,
mu >= 7 by this proof. [R-0157](../../results/singleton_extremal_loewy_bounds.md) now gives d >= 8 and mu >= 14. Positive-defect models remain unresolved.

### 6. New extension beyond equality: the first relation pays a defect

For any C0 presentation, put

    K_j = ker(Sym^j N_C^* -> L_j).

The kernel is a vector bundle on C0. The exact sequence, with torsion
in L_j retained, gives

    deg K_j = -7j rank K_j - Delta_j.           (D)

Suppose rank K_r = 1 and rank K_(r+1) = 2. The first assumption says
there is a unique initial relation in degree r; the second says its
linear multiples are the only relations at degree r+1. If Delta_r = 0,
twisting K_r by O(7r) gives a degree-zero line subbundle of a trivial
bundle on P1. It is O and its inclusion is a fixed nonzero binary form f.

Multiplication by the conormal bundle gives an injection

    O(-7(r+1)) tensor fV -> K_(r+1).

Its source and target have rank two. Their determinant degree
difference equals -Delta_(r+1) by (D), and also equals the nonnegative
length of their torsion cokernel. Since Delta_(r+1) >= 0, both are zero.
Thus K_(r+1) is exactly the constant bundle fV.

Sections 2--4 now contradict the accepted nonzero direction class.
Therefore, in characteristic zero,

    rank K_r = 1, rank K_(r+1) = 2
        imply Delta_r >= 1.                   (E)

No generic Gorenstein associated graded algebra, no zero total defect,
and no bounded degree pair is assumed in (E). This is a strict local
cost in the global degree/torsion budget. For example, inserting (E)
into (C)'s original nonnegative budget gives n mu >= 7 Asym + 2 whenever
these relation-rank hypotheses hold.

### 7. Fixed-direction effective-divisor extension

There is a further valid conditional extension. Suppose the generic
first relation direction is a fixed f, but

    K_r = O(-7r)(-D) tensor k f

for an effective divisor D, and rank K_(r+1) = 2. Since K_(r+1) has
generic direction fV and is a subsheaf of the conormal bundle, it is a
subsheaf of O(-7(r+1)) tensor fV globally. Projection to the quotient
by this saturated constant bundle annihilates its next-order symbols.
Relation lifting as above therefore gives an obstruction in

    H1(O(D-7)) tensor [Sym^(r+1)V/fV].

The new leading coefficient is the defining inclusion section of D.
The moving-base derivative of that coefficient contributes a multiple
of f and disappears in this quotient. Factor extraction gives, for
every factor m of invertible multiplicity,

    h_D h_m = 0 in H1(O(D-7)),                 (F)

where h_D is the section defining D. Thus the familiar pole-clearing
condition extends from a linear direction to every factor of an
arbitrary constant binary first relation. Here deg D = Delta_r by (D).

Any claimed numerical lower bound on deg D beyond (E), or restriction
on how many distinct factors f can have for a given deg D, must use the
specific apolar kernels of the accepted h_m classes. Such apolar claims
are not needed for the uniform equality exclusion proved above.

The accepted kernel descriptions cited in
`2026-10-06-localcoh-constant-direction-apolar.md` give the stronger
small-divisor classification now recorded in Section 6 of
`2026-10-13-generalization-thick-equality-extension.md`. Those accepted
kernels are used as inputs. The new comparison of their possible
common divisors was independently checked:

* No nonzero divisor of degree at most one annihilates a direction.
* A mixed finite direction theta != 0 first has a degree-three
  annihilator, uniquely proportional to st(t+2 theta s).
* The two endpoint directions require a divisor divisible by t^2 or
  s^2, respectively.

The mixed cubic has each endpoint only once, so it cannot kill either
endpoint class. Distinct mixed directions have nonproportional unique
cubics. A divisor killing both endpoint classes is divisible by s^2t^2
and has degree at least four. Therefore, under the fixed-direction
first-relation hypotheses,

    Delta_r >= 2;
    Delta_r <= 3 forces f to be a power of one linear form;
    f with at least two distinct linear factors forces Delta_r >= 4.

At degree two the single direction must be an endpoint, with its
doubled endpoint divisor. At degree three a mixed direction has the
unique divisor [0]+[-2 theta]+[infinity], while an endpoint has its
doubled endpoint plus one additional point. This is a necessary
classification of support directions and divisors, not a proof that
any surviving model has all higher obstructions zero.

### 8. Boundary of the result

The fixed-first-relation argument controls the next actual normal layer. A new independent relation in degree \(r+1\), a moving projective direction of the first relation, or positive defects clearing the cohomological class are separate surviving strata. They are not excluded, and the fixed-curve STCI question remains open.

