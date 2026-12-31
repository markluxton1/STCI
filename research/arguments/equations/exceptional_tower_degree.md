# Minimum degree through a prescribed exceptional tower

## Objective and scope

Work in characteristic zero on \(X=\operatorname{Bl}_C\mathbf P^3\) for the rational quartic \(C=[s^4:s^3t:st^3:t^4]\). Write \(H\) for the hyperplane pullback and \(E\) for the exceptional divisor. On \(E=\mathbf P^1\times\mathbf P^1\) their restrictions are \((4,0)\) and \((7,-1)\).

Assume \(D\subset E\) is smooth integral of class \((d,e)\), with \(e>0\), \(0\le d<7e\), and distinct from the section cut by the strict quadric. Prescribe compatible Cartier divisors \(D_i\subset iE\) reducing to \(D\) for \(1\le i\le n\). A local model is \((h_i,t^i)\) with \(t\) defining \(E\). All statements about later orders assume those orders exist.

The step from \(iE\) to \((i+1)E\) has difference space

\[
H^0(D,\mathcal O_D(d-7i,e+i)),
\]

of line-bundle degree \(2de-i(7e-d)\). Set \(j=\lfloor 2de/(7e-d)\rfloor+1\). This suffices for uniqueness of any continuation from \(D_j\). It does not imply existence. Assume \(j<n\) for the continuation problem.

## Separate the two minima

Exact equality of the cut on \(E\) with \(D\) forces normal order \(e\) and degree \((7e+d)/4\). This is a one-degree existence question. For the flexible problem define \(c_i\) as the smallest degree of a form of exact order \(e\) whose strict transform contains \(D_i\). Additional vertical fibers on \(E\) are allowed. Reducible forms are allowed. Higher normal orders require a separate optimization.

Write \(I=\mathcal I_C\), \(m=e+i\) and \(l=4c-7e-d\). The restriction of such a section to \(E\) is the equation of \(D\) times a nonzero binary form of degree \(l\). Compute \(c_i\) as the first \(c\) for which

\[
\ker[H^0(I^e(c))\longrightarrow H^0(D_i,\mathcal O_X(cH-eE))]
\]

has nonzero image in \(H^0(I^e(c))/H^0(I^{e+1}(c))\). This tests the actual tower, including nonlinear ambient transitions.

## Uniform bounds at the uniqueness threshold

For every prescribed tower as above,

\[
\max(3e,\lceil(7e+d)/4\rceil)\le c_j\le 3(e+j)-2.
\]

**Lower bound.** Nonzero leading coefficient requires \(l\ge0\). A quadric factor would force its horizontal direction into the symbol, impossible by the hypothesis on \(D\). Restriction to the quadric then gives \(c\ge3e\).

**Upper bound.** Put \(m=e+j\) and \(c=3m-2\). On \(jE\) take the line bundle \(B=\mathcal O_X(cH-eE)|_{jE}(-D_j)\). Its successive layers on \(E\) are \(\mathcal O_E(l-7k,k)\) for \(0\le k<j\). The smallest first coordinate is \(5e+5j-d-1\ge-1\), using \(j>2d/7\) and \(d<7e\). Thus every degree-\(l\) multiplier lifts to \(B\). Choose a linear splitting, then multiply by the divisor equation to get \(l+1\) independent jets with injective reduction to leading symbols.

The obstruction to lifting these jets to \(X\) lies in \(H^1(I^m(c))\). The quadric flag gives

\[
0\to I^{m-1}(c-2)\to I^m(c)\to\mathcal O_Q(-2,2m-2)\to0.
\]

Here \(c-2=3(m-1)-1\), so the first term has vanishing \(H^1\) by the [quadric flag](global_equation_jets.md#exact-global-freedom) inductively. The last term has \(h^1=2m-1\). But \((l+1)-(2m-1)=3e+10j-d-6>0\) by \(j\ge1\) and \(d<7j/2\). Some nonzero multiplier therefore lifts. This is an existence proof for a form, without an irreducibility assertion.

## The extra cost of following later layers

If the strict transform contains \(D_i\), its next restriction on \(D_{i+1}\) belongs to

\[
H^0(D,\mathcal O_D(4c-7e-7i,e+i)).
\]

Indeed the kernel of reduction is the \(i\)th conormal power of \(E\) on \(D\), twisted by the strict surface class. Its degree is

\[
4ce-(e+i)(7e-d)=2de-i(7e-d)+el.
\]

The last summand is the degree of the multiplier's zero divisor on \(D\). It explains why uniqueness of the Cartier lift alone does not propagate containment. If \(4ce<(e+i)(7e-d)\), containment propagates through every later available layer by negativity. At degree zero test the actual line bundle. Positive degree is inconclusive.

For a singleton candidate with \(r=s=e\), \(n=ab/(4e)-e\) and strict intersection \(D_n\), containment through \(n\) gives transverse contact at least \(e^2+ne=ab/4\) with a proper mate. For \(a\le b\) and \(c<a\), a general degree-\(b\) member \(G+PF\) with \(\deg P=b-a\) avoids every factor of the auxiliary form since the original equations are coprime. It can be chosen of order \(e\) and contains \(D_n\) after strict transformation. Bézout then contradicts \(bc<ab\). This handles reducible auxiliary forms as well.

## Correcting the next coefficient

For \(j\le i<n\) start with a surface through \(D_i\). Write \(S_Q\) for the strict quadric section of \(E\). Fix the leading symbol, with vertical multiplier \(P\) of degree \(\ell=l\).
Write \(Z\) for its cut on \(D\), of length \(e\ell\). Take \(i\ge j\) and put \(m=e+i\) again.

### The exact compatibility conditions on D

Set

\[
B_i=\mathcal O_D(d-7i,e+i),\quad L_i=B_i(Z)=\mathcal O_D(4c-7m,m).
\]

Restricting the strict equation to \(D_{i+1}\) gives a section of \(L_i\) since it is zero on \(D_i\) and the kernel is its strict line bundle twisted by \(-iE\) on \(D\). Locally, write the strict equation as \(a h+t^i b\) with \(t\) defining \(E\) and \(h\) defining the chosen continuation inside \((i+1)E\). Its departure is \(b|_D\), in local frames. Dividing by \(P\) gives a meromorphic section of \(B_i\). These principal parts measure the poles introduced by the vertical fibers. They do not assert that the departure is supported just at \(Z\).

Since \(\deg B_i=2de-i(7e-d)<0\), the exact sequence yields

\[
0\longrightarrow H^0(L_i)\longrightarrow H^0(L_i|_Z)
\xrightarrow{\partial}H^1(B_i)\longrightarrow H^1(L_i)\longrightarrow0.
\]

Thus the full set of compatible principal parts has dimension \(e\ell-h^1(B_i)+h^1(L_i)\). Equivalently for every holomorphic section \(\eta\) of \(K_D\otimes B_i^{-1}\) the sum of residues of its product with the proposed principal parts is zero, by Serre duality. This works for repeated fibers and ramification. When \(\deg L_i>2g-2\) the number of independent relations is exactly \(g-1+i(7e-d)-2de\), where \(g=(d-1)(e-1)\). These are classical curve results applied to the tower.

### Which compatible departures come from actual equations?

Write \(M=cH-eE\). Let \(V_i\) consist of sections of \(M\) vanishing on \(D_i\) and on \(E\). Differences between surfaces with the same leading symbol are exactly \(V_i\). Let \(T_i\) be its image under restriction to \(D_{i+1}\) in \(H^0(L_i)\). For the fixed starting surface let \(b_0\) denote its departure. The attainable departures form \(b_0+T_i\). Continuation is equivalent to \([b_0]=0\) in \(H^0(L_i)/T_i\).

**Uniform lower bound on the actual image.** Put \(U=S_Q|_D\) and \(k=\max(0,3m+2-c)\). If \(m-k\ge1\), \(i-k\ge-1\) and \(4c-7m-k-d\ge-1\), then

\[
H^0(D,L_i(-kU))\ \subseteq\ T_i\ \subseteq\ H^0(D,L_i).
\]

Indeed, add to the original polynomial \(Q^k A\) where \(A\) has degree \(c-2k\) and order at least \(m-k\) along the quartic. The sum retains its leading symbol and every preceding jet through order \(m-1\). By the [global symbol theorem](../normal-geometry/diagonal_and_transverse_contact.md#which-first-normal-symbols-are-actual-equations) the symbol of \(A\) ranges over all sections of \(\mathcal O_E(4c-7m-k,m-k)\) because \(c-2k\ge3(m-k)+2\). Restriction to \(D\) is onto by the exact divisor sequence and Künneth, since the kernel line has bidegree \((4c-7m-k-d,i-k)\) with both entries at least \(-1\). Multiplication by the quadric symbol to power \(k\) then gives the asserted inclusion.

**Precise scope.** When \(m-k\ge1\) and \(i-k<-1\), restriction need not be onto. The image of the indicated ambient system still lies in \(T_i\), with dimension

\[
h^0(E,\mathcal O_E(x,y))-h^0(E,\mathcal O_E(x-d,y-e)),\quad
(x,y)=(4c-7m-k,m-k).
\]

For \(c\ge3m+2\) and \(i\ge j\), \(k=0\) and the inequalities hold since \(d<7i/2\). Hence all compatible principal parts occur. Any realizable fixed symbol through level \(i\) admits continuation by one step in this range. More generally under the full inclusion hypotheses all additional obstructions are detected on \(kU\) and have dimension at most \(k(d+e)\). Precisely, continuation is equivalent to the restriction of \(-b_0\) to \(kU\) lying in the restriction of \(T_i\) there. This is a test on the quadric direction, regardless of where \(Z\) lies.

Even without the inclusion hypotheses, if \(c\ge2m\) then \(Q^m\) times a general form of degree \(c-2m\) gives a nonzero departure variation. This uses \(D\ne S_Q\). It guarantees that departure is possible, not that continuation is possible.

### Test at the degree just below the carrier

Take \(d=e=3t+2\), \(i=j=t+1\), \(m=e+i\), \(c=4e-1=3m-2\). Assume the tower exists through \(j+1\). The minimum-degree argument gives a starting surface through \(j\). For clarity, on \(jE\) the multiplier line bundle \(\mathcal O_{jE}(cH-eE)(-D_j)\) has successive layers \(\mathcal O_E(\ell-7h,h)\) for \(0\le h<j\), all with vanishing \(H^1\). Thus all \(\ell+1\) leading multipliers extend to jets. The obstruction to lifting a chosen linear space of those jets into homogeneous equations has dimension at most \(2m-1\) by the quadric flag for \(I_C^m(3m-2)\). Since \(\ell+1>2m-1\), some nonzero multiplier works. Fix any one that works.

Here \(\ell=8e-4\), \(\deg B_i=-2e\), \(g=(e-1)^2\), and \(k=4\). For \(t\ge2\) all inclusion hypotheses hold. Riemann–Roch gives the following dimensions.

| Space | Dimension |
|---|---:|
| Local principal parts | \(8e^2-4e\) |
| Compatible principal parts | \(7e^2-4e\) |
| Actual variation at fixed leading symbol | At least \(7e^2-12e\) |
| Remaining possible obstruction to one-step continuation | At most \(8e\) |

Indeed both \(L_i\) and \(L_i(-4U)\) have degree above \(2g-2\). Thus exactly \(e^2\) independent relations already occur on \(D\), while the ambient equations can impose at most \(8e\) further relations. This is conditional on the prescribed tower, not a construction of a singleton CI.

On the [separated ruling locus](quadric_continuation.md#two-layers-suffice-for-separated-marks)
the possible obstruction dimension drops to at most \(4e\). Even there
large variation need not put zero in the attainable affine space.

## Realizing a given finite tower

There is a range in which **choosing two new equations** costs no
further conditions on a supplied tower. The following is an independently
reconstructed working deduction, outside the Results catalog. Its
[original argument](https://github.com/markluxton1/STCI/blob/646f41ff9af9ca408aa710eaff3a64c74e193280/research/investigations/proof-audit/dec31-source-reconciliation/reviews/STCI-priority-reassessment.md#a-useful-consequence-of-the-existing-lifting-proof)
uses the layers above and the quadric flag.

Work over an algebraically closed field of characteristic zero. Set
\(d=e=3v+2,\ v\ge2\), and take \(D\) smooth integral and transverse
to the strict quadric diagonal at \(2e\) marks. For **any existing**
compatible effective Cartier tower \(D_i\subset iE\) through
\(1\le n\le v+1\), a proper pair of forms of degree \(4e\), each of
normal order exactly \(e\), has strict transforms whose common scheme
**inside \(nE\)** is \(D_n\). No ruling line bundle trivialization is
required for this assertion.

**Proof.** Write \(M=4eH-eE\). Since \(M|_E=(9e,e)\), the line
bundle \(\mathcal O_{nE}(M)(-D_n)\) has layers
\(\mathcal O_E(8e-7h,h)\), \(0\le h<n\). Their first cohomology
vanishes by [Künneth](https://stacks.math.columbia.edu/tag/0BEC)
and [line bundle cohomology](https://stacks.math.columbia.edu/tag/01XS).
Two degree-\(8e\) base forms with no common zero thus lift to sections
on \(nE\) and still generate by Nakayama. Multiplying by the Cartier
equation gives two sections of \(\mathcal O_{nE}(M)\) generating the
twisted ideal of \(D_n\).

Lift each section to a form by successive correction at orders
\(e\le r\le e+n-1\). Each discrepancy belongs to
\(H^0(E,\mathcal O_E(16e-7r,r))\). The [quadric flag](global_equation_jets.md#exact-global-freedom)
gives \(H^1(\mathcal I_C^{r+1}(4e))=0\) since
\(4e\ge3(e+n)-1\ge3r+2\). Hence every discrepancy is an
[actual symbol](../normal-geometry/diagonal_and_transverse_contact.md#which-first-normal-symbols-are-actual-equations)
of a correction vanishing at all preceding orders. Both initial
symbols are nonzero.

The first form \(F\) has no quadric factor \(q\), since its initial
divisor contains no diagonal component. Choose a linear form \(L\)
not dividing \(F\). The change
\[
 G\longmapsto G+\lambda q^{e+n}L^{4e-2(e+n)}
\]
preserves the prescribed sections on \(nE\). The exponent is nonnegative
and each irreducible factor of \(F\) rules out at most one scalar.
Thus the pair can be made proper.

### Trace constraints and terminal depth

[Marked interpolation](../../results/marked_tower_interpolation.md)
supplies arbitrary compatible traces through \(1+\lfloor e/7\rfloor\).
For \(e<7i\le2e\) assume \(\mathcal O_D(e,-e)\simeq\mathcal O_D\)
and fix the **whole \(D_i\)** with at least one unmarked extension.
The next trace varies in an affine translate of the rescaled evaluations
of binary forms of degree \(2e-6i\), of codimension \(6i-1\).
Since \(i+1\le v+1\), the proof realizes every existing extension
when both forms are free to change. It gives neither the domain of
extendible \(D_i\) with specified earlier traces nor the image of their
offsets modulo that difference space in common frames. The fixed-lift
codimension need not describe their union. There is no prescribed
residual, continuation of previously chosen equations or choice of
pairs in families here.

For a sole-support pair of these degrees and orders with integral **whole
scheme cut**, [R-0153](../../results/integral_exceptional_cut.md)
requires depth \(3e\) and gives only
\(\mathcal O_D(-4e,4e)\simeq\mathcal O_D\), weaker than the trace
hypothesis. A proper pair realizing that depth would exhaust the generic
length \(e^2+3e\cdot e=4e^2\). In this setting the separate
[provisional strict-carrier argument](../../investigations/contact-and-singular-carriers/exceptional/strict_rank.md#the-strict-numerical-contradiction)
counts \(8e^2\) disjoint \(A_{3e-1}\) points on a moving member.
It requires \(8e^2(3e-1)>20e^3-15e^2+15e=h^{1,1}\) negative
directions in a smoothing for \(e\ge2\). This targets a terminal
**pair**, leaving abstract continuation, partial realizations and
general nonintegral cuts separate. See the
[other first-relation hypotheses](../normal-geometry/finite_determinacy_and_root_tower_comparison.md#which-roots-come-from-actual-pairs) and [two strict-rank carrier setups](../carriers/singularities_and_exceptional_cuts.md#two-hypotheses-for-the-strict-rank-argument).
