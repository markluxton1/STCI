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
