# Moving a smaller equation with poles and counting the loss

Provisional proof for independent verification. All STCI statements used here
refer to main 1132587e7c8522d30556664d9b88dfd2c5e3aec1. The computation of the
smooth rank and the local splitting of a multiple multiplier in
[the strict rank note](strict_rank.md) motivate this
argument. The comparison below treats the nonisolated case.

## Setting and conclusion

Over an algebraically closed field of characteristic zero, suppose that
\(F_a,G_b\) with \(a\le b\) cut out the fixed smooth rational quartic
set-theoretically. On \(B=\operatorname{Bl}_C\mathbf P^3\) write \(H\) for
the hyperplane pullback and \(E\) for the exceptional divisor. Assume the
whole exceptional cut of the two individual strict transforms \(F',G'\)
is integral of type \((d,e)\), with \(e\ge2\). By R-0077 and R-0153 both
orders are \(e\), both degrees are at least \(3e\), and on \(E\) the strict
equations are \(PD,QD\) for base multipliers with no common zero and
\(D\) the integral cut. Put
\[
 k=b-a,\quad c=\deg P=4a-7e-d,\quad m'=\frac{ab}{4e}=n+e,\quad
 K(a,e)=a^2-\frac72ae+4e^2 .
\]
Then \(enc=bK(a,e)\), \(n>1\), and at every point of \(D\) the strict
pair has ideal \((h,x^n)\), with \(x\) cutting out \(E\) and \(h\bmod x\)
a local equation of \(D\). In particular \(F'\) is regular at the generic
point of \(D\). Both original equations are integral since every positive
degree factor contains \(C\), whereas the generic leading binary form
is irreducible over the function field of \(C\). In using complex topology below, descend the
finitely many data to a finitely generated field and extend via an
embedding into \(\mathbf C\).

For each curve \(Z\ne C\) of the original singular locus of \(F\), write
\(\mu_Z\) for the Milnor number of the transverse plane curve at a
general point. Set \(M=\sum_Z\mu_Z\deg Z\). Thus the strict singular
curves contracted by the blowup projection make no contribution to \(M\).
With the rank from the strict rank note,
\[
 R(a,e)=\frac23(a^3-12ae^2+14e^3)-2a^2+4ae+e^2+
                \frac{19a-31e}3-2,
\]
the necessary inequality is
\[
 \boxed{\quad ec(n-1)\ \le\ R(a,e)+(b-a)M.\quad} \tag{1}
\]
There is no isolation hypothesis either on the multiplier zeros or on
any connected part of the strict singular locus. We give the complete
transfer argument, including the two distinct boundaries needed to
compare the two families.

Since \(aK(a,e)-e(4a-7e)-R(a,e)>0\) for \(a\ge3e,\ e\ge2\) by the
elementary polynomial check in the strict rank note, (1) implies
\[
 b>a,\qquad
 (b-a)(M-K(a,e))\ \ge\ aK(a,e)-ec-R(a,e)>0.                    \tag{2}
\]
In particular \(M>K(a,e)\). If \(g\) is the normalized general plane
section genus, the plane curve Milnor formula at the four ordinary
multiplicity-\(e\) points and at the other singularities gives
\[
 M\le(a-1)(a-2)-4e(e-1)-2g.                                    \tag{3}
\]
Thus (1) also gives an upper bound for the genus whenever \(b>a\).
The ordinary multiplicity at general points follows from separability of
the degree-\(e\) cover and the nonvanishing there of \(P\).

## A generic transverse slice

We record why the transverse Milnor number used in this comparison
works for the coordinates below. For a reduced equation \(f\) of the
surface, at all but finitely many points of any given irreducible
singular curve \(Z\), all limiting projective differentials of \(f\) from
outside its critical set annihilate the tangent to \(Z\). This is the
generic form of Thom's \(a_f\) condition in the case at hand. Here is a
direct verification. In local algebraic coordinates resolve and
principalize the function and its gradient ideal simultaneously.
Every component of the exceptional locus above the general point of
\(Z\) dominates \(Z\). At a general point of such a divisor with
parameter \(w\), let \(m\) be the order of \(f\) and \(q\) the minimum
order of its partials. Differentiating with respect to \(w\) gives
\(q\le m-1\). Differentiating along the divisor gives an order at least
\(m\). Thus the pulled-back gradient divided by \(w^q\) annihilates
the image tangent direction to \(Z\), by generic smoothness of the
map from the divisor to \(Z\). The gradient direction extends on the
principalization. The closed annihilation condition therefore holds
everywhere on each such component over the smooth open of \(Z\).
The other components concern only finitely many image points.
This argument is invariant under multiplying \(f\) by a local unit,
since \(m>q\). One can take a log resolution of the marked curve
ideal as well to make its whole inverse image divisorial.

If \(s\) is a local holomorphic coordinate restricting to a parameter
of \(Z\), complete it by \(u,v\) cutting out \(Z\). Near such a point
\(f_u=f_v=0\) has support exactly \(Z\). Extra points limiting there
would give a limiting differential proportional to \(ds\). The full
critical set itself has support \(Z\) locally, since the function is
constant on each component of that set. The transverse Milnor number
is constant in a small neighborhood by conservation of the isolated
intersection number of the two derivatives, and is independent of the
choice of transverse parameter. For the latter assertion interpolate
in the connected space of transverse linear directions, keeping
\(ds|_{TZ}\ne0\), then vary the higher terms. The same limiting
differential argument works uniformly near any fixed member of such
a family. This also identifies the transverse number computed using
a general hyperplane.

## The comparison on two compact subsets

For \(k>0\), choose a general linear equation \(L\) on \(\mathbf P^3\),
also denoting the pulled-back divisor by \(L\). It meets the singular
locus of \(F'\) only at the indicated generic points of the nonvertical
curves, transversely, avoiding the exceptional divisor there. In particular
\(G'\) is nonzero at these points by sole support. Take \(L\) to avoid
the finitely many original multiplier zeros on \(C\). It is transverse
to the regular part of \(F'\) by Bertini. Choose a general section
\(U\) of \(aH-eE\), nonzero at the finitely many selected singular
points on \(L\) and at the finitely many original multiplier marks.
This system is basepoint free, by the cubic generators of the quartic
ideal. Its general member is smooth and connected. Consider the family
on \(B\setminus L\)
\[
 Y_{\eta,\epsilon}=\{F'+\eta U+\epsilon G'/L^k=0\}.              \tag{4}
\]
Here \(F'\) and \(G'\) denote sections of their strict line bundles,
so the displayed sum makes sense.

At a selected singular point of \(F'\) on \(L\) choose a holomorphic
coordinate \(s\) with \(s^k=L^k U/G'\). This is a unit times a
local parameter of \(L\), and its restriction to the singular curve
is a parameter. With \(f=F'/U\) the equation becomes exactly
\[
 f(s,u,v)+\eta+\epsilon/s^k=0.                                 \tag{5}
\]
Choose a smooth norm for the hyperplane line bundle for which
\(r=\|L\|\) is \(|s|\) on smaller neighborhoods of these finitely many
points. This is possible by adjusting a Hermitian metric using disjoint
cutoffs. Outside those neighborhoods and near \(L\), sufficiently small
positive level sets of \(r\) meet \(F'\) transversely. Indeed \(F'\) is
regular and transverse to \(L\) on the compact part in question,
and locally \(r\) is the modulus of a submersive coordinate times a
smooth positive unit there.

Fix two small radii \(0<\rho_1<\rho_2\) and let
\(K_j=\{r\ge\rho_j\}\). Take them small enough to leave neighborhoods
of all the original multiplier marks in the interior of \(K_2\).
On the compact annulus \(\rho_1\le r\le\rho_2\) outside the coordinate
neighborhoods the same level transversality holds for all sufficiently
small parameters in (4). Inside, the transverse derivative equations
are just \(f_u=f_v=0\). Hence by the slice observation the only
possible critical points of the restriction of \(s\) to a smooth
mixed surface in this annulus are
\[
 u=v=0,\qquad s^k=-\epsilon/\eta.
\]
For \(\eta\epsilon\ne0\) the surface is smooth there since its
\(s\)-derivative is \(-k\epsilon/s^{k+1}\). The displayed equations
also show transversality to either boundary whenever
\(|\epsilon|\ne\rho_j^k|\eta|\), including the case of one zero
parameter. The modulus of a nonzero holomorphic submersion is a real
submersion, which justifies the use of \(r\) here.

Choose small mixed parameters with
\[
 \rho_1^k|\eta|<|\epsilon|<\rho_2^k|\eta|                         \tag{6}
\]
giving a smooth surface on \(B\setminus L\). To justify this choice
and the following paths, a general member of the algebraic linear
system spanned there by \(F',U,G'/L^k\) is smooth by Bertini away from
its base. Its base is contained in \(D\cap V(U)\), finite, where \(F'\)
can be taken regular since \(U\) misses the finite bad subset of \(D\).
Thus a nonempty Zariski open set of parameters has smooth fibers there.
One can choose a fixed proper algebraic exceptional set containing
all parameters that do not give smooth fibers.

On \(K_1\), (4) at the parameters (6) is isotopic through smooth
surfaces with boundary to (4) with a small nonzero \(\epsilon\) and an
arbitrarily small \(\eta\) relative to it. Work in the connected open
parameter region \(|\epsilon|>\rho_1^k|\eta|\) intersected with a small
ball, avoiding the fixed algebraic exceptional set. Removing a proper
complex algebraic set does not disconnect this open region. Similarly,
on \(K_2\) use \(|\epsilon|<\rho_2^k|\eta|\) to compare with a small
smooth global member \(F'+\eta U=0\) restricted to \(K_2\). If this
endpoint belongs to the auxiliary exceptional set, first take an
arbitrarily close parameter outside it and use openness of smoothness
and boundary transversality on the compact subset. Along either path,
proper submersion on the fibers and their boundaries gives isotopy of
the inclusions in \(B\). Concretely lift the path velocity by local
solutions tangent to the boundary there, patch with a partition of
unity, and integrate on the compact manifold with boundary over the
path. The transport preserves orientations and intersection numbers.

## The annular loss

For the fixed mixed surface in (6) put \(Y_j=Y_{\eta,\epsilon}\cap K_j\).
The only critical points of \(r\) on \(Y_1\setminus\operatorname{int}Y_2\)
are the \(k\) points just calculated per plane intersection with each
singular curve. At such a point \(s_0\), \(u,v\) are coordinates on the
surface by (5). In these coordinates the local function \(s-s_0\) is a
unit times \(f(s_0,u,v)\), by subtracting (5) at \(s_0\) and using the
nonzero \(s\)-derivative. The local holomorphic function
\(\log(s/s_0)\) has isolated critical point of Milnor number \(\mu_Z\).
Indeed it defines the same reduced plane curve, and its Milnor number
is invariant under unit change by the plane curve Milnor formula.
Its real part is \(\log r-\log|s_0|\).

For clarity, a sufficiently small generic linear perturbation of the
holomorphic logarithm in \(u,v\) has exactly \(\mu_Z\) nondegenerate
critical points near the original one. This follows by counting the
nearby regular fiber of its finite local gradient map, whose local
degree is the colength of the two partials. The real parts are Morse
points of index two by the complex Morse lemma. Use smooth cutoffs to
carry out these perturbations of \(\log r\) in disjoint balls, leaving
the boundaries unchanged. No new critical points appear on the cutoff
annuli by compactness and the nonvanishing there of the original
differential. The critical values can be separated by small locally
constant shifts near the new critical points. Applying ordinary Morse
attachment to the negative of this function, which grows in passing
from \(Y_2\) to \(Y_1\), gives
\[
 \dim_{\mathbf R} H_2(Y_1,Y_2;\mathbf R)\le kM .               \tag{7}
\]
All the handles counted have real index two. This is the elementary
Morse comparison, without any monodromy identification of cycles
around the deleted plane. See
[Milnor, Morse Theory, Theorem 3.2](https://luis.impa.br/aulas/topdif/Milnor_MorseTheory.pdf#page=23)
for the attachment step and
[Maxim, Rodriguez, Wang, introduction](https://people.math.wisc.edu/~lmaxim/Morse.pdf#page=1)
for the classical isolated critical point count in a morsification.

## Transferring a negative subspace

Near each original mark over a zero of \(P\), \(G'\) generates the
strict ideal modulo \(x\), and we have \(F'=wG'+x^n v_0\) with
\(v_0\) a unit and \(w|_D=P/Q\) in consistent frames. Perturbing by
\(\epsilon G'/L^k\) replaces \(L^kw|_D\) by \(L^kw|_D+\epsilon\).
For sufficiently small general \(\epsilon\), its zeros near the marks
are simple points of the smooth locus of \(D\), in total \(ec\).
This counts the vanishing orders on the normalization of the reduced
curve, or equivalently the lengths of the original multiplier divisor.
The perturbation makes the strict surface have an \(A_{n-1}\)
singularity at each of these zeros since \(G'\), the new multiplier,
and \(x\) are independent local coordinates. An \(n\)-th root of a
unit absorbs \(v_0\). These points are inside \(K_1\), and \(U\) is
nonzero there for sufficiently small \(\epsilon\).

For this \(\epsilon\) and sufficiently small general \(\eta\), the
local smoothings in disjoint Milnor balls therefore give in
\(H_2(Y_1;\mathbf R)\), after the first transport, a negative definite
subspace of dimension \(ec(n-1)\). The intersection form of each
\(A_{n-1}\) Milnor fiber is the negative root lattice of that type,
as used in the strict rank argument. Its cycles remain independent by
nondegeneracy of the form. Their images in \(H_2(B)\) vanish since
they start in small contractible ambient balls and transport gives
homotopies of their maps to \(B\).

By (7) and the exact sequence of the pair, at least \(ec(n-1)-kM\)
dimensions of that subspace belong to the image from \(H_2(Y_2)\).
Lift a basis and use the second transport to the global smoothing.
Intersections of classes lifted from \(Y_2\) are computed using cycles
in its interior. Thus the intersection matrix is unchanged both on
passing to \(Y_1\) and on including the transported \(Y_2\) in the
global smooth surface. The transported classes are independent by
the negative definite matrix and still map to zero in \(H_2(B)\).
In particular they are orthogonal to \(H,E\). These ambient classes
span signature \((1,1)\), so the available negative rank is exactly
\(R(a,e)\) by the smooth surface rank computation. This proves (1).
For \(k=0\) the multiplier can be moved directly by \(G'\) on the
whole threefold. The same local argument gives (1) with no collar.

The comparison uses the actual same-degree meromorphic expression in
(4). A local perturbation with arbitrary unrelated coefficients along
the singular locus would not furnish the paths or the bound (7).
