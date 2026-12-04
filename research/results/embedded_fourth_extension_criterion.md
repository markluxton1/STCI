---
id: STCI-R-0099
type: result
title: Embedded fourth extensions and splitting of the triple contact module
scope: "#scope"
statement: "#statement"
proofs:
  - name: retractions and exact local quadruple ideals
    at: "#proof"
    using: [STCI-R-0098]
    review:
      state: accepted
      basis: inherited
      at: "research/arguments/normal-geometry/intrinsic_fourth_extension.md#5-the-embedded-neighborhood-proof-and-its-scope"
---

# Embedded fourth extensions and splitting of the triple contact module

## Scope

Over an algebraically closed field of characteristic zero, let \(T\)
be a pure quasiprimitive embedded triple along a smooth integral
curve \(C\) in a smooth threefold, with the triple data and hypotheses of
[R-0098](quasiprimitive_triple_contact_module.md); no actual equation pencil
is required for the extension criterion.
In its exact contact sequence put \(K=LE_2\) and \(B=M(-D)\).

## Statement

The sequence \(0\to K\to\mathcal M_T\to B\to0\) splits if and only if
\(T\) has an embedded quasiprimitive lci quadruple extension whose
multiplication \(LE_2\to E_3\) is an isomorphism, equivalently whose
second and third actual defect divisors agree. The extensions
correspond to retractions \(\mathcal M_T\to K\) of its distinguished
subline inclusion. Differences of retractions lie in
\(\operatorname{Hom}(B,K)\).
In particular, two sections in a common twist whose quotient images
generate the quotient line and whose wedge vanishes force splitting.

## Proof

The exact contact sequence and local triple ideals are those of R-0098.

Indeed, a retraction \(\beta:\mathcal M_T\to K\) defines \(I_Z=\ker(J\to K)\). At a primitive point write \(J=(m,l^3)\); its kernel is \((m-cl^3,l^4)\). At a defect write \(J=(x^2-ay,xy,y^2)\), where \(a\) cuts out \(D\). The torsion class of \(y^2\) maps to zero, and a retraction takes \([xy]\) to its chosen generator and \([x^2-ay]\) to \(c\) times that generator. The kernel is
\[
(y^2,x^2-ay-cxy).
\]
Its quotient is free of rank four over the support parameter ring, with basis \(1,x,y,xy\); it is a complete intersection, and its second and third defects both equal \(\operatorname{div}(a)\). Conversely, the quotient \(J/I_Z=LE_2\) of such a quadruple kills torsion and restricts to the identity on the product subline \(LE_2\subset\mathcal M_T\). It is a retraction. These constructions are inverse. Any two retractions differ by \(\operatorname{Hom}(B,K)\).

There is also a source interpretation. For any extension \(0\to K\to V\to B\to0\), two sections of \(V\otimes A\) whose images generate \(B\otimes A\) and whose wedge is zero force the extension to split: wherever one quotient section is a unit, divide its lift by that section; zero wedge makes these local splittings agree.

## Limitations

Equal divisor classes alone do not establish equality of the actual
defect divisors. The criterion does not imply that the extension class
vanishes or that any actual homogeneous equations generate the quotient
line. The [fixed-quartic computation](../arguments/normal-geometry/intrinsic_fourth_extension.md#intrinsic-proof-assembly)
uses its specific embedded transitions and numerical types to determine
the obstruction. The underlying multiplicity-structure references
remain Bănică–Forster, *Multiplicity Structures on Space Curves*,
Propositions 2.4 and 3.7, §3.9(i)
([text](https://www.mathematik.uni-muenchen.de/~forster/eprints/multip_struct.pdf)).
