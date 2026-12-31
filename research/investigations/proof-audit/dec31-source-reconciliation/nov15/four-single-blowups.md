# Four single blowups in the genus-two bisection case

**Historical proposal, unaudited.** The [source at lines 253–264](https://github.com/markluxton1/STCI/blob/37a565d1f6e4dda79cf3c3765da464672685e645/research/supplements/GENUS_TWO_BISECTION_THREE_CENTER_PROOF.md#L253-L264) limits its audit to sections 1–4. Its section 5 below is an alternative argument for a remaining partition, independent of the later [ribbon treatment](../../../../arguments/carriers/genus_two_bisection_proof.md). Read its last paragraph for the unresolved steps. The stated verdicts belong to the source.

## Historical hypotheses

[Lines 266–289](https://github.com/markluxton1/STCI/blob/37a565d1f6e4dda79cf3c3765da464672685e645/research/supplements/GENUS_TWO_BISECTION_THREE_CENTER_PROOF.md#L266-L289)

#### 1. Precise input and verdict

Use the characteristic-zero notation of the
[second-pencil audit](https://github.com/markluxton1/STCI/blob/37a565d1f6e4dda79cf3c3765da464672685e645/research/supplements/GENUS_TWO_BISECTION_PROOF.md#source-2026-10-10-session-genus-two-bisection-second-pencil-independent-auditmd).
There is a smooth weak degree-four del Pezzo surface V, with connected
rational pencils f and c satisfying `-K_V=f+c` and `f.c=2`. The smooth
minimal resolution M is obtained from V by four point blowups disjoint
from the actual smooth curve c, including every infinitely near center.
For a hypothetical lambda-zero mate,

    Z_t=(k_t/2)F_t-R_t,

is an actual equality of rational divisors, with full scheme-theoretic
fiber multiplicities. The positive support of Z consists of
sigma-exceptional vertical (-2)-curves. A contacted exceptional graph
has only one transverse c-contact, and the actual pullback of a local
uniformizer supplies a positive integral anti-nef exceptional cycle
whose coefficient at that contact is one.

The three-blowup note is accepted at exactly this scope: **every fiber
with k_t=3 is impossible**. Combining it with the independently checked
[even-count exclusion](https://github.com/markluxton1/STCI/blob/37a565d1f6e4dda79cf3c3765da464672685e645/research/supplements/GENUS_TWO_BISECTION_EVEN_FIBER_PROOF.md)
leaves only `[1,1,1,1]`. This conclusion does not yet use conductor power
descent, the splitting of the conductor, or the fixed embedding of C0.

## Separate proposal

[Lines 365–409](https://github.com/markluxton1/STCI/blob/37a565d1f6e4dda79cf3c3765da464672685e645/research/supplements/GENUS_TWO_BISECTION_THREE_CENTER_PROOF.md#L365-L409)

#### 5. Proposed global route for the four-single-blowup partition

The following additional route is supplied to the root for a separate
audit; it is not needed for the accepted Sections 1--4.

The finite double cover `W->P1_f x P1_c` has branch equation of bidegree
(2,2), quadratic in the second coordinate. Its discriminant is a
nonzero degree-four section on the f-base. Nonzeroness follows from
the integral smooth general f-fiber. Each supported k=1 fiber must
already be degenerate on V: an irreducible square-zero component would
have positive Z coefficient after only one hit and would have square
-1 rather than -2. Four distinct supported fibers therefore require
four discriminant zeros. Degree four forces each zero to be simple.

A simple discriminant zero gives a nonzero quadratic with one double
root, and the total double-cover surface is regular at the corresponding
node. Every degeneration is thus a simple reduced nodal conic. In
particular the branch curve is smooth: a singular branch point would
give a discriminant zero of multiplicity at least two. A smooth branch
divisor of class (2,2) is connected and hence irreducible; it is a smooth
genus-one curve. The local node blowup is forced, and each of the four
nodes lies on the ramification curve of the double cover.

The ramification curve on V is the anticanonical divisor `-K_V=f+c`.
Its proper transform through the four node blowups is an effective
integral anticanonical divisor on M and remains a smooth genus-one
curve. The actual ambient conic model supplies an effective divisor
`D_M=-K_M`, pulled back from the entire conductor. The
[unique-anticanonical-section argument](https://github.com/markluxton1/STCI/blob/37a565d1f6e4dda79cf3c3765da464672685e645/research/chapters/QUARTIC_CARRIER_TECHNICAL_PROOFS.md#15-genus-two-conductor-line-positions-on-the-fixed-quartic)
would identify D_M with this irreducible genus-one curve. To check that
argument directly, tensor the basepoint-free f-pencil sequence by -K.
An effective section of `-K-f` would write `L=2f+T` and impose a
nonzero quadric equation on the actual quartic image via three squares.
Thus `H0(-K-f)=0`. Two independent anticanonical sections would then
give four independent products with the two f-sections, a basis of
`H0(L)`, and a Segre quadric on the image. Hence `h0(-K)=1`.

If the entire upstairs conductor has already been proved reduced split
with two rational components, its pulled-back divisor cannot be the
single irreducible genus-one curve just obtained. This would exclude
`[1,1,1,1]` and complete an alternative structural bisection exclusion.
The discriminant-to-entire-conductor identification, and any possible
horizontal contraction, should be checked explicitly before relying on
this argument. A separate global Cartier-double-ribbon obstruction is
currently under independent audit and may supersede this longer route.
