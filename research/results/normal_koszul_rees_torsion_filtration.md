---
id: STCI-R-0145
type: result
title: Normal Koszul pages and torsion in the deformed equation module
scope: "#scope"
statement: "#statement"
proofs:
  - name: exact couple of the extended Rees normal Koszul complex
    at: "#proof"
    using: [STCI-R-0030, STCI-R-0065]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---
# Normal Koszul pages and deformation torsion

## Scope

Let \(R\) be Noetherian, \(I=(x,y)\) a regular sequence and \(J\subset I\) an ideal. Write \(B=R/I,\ M=R/J,\ K=IM,\ S=\operatorname{gr}_I R,\ H=\operatorname{in}_I J\), and \(Q=H/S_+H\). The finite-page comparison is local and works in arbitrary characteristic. For convergence to the filtered equation module use the finite nilpotent or complete Noetherian setting of [R-0065](normal_koszul_comparison_defect.md). These constructions give graded sheaves for a regular codimension-two immersion.

Use the [extended Rees construction](../arguments/normal-geometry/rees_equation_persistence.md#delta-as-the-specialization-of-equation-module-torsion)
\[
\mathcal P=R[u,I/u],\quad \widetilde J=JR[u,u^{-1}]\cap\mathcal P,\quad
\mathcal A=\mathcal P/\widetilde J,\quad L=(x/u,y/u).
\]
The equation module on the zero section is \(\mathcal N=\widetilde J/L\widetilde J\). Its \(u\)-power torsion \(\mathcal E\) has special fiber \(\mathcal E/u\mathcal E=\Delta\), the kernel of the [ordinary equation comparison](local_filtration_comparison_defect.md). Multiplication by \(u\) has weight \(-1\).

## Statement

Let \(C_{r,n}=\ker(Q_n\to E_{r+1}^{1,n})\) be the classes lost **through** page \(r\), with \(C_{0,n}=0\). There are canonical identities
\[
C_{r,n}=\operatorname{im}\big((0:_{\mathcal E}u^r)_n\to\Delta_n\big),
\qquad
\Delta_n/C_{r,n}\ \xrightarrow[\ \cdot u^r\ ]{\sim}\
(u^r\mathcal E/u^{r+1}\mathcal E)_{n-r}.
\]
The first page by which a defect class dies is the least \(r\) for which it has a local lift annihilated by \(u^r\). The incoming image on page \(r\) is \(C_{r,n}/C_{r-1,n}\). The formulas recover the successive \(u\)-power quotients over the curve, including punctual torsion. Extension data between these quotients can still matter.

## Proof

Give each Koszul generator of \(W=K_{\mathcal A}(x/u,y/u)\) weight one. In homological degree \(i\) and weight \(n\) its coefficients identify with \((K^{n-i})^{\binom 2i}\), using \(K^j=M\) for \(j\le0\). These are precisely the shifted filtration steps of the normal Koszul complex in R-0065. The algebra \(\mathcal A\) embeds in \(M[u,u^{-1}]\). Multiplication by \(u\) is termwise injective on \(W\), taking each filtration step into its predecessor. Reduction gives \(K_{S/H}(X,Y)\). The long exact sequence of multiplication by \(u\) is therefore the exact couple of that filtration, with the indicated shifts.

The ambient Koszul complex on \(x/u,y/u\) resolves \(\mathcal P/L=B[u]\). Modulo \(u\) the ambient sequence becomes the polynomial variables \(X,Y\) in \(S\). At primes over \(u\), the long exact sequence of reduction and Nakayama's lemma kill all positive Koszul homology. Away from \(u=0\), exactness follows from regularity of \(x,y\). Hence
\[
H_1(W)=\operatorname{Tor}^{\mathcal P}_1(\mathcal A,B[u])=\mathcal N,
\qquad H_0(W)=B[u].
\]
The Tor identification follows by tensoring the ideal sequence of \(\widetilde J\) with \(B[u]\), since \(\widetilde J\subset L\). Multiplication by \(u\) is injective on \(H_0(W)\), so reduction induces the surjection \(\mathcal N\to\mathcal N/u\mathcal N=Q\). In particular all classes in the first homological row lift to cycles and have no outgoing differential.

In an exact couple in any abelian category, the boundaries through page \(r\) are the image of the kernel of the \(r\)th power of the structure map under reduction to the first page. Here that map is \(u\) on \(\mathcal N\). Since \(\mathcal E\cap u\mathcal N=u\mathcal E\), this gives the first identity. Multiplication by \(u^r\) on \(\Delta=\mathcal E/u\mathcal E\) gives the second. The reduced and unreduced complexes compute the derived tensor products with the marked zero section and their canonical reduction map. Thus the identifications agree on overlaps of normal frames. [Stacks Project, Lemma 12.21.4](https://stacks.math.columbia.edu/tag/011T)

For the maximal-ideal filtration of a Noetherian local ring and finite modules with stable filtrations, Sammartano's Theorem 2 and Remark 3 already relate the degree gap of a negative consecutive cancellation to its spectral-sequence page. Here the coefficient modules live on the marked curve. [Sammartano, *Consecutive cancellations in Tor modules over local rings*](https://doi.org/10.1016/j.jpaa.2016.05.017)

## A punctual family and its actual slice

For the characteristic-zero family of [R-0068](punctual_comparison_defect_family.md), put \(B=k[[t]],\ a=t^s,\ s\ge1,\ m\ge2\). Its full initial ideal is \((aX,aY,Y^m(X-Y))\), and the whole defect is \(B/(a)\) on \(q=Y^m(X-Y)\) of weight \(m+1\). The generic intersection has an additional factor away from the mark.

| Calculation | Only source weight reaching \(q\) | Incoming differential |
| --- | ---: | --- |
| Relative to the marked curve | 2 | \(d_{m-1}\) |
| Actual closed slice, \(m\ge3\) | 3 | \(d_{m-2}\) |
| Actual closed slice, \(m=2\) | none | Coprime quadratic symbols, zero defect |

The relative degree-zero socle is \(aB\). In positive degrees the graded algebra agrees with \((B/a)[X,Y]/(Y^m(X-Y))\), free over \((B/a)[X]\) by monicity up to sign in \(Y\). Hence \(X\) kills no positive-degree class. This leaves only the weight-two Koszul source. On the actual closed slice for \(m\ge3\), the initial ideal \((X^2,XY,Y^{m+1})\) has socle generated by \(X,Y^m\). Only the first can reach the defect of weight \(m+1\). For a chain representative, \((a+x)e_x\wedge e_y\) has boundary with leading pair \((Y^m,-Y^m)\) in the relative family, giving \(q\). Its coefficient specializes to \(x\), shifting the source by one in the indicated slice.

Thus \(\mathcal E\simeq B[u]/(t^s,u^{m-1})\) on a generator of weight \(m+1\). A homogeneous lift of \(q\) generates \(\mathcal E\) by nilpotence of \(u\). It is killed by \(a\) because there are no larger weights. The page formula gives a copy of \(B/(a)\) in each of the \(m-1\) successive weights and zero thereafter, determining all homogeneous relations. The support length \(s\) along the curve and the cancellation page \(m-1\) vary independently.

## Limitations

The page quotients allow nontrivial extensions over the marked curve. The two page counts in R-0068 use separate calculations of the relative and actual slice cones. For sufficient hypotheses for comparing the two filtrations under slicing see [R-0063](normal_flat_comparison_specialization.md).

## Review

Independent reconstructions identified the shifted Rees complex and the Tor reduction map, checked the grading and coordinate independence, and verified the two page counts from the actual full initial ideals.
