# Exact calculations and their scope

These are the finite parts of the [investigation](../index.md). Each linked proof derives its input space. All mathematical deductions are provisional. The five groups were replayed from clean copies with Python 3.15.3, SymPy 1.14.0, Macaulay2 1.26.11, a C compiler, a C++17 compiler, GMP, FLINT and NTL. Keep assertions enabled. The executable name for Macaulay2 is `M2`.

From this directory, run all five groups with the following command.

```sh
python3 -B run.py
```

For individual groups use `python3 -B run.py small ancestor` or any subset of `small linear constant five ancestor`. The [runner](run.py) copies the support into a temporary directory before generating the module programs, polynomial matrices and executables. On systems where the libraries are under `/opt/homebrew`, set the following search paths first.

```sh
export CPPFLAGS=-I/opt/homebrew/include
export LDFLAGS=-L/opt/homebrew/lib
```

## Small identities

* [chow.m2](chow.m2) checks the identities in the [nonreduced family](../proofs/families.tex) over the rational coefficient ring with four nilpotent parameters. It verifies the fourth-power containment, the untilted products and the nonzero tilted product. The free basis and the link to the Chow morphism are proved in the text.
* [flags.py](flags.py) builds the two nine-column determinants from the monomial costs in [the boundary proof](../proofs/biliaison.tex). The gcds are \(a^2,1,1\) over the rationals and modulo seventeen. It also verifies five coefficient identities used there and in [the matched-end analysis](../proofs/corrections.md). The lower bound thirteen does not use this test.

## Linear first direction

Assume the [singleton sextic hypotheses](../proofs/sextic.tex) with first line \(\mathcal O_{\mathbf P^1}(-6)\). The pure triple and the actual CI dualizing functional determine the test.

1. [Primitive triple](linear/primitive.md) and [primitive_gaps.py](linear/primitive_gaps.py) treat the three earlier primitive orbits. The rational case has 32 independent rows. In the conjugate cases 31 rows and a nonzero determinant coefficient of the remaining trace vector exclude the required rank-one square. The nonzero coefficient modulo 1009 is 663.
2. [Defective triples](linear/defects.md) gives the pole conditions and source of [defects.py](linear/defects.py) and [end1.py](linear/end1.py). The open tests have 21, 13 or 5 columns. Nonzero minors after reduction certify the indicated characteristic-zero exclusions on opens. They give **no universal exclusion in defect degrees two and three**.
3. In degree one the endpoint orbits, [exceptional cubic](linear/exceptional.md) with its [expansion](linear/exceptional.py), and [interior parameter calculation](linear/one.md) are separate. The [NTL program](linear/one.cpp) computes two degree-766 reduced norms with gcd \((x-1)^6\). At \(x=1\) a weight-five test gives a 21-column pivot product \(581\bmod 1009\). The parameter coverage and identification of the necessary trace equations still need a completed independent review.

## Constant first direction

Use the same singleton hypotheses with first line \(\mathcal O_{\mathbf P^1}(-7)\). Here \(A=D_2\), \(B=D_3\), \(T=D_4\). The degree in the file descriptions below refers to \(A\).

* [Forced zeros in degrees two and three](constant/low.md) identifies a particular cubic and quartic. The [degree-three socle residue](constant/three.md) works on the original CI. [three.py](constant/three.py) checks the substitutions for the quartic, reversal and overlap. The pole regularity is a separate part of the proof.
* [A member of order two](constant/mixed.md) has its own ruling argument in degree four. Its hypotheses are stronger than the general degree-four case.
* [Lower gluing equations](constant/density.md) and [density_check.py](constant/density_check.py) give specializations and a separate cubic calculation. The [axis proof](constant/axis.md) with [axis_check.py](constant/axis_check.py) retains endpoint multiplicities, including degree-five cases.
* [Fifth coefficient](constant/gluing.md) and [verify_gluing.py](constant/verify_gluing.py) cover the proposed degree-three and degree-four gluing exclusions. The Macaulay2 module calculations are over the rationals except the stated full-rank check modulo 101. The surviving quartic matrices have rank 34, which supplies a nonzero equation in a 35-dimensional source. The geometric coverage of the mixed degree-four cases requires further independent review.

## Five second-layer defects

The separate `five` group follows [the mixed constant degree-five proof](constant/mixed5.md). It uses the local congruences and all cases \(r=0,1,2\) for excess poles, including coincident roots. [chart.py](constant/five/chart.py) and [core.py](constant/five/core.py) construct the transition and obstruction polynomials. [zero.py](constant/five/zero.py) uses rational ideals, [one.py](constant/five/one.py) calls [det.c](constant/five/det.c) for univariate determinant gcds before specializing the original equations, and [two.py](constant/five/two.py) checks the two resultant cases. [quintic.py](constant/five/quintic.py) substitutes the remaining quintic into the actual graph through order five. The contradiction uses the subsequent negative layer degrees. No generic sampling argument can replace those specialization steps.

## Two fixed targets

The [two-chart argument](ancestor/proof.md) takes the scope and finite reduction from [STCI-R-0071](../../../results/quartic_ancestor_direction_reduction.md). [cech.py](ancestor/cech.py) recovers the 30-dimensional moment space, the rank-29 top projection and the ten necessary multiplication rows. It verifies four endpoint charts, the exceptional line including its special point and a saturated module membership over \(\mathbf Q[b,c]\) on the remaining open. The statement concerns only the two named degree-minus-three targets, ancestors of degree minus seven and degree-four multipliers.
