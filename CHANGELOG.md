# Changelog

## v1.7.1 — 2026-12-24 (Batch 2 checklist)

- Added the published manuscript source under paper/published_build/. Framed the N = 10 local CF4 voids as a pilot/methodology audit. Confirmed table and caption symbols render as Lambda-CDM, +/-1 sigma, and 3 sigma (no ACDM or +/- text corruption in the PDF). Updated the manuscript version label to 1.7.1. Added REPRODUCIBILITY.md, LICENSE-CC-BY-4.0.txt, and a README Scope & Limitations box.


All notable changes to this project will be documented in this file.

## Portability Fix: src/verify_coordinate_matching_.py - 2026-12-24

- Replaced the hardcoded machine-local /workspace/knowledge/zobov_void_barycenters_cf4.csv path with the repo-relative default data/processed/zobov_void_barycenters_cf4.csv (resolved from the script location, independent of the working directory). The catalog can be overridden with --voids-file PATH or the ZOBOV_VOIDS_CSV environment variable.
- Removed the silent random-coordinate fallback: a missing catalog now raises FileNotFoundError with the searched path and override instructions. With --allow-synthetic, the script now loads the 281 bundled barycenter rows (previously it silently fell back to 10 random rows).
- The script remains quarantined (exit status 2 unless --allow-synthetic is passed). data/manifest.json checksum for the script refreshed. No scientific results changed.

## [1.7.0] — 2026-12-24 (Ground-Truth Observational Remediation)

### Added
- **Real Cosmicflows-4 Void & Peculiar-Velocity Pipeline (`src/cf4_real_void_analysis.py`):** Deterministic, selection-function- and Zone-of-Avoidance-corrected (`|GLAT| >= 15°`) 3D spherical-underdensity void finder and LOS peculiar-velocity analysis operating directly on the 13,844 real CF4 groups (`data/external/cf4_groups_dist_le_150mpc.csv`).
- **Real CF4 Outputs:** `data/processed/cf4_real_spherical_voids_zspace.csv` (77 redshift-space voids) and `data/processed/cf4_real_void_kinematics_results.json` (3D bulk-flow dipole `237.59 km/s`, stacked radial outflow profile, LOS `R_LOS^(L1)` and `R_LOS^(L2)` anisotropy ratios, leave-one-void-out jackknife SEs, 200 distance-stratified velocity-shuffle nulls, 100 random-void-center nulls, and high-precision/linear-velocity sensitivities).
- **L2 Phase-Drift Support (`src/phase_drift.py`):** Explicitly supports both `norm="l1"` (default, isotropic baseline `pi/2`) and `norm="l2"` (kinetic-energy ratio, isotropic baseline `2.0`).
- **Test Suite Expansion (`tests/test_cf4_real_void_analysis.py`, `tests/test_phase_drift.py`):** 33 passing tests covering L1/L2 estimators, real CF4 void reproducibility, honest null-test schema, legacy 71-vs-181 audit, synthetic-script quarantine guards, and manuscript ORCID/citation hygiene.

### Fixed
- **Author ORCID:** Replaced nonexistent `0000-0002-8357-1204` with verified `0009-0009-7084-6523` across `paper/manuscript_v1.6.tex`, `paper/manuscript_v1.4.tex`, and `paper/manuscript.tex`.
- **`Phi_D` Equation vs. Code Reconciliation:** Updated `paper/manuscript_v1.6.tex` Eq. (1), `README.md`, and `src/phase_drift.py` so both L1 and L2 definitions and their distinct isotropic baselines (`pi/2` vs. `2.0`) are stated and implemented identically.
- **Simulation Volume Naming:** Resolved `TNG100-1` vs. `TNG-300` conflict by standardizing on `TNG100-1` across `README.md`, `src/generate_publication_figures.py`, `.zenodo.json`, and `data/manifest.json`.
- **Void-Count Discrepancy:** Clarified across `paper/manuscript_v1.6.tex`, `README.md`, and `src/triaxial_mc_check.py` that CF4 is a distance/velocity catalog (not a void catalog) and that `zobov_void_barycenters_cf4.csv` has 71 rows with `Distance_Mpc <= 150 Mpc` (204 with `<= 150 h^-1 Mpc` at `h = 0.746`), not 181.
- **Citations:** Removed unverified `Courtois et al. 2025, A&A, 701, A187` and replaced with verified `Courtois et al. 2023, A&A, 670, L15 (doi:10.1051/0004-6361/202245331)` and `Tully et al. 2023, ApJ, 944, 94 (doi:10.3847/1538-4357/ac94d8)` plus `Hamaus et al. 2014/2020` and `Nadathur et al. 2019` in `paper/references.bib`.

### Changed / Quarantined
- **Synthetic Generators Quarantined:** `src/run_dwall_lococv_.py`, `src/download_tng_data_.py`, and `src/verify_coordinate_matching_.py` now exit with status 2 and a clear `[QUARANTINED]` notice unless invoked with `--allow-synthetic`.
- **Master Reproduction Script (`src/reproduce_all.py`):** Now runs the verified real-data pipeline (`src/phase_drift.py` + `src/cf4_real_void_analysis.py`) rather than legacy synthetic plotters.

## [v1.6.0-peer-review-fixes] - 2026-12-23

### Peer-Reviewed Manuscript, Data & Code Fixes
- **Tully et al. (2023) Citation (`paper/manuscript_v1.5.tex`, `paper/references.bib`, `data/raw/README.md`):** Corrected Cosmicflows-4 citation from *ApJ* 944, **99** to *ApJ* 944, **94** (`doi:10.3847/1538-4357/ac94d8`).
- **SPARC `sSFR` Provenance (`paper/manuscript_v1.5.tex`, `data/raw/README.md`, `README.md`):** Explicitly documented that the official SPARC catalog (Lelli, McGaugh & Schombert 2016, *AJ* 152, 157, `doi:10.3847/0004-6256/152/6/157`; 175 galaxies) provides $3.6\,\mu\text{m}$ photometry and H\,\textsc{i} cold-gas masses but does **not** include an `sSFR` column, documenting the external UV+IR star-formation catalog cross-matching requirement.
- **Observational `phi_d` Reconciliation (`data/processed/void_kinematics_summary.csv`, `src/plot_multivoid.py`, `tests/test_phase_drift.py`):** Marked `phi_d` and `phi_d_err` as `N/A` with explicit `phi_d_scope = TNG-only (3D simulation metric; CF4 is LOS-only)` for all 10 observational CF4 voids so the summary table matches the manuscript text. Updated `src/plot_multivoid.py` to handle `N/A` cleanly and added a unit test verifying the schema.
