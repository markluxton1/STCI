---
id: STCI-R-0098
type: result
title: Contact module and determinant of an embedded quasiprimitive triple
scope: "#scope"
statement: "#statement"
proofs:
  - name: torsion-free equation module and generic infinitely-near contact
    at: "#proof"
    using: []
    review:
      state: accepted
      basis: inherited
      at: "research/investigations/proof-audit/phase-a-extraction-review.md#r-0098"
---

# Contact module and determinant of an embedded quasiprimitive triple

## Scope

Let a smooth integral curve \(C\) lie in a smooth threefold over any
algebraically closed field. Let \(T\) be a pure quasiprimitive embedded
triple with ideal \(J\), surjective conormal quotient \(E=I_C/I_C^2
\twoheadrightarrow L\), saturated second layer \(E_2=L^2(D)\),
and kernel \(M=\ker(E\to L)\). The effective divisor \(D\) records
the actual multiplication defect \(L^2\to E_2\). No Gorenstein
hypothesis on \(T\) is needed. For the generic contact assertion take
two actual sections in a common hypersurface line bundle \(A\)
containing \(T\), with finite generic transverse intersection length
and at least one nonzero first symbol.

## Statement

The torsion-free actual equation module
\(\mathcal M_T=(J/I_CJ)/\operatorname{tors}_C\) fits in

\[
0\to LE_2\to\mathcal M_T\to M(-D)\to0,\qquad
\det\mathcal M_T=\det(E)L^2.
\]

An actual two-dimensional equation space \(W\) in twist \(A\) gives a
canonical determinant section in
\(\det(W)^*\otimes\det(E)L^2\otimes(A|_C)^2\).
Its generic nonvanishing is equivalent to transverse intersection at
the second common infinitely-near point, hence length three; its
vanishing means length at least four under the stated finite-colength
and first-symbol assumptions.

## Proof

For the **embedded triple**, define
\[
\mathcal M_T=(J/I_CJ)/\operatorname{tors}_C.
\]
For its saturated data \(L,E_2=L^2(D)\), and \(M=\ker(E\to L)\), there is an exact sequence
\[
0\to L E_2\to\mathcal M_T\to M(-D)\to0,
\quad \det\mathcal M_T=\det(E)L^2.
\tag{13}
\]
At a defect, lift a generator of the first saturated layer to \(x\), and a generator of the second to \(y\). Since the embedding generates the triple algebra and the first generator has square zero in the defect fiber, the second ambient normal parameter must supply \(y\). Saturated weights give \(x^2=ay\), \(xy=y^2=0\); the rank-three basis \(1,x,y\) proves that the exact ambient completed ideal is \(J=(x^2-ay,xy,y^2)\). Independence of the two normal parameters in the cotangent space at the defect ensures that they lift to regular ambient parameters. Its Hilbert--Burch relations are
\(y(x^2-ay)-x(xy)+ay^2=0\), \(y(xy)-xy^2=0\). Modulo \(I_CJ\), the only relation is \(a[y^2]=0\); removing torsion leaves the free generators \([x^2-ay],[xy]\). Their first-symbol image is \(M(-D)\), and the kernel has transition \(L E_2\). This identification is canonical: multiply lifts of a first-layer and a second-layer section. Changing either lift by \(J\) adds an element of \(I_CJ\); changing the first-layer lift by a second-layer lift adds a product represented by \(y^2\), which is torsion and disappears in \(\mathcal M_T\). At primitive points use \(J=(m,l^3)\). These computations prove (13) and explain why its determinant loses the defect divisor even though its extension class retains embedded information.

For the line bundle \(A\) on the ambient threefold write \(A_C=A|_C\).
An actual two-dimensional source \(W\subset H^0(J\otimes A)\) induces
\[
\rho_T:W\otimes\mathcal O_C\to\mathcal M_T\otimes A_C,\quad
\det\rho_T\in H^0(\det(W)^*\otimes\det(E)L^2\otimes A_C^2).
\tag{14}
\]
At the generic point choose the triple ideal \((n,l^3)\), with
\(n=m-f_2l^2\) in adapted coordinates \(m,l\). Write \(H_i\) for the two
equations; their classes are \(h_i n+\tau_i l^3\) modulo \(I_CJ\).
The resulting matrix is \((h_i,\tau_i)\). With a nonzero first symbol and contact at least three, nonvanishing is equivalent to generic intersection length three. Adapted target changes scale its local expression by a unit; changing the triple's fourth lift adds a multiple of \(h_i\) to \(\tau_i\) and leaves the determinant unchanged. Thus this is a geometric section, not a coordinate-dependent numerical test.

For clarity, the exact adapted-basis law at the generic point is
\[
n'=an+bl^3,\qquad (l')^3=d^3l^3\pmod{I_CJ},\qquad
h_i'=h_i/a,\quad \tau_i'=(\tau_i-bh_i/a)/d^3,\quad
\Delta'=\Delta/(ad^3).
\tag{16}
\]
Here \(a,d\in k(C)^\times\); the factor is the transition of the determinant line, not an assertion that a chosen polynomial is invariant. A source-basis change multiplies \(\Delta\) by its determinant. Replacing \(n\) by \(n-rl^3\) keeps the triple ideal fixed and adds \(rh_i\) to \(\tau_i\), leaving the wedge unchanged. Changing \(f_2\) itself changes the embedded triple and the containment conditions.

There is also a geometric interpretation in the generic normal slice \(k(C)[[m,l]]\). Choose a pencil basis with both first coefficients nonzero. Blow up the origin using \(m=lm_1\), then its common infinitely near point using \(m_1=lm_2\). At \(u=m_2-f_2\), the twice-transformed equations are
\[
H_i/l^2=h_i u+\tau_i l+\text{terms in }(u,l)^2.
\]
Thus \(\Delta\) is the wedge of their tangent covectors. Its nonvanishing means transverse intersection at the second infinitely near point; the successive contributions are \(1,1,1\), giving length three. Algebraically, solve one equation for \(n=m-f_2l^2\); the other has leading coefficient \(\Delta/h_0\) at \(l^3\). For finite colength and the stated nonzero first symbol,
\[
\Delta\ne0\iff\operatorname{length}=3,\qquad
\Delta=0\iff\operatorname{length}\ge4.
\]
Vanishing does not specify length exactly four or a global fourth extension. The formal local pair \((n,n+l^4)\) has zero determinant and length four, showing directly that formal contact compatibility is possible. It does not establish an actual global pair. The blowup charts are valid off the triple's defect divisor; poles of \(f_2\) can prevent their extension over a defect, whereas the module map (14) remains defined there. No exceptional vertical locus in these blowups is being identified with a residual component downstairs.

With weights \(\operatorname{wt}(n)=3,\operatorname{wt}(l)=1\), the displayed leading forms are \(h_i n+\tau_i l^3\). A nonzero determinant makes them generate \((n,l^3)\). If they align, their cancellation must be continued: after solving one equation exactly, the **full** initial ideal is \((n_0,l^r)\), where \(r\) is the actual generic length. The separate leading forms do not determine it. A scalar ideal valuation can give the same minimum on \((n,l^3)\) and \((n,l^4)\); the determinant records independence in a residue graded piece and therefore retains coefficient data beyond the minimum value. The contact module, transformation laws and two-blowup interpretation themselves involve no division by two and apply over any coefficient field; specialized global-source assertions can have additional characteristic hypotheses.


## Limitations

The determinant retains the actual embedded equation map and cannot
be recovered from an abstract triple or from minimum ideal valuation
alone. Its vanishing does not establish a global fourth extension,
nor a particular length greater than or equal to four. Its positive
line-bundle degree alone does not prove nonvanishing on a specified
equation pencil. The fixed-quartic source calculations and their
characteristic hypotheses remain in
[the quartic-pair argument](../arguments/normal-geometry/quartic_pair_obstruction.md#6-what-a-neighborhood-only-proof-still-needs).
The [fourth-extension criterion](embedded_fourth_extension_criterion.md)
uses the full extension class rather than just its determinant line.
