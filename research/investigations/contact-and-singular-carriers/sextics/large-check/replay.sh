#!/bin/sh
# Run from a working copy of this directory. Generated files are written here.
set -eu
export HOME="$PWD" TMPDIR="$PWD"
PYTHON_BIN="$1"
FLINT_ROOT="$2"
clang -O2 -I"$FLINT_ROOT/include" -L"$FLINT_ROOT/lib" bires.c -lflint -o bires
clang -O2 -I"$FLINT_ROOT/include" -L"$FLINT_ROOT/lib" polydeg.c -lflint -o polydeg
"$PYTHON_BIN" -B constant.py
"$PYTHON_BIN" -B nonexcess.py
"$PYTHON_BIN" -B clean43.py
"$PYTHON_BIN" -B bires.py
./bires < bires.dat > bires.out
"$PYTHON_BIN" -B -c 'from bires import *;print(s.factor(read()))'
"$PYTHON_BIN" -B curves.py
"$PYTHON_BIN" -B fit43.py
"$PYTHON_BIN" -B p1.py
"$PYTHON_BIN" -B shortp1.py
"$PYTHON_BIN" -B m5p1.py
"$PYTHON_BIN" -B triple5.py
./polydeg <triple5.dat >triple5.gcd
"$PYTHON_BIN" -B triplecheck.py
for f in a51-rank m51-rank a5-p1-0 a5-p1-1 excess4 triplecheck fit43
do
    echo "== $f =="
    M2 --script "$f.m2"
done
