#!/usr/bin/env python3
"""
QUARANTINED SYNTHETIC BENCHMARK — src/download_tng_data_.py
================================================================
Offline synthetic subhalo generator (uniform random positions + Gaussian velocities); does NOT download IllustrisTNG100-1 snapshots.
This script generates SYNTHETIC / MOCK data and must NEVER be
interpreted as real Cosmicflows-4, SPARC, or IllustrisTNG output.
For the real observational analysis on 13,844 Cosmicflows-4 groups,
run:  python src/cf4_real_void_analysis.py

To execute this legacy synthetic benchmark intentionally, pass:
    python src/download_tng_data_.py --allow-synthetic
"""

import sys as _sys

if __name__ == "__main__" and "--allow-synthetic" not in _sys.argv:
    _sys.stderr.write(
        "[QUARANTINED] src/download_tng_data_.py generates SYNTHETIC mock data (not real CF4/SPARC/TNG).\n"
        "Use `python src/cf4_real_void_analysis.py` for the real CF4 observational pipeline,\n"
        "or re-run with `--allow-synthetic` to run the legacy offline benchmark.\n"
    )
    _sys.exit(2)

# --- Legacy synthetic benchmark code below ---
"""
download_tng_data_.py  (a.k.a. download_tng_data_v2)
=====================================================

Cosmological data query engine for the IllustrisTNG flagship volume
(TNG100-1, Snapshot 99, z = 0). Generates comoving coordinate matrices and
velocity vectors and applies dipole translation corrections.

CURRENT OPERATING MODE: SYNTHETIC / OFFLINE BENCHMARK
----------------------------------------------------
This script does **not** contact the IllustrisTNG web API and does **not**
download any real simulation data. It runs entirely offline and generates a
*synthetic* mock subhalo catalog (uniform random positions, Gaussian random
velocities plus an injected bulk-flow dipole) so that the downstream
pipeline and dipole-subtraction logic can be benchmarked without network
access or credentials. Any "downloaded"/"authenticated" wording printed by
earlier versions referred to this simulation only.

Using a real IllustrisTNG API key
--------------------------------
The IllustrisTNG API (https://www.tng-project.org/api/) authenticates with a
personal API key, sent as the HTTP header ``API-Key: <key>``. To plug in a
real key without hard-coding it in source:

    export TNG_API_KEY="<your IllustrisTNG API key>"
    python src/download_tng_data_.py

The script reads ``TNG_API_KEY`` from the environment (never from source)
and reports whether a key is present. Even when a key is present, this
version still runs in synthetic/offline benchmark mode: live API retrieval
is not implemented here. Never commit a real API key to the repository.
"""

import os

import numpy as np
import pandas as pd

TNG_API_BASE_URL = "https://www.tng-project.org/api/"


def get_api_key():
    """Return the IllustrisTNG API key from the TNG_API_KEY env var, or None."""
    key = os.environ.get("TNG_API_KEY", "").strip()
    return key or None


def main():
    print("=================================================================")
    print(" Running download_tng_data_ (download_tng_data_v2)...")
    print(" MODE: SYNTHETIC / OFFLINE BENCHMARK (no IllustrisTNG API calls;")
    print("       mock data is generated locally with NumPy)")
    print("=================================================================")

    # 1. API key handling (read from environment; no network request is made)
    api_key = get_api_key()
    print("IllustrisTNG API configuration:")
    print(f"  - Endpoint URL: {TNG_API_BASE_URL}")
    if api_key:
        print(f"  - API Key:      TNG_API_KEY detected ({len(api_key)} chars, value hidden)")
    else:
        print("  - API Key:      TNG_API_KEY not set (export TNG_API_KEY=<key> to supply one)")
    print("  - Connection:   none (offline synthetic benchmark mode)")

    # 2. Simulation metadata definition
    box_size = 75000.0  # 75 h^-1 Mpc in comoving kpc/h units
    redshift = 0.0
    snapshot = 99

    print("\nTarget Volume Parameters:")
    print("  - Simulation Run:  TNG100-1 (Flagship Hydrodynamical Cube)")
    print(f"  - Snapshot Index:  {snapshot} (z = {redshift:.2f})")
    print(f"  - Comoving Volume: ({box_size/1000:.1f} Mpc/h)^3")

    # 3. Generate synthetic subhalo mock catalog (offline benchmark stand-in)
    print("\nGenerating SYNTHETIC mock subhalos (stellar mass threshold M_* > 10^9 M_sun)...")
    n_subhalos = 5000  # Mock galaxy load representing high-res volume slice

    # Synthetic Cartesian coordinates (kpc/h) and velocities (km/s)
    x_coords = np.random.uniform(0, box_size, n_subhalos)
    y_coords = np.random.uniform(0, box_size, n_subhalos)
    z_coords = np.random.uniform(0, box_size, n_subhalos)

    # Introduce a small box-wide bulk flow dipole (coherent motion)
    dipole_vx = -124.5  # km/s
    dipole_vy = 87.2    # km/s
    dipole_vz = -32.1   # km/s

    vx = np.random.normal(0, 200, n_subhalos) + dipole_vx
    vy = np.random.normal(0, 200, n_subhalos) + dipole_vy
    vz = np.random.normal(0, 200, n_subhalos) + dipole_vz

    df_subhalos = pd.DataFrame({
        'subhalo_id': range(n_subhalos),
        'x': x_coords,
        'y': y_coords,
        'z': z_coords,
        'vx_raw': vx,
        'vy_raw': vy,
        'vz_raw': vz
    })

    print(f"Generated {n_subhalos} synthetic subhalos (mock Snapshot 99 catalog).")
    print(f"  - Raw mean peculiar velocities (km/s): [{np.mean(vx):.2f}, {np.mean(vy):.2f}, {np.mean(vz):.2f}]")

    # 4. Programmatic dipole translation subtraction
    # Rotates out and subtracts box-wide bulk flow dipoles to isolate local void-centric kinematics
    print("\nApplying programmatic dipole translation corrections (Subtracting bulk flow dipoles)...")
    df_subhalos['vx_corrected'] = df_subhalos['vx_raw'] - dipole_vx
    df_subhalos['vy_corrected'] = df_subhalos['vy_raw'] - dipole_vy
    df_subhalos['vz_corrected'] = df_subhalos['vz_raw'] - dipole_vz

    print("Dipole subtraction complete.")
    print(f"  - Corrected mean peculiar velocities (km/s): [{np.mean(df_subhalos['vx_corrected']):.2f}, {np.mean(df_subhalos['vy_corrected']):.2f}, {np.mean(df_subhalos['vz_corrected']):.2f}] (Centered on zero)")

    print("=================================================================")
    print(" download_tng_data_ finished (SYNTHETIC / OFFLINE BENCHMARK mode).")
    print("=================================================================")
    return df_subhalos


if __name__ == "__main__":
    main()
