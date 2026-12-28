---
id: STCI-R-0202
type: result
title: Testing possible mate orders by the variation of auxiliary pencils
scope: "#scope"
statement: "#statement"
proofs:
  - name: leading ratios and simultaneous approximation on a resolution
    at: "#proof"
    using: [STCI-R-0200]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---

# Testing possible mate orders by the variation of auxiliary pencils

If a putative second equation accounted for all the vanishing of two
other forms along a curve, dividing it out would leave those forms very
little degree in which to vary. One can measure their remaining variation
using just the ratio of their leading coefficients. The comparison below
is sharp, even when there are several branches and their orders differ.

## Scope

Use the [notation of R-0200](branch_leading_coefficients.md#scope)
over an algebraically closed field of characteristic zero. Thus \(X\)
is an integral degree-\(a\) hypersurface containing a smooth integral
curve \(C\), the \(\Gamma_i\) on its normalization \(Y\) are all prime
curves above \(C\), and \(h_i\) are their hyperplane degrees. Let
\(\gamma_i\) denote the smooth projective normalization of \(\Gamma_i\).
Assume \(X\) normal off \(C\) for the sharpness and converse assertions.

Take two auxiliary homogeneous forms \(P,Q\) of a common degree \(d\)
whose restrictions to \(X\) are independent and have the same positive
orders \(m_i\) on the \(\Gamma_i\). Two general members of a pencil
through \(C\) have this property when the pencil restricts to a pencil.
Write
\[
 \Delta_R=ad-\sum h_i m_i,\qquad
 \varphi_i:\gamma_i\longrightarrow\mathbf P^1,\qquad
 \varphi_i=[\operatorname{res}_{\Gamma_i}(P/Q):1].
\]
The residue means reduce the unit \(P/Q\) in the branch valuation ring.
The rational map extends on the smooth projective curve. Its degree
\(u_i\) is the total pole degree, zero for a constant. Equivalently,
cancel the common zeros of the leading coefficients and count the
moving zeros on \(\gamma_i\). The residual degree \(\Delta_R\) counts
**all** residual components of either cut, including fixed components.

## Statement

For **every** such pencil define
\[
             E_i(P,Q)=u_i-\frac{h_i}{a}\Delta_R.
\]
Then \(E_i(P,Q)\le (Lm)_i\), where
\(L_{ij}=h_i h_j/a-M_i\cdot M_j\) uses the corrected inverse curves
\(M_i\). For any positive integral test vector \(t\),
\[
      (Lt)_i=\sup_{r,d,P,Q:\ m=rt} E_i(P,Q)/r .                 \tag{1}
\]
One sequence of pencils approaches these values simultaneously on
all branches.

Consequently for a strictly positive vector \(z\),
\[
 Lz=0\quad\Longleftrightarrow\quad
      \sum z_i u_i\ \le\ \frac{\sum z_i h_i}{a}\Delta_R
      \quad\text{for every auxiliary pencil}.                   \tag{2}
\]
If the ray of \(z\) is rational, testing pencils with orders on that
ray suffices. If also \(H^1(T,\mathcal O_T)=0\) on a resolution of
\(Y\), a rational ray passing (2) is realized by a mate in some degree.

Thus there is a test using actual homogeneous forms and the **generic**
transverse branch fields. One failed inequality rules out the tested
weights. It does not require a full resolution or the local equations
at every point of \(C\). Neither (1) nor (2) bounds the degree of a
witness or gives a finite list of pencils sufficient in general.

## Proof

Clear denominators in \(D_m^\#=\sum m_i M_i\) by taking a common
power of \(P,Q\) if necessary. This multiplies every order, degree and
excess by the same factor. Removing \(D_m^\#\) from both pullbacks
leaves sections of \(\mathcal O_T(dH-D_m^\#)\), by effectivity of the
numerical pullback of the remaining divisor. Their restrictions to
\(\gamma_i\) are nonzero since the original orders were exact.
Their ratio is the one in the statement. Their line bundle has degree
\[
           d h_i-D_m^\#\cdot M_i
             =\frac{h_i}{a}\Delta_R+(Lm)_i .
\]
Common zeros only decrease the degree of the ratio. This proves the
upper bound without normality off \(C\). In particular for actual mate
weights \(z\), symmetry of \(L\) and \(Lz=0\) prove (2) in the
necessary direction for arbitrary integral carriers.

For sharpness let \(D_t^\#=\sum t_i M_i\). Choose one effective
exceptional cycle \(Z\) with negative intersection on every exceptional
curve, or zero in their absence. For each sufficiently divisible
positive integer \(l\), take \(d_0\) large enough that
\[
                     B=d_0H-lD_t^\#-Z
\]
is ample, as in the [residual construction](../arguments/carriers/branch_residual_comparison.md#one-residual-is-enough).
Scale by \(k\) for very ampleness and conductor vanishing. Choose one
member of \(|kB|\) containing no branch. Choose another that also
avoids its finitely many zeros on all the branches. This is possible by
base point freeness over an infinite field. After adding back
\(k(lD_t^\#+Z)\), both sections descend by their orders and lift to
ambient forms of degree \(kd_0\) with \(m=kl t\). Their leading ratios
come from the pencil without base points on the branches. Hence
\[
     \frac{E_i(P,Q)}{kl}
          =(Lt)_i-\frac{Z\cdot\widetilde\Gamma_i}{l}.
\]
Letting \(l\) grow proves (1).

If (2) holds for every pencil, simultaneous approximation gives
\(z^{\mathsf T}Lt\le0\) for every positive integral \(t\). By
homogeneity and continuity use \(t=z\), or just clear denominators on
a rational ray. Positive semidefiniteness gives \(Lz=0\). Apply
[R-0200](branch_leading_coefficients.md#recovering-the-equation) for the final assertion.

## Reading a first test on the quartic

For \(C=[s^4:s^3t:st^3:t^4]\) take two general cubics through \(C\).
They have orders \(e_i=v_{\Gamma_i}(\mathcal I_C)\), by
[cubic generation](connected_normal_directions.md#proof). The system
is generated by the quadric times linear forms
and lifts of the residual ruling system on that quadric.
Let \(f_i=h_i/4,\ p=\sum e_i f_i\), and let \(\rho_i\) be the degree
on \(\gamma_i\) from the direction factor of the first exceptional
surface. On this surface the divided cubic bundle is
\(\mathcal O_{\mathbf P^1\times\mathbf P^1}(5,1)\), since
\(3H\) has bidegree \((12,0)\) and the exceptional normal bundle has
bidegree \((7,-1)\). It is generated by the cubics, so two general
ones have no common zero on the finitely many horizontal root curves.
Thus
\[
 u_i=5f_i+\rho_i,\qquad
 E_i=\rho_i-(7-16p/a)f_i=(Le)_i-\epsilon_i .                    \tag{3}
\]
The last equality is the [first blowup formula](../arguments/carriers/branch_residual_comparison.md#what-can-be-read-before-solving-for-the-weights).
After dividing by the full principalized ideal the two sections
have no common zeros on the branch. Dividing only by the numerical
pullback leaves the exceptional divisor \(V\), accounting for exactly
\(\epsilon_i\) common zeros in degree after clearing denominators.
If the first strict graph is finite over \(X\), then \(V=0\) and this
one pencil attains the bound on the \(e\) ray.

## Limitations

Taking powers just scales the measurement. A new pencil can help by
removing common zeros of leading terms or changing the vector of
orders. For example, if the residue lies in \(k(C)\), pole orders
can be counted on the parameter line and multiplied by \(f_i\).
If the leading coefficients on a branch are all multiples of one
lowest-order generator by ambient forms of the same degree, the
ratio there can see only those ambient multipliers.

## Review

Independent reconstruction checked the upper bound, simultaneous
approximation, the passage to all real positive weights, and the
first cubic pencil, including its base divisor. Only sharpness and
the reverse implication of (2) use normality off the curve. The
realization assertion then uses R-0200 with vanishing irregularity.
