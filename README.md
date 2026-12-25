# Kinematic Phase-Drift and Galaxy Structural Maturation in Cosmic Voids

## Scope & Limitations

> **(a) Claim tested:** whether the line-of-sight dispersion-tensor and SMI-gradient procedures behave consistently on the N = 10 local Cosmicflows-4 voids (a pilot/methodology audit) and on the real CF4 group catalog pipeline in `src/cf4_real_void_analysis.py`.  
> **(b) Not proven:** the N = 10 local sample is a pilot/methodology audit, not a population-level anisotropy detection; 3D phase-drift ΦD is scoped to IllustrisTNG mocks, and CF4 provides line-of-sight velocities only.  
> **(c) Would falsify it:** a larger, independently selected void sample whose LOS tensor ratios are consistent with the ΛCDM mock baseline, or a failure of the pipeline to reproduce `data/processed/void_kinematics_summary.csv`.  


[![Version](https://img.shields.io/badge/version-v1.7.1-1B365D.svg)](CHANGELOG.md)
[![Tests](https://img.shields.io/badge/pytest-33%2F33%20passing-009E73.svg)](tests/)
[![Python](https://img.shields.io/badge/python-3.10%2B-3776AB.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/license-Apache%202.0-4A5568.svg)](LICENSE)
[![CI](https://github.com/rj553483-sys/cosmic-void-phase-drift/actions/workflows/ci.yml/badge.svg)](https://github.com/rj553483-sys/cosmic-void-phase-drift/actions/workflows/ci.yml)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.22011409.svg)](https://doi.org/10.5281/zenodo.22011409) | Concept DOI: [10.5281/zenodo.22011409](https://doi.org/10.5281/zenodo.22011409) | OSF: [10.17605/OSF.IO/PXGTA](https://doi.org/10.17605/OSF.IO/PXGTA)

> **Manuscript:** *Kinematic Phase-Drift and Galaxy Structural Maturation in Cosmic Voids* (Version 1.6.0 manuscript + v1.7.0 Real CF4 Observational Remediation)  
> **Author:** Jacob James Rasmussen (ORCID: [0009-0009-7084-6523](https://orcid.org/0009-0009-7084-6523), Independent Researcher, Wisconsin, USA)

---

## Scope & Status (Ground-Truth Remediation Pass, 2026-12-24)

> **Tier 1 — Real Cosmicflows-4 Observational Pipeline + Methodological Reproducibility.** This repository now includes the **raw-tier public Cosmicflows-4 group catalog** (`data/external/cf4_groups_dist_le_150mpc.csv`, 13,844 groups with `Dist <= 150 Mpc`, fetched verbatim from VizieR `J/ApJ/944/94/groups`, Tully et al. 2023) and a deterministic, selection-function- and Zone-of-Avoidance-corrected 3D spherical-underdensity void finder and LOS peculiar-velocity null-test pipeline (`src/cf4_real_void_analysis.py`).  
> **Validity boundary:** Raw **IllustrisTNG100-1** simulation snapshots and external UV+IR SPARC `sSFR` tables are not bundled here; legacy synthetic benchmark scripts (`src/run_dwall_lococv_.py`, `src/download_tng_data_.py`, `src/verify_coordinate_matching_.py`) are explicitly **quarantined** (requiring `--allow-synthetic`) so synthetic data never masquerades as real observations. Provenance and `data_tier` labels for every tracked file are enforced by `data/manifest.json`.

> **Licensing:** Source code (Python, scripts) and configuration files are released under the Apache License 2.0 ([`LICENSE`](LICENSE)). Manuscript prose, documentation text, and figures are licensed under CC BY 4.0 ([`LICENSE-CC-BY-4.0.txt`](LICENSE-CC-BY-4.0.txt)).

---

## Real Cosmicflows-4 Empirical Results (`src/cf4_real_void_analysis.py`)

Executed directly on the **13,844 real Cosmicflows-4 galaxy groups** (`Dist <= 150 Mpc`, 12,846 with `|GLAT| >= 15°`, `H_0 = 74.6 km/s/Mpc`, Tully et al. 2023, `doi:10.3847/1538-4357/ac94d8`):

- **3D Bulk-Flow Dipole:** `|v_bulk| = 237.59 km/s` (`SGX = -170.13, SGY = +139.03, SGZ = -90.43 km/s`), consistent with Courtois et al. (2023, *A&A* 670, L15, `doi:10.1051/0004-6361/202245331`: `230 ± 136 km/s`).
- **Detected Real Voids (`delta <= -0.50`, `N_exp >= 15`, `|GLAT| >= 15°` ZOA mask):** **77** non-overlapping redshift-space spherical voids (`data/processed/cf4_real_spherical_voids_zspace.csv`, 4,692 shell galaxy-void pairs in `lambda in [0.8, 1.2]`) and **68** real-space spherical voids (3,417 shell pairs).
- **Honest Empirical Verdict on LOS Phase-Drift Anisotropy (NULL):**
  - Redshift-space voids: `R_LOS^(L1) = 0.9679 ± 0.0330` (leave-one-void-out jackknife), velocity-shuffle null `0.9570 ± 0.0307` (`z = +0.35, p = 0.7413`), random-center null `1.0211 ± 0.0332` (`z = -1.60, p = 0.0990`).
  - `R_LOS^(L2) = 0.9414 ± 0.0608` (JK), velocity-shuffle null `0.9216 ± 0.0819` (`z = +0.24, p = 0.7910`), random-center null `1.0185 ± 0.0596` (`z = -1.29, p = 0.1980`).
  - Real-space voids, high-precision distance subsample (`e_DMzp <= 0.35 mag`), and linear `Vcmb - H_0*Dist` all confirm the same **null** result: per-group CF4 distance-error noise dominates over any putative tangential-vs-radial void-boundary dispersion splitting.
- **Honest Empirical Verdict on Stacked Radial Outflow (POSITIVE BUT SELECTION-CONFOUNDED):**
  - Redshift-space voids yield `v_r,shell = +78.98 ± 27.77 km/s` (JK; `z = +4.37, p = 0.0050` against 200 distance-stratified velocity shuffles), **however** random spheres in redshift-space also produce `+62.74 ± 31.69 km/s` due to `r_z = d + Vpec/H_0` redshift-space selection coupling, leaving a non-significant excess (`z = +0.51, p = 0.6634` vs. 100 random-center realizations).
  - Real-space voids show larger apparent outflow (`+135.63 ± 37.62 km/s`, random-center `p = 0.0099`), consistent with inhomogeneous Malmquist bias (scatter from dense void walls into underdense interiors coupled with `Delta Vpec = -H_0 Delta d`).

Full reproducible JSON output: [`data/processed/cf4_real_void_kinematics_results.json`](data/processed/cf4_real_void_kinematics_results.json).

---

## Reconciled Phase-Drift Definitions & Legacy Benchmarks

`src/phase_drift.py` implements both Phase-Drift definitions explicitly and tests their exact 3D isotropic Gaussian baselines:

| Definition | Formula | Isotropic 3D Gaussian Baseline | Scope |
| :--- | :--- | :--- | :--- |
| **3D Phase-Drift (L1, default)** | `Phi_D^(L1) = <||v_t||> / <|v_r|>` | `pi / 2 = 1.5708` | **Full-3D simulations only** (e.g., IllustrisTNG100-1) |
| **3D Phase-Drift (L2, energy ratio)** | `Phi_D^(L2) = sum(||v_t||^2) / sum(v_r^2)` | `2.0000` | **Full-3D simulations only** (`norm="l2"`) |
| **CF4 LOS Limb-to-Cap Ratio** | `R_LOS^(L1)`, `R_LOS^(L2)` (`|mu| <= 0.4` vs `>= 0.7`) | `1.0000` (compare vs. distance-stratified null) | **Real CF4 LOS peculiar velocities** (`src/cf4_real_void_analysis.py`) |

> **Legacy Table Audit Note (71 vs. 181 voids):** The legacy summary table `data/processed/zobov_void_barycenters_cf4.csv` contains 281 rows in total, of which **71** have `Distance_Mpc <= 150 Mpc` (and **204** have `Distance_Mpc <= 150 h^-1 Mpc` for `h = 0.746`). An earlier draft figure of 181 voids within `150 h^-1 Mpc` is not reproduced by that table.

---

## Publication Figures (v1.6.0 Archive)

### Figure 1 — Reconciled CF4 Multi-Void Kinematics (N = 10 Local Voids)
![Figure 1: Reconciled CF4 Multi-Void Kinematics](figures/fig1_cf4_multivoid_kinematics.svg)

### Figure 2 — 3D IllustrisTNG100-1 Phase-Drift Radial Profile & HSW Density-Velocity Coupling
![Figure 2: 3D TNG Phase-Drift Profiles](figures/fig2_phase_drift_profiles_tng.svg)

### Figure 3 — Monte Carlo Detection Power Curves & Bootstrap Estimator Validation
![Figure 3: Monte Carlo Power Curves](figures/fig3_monte_carlo_power_curves.svg)

### Figure 4 — Triaxial Velocity-Tensor Stacking Cancellation & SPARC Selection-Bias Correction
![Figure 4: Triaxiality and Mixture Bias](figures/fig4_triaxiality_mixture_bias.svg)

---

## Reproduction & Verification

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run the full automated test suite (33 tests: phase drift L1/L2, CF4 ingestion, real CF4 void pipeline, quarantine & citation guards)
python -m pytest -v

# 3. Validate SHA-256 manifest over every tracked repository file
python scripts/validate_manifest.py

# 4. Re-run the real 13,844-group Cosmicflows-4 void & null-test pipeline
python src/cf4_real_void_analysis.py
```

See [`CHANGELOG.md`](CHANGELOG.md) for the full revision history.
