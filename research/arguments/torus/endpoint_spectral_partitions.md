# Extreme common factors, spectral partitions and quadric-section jumps

This note reconciles the additional arguments of the source
*STCI-quadric-endpoints.md* (19 December 2026). The question is
whether an actual characteristic-zero singleton necessarily has the
spectral quadric \(Q\) in one or both extreme gcds. The factor,
partition and local residual-length tests below are conditional
necessities, not a determination of the two extreme gcds. The
[horizontal contact budgets](orbit_endpoint_budget_refinements.md)
and the [per-end rescaling comparison](horizontal_end_rescaling.md)
retain their own scopes.

## Scope and the separated family

Work over an algebraically closed field of characteristic zero.
Let \(Z=V(F,G)\subset\mathbf P^3_{[z:x:y:w]}\) be an actual proper
homogeneous CI supported only on \(C=[s^4:s^3t:st^3:t^4]\), with
\(a=\deg F\le b=\deg G\), \(m=ab/4\), and \(Q=xy-zw\).
Use weights \((0,1,3,4)\); at either end take the corresponding
extreme terms \(F_*,G_*\), and their gcd \(h\).
Write \([1:\tau:\tau^3 U:\tau^4 V]\) on the dense torus, with the
fixed mark \(p=(1,1)\) and coordinates
\[
 q=U/V,\quad \eta=U^2/V,\quad \delta=q-1,\quad v=\eta-1.
\]
These are local transverse coordinates at \(p\); \(Q=\tau^4 V\delta\)
on the chart. Call an end horizontal relative to this quadric test
when \(Q\nmid h\), equivalently the torus component \(q=1\) is not
in the incoming gcd. This is terminology for a divisor test, not
for the horizontal primary closure.

Let \(W\) be the closure of the punctured family in
\(\mathbf P^1_\tau\times T\), saturating the two normalized
orbit equations by the parameter at both ends. As in the
[entire finite modification](tropical_thickenings_and_endpoint_duality.md#the-entire-finite-modification),
it is finite flat of rank \(m\) over \(\mathbf P^1_\tau\):
the mark ideal has a power annihilating the family, saturation
removes parameter torsion, and Bézout supplies the generic rank.
Each fiber is an embedded punctual algebra of length \(m\), with
global functions \(\delta,v\) (their powers generate the local
algebras). In particular let \(E\) be the algebra of the chosen
separated endpoint, not the full primary vertical attachment.
For a weight form \(P\), let its action on \(E\) mean evaluation
at \(z=x=1,\ y=U,\ w=V\), and put \(L(P)=\dim_k(E/PE)\).

The external input of
[Hellus–Hübl, Theorem 1.2(a,b), arXiv:1312.7661v2](https://arxiv.org/abs/1312.7661v2)
gives \(h\in I_C\) and all minimal primes of each extreme ideal
of height one, hence radical equality with its gcd ideal.
The theorem assumes an actual singleton over an algebraically
closed field of characteristic zero. The
[one-eigenform exclusion R-0042](../../results/eigenform_trace_obstruction.md)
rules out even an eigenform factor of either original equation.
In particular neither original equation is divisible by \(Q\).

## One fixed extreme factor through a degree threshold

At one end, repeatedly replace \(G\) by
\(G-(G_*/F_*)F\) whenever \(F_*\mid G_*\). Each is a homogeneous
generator shear; the nonzero extreme term of the mate moves
strictly inward, so the process stops. It cannot produce the
zero polynomial, by properness. This normalization may be chosen
independently at the two ends. A horizontal end remains horizontal:
if \(Q\mid F_*\), such a divisibility shear could never have
been available at the initially horizontal end; otherwise the
fixed \(F_*\) is not divisible by \(Q\).
In the resulting pair write
\[
 F_*=hA,\qquad G_*=hB,\qquad (A,B)\text{ coprime},\qquad
 d=\deg h<a,\qquad D=a+b-d .
\]
Both extreme terms act as zero on \(E\), by division by the
individual extreme parameter powers before specialization. Thus
\(hE\) is a cyclic module annihilated by \(A,B\), and its length
is at most the intersection multiplicity \(i_C(A,B)\) along
the quartic, computed by the transverse local ring in the torus
product chart (zero if a cofactor is a unit at the mark).
The two cofactors are positive-degree coprime eigenforms.
Bézout gives the strict bound
\[
 m-L(h)=\dim_k hE\le i_C(A,B)
       <(a-d)(b-d)/4,\qquad
 \boxed{L(h)>dD/4}.
\]
Indeed equality in the Bézout bound exhausts the intersection
cycle at \(C\); the proper pair of coprime cofactors would then
have sole support \(C\), ruled out by R-0042.

Factor \(h\) into irreducible factors with multiplicities.
The factors are weight forms, since the torus is connected.
Those not containing \(C\) are units on the punctual algebra.
Let \(d_C\) be the sum of the degrees of the factors containing
\(C\), counted with multiplicities. The elementary inequality
\(L(PP')\le L(P)+L(P')\) follows by mapping \(E/P'E\)
onto \(PE/PP'E\) by multiplication by \(P\).
Hence \(d_C>0\), and some **single** irreducible factor \(P\)
containing \(C\) satisfies
\[
 4L(P)>(\deg P)\,dD/d_C.                         \tag{1}
\]
This same \(P\) divides every homogeneous equation of degree at
most \(\lfloor dD/d_C\rfloor\) of the invariant orbit scheme,
meaning the closure of \(\mathbf G_m\times\operatorname{Spec} E\)
in \(\mathbf P^3\). If an equation were not divisible by \(P\),
one of its weight components would not be divisible by \(P\).
All components vanish on \(E\) by independence of the powers
of \(\tau\) over its finite algebra. That component and \(P\)
are proper hypersurfaces whose local quotient at \(C\) surjects
onto \(E/PE\) after the torus product identification. Their
intersection cycle has degree at least \(4L(P)\) along \(C\),
contradicting (1) and the asserted degree cutoff.

This also applies to equations obtained after saturation. In
particular the degree-\(D\) relation \(BF-AG\), whose leading
products cancel, has its next nonzero extreme component divisible
by this same factor, since that component vanishes on the same
separated endpoint. The conclusion concerns a fixed factor
through a degree threshold, not an equality for the full
attachment or its ideal.

## Endpoint Jordan dominance and the horizontal constraint

Let \(\lambda_1\ge\lambda_2\ge\cdots\) be the block sizes of
multiplication by \(\delta\) on the generic fiber of \(W\);
let \(\lambda_i^*\) be the sizes on \(E\). For each \(s\ge1\)
pad the partitions with zeros and put
\[
 S_s(\lambda)=\sum_{i=1}^s\lambda_i
   =\min_{j\ge0}\bigl(sj+\operatorname{rank}(\delta^j)\bigr).
\]
For the second equality use
\(\operatorname{rank}(\delta^j)=\sum_i\max(\lambda_i-j,0)\):
every choice of \(j\) gives at least the sum of the first \(s\)
parts and \(j=\lambda_s\) attains it. The ranks of each power
can only drop in the finite flat family on specialization.
Thus \(S_s(\lambda^*)\le S_s(\lambda)\), the usual Jordan
dominance specialization (cf.
[Iarrobino–Macias Marques–McDaniel, *Artinian algebras and Jordan type*, Lemma 2.43](https://arxiv.org/abs/1802.07383)).

Suppose the normalized end is horizontal. On \(Q\) use the
Segre coordinates \([sc:tc:se:te]\), with
\(H=s^3e-t^3c\) an equation of \(C\) of bidegree \((3,1)\).
Since \(h|_Q\) is nonzero of bidegree \((d,d)\), its order
\(s_0\ge1\) along \(C\) satisfies \(3s_0\le d\). For a weight
form this is precisely the order in \(\eta-1\) at \(q=1\)
on the quotient torus. The quotient \(E/hE\), reduced further
modulo \(\delta\), is a quotient of the local ring of the mark
line by a function of order \(s_0\). It therefore has at most
\(s_0\) Jordan blocks for \(\delta\). The ranks of all powers
on it are bounded by those on \(E\), so the formula for \(S_s\)
gives
\[
 \boxed{S_{s_0}(\lambda)\ge S_{s_0}(\lambda^*)
 \ge L(h)>d(a+b-d)/4
 \ge 3s_0(a+b-3s_0)/4.}                         \tag{2}
\]
The last inequality is monotonicity of \(d(a+b-d)\) on
\(0\le d\le a\le b\).

Write \(u_0=\lfloor(a-1)/3\rfloor\) (an integer, not a transverse
coordinate). In particular the test
\[
 S_s(\lambda)\le 3s(a+b-3s)/4
 \qquad(1\le s\le u_0)                           \tag{3}
\]
forces \(Q\) into both gcds, in every presentation: if a given
end were horizontal, it would still be horizontal after the
independent shears and contradict (2). When \(u_0\ge1\), a
sufficient condition for (3) is
\(\lambda_1\le 3(a+b-3u_0)/4\); when \(u_0=0\) the test is
vacuous and no horizontal end has the required \(s_0\).
A horizontal end must in particular satisfy
\(\lambda_1^*>3(a+b-d)/4\), since
\(s_0\lambda_1^*\ge L(h)\) and \(3s_0\le d\).
With \(d,s_0\) known, (2) is stronger.

There is a corresponding alternative for the fixed factor \(P\)
in (1). Either \(P=Q\), in which case
\(\dim_k E/\delta E>dD/(2d_C)\) (evaluation changes \(Q\) only
by a unit), or \(P\ne Q\). In the latter case the same quotient
argument on \(Q\), with order at most \((\deg P)/3\), yields
\(\lambda_1^*>3dD/(4d_C)\). Thus short endpoint blocks require
many blocks when the fixed factor is the quadric.

For scope of (3), the generic block count \(r\) is the length
modulo \(\delta\). Restricting \(F,G\) to the smooth quadric
identifies \(r\) with their common minimum order along \(C\).
Neither restriction vanishes identically by R-0042, and their
diagonal bidegrees give \(3r\le a\). If \(r\le u_0\), the test
(3) fails already at \(s=r\): its left side is \(m\) and exceeds
the right side since
\(4m-3r(a+b-3r)=(a-3r)(b-3r)>0\). This does not prevent the
sharper endpoint-specific test (2) when blocks split. For
example, if \(a=3r\) and the generic blocks have sizes differing
by at most one, then \(\lambda_1=\lceil3b/4\rceil\) and
\(u_0=r-1\); the sufficient inequality holds, since its right
side is \(3(b+3)/4\). Such a hypothetical singleton requires
both gcds to contain \(Q\).

## A quadric-section jump on the completed orbit

For an actual singleton some power of \(\delta\) acquires larger
section length on a special fiber:
\[
 \dim_k E_{\tau_0}/\delta^j E_{\tau_0}>
 \dim_{k(\tau)} E_{\rm gen}/\delta^j E_{\rm gen}
 \qquad\text{for some }\tau_0\in\mathbf P^1,\ j\ge1.       \tag{4}
\]
Otherwise every rank and hence the whole Jordan partition would
be constant. Let \(c_i=\#\{k:\lambda_k>i\}\). For each fiber the
quotient \(\delta^i E_\tau/\delta^{i+1}E_\tau\) is cyclic over
\(k[v]\), generated by \(\delta^i\) and supported at \(v=0\).
Its dimension is \(c_i\), so the list of global sections
\[
 \{\delta^i v^j: i\ge0,\ 0\le j<c_i\}
\]
is a basis in every fiber by induction on the filtration.
It trivializes the finite flat algebra bundle. The
multiplication table and the coordinates in this basis are
regular functions on the whole parameter line, hence constant.
Thus the embedded scheme \(W\) is constant. The original
homogeneous ideal is recovered by contraction from its dense
torus ideal because the CI is pure and supported on \(C\).
It would therefore be invariant under the integer-weight torus,
contrary to [R-0040](../../results/invariant_supported_ci_exclusion.md).
This uses the complete embedded quotient, not invariance of
the reduced support alone.

In the special case of equal generic blocks
\(\lambda=(N^r)\), \(m=Nr\), dominance gives every special
block length at most \(N\). A change of partition of this
length must gain a block, so (4) already holds for \(j=1\).
For a test on the two actual equations, substitute the fixed
orbit chart, strip the lowest parameter power separately from
each row, and homogenize to their actual spans in \(\tau\).
Set \(U=V=\eta\), divide both restrictions by \((\eta-1)^r\),
and evaluate at \(\eta=1\). The resulting two homogeneous
binary forms, one of which may be identically zero, have a
common zero. Indeed if at least one divided form were
nonzero at the parameter of the jump, the corresponding
raw fiber quotient on the line would have dimension at most
\(r\), and the same would hold after saturation.
On the punctured line the raw and separated algebras agree;
a common zero there is equivalent to a jump. At either end
saturation may decrease the section length, so a common
zero of the raw binary forms is only necessary for a jump
there. If at each end at least one normalized row (possibly different at
the two ends) has exact order \(r\) on the test line, the common zero must be interior.
For one generic block (\(r=1\)), the two forms are the first
derivatives along \(\eta\), so a common zero says both linear
terms annihilate that direction, possibly becoming zero
altogether.

## Local residual-length divisibility for equal blocks

Retain the equal generic blocks \((N^r)\). The case \(N=1\)
would give a constant partition by dominance and is excluded
by (4); it also makes \(Q\) vanish on the whole pure CI.
On \(Q\simeq\mathbf P^1\times\mathbf P^1\), after dividing by
the common \(rC\), write \(F|_Q=H^rf\), \(G|_Q=H^rg\).
The residual sections have bidegrees
\((a-3r,a-r)\) and \((b-3r,b-r)\), up to interchanging the
rulings. They have no common curve by the definition of \(r\)
and sole support. Write \(\ell_x=i_x(f,g;Q)\) for their local
intersection length at \(x\in C\), zero off the residual
intersection. Then
\[
 \boxed{r\mid\ell_x,\qquad N\ell_x\equiv0\pmod 2.}         \tag{5}
\]
In particular a single odd-length block cannot have a simple
residual intersection. Summing gives the previously identified
quadric intersection budget
\(\sum_x\ell_x=2ab-4r(a+b)+6r^2\) by the two bidegrees;
(5) constrains the individual summands.

To prove (5), choose formal coordinates \(t,u,y\) near \(x\)
with \(u\) a local equation of \(Q\), \(y\) lifting a local
equation of \(C\) on \(Q\) and \(t\) a parameter on \(C\).
Let \(R=k[[t]]\) and \(B\) be the completed local algebra of
the **actual projective CI**, free of rank \(m\) over \(R\)
by purity and sole support. (The chosen \(t\) acts as a
uniformizer on the reduced support.) With the same local
notations for residual functions, there is an exact sequence
\[
 0\longrightarrow R[[y]]/(f,g)
 \xrightarrow{\cdot y^r}B/uB=R[[y]]/(y^rf,y^rg)
 \longrightarrow R[y]/y^r\longrightarrow0 .
\]
Its first term has length \(\ell_x\) and is precisely the
\(R\)-torsion module, while the last term is free of rank
\(r\). These are lengths at the actual projective point.

Put \(K=\operatorname{Frac}R\) and \(B_i=B\cap u^iB_K\), the
saturated image lattice. Multiplication by \(u\) has the same
generic Jordan sizes as \(\delta\) because the local quadric
equation differs from it by a unit on the generic torus.
Consequently \(B_{N-1}=\ker u\), \(B_1=\ker u^{N-1}\),
\(B_N=0\), and each \(B_i/B_{i+1}\) is free of rank \(r\).
The map
\(u:B/B_{N-1}\longrightarrow B_1\) has cokernel of length
\(\ell_x\): this is the index of \(uB\) in its saturated image.
In bases adapted to the filtrations its matrix is block
triangular, with diagonal the successive rank-\(r\) maps of
multiplication by \(u\). Their composite is
\(u^{N-1}:B/B_1\longrightarrow B_{N-1}\), whose determinant
therefore has valuation \(\ell_x\), the valuation of the
same product of block determinants.

The finite local algebra \(B/tB\) is an Artinian complete
intersection (two parameters in the regular local plane
since \(t\) is a parameter along the support), hence
Gorenstein, cf. [Stacks, 48.25.5](https://stacks.math.columbia.edu/tag/0C02).
Lift a functional nonzero on its one-dimensional socle to
\(\phi:B\to R\). The pairing \((z,w)\mapsto\phi(zw)\) is perfect
modulo \(t\) (every nonzero ideal of an Artinian local algebra
meets its socle), hence perfect over \(R\). The orthogonal
complement of \(uB\) is \(\ker u\); that of its saturation
\(B_1\) is the same by torsion-freeness of \(R\). This identifies
\(B_{N-1}\) with \((B/B_1)^\vee\).

The basis of \(B/B_1\) from the free quotient above is
\(1,y,\ldots,y^{r-1}\). The map \(u^{N-1}\) in these dual
bases has entries \(\phi(u^{N-1}y^{i+j})\). Entries with
\(i+j\ge r\) are zero since \(y^r\in B_1=\ker u^{N-1}\);
the anti-diagonal entries are all the scalar
\(c=\phi(u^{N-1}y^{r-1})\). It is nonzero by the generic
isomorphism. Hence \(\ell_x=r\,\operatorname{ord}_t c\).

The span \(M\) of \(u^iy^j\) (\(0\le i<N,\ 0\le j<r\)) is
a full-rank sublattice of \(B\): the same successive
\(u\)-power quotients over \(K\) are generated by these
powers of \(y\), of dimension \(r\) each.
Order the monomials lexicographically by \((i,j)\).
The Gram matrix of \(\phi\) on \(M\) vanishes beyond the
anti-diagonal, since \(u^N=0\) and
\(u^{N-1}y^r=0\); the anti-diagonal consists of \(c\).
Its determinant valuation is \(m\,\operatorname{ord}_t c\).
Relative to a basis of \(B\), the restricted Gram determinant
is multiplied by the square of the determinant of the lattice
inclusion. Thus
\[
 2\operatorname{length}_R(B/M)
 =m\,\operatorname{ord}_t c=N\ell_x.
\]
These identities give both divisibilities in (5). Only for
interior points does this calculation directly measure the
separated family; the endpoint fibers of that family may
have different local algebras after rescaling. The precise
per-end rescaling identity for horizontal ends is treated
separately in
[the horizontal residual comparison](horizontal_end_rescaling.md#exact-rescaling-of-one-horizontal-end).

## A boundary control passing the radical and quadric tests

The preceding necessities are not sufficient for sole support,
and the radical test plus the quadric set-theoretic test by
themselves do not force it. For even \(n\ge8\), set
\(A=z^2y-x^3,\ B=y^3-xw^2\), now using \(B\) for a cubic, and
consider the degree-\(n\) pair
\[
 \begin{aligned}
 F&=zx^{n-6}QA+(zw)^{n/2-1}Q+y^{n-3}B,\\
 G&=x^{n-3}A+y^{n-4}wB .
 \end{aligned}
\]
Here the weights of \(F\) are \(n+1,2n,3n\) and of \(G\)
are \(n,3n+1\). The extreme gcds are \(x^{n-6}A\) and
\(y^{n-4}B\), neither divisible by \(Q\).
The residual pairs are \((zQ,x^3)\) and \((y,w)\);
their common zero loci already lie in the respective gcd
divisors, giving both radical equalities.
The cubics' common mark candidates on the torus are
\(U=1,V=\pm1\); the middle coefficient of \(F\) removes the
negative sign in the constant coefficient zero set.
This last observation does not exclude residual solutions
moving with \(\tau\).

On \(Q\) the cubics are \(c^2H,e^2H\). After dividing the
restrictions by \(H\) the residual sections are
\[
 s^{n-3}e^{n-1},\qquad
 t^{n-3}c^{n-1}+s^{n-4}te^{n-1}.
\]
They have common zeros precisely at the two endpoints:
if \(s=0\) then the second requires \(c=0\); if \(e=0\)
it requires \(t=0\). In particular \(V(F,G)\cap Q\) has
set-theoretic support \(C\). Neither equation is divisible by
\(Q\), by these restrictions. If they had a common surface
factor of positive ordinary degree \(d'\), its nonzero
restriction to \(Q\) would cut a diagonal divisor \((d',d')\)
supported on \(C\), impossible since \(C\) has type \((3,1)\).
Thus the pair is proper.

If its support were the singleton, it would have \(r=1\) from
the quadric restrictions, hence one generic block and the jump
test above. However the normalized rows on the test line,
after dividing by \(\eta-1\) and evaluating at \(1\), are
\(\tau^{2n-1}\) and \(1+\tau^{2n+1}\), homogenized to degrees
\(2n-1,2n+1\) respectively (the actual weight spans).
These binary forms have no common zero, including at the ends.
The extra support can also be seen directly: at \([1:1:u:1]\)
one has
\[
 F=uG,\qquad
 G=(u-1)\,[1+u^{n-4}(u^2+u+1)].
\]
The bracket has positive degree, constant term \(1\), and
value \(4\) at \(1\), hence a root other than \(0,1\). This
gives a point off \(C\), hence an extra curve by purity.
The example is explicitly a proper pair with residual support,
not a singleton.

The remaining question is whether both ends can be horizontal
in an actual singleton when its required jumps do occur. The
fixed-factor bound and Jordan test use the separated endpoint
algebras, whereas the local divisibility concerns the actual
projective quadric-section lengths. No bound identifying
these with the two endpoint partitions, or excluding the case
of a long single block with an interior common zero, follows
from these arguments.

The [linked horizontal quadric trace comparison](horizontal_quadric_trace_lattices.md) retains the actual two endpoint ideal lattices and torsion-residual extension, with normal jet ranks from the same coefficient intervals. It does not imply that one extreme must be vertical.
