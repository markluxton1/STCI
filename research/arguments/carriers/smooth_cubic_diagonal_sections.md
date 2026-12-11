# The diagonal on a smooth cubic containing the quartic

Let \(S=V(F)\subset\mathbf P^3\) be a smooth cubic through
\(C=[s^4:s^3t:st^3:t^4]\) over an algebraically closed field of
characteristic zero. Write \(H=\mathcal O_S(1)\) and
\(Q=V(q)\) for the unique quadric through \(C\). The two trisecants in
\(S\cap Q\) identify a Zariski neighborhood of \(C\) in \(S\) with one
of the diagonal \(\Delta\subset C\times C\). This identifies every
Cartier multiple \(nC\) and its polarization. Five points away from
\(\Delta\) determine which sections come from homogeneous equations.

Such smooth cubics exist. The quadric and three cubic generators give
global generation of \(\mathcal I_C(3)\). Its evaluation on the rank-two
twisted conormal is surjective at each point of \(C\), so cubics singular
at a prescribed point impose two independent linear conditions.
Varying the point over a curve leaves a proper subset of the cubic
system. Bertini gives smoothness
away from \(C\). [Ideal generators](../equations/global_equations_and_constructions.md#p-003-an-explicit-three-equation-presentation)

## The two conic pencils

On \(Q\), the cubic cuts \(C\) and a divisor of class \((2,0)\), using
the ruling convention \(C\sim(1,3)\). The residual consists of two
lines \(L_1,L_2\) in one ruling, counted with multiplicity. Adjunction
on \(S\) gives \(K_S=-H\), \(C^2=2\), and \(L^2=-1\) for a line.
Since \((2H-C)^2=-2\), the residual cannot equal a double line.
Thus \(L_1,L_2\) are disjoint, and on \(S\)
\[
  B=L_1+L_2\sim 2H-C,\qquad C\cdot L_i=3.
\]

Planes through \(L_i\) cut a pencil of residual conics of class
\(H-L_i\). This pencil is basepoint-free. Indeed, if \(L_i=(x=y=0)\)
and \(F=xA+yA'\), a base point on \(L_i\) would be a common zero of
\(A,A'\) there and hence singular on \(S\). Off \(L_i\) the planes
have no common point. The pencil restricts to a degree-one map on
\(C\), so its base identifies with \(C\) via that restriction. Taking
the product gives
\[
   \pi:S\longrightarrow C\times C,\qquad \pi|_C(p)=(p,p).
\]
The two pencil classes have intersection one. Consequently \(\pi\)
is surjective and birational. Its positive-dimensional fibers are lines,
since each lies in the intersection of two planes containing the
respective skew lines. Distinct contracted lines are disjoint. Contracting
these \((-1)\)-curves leaves a finite birational morphism to the smooth
product, hence an isomorphism. There are \(8-K_S^2=5\) contracted lines.
[Contraction of exceptional curves](https://stacks.math.columbia.edu/tag/0C2I)

The effective divisor \(\pi^*\Delta\) contains \(C\) and has class
\((H-L_1)+(H-L_2)=C\), so \(\pi^*\Delta=C\). The five blowup centers
\(z_i\) therefore lie off \(\Delta\). Writing \(E_i\) for their
exceptional divisors, the canonical divisor formula gives
\[
  H=\pi^*\mathcal O(2,2)-\sum_{i=1}^5 E_i .
\]
Away from the \(E_i\) this identifies \(H\) with \(\mathcal O(2,2)\).
Interchanging \(L_1,L_2\) interchanges the product factors.

## Formal and homogeneous sections

Fix \(b\ge0\), and let \(nC\) be cut out on \(S\) by
\(\mathcal O_S(-nC)\), \(n\ge1\). Its degree-\(b\) sections are those
of \(\mathcal O(2b,2b)\) on \(n\Delta\). The kernel sheaf of restriction
from the product is \(\mathcal O(2b-n,2b-n)\), whose \(H^1\) vanishes
by Künneth. Thus
\[
  h^0(nC,\mathcal O_{nC}(bH))
   =(2b+1)^2-\max(2b-n+1,0)^2 .
\]
For \(n\ge2b+1\), restriction from the product is an isomorphism.
The space of sections on the full formal completion has dimension
\((2b+1)^2\).

Actual homogeneous equations restrict onto \(H^0(S,bH)\) by the
hypersurface exact sequence. On the product this space consists of
the \((2b,2b)\) sections vanishing to order at least \(b\) at every
\(z_i\). The cubic hypersurface sequence gives
\(h^0(S,bH)=1+3b(b+1)/2\). The resulting formal section defect is
\(5b(b+1)/2\), exactly the sum of the lengths of the five order-\(b\)
vanishing conditions. In degree one, the section dimensions on \(C\),
\(2C\), and all \(nC\) for \(n\ge3\) are \(5,8,9\), respectively.
The sections through the five centers span a four-dimensional space.
On \(C\) they give \(s^4,s^3t,st^3,t^4\), with \(s^2t^2\) missing.
The latter section extends on the cubic formal neighborhood, since
\((2,2)\) sections restrict onto all binary quartics on \(\Delta\).
On the first ordinary ambient thickening \(V(\mathcal I_{C/\mathbf P^3}^2)\),
its extension obstruction is nonzero.
[Ambient missing-coordinate calculation](../normal-geometry/section_defects_and_exceptional_cover_controls.md#the-specified-missing-coordinate-and-the-graph-normal-extension)

## Actual contact and the fixed trisecants

For \(b,m\ge0\) put \(D_m=bH-mC\), \(J=3H-C\). Global generation
of \(\mathcal I_C(3)\) gives global generation of \(J\).
A degree-\(b\) mate with exact generic multiplicity \(m\) along \(C\)
cuts \(mC+D\) on \(S\), with \(D\in|D_m|\) effective and
\(C\) outside its components. The complete residual systems are
\[
 |D_m|=
 \begin{cases}
 |(b-3m)H+mJ|,&3m\le b,\\
 (3m-b)B+|(b-2m)J|,& b<3m,\ 2m\le b,\\
 \varnothing,&2m>b .
 \end{cases}
\]
The first moving system is basepoint-free. In the second range
\(D_m\cdot L_i=b-3m<0\). Each \(L_i\) must occur at least \(3m-b\)
times because \(L_i^2=-1\), and the two lines are disjoint. Subtracting
these forced copies of \(B\) leaves \((b-2m)J\), which is
basepoint-free for \(2m\le b\) and has negative \(H\)-degree for
\(2m>b\). In particular the forced part is exact. Its intersection
with \(C\) is \((3m-b)(C\cap B)\), with multiplicities on the two
trisecants.

For finite restriction maps the dimension of their kernel on the cubic
is \(h^0(S,D_m)\). Riemann–Roch and Kodaira vanishing on the nef
moving parts, using \(J^2=H\cdot J=5\), give
\[
 h^0(S,D_m)=
 \begin{cases}
 1+(3b^2-8bm+2m^2+3b-4m)/2,&3m\le b,\\
 1+5(b-2m)(b-2m+1)/2,&b<3m,\ 2m\le b,\\
 0,&2m>b .
 \end{cases}
\]

For \(b\ge2\), among proper degree-\(b\) mates containing \(C\) the
largest possible multiplicity is \(\lfloor b/2\rfloor\), short of the sole-support
value \(3b/4\). The residual systems attain each allowed multiplicity
by choosing a moving section whose divisor omits \(C\). At \(b=2k\)
the extremal restriction is a nonzero scalar multiple of \(q^k|_S\).
At \(b=2k+1\), \(k\ge1\), it is \(q^{k-1}G_3|_S\), with \(G_3\)
any cubic through \(C\) whose restriction to \(S\) is nonzero.
These descriptions are modulo the equation \(F\) of \(S\).
A linear mate has order zero since \(C\) spans \(\mathbf P^3\).
The smooth-cubic formula makes explicit the fixed divisor responsible
for equality in the general smooth-carrier estimate.
[Smooth-carrier residual bound](normalization_residual_capacity.md#4-a-uniform-residual-floor-when-a-carrier-is-smooth-along-c)
