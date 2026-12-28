---
id: STCI-R-0200
type: result
title: Leading coefficients on inverse curves and the cost of extending sections
scope: "#scope"
statement: "#statement"
proofs:
  - name: numerical pullback and restriction to each inverse curve
    at: "#proof"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---

# Leading coefficients on inverse curves and the cost of extending sections

A second equation supported on a curve would use its whole degree on the
branches over that curve. Fix the proposed proportions. There is a way to
test them **before finding a second equation**. Allow local equations with
those orders and glue just their leading coefficients along one branch.
Two independent coefficients on even one branch rule out the proportions.
Failure of the numerical relation always produces such a choice at some
multiple. For a surface normal off \(C\) whose resolved normalization has
irregularity zero, this decides whether the proportions occur.

## Scope

Work over an algebraically closed field of characteristic zero. Let
\(X\subset\mathbf P^3\) be an integral hypersurface of degree \(a\)
containing a smooth integral curve \(C\) of degree \(c\). Write
\(S=k[z,x,y,w]\). Let \(\nu:Y\to X\) be the normalization and
\(\pi:T\to Y\) a projective resolution, isomorphic over the smooth locus.
Write \(H\) for the hyperplane class and its pullbacks.
List **all** prime curves \(\Gamma_i\) over \(C\), of respective degrees
\(f_i\) over \(C\). Their strict transforms are \(\widetilde\Gamma_i\).
Write \(M_i=\Gamma_i^\#\) for the [numerical pullback](https://journalofsingularities.com/volume19/article4.html), obtained by adding
a rational exceptional divisor to the strict transform so the result
has intersection zero with every exceptional curve. Put
\[
 h_i=H\cdot M_i=c f_i,\qquad
 L_{ij}=h_i h_j/a-M_i\cdot M_j.
\]
This is the negative of the [normalized Hodge matrix](../arguments/carriers/numerical_surface_pullback.md#exact-decomposition-of-the-first-graph-gap).

Choose positive integers \(n_i\) in the proposed proportions. Scale them
together so \(D=\sum n_i\Gamma_i\) has integral numerical pullback
\(D^\#=\sum n_iM_i\) and \(b=\sum h_i n_i/a\) is integral. Put
\(A=bH-D^\#\) on \(T\). A *mate on this ray* is a homogeneous equation
cutting out exactly \(C\) set-theoretically on \(X\), whose orders on
the \(\Gamma_i\) are a common positive rational multiple of \(n\).
Taking powers allows integral multiples.

For \(r\ge1\) the sheaf of leading coefficients for branch \(i\) is
\[
 \mathcal E_i(r)=
 \frac{\mathcal O_Y(-rD)}{\mathcal O_Y(-rD-\Gamma_i)} .
\]
The numerator imposes every order \(rn_j\), and the denominator increases
the order on \(\Gamma_i\) by one. These are divisorial ideals on the normal surface.
Use **all sections of the quotient** twisted by \(rbH\). Taking the
quotient of the global section spaces would require a lift to \(Y\).

## Statement

For fixed \(X,n\), with \(r\) tending to infinity,
\[
 h^0(Y,\mathcal E_i(r)(rb))=r\max\{(Ln)_i,0\}+O(1).
 \tag{1}
\]
The same spaces have dimension at most one for every \(r\) and every
\(i\) if and only if \(Ln=0\).

Suppose \(X\) is normal off \(C\). For all sufficiently large \(r\),
\(J_r=\nu_*\mathcal O_Y(-rD)\) is an ideal of \(X\). Its pure curve
\(B_r=V_X(J_r)\) has generic length
\[
 r\sum_i f_i n_i-\delta,\qquad
 \delta=\operatorname{length}_{\mathcal O_{X,\eta_C}}
 \big((\nu_*\mathcal O_Y)_{\eta_C}/\mathcal O_{X,\eta_C}\big).
\]
The number of sections on this curve missing from ambient equations is
\[
 \begin{aligned}
 d_r&=\dim\operatorname{coker}
 \big[S_{rb}\longrightarrow H^0(B_r,\mathcal O_{B_r}(rb))\big]\\
 &=\tfrac12 r^2 n^{\mathsf T}Ln+\tfrac12 r K_T\cdot A+O(1).
 \end{aligned} \tag{2}
\]
In particular \(d_r=o(r^2)\), bounded \(d_r\), and \(Ln=0\) are equivalent.

If also \(H^1(T,\mathcal O_T)=0\), these three conditions are
**equivalent to a mate on this ray**. On sufficiently divisible
multiples in the affirmative case, \(d_r=0\) and there is precisely
one independent leading coefficient on each branch. The generic
length difference \(\delta\) matters even then. At the generic point a
mate \(g\) cuts by \(g\mathcal O_X\), while \(J_r=g\nu_*\mathcal O_Y\).
Their quotient has length \(\delta\). See the
[conductor comparison](../arguments/carriers/branch_conductor_and_pencil.md).

## Proof

The Gram matrix on the classes \(M_i-(h_i/a)H\) is \(-L\).
Since \(H^2=a>0\), Hodge index makes \(L\) positive semidefinite and
identifies \(Ln=0\) with \(A\equiv0\). Also
\(H\cdot A=0,\ A^2=-n^{\mathsf T}Ln,\ A\cdot\widetilde\Gamma_i=(Ln)_i\).

### Bounded exceptional corrections

Numerical pullback preserves effectivity. Indeed the exceptional
intersection matrix is negative definite with nonnegative off-diagonal
entries, so its negative has entrywise nonnegative inverse.
One can see the sign by minimizing the positive quadratic form minus a
nonnegative linear functional and replacing a minimizer by its absolute
value. Solving the orthogonality equations therefore adds effective
exceptional coefficients to an effective strict transform.
This also gives an effective exceptional cycle \(Z\) with
\(Z\cdot E<0\) on each exceptional component \(E\), by solving with
right hand side \(-1\) and clearing denominators.

For any fixed divisor \(P\) on \(T\), the length of
\(R^1\pi_*\mathcal O_T(rA+P)\) is bounded independently of \(r\).
Here are details controlling the non-Cartier case. The assertion is
empty without exceptional curves. Otherwise \(-Z\) is relatively ample
by [ampleness on fibers](https://stacks.math.columbia.edu/tag/0D2S).
For fixed \(r\), relative Serre vanishing gives zero after subtracting
\(jZ\) for \(j\) sufficiently large. Descend in \(j\) by restriction to
\(Z\). Filter this fixed cycle by adding its irreducible components,
with repetition. The degrees on the resulting integral curves have form
\((P-jZ-Z')\cdot E\) for finitely many subcycles \(Z'\), since
\(A\cdot E=0\). They tend uniformly to infinity, so their first
cohomology vanishes for \(j\) beyond a bound independent of \(r\).
At the finitely many lower steps the first cohomologies are uniformly
bounded by curve duality and the fixed degrees. The restriction sequences
give the claimed bound. All higher direct images here are supported at
finitely many points in positive degree.

### The leading coefficient

For a rational section satisfying the required orders on \(Y\), pull
back its effective divisor after subtracting the prescribed orders.
Effectivity above gives
\[
 \pi_*\mathcal O_T(rA)=\mathcal O_Y(rbH-rD),\qquad
 \pi_*\mathcal O_T(rA-\widetilde\Gamma_i)
 =\mathcal O_Y(rbH-rD-\Gamma_i).
\]
In the second equality one can drop the extra effective exceptional
part of \(M_i\) because the reverse inclusion reads only the orders
at prime curves on \(Y\). Restriction thus embeds
\(\mathcal E_i(r)(rb)\) into
\(\pi_*\mathcal O_{\widetilde\Gamma_i}(rA)\) with cokernel of bounded
length, by the preceding estimate with \(P=-\widetilde\Gamma_i\).
The line bundle has degree \(r(Ln)_i\). Curve Riemann–Roch yields (1).
For degree zero its sections have dimension at most one. Conversely
\(Ln\ne0\) implies \(\sum n_i(Ln)_i>0\), so some dimension grows
linearly. Pushed to \(C\), each untwisted layer is a vector bundle of
rank \(f_i\). The ideal of \(C\) kills it, and the injection above
gives torsion-freeness.

### The missing ambient sections

At the generic point of \(C\), the normalization is semilocal with
discrete valuation rings at its maximal ideals. For large \(r\) all
the orders exceed the conductor thresholds, so the indicated ideal on
the normalization lies in the original ring. Elsewhere in codimension
one the rings agree. The hypersurface is \(S_2\), hence membership
extends to \(X\). The quotient has no subsheaf supported at isolated
points because membership in the ideal is exactly the generic valuation
conditions. Comparing the two rings modulo this ideal gives length
\(r\sum f_i n_i-\delta\).

The hypersurface sequence gives surjectivity from \(S_{rb}\) onto
\(H^0(X,\mathcal O_X(rb))\) and \(H^1(X,\mathcal O_X(rb))=0\).
Thus \(d_r=h^1(X,J_r(rb))=h^1(Y,\pi_*\mathcal O_T(rA))\).
By Leray and the bounded exceptional correction this differs from
\(h^1(T,\mathcal O_T(rA))\) by \(O(1)\). Both \(h^0(rA)\) and
\(h^2(rA)=h^0(K_T-rA)\) are bounded. A section of \(rA\) has an
effective divisor of \(H\)-degree zero, hence exceptional, and
orthogonality and negative definiteness make it zero. For the second
bound, restrict to a fixed smooth integral member of \(|mH|\) with
\(ma>K_T\cdot H\). Such general members exist by Bertini since the
system is base point free and has surface image. Restriction is injective
by the negative remaining \(H\)-degree, and the degree on the member is
fixed. Surface Riemann–Roch now gives (2).

### Recovering the equation

A mate gives \(A\equiv0\) by pulling its divisor to the normalization
and then taking numerical pullback. Conversely if \(A\equiv0\) and
\(H^1(T,\mathcal O_T)=0\), a positive multiple of \(A\) is linearly
trivial by the [theorem of the base, Proposition 4.3](https://chngr.github.io/assets/theorem-of-the-base.pdf)
and vanishing of \(\operatorname{Pic}^0(T)\).
Push down to \(Y\). For every sufficiently divisible \(r\),
\(rD\sim rbH\), and the defining section belongs to \(J_r(rb)\).
It descends by the conductor argument above and lifts to a homogeneous
form by the hypersurface sequence. Its zeros have no other divisorial
component and no isolated points. The section has exactly the prescribed
orders, giving a nonzero leading coefficient on each branch. Also
\(d_r=h^1(Y,\mathcal O_Y)=0\) by Leray. This is the positive-relation
argument of the [marked-pencil investigation](https://github.com/markluxton1/STCI/blob/33144f07f2f8fe1fd03837c5a890d3700d2b70a0/research/investigations/mathematical-simplification/proofs/curve.tex)
applied to the valuation ideals.

## Limitations

An off-curve conductor can impose unit conditions. Positive irregularity
can leave a non-torsion class. See the [general fixed-carrier criterion](fixed_carrier_conductor_criterion.md).
For a normal carrier with \(C\) rationally Cartier and the specified
order-one quadric section, \(L\) has the single entry \(16/a-C^2\).
This recovers the gap \(\lambda-(8-16/a)\) of the
[fixed-section growth theorem](fixed_quadric_symbolic_growth.md).
Its individual local lengths require more information.

The estimates fix the carrier and proportions. They give no uniform
bound on the multiple needed, nor any carrier with zero gap for the
fixed quartic. The [residual comparison](../arguments/carriers/branch_residual_comparison.md)
and [marked-plane comparison](../arguments/equations/branch_jet_comparison.md)
give ways of studying the same quantity.

## Review

Independent reconstruction covered the exceptional-cycle estimate,
the two pushforwards and their bounded restriction error, the generic
conductor and purity, both Riemann–Roch estimates and descent.
The leading coefficients need no assumption on the off-curve conductor.
Recovering a mate from numerical equivalence here uses both extra
hypotheses. No uniform estimate over varying surfaces was checked.
