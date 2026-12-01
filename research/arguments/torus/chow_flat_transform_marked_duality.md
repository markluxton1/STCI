# Marked duality on the actual Chow flat transform

Work over an algebraically closed field of characteristic zero. Start
with an actual proper homogeneous CI whose entire cycle is a sum of
translated quartics, its full intrinsic degeneration, and the finite-flat
cyclic transform \(\mathscr Q\) on \(W\) from
[HF6--HF8](chow_hilbert_symplectic_form.md#5-a-flat-transform-retaining-the-actual-degeneration).
The ordered equations supply a regular inverse-duality map, with fixed
degree and character, even when their residue functional acquires a pole.
An actual exceptional quartic family exhibits exact cancellation between
that pole and the marked Jacobian's zero. This gives no new universal
vanishing class for \(h_1\).

## 1. What the existing source comparisons already retain

The relevant prior results distinguish the following structures.

| Actual source structure | Existing result and limit |
| --- | --- |
| Marked Koszul complex and support homotopy | [MC1--MC10](marked_residual_complex_comparison.md) retain the equations, central Tor error and differentiated markings. The homotopy kills a positive-degree multiple of the target; the mixed cofactor correction does not disappear. |
| Relative Gorenstein residue | [The first-jet bridge](spectral_jacobian_first_jet_bridge.md#4-the-first-moment-is-a-perfect-residue-pairing-of-first-jets) gives a perfect generic pairing. [Specialization](../normal-geometry/source_specialization_and_linkage.md) does not extend it as a perfect boundary pairing. |
| Full intrinsic ideal and embedded corrections | [The exceptional quartic limit](quartic_hilbert_chow_limits.md#chow-closure-and-full-opposite-limits) and [DG1](chow_spectral_directional_filtration.md#an-actual-boundary-with-an-acm-pure-hull) show why the two initial equations need not present the full limit. |
| Actual multiplication and its first-order trace | [SD8--SD9](chow_section_parity_defect.md#5-only-the-first-order-pairing-needs-to-vanish) identify the scalar cancellation; the natural Rao-filtration lift cannot give a nontrivial free flag. |
| Contact on full sole-support limits | [HB-P1--HB-P5](../torus_hilbert_boundary.md#involutivity-persists-through-the-full-torus-boundary) preserve involutivity in the original ambient ring. This is not a Poisson structure automatically pulled back to an arbitrary modified base. |

Thus transporting the Koszul complex or invoking generic duality is not
an unexamined vanishing mechanism. The new comparison below concerns the
integral map determined by the actual equations on \(\mathscr Q\).

## 2. The equations determine a regular inverse-duality map

On an affine open of integral \(W\), write \(R=\mathcal O_W(U)\),
\(Q=\mathscr Q(U)\), and retain the actual pair \(H=(F_t,G_t)\).
For either equation \(H_i\), use the divided differences
\[
 d_{i1}=\frac{H_i(x,y)-H_i(x',y)}{x-x'},\qquad
 d_{i2}=\frac{H_i(x',y)-H_i(x',y')}{y-y'}.
\]
They are polynomials. Define
\[
 \Delta_H=[\det(d_{ij})]\in Q\otimes_R Q,\qquad
 \beta_H:Q^\vee\longrightarrow Q,\quad
 \ell\longmapsto(\ell\otimes1)(\Delta_H).                 \tag{MD1}
\]
On \(t\ne0\), this is the inverse of the oriented residue pairing
\(q\mapsto[r\mapsto\operatorname{Res}_{H}(qr)]\), with
orientation \(dx\wedge dy\). This fixes the normalization:
\(H=(x,y)\) gives \(\Delta_H=1\).

The underlying CI theorem includes nonreduced algebras. See
Brazelton--McKean--Pauli,
[*Bézoutians and the A1-degree*](https://arxiv.org/pdf/2103.16614),
Definition 3.1, Proposition 3.3, Lemma 3.4, Proposition 3.5 and
Proposition 4.3--Lemma 4.4. The transfer to the flat transform is as
follows: \(Q\), its dual and its tensor square are locally free over
integral \(R\), so the generic identities extend. In particular
\[
 (q\otimes1)\Delta_H=(1\otimes q)\Delta_H,\qquad
 \Delta_H^{\rm op}=\Delta_H,\qquad
 \beta_H(\operatorname{Tr}_{Q/R})=J_{xy}(H).             \tag{MD2}
\]
The first identity makes \(\beta_H\) \(Q\)-linear. The diagonal
image of the tensor is \(J_{xy}(H)\); the last identity is the
generic residue/Jacobian trace formula followed by extension.
Symmetry is asserted in \(Q\otimes_RQ\), not for the unreduced
divided-difference polynomial. No perfect special residue is assumed.

For an actual change of equations \(H'=C H\), put
\(c=\det C\) in \(Q\). When both pairs present the same generic
CI, the transformation rule is
\[
 \beta_{H'}=m_c\beta_H,
 \qquad \operatorname{Res}_{H'}(c q)=\operatorname{Res}_{H}(q).
                                                               \tag{MD3}
\]
The first equality extends over the boundary wherever the two pairs
and comparison are regular. The second is initially a generic residue
identity. See Elkadi--Mourrain,
[*Some Applications of Bezoutians in Effective Algebraic Geometry*](https://www3.risc.jku.at/research/theorema/Groebner-Bases-Bibliography/gbbib_files/publication_107.pdf),
Proposition 4.2. In particular the two transformations are reciprocal;
an equation exchange changes both orientations by a sign.

The tensor has total ordinary degree \(a+b-2\). If the retained
equations have characters \(\kappa_F,\kappa_G\), its character is
\(\kappa_F+\kappa_G-\chi_x-\chi_y\). The map \(\beta_H\)
is homogeneous of that degree and character, hence equivariant of
degree zero after the corresponding twist. These include the Rees
parameter convention. Coordinate and equation changes give the ratio
of the equation determinant to the coordinate determinant for inverse
duality, and the reciprocal ratio for residue. This retains the
homogeneous and equivariant markings without a global projective
normalization.

The extra structure is a specified regular map with these markings,
not a perfect special pairing. An arbitrary cyclic family carries no
such specified pair and hence no specified map (MD1), although another
generically CI family with chosen equations has the same construction.
Invertibility of \(\beta_H\) implies that \(Q\) is Gorenstein;
the converse need not hold for this particular marking.

## 3. The marked residue has a pole on an actual quartic flat transform

Use the actual exceptional family, with the parameter and normalization
from its [full-limit proof](quartic_hilbert_chow_limits.md#chow-closure-and-full-opposite-limits):
\[
 A=x^3-z^2y,\quad B_c=y^3-xw^2,\quad D=x^2y^2-z^2w^2,
\]
\[
 F_\lambda=\lambda yA+xB_c,\qquad
 G'_\lambda=\lambda D+\lambda^2xA+yB_c,
 \qquad K_\lambda=z^2B_c+\lambda x^2A.
\]
The generic pair is a homogeneous \((4,4)\) CI with cycle
\(2[C_{1,1}]+2[C_{1,-1}]\). Here \(G'_\lambda=\lambda G_\lambda\);
the normalized opposite intrinsic family has \(\lambda=t^4\).

Work over \(K=k(z,w)\), near \(\lambda=0\), and invert \(x\).
This covers all sixteen points with multiplicity of the generic-base
projection algebra, including the central fiber. The identities
\[
 z^2F_\lambda-xK_\lambda=-\lambda A^2,\qquad
 yF_\lambda-xG'_\lambda=-\lambda K_\lambda
\]
and the matrix identity
\[
 \binom{F_\lambda}{G'_\lambda}
 =\underbrace{\begin{pmatrix}
 -\lambda/z^2&x/z^2\\
 -\lambda y/(xz^2)&y/z^2+\lambda/x
 \end{pmatrix}}_{C_\lambda}
 \binom{A^2}{K_\lambda},\qquad
 c_\lambda=\det C_\lambda=-\frac{\lambda^2}{xz^2}       \tag{MD4}
\]
give equality after inverting \(\lambda\).

To check the full saturation, set \(a=A\), so
\(y=(x^3-a)/z^2\). The quotient by \((A^2,K_\lambda)\)
on this open is
\[
 \frac{K[\lambda,a,x]}{
 (a^2,\ x^8-z^6w^2+a(-3x^5+\lambda z^4x))}.            \tag{MD5}
\]
The degree-eight equation is monic over \(K[\lambda,a]/a^2\),
and its constant unit term makes \(x\) invertible. Thus this is
free of rank sixteen over \(K[\lambda]\). It is
\(\lambda\)-saturated, proving
\[
       (F_\lambda,G'_\lambda):\lambda^\infty
                   =(A^2,K_\lambda)
\]
on this open. It is the actual flat transform at the strict central
generic point, not a substitute for the full global five-generator
boundary ideal.

Put \(H=(A^2,K_\lambda)\). Its residue is a regular perfect
pairing, while the **retained source marking** gives
\[
 \beta_{(F,G')}=m_{-\lambda^2/(xz^2)}\beta_H,\qquad
 \operatorname{Res}_{F,G'}(h)
   =\operatorname{Res}_{H}(-xz^2\lambda^{-2}h).          \tag{MD6}
\]
This pole has exact order two: for the regular input
\(h=J_{xy}(H)/(xz^2)\), its residue is \(-16\lambda^{-2}\).
It has order eight after \(\lambda=t^4\). Using the unnormalized
marking \((F,G_\lambda)\) instead changes the pole order to one
in \(\lambda\); the marking cannot be silently changed.

The weights also agree. For the total equivariant family,
\(\operatorname{wt}\lambda=4\), and
\[
 \operatorname{wt}(F,G')=(10,12),\quad
 \operatorname{wt}(A^2,K)=(6,9),\quad
 \operatorname{wt}c_\lambda=7.
\]
The ordinary degrees are \((4,4)\), \((6,5)\), and \(-3\),
respectively. The substitution action on the numerical parameter is
\(\lambda\mapsto h^{-4}\lambda\); this differs from the character
of \(\lambda\) on the equivariant total family.

## 4. The numerator has exactly the compensating zero

For any two retained coordinate derivations, differentiating (MD4)
and reducing in the actual quotient gives
\[
 M_{ij}(F,G')=c_\lambda M_{ij}(H),\qquad
 \operatorname{Res}_{F,G'}(M_{ij}(F,G'))
       =\operatorname{Res}_{H}(M_{ij}(H)).              \tag{MD7}
\]
Derivatives of \(C_\lambda\) multiply the vanishing equations
\(A^2,K_\lambda\). Thus the determinant zero and residue pole
cancel exactly, without a reduced-fiber assumption.

For the two projection directions the calculation is particularly small:
\[
 M_{zw}(H)=8z^3xywA,\qquad
 M_{zw}(F,G')=-8\lambda^2zywA.                         \tag{MD8}
\]
At \(\lambda=0\), \(A\ne0\), \(A^2=0\), and
\(x,y,z,w\) are units in the generic-base algebra. The first
element is nonzero. The second therefore has exactly order two,
with no additional factor of \(\lambda\).

Yet the cycle is balanced. More precisely, the regular functional
\(\kappa(h)=\operatorname{Res}_H(M_{zw}(H)h)\) satisfies
\[
                    \kappa(1)=0,\qquad
                    \kappa(xy)=8zw\ne0.              \tag{MD9}
\]
Indeed the existing [weighted-trace identity](marked_residual_complex_comparison.md#a-global-support-homotopy-exists-but-has-the-wrong-central-multiplier)
has marks \(q_\pm=\pm1\), lengths \(n_\pm=2\) and field
degrees four; on each branch \(xy=q_\pm zw\). Residue base change
in the flat CI frame preserves (MD9) at \(\lambda=0\).

## 5. Consequences for the vanishing question

The actual equations give more than an abstract cyclic algebra: they
specify (MD1), its orientation, degree, character, and its degeneration.
The example shows that degeneracy of this map can measure degeneration
of the retained **presentation**, even when the actual flat algebra is
still a CI. It must not be identified with failure of Gorensteinness or
with the section/Rao defect of a pure hull.

The reciprocal transformation (MD7) is a general identity for changing
equations. It cannot supply an extra vanishing order. The stronger
demands that the entire weighted residue functional vanish, or that its
marked numerator gain an extra order beyond inverse-duality degeneration,
are actually false on the displayed whole-cycle CI family with \(h_1=0\).
UM1 concerns only the value at the unit.

This closes the proposed automatic residue-extension/determinant-order
mechanism. It neither refutes UM1 nor rules out using the full marked
map in a different geometric argument. No new relation forcing its
weighted scalar value at the unit to vanish has been obtained. The
generic central calculation does not compute every exceptional chart
of \(W\), and the original global homogeneous source cannot be
reconstructed by changing to the local degrees \((6,5)\).

**Review.** The actual quartic saturation, residue transformation, exact
orders and functional values were independently reconstructed on
November 30. A separate written-state proof review reconstructed the
inverse-duality transfer, equivariant markings, and integration with
the actual local quartic calculation. It accepted the distinction
between presentation degeneration, Gorensteinness and the scalar target.
