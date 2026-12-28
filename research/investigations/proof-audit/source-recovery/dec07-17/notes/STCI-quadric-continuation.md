# A one-step continuation test on the cubic ruling

## Result and scope

Work in characteristic zero on $X=\operatorname{Bl}_C\mathbf P^3$ with $C=[s^4:s^3t:st^3:t^4]$. Write $H$ for the hyperplane pullback, $E$ for the exceptional divisor, and $Q'=2H-E$ for the strict quadric. Use $E|_E=(7,-1)$ and $H|_E=(4,0)$. On $Q'\simeq\mathbf P^1_x\times\mathbf P^1_y$ the curve $C=E\cap Q'$ has class $(3,1)$ and is the graph of $\pi:x\mapsto x^3$. Thus $H|_{Q'}=(1,1)$. The same section $S_Q$ in $E$ has class $(1,1)$.

Let $D\subset E$ be smooth integral of class $(d,e)$, $0\le d<7e$, distinct from $S_Q$. Assume compatible effective Cartier divisors $D_h\subset hE$ are given through $h=i+1$, locally $(f,t^h)$ for an equation $t$ of $E$. Set
$$
U=D\cap Q',\quad N=d+e,\quad Y_h=D_h\cap Q',\quad m=e+i.
$$
Here $Y_1=U$, $Y_h$ has length $hN$, and its residual with respect to $C$ on $Q'$ is $Y_{h-1}$. This follows from the local equations, since $f|_{Q'}$ has no component $C$. The quadric equation is regular on each $D_h$ by its filtration with line layers on $D$.

Take $d=e=3v+2$, $v\ge2$, $i=v+1$, $c=4e-1=3m-2$. Suppose $U$ is reduced and its points have distinct $y$-coordinates. **Every fixed leading symbol can be continued through $D_{i+1}$ if the following two evaluation maps are onto:**
$$
H^0(Q',\mathcal O(1,2m-1))\to H^0(Y_2,\mathcal O(1,2m-1)),\qquad
H^0(Q',\mathcal O(2,2m-2))\to H^0(Y_2,\mathcal O(2,2m-2)).
$$
Here a leading symbol means the equation of $D$ times any nonzero vertical multiplier of degree $4c-7e-d$. All compatible departures are realizable as well. These are sufficient tests. They hold on a nonempty open of first lifts for each such $D$. It is **not** proved that a particular locus of first lifts admitting the full tower meets that open.

## 1. Test the affine offset directly

Put $M=cH-eE$ and $L=M-E$. A fixed leading symbol vanishing on $D$ has an ambient lift $s$ by the [symbol theorem](https://github.com/markluxton1/STCI/blob/main/research/arguments/normal-geometry/diagonal_and_transverse_contact.md#which-first-normal-symbols-are-actual-equations), since $c\ge3e+2$. On $D_{i+1}$ the section $s$ reduces to zero on $D$, so division by $t$ gives a unique $b\in H^0(D_i,L)$ in local frames. Preserving the leading symbol and achieving containment through $D_{i+1}$ is equivalent to lifting $-b$ to $H^0(X,L)$. Indeed the allowed changes are exactly $tA$ for $A\in H^0(X,L)$. If $s$ already contains $D_i$, the target is supported in the last layer. Changes need only preserve containment of the earlier tower and the leading symbol, not every earlier ambient coefficient.

Write $\mathcal J=\mathcal I_{D_i/X}$. If $H^1(X,\mathcal J(L))=0$, every target lifts. We first prove
$$H^1(X,\mathcal J(L-4Q'))=0.$$
In fact $L-4Q'=(3m-10)H-(e-3)E$. Restriction to $iE$ gives kernel $\mathcal O_X((3m-10)H-(m-3)E)$, whose first cohomology vanishes by the [quadric flag](https://github.com/markluxton1/STCI/blob/main/research/arguments/equations/global_equation_jets.md), since $3m-10=3(m-3)-1$. The quotient is the bundle on $iE$ twisted by $-D_i$. Its layers have classes
$$
(4(3m-10)-7(e-3)-d-7h,h),\qquad 0\le h<i.
$$
The smallest first entry is $5m-12-d\ge-1$, so every layer has zero first cohomology.

**Exact fallback.** It suffices and is necessary to lift $-b$ on $D_i\cap4Q'$ to a section of $L$ on $4Q'$. A compatible section on that union with $D_i$ lifts to $X$ by the vanishing just proved, since the ideal of the union is $\mathcal J(-4Q')$. This trace involves the full $D_i$, not merely the reduced points of $U$.

## 2. Remove the four quadric layers

Use the residual sequence for $k=3,2,1,0$:
$$
0\to\mathcal J(L-(k+1)Q')\to\mathcal J(L-kQ')
\to\mathcal I_{Y_i/Q'}(3i-5+k,2m+i-3-k)\to0.
$$
Thus first-cohomology vanishing for the four right-hand terms suffices. On $Q'$ remove the graph $C$ repeatedly using
$$
0\to\mathcal I_{Y_{h-1}}(a-3,b-1)\to\mathcal I_{Y_h}(a,b)
\to\mathcal O_C(a,b)(-U)\to0.
$$
Here $\mathcal O_C(a,b)$ has degree $a+3b$ on the parameter line. At remaining length $h$ the bidegree is $(3h-5+k,2m+h-3-k)$. All graph terms removed below have degree at least $-1$ after subtracting $U$, by substitution. Stop at these four rows.

| $k$ | Scheme left | Bidegree left |
|---|---|---|
| 0 | $Y_2$ | $(1,2m-1)$ |
| 1 | $Y_2$ | $(2,2m-2)$ |
| 2 | $U$ | $(0,2m-4)$ |
| 3 | $U$ | $(1,2m-5)$ |

The bottom rows interpolate by polynomials in $y$ because both second degrees are at least $N-1$. The top rows give the stated tests. No assumption on higher trace coefficients is needed.

## 3. Why the open of first lifts is nonempty

For $e\ge8$, the bundle $\mathcal O_E(e,e)$ extends to $2E$ since $H^2(E,\mathcal O_E(-7,1))=0$. Its defining section lifts since $H^1(E,\mathcal O_E(e-7,e+1))=0$. Changing a lift by a section of that latter bundle changes the trace jets by its restriction to $S_Q$. That restriction is onto $H^0(\mathbf P^1,\mathcal O(2e-6))$ by the divisor sequence for $(1,1)$. Therefore we can prescribe the tangent of $Y_2$ at $2e-5=N-5$ points of $U$ independently, among directions transverse to $C$. In local coordinates the trace equation is $f_0(x)+t f_1(x)$ modulo $t^2$ with simple zeros of $f_0$, so this changes the free slope arbitrarily.

Choose those tangents along the fibers $y=\mathrm{constant}$, leaving the five exceptional points free. Include the at most two ramification points among the five exceptions, so that every chosen tangent is transverse to $C$.

In either top row, first interpolate arbitrary length-two data at the five exceptional points with polynomials linear in $x$ of $y$-degree at most nine. Use Hermite interpolation of the two coefficient functions in $y$ to prescribe their values and derivatives. Then multiply the remaining corrections by a degree-ten binary form vanishing twice at each exceptional $y$. This leaves at least $N-1$ degrees in $y$ since $2m-2\ge N+4$. Interpolate two coefficient values separately at each remaining $y$ to realize the value and fiber derivative. This proves both surjections. They persist on an open set by rank semicontinuity.

## 4. The cubic ruling can genuinely constrain departures

For an independent control, take $e\ge7$ and a general degree $c_0=3e+3$ surface of order $e$ containing a fixed unramified trisecant ruling $B\subset Q$. On $E$ its symbol can be any form of bidegree $(5e+12,e)$ vanishing at the three marked points of $B\cap C$ viewed on $S_Q$. Indeed all symbols lift, and the residual restriction on $B$ has degree three after removing $eC$. Its values at the three points are zero, so the remaining multiple of the cubic cutting $C$ on $B$ can be canceled by a form of order $e+1$. The quadric flag at degree $3(e+1)$ supplies such a form with nonzero residual constant on $B$. A general symbol in this system is smooth by Bertini and first-jet separation at the three points, and connected by ampleness. Its divisor $D$ is integral with $d=5e+12<7e$. The strict surface supplies all tower levels.

Take $i$ at or beyond uniqueness, $m=e+i$, $c=3m-2$. The trace $Y_h$ contains the length-$h$ piece of $B$ at each marked point. A change preserving the symbol and containment through $D_i$ is $tA$ with $A$ zero on $D_{i-1}$. On $B$, $A$ has degree $3i-5$ and vanishes to total order at least $3(i-1)$. Thus $A|_B=0$. The departure variation vanishes at all three marked points, whereas the full departure line on $D$ is generated there by ambient sections. This proves actual loss of freedom. It does not prove a nonzero affine obstruction. Multiplying the original carrier by an auxiliary form supplies a continuing surface, even with any given vertical multiplier since $c-c_0\ge2$ and restriction from projective space to the quartic is surjective in those degrees by the quadric flag.

## 5. Later steps at fixed degree

For a later step replace $i,m$ by the new values and put $q=3m+2-c\ge0$. If $q\le e+1$ and $4(c-2q)-7(e+1-q)-d-7(i-1)\ge-1$, the same terminal vanishing works at $qQ'$ since $c-2q=3(m+1-q)-1$. At $q=e+1$ the coefficient of $E$ is zero and the same proof applies. The row after removing $i-h$ copies of $C$ has bidegree
$$
(2-q+k+3(h-1),\ 2m+2-q-k+h-1),\quad 0\le k<q.
$$
Use it only when the removed graph terms have degree at least $-1$ after subtracting $U$. Increasing $i$ by one increases $q$ by three. Thus the two first-jet tests do not automatically iterate. The outstanding question is whether extendable towers force special trace positions or satisfy the open tests.

**Status.** These are deductions using the linked repository results and the standard [residual exact sequence](https://arxiv.org/abs/1802.06697). They neither construct a singleton CI nor exclude all towers of any degree.
