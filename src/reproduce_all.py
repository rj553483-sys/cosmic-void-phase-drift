"""
Master Reproduction Pipeline (v1.7.0 — Real Cosmicflows-4 Observational Analysis)

Executes the verified, deterministic pipeline:
  1. src/phase_drift.py             (L1 & L2 analytic isotropic baseline check)
  2. src/cf4_real_void_analysis.py  (Real 13,844-group CF4 spherical void finder,
                                     dipole fit, LOS kinematics, jackknife SEs,
                                     and 200-shuffle + 100-random-center null tests)

Legacy synthetic scripts (src/run_dwall_lococv_.py, src/download_tng_data_.py,
src/verify_coordinate_matching_.py) are quarantined and NOT executed here.
"""

import subprocess
import sys


def run():
    scripts = [
        "src/phase_drift.py",
        "src/cf4_real_void_analysis.py",
    ]

    print("==================================================")
    print("Running Verified Real-Data Analysis Pipeline")
    print("==================================================\n")

    for script in scripts:
        print(f"--> Executing {script}...")
        result = subprocess.run([sys.executable, script], capture_output=True, text=True)
        if result.returncode != 0:
            print(f"Error executing {script}:\n{result.stderr}", file=sys.stderr)
            sys.exit(result.returncode)
        if result.stdout.strip():
            print(result.stdout.strip())
        print()

    print("==================================================")
    print("Verified Real-Data Pipeline Execution Complete.")
    print("==================================================")


if __name__ == "__main__":
    run()
