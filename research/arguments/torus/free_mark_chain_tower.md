# An auxiliary four-label chain tower

Source: `STCI-marked-arrangements.md`, December 20, 2026, §2.
Work over an algebraically closed field of characteristic zero.
This compactification retains freely selected longitudinal marks with
**only** the simultaneous intrinsic torus quotient, not the further
ambient translation quotient of [the marked fan
comparison](marked_ambient_quotient_fans.md). It provides auxiliary
pointed chains, not embedded flat degenerations of arbitrary complete
intersections. The [actual pencil tests](marked_pencil_test_curves.md)
own common-surface markings, the optional symmetric plane marking
and its sign-cover/norm identity, stable moving sections and logarithmic
zeros. These known claims are not new results of this construction.

Let $S$ be the normal single-orbit [Chow surface](chow_quotient_fan_and_blowup_comparison.md),
with dense torus $T$. Let $N\ge1$ be the number of ordered distinct
translates with local
Chow torus coordinates $(u_i,v_i)$, and $q_i=u_i/v_i$,
$\eta_i=u_i^2/v_i$. Pick one open point
$P_i=[1:t_i:u_it_i^3:v_it_i^4]$ on every translate, allowing only
common reparametrization $t_i\mapsto\lambda t_i$. This is the
diagonal intrinsic one-parameter subgroup of weights $(0,1,3,4)$.
The open parameter space is
$$
\mathcal A_N^\circ=\operatorname{Conf}_N(T)
\times((\mathbf G_m)^N/\mathbf G_m),\qquad\dim=3N-1.
$$
Weights of the Chow cycles may be retained as labels, but they are
not stability weights. A torus point determines four light labels
on an auxiliary common two-ended line:
$$
(A_i,B_i,C_i,D_i)=(x/z,w/y,zy/x^2,y^2/(xw))_{P_i}
=(t_i,t_i/q_i,u_it_i,\eta_it_i).
$$
In particular $A_iC_i=B_iD_i=y/x$ at the chosen point, and
$q_i=A_i/B_i=D_i/C_i$, $u_i=C_i/A_i$,
$u_i^-=v_i^2/u_i^3=B_i/D_i$, $1/v_i=A_i^2/(B_iC_i)$.
All four are of intrinsic torus weight one; thus they give
well-defined light labels modulo common scaling. Conversely the
four labels reconstruct the mark and translate up to that scaling.
These are not four independently chosen physical points.

Use $L_k^{\rm LM}$ for the Losev–Manin moduli of two-ended chains
with $k$ possibly coinciding light labels: each component carries at
least one light label. [Losev–Manin, §§2.1–2.2](https://arxiv.org/abs/math/0001003)
prove representability and identify $L_{k+1}^{\rm LM}\to L_k^{\rm LM}$
with the universal pointed chain. In characteristic zero the paired
labels with a common reversing involution are interpreted in
[Batyrev–Blume, Def. 6.10, Theorem 6.15, Remark 6.16](https://arxiv.org/abs/0912.2898)
as $X(C_k)$, allowing both odd and even chain length.

For one translate, the involution $\xi\mapsto AC/\xi$ exchanges
$A,C$ and $B,D$. The torus of the paired-label $X(C_2)$ is explicitly
the subtorus $AC=BD$ of $L_4^{\rm LM}$ (modulo diagonal scaling).
In cocharacter coordinates $(p,v)=(\operatorname{ord}u,
\operatorname{ord}v_i)$ the order differences of the four labels
are exactly those of the heights $0,v-p,p,2p-v$.
Their order changes along
$$p=v,\qquad p=0,\qquad v=2p,\qquad 2v=3p,$$
so the restriction of the braid fan yields the eight rays
$\pm(1,1),\pm(0,1),\pm(1,2),\pm(2,3)$.
This can also be read as the type-$C_2$ Weyl fan in the subtorus
lattice: write the four heights as $\pm a,\pm b$ after subtracting
their common pair average, so the walls are $a=0,b=0,a=\pm b$.
Explicitly $a=-p/2$, $b=v-3p/2$, and the image lattice is
$\mathbf Z^2\cup(\mathbf Z+1/2)^2$, the dual type-$C_2$ root lattice,
not the naive integer lattice in $(a,b)$.
The graph with $S$ adds just the two primitive Chow rays
$(1,0)=(0,-1)+(1,1)$ and
$(-3,-4)=(-1,-1)+(-2,-3)$, hence gives two torus-fixed point
blowups of $X(C_2)$. Equivalently it is the ten-ray single-orbit
common resolution already calculated in [the marked fan comparison](marked_ambient_quotient_fans.md#3-why-twelve-rays-occur),
not the twelve-ray model for two transverse labels.

For arbitrary arity, use the compactification
$$
\overline{\mathcal A}_N=
\operatorname{Norm}\overline{\operatorname{im}
 (\mathcal A_N^\circ\longrightarrow S^N\times L_{4N}^{\rm LM})}.
\tag{*}
$$
Allowing repeated translates first extends the interior domain to a
torus. The map into the dense torus of the product is a homomorphism
with inverse on its image given by the displayed monomial coordinates
and their ratios. Thus its image is a subtorus, and the distinct
configuration locus is dense in it. The normalized closure in (*) is
a projective normal toric variety of dimension $3N-1$.
The $S^N$ factors retain the ordered Chow points, and the paired
products in each block need not be common across blocks. Closure of
the actual subtorus, rather than naive boundary equations
$A_iC_i=B_iD_i$, avoids unintended boundary components.

Forgetting any block projects away one $S$ factor and forgets four
light labels, stabilizing the chain. For $N\ge2$ this is a morphism
of the ambient products, since the Losev–Manin forgetful maps are
morphisms. Its restriction takes the image closures to one another,
and is dominant by the open configuration interpretation. A dominant
morphism from a normal variety to the integral closure target
before normalization lifts uniquely to the normalization
(the universal property of normalization). This proves morphisms
$\overline{\mathcal A}_N\to\overline{\mathcal A}_{N-1}$,
with relative generic dimension three, compatible with successive
deletions by separatedness.

Adding a single **auxiliary free label**, rather than an entire
translate, gives the actual universal pointed-chain pullback
$$
\overline{\mathcal A}_N\times_{L_{4N}^{\rm LM}}L_{4N+1}^{\rm LM}
  \longrightarrow\overline{\mathcal A}_N.
$$
It has the two ordered pole sections and the four light sections
per block. To keep just the physical $A_i$ labels, use instead
the pullback of $L_{N+1}^{\rm LM}\to L_N^{\rm LM}$ along the
forgetful map retaining those labels. These are universal-curve
statements for auxiliary pointed chains; the geometric union of
the $N$ original curves still has $N$ branches at each physical
endpoint. There is no assertion that (*) gives the ordinary
Hilbert scheme at a component collision, resolves infinitesimal
collision directions, or carries a universal embedded CI. If one
also needs the synchronized diagonal Chow quotient of
$(\mathbf P^3)^N$ by the common intrinsic subgroup, retain that
model and take the corresponding normalized graph. Comparison
with the stable logarithmic-map *stack* and its embedded family
requires separate work.

The optional plane $y=x$ enforces a shared pair product on all
blocks. It therefore identifies the common-pair-product subtorus of the
free-mark torus with the involutive $X(C_{2N})$ torus, restricted to
distinct translates,
and picks a finite sign cover rather than the whole space (*).
The exact sign degree $2^{N-1}$ over the ordered unmarked
configuration and determinant-square identity for the plane cut of
an actual CI are already proved in
[the symmetric physical marking](marked_pencil_test_curves.md#optional-symmetric-physical-marking).
The toric compactification requires neither a CI nor this optional
plane choice. A single scalar product common to all labels does
not follow for arbitrary free marks.

The remaining distinction is substantive: the four-label frame is
a device to retain relative positions and the two ends simultaneously.
It is not independent new cycle information. Restricting to the
actual two-equation incidence locus requires the full Chow form
and additional embedded data. Forgetting whole blocks does not
preserve that CI incidence; such a subarrangement need not itself
be cut out by two homogeneous equations.
