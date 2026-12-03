# Mate realization as the quintic carrier varies

Two integral quintics in the same pencil contain the same two translated
quartics and admit reversed weight assignments. Their
mate classifications force all fixed-degree realizations in the
pencil onto finite parameter sets. The comparison takes place in
the space of actual equation restrictions on each carrier.

## A closed locus for a fixed cycle

Let \(S_e=k[z,x,y,w]_e\), with \(S_e=0\) for \(e<0\), and let
\(U\subseteq\mathbf P(S_a)\) be the open space of geometrically integral
degree-\(a\) surfaces. Fix a positive mate degree \(d\) and a cycle
\(Z\) of degree \(ad\). The equation line on \(U\) gives a bundle map
\[
 S_{d-a}\otimes\mathcal O_U(-1)\longrightarrow S_d\otimes\mathcal O_U.
\]
The map is multiplication by the carrier equation. It is injective on
each fiber and has locally free cokernel with fiber \(S_d/G S_{d-a}\)
at \([G]\). The projective bundle of lines in this cokernel parametrizes
nonzero mate restrictions up to scalar and is proper over \(U\).
Every restriction represented there gives a proper pair because the
carrier is integral.

The line resultant gives a morphism from this bundle to the projective
space of Chow forms. Locally choose a representative \(T\) of the
restriction. Adding a multiple of \(G\) leaves the resultant on each
line unchanged, and rescaling either equation rescales that resultant.
The resultant is a nonzero Chow form for a proper pair, so the projective
maps glue. The inverse image of \([\operatorname{Ch}_Z]\) is closed,
and its image under the proper bundle projection is closed in \(U\).
Its geometric points are exactly the integral carriers admitting a
degree-\(d\) mate with full cycle \(Z\). [The line resultant for a
proper pair](../equations/global_equations_and_constructions.md#p-033-the-global-chow-resultant-certificate)

The same closedness holds after pulling back to a family of integral
carriers. If one member excludes a specified cycle in degree \(d\),
the corresponding locus is proper in an irreducible base.

## Two opposite realizations in one pencil

Work over an algebraically closed field of characteristic zero. In the
notation of the explicit quartic–quintic example, vary the quintic as
\[
 G_\kappa=(x^2+\kappa yw)H_U+(y^2+zx)H_h.
\]
The only translated quartics on every \(G_\kappa\) are \(C_+\) and
\(C_-\). Indeed the extreme coefficients on a translate with local
parameters \(U,V\) are \(U-1\) and \(U^2(U^3-V^2)\), independent of
\(\kappa\). The integral-carrier open in the affine parameter line
contains \(\kappa=1\) and \(\kappa=-1\). They are exchanged by
\(w\mapsto-w\), which interchanges \(C_+\) and \(C_-\).

In degree \(d=4j\), the first carrier admits only the weighted cycle
\(3j[C_+]+2j[C_-]\), and the second admits only
\(2j[C_+]+3j[C_-]\). Each cycle is attained on its carrier. This is the
fixed-carrier theorem from the Picard group of its actual plane cubic.
[The mate classification on \(G_1\)](quintic_mate_plane_cubic.md#consequence-for-the-entire-mate-system)

For degree \(d\), any entire translated mate would have a cycle
\(r[C_+]+s[C_-]\) with \(4(r+s)=5d\), so there are finitely many
candidate weight vectors. The two distinguished carriers exclude
each candidate on at least one fiber. Thus for each candidate the
closed locus in the integral-carrier open is proper, hence finite.
The parameters outside that open also form a finite set. It follows
that in every fixed degree only finitely many values of \(\kappa\)
can give a proper mate with entire translated cycle. The same argument
gives proper closed fixed-weight loci on any irreducible family of
integral carriers containing these two distinguished members.

The family and the two marked quartics are defined over \(\mathbb Q\).
For each degree the finite possible exception set is contained in a
finite closed subset of the parameter line over \(\mathbb Q\). Thus
every parameter transcendental over \(\mathbb Q\) has no entire translated
mate in any degree. This applies to the geometric generic quintic,
including mates defined after an algebraic extension of its coefficient
field. The conclusion concerns entire translated support; intersections
with further residual curves are outside its hypotheses.

## Varying the quintic generator of the same complete intersection

A second family has the same two available curves and carries an actual
mate on every member. For a linear form \(L\), let \(S_L=V(G+LF)\).
The pair with \(F\) defines the original ideal and has weights \((3,2)\).
Every \(S_L\) is integral. A proper factor of its quintic would cut the
integral quartic \(F\) in an entire translated cycle, whereas all such
mate degrees on \(F\) are divisible by five.
[Fixed-quartic mate theorem](../../results/quartic_quintic_nonzero_first_moment.md#all-mate-degrees-on-this-quartic)

The only translates on \(S_L\) are \(C_+,C_-\). On a translate
\([1:\xi:U\xi^3:V\xi^4]\) the powers in \(G\) are multiples
of five. Those in \(F\) are \(3,8,13\), and \(L\) has powers in
\(\{0,1,3,4\}\). Thus \(LF\) contributes no power divisible by five,
and containment forces \(G\) to vanish on the translate.

The surfaces are regular generically along both curves for every \(L\).
Indeed on \(C_\varepsilon\) let \(\ell=L(1,\xi,\xi^3,\varepsilon\xi^4)\).
Using the [identity for \(xF\)](../../results/quartic_quintic_nonzero_first_moment.md#proof)
in the independent normal parameters \(H_U,H_h\), the first normal
coefficient of \(G+LF\) at \(H_U\) is
\[
     \xi^2(1+\varepsilon\xi^5)+(1-\xi^5)\ell .
\]
Its terms of degree two modulo five survive. The corresponding
codimension-one local rings on \(S_L\) are discrete valuation rings.

Every fixed-weight locus off the ray \(j(3,2)\) is closed in this
affine four-space and misses \(L=0\) by the fixed-quintic theorem.
Consequently on the geometric generic member all entire translated mates
have weights \((3j,2j)\) and degree \(4j\). On *every* member a mate
with these weights restricts to \(cF^j\), by the same codimension-one
comparison and \(S_2\) extension. For each degree the extra weights can
occur only on a proper closed subset. Whether any such subset is nonempty is unknown.

This family gives a precise connection to a singleton. On any member, a
second mate with weights \((r,s)\) off that ray, including a weight
zero, yields mates supported solely on each of \(C_+, C_-\). The
lattice generated by \((3,2),(r,s)\) contains positive multiples of
both coordinate vectors when \(3s-2r\ne0\). Every such vector comes
from a homogeneous mate by [section division on an integral carrier
regular at the marked curves](fixed_surface_restriction_lifts.md#comparing-multiplicities-on-one-fixed-carrier).
Conversely, a sole-supported mate is already a vector off the ray.
The open question is whether any special \(L\) admits that second
weight direction. The two original generators already account for all
mates at \(L=0\).

The plane pencil itself explains where a new calculation would begin.
Write \(\ell_0=L(z,0,0,w)\). Since \(F(z,0,0,w)=-z^2w^2\), the
generic plane \(y=\tau x\) has fixed-line multiplicity zero on
\(G+LF\) if \(\ell_0\ne0\). If \(0\ne L\in\langle x,y\rangle\),
its restriction is a nonzero multiple of \(x\) over \(k(\tau)\),
so the fixed line has multiplicity one. At \(L=0\) it has multiplicity
two. Thus the three residual plane degrees are five, four and three,
respectively. On a special carrier, the
[marked divisor relation](actual_pair_to_chow_transfers.md#the-generic-plane-through-the-two-endpoints)
has to be read on its own residual curve.
