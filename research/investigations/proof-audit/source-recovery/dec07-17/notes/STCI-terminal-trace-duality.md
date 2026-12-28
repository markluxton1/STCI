# Opposite tangent tests for the same marked points

## Conclusion

Over an algebraically closed field of characteristic zero, put $e=3v+2$, $v\ge2$, $n=3e$, $k=4v+1$. On $Q=\mathbf P^1_x\times\mathbf P^1_y$ let $C$ be the graph $y=x^3$, of class $(3,1)$. There are two proper complete intersections $Z_\pm$ of pairs of curves of type $(e,3e)$ with all the following properties.

- Their common reduced support $U\subset C$ consists of $2e$ points with distinct $y$-coordinates.
- At each mark both schemes are curvilinear of length $n$ and transverse to $C$. Write $Y_h=Z\cap hC$ for their traces.
- In one example a curve of type $(1,k)$ contains $Y_2$. In the other none does. Thus the earlier sufficient interpolation test fails in one example and passes in the other.
- Both use the same smooth direction curve $D$ of class $(e,e)$ satisfying the ruling torsion condition. Each pair lifts to actual degree-$4e$ surfaces of order $e$ with the specified residuals on $Q$ and compatible exceptional tower through level $1+\lfloor e/7\rfloor$.

The two towers need not agree with each other beyond $D$. No claim of continuation to $3e$ or of singleton support in three-space is made. The examples separate the terminal trace condition from the full ambient problem.

## 1. What duality says

Let $L=(e,3e)$, $T=(1,b)$, $b=2(e+v+1)-1$, $M=K_Q+2L-T=(2e-3,6e-2-b)$. For any such terminal intersection the residual of $Y_2$ in $Z$ is $Y_{n-2}$, by the local ring $K[t]/t^n$ with $t$ an equation of $C$. There is an equality
$$
h^1(\mathcal I_{Y_2}(T))=
h^0(\mathcal I_{Y_{n-2}}(M))-h^0(\mathcal I_Z(M)).
$$
Indeed the quotient of the two ideals on the right, twisted by $M$, identifies by adjunction with $\omega_{Y_2}(-T)$. The Koszul resolution of $Z$ gives $H^1(\mathcal I_Z(M))=H^2(K_Q-T)=H^0(T)^*$ since $M-L=(e-3,e-2v-3)$ has vanishing higher cohomology. By naturality of the trace pairing the connecting map is dual to evaluation on $Y_2$. Equivalently, residues on $Z$ pair sections supported on $Y_2$ against the restrictions to $Y_2$. Thus duality translates the failure into an extra equation through the complementary trace. It does not decide its existence.

For clarity, projecting to $y$ gives the kernel bundle $V$ of $\mathcal O^2\to p_*\mathcal O_{Y_2}(1,0)$. Distinct ruling images make this onto, including tangent vectors along fibers. Write $V=\mathcal O(-\alpha)\oplus\mathcal O(-\beta)$, $\alpha\le\beta$, $\alpha+\beta=4e$. Failure of evaluation at $(1,b)$ is equivalent to $\beta\ge b+2$, hence $\alpha\le4e-b-2=k$. This is precisely the $(1,k)$ incidence. If evaluation succeeds, the cokernel at $(1,b-1)$ has dimension at most one. A nonzero functional annihilating $(2,b-1)$ would be an eigenvector for multiplication by affine $x$ on the dual of the finite coordinate algebra, since it and its multiple by $x$ annihilate $(1,b-1)$. It would be supported at one mark, impossible since $(1,b-1)$ interpolates any individual double point. Thus both tests succeed together.

## 2. An explicit rational witness

Set $h=e-1=3v+1$ and
$$
R(y)=\frac{h-v+v y^h}{h y^v}.
$$
This has degree $h$. The condition $(R(y),y)\in C$ is, with $t=y^h$,
$$
(h-v+vt)^3-h^3t=0.
$$
It has the root 1 and discriminant $v^3(3v+1)^6(9v+4)\ne0$. All roots are nonzero. Thus the graph meets $C$ transversely at $3h$ distinct finite points. Take the $h$ points over $t=1$ as the first group and any $e+1$ of the remaining points as the second. Their union is $U$. The derivative $R'(y)$ vanishes at every mark of the first group.

## 3. Two terminal pencils

For the first member $A$ take the union of the $h$ lines $x=x_j$ through the first group and a graph $y=f(x)$ of degree $3e$ through the second group. Prescribe the slopes of this graph at the latter marks. For the special example match the tangents of $x=R(y)$, possible because $R'$ is nonzero there. For the other example choose all those tangents different from the graph of $R$ and transverse to $C$. Polynomial Hermite interpolation uses $2(e+1)$ conditions, leaving enough freedom to attain degree $3e$ and avoid the first marks by varying a multiple of the product of squared linear factors. The graph and lines meet in ordinary nodes away from the marks. The divisor $A$ has type $(e,3e)$.

On each line choose a section of $\mathcal O_A(L)$ vanishing to order $3e$ at its mark. On the graph choose one vanishing to order $3e$ at each of its $e+1$ marks. These are the full degrees on the respective rational components. Start on the graph and rescale each line section to agree at its single node, where both values are nonzero. The resulting section lifts to $B$ on $Q$ since $H^1(Q,\mathcal O_Q)=0$. Thus $A\cap B$ has exactly the asserted scheme structure. Even the general pencil member is smooth and integral by Bertini away from the marks, smoothness of $A$ at the marks, and connectedness of ample divisors on $Q$.

In the special example the graph of $R$ contains $Y_2$ and $h\le k$. In the other, a witness of type $(1,k)$ would meet that graph at least twice at the first $h$ marks and once at the remainder. But
$$
2h+(e+1)=3e-1>k+h.
$$
Hence the graph must be a component. The remaining $k-h=v$ ruling fibers cannot supply the different tangents at $e+1$ distinct ruling images. In fact the same proof excludes all degrees below $2e$: for degree $2e-1$ the intersection bound is $3e-2$, and only $e$ vertical fibers remain. Since $\alpha+\beta=4e$, the second example has **exactly balanced** $V=\mathcal O(-2e)^2$. In the first, any witness of degree below $h$ would also have to contain the graph, so $(\alpha,\beta)=(e-1,3e+1)$.

## 4. The same torsion-compatible direction curve

Identify $E$ with $\mathbf P^1_x\times\mathbf P^1_z$ so $S_Q$ is the diagonal. Partition the $2e$ distinct $x$-values into two sets of size $e$ with squarefree binary forms $P,T$ as equations. Take
$$
D:\quad P(x)T(z)-\lambda T(x)P(z)=0
$$
for general $\lambda\ne0,1$. Its restriction to the diagonal cuts $U$. The pencil has only simple base points, at the two grids of matching roots, with independent local linear parts. Bertini and connectedness give smoothness and integrality. The two maps $P/T$ agree up to scaling on $D$, so $\mathcal O_D(e,-e)$ is trivial, stronger than the required $4e$ relation.

## 5. Lifting the controls into the actual blow-up

Use $X=\operatorname{Bl}_C\mathbf P^3$, $Q'=2H-E$, $E|_E=(7,-1)$ and $M=4eH-eE$. On $Q'$ the restrictions of $A,B$ to $C$ have gcd exactly $U$ since the local base schemes are transverse to $C$. Divide by the equation of $U$ to get two coprime multipliers of degree $8e$. Multiply the equation of $D$ by them on $E$. The resulting sections of $(9e,e)$ agree with $A,B$ on $S_Q$, after identifying the frames. They lift simultaneously with the prescribed quadric restrictions via
$$
H^1(X,M-E-Q')=H^1(\mathbf P^3,I_C^e(4e-2))=0
$$
by the quadric flag. There is no common surface component since the residual restrictions have none and neither equation contains the quadric.

Let $J=1+\lfloor e/7\rfloor$. One may prescribe the traces $Y_j$ through $J$. Indeed for the extension from $j$ to $j+1$, $1\le j<J$, the line bundle defining the Cartier divisor extends since $H^2(E,\mathcal O(-7j,j))=0$. A defining section lifts by $H^1(E,\mathcal O(e-7j,e+j))=0$. On $Q'$ the difference from the requested next trace is one scalar at each mark, since the traces are transverse curvilinear jets. To prescribe them one must allow the extending line bundle to vary.

The differences of local equation lifts modulo units form the sheaf $B_j=\mathcal O_D(e-7j,e+j)$, by changing a local equation by $t^j$ times a function modulo its reduction. Global sections act on embedded lifts by these changes, since agreement modulo the reduced equation is precisely agreement up to units at this order. The exact sequence restricting $B_j$ to $U$ is onto on sections since by adjunction
$$
H^1(B_j(-U))^*=H^0(\mathcal O_D(7j-1,-j-1))=0.
$$
For the last equality restrict from $E$. There are no ambient sections and $H^1(E,\mathcal O(7j-1-e,-j-1-e))=0$ since both entries are negative. This supplies the required correction, preserving earlier traces.

Finally correct each global surface at step $j$. Its error on $D_{j+1}$ lies in $\mathcal O_D(9e-7j,e+j)$ and vanishes on $U$ by the prescribed quadric trace. Divide by the quadric direction, leaving $\mathcal O_D(9e-7j-1,e+j-1)$. This lifts to $E$ by $H^1(\mathcal O_E(8e-7j-1,j-1))=0$. Add $Q$ times a form of degree $4e-2$ and order at least $e+j-1$ realizing the required symbol. This is possible since $4e-2\ge3(e+j-1)+2$. It fixes the entire residual on $Q'$ and all previous layers. The two multipliers on $E$ have no common zero, so Nakayama inside $jE$ gives equality of their common scheme with $D_j$ at every achieved level.

## Boundary and references

The controls show that duality, the entire terminal trace on the quadric, ruling torsion, and any fixed finite number of early ambient layers do not force one interpolation outcome uniformly in $e$. The ambient range $J$ falls short of the uniqueness threshold $\lfloor e/3\rfloor+1$ and terminal length $3e$. A decisive test must use additional data, for instance compatibility at growing orders. This does not settle the singleton question.

Inputs: [residues and zero-cycles](https://publications.ias.edu/sites/default/files/residues.pdf), [global equation jets](https://github.com/markluxton1/STCI/blob/main/research/arguments/equations/global_equation_jets.md), [normal symbol theorem](https://github.com/markluxton1/STCI/blob/main/research/arguments/normal-geometry/diagonal_and_transverse_contact.md), and [embedded Cartier tower](https://github.com/markluxton1/STCI/blob/main/research/arguments/spectral/uniform_root_towers_and_inseparable_bridges.md). These deductions are research notes, without a priority claim.
