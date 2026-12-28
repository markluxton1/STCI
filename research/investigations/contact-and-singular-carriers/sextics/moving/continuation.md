# The degree-one direction that remains in type (6,6)

**Unfinished work.** The linear reduction below is reproducible over \(\mathbf Q\). The examples of ranks and boundary tests are calculations in characteristic 65521. This paper does not exclude another characteristic-zero case. Its point is to locate the remaining simultaneous equations and the specializations which require care.

## First direction and the top coefficient

Start with an actual proper sextic pair with sole reduced support the fixed quartic in characteristic zero. Use the [saturated profile](../../../../arguments/carriers/sextic_pair_reduction.md), with first quotient \(\mathcal O(-6)\). Let \(D_i\) measure multiplication of the \(i\)-th power of that quotient into the saturated \(i\)-th layer. Here \(D_8=2T,\ T=D_4,\ \deg T=7,\ 2D_2\le T\). The [fifth-row calculation](../sextic-principal-parts.md) deals with \(D_2=0\), so write \(d_2=\deg D_2\in\{1,2,3\}\).

In the frame of the [mixed endpoint note](../weights/mixed-endpoint.md), the two linear forms \(f,g\) defining the kernel line have no common root. By that note and [the axis test](../weights/axis-endpoint.md) we have \(f(0)g(\infty)\ne0\). Normalize by a common scalar and the ambient torus to
\[
 A=f=1+ct,\qquad B=-g=b+t,\qquad cb\ne1.
\]
Here \(b\) is a coefficient. The programs call it `f`. Indeed substitution \(t\mapsto\mu t\) in the plane field changes the pair, up to a common factor, to \(f(\mu t),\mu g(\mu t)\). The linear coefficient of the second changes by \(\mu^2\), which suffices over the algebraically closed field.

Use \(U=i+3j,\ V=3i+j\) for the two linear functions on the exponent lattice. If \(P_t=\sum_{\rho=5}^{35}t^{-\rho}P_\rho\) is the [two-triangle functional](../../../../arguments/torus/singleton_weight_availability.md), set
\[
 Q=t^{35}P_t(U,V/t),\qquad L=AU+BV .
\]
Write \(Q_d\) for the part of ordinary degree \(d\) in \(U,V\). The first-direction operator is now proportional to \(-B\partial_U+A\partial_V\). The weight bound in the mixed note implies, for \(5\le d\le8\),
\[
     Q_d=L^{2d-8}R_{8-d},\qquad
     \deg_{U,V}R_j=j,\quad \deg_t R_j\le14+3j.                 \tag{1}
\]
Indeed the complementary-variable exponent is at most \(8-d\). The lattice calculation below puts the coefficients of \(Q_d\) between powers 0 and \(30-d\) of \(t\). Primitivity of the polynomial \(L\) over \(k[t]\) makes the quotient polynomial, and the degree of \(L\) in \(t\) is one. This explains both bounds in (1).

On the finite chart put \(a_0=y-x^3,\ b_0=w-x^4\). The first normal classes \(a_0,2b_0-3ta_0\) act on \(P_t\) by \(-8t^3\partial_V,-8t^4\partial_U\), respectively. Since \(A,B\) generate the unit ideal on that chart, combine these classes with polynomial coefficients \(v,u\) satisfying \(vB+uA=1\). The result generates the first quotient on the chart. Its eighth power paired with the top functional has differential proportional to
\[
 t^{32-35}R_0\,dw=4R_0\,dt,
\]
using \(w=t^4\) and the marked adjunction conversion in [the constant-direction calculation](../weights/fixed-direction.md). This identifies the finite zeros with \(2T\), and homogenization to degree 14 accounts for infinity. In particular
\[
 R_0=q^4\tau^2,\qquad \deg q\le d_2,\quad
 \deg \tau\le7-2d_2,\qquad q\tau\ne0,                         \tag{2}
\]
where \(q\) cuts the actual \(D_2\) after homogenization. The scalar is absorbed in \(\tau\).

There is a second necessary identity
\[
 15R_1(-B,A)^2=56R_0R_2(-B,A).                               \tag{3}
\]
Choose a complementary coordinate \(M\) whose derivative along \((-B,A)\) is one. The coefficients of \(L^8,L^6M,L^4M^2\) are respectively \(R_0,R_1(-B,A),R_2(-B,A)\). In the apolar algebra the derivative in \(M\) begins with \(\gamma\partial_L^2\), and \(\partial_L\) has order one. Acting to order eight gives \(6!R_1=8!\gamma R_0\) and \(2\cdot4!R_2=8!\gamma^2R_0\) in this evaluation. Elimination gives (3), even when \(\gamma=0\).

## Calculating with fifty unknowns

[Equations](equations.py) evaluates the 45 monomials of degree at most eight on each forbidden lattice set. The cutoff at 40 in each original coordinate suffices since either \(i+3j<\rho\) or \(3i+j<40-\rho\), with both coordinates nonnegative. [Weights](weights.py) takes nullspaces over the rationals and row reduces in descending ordinary degree. For a monomial \(U^j V^{d-j}\) the power of \(t\) in \(Q\) is \(h=35-\rho-d+j\). The program checks the range on every basis element of degree at least five. There are 207, 128 and 25 independent leading slots of degrees 8, 7 and 6. Together these account for all 360 unknowns. Every nonpivot coordinate is prescribed by the pivots, including coefficients forced to zero. The program outputs 475 rules through degree five.

[Compression](compress.py) substitutes (1) starting at degree eight. For \(j=8-d\) the first and last \(4j\) powers of \(t\) have prescribed edge coefficients. Recover the coefficients of \(R_j\) there by triangular substitution. At zero the leading \(U\) coefficient is one and at infinity the leading \(V\) coefficient is one. In each step all previously prescribed edge data come from higher ordinary degrees, as checked in the code. No division by \(c\), \(b\) or a parameter polynomial occurs. The number of free coefficients of \(R_j\) is \((j+1)(15+3j-8j)\).

| Degree \(d\) | New free coefficients | New interior rows | Additional boundary rows |
| --- | ---: | ---: | ---: |
| 8 | 15 | 0 | 0 |
| 7 | 20 | 0 | 0 |
| 6 | 15 | 38 | 0 |
| 5 | 0 | 12 | 16 |

This gives 66 necessary homogeneous linear equations on 50 unknowns, with entries in \(\mathbf Q[c,b]\). The first 15 components specify \(R_0\). A kernel contained in the subspace where these components vanish is insufficient. The first 50 rows form a convenient square matrix. Its determinant alone discards the last 16 equations and both (2) and (3).

## What the computations say

Use Python with SymPy 1.14 in a scratch copy of this folder. Keep assertions enabled.

```sh
python3 -B weights.py
python3 -B compress.py
python3 -B quick.py
```

The first two programs create `rules.json`, `form.dat` and `extra.dat`. The last uses exact modular elimination. Columns 15 through 49 in zero-based numbering correspond to setting \(R_0=0\). Here are the replayed ranks over \(\mathbf F_{65521}\).

| \((c,b)\) | First 50 rows | All 66 rows | Last 35 columns of all rows |
| --- | ---: | ---: | ---: |
| \((1,1)\), a boundary control | 50 | 50 | 35 |
| \((1/2,1/2)\) | 22 | 22 | 19 |
| \((1/2,-1/2)\) | 50 | 50 | 35 |
| \((-1/2,-1/2)\) | 22 | 22 | 19 |
| \((1/2,3/2)\) | 50 | 50 | 35 |
| \((0,0)\) | 50 | 50 | 35 |

Full rank at \((0,0)\) proves generic injectivity in characteristic zero by a nonzero integer minor, after the row clearings in the program. A small rank modulo one prime does not certify a characteristic-zero kernel. The exceptional geometry at \((1/2,1/2)\) has an independent explanation. The tangent planes of the direction field all contain the point of parameter 1, as substitution in the plane equation of the mixed note shows. This is the direction of a cone, but a surface with that first direction need not itself be the cone. In particular one cannot invoke the line-scroll exclusion on that basis.

[Determinant slices](det.cpp) and [slices through the cone parameter](cones.cpp) are optional diagnostics. Compile each with `clang++ -std=c++17 -O2` and run without arguments in the directory containing `form.dat`. They interpolate only the square determinant. The default 520 evaluations exceed the total-degree bound \(38\cdot8+12\cdot16=496\) from the individual rows. The four slices through \((1/2,1/2)\) each gave degree 300 in this finite field. No assertion about the entire locus of simultaneous rank loss follows.

## Boundary work and the other chart

Three further calculations, all provisional, are preserved in [the weights folder](../weights/). Run `python3 -B infinity_lift.py`, `python3 -B hull_boundary.py` and `python3 -B boundary_square.py` there with Macaulay2 available.

* [Infinity lift](../weights/infinity_lift.py) tests a mixed limiting direction by iterating the 16 unknown coefficients at each next order of one weighted chart. For the weight 27 test and each of the degree-two and degree-six factors the augmented ranks are \(16,16,16,17\). This is a failed fourth step for that prescribed chart.
* [Boundary jets](../weights/hull_boundary.py) use a 40-dimensional weighted space in a constant limiting direction. They impose zeros of orders \(2d-8\) on the individual coefficients of degrees 5 through 8 at a variable parameter. The interpolation reports endpoint orders 240 and 240 at the chosen bound 780, leaving degree 300 and gcd degree zero with the derivative.
* [The square test](../weights/boundary_square.py) forms an adjugate column and divides out its nonvanishing constant top entry modulo that degree-300 polynomial. The recursive square-root coefficient of order twelve has gcd of degree zero with the polynomial. These computations are evidence on the chosen chart. There is no proof here that a parameter escaping to infinity has that chart, normalization or first nonzero coefficient.

For a separate graph approach the [Laurent arithmetic](charts/ring.hpp), [moving direction](charts/moving.cpp), [special directions](charts/cone.cpp) and [chart tests](charts/cone.py) preserve the attempted calculations through order five. To replay the small charts compile `cone.cpp` with C++17 and FLINT, run the executable once for each of `cone1 cone3 cone3ex vzero endpoint` as a single argument, then run `python3 -B cone.py`. The file `moving.cpp` contains the separate parameterized specialization with a prescribed auxiliary polynomial. It was compiled. Its general parameter elimination is unfinished. The programs use some of the same output names, so run them in separate working directories.

## Where to resume

An actual pair must yield a vector with \(R_0\ne0\) in the common kernel and obey (2) and (3) with the same direction and pole divisor. The unresolved step is to control this incidence over the rank-drop locus, including directions whose reduction or limit has a base point. One can instead try to derive the quadratic coefficient of the graph in terms of \(q\) and those same 50 entries. A vector satisfying all the displayed screens would still require the full apolar algebra and coprime sextic equations. No degeneration was required to keep a two-generator presentation.
