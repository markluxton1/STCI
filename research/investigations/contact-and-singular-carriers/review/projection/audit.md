# Independent review of the marked-plane criterion

I reconstructed the following two proof routes against read-only STCI
commit 1132587e7c8522d30556664d9b88dfd2c5e3aec1. The base field is
algebraically closed of characteristic zero and the embedding is the
fixed rational quartic. I found no remaining mathematical obstacle in
the stated scope, with the qualifications below.

| Reviewed note | SHA-256 |
| --- | --- |
| [Hyperplane potential](../../projection/hyperplane-potential.md) | 5bf3bbf3e042a05e060c2226ca0b7add92c96d64604bea0d15a98d683c07840c |
| [Pencil orders](../../projection/pencil-order.md) | c17af9c2b88caecf18305534eda98ea4513e63ab3d1655d494d4e8a0da04efbd |

## Residues, potentials and actual equations

I checked the individual residue by principal parts in the truncated
two-normal-coordinate algebra, including the total derivative from
moving the marked root. At a simple collision the coefficient of
\((x-y)^{1-2q}\) for a numerator over \(P_H^q\) is
\((-1)^{q-1}\binom{2q-2}{q-1}\) times the value of the numerator
divided by \(c^q\). The pure normal powers span the generic top layer.
This proves injectivity for every positive residue index. The derivative
kernel and its dual trace lattice give the stated dimension for the
index-one target, including \(r=0\).

The two affine three-space charts give compatible primitives after
subtracting one constant, and the trace fixes the remaining constant.
The Euler recursion, the sharp odd order after successive transverse
derivatives, and the converse gluing by injectivity at residue index
two give (1). The lower and higher derivative orders together give
(2) for every homogeneous equation. Purity makes the section
annihilator saturated. For a proper pair, finite duality and CI
adjunction force the section to become a nonzero constant on the
whole intersection at the specified degree sum. Its annihilator
there is zero. Conversely generic length bounds the power of the
nilradical everywhere by purity. This verifies the equivalence and
uniqueness up to scalar, without an extra generic-rank assumption.

## Projection orders and exceptional pencils

The order inside the universal incidence follows by Taylor
independence of the lifted parameter, independence of the branch
basis on a general fiber of the discriminant, and reflexivity of
the two original vector bundles. On a general pencil the six
singularities are of type \(A_{2r}\) for \(r\ge1\). The example
\(X=2C\) on the quadric shows how the restricted inclusion can lose
rank at a particular ordinary tangency.

For an arbitrary branch of contact \(e\ge2\), the polynomial
primitives in the supplement specialize to distinct powers ending in
\(t^{e(r+1)-1}\). They are independent precisely when this last power
survives. With \(L=(J^r)^{\mathrm{sat}}\), purity gives \(JL=0\).
Torsion freeness of \(A/L\) gives \(L\cap sA=t^eL\), proving the
equivalence in (5) even if the other layers have torsion. The class of
\(v\) in \(J/(tJ+J^2)\) is the image of the framed conormal covector.
For a CI the saturated last layer is the socle. Its top tensor has the
stated bidegree. The saturated perfect pairing at length nine yields
\(D_8=2D_4\) as divisors.

Differentiating the root difference uses
\(\partial_{h_0}(x-y)\sim -2/(c(x-y))\). Comparing the two leading
coefficients gives exactly (6), including the factor \(-r!\) when
\(r=\sigma\). The extension to higher tangencies follows via the
regular top tensor. For a primitive multiple of length \(m\ge2\),
formal Morse splitting and distinct powers in the finite binomial
series give (7), with exponent zero when \(\phi=0\). The kernel
direction assertion requires \(m\ge2\). The reduced case is separate.

## Evidence and limits

I checked the conormal transition, discriminant, sextic order bound,
saturated perfect pairing, earlier marked-apolar criterion and tame
projection comparison at their cited repository proof owners. I
checked the relevant inputs on [curve duality](https://stacks.math.columbia.edu/tag/0E31),
[finite duality](https://stacks.math.columbia.edu/tag/0AWZ),
[formal étaleness](https://stacks.math.columbia.edu/tag/00UP) and
[reflexive modules](https://stacks.math.columbia.edu/tag/0AVB).
The comparisons in [Bandlow–Musiker, §5](https://arxiv.org/pdf/0707.3174),
[Fabre, §2](https://arxiv.org/pdf/1002.4211) and
[Elias–Rossi, Theorem 3.11](https://arxiv.org/pdf/1705.05686)
support the stated context. I make no literature priority claim.

I contributed the doubled-curve witness, the arbitrary-branch
primitive calculation and the derivative comparison during review.
My separate [coefficient and annihilator checks](top-derivative.md)
are offered for independent verification. The criterion does not
decide the existence of a coprime pair in the prescribed differential
kernel. The unrestricted STCI problem remains open.
