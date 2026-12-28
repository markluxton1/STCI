# Vertical fibers and the freedom to leave an exceptional tower

**Conclusion.** The points added by the vertical fibers satisfy global linear relations. In a stable degree range these are exactly the relations on the next departure. At lower degrees the actual equations can impose more, but a large explicit subspace survives. The existence of a surface that *continues* is a separate affine membership test.

## 1. What is held fixed

Work in characteristic zero on the blow-up $X$ of the rational quartic. Use $H$ for the hyperplane pullback and $E$ for the exceptional divisor, with $H|_E=(4,0)$ and $E|_E=(7,-1)$. Assume $D\subset E$ is smooth integral of class $(d,e)$ with $e>0$, $d<7e$, distinct from the quadric section $S_Q$ of class $(1,1)$. Suppose a compatible embedded Cartier tower $D_i\subset iE$ is prescribed through at least $i+1$. Put
$$
j=\lfloor 2de/(7e-d)\rfloor+1,\quad i\ge j,\quad m=e+i.
$$

Fix one degree-$c$ surface of exact normal order $e$ containing $D_i$ on the blow-up. Fix its actual leading symbol, an equation of $D$ times a binary form $P$ of degree $\ell=4c-7e-d$. Let $R$ be the vertical divisor of $P$ and $Z=R|_D$. Thus $\deg Z=e\ell$, with multiplicities. All statements concern the linear system of equations, without requiring irreducibility.

## 2. The exact compatibility conditions on D

Set
$$
B_i=\mathcal O_D(d-7i,e+i),\quad L_i=B_i(Z)=\mathcal O_D(4c-7m,m).
$$
Restricting the strict equation to $D_{i+1}$ gives a section of $L_i$ since it is zero on $D_i$ and the kernel is its strict line bundle twisted by $-iE$ on $D$. Locally, write the strict equation as $a h+t^i b$ with $t$ defining $E$ and $h$ defining the chosen continuation inside $(i+1)E$. Its departure is $b|_D$, in local frames. Dividing by $P$ gives a meromorphic section of $B_i$. These principal parts measure the poles introduced by the vertical fibers. They do not assert that the departure is supported just at $Z$.

Since $\deg B_i=2de-i(7e-d)<0$, the exact sequence yields
$$
0\longrightarrow H^0(L_i)\longrightarrow H^0(L_i|_Z)
\xrightarrow{\partial}H^1(B_i)\longrightarrow H^1(L_i)\longrightarrow0.
$$
Thus the full set of compatible principal parts has dimension $e\ell-h^1(B_i)+h^1(L_i)$. Equivalently for every holomorphic section $\eta$ of $K_D\otimes B_i^{-1}$ the sum of residues of its product with the proposed principal parts is zero, by Serre duality. This works for repeated fibers and ramification. When $\deg L_i>2g-2$ the number of independent relations is exactly $g-1+i(7e-d)-2de$, where $g=(d-1)(e-1)$. These are classical curve results applied to the tower.

## 3. Which compatible departures come from actual equations?

Write $M=cH-eE$. Let $V_i$ consist of sections of $M$ vanishing on $D_i$ and on $E$. Differences between surfaces with the same leading symbol are exactly $V_i$. Let $T_i$ be its image under restriction to $D_{i+1}$ in $H^0(L_i)$. For the fixed starting surface let $b_0$ denote its departure. The attainable departures form $b_0+T_i$. Continuation is equivalent to $[b_0]=0$ in $H^0(L_i)/T_i$.

**Uniform lower bound on the actual image.** Put $U=S_Q|_D$ and $k=\max(0,3m+2-c)$. If $m-k\ge1$, $i-k\ge-1$ and $4c-7m-k-d\ge-1$, then
$$
H^0(D,L_i(-kU))\ \subseteq\ T_i\ \subseteq\ H^0(D,L_i).
$$

Indeed, add to the original polynomial $Q^k A$ where $A$ has degree $c-2k$ and order at least $m-k$ along the quartic. The sum retains its leading symbol and every preceding jet through order $m-1$. By the [global symbol theorem](https://github.com/markluxton1/STCI/blob/main/research/arguments/normal-geometry/diagonal_and_transverse_contact.md#which-first-normal-symbols-are-actual-equations) the symbol of $A$ ranges over all sections of $\mathcal O_E(4c-7m-k,m-k)$ because $c-2k\ge3(m-k)+2$. Restriction to $D$ is onto by the exact divisor sequence and Künneth, since the kernel line has bidegree $(4c-7m-k-d,i-k)$ with both entries at least $-1$. Multiplication by the quadric symbol to power $k$ then gives the asserted inclusion.

**Precise scope.** When $i-k<-1$, restriction need not be onto. The image of the indicated ambient system still lies in $T_i$, with dimension
$$
h^0(E,\mathcal O_E(x,y))-h^0(E,\mathcal O_E(x-d,y-e)),\quad
(x,y)=(4c-7m-k,m-k).
$$

For $c\ge3m+2$ and $i\ge j$, $k=0$ and the inequalities hold since $d<7i/2$. Hence all compatible principal parts occur. Any realizable fixed symbol through level $i$ admits continuation by one step in this range. More generally under the full inclusion hypotheses all additional obstructions are detected on $kU$ and have dimension at most $k(d+e)$. Precisely, continuation is equivalent to the restriction of $-b_0$ to $kU$ lying in the restriction of $T_i$ there. This is a test on the quadric direction, regardless of where $R$ lies.

Even without the inclusion hypotheses, if $c\ge2m$ then $Q^m$ times a general form of degree $c-2m$ gives a nonzero departure variation. This uses $D\ne S_Q$. It guarantees that departure is possible, not that continuation is possible.

## 4. Test at the previous sub-carrier bound

Take $d=e=3t+2$, $i=j=t+1$, $m=e+i$, $c=4e-1=3m-2$. Assume the tower exists through $j+1$. The minimum-degree argument gives a starting surface through $j$. For clarity, on $jE$ the multiplier line bundle $\mathcal O_{jE}(cH-eE)(-D_j)$ has successive layers $\mathcal O_E(\ell-7h,h)$ for $0\le h<j$, all with vanishing $H^1$. Thus all $\ell+1$ leading multipliers extend to jets. The obstruction to lifting a chosen linear space of those jets into homogeneous equations has dimension at most $2m-1$ by the quadric flag for $I_C^m(3m-2)$. Since $\ell+1>2m-1$, some nonzero multiplier works. Fix any one that works.

Here $\ell=8e-4$, $\deg B_i=-2e$, $g=(e-1)^2$, and $k=4$. For $t\ge2$ all inclusion hypotheses hold. Riemann–Roch gives the following dimensions.

| Space | Dimension |
|---|---:|
| Local principal parts | $8e^2-4e$ |
| Compatible principal parts | $7e^2-4e$ |
| Actual variation at fixed leading symbol | At least $7e^2-12e$ |
| Remaining possible obstruction to one-step continuation | At most $8e$ |

Indeed both $L_i$ and $L_i(-4U)$ have degree above $2g-2$. Thus exactly $e^2$ independent relations already occur on $D$, while the ambient equations can impose at most $8e$ further relations. This is conditional on the prescribed tower, not a construction of a singleton CI.

## 5. Research decision

Test the image and the affine offset together on $4U$ at $c=3m-2$ in the stated range. The next goal is to decide whether the offset always cancels or instead imposes a geometric condition on the tower. At later steps with $c$ fixed, $k$ grows, so the fourfold cutoff is not uniform over the whole tower. Neither large variation nor one successful continuation proves persistence to the terminal layer.

**Sources.** [Riemann–Roch and duality](https://stacks.math.columbia.edu/tag/0BS6), [root-curve obstruction bundles](https://github.com/markluxton1/STCI/blob/main/research/arguments/spectral/moving_power_and_spectral_roots.md), [global equation jets and quadric flag](https://github.com/markluxton1/STCI/blob/main/research/arguments/equations/global_equation_jets.md). The image bounds are deductions here, with no priority claim.
