"""Run any or all exact checks in a disposable copy.

Usage: python3 -B run.py [small|linear|constant|five|ancestor ...]
Requires Python with SymPy. For all groups also install M2, NTL, FLINT, GMP
and C/C++ compilers. Set CPPFLAGS and LDFLAGS for nonstandard installations.
"""
import argparse
import os
from pathlib import Path
import shlex
import shutil
import subprocess
import sys
import tempfile

GROUPS = ("small", "linear", "constant", "five", "ancestor")


def replay(group, root):
    def run(*args):
        print("+", shlex.join(args), flush=True)
        subprocess.run(args, cwd=work, check=True)

    def python(*names):
        for name in names:
            run(sys.executable, "-B", name + ".py")

    def build(compiler, default, source, library, output, *options):
        run(*shlex.split(os.environ.get(compiler, default)), *options, "-O2",
            *shlex.split(os.environ.get("CPPFLAGS", "")), source,
            *shlex.split(os.environ.get("LDFLAGS", "")), library, "-lgmp", "-o", output)

    print("Group", group, flush=True)
    if group == "small":
        work = root
        run("M2", "--script", "chow.m2")
        python("flags")
    if group == "linear":
        work = root / "linear"
        python("primitive_gaps", "defects", "exceptional", "end1")
        build("CXX", "c++", "one.cpp", "-lntl", "one", "-std=c++17")
        run("./one")
    if group == "constant":
        work = root / "constant"
        python("three", "axis_check", "density_check", "verify_gluing")
    if group == "five":
        work = root / "constant" / "five"
        build("CC", "cc", "det.c", "-lflint", "det")
        python("zero", "one", "two", "quintic")
    if group == "ancestor":
        work = root / "ancestor"
        python("cech")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("groups", nargs="*", metavar="GROUP")
    args = parser.parse_args()
    if set(args.groups).difference(GROUPS):
        parser.error("Available groups are " + ", ".join(GROUPS))
    if not __debug__ or os.getenv("PYTHONOPTIMIZE"):
        parser.error("Run without optimization to retain assertions")
    with tempfile.TemporaryDirectory(prefix="stci-exact-") as tmp:
        root = Path(tmp) / "checks"
        shutil.copytree(Path(__file__).parent, root)
        for group in args.groups or GROUPS:
            replay(group, root)
