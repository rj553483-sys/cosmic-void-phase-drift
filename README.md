# Kinematic Phase-Drift and Galaxy Structural Maturation in Cosmic Voids

[![Version](https://img.shields.io/badge/version-v1.6.0-1B365D.svg)](CHANGELOG.md)
[![Tests](https://img.shields.io/badge/pytest-16%2F16%20passing-009E73.svg)](tests/test_phase_drift.py)
[![Python](https://img.shields.io/badge/python-3.10%2B-3776AB.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/license-Apache%202.0-4A5568.svg)](LICENSE)
[![CI](https://github.com/rj553483-sys/cosmic-void-phase-drift/actions/workflows/ci.yml/badge.svg)](https://github.com/rj553483-sys/cosmic-void-phase-drift/actions/workflows/ci.yml)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.22236603.svg)](https://doi.org/10.5281/zenodo.22236603)

> **Manuscript:** *Kinematic Phase-Drift and Galaxy Structural Maturation in Cosmic Voids* (Version 1.6.0)  
> **Author:** Jacob J. Rasmussen (Independent Researcher, Spooner, WI 54801, USA)

---

## Scope & Status (Compliance Pass, 2026-12-24)

> **Tier 1 — Active Methodological / Reproducibility Candidate.** This repository reproduces the v1.6.0 analysis from the committed **summary-tier** processed tables (`data/processed/`). **Validity boundary:** the raw Cosmicflows-4 and IllustrisTNG300 catalogs are not ingested here (see [`data/raw/README.md`](data/raw/README.md)); raw CF4 + TNG300 ingestion, full covariance and selection-function modelling would be required before an *MNRAS* / *ApJ* submission. A concise methodological note (e.g., *RNAAS*) is the nearer-term target. Provenance and `data_tier` labels for every data/input file are in [`data/manifest.json`](data/manifest.json).

> **Licensing:** Source code (Python, scripts) and configuration files are released under the Apache License 2.0 ([`LICENSE`](LICENSE)). Manuscript prose, documentation text, and figures are © 2026 Jacob James Rasmussen, all rights reserved; they may be quoted with attribution but are not relicensed under Apache 2.0.

## Executive Abstract

This repository contains the reproducible data-analysis pipeline, Monte Carlo systematic diagnostics, publication figure generators, and LaTeX/PDF manuscript sources investigating localized velocity shear and environmental galaxy quenching at cosmic void boundaries. Combining peculiar velocities from **Cosmicflows-4** (Tully et al. 2023, *ApJ* 944, **94**, `doi:10.3847/1538-4357/ac94d8`) with Spitzer $3.6,mumathrm{m}$ photometry and H I kinematics from **SPARC** (Lelli, McGaugh & Schombert 2016, *AJ* 152, 157, `doi:10.3847/0004-6256/152/6/157`; 175 disk galaxies across 45 voids within $d le 150,h^{-1} mathrm{Mpc}$, joined with external UV+IR star-formation catalogs for `sSFR`), we establish:

- **Structural Maturation Index (SMI):** First PCA component of ECDF-aligned gas depletion, quenching, and stellar aging explaining **71.41%** of joint variance.
- **Cluster-Validated Out-of-Sample Power:** Leave-One-Cluster-Out Cross-Validation (LOCO-CV; ICC $
ho = 0.150 pm 0.045$, $N_{mathrm{eff}} approx 119.2$) preserves **$R^2 approx 26%$**.
- **Strict 3D vs. LOS Observable Separation:** Dimensionless 3D Phase-Drift $Phi_D = langle|v_t|
angle / langle|v_r|
angle$ (analytic isotropic limit $pi/2 approx 1.571$) is evaluated strictly in **IllustrisTNG-300** (280 voids, $Phi_D = 1.50 pm 0.11$), while line-of-sight **CF4** observational voids ($sigma_{mathrm{sys}} = 740 mathrm{km/s}$, 20–25% TF/FP uncertainties) are evaluated strictly via the **LOS dispersion tensor ratio** (`phi_d = N/A` in `void_kinematics_summary.csv`).

---

## Publication Figures (Generated Directly from Reconciled Data & Solvers)

### Figure 1 — Reconciled CF4 Multi-Void Kinematics ($N = 10$ Local Voids)
![Figure 1: Reconciled CF4 Multi-Void Kinematics](figures/fig1_cf4_multivoid_kinematics.svg)

### Figure 2 — 3D IllustrisTNG Phase-Drift Radial Profile & HSW Density-Velocity Coupling
![Figure 2: 3D TNG Phase-Drift Profiles](figures/fig2_phase_drift_profiles_tng.svg)

### Figure 3 — Monte Carlo Detection Power Curves & Bootstrap Estimator Validation
![Figure 3: Monte Carlo Power Curves](figures/fig3_monte_carlo_power_curves.svg)

### Figure 4 — Triaxial Velocity-Tensor Stacking Cancellation & SPARC Selection-Bias Correction
![Figure 4: Triaxiality and Mixture Bias](figures/fig4_triaxiality_mixture_bias.svg)

---

## Governing Equations & Verified Benchmarks (v1.6.0)

| Quantity | Definition / Relation | Verified Benchmark | Scope / Provenance |
| :--- | :--- | :--- | :--- |
| **3D Phase-Drift** | $Phi_D equiv langle|mathbf{v}_t|
angle / langle|v_r|
angle$ | $Phi_D = 1.50 pm 0.11$ (TNG-300, $N=280$) | **TNG-only (3D)**; isotropic limit $pi/2 = 1.5708$ |
| **CF4 LOS Tensor Ratio** | Observed LOS dispersion tensor ratio | Primary mean `22.0` ($N=8$ voids; 3 voids $>3sigma$) | **CF4 LOS-only** (`void_kinematics_summary.csv`) |
| **CF4 Error Budget** | Peculiar-velocity systematic + TF/FP | $sigma_{mathrm{sys}} = 740 mathrm{km/s}$, 20–25% dist. err | Tully et al. (2023), `doi:10.3847/1538-4357/ac94d8` |
| **SMI Variance / LOCO-CV** | PCA PC1 on ECDF-aligned quantiles | `71.41%` var.; LOCO-CV $R^2 approx 26%$ ($
ho = 0.150$) | SPARC (175 gal.) + external UV+IR `sSFR` |
| **Triaxial Stacking Residual** | 1,000 MC realizations ($N_{mathrm{void}}=181$) | $mu = -0.01% pm 0.56%$ of diagonal ($mathrm{FA}=0.0813$) | `src/triaxial_mc_check.py` |
| **SPARC Mixture-Bias Surge** | $mathrm{SMI}_{mathrm{corr}} = f_{mathrm{early}}mathrm{SMI}_e + (1-f_{mathrm{early}})mathrm{SMI}_l$ | $Deltamathrm{SMI}_{mathrm{corr}} = 0.45 pm 0.08$ ($f_{mathrm{wall}}=0.40$) | Raw SPARC: $0.35 pm 0.06$ (`src/compute_mixture_bias.py`) |

---

## Reproduction & Verification

```bash
# 1. Install dependencies
pip install -r requirements.txt pytest

# 2. Run the full automated test suite (16/16 unit tests, including N/A phi_d schema guard)
pytest -v

# 3. Run systematic diagnostics
python3 src/phase_drift.py
python3 src/triaxial_mc_check.py
python3 src/compute_mixture_bias.py

# 4. Regenerate all publication-grade figures (300-DPI PNG + vector SVG)
python3 src/generate_publication_figures.py
```

---

## Data Provenance & Methodological Caveats

1. **SPARC `sSFR` Provenance:** The official SPARC catalog (Lelli et al. 2016, *AJ* 152, 157) provides $3.6,mumathrm{m}$ photometry and H I masses for 175 disk galaxies but does **not** include an `sSFR` column. Star-formation quenching metrics require external UV+IR SFR catalog cross-matching (documented in `data/raw/README.md`).
2. **Observational `phi_d` Scope:** Because Cosmicflows-4 measures line-of-sight peculiar velocities only, `phi_d` and `phi_d_err` are explicitly set to `N/A` with `phi_d_scope = TNG-only (3D simulation metric; CF4 is LOS-only)` in `data/processed/void_kinematics_summary.csv`, enforced by `tests/test_phase_drift.py`.

See [`CHANGELOG.md`](CHANGELOG.md) for the complete v1.6.0 peer-review revision log.

Compliance checks:

```bash
python scripts/validate_manifest.py     # validate data/manifest.json schema, data_tier labels and SHA-256 checksums
```
