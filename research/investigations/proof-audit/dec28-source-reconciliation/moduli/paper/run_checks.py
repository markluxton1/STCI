"""Run the package's deterministic exact regression checks."""
import subprocess
import sys
from pathlib import Path

SCRIPTS = ('cycle_test','section_test','verify_controls','carrier_test','pair_test',
           'test_additional','fourth','chart_check','sextic_jets','sextic_profiles')

if __name__ == "__main__":
    for name in SCRIPTS:
        print(f"\n--- {name}.py ---", flush=True)
        subprocess.run([sys.executable, '-B', name+'.py'], check=True,
                       cwd=Path(__file__).resolve().parent)
    print("\nAll checks passed.")
