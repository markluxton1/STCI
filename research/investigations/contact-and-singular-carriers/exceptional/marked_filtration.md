# A symbolic-power bound on the negative Milnor index

**Review status.** This extension has not received a complete independent proof check. It is kept for follow-up and is separate from the main conclusions.

Provisional local theorem for independent verification, 24 December 2026. This gives an elementary replacement for the longer double-plane argument at the *simple* common fibers. It also removes the discriminant loss there. The double-plane calculation of [double_attachment.md](double_attachment.md) has a separate application to repeated fibers.

## Statement

Let \(S=(f=0)\) be an isolated normal complex surface hypersurface germ, and \(V\subset S\) a smooth marked curve. Suppose \(JV\) is Cartier for a positive integer \(J\). Put \(r\) equal to the order of the gradient of \(f\) along \(V\), and let \(\tau\) be the actual top ordinary-power defect in the socle of the Cartier thickening \(JV\). Then
\[
 \boxed{\quad\nu(f)\ge r(J-1)-\tfrac12 J\tau\quad} \tag{19}
\]
for the negative index of the real Milnor intersection form. In fact the proof gives a stronger sum over the symbolic powers of \(V\), with no restriction on the type of singularity. A smooth point has \(r=0\) and causes no issue. At a singular point \(J\ge2\), since a principal ideal of a smooth curve on a surface forces surface regularity.

## Measuring contacts and derivatives

Choose coordinates \(T,x,y\) with \(V=(x,y)\), \(T\) a parameter on it and
\[
 f\equiv T^r x\pmod{(x,y)^2}.
\]
Use \(R=\mathbf C\{T\}\) and its fraction field \(K\). At the generic point of \(V\), the implicit expansion on \(S\) expresses \(x\) as a series in \(y^2 K[[y]]\). For an ambient analytic germ \(q\), let \(v(q)\) be its order in \(y\) after substitution, setting it infinite for zero. Thus this order measures symbolic powers of the curve in the surface. For \(i\ge1\) let \(F_i\) consist of the ambient germs with \(v(q)\ge i\).

For \(1\le i\le J\), define \(s_i\) by
\[
 T^{s_i}R=\{q_x|_V:q\in F_i\}\subseteq R.
\]
These integers increase weakly from \(s_1=s_2=0\), since \(x\in F_2\), and satisfy \(s_i\le r\), since \(f\in F_i\). For \(0\le i<J\), define \(t_i\) by the fractional ideal of leading coefficients
\[
 T^{-t_i}R=\{[y^i]q|_S:q\in F_i\}\subseteq K,
\]
using the full ambient ring for \(F_0\). The denominators are bounded for each \(i\) by truncating the fixed implicit expansion. The ideal contains one by \(y^i\). We have \(t_0=0\). Multiplication by \(y\) gives \(t_i\ge t_{i-1}\), and multiplication of leading coefficients gives \(t_i+t_j\le t_{i+j}\) whenever \(i+j<J\). Moreover
\[
 t_{J-1}=\tau .
\]
Indeed, modulo the equation of \(JV\) the complete-intersection algebra is finite free of rank \(J\) over \(R\), with generic algebra \(K[y]/(y^J)\). Its socle, the annihilator of \((x,y)\), is precisely the intersection with \(K y^{J-1}\) by torsion-freeness. The colength of \(R y^{J-1}\) there is exactly \(t_{J-1}\).

The basic comparison is
\[
 s_{i+1}-s_i\le t_i-t_{i-1}\qquad(1\le i<J).
\]
Take an element realizing \(s_i\) and multiply by \(T^{t_i-t_{i-1}}\). The coefficient at order \(i\) now belongs to \(T^{-t_{i-1}}R\). Cancel it by subtracting \(y\) times a suitable element of \(F_{i-1}\). The correction has zero \(x\)-derivative on \(V\), so the comparison follows. Consequently
\[
 s_{i+1}\le t_i,\qquad
 \sum_{i=2}^{J} s_i\le\sum_{i=0}^{J-1} t_i\le J\tau/2. \tag{20}
\]
The last inequality pairs complementary indices.

## Paying for all derivative orders

The geometric estimate is
\[
 \nu(f)\ge\sum_{i=2}^{J}(r-s_i). \tag{21}
\]
Here is a finite sequence of local perturbations proving it. Consider the integers \(i=J,J-1,\ldots,2\) in this order, starting from the current surface equation \(F=f\) with current gradient order \(r\). At step \(i\) its current gradient order is some \(r'\ge s_i\). If \(r'=s_i\) do nothing. Otherwise take \(q_i\in F_i\) with \(q_{i,x}|_V=T^{s_i}\) and replace \(F\) by \(F+\epsilon q_i\) for sufficiently small generic \(\epsilon\). The new gradient order at the original point is \(s_i\), because all the germs used have zero \(y\)-derivative along \(V\). At \(r'-s_i\) distinct nearby points of \(V\) away from the origin the new gradient has simple zeros, by the one-variable equation \(T^{r'-s_i}\cdot\text{unit}+\epsilon=0\).

At each of these points \(q_i\) is a coordinate, since its \(x\)-derivative is nonzero. On the smooth germ \(q_i=0\) there the restriction of the prior equation \(F\) has order at least \(i\) on \(V\). Indeed \(F-f\) consists only of terms in the original \(F_{i+1}\), and \(q_i|_S\) has order at least \(i\). Equivalently, over \(K[[y]]\) the implicit solution of \(q_i=0\) agrees with that of \(f=0\) through order \(i-1\), and the higher perturbations do not change that agreement. Thus the restriction has finite order \(L\ge i\), with unit leading factor at each of the chosen nearby points. Finiteness follows also from the different gradient orders. If the two hypersurfaces shared the component along \(V\), irreducibility of the current normal germ would force \(q_i\) to be a multiple of \(F\), contradicting \(s_i<r'\). The finitely many leading coefficients involved are meromorphic in \(T\), so by shrinking they are units away from the origin in the punctured disk.

In coordinates \((T,q_i,y)\) the perturbed equation is therefore
\[
 y^L\cdot\text{unit}+q_i W,\qquad W|_V\text{ has a simple zero}.
\]
It is an \(A_{L-1}\) point with at least \(i-1\) negative squares. The germ left at the origin is smooth or again isolated by upper semicontinuity of fiber dimension for the gradient equations, hence normal. Use disjoint inner Milnor balls for it and the split points. Their negative definite subspaces inject together into the previous Milnor fiber, by the local perturbation argument of [strict_rank.md](strict_rank.md). This permits the next step to be carried out on the remaining germ. Once a smooth germ is reached all lower \(s_i\) are zero.

With \(s_{J+1}=r\), summing gives
\[
 \nu(f)\ge\sum_{i=2}^{J}(i-1)(s_{i+1}-s_i)
 =\sum_{i=2}^J(r-s_i).
\]
This proves (21). Combining with (20) proves (19).

## Consequences for the exceptional fibers

In the simple-fiber situation of [ramified_vertical_rank.md](ramified_vertical_rank.md) use \(J=N\) and its local formula \(k-m=(N-1)(m-r)+\tau\). There \(r\le m\). Formula (19) gives the sharp estimate
\[
 \nu\ge m(N-1)-N(k-m)/2.
\]
Indeed the surplus of the lower bound in (19) over this right side is \((m-r)(N-1)(N/2-1)\ge0\) for integral \(N\ge1\). This removes every assumption on the singularity and every discriminant loss at a simple fiber. In particular the argument only needs normality of the general member along the fiber and the specified divisorial relations, without a reducedness hypothesis on the horizontal divisor for this local step.

At a repeated fiber where the general member is normal use \(J=\alpha n-w>0\), \(N=J/\alpha\), and \(k=\operatorname{ord}((\mathrm{eq}\,JD)|_V)/\alpha\), as in [double_attachment.md](double_attachment.md). Let \(m\) be the full multiplicity of the horizontal divisor on \(V\) at an attachment, and \(r\) the derivative order of the surface there. With \(z\) exceptional and \(y\) the equation of the vertical fiber in the exceptional surface, a local equation reads \(y^\alpha H+z A=0\), with \(H|_V,A|_V\) of orders \(m,r\). Thus \(z/y^\alpha\) has order \(m-r\) along \(V\). Comparing \(z^J/g^\alpha\) for an equation \(g\) of \(JV\), and using the power–socle formula, gives
\[
 k=N(m-r)+r+\tau.
\]
For \(r\le m\), (19) implies the full target
\[
 \nu\ge Jm-\alpha m-J(k-m)/2 \tag{22}
\]
whenever \(N\ge3\). Indeed the difference of the two lower bounds is
\[
 (\alpha-1)m+(m-r)\{1+J(N-3)/2\}.
\]
For \(r>m\) the estimate can lose substantially. The double-plane argument for \((r,m)=(2,1)\) in [double_attachment.md](double_attachment.md) gives (22) in that case as well.

## Source of the argument

The local perturbation of an isolated singularity and retention of its negative Milnor directions is the method used in [Djaljapayan, D5, §4.1](https://hexagonmath.org/pdf/2612.05475v1). The new point here is to run a whole sequence of such perturbations, paid for by the derivatives available in the symbolic powers. The socle notation agrees with the [local power–socle theorem](https://github.com/markluxton1/STCI/blob/1132587e7c8522d30556664d9b88dfd2c5e3aec1/research/arguments/carriers/normal_index_socle_and_torsion.md#2026-10-14-generalization-normal-index-socle-theorem) used only for the applications after (21).
