#!/bin/sh
set -eu
export HOME="$PWD" TMPDIR="$PWD"
for name in a51-rank m51-rank fit43
do
    echo "Testing $name"
    if [ "$name" = fit43 ]; then
        sed 's/^L=K+ideal((gens E)%K)$/L=radical(K+ideal((gens E)%K))/' raw-fit43.m2 > fast-fit43.m2
        M2 --script fast-fit43.m2
    else
        M2 --script "raw-$name.m2"
    fi
done
