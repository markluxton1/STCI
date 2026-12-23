# The clean common-quadric boundary in every degree

Let \(C\) be any smooth curve of class \((1,3)\) on a smooth quadric
\(Q\subset\mathbf P^3\), over an algebraically closed field of any
characteristic. For degrees \(a,b\ge3\), a deformation through \(C\)
away from the common factor \(Q\) has an explicit **full special
scheme** whenever its cofactors are coprime and the first cancellation
is nonzero on \(Q\), including some restriction rank drops. On the
regular-restriction stratum, and also across common trisecant ruling
factors of the restrictions, its residual linear system identifies the
[local resultant graph](common_quadric_resultant_blowup.md) with an
ordinary blowup; its coefficient base ideal is exactly the square of
the center ideal. A common restriction divisor having positive degree in
the other ruling instead produces a nonzero normal cancellation kernel.

## The full special scheme

Take coprime forms \(A,B\) of degrees \(a-2,b-2\). Consider an arc
of pairs through \(C\):
\[
 F_t=QA+tF_1+O(t^2),\qquad G_t=QB+tG_1+O(t^2),\qquad K=BF_1-AG_1,
\]
and assume \(Q\nmid K\). Then the generic pair is automatically
proper, and its flat closure has saturated special ideal
\[
 I_0=(QA,QB,K).
\]
It is ACM of dimension one projectively, has no embedded points, and
has the complete-intersection \((a,b)\) Hilbert function. No reducedness
is asserted. Its fundamental cycle is \([V(A,B)]+[V(Q,K)]\);
higher terms of the arc do not change this special scheme under the
stated first-order nonvanishing condition. Components of the two cycle
terms may overlap, with their multiplicities added.

Here is the [clean-cancellation argument](../torus_hilbert_boundary.md#clean-cancellation-and-residual-descent)
without its later torus specialization. The colon equality
\(I_0:Q=(A,B)\) needs no regularity of \(Q\) modulo \((A,B)\):
if \(Qh=Q(Au+Bv)+Kr\), coprimality of \(Q,K\) forces \(r=Qr'\),
so \(h\in(A,B)\). Thus
\[
 0\longrightarrow S/(A,B)(-2)\xrightarrow{Q}S/I_0
       \longrightarrow S/(Q,K)\longrightarrow0.
\]
Both end terms are dimension-two CIs. The depth lemma makes \(S/I_0\)
CM, and its Hilbert numerator is
\[
 z^2(1-z^{a-2})(1-z^{b-2})+(1-z^2)(1-z^{a+b-2})
                  =(1-z^a)(1-z^b).
\]
The \(t\)-saturated family ideal contains
\((BF_t-AG_t)/t=K+O(t)\), so its special ideal contains \(I_0\).
Each graded quotient is finite free over \(k[[t]]\). The linear growth
of the special Hilbert function bounds the generic dimension by two;
two homogeneous equations give the reverse bound. Thus the generic
pair is proper. Its CI Hilbert function equals that of \(I_0\),
forcing equality of the special ideals in every degree. The exact
sequence also gives the additive cycle formula, including overlaps.

If the restrictions \(\alpha=A|_Q,\beta=B|_Q\) form a regular
sequence, then \(Q\) is regular modulo \((A,B)\), and additionally
\(I_0=(A,B)\cap(Q,K)\). This intersection identity need not hold
at a rank drop. For example, \(Q=xz+yw,A=x,B=y\) gives
\((Q,K)\subset(A,B)\), while the ideal \((Qx,Qy,K)\)
does not contain \(Q\).

## The entire residual source

Now assume \(\alpha,\beta\) form a regular sequence on \(Q\).
Set \(Z=V_Q(\alpha,\beta)\), of length \(2(a-2)(b-2)\), and let
\(s_C\) define \(C\) on \(Q\). Restriction of the full degree-\(a\)
source through \(C\) is onto
\(s_C H^0(Q,\mathcal O_Q(a-1,a-3))\), by the quadric ideal
sequence; likewise for degree \(b\). Write \(F_1|_Q=s_Cf\),
\(G_1|_Q=s_Cg\). Then
\[
 K|_Q=s_Ck,\qquad k=\beta f-\alpha g\in
 V_Z:=H^0(Q,\mathcal I_{Z/Q}(a+b-3,a+b-5)).
\]
The twisted Koszul sequence is
\[
0\longrightarrow\mathcal O_Q(1,-1)\longrightarrow
 \mathcal O_Q(a-1,a-3)\oplus\mathcal O_Q(b-1,b-3)
 \xrightarrow{(\beta,-\alpha)}
 \mathcal I_{Z/Q}(a+b-3,a+b-5)\longrightarrow0.
\]
Both \(H^0\) and \(H^1\) of the left term vanish. Thus the map on
sections is an isomorphism, and
\(\dim V_Z=a(a-2)+b(b-2)\). Every nonzero \(k\) is realized by a
linear arc with the special scheme just proved. The degree bounds make
these section spaces available; the \((1,3)\) class explains the
acyclic kernel. For a different Cartier class \((r,s)\), that kernel
would be \(\mathcal O_Q(2-r,2-s)\), whose cohomology need not vanish.

The cycle is
\[
 [V(A,B)]+[C]+[D_k],\qquad
 \deg V(A,B)=(a-2)(b-2),\quad D_k\sim(a+b-3,a+b-5).
\]
Its degree is \((a-2)(b-2)+4+2(a+b-4)=ab\). On this clean locus
\(V(A,B)\) has no component on \(Q\), and contributes positive
off-quadric degree. The next exclusion does not require that stronger fact.

## Cycle exclusions even at cofactor-restriction rank drops

Under just the full special-ideal hypotheses, \([V(Q,K)]\) is an
effective subcycle of the special cycle, of positive balanced class
\((a+b-2,a+b-2)\) on \(Q\). It cannot be supported only on
\(C\): a multiple of \(C\) has class \((r,3r)\). Therefore no
such arc has constant generic cycle \(m[C]\). Overlapping components
of \(V(A,B)\) only add multiplicities and cannot remove this subcycle.
This is an all-degree restriction on the stated cancellation locus, not
an STCI exclusion.

For the fixed monomial quartic, the cycle is also outside the **exact**
[Chow-polytope fibre](chow_polytope_rigidity.md): its effective subcycle
\([V(Q,K)]\) has balanced class \((a+b-2,a+b-2)\), whereas each diagonal
translate lying on \(Q\) has class \((1,3)\). A diagonal automorphism
preserves \(Q\) and its rulings whenever it takes that curve into
\(Q\), by uniqueness of the containing quadric. The class mismatch
excludes a sum of such translates, even when the two cycle terms overlap.
This does not exclude the closure of
varying translate arrangements, whose components can reach coordinate
boundaries and leave that exact fibre.

## Normal cancellation at restriction rank drops

Keep ambient \(A,B\) coprime, and suppose their restrictions
\(\alpha,\beta\) are both nonzero. Write their greatest common
divisor as \(h\) of class \((h_1,h_2)\), with
\(\alpha=h\alpha'\), \(\beta=h\beta'\), and put
\(Z'=V_Q(\alpha',\beta')\). The residual restrictions have no
common curve; \(Z'\) is zero-dimensional or empty. The kernel sheaf
of normal cancellation \((f,g)\mapsto\beta f-\alpha g\) is
\[
                  \mathcal O_Q(1+h_1,h_2-1),
       \qquad(f,g)=(\alpha'c,\beta'c).
\]
Its \(H^1\) vanishes for all effective \(h\), and its \(H^0\)
has dimension \((h_1+2)h_2\). The twisted Koszul sequence therefore
identifies the actual image with
\[
 h\cdot H^0\!\left(Q,\mathcal I_{Z'/Q}
              (a+b-3-h_1,a+b-5-h_2)\right).                    \tag{1}
\]
This describes the source even when it is not injective. Its kernel is
zero **exactly when \(h_2=0\)**. In that case (1) still has dimension
\(a(a-2)+b(b-2)\), and the secant/Veronese proof gives the ordinary
blowup and exact squared center ideal. Ambient coprimality suffices for
the nonzero fixed Chow factor of \(V(A,B)\); it need not avoid \(Q\).
The common divisor then consists of trisecant ruling fibres, since
\((h_1,0)\cdot(1,3)=3h_1\).

For \(h_2>0\), the resultant's quadratic initial forms vanish on a
nonzero normal subspace. They cannot span all normal quadratics, so
\(I_{\rm res}\ne J_{Z_Q}^2\) at that point. This proves failure
of the squared-center ideal description; the graph remains unclassified.
Different ideals can have the same blowup, so their inequality alone
does not decide that graph.
For example, with \(a=b=3\), two planes meeting in a ruling of
class \((1,0)\) have an injective six-dimensional normal source;
for the opposite ruling \((0,1)\), the kernel has dimension two
and the image dimension four. Thus the ruling direction matters.

## Relative boundary and remaining rank drops

On the regular-restriction locus of ordered \(([A],[B])\), the schemes
\(Z\) vary flatly and the spaces \(V_Z\) form a vector bundle of the
displayed rank. Its projectivization maps to Chow by
\(([A],[B],[k])\mapsto[V(A,B)]+[C]+[D_k]\). For quartic pencils
this descends to the familiar rank-sixteen bundle over the corresponding
open in \(\operatorname{Gr}(2,H^0(\mathcal O(2)))\).

Formula (1) describes the normal image at nonzero restriction rank
drops. When \(h_2>0\), limits from the regular locus need not lie in
that smaller image. The full special-ideal theorem still applies whenever
\(A,B\) remain coprime and \(Q\nmid K\), and both cycle exclusions
still apply, without an automatic off-quadric component.
The [ordinary-blowup theorem](common_quadric_resultant_blowup.md)
determines the whole exceptional fibre when \(h_2=0\), including all
higher-contact arcs, and excludes these center points from the closure
of the fixed-degree sole-support locus. The unresolved graph and deeper
cancellation problem is at \(h_2>0\), identically zero restrictions,
common ambient cofactors, and other global resultant strata.

Independent correctness, geometric and generality reviews reconstructed
the all-degree scheme argument, weaker cofactor hypotheses, extended cycle
exclusions, Koszul image and exact ruling-dependent cancellation kernel
on November 20, 2026. The first-order excess-intersection literature provides context;
the [source comparison](../../literature/README.md#common-factor-degenerations-and-excess-intersection)
keeps its hypotheses distinct from this direct algebraic proof.

For partial progress at positive second gcd degree, see the [signed higher cut and two-slice bounds](common_quadric_higher_cancellation.md) and [full-pole and fixed-jet interpolation](common_quadric_pole_interpolation.md). These impose scoped cycle and lift restrictions without determining the full higher resultant graph.
