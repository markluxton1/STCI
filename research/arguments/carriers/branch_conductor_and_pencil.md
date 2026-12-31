# Descending an equation and its reciprocal

The [branch test](../../results/branch_leading_coefficients.md) fixes
vanishing orders on the normalization of an integral surface \(X\).
There are two ways to reconnect this test with the actual pair of
equations. On the surface, a conductor correction locates the
dualizing section inside a larger thickening. On a curve cut out by
a pencil, a reciprocal tests descent in a specified degree.

## The two thickenings around a possible intersection

Use [R-0200's notation](../../results/branch_leading_coefficients.md#scope)
with \(X\) normal off \(C\). No irregularity assumption is needed
here. Put \(d=rb\) and \(\mu=ad/c=r\sum f_i n_i\). The conductor
\(\mathfrak c\) is the largest ideal of the normalization contained in
\(\mathcal O_X\). As an ideal on \(Y\) it is
\(\mathcal O_Y(-\Delta)\) with \(\Delta=\sum c_i\Gamma_i\).
Indeed [finite duality](https://stacks.math.columbia.edu/tag/0AU3)
identifies it with \(\omega_Y\otimes\nu^*\omega_X^{-1}\), a
reflexive sheaf on the normal surface. This also gives
\(K_T\cdot A=-\sum c_i(Ln)_i\) in the linear term of R-0200.
The difference between \(K_T\) and the numerical pullback of \(K_Y\)
is exceptional.

Compare the two ideals and their curves
\[
 J^-=\nu_*\mathcal O_Y(-rD),\qquad
 J^+=\nu_*\mathcal O_Y(-rD-\Delta),\qquad
 B^\pm=V_X(J^\pm).
\]
Assume \(rn_i\ge c_i\) for every \(i\), so both are ideals on \(X\).
The plus sign corresponds to the **larger** thickening. Both curves
are pure by the generic valuation description. Their generic lengths
are \(\mu-\delta\) and \(\mu+\delta\), respectively, where
\(\delta\) is the generic normalization quotient length.

Indeed at \(\eta_C\) let \(R\) be the local ring with normalization
\(\bar R\). Applying \(\operatorname{Hom}_R(-,R)\) to
\(0\to R\to\bar R\to\bar R/R\to0\) gives
\(R/\mathfrak c\simeq\operatorname{Ext}^1_R(\bar R/R,R)\).
Here \(R\) is one-dimensional Gorenstein and \(\bar R\) is maximal
Cohen–Macaulay. [Local duality](https://stacks.math.columbia.edu/tag/0A81)
gives length \(\delta\), hence
\(\operatorname{length}_R(\bar R/\mathfrak c)=\sum f_i c_i=2\delta\).
Comparing each quotient with the corresponding quotient of \(\bar R\)
proves the length assertions.

For the critical twist one gets
\[
 \begin{aligned}
 H^0(\omega_{B^+}(4-a-d))&\simeq H^0(Y,\mathcal O_Y(rD-dH)),\\
 H^0(\omega_{B^-}(4-a-d))&\simeq H^0(Y,\mathcal O_Y(rD-\Delta-dH)).
 \end{aligned}                                                   \tag{1}
\]
To see this, a rational multiplier taking a normalization ideal into
\(\mathcal O_X\) necessarily takes it into the conductor, since its
image is a normalization module. Thus
\(\mathcal Hom_X(J^+,\mathcal O_X)=\nu_*\mathcal O_Y(rD)\) and
\(\mathcal Hom_X(J^-,\mathcal O_X)=\nu_*\mathcal O_Y(rD-\Delta)\),
by testing divisorial ideals at prime curves of \(Y\). Dualize the
ideal sequences into \(\mathcal O_X(-d)\). Hypersurface adjunction
identifies the first Ext sheaf of each quotient with the indicated
dualizing twist, and \(H^0,H^1\) of \(\mathcal O_X(-d)\) vanish.

The first space has dimension at most one. Its divisor class has degree
zero against the ample \(H\) on \(Y\), so a nonzero section forces
\(rD\sim dH\). The inverse gives the degree-\(d\) section \(g\)
with divisor \(rD\). Our conductor thresholds make it descend, and it
lifts homogeneously. Conversely such a mate gives the class \(1/g\).
In local frames
\[
      J^+=g\mathfrak c\ \subseteq\ (g)\ \subseteq\
      J^-=g\nu_*\mathcal O_Y .
\]
The class of \(1/g\) has annihilator \((g)\) on \(X\), since
multiplication must make it regular. Thus the
[marked-plane description](../equations/branch_jet_comparison.md#recognition-and-the-common-factor)
on any ordinary neighborhood containing \(B^+\) sees exactly the
actual complete intersection between the two curves. For the quartic,
\(B^+\subset W_j=V(\mathcal I_C^{j+1})\) once
\((j+1)e_i\ge rn_i+c_i\) for all \(i\), simply by testing the orders
\(e_i=v_{\Gamma_i}(\mathcal I_C)\). For \(\delta>0\)
the second space in (1) vanishes by negative degree. The smaller
curve is useful for **extending sections**. Looking only for a critical
dualizing section on that same curve would lose the solution.

## What a pencil retains

For the fixed quartic, now allow any integral carrier \(X=V(F_a)\),
including conductor away from \(C\). The
[generic pencil argument](https://github.com/markluxton1/STCI/blob/33144f07f2f8fe1fd03837c5a890d3700d2b70a0/research/investigations/mathematical-simplification/proofs/curve.tex)
takes two general quadrics \(P,Q'\), \(K=k(t)\) and
\[
 B=V(F_a,P-tQ')\subset\mathbf P^3_K,\qquad Z=B\cap C_K .
\]
The generic curve is geometrically integral by Bertini, with base
points smooth on \(X\) and away from \(C\). The graph of
\(P/Q'\) preserves the generic local ring along \(C\) as
\(R=\mathcal O_{B,Z}\), with \(Z\) one degree-eight point over \(K\).
A section of \(\mathcal O_B(d)\), \(d>0\), whose zeros have support
\(\{Z\}\) gives a mate in
the **same degree**, up to scalar and multiples of \(F\).
All pencil members on \(X\) must be integral for the cited argument.
The pinned proof supplies the quadric bound by cone degeneration.
For a cubic pencil [Benoist, Theorems 0.1 and 0.5](https://arxiv.org/pdf/0911.1118)
suffice, and the marked degree is twelve.

Indeed each vertical prime is then a whole reduced Cartier fiber. Remove
its signed order by multiplying by a power of its defining form.
The resulting rational section is regular in codimension one, hence
extends by \(S_2\), with zeros only on \(C\). If the sum of removed
orders is \(M\), restriction to \(B\) changes the original section by
a \(K^*\)-multiple of \((Q')^{-M}\). Both sections are units at
a base point, so \(M=0\). Lift by the hypersurface sequence. A ratio
in \(K^*\) of two such surface sections cannot have a zero or pole
on the pencil line and is constant.

For a rational section \(h\ne0\) of \(\mathcal O_B(-d)\) regular off
\(Z\), put \(\lambda(h)=\operatorname{length}_R R/(R:h)\) in a local
frame, with \((R:h)=\{u\in R:uh\in R\}\). Let \(D_{\rm off}\) be its
zero divisor away from \(Z\), using the actual local rings. Then
\[
        \lambda(h)-ad/4=\lambda(1/h)+\deg_K(D_{\rm off})/8.       \tag{2}
\]
In fact \(I=\mathcal O_B\cap h^{-1}\mathcal O_B(-d)\) is isomorphic
to \(hI=\mathcal O_B(-d)\cap h\mathcal O_B\). The two colengths
differ by \(\chi(\mathcal O_B)-\chi(\mathcal O_B(-d))=2ad\),
giving (2). A zero off the mark makes the reciprocal nonregular
there. Thus equality \(\lambda(h)=ad/4\) gives precisely a regular
reciprocal with zeros supported at the mark.
The mark term can detect failure of membership in a singular local
ring even when the reciprocal vanishes on every normalized branch.

There is no strict asymptotic slope test for all such \(h\) on \(B\).
Take any nonzero nonunit \(u\in R\), put
\(s=\operatorname{length}_R(R/uR)\), and glue its local Cartier
divisor with zero off \(Z\) to define \(D_Z\) of degree \(8s\).
For the least integer \(l\) with \(8sl-2ad\ge p_a(B)\),
Riemann–Roch gives a section of \(\mathcal O_B(lD_Z-dH)\).
Since \((u^l)\subseteq(R:h)\), its pole length is at most \(ls\),
only a bounded amount above \(ad/4\) as \(d\) grows on this fixed
curve. Riemann–Roch supplies no homogeneous lift on \(X\) in this
argument. The exact equality in (2) is
where the pencil recovers a homogeneous equation.

## One rational mark and seven deleted points

The preceding pencil has one **degree-eight** point. A different
[proposed fixed-surface equivalence](../../investigations/proof-audit/dec31-source-reconciliation/notes/STCI-one-rational-point-over-kC.md#the-curve-and-the-assertion)
keeps \(K=k(C)=k(u)\) itself. In characteristic zero choose a general
binary septic \(D\) and general quadratic lifts
\(A_0|_C=sD,\ A_1|_C=tD\). On the generic cut of any integral carrier
\(X\) by \(A_1-uA_0\), delete the seven fixed roots of \(D\). The
remaining affine curve \(Y\) has rational mark \(P=c([1:u])\) with
\(\mathcal O_{Y,P}=\mathcal O_{X,\eta_C}\) via the pencil graph.
For each \(b>0\) the claim identifies degree-\(b\) mates on \(X\)
modulo \(k^\times\) with sections of \(\mathcal O_Y(b)\) vanishing
exactly at \(P\) modulo \(K^\times\), without prescribing poles at
the deleted points.

The [pencil argument](../../investigations/proof-audit/dec31-source-reconciliation/notes/STCI-one-rational-point-over-kC.md#why-this-special-pencil-works)
uses variation of the septic to avoid **every** bad fiber, and an
off-curve base point since the remaining base length is \(4a-7r>0\)
for carrier degree \(a\) and multiplicity \(r\). Each vertical prime
is then a whole reduced Cartier fiber. Removing its signed order gives
a rational section regular in codimension one, hence global by \(S_2\).
If the sum of removed orders is \(M\), the generic restriction changes
by \(A_0^{-M}\) up to scalar. Both sections are units at the off-curve
base point, forcing \(M=0\). This explains the preserved degree.
Any nonconstant quotient from \(K^\times\) has a vertical zero or pole.

At singular \(P\) a prescribed colength does not specify the Cartier
class. For existence in **some** degree the proposed test on the
partial normalization \(\nu:Y'\to Y\) at \(P\) is
\(\sum n_i[P_i]=b[\nu^*\mathcal O_Y(1)]\) in \(\operatorname{Pic}(Y')\),
all \(n_i>0\) on the points over \(P\). A power absorbs the conductor
there. Other singular local rings must be retained, just as in
[fixed-carrier descent](../../frameworks/carrier-normalization/carrier_descent.md).

Conversely an [abstract pointed curve](../../investigations/proof-audit/dec31-source-reconciliation/notes/STCI-pointed-curves-and-residual-classes.md#3-an-intrinsic-recognition-test)
needs an appropriate completion and four sections, a constant frame
recovering the marked trajectory, the prescribed quadric pencil and a
degree-zero saturated line of defining equations modulo that pencil.
For \(a\ge3\) a general moving \(F_0+uF_1\) through \(C\) gives line
\(\mathcal O(-1)\) despite the correct marks and bidegree. Uniqueness
for singular completions is unsettled. These are provisional statements
about this construction. In [opposite plane pencils](../torus/joint_endpoint_projection.md)
two different subfields may occur, so the ratio and denominator
conditions have independent content. Likewise [lower normal terms](../equations/polarized_sections.md#lower-terms-and-a-common-homogeneous-source)
must descend to \(K\) and belong to the original common homogeneous
image, even after a geometric order-lowering construction.

The [successive blowup comparison](../../investigations/proof-audit/dec31-source-reconciliation/notes/STCI-quartic-pencils-and-successive-blowups.md)
provisionally computes the subgroup generated by the transverse quartic
comparisons in the first blowup kernel. For multiplicity \(r\ge2\) its
dimension lies between \(2r-3\) and \(\binom r2\); equality with the full
kernel holds through multiplicity three and at ordinary multiple points,
but can fail for every multiplicity at least four. Three ratios of four
actual quartic sections, with joint multiplication on normalized branches,
recover the completed first transform for a general auxiliary pencil.
With \(\delta\) known, branch jets modulo the \(2\delta\)-th powers
of consistent branch parameters suffice. Retain the note's hypotheses
and the distinction between the subgroup and the complete local algebra.
