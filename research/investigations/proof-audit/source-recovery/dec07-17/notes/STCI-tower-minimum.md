# Minimum degree through a prescribed exceptional tower

## Objective and scope

Work in characteristic zero on $X=\operatorname{Bl}_C\mathbf P^3$ for the rational quartic $C=[s^4:s^3t:st^3:t^4]$. Write $H$ for the hyperplane pullback and $E$ for the exceptional divisor. On $E=\mathbf P^1\times\mathbf P^1$ their restrictions are $(4,0)$ and $(7,-1)$.

Assume $D\subset E$ is smooth integral of class $(d,e)$, with $e>0$, $0\le d<7e$, and distinct from the section cut by the strict quadric. Prescribe compatible Cartier divisors $D_i\subset iE$ reducing to $D$ for $1\le i\le n$. A local model is $(h_i,t^i)$ with $t$ defining $E$. All statements about later orders assume those orders exist.

The step from $iE$ to $(i+1)E$ has difference space
$$H^0(D,\mathcal O_D(d-7i,e+i)),$$
of line-bundle degree $2de-i(7e-d)$. Set $j=\lfloor 2de/(7e-d)\rfloor+1$. This suffices for uniqueness of any continuation from $D_j$. It does not imply existence. Assume $j<n$ for the continuation problem.

## Separate the two minima

Exact equality of the cut on $E$ with $D$ forces normal order $e$ and degree $(7e+d)/4$. This is a one-degree existence question. For the flexible problem define $c_i$ as the smallest degree of a form of exact order $e$ whose strict transform contains $D_i$. Additional vertical fibers on $E$ are allowed. Reducible forms are allowed. Higher normal orders require a separate optimization.

Write $I=\mathcal I_C$, $m=e+i$ and $l=4c-7e-d$. The restriction of such a section to $E$ is the equation of $D$ times a nonzero binary form of degree $l$. Compute $c_i$ as the first $c$ for which
$$
\ker[H^0(I^e(c))\longrightarrow H^0(D_i,\mathcal O_X(cH-eE))]
$$
has nonzero image in $H^0(I^e(c))/H^0(I^{e+1}(c))$. This tests the actual tower, including nonlinear ambient transitions.

## Uniform bounds at the uniqueness threshold

For every prescribed tower as above,
$$
\max(3e,\lceil(7e+d)/4\rceil)\le c_j\le 3(e+j)-2.
$$

**Lower bound.** Nonzero leading coefficient requires $l\ge0$. A quadric factor would force its horizontal direction into the symbol, impossible by the hypothesis on $D$. Restriction to the quadric then gives $c\ge3e$.

**Upper bound.** Put $m=e+j$ and $c=3m-2$. On $jE$ take the line bundle $B=\mathcal O_X(cH-eE)|_{jE}(-D_j)$. Its successive layers on $E$ are $\mathcal O_E(l-7k,k)$ for $0\le k<j$. The smallest first coordinate is $5e+5j-d-1\ge-1$, using $j>2d/7$ and $d<7e$. Thus every degree-$l$ multiplier lifts to $B$. Choose a linear splitting, then multiply by the divisor equation to get $l+1$ independent jets with injective reduction to leading symbols.

The obstruction to lifting these jets to $X$ lies in $H^1(I^m(c))$. The quadric flag gives
$$0\to I^{m-1}(c-2)\to I^m(c)\to\mathcal O_Q(2m-2,-2)\to0.$$
Here $c-2=3(m-1)-1$, so the first term has vanishing $H^1$ by the same flag inductively. The last term has $h^1=2m-1$. But $(l+1)-(2m-1)=3e+10j-d-6>0$ by $j\ge1$ and $d<7j/2$. Some nonzero multiplier therefore lifts. This is an existence proof for a form, without an irreducibility assertion.

## The extra cost of following later layers

If the strict transform contains $D_i$, its next restriction on $D_{i+1}$ belongs to
$$
H^0(D,\mathcal O_D(4c-7e-7i,e+i)).
$$
Indeed the kernel of reduction is the $i$th conormal power of $E$ on $D$, twisted by the strict surface class. Its degree is
$$
4ce-(e+i)(7e-d)=2de-i(7e-d)+el.
$$
The last summand is the degree of the multiplier's zero divisor on $D$. It explains why uniqueness of the Cartier lift alone does not propagate containment. If $4ce<(e+i)(7e-d)$, containment propagates through every later available layer by negativity. At degree zero test the actual line bundle. Positive degree is inconclusive.

For a singleton candidate with $r=s=e$, $n=ab/(4e)-e$ and strict intersection $D_n$, containment through $n$ gives transverse contact at least $e^2+ne=ab/4$ with a proper mate. For $a\le b$ and $c<a$, a general degree-$b$ member $G+PF$ with $\deg P=b-a$ avoids every factor of the auxiliary form since the original equations are coprime. It can be chosen of order $e$ and contains $D_n$ after strict transformation. Bézout then contradicts $bc<ab$. This handles reducible auxiliary forms as well.

## Decision and next step

For $a=b=4e$, $d=e$, $n=3e$, one has $j=\lfloor e/3\rfloor+1$. Automatic continuation by negativity would require $c<3(e+j)/2$, impossible since $c\ge3e$ and $j\le e$. Yet for $e\equiv2\bmod3$ the upper bound already gives $c_j\le4e-1$. Thus a low-degree approximation and a forced continuation are genuinely different goals.

Next study the images of the successive restriction maps on the kernel spaces above, modulo sections of higher normal order. Determine whether the first nonzero multiplier can survive to a level $i$ where negativity takes over. On the diagonal family this means crossing $i>2c/3-e$. Stop if only dimensions of target spaces are obtained. Continue if the map ranks or a geometric vanishing theorem control an infinite family. No enumeration of bidegrees is needed.

## Established inputs and status

The [tower comparison](https://github.com/markluxton1/STCI/blob/main/research/arguments/normal-geometry/finite_determinacy_and_root_tower_comparison.md), [root obstruction bundles](https://github.com/markluxton1/STCI/blob/main/research/arguments/spectral/moving_power_and_spectral_roots.md), [quadric flag and global jets](https://github.com/markluxton1/STCI/blob/main/research/arguments/equations/global_equation_jets.md) and [generic contact formula](https://github.com/markluxton1/STCI/blob/main/research/arguments/residuals/generic_contact_depth.md) supply the inputs. The bounds and comparison here are working deductions. The exact flexible minimum for a general tower and a uniform STCI exclusion remain open.
