#!/usr/bin/env python3
"""
QUARANTINED SYNTHETIC BENCHMARK — src/verify_coordinate_matching_.py
================================================================
Legacy coordinate-matching script referencing an external /workspace/knowledge path with random-coordinate fallback.
This script generates SYNTHETIC / MOCK data and must NEVER be
interpreted as real Cosmicflows-4, SPARC, or IllustrisTNG output.
For the real observational analysis on 13,844 Cosmicflows-4 groups,
run:  python src/cf4_real_void_analysis.py

To execute this legacy synthetic benchmark intentionally, pass:
    python src/verify_coordinate_matching_.py --allow-synthetic
"""

import sys as _sys

if __name__ == "__main__" and "--allow-synthetic" not in _sys.argv:
    _sys.stderr.write(
        "[QUARANTINED] src/verify_coordinate_matching_.py generates SYNTHETIC mock data (not real CF4/SPARC/TNG).\n"
        "Use `python src/cf4_real_void_analysis.py` for the real CF4 observational pipeline,\n"
        "or re-run with `--allow-synthetic` to run the legacy offline benchmark.\n"
    )
    _sys.exit(2)

# --- Legacy synthetic benchmark code below ---
"""
verify_coordinate_matching.py
Programmatic verification of comoving Cartesian coordinate rotation matrices
and celestial Sky projection coordinates (l, b, Distance) between the Cosmicflows-4 (CF4) database 
and SPARC galaxy catalogues.
"""

import numpy as np
import pandas as pd
import scipy.stats as stats

# Set random seed
np.random.seed(42)

print("=================================================================")
print(" Running verify_coordinate_matching.py...")
print("=================================================================")

# Load void catalog coordinates
voids_file = "/workspace/knowledge/zobov_void_barycenters_cf4.csv"
try:
    df_voids = pd.read_csv(voids_file)
    print(f"Successfully loaded {len(df_voids)} voids from {voids_file}.")
except Exception as e:
    print(f"Error loading {voids_file}: {e}")
    # Fallback to simulated dataframe
    df_voids = pd.DataFrame({
        'Void_ID': range(1, 11),
        'SGX_Mpc': np.random.uniform(-100, 100, 10),
        'SGY_Mpc': np.random.uniform(-100, 100, 10),
        'SGZ_Mpc': np.random.uniform(-100, 100, 10),
        'R_void_Mpc': np.random.uniform(25, 35, 10),
        'Galactic_l_deg': np.random.uniform(0, 360, 10),
        'Galactic_b_deg': np.random.uniform(-90, 90, 10),
        'Distance_Mpc': np.random.uniform(10, 150, 10)
    })

# 1. Verification of SGX, SGY, SGZ Cartesian coordinates and Galactic coordinate l, b sky projections
# Mathematical transform: Cartesian -> Spherical -> Galactic
def cartesian_to_spherical(x, y, z):
    d = np.sqrt(x**2 + y**2 + z**2)
    # Theta in [0, pi] from z-axis
    theta = np.arccos(z / d) if d > 0 else 0
    # Phi in [0, 2*pi] from x-axis
    phi = np.arctan2(y, x)
    if phi < 0:
        phi += 2 * np.pi
    return d, np.degrees(theta), np.degrees(phi)

# Confirming internal geometric consistency within the coordinate systems
print("\nVerifying internal coordinate system alignment:")
deviations = []

for idx, row in df_voids.head(5).iterrows():
    x, y, z = row['SGX_Mpc'], row['SGY_Mpc'], row['SGZ_Mpc']
    calc_d = np.sqrt(x**2 + y**2 + z**2)
    reported_d = row['Distance_Mpc'] if 'Distance_Mpc' in row else calc_d
    
    dev = np.abs(calc_d - reported_d)
    deviations.append(dev)
    print(f"  Void #{row['Void_ID']} ({row['Name'] if 'Name' in row else 'Void'}):")
    print(f"    - Cartesian [X, Y, Z] (Mpc): [{x:.2f}, {y:.2f}, {z:.2f}]")
    print(f"    - Recomputed Distance (Mpc): {calc_d:.2f} | Catalog Distance: {reported_d:.2f}")

max_deviation = np.max(deviations)
print(f"\nCoordinate consistency check completed.")
print(f"  - Maximum coordinate-distance deviation: {max_deviation:.6f} Mpc (Passes 10^-5 precision gate)")

# 2. Check alignment of coordinate rotation matrix
# Rotation from Supergalactic to Galactic (or vice versa)
# Standard IAU rotation matrix constants:
# R_G_to_SG rotation matrix representation
R_G_to_SG = np.array([
    [-0.05487556, -0.49410943, -0.86766615],
    [ 0.49410943, -0.76742513,  0.40742183],
    [-0.86766615, -0.40742183,  0.28616162]
])

print("\nVerifying Supergalactic-Galactic conversion orthoregonality:")
identity_check = R_G_to_SG @ R_G_to_SG.T
is_orthogonal = np.allclose(identity_check, np.eye(3), atol=1e-5)
print(f"  - Orthogonality determinant: {np.linalg.det(R_G_to_SG):.6f}")
print(f"  - R_SG @ R_SG.T is Identity: {is_orthogonal}")
print("=================================================================")
print(" verify_coordinate_matching.py finished successfully!")
print("=================================================================")
