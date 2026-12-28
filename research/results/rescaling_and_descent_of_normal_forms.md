---
id: STCI-R-0226
type: result
title: Rescaling a change of normal order and descending the directions along the curve
scope: "#scope"
statement: "#statement"
proofs:
  - name: a weighted limit and irreducibility of the choices of binary forms
    at: "#proof"
    using: [STCI-R-0225]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---

# Rescaling a change of normal order and descending the directions along the curve

An infinitesimal perturbation may lower the order of the leading
equations while keeping all first traces. A genuine family then has
to solve a problem in two variables over the function field of the
curve. Even if a solution exists separately over every geometric
point in an open set, the choices can be permuted as one moves along
the curve. For a single lower homogeneous part this distinction
can be proved uniformly in the normal order.

## Scope

Work over \(K=k(C)=k(t)\) for the fixed quartic in characteristic
zero with \(k\) algebraically closed. In two normal coordinates
\(x,y\) let \(U,V\) be relatively prime binary forms of degrees
\(e,f\). Take a formal one-parameter pair \(F,G\) through the
fixed origin, in \(K[[x,y,\tau]]\), with leading normal forms
\(U,V\) at \(\tau=0\). Suppose its transverse algebra is finite
flat of rank \(ef\) over \(K[[\tau]]\) and the generic support
is the origin. This is the situation at the generic point of
\(C\) in a family keeping the initial length of the
[ordinary transverse intersection](normal_order_and_first_trace.md).
Here the word ordinary refers to the absence of common tangent
directions in the initial pair.

## Statement

If either normal order drops, there exist polynomials over \(K\)
\[
        U+\sum_{1\le i<e}p_i,\qquad V+\sum_{1\le i<f}q_i          \tag{1}
\]
with homogeneous parts of the indicated degrees, at least one
lower part nonzero, having only the origin as common geometric
zero. The lower parts can be taken on the first common scale
described below. Conversely any such pair gives a formal
deformation of the homogeneous pair \(U,V\) retaining length
\(ef\) at the origin.

Now take **equal normal orders** \(e=f\ge2\). Suppose the
coefficients of \(U,V\) are general polynomials in \(t\) of
positive degree bounds \(\alpha,\beta\), respectively. This
applies to the actual high-degree pairs of
[R-0225](normal_order_and_first_trace.md), with
\(\alpha=4a-7e,\ \beta=4b-7e\).
Then (1) over \(K\) requires **at least two different lower
degrees**. Over \(\overline K\) a single lower degree is
possible, necessarily \(e-1\).

In particular, the presence of a first-order perturbation in
degree \(e-1\) leaves open the question of a genuine deformation
combining several lower degrees. The conclusion concerns the
rescaled equations, which can include higher powers of the
family parameter.

## Proof

### Taking the first scale

For every nonzero coefficient of \(F\) in normal degree \(i<e\)
take its \(\tau\)-order divided by \(e-i\), and do the same
for \(G\) with \(f-i\). Let the minimum be \(p/q>0\).
Set
\[
 \tau=s^q,\qquad x=s^p X,\qquad y=s^p Y .
\]
Divide \(F,G\) by \(s^{pe},s^{pf}\). The resulting series in
\(K[X,Y][[s]]\) have special polynomials (1), with at least one
lower term. Their top forms are \(U,V\), so the polynomials have
no common point at infinity and form a regular sequence. The
quotient by the two series is \(s\)-torsion-free. Indeed a
relation modulo \(s\) is a Koszul relation, which lifts, so an
extra factor \(s\) can be cancelled in the ideal.

In the original family \((x,y)^{ef}\) is zero in the algebra
by generic support, length and flatness. Substitute the scaled
coordinates in the corresponding ideal memberships and cancel
\(s\) in the new quotient. This forces (1) to have only the
origin as common zero. Ramification of the parameter has not
extended the coefficient field \(K\).

Conversely multiply the lower parts of (1) by
\(\tau^{e-i},\tau^{f-i}\), respectively. The resulting homogeneous
family in \(x,y,\tau\) has special regular sequence \(U,V\),
hence is flat by the same Koszul argument and finite by reduction
of high normal powers using the coprime top forms. After inverting
\(\tau\) it is the given polynomial pair in scaled coordinates.
This proves the converse for the homogeneous starting equations.

### A construction over a splitting field

Hold a homogeneous member \(W\) of degree \(e\) fixed.
On every geometric line of \(W=0\) the second polynomial must
be a pure monomial in the radial parameter. Any other univariate
polynomial with its prescribed nonzero top coefficient and
vanishing constant has a nonzero root. Thus each lower part
must be divisible by the product of the distinct linear factors
of \(W\), and this suffices.

For equal degrees one may first change the basis of the pencil.
Over \(\overline K\) the degree \(e\) map
\([x:y]\mapsto[U:V]\) has a ramification point by Riemann–Hurwitz.
The corresponding pencil member \(W\) has a repeated factor.
Its reduced equation has degree at most \(e-1\), so a nonzero
multiple of degree \(e-1\) works. This construction also works
over \(K\) if there is such a \(K\)-rational member, using the
square-free part over \(K\). We next allow **both** equations
to change.

### All choices with one lower degree

Write the lower terms of common degree \(d\), \(1\le d<e\),
as \(hP,hQ\), where \(P,Q\) are coprime of degree \(j\le d\).
If one is zero the other is a nonzero constant after division.
On a line with direction \(z\in\mathbf P^1\), a nonzero radial
solution exists exactly when \(h(z)\ne0\) and
\[
                          R(z)=(UQ-VP)(z)=0 .
\]
Indeed the two vectors are then proportional and nonzero, and
we can solve for the \((e-d)\)-th power of the radius. Therefore
the support of the zero divisor of \(R\) must be contained in
the zeros of \(h\). In particular it has at most \(d-j\) points.
Here \(R\ne0\) since \(U,V\) are coprime and \(j<e\).

First work over \(k\) with \(U,V\) variable in the affine space
of binary pairs of degree \(e\). Fix a partition of \(e+j\)
with \(l\) distinct roots. The corresponding stratum of
projective forms \([R]\) is irreducible of dimension \(l\),
by varying its distinct roots. For fixed coprime \([P:Q]\)
the linear map \((U,V)\mapsto R\) is onto. Its kernel consists
of the pairs \((P T,Q T)\) of degree \(e\), which gives the
claim by dimensions. Thus the incidence with this stratum
is irreducible, being the inverse image of a line with its zero
section removed under a surjective bundle map over the choices
of \([P:Q]\) and \([R]\). Its dimension minus the dimension
of the space of \((U,V)\) is
\[
                         2j+1+l-(e+j)=l-(e-1-j).
\]
For a general pair we need \(l\ge e-1-j\). Together with
\(l\le d-j\) this forces \(d=e-1,\ l=e-1-j\ge1\).

### Why the remaining choices do not descend

Fix such a partition. Its projective closure \(X\) has dimension
\(l\) in \(\mathbf P^{e+j}\). For coprime \(U,V\) the map
\([P:Q]\mapsto[UQ-VP]\) embeds the full \(\mathbf P^{2j+1}\)
linearly. Its image must meet \(X\) by the dimension theorem.
For general \(U,V\) there are no intersections on a smaller
root stratum or with noncoprime \(P,Q\). In the latter case,
dividing out their common factor gives degree \(j'<j\) and
at most \(l<e-1-j'\) distinct roots, already excluded. Hence
the intersection is finite by the incidence dimension count.

Over a nonempty open of the coefficient space we obtain a
finite étale irreducible cover. Indeed we can use the projective
intersection for properness, and restrict to its smooth root
stratum and the coprime locus. There the incidence is smooth
by the bundle description (the root stratum is the distinct
ordered configuration modulo permutations of equal weights).
Generic smoothness in characteristic zero gives reduced general
fibers. The cover degree is the degree of \(X\) by proper linear
intersection. It exceeds one. The closure contains all pure
powers by collision, so it spans the ambient space, and is
proper of positive codimension.

Finally vary the coefficients of \(U,V\) as polynomials in \(t\).
The cover stays irreducible on the general such curve. To see
this take its product with the affine \(t\)-line, and impose
the graph equations \(w_i=P_i(t)\) for the individual coefficients
\(w_i\), one at a time. At each step the current irreducible
variety is finite étale and surjective over a nonempty open
in the remaining coefficients and \(t\). For the next degree
bound \(n\ge1\), use the system
\[
                        1,t,\ldots,t^n,w_i .
\]
The image has dimension two and all nonempty fibers have equal
dimension, since fixing \(w_i,t\) leaves an open subset in the
other coefficients with a finite étale cover. By
[Bertini irreducibility for a morphism, Poonen–Slavov, Theorem 1.5](https://arxiv.org/pdf/2001.08672#page=2)
the general hyperplane pullback is irreducible. Its \(w_i\)
coefficient is nonzero and the graph still meets the indicated
open. This argument works successively at geometric generic
coefficients, hence on a nonempty open of the polynomial choices
by constructibility of geometric irreducibility. Only finitely
many partitions and \(j\) occur.

Consequently the generic fiber over \(k(t)\) of each pulled-back
cover is a field of degree greater than one. There is no rational
choice of \([P:Q]\). The excluded smaller strata remain excluded
at generic \(t\) since a general polynomial pair meets the good
open. This proves the assertion for every single lower degree.

## The question with several lower degrees

Write the first slope as \(p/q\) in lowest terms, for equal
orders. Ties occur in degrees \(e-jq\) with parameter order
\(jp\). Let \(n\) be the largest such \(j\) with a nonzero
term. The result forces \(n\ge2\), so \(q\le(e-1)/2\) for a
general moving pencil. On a direction \(\xi\), divide by the
\(e\)-th power of the radius \(\rho\) and set \(z=\rho^{-q}\).
We need
\[
 U(\xi)+\sum_{j=1}^{n}p_{e-jq}(\xi)z^j,\qquad
 V(\xi)+\sum_{j=1}^{n}q_{e-jq}(\xi)z^j
\]
to have no common finite root on **every** geometric direction.
The constant terms never vanish together. Homogenize in \(z\)
to degree \(n\). The resultant must be a nonzero binary form
of degree \(n(2e-nq)\), by degree \(n\) in each coefficient
list and weight \(n^2\) under scaling \(z\). Its divisor must
be supported where both last coefficients vanish. At those
directions one must still check that every common root is at
infinity. This gives an explicit problem of concentrating
intersection at specified directions.

Geometrically let \(A,B\) denote the two polynomials in (1),
homogenized to degree \(e\) with coordinate \(Z\). They define
a finite endomorphism of the projective plane
\[
                [X:Y:Z]\longmapsto[A:B:Z^e].
\]
Indeed the three sections have no common zero and pull back
the hyperplane bundle to an ample bundle. We have prescribed
the map on the line at infinity and require the origin to be
its own entire inverse image. [Favre and Jonsson, Example 3.14](https://www.numdam.org/item/10.5802/aif.1985.pdf#page=17)
illustrate how such a totally invariant point can coexist with
a linear term for a special map at infinity. The moving restriction
over \(K\) is essential here.

## Limitations

The local order-lowering problem is classical: [Granger (1983)](https://doi.org/10.24033/msmf.293)
proves that a punctual ideal of order at least two in the complex plane
can deform at constant colength to an ideal of order one less. That
result does not give a rational choice over the function field of this
quartic, preserve the specified bounded-degree homogeneous leading forms,
or supply actual ambient lifts. The one-lower-degree obstruction here
is about these stronger descent and rescaling conditions, not a claim
that ordinary punctual order-lowering is unknown.

A solution over \(K\) would still have to respect the higher
normal terms of the original pair and lift to two polynomials
on space with the required behavior at the attachments. The
argument imposes no such descent on each separate geometric
fiber. It does not require a general defining STCI pair to arise
by deforming the high-degree examples.

## Review

Independent reconstruction checked cancellation in the scaled
algebra, the fixed-member construction, the incidence dimension
and smaller strata, proper linear intersection and the
irreducibility argument for the polynomial coefficient curves.
The single-degree conclusion is restricted to general moving
binary forms of equal order.
