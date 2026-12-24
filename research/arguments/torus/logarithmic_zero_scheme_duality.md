# Normal determinant, residue pairing and critical-value volume

Use the [stable test-curve construction](stable_marked_test_curve_pullback.md)
with \(N\ge2\) finite labels and infinity as the actual \(N+1\) punctures.
Over an algebraically closed field of characteristic zero let
\(\pi:\mathcal C\to B=\overline M_{0,N+1}\) be the universal curve.
We also use its pullbacks, distinguishing the base tangent bundle
as in (4) below. Write \(\partial B\) for the boundary on the universal
base, \(\Sigma\) for the markings, \(\mathcal L=\omega_\pi(\Sigma)\).
Take positive integral weights \(n_i\) at the finite labels,
\(-m=-\sum n_i\) at infinity. Their relative logarithmic character
has the unique residue section \(\Omega\in H^0(\mathcal C,\mathcal L)\).
As proved in the cited owner, \(\Omega\) has nonzero residues at
every special point, because an edge away from infinity cuts off
a nonempty positive set. Thus its zero divisor \(D\) is finite flat
of degree \(N-1\) and lies in the smooth unmarked locus, also on
broken fibers. This needs no CI hypothesis.

The additional information here is the square normal-map cokernel,
a fixed pairing on the zero scheme that survives multiplicities,
and a different trace discriminant whose square-root volume is
computed by critical values. Only the final comparison with
homogeneous adjoints requires an actual CI.

## The normal determinant and its cokernel

Put \(V=k^N\) (the Lie algebra of the kernel torus in the finite-label
character frame), \(n:V\to k,\ n(b)=\sum n_i b_i\), and \(U=\ker n\).
The connected kernel of the cycle character has Lie algebra \(U\).
By [Keel–Tevelev, Lemma 2.3 and Corollary 2.7](https://arxiv.org/pdf/math/0507093)
residues identify \(\pi_*\mathcal L=V^\vee\otimes\mathcal O_B\) and
evaluation is surjective. On each stable component this can also be
seen directly: any balanced special-point residues there extend to
the tree by distributing each node residue among the marks on the
far side. The complete log-canonical system on that component has no
base point.

Dualizing evaluation gives the locally free quotient
\[
 0\to\mathcal L^{-1}\xrightarrow{\iota}V\otimes\mathcal O_{\mathcal C}
      \to\mathcal N_{\log}\to0.
\]
This defines the relative logarithmic normal bundle used here,
including on broken fibers. Its toric interpretation uses the
log-smooth universal family and the kernel multiplication geometry
in the stable test-curve owner. On a smooth chart with mark positions
\(\tau_i\), \(\iota(\partial_T)=(1/(T-\tau_i))_i\), and \(n\iota=\Omega\)
in the dual frame. Project \(U\otimes\mathcal O\) into \(\mathcal N_{\log}\).
Completing a basis of \(U\) by a vector of \(n\)-value one identifies
\[
 \det\mathcal N_{\log}\otimes(\det U)^\vee\simeq\mathcal L,\qquad
 \det(U\otimes\mathcal O\xrightarrow{\gamma}\mathcal N_{\log})=\Omega
\]
up to ordering convention. Quotienting first by \(U\) gives
\[
 \boxed{0\to U\otimes\mathcal O_{\mathcal C}\xrightarrow{\gamma}
       \mathcal N_{\log}\to\mathcal O_D\to0.}
 \tag{1}
\]
The first map is injective on sheaves because the local equation
\(\Omega\) is regular. The cokernel has local length equal to the
zero multiplicity. For a zero \(\zeta\) on a smooth fiber the
*fiber* kernel is the line spanned by
\(b_i^\zeta=1/(\zeta-\tau_i)\). On a collision tail with
\(T=c+S\xi\) the surviving vector has entries \(1/(\xi-h_i)\)
inside the cluster and zero outside. Thus the normal relation
matches the [homogeneous adjoint](logarithmic_adjoint_lifting.md)
at either kind of zero, retaining scheme multiplicity even when
the kernel remains one-dimensional.

## The fixed pairing on sections at the moving zeros

Write \(p:D\to B\) and
\[
 \alpha_b=\sum_i n_i b_i\,d_{\rm rel}\log(T-\tau_i),\qquad b\in U .
\]
On the universal stable curve this denotes the unique meromorphic
differential with the indicated finite residues and zero at infinity,
and signed cluster sums at nodes. The exact sequence
\(0\to\mathcal O_{\mathcal C}\xrightarrow{\Omega}\mathcal L
\to\mathcal L|_D\to0\) and \(R^1\pi_*\mathcal O_{\mathcal C}=0\) give
\[
 U\otimes\mathcal O_B\xrightarrow{\sim}p_*(\mathcal L|_D),
                     \qquad b\longmapsto\alpha_b|_D .
 \tag{2}
\]
Indeed the forms with zero residue at infinity complement the line
of \(\Omega\), since \(m\ne0\). On each fiber the pairing is
\[
 \boxed{-\sum_{\zeta\in|D|}\operatorname{Res}_\zeta
                 \frac{\alpha_b\alpha_c}{\Omega}
        =\sum_i n_i b_i c_i,\qquad b,c\in U.}
 \tag{3}
\]
Here the sum is over the support, but the residue includes all jets
at a multiple zero. The ratio is a meromorphic differential
on each normalized component. At a finite mark its residue is
\(n_i b_i c_i\); at infinity it is zero. At a node opposite
residues on the two branches give opposite residues for the
ratio (all denominators there are nonzero). Summing the ordinary
residue theorem on the components proves (3), including broken
fibers. The diagonal pairing with weights \(n_i\) is nondegenerate
on \(U\): its orthogonal complement is the vector of ones, which
is not in \(U\). Thus the pairing on (2) is perfect on every
fiber. This is the one-dimensional master-function residue pairing
([Varchenko, §4, Lemma 4.7, Theorems 4.8 and 4.12](https://arxiv.org/pdf/1210.3802)
for distinct points and nonzero total weight); the componentwise
proof gives the additional stable form without requiring simple zeros.

For simple zeros the diagonal summands in (3) are nonzero constants
times products of the functionals \(b\mapsto\sum_i n_i b_i b_i^\zeta\).
By (2) these span the dual, and the vectors \(b^\zeta\) form an
orthogonal basis of \(U\). When zeros coincide, the restrictions
to the nonreduced scheme, including jets, replace the pointwise
basis. The perfection here is a duality on sections, not the
ordinary trace pairing on functions of the finite scheme.

## The trace algebra of the zeros and logarithmic Kodaira–Spencer

On the universal base \(B=\overline M_{0,N+1}\) push forward
\[
 0\to\mathcal L^{-1}\xrightarrow{\Omega}\mathcal O_{\mathcal C}
                       \to\mathcal O_D\to0 .
\]
Stability gives \(\pi_*\mathcal L^{-1}=0\), and genus zero gives
\(R^1\pi_*\mathcal O_{\mathcal C}=0\). The universal logarithmic
Kodaira–Spencer isomorphism
([Hacking, *The moduli space of curves is rigid*, Lemma 3.1](https://msp.org/ant/2008/2-7/ant-v2-n7-p03-p.pdf))
identifies \(R^1\pi_*\mathcal L^{-1}\) with \(T_B(-\log\partial B)\).
This applies to the stable genus-zero *universal* family in
characteristic zero. Hence
\[
 \boxed{0\to\mathcal O_B\to p_*\mathcal O_D\to
                     T_B(-\log\partial B)\to0 .}
 \tag{4}
\]
The normalized algebra trace splits (4) as vector bundles. Its
determinant identifies \((\det p_*\mathcal O_D)^\vee\) with
\(\omega_B(\partial B)\). The determinant of the ordinary trace
pairing on this finite flat algebra is therefore the section
\[
 \boxed{\operatorname{disc}(D/B)\in
 H^0(B,\omega_B(\partial B)^{\otimes2}).}
 \tag{5}
\]
The trace-pairing discriminant criterion
([Stacks, 49.3](https://stacks.math.columbia.edu/tag/0BVH)) implies
vanishing precisely where the zero scheme of the fiber is
nonreduced. This differs from the everywhere perfect pairing (3).
There is **no automatic discriminant factor at a collision of
poles** after stable reduction: a maximally degenerate tree has
one simple zero on each three-point component, with all zero
points disjoint and away from nodes, so (5) is nonzero there.
Under pullback along a classifying map, the line and the
discriminant pull back from \(B\); (4) does not identify the
quotient with the tangent sheaf of an arbitrary base.

## Critical values compute the volume on the simple-zero locus

On a smooth marked curve where \(r=N-1\) zeros are simple, order
\(\zeta_1,\ldots,\zeta_r\) locally in the étale topology and put
\(P(T)=\prod_i(T-\tau_i)^{n_i}\). The critical-value ratios
\(P(\zeta_j)/P(\zeta_r)\) are invariant under simultaneous affine
change of \(T,\tau_i\) preserving the distinguished infinity.
Define the \(r-1\) base one-forms
\[
 \beta_j=d\log\frac{P(\zeta_j)}{P(\zeta_r)}
       =-\sum_i n_i(b_i^{\zeta_j}-b_i^{\zeta_r})\,d\tau_i.
 \tag{6}
\]
Differentiation of the critical value kills the change of the
critical point by \(\Omega(\zeta)=0\). The two identities
\(\sum_i n_i b_i^\zeta=0,\ \sum_i n_i\tau_i b_i^\zeta=-m\)
show that these forms kill the infinitesimal translation and
scaling directions.

The smooth-locus tangent-to-critical-algebra map is already given by
[Varchenko, §4.8, Lemma 4.16](https://arxiv.org/pdf/1210.3802):
for distinct poles its map of position directions to the full
critical algebra is surjective with translations as kernel, even
at multiple zeros. In our \(\tau_i\) convention scaling maps to
the nonzero constant \(-m\) with the positive reciprocal convention
(and \(+m\) with the negative convention below). More explicitly,
for a motion \(\dot\tau\) the inverse
of the connecting map in (4), modulo constants and up to the
choice of sign, consists of the values on \(D\) of
\(h(T)=-\sum_i n_i\dot\tau_i/(T-\tau_i)\).
Use the lift \(h\) of its restrictions off the poles and zero
near them in the connecting homomorphism. The ratio \(h/\Omega\),
interpreted as a vector field, extends near each finite mark
with value \(-\dot\tau_i\partial_T\) and vanishes at infinity.
It gives the usual Čech class of the displacements, with
possible common sign from the connecting convention. Differences
of these values give coordinates on the split algebra modulo
constants. This identifies the coframe with the canonical quotient (4).
The additional extension over the stable boundary uses Hacking’s
logarithmic Kodaira–Spencer theorem as above; the coframe of
pointwise critical-value ratios is only asserted at simple zeros.
The unit and the first \(r-1\) point
idempotents form a basis of the algebra whose trace determinant
is one (the change from the idempotent basis has determinant
\(\pm1\)). Thus on this locus (5) is
\[
  (\beta_1\wedge\cdots\wedge\beta_{r-1})^{\otimes2}.
\]
The ordered volume changes sign under an odd permutation of the
zeros but its square descends. No coframe of these individual
values is claimed at repeated zeros. There the scheme and trace
discriminant still exist.

## Comparison with the two original equations

When the weights and positions arise from an actual homogeneous
CI with entire translated-quartic support, use
\(d=a+b-4,\ e=d+2,\ R=k[z,x,y,w]/(F,G)\) and its finite free
projection algebra over \(k[z,w]\). The [common normalization of the homogeneous residue functional](embedded_jacobian_endpoint_cuts.md#1-fixing-the-equation-and-the-two-ends)
\(\lambda\) of degree \(-e\) gives \(\lambda(J_i)=4n_i\), and
\(zwH_b=\sum b_iJ_i\) for the adjoints (1) in
[the homogeneous lifting account](logarithmic_adjoint_lifting.md).
Then the right side of (3) is \(\lambda(\sum_i b_i c_i J_i)/4\);
this is a coordinatewise product of **weights**, not a product
of socle classes. On the plus pencil \(\tau_i=q_i+Sh_i\),
\(x^4J_i=h_i z^3 wJ_i\) by the orbit binomial. Thus
\(zw\lambda(x^4H_b)=4 z^3w\sum n_i h_i b_i\).
On the smooth simple-zero locus the pullback of (6) to this
pencil is explicitly
\[
 \beta_j(\partial_S)
 =-\frac{\lambda(x^4(H_{b^{\zeta_j}}-H_{b^{\zeta_r}}))}{4z^2}.
 \tag{7}
\]
The quotient is a scalar; similarly
\(\lambda(xyH_b)/4=\sum n_i q_i b_i\).
These formulas evaluate **individual one-forms**, not an
arbitrary-degree volume along a curve (a pulled-back wedge of
degree above one vanishes).

For a fixed pair, the two ordered generators trivialize
\(\omega_Y(-d)\); a homogeneous generator change with invertible
determinant \(c\) multiplies the Jacobian representatives by \(c\)
and the adjunction frame by \(c^{-1}\). Thus their dualizing
sections are independent of this choice. A universal projective
family of equation pairs can instead carry a base twist:
on its proper-intersection open in the product of the two
projective equation spaces, relative adjunction gives
\(\omega_{\mathfrak Y/B_{\rm eq}}(-d)=
p_{\rm eq}^*\mathcal O_{B_{\rm eq}}(1,1)\). No separate
normalization of each branch is allowed, and a fixed-pair frame
does not trivialize this universal line.

**Limitations.** (1)–(6) apply to every positive weight vector
independently of actual CI realization; (7) is a comparison when
such a realization exists. For a singleton there are only two
actual punctures, no stable universal moduli space of the stated
type, and the two-pole section has no zeros. Passing to the trace
or socle annihilates nilpotents, so these comparisons do not
test all simultaneous source constraints or exclude singleton
support.

**Source comparison.** STCI-log-normal-determinant.md: the weight
and adjunction formulas and positive weighted finite flat divisor
have prior owners in the marked Jacobian and stable pullback
accounts. The remaining distinct content is the normal-map
cokernel (1), perfect residue pairing (2)–(3), log KS quotient
and trace discriminant (4)–(5), simple-zero critical-value
coframe (6), and actual-pencil comparison (7). The universal
adjunction base twist is retained to distinguish fixed-pair
normalization from the projective parameter family.
