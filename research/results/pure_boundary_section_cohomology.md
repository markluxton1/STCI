---
id: STCI-R-0115
type: result
title: Cohomology and section-hull restrictions on pure flat CI boundaries
scope: "#scope"
statement: "#statement"
proofs:
  - name: finite correction, semicontinuity and projection splitting
    at: "#proof"
    using: [STCI-R-0051, STCI-R-0052]
    review:
      state: accepted
      basis: inherited
      at: "research/arguments/torus_hilbert_boundary.md#pure-quotient-cohomology-is-a-flat-boundary-obstruction"
---

# Cohomology and section-hull restrictions on pure flat CI boundaries

## Scope

Let \(\mathcal X\subset\mathbf P^3_R\) be a flat projective family over a
DVR \(R\) whose generic fiber \(X_\eta\) is a degree-\((a,b)\) complete
intersection.  Let \(L=\mathcal X_0\) be the special fiber.  Suppose \(Y\)
is a pure quotient of \(L\) with finite kernel
\[
 0\longrightarrow T\longrightarrow\mathcal O_L
 \longrightarrow\mathcal O_Y\longrightarrow0,
 \qquad \dim T=0.                                     \tag{HB-C1}
\]

Here \(d\) denotes the ambient projective twist. Length of the finite kernel denotes its dimension of global sections over the residue field (equivalently degree, with residue-field weights if the field is not algebraically closed).

For the splitting-profile version, assume the pure quotient is a curve whose support avoids \(V(x_0,x_3)\) and whose finite projection to \(\mathbf P^1_{[x_0:x_3]}\) has every component dominating the base. For the two-lattice version take the constant embedded quotient and image of R-0051 and R-0052.

## Statement

For every integer \(d\), a finite kernel \(T\) cannot change the first cohomology:
\[
 h^1(Y,\mathcal O_Y(d))=h^1(L,\mathcal O_L(d))
 \ge h^1(X_{a,b},\mathcal O_{X_{a,b}}(d)).
\]
Also \(h^0(L,\mathcal O_L(d))=h^0(Y,\mathcal O_Y(d))+\ell(T)\) and \(P_L=P_Y+\ell(T)\).
If \(\pi_*\mathcal O_Y=\bigoplus_i\mathcal O(-d_i)\), and \(c_i\) are the degree shifts \(i+j\) for \(0\le i<a,\ 0\le j<b\), then
\[
 \sum_i\max(d_i-d-1,0)\ge\sum_i\max(c_i-d-1,0),\qquad
 \sum_i d_i=\frac{ab(a+b-2)}2+\ell(T).
\]
For a constant orbit image and \(d\ge0\), the first cohomology is the cokernel of the two-endpoint evaluation map on the actual lattices, as in (BC2) below.

## Proof

### Finite correction and semicontinuity

The long exact cohomology sequence gives, for every \(d\),
\[
 H^1(L,\mathcal O_L(d))
 \simeq H^1(Y,\mathcal O_Y(d)),                        \tag{HB-C2}
\]
because \(H^i(T(d))=0\) for \(i>0\).  On the other hand, the standard
upper-semicontinuity theorem for cohomology in a proper flat family gives
\[
 h^1(L,\mathcal O_L(d))
 \ge h^1(X_\eta,\mathcal O_{X_\eta}(d)).               \tag{HB-C3}
\]
Therefore every pure quotient of a flat CI boundary satisfies
\[
 \boxed{\quad
 h^1(Y,\mathcal O_Y(d))
 \ge h^1(X_{a,b},\mathcal O_{X_{a,b}}(d))
 \quad\text{for all }d.
 \quad}                                                \tag{HB-C4}
\]
Here the right side depends only on the CI type.  The same argument gives
\[
 h^0(L,\mathcal O_L(d))
 =h^0(Y,\mathcal O_Y(d))+\operatorname{length}T,
 \tag{HB-C5}
\]
while
\[
 P_L=P_Y+\operatorname{length}T.
\]
Thus endpoint length can repair the constant term of the Hilbert polynomial
but cannot repair an \(H^1\)-deficit of the pure quotient.

The only external input in (HB-C3) is the classical semicontinuity theorem;
see Stacks Project, Lemma 36.32.1 (Tag 0BDN).  No special property of the
quartic is used in (HB-C1)--(HB-C5).

### The constant-image interpolation map

Let \(k\) be algebraically closed, in any characteristic, and let
\(B=k[u^{\pm1},v^{\pm1}]/K\) have finite length \(n\), with its named
units. Write \(Y_B\) for its pure projective orbit image and
\(\nu:\mathbf P^1_B\to Y_B\) for the finite modification. The
[finite-image proof](../arguments/torus_embedded_quotients.md#endpoint-defects-and-hilbert-polynomial)
gives
\[
0\longrightarrow\mathcal O_{Y_B}(d)
 \longrightarrow\nu_*\mathcal O_{\mathbf P^1_B}(4d)
 \longrightarrow Q_0(d)\oplus Q_\infty(d)\longrightarrow0,
\qquad \ell(Q_i(d))=D_i(B).                         \tag{BC1}
\]
Here \(Q_i(d)\) denotes the twisted image cokernel, not just a vector
space with the indicated dimension. For \(d\ge0\), the middle sheaf
has zero \(H^1\), so
\[
\boxed{\quad
H^1(Y_B,\mathcal O_{Y_B}(d))=
\operatorname{coker}\!\left[
B\otimes_k H^0(\mathbf P^1,\mathcal O(4d))
 \xrightarrow{\operatorname{ev}_d}
 H^0(Q_0(d)\oplus Q_\infty(d))\right].\quad}         \tag{BC2}
\]

The map is restriction modulo the two actual endpoint image lattices.
At zero these use \(r^3u,r^4v\); at infinity they use
\(z^3v^2/u^3,z^4v^3/u^4\), with \(z=(u/v)r^{-1}\).
The transition of the degree-four polarization must also be retained.
Thus the same embedded algebra supplies both ends of one interpolation
problem. The scalar sum \(D_0(B)+D_\infty(B)\) gives the target dimension,
but does not determine the rank of \(\operatorname{ev}_d\).

If \(Y_B\) is the pure quotient of a flat CI\((a,b)\) boundary, then
for every \(d\ge0\), (BC2) must have cokernel dimension at least
\(h^1(\mathcal O_{X_{a,b}}(d))\). This is a test on the actual
endpoint algebra, available without reconstructing all generators of the
full limit. Passing it does not supply those generators.

### Splitting profile

More generally, let \(Y\) be a pure curve whose support avoids
\(V(x_0,x_3)\) and whose finite projection
\(\pi:Y\to\mathbf P^1_{[x_0:x_3]}\) has every component dominating the
base. Purity makes \(\pi_*\mathcal O_Y\) torsion-free, hence locally
free on this smooth curve. Write
\[
\pi_*\mathcal O_Y=\bigoplus_i\mathcal O_{\mathbf P^1}(-d_i).
\]
Since \(\mathcal O_Y(1)=\pi^*\mathcal O_{\mathbf P^1}(1)\), finiteness
of \(\pi\) and the projection formula give, for every integer \(d\),
\[
h^1(\mathcal O_Y(d))=\sum_i\max(d_i-d-1,0).           \tag{BC3}
\]
Equivalently these are the generator degrees of the free section hull
\(N=\bigoplus_d H^0(Y,\mathcal O_Y(d))\) over
\(A=k[x_0,x_3]\), so \(N=\bigoplus_i A(-d_i)\).

Suppose \(Y\) is the pure quotient of a flat CI\((a,b)\) limit \(L\),
with finite kernel \(T\) and \(t=\ell(T)\). Let \(c_i\) be the
CI section-module degrees: their multiplicities are the coefficients of
\((1+q+\cdots+q^{a-1})(1+q+\cdots+q^{b-1})\).
The finite-kernel comparison and flat semicontinuity give
\[
\boxed{\quad
\sum_i\max(d_i-d-1,0)\ \ge
\sum_i\max(c_i-d-1,0)\qquad(d\in\mathbf Z).
\quad}                                                   \tag{BC4}
\]
Comparison of Euler characteristics also gives
\[
\sum_i d_i=\sum_i c_i+t
 =\frac{ab(a+b-2)}2+t.                              \tag{BC5}
\]
The rank is \(ab\) on each side. The sum in (BC5) retains only one
part of the profile inequality (BC4).

## Limitations

The inequality is necessary, not sufficient for being a flat CI boundary. Endpoint correction length and the section/Rao defect are different invariants. The [diagonal application](../arguments/torus/boundary_section_cohomology.md#3-diagonal-endpoint-algebras-can-fail-despite-finite-correction) gives its exact exclusion range and complete splitting profile in arbitrary characteristic. The [endpoint-image theorem R-0070](intrinsic_limits_endpoint_fibers.md) supplies the pure quotient and correction lengths in that application, but those lengths alone cannot determine the evaluation map. The cohomology mechanism is not special to this quartic.
