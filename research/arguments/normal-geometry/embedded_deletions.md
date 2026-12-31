# Embedded deletions, ribbons and the missing section

Fix \(C=[s^4:s^3t:st^3:t^4]\) over an algebraically closed field
of characteristic zero. Write \(I=\mathcal I_C\) and measure line
degrees on \(\mathbf P^1\), where the ambient hyperplane is
\(H=\mathcal O(4)\). The numerical classifications, ribbon pairings
and examples in the dated sources below are **working calculations**.
They do not assert existence of homogeneous defining pairs.

## The triple containing every ribbon

A pure triple of generic type \((1,2)\) is \(V(I^2)\). Indeed \(I^2\)
vanishes generically in its structure sheaf, hence everywhere by purity,
and the first neighborhood is pure of the same degree. Its layers are
\(\mathcal O_C,\mathcal O(-7)^2\), giving \(12n-11\). It contains
every ribbon
\[
 I/I^2=\mathcal O(-7)^2\twoheadrightarrow L=\mathcal O(d-7)
\]
defined by two binary forms without common zeros, for instance
\((s^d,t^d)\) for **any** \(d\ge0\). Their polynomials \(8n+d-5\)
are unbounded even over that single top. A finite-type flat flag family
cannot include them all.

For generic type \((1,1,1)\) the canonical double \(D\) is unique.
The [triple calculation, §§1–3](../../investigations/proof-audit/dec28-source-reconciliation/moments/STCI-pure-triple-structures.md)
uses the extension
\[
 0\longrightarrow L^2\longrightarrow
 I_D/II_D\longrightarrow\mathcal O(-7-d)\longrightarrow0 .
\]
A surjection of the middle term to \(L^2(\Delta)\), nonzero on
\(L^2\), gives polynomial \(12n+3d+\deg\Delta-18\). The computed
splittings give **two** minima \(12n-16\), the unique degree
\(-12\) quotient over each of the two coordinate \(d=0\) doubles.
The defect has degree two. The quadric triple has \(12n-15\).
In particular the square-zero triple is a different case. Compare
the [osculating quotient and its defects](osculating_ribbon_obstruction.md)
and the [embedded fourth extension](intrinsic_fourth_extension.md).

For [four copies](../../investigations/proof-audit/dec28-source-reconciliation/moments/STCI-pure-quadruple-structures.md)
the reported constants are \(-33,-32\) and all \(\chi\ge-30\),
with \(-32\) unique to \(4C\) on \(Q\). For [five](../../investigations/proof-audit/dec28-source-reconciliation/moments/STCI-m5-hilbert-polynomials.md)
the types \((1,2,2),(1,2,1,1)\) have lower bounds \(-37,-42\)
respectively, while the curvilinear list is \(-55,-51,-49\) and
\(\chi\ge-47\). The [five-translate pure collision list](../../investigations/proof-audit/dec28-source-reconciliation/moments/STCI-Chow-moments-and-five-collisions.md)
is narrower. A polynomial alone cannot identify a collision.

## Recovering a top from deletions

Fix bounded polynomials and one ambient frame. For two **distinct**
pure one-copy deletions of an existing pure top, the two kernels in
its structure sheaf intersect trivially at generic points, hence
everywhere by purity. Their scheme union recovers the top. With flat
DVR flags \(D,E\subset X\) whose union agrees generically with \(X\),
the missing ideal of \(D_0\cup E_0\) in \(X_0\) is
\(\operatorname{Tor}_1^V(\mathcal O_{D\cap E},\kappa)\).
Here the intersection is relative and \(\kappa\) is the residue field
of \(V\). Coinciding deletions can leave a line still requiring its
embedding. A fixed quotient requires the **surjective locus** in
projectivized Hom. See [the flag proof and signed controls](../torus/marked_embedded_deletions.md)
for bounded choices, descent and the effect on larger CI extensions.
For a known CI type \(4\le a\le b\), [negative linkage](../residuals/residual_liaison.md#2-the-residual-uniquely-remembers-the-complete-intersection)
already recovers both equation spaces from one embedded deletion.

## The section pairing on a ribbon

For an actual singleton endpoint in the scope of
[R-0151](../../results/penultimate_coordinate_sections.md),
the four coordinate sections survive the last step. The omitted fifth
section \(s^2t^2\) is tested on **earlier** pure truncations.
[R-0170](../../results/early_fifth_coordinate_loss.md) gives loss by
stage three in types \((6,6),(5,8)\). [R-0171](../../results/first_loss_complementary_equations.md)
puts all five multiples of the indicated missing complementary class
in the next leading equation space. These tests concern the actual
embedding.

The [canonical pairing calculation](../../investigations/proof-audit/dec31-source-reconciliation/notes/STCI-ribbon-and-canonical-pairing.md)
starts with an ambient extension \(0\to U\to B\to M\to0\),
\(\mu:U\to\omega_C H^{-l}\), and a section \(m\) of
\((0:_M I)\otimes H^{l-1}\). After twisting by \(l-1\), pushing out
by \(\mu\) and pulling back by \(m\), the kernel is
\(L=\omega_C H^{-1}=\mathcal O(-6)\). Multiplication gives a map
\(b_m:N^\vee\to L\). The resulting genus-five ribbon \(R_m\) maps
to the ambient space by \(f_m\), an embedding exactly when \(b_m\)
is onto. The middle term \(E_m\) is a line bundle there. The functional
on **all** binary quartics represents
\[
 [E_m\otimes f_m^*\mathcal O(1)\otimes\omega_{R_m}^{-1}]
 \in H^1(L)\simeq H^0(H)^* .
\]
One vanishing coordinate cannot identify the canonical bundle.

For a [simultaneous list](../../investigations/proof-audit/dec31-source-reconciliation/notes/STCI-ribbons-from-one-multiplication-map.md)
write \(G\) for the subsheaf generated by those socle sections.
The normal maps must factor through \(G\), and the functional
\(\eta_m(\ell)=\lambda_m(\ell)+\langle\gamma(\ell),b_m\rangle\)
must vanish on relations of
\(H^0(G)\otimes H^0(H)\to H^0(GH)\). Here \(\lambda_m\) is the
untwisted boundary of the pulled-back extension and \(\gamma\) the
ambient first-neighborhood hyperplane boundary. The two tests recover
the extension on \(G\) in that calculation. Point torsion can
contribute an extra functional. For \(G=\mathcal O(1)\) in binary
degrees and nonzero normal map the sources are point blowups of one
embedded genus-six ribbon with ideal \(\mathcal O(-7)\).

Two limits of such information are explicit.

* On a **line**, the [depth calculation](../../investigations/proof-audit/dec31-source-reconciliation/notes/STCI-depth-of-homogeneous-multiplication.md)
  uses \(x^p,\ y^{2k}-B_0xy^k-Ax^2\) with \(p\ge3,\ k\ge4\),
  coprime nonzero binary \(A,B_0\) of degrees \(2k-2,k-1\).
  In its prescribed direction \(y^{(p+1)k}\mapsto f x^{p-1}y^{2k-1}\)
  with mixed generators sent to zero, failed homogeneous lifting first
  appears at layer \(2k-2\) after separating point torsion. This gives
  no such bound for the quartic.
* On \(8C\subset Q\), the [twist-five gluing example](../../investigations/proof-audit/dec31-source-reconciliation/notes/STCI-successive-extensions-and-global-sections.md)
  has 21 versus zero **top** sections lifting for trivial versus
  general gluing, hence 36 versus 15 total. This changes a module
  with matching shorter intervals on the same curve. It does not
  produce two ambient ideals.
