# Schemes on cycles of translated quartics

This folder accompanies the 25-page research note. The editable source is `STCI-moduli.tex`. To rebuild the PDF run `tectonic STCI-moduli.tex`. The Python checks are independent of TeX. The source links in the paper point to the project snapshot used for the arguments. All page numbers below refer to the PDF.

## Reproduce the computations

Tested with Python 3.12 and SymPy 1.14. The code uses exact arithmetic. Run these commands in the unpacked folder, with your preferred Python environment active.

```sh
python -m pip install -r requirements.txt
python run_checks.py
```

The transcript is in `check_results.txt`. Do not use Python's optimization flag for the tests because some checks are assertions. The examples do not require network access once SymPy is available.

## Start with the cycle

Use a list of distinct pairs of rational numbers with positive integer multiplicities. Each triple (u,v,n) represents n copies of [1,r,u r³,v r⁴]. The ambient coordinate order is z,x,y,w. Use exact rational numbers such as Rational(2,5), avoiding floating-point division.

```python
from sympy import Rational as Q
from cycle_test import exists, recover_support

positions = [(Q(2,5), Q(2,5)), (Q(3,2), -Q(5,4)), (4,-5)]
marks, F, G = recover_support(4, 4, positions)
print(marks)                  # multiplicities 2,1,1
print(F, G)                    # a basis of the recovered pencil
print(exists(4, 4, marks))    # True
other = [(*p,n) for p,n in zip(positions, (1,2,1))]
print(exists(4, 4, other, use_shortcut=False))    # False
```

- **cycle_test.py** implements page 23. The default route uses the uniqueness theorem when applicable. The general route constructs unknown equations through the reduced support, imposes the transverse rank minors and inverts the binary resultant. An ideal test decides geometric existence over the algebraic closure of the rationals. The return value of `exists` is a boolean. It does not promise generators defined over the rationals. The method `decision_system` returns the generic forms, variables and a one-pass iterator of polynomial equations. Even listing the minors can be impractical at larger multiplicities. The method `recover_support` accepts only unweighted positions in the range of guaranteed reconstruction, including reduced inputs.
- **pair_test.py** tests two supplied forms for the specified cycle, including singular transverse algebras. It computes rank over the rational function field.
- **carrier_test.py** fixes one form and finds a partner if possible. It requires that the given form be smooth generically along each marked curve. The rank test in the paper also applies to singular carriers.
- **section_test.py** reconstructs an ideal from entire embedded plane sections as on pages 11–12. The samples have distinct nonzero rational parameters, with at least max(b+1,a+b−3) samples for 2 ≤ a ≤ b. The module docstring specifies the input format.
- **verify_controls.py** and **test_additional.py** check the collision example, compatible and incompatible sections, shortened sample counts and further fixed pairs.

## The singleton sextic problem

- **fourth.py** and **chart_check.py** independently compute the class on page 20 by solving for sextics and by changing coordinates, respectively. The second algebraic case is computed over the quadratic field and covers both roots.
- **sextic_profiles.py** enumerates numerical bounds only. In `profiles.txt`, columns b2 through b6 are upper bounds for the conormal image defects. The columns fix and move use formulas (4) and (5), respectively. The final column combines the appropriate bounds as in the proof. A row is not a claim of realizability.
- **sextic_jets.py** checks a first quotient and supplied samples as on page 22. Its docstring gives a small example using the quadric. A returned pencil is certified by coprimality and generic contact. A rejection applies only to that trial. The script includes synthetic tests of the chart transitions and linear systems.

The paper works over an algebraically closed field of characteristic zero. The explicit examples and algorithms here use rational input. No exhaustive elimination for the unknown singleton sextic pencil has been performed. The project reductions on which the seven-dimensional upper bound depends are cited on page 25.
