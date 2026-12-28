#!/bin/sh
# Run one group in a fresh temporary directory and keep its output there.
set -eu
root=$(CDPATH='' cd "$(dirname "$0")" && pwd)
group=${1:-general}
case "$group" in
    general|sextics|moving|large) ;;
    *) echo "Choose general, sextics, moving or large" >&2; exit 2 ;;
esac
python=$(command -v "${PYTHON:-python3}")
prefix=${FLINT_ROOT:-/opt/homebrew}
work=$(mktemp -d "${TMPDIR:-/tmp}/stci-$group.XXXXXXXX")
echo "Working directory $work"
cd "$work"
export HOME="$work" TMPDIR="$work"
run_python() {
    echo "Running $1"
    "$python" -B "$1"
}
case "$group" in
    general)
        cp -R "$root/review" "$root/polars" "$root/exceptional" .
        for s in polars/*.py exceptional/*.py \
                 review/all-scrolls/*.py review/contacts/*.py review/further/*.py \
                 review/indices/*.py review/meromorphic/*.py review/mixed/*.py \
                 review/more/*.py review/polar/*.py review/ruled/*.py review/strict/*.py
        do
            echo "$s"
            (cd "$(dirname "$s")" && run_python "$(basename "$s")")
        done
        ;;
    sextics)
        cp -R "$root/sextics/large-check" graph
        cp "$root"/review/sextic/*.py graph/
        cp -R "$root/sextics/weights" weights
        (
            cd graph
            for s in transitions determinant constant mixed profiles independent
            do
                run_python "$s.py"
            done
            for name in p q
            do
                cmp "jet_$name.txt" "$root/sextics/jet_$name.txt"
            done
            for f in system_*.m2 ind_*.m2 mixed.m2
            do
                echo "$f"
                M2 --script "$f"
            done
        )
        cd weights
        for s in mixed_endpoint mixed_rigidity axis_endpoint fixed_direction
        do
            run_python "$s.py"
        done
        ;;
    moving)
        cp -R "$root/sextics/moving" "$root/sextics/weights" .
        (
            cd moving
            for s in weights compress quick
            do
                run_python "$s.py"
            done
            for f in det cones
            do
                clang++ -std=c++17 -O2 "$f.cpp" -o "$f"
                "./$f" > "$f.out"
                cut -d' ' -f1 "$f.out"
            done
            cd charts
            for f in cone moving
            do
                clang++ -std=c++17 -O2 -I"$prefix/include" -L"$prefix/lib" "$f.cpp" -lflint -o "$f"
            done
            for m in cone1 cone3 cone3ex endpoint vzero
            do
                ./cone "$m"
            done
            run_python cone.py
        )
        cd weights
        for s in infinity_lift hull_boundary boundary_square
        do
            run_python "$s.py"
        done
        ;;
    large)
        cp -R "$root/sextics/large-check" replay
        cp "$root"/review/large/*.py "$root/review/large/fast_rank.sh" .
        (cd replay && sh replay.sh "$python" "$prefix")
        for s in check_data check_geometry independent_rank
        do
            run_python "$s.py"
        done
        sh fast_rank.sh
        ;;
esac
echo "Finished $group in $work"
