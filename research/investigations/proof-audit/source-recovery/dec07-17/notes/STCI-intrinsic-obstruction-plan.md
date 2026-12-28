# Can global equations sustain the required contact?

**Scope.** Work in characteristic zero with the fixed rational quartic $C=[s^4:s^3t:st^3:t^4]$. Take any proper pair of surfaces through $C$ of degrees $a,b$ and exact normal orders $r,s$. No symmetry, smoothness of the carriers or choice of bidegree is assumed.

## Main conjecture and measurable target

Blow up $C$. Write $E$ for the exceptional divisor, $W$ for the scheme intersection of the strict transforms, and $J=I_E\mathcal O_W$. At the generic point of $C$ let $h_i$ be the total length over $k(C)$ of $J^i/J^{i+1}$ on the exceptional fiber, including residue degrees.

**Conjecture.** Global realizability of the two equations forces
$$
\sum_{i\ge0} h_i < ab/4-rs.
$$
This is the STCI question reformulated, with no claim of a new bound. The blow-up formula gives $m=rs+\sum h_i$ for transverse intersection length $m$. Bézout gives the weak inequality, with equality exactly at sole support. The research goal is to find a geometric reason for strictness that persists in arbitrary degrees.

## First lemma to prove

Let $D=W\cap E$. On the open set where $D$ is Cartier in $E$, write the strict equations locally as $f=HA+tB,\ g=HP+tR$, with $t=0$ defining $E$ and $H=0$ cutting $D$ on $E$. Here $A,P$ generate the unit ideal along $D$.

**Claim to verify globally on this open.** The zero scheme on $D$ of the determinant of the two conormal classes, locally $AR-PB$, is the support with scheme structure of the second layer $J/J^2$. Precisely, the layer is the restriction of $\mathcal O_E(-E)$ to that zero scheme. This formulation uses the embedded intersection and allows nonreduced $D$.

**Proof strategy.** Where $A$ is a unit, eliminate $H$ using $f$ and compute the annihilator of $t$ modulo $t^2$ using $Ag-Pf$. Repeat where $P$ is a unit. Identify the determinant ideal intrinsically via the conormal sequence for $D\subset E\subset X$, with $X$ the blow-up. Check agreement with the zeroth Fitting ideal over $\mathcal O_D$. At exceptional fibers where $D$ is not Cartier, retain the actual layer and measure the discrepancy before using any degree formula.

## Decision gates

1. **Intrinsic test.** Continue if the formula recovers $h_1$ with multiplicities and is unchanged by local generator and coordinate changes preserving $W,E$. Stop using a determinant alone if it detects only reduced support.
2. **Iteration test.** Seek a recurrence or inequality for the remaining layers from the actual two equations and their global lifting conditions. Test it against examples with identical initial data and different higher contact. If each step needs an unconstrained new coefficient, abandon that recurrence.
3. **Global test.** Require a bound on the sum or a necessary equality condition stronger than the known blow-up inequality $16(as+br)-7ab-28rs\le0$ on an infinite surviving family. Identify where characteristic zero enters. Reject any purported universal contradiction that also rules out known positive-characteristic examples.

**Stop rule.** After the first lemma, produce one arbitrary-degree comparison between successive layers and the image of global equations, or a counterexample to that comparison. Do not enumerate bidegrees, splitting types or moving-root degrees to compensate for a missing comparison.

## Prior results to use

[Generic contact](https://github.com/markluxton1/STCI/blob/main/research/arguments/residuals/generic_contact_depth.md) gives the local count. [Horizontal blow-ups](https://github.com/markluxton1/STCI/blob/main/research/arguments/residuals/horizontal_blowup_recursions.md) show why bundle data alone miss higher jets. [Global equation jets](https://github.com/markluxton1/STCI/blob/main/research/arguments/equations/global_equation_jets.md) supply the actual lifting maps. [Arithmetic controls](https://github.com/markluxton1/STCI/blob/main/research/arguments/arithmetic/positive_characteristic_constructions.md) test the characteristic boundary.
