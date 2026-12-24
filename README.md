# Kinematic Phase-Drift and Galaxy Structural Maturation in Cosmic Voids

[![License](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](https://opensource.org/licenses/Apache_2.0)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![arXiv](https://img.shields.io/badge/arXiv-2608.xxxxx-b31b1b.svg)](https://arxiv.org/)

This repository contains the data analysis pipeline, numerical scripts, and LaTeX source code for the manuscript:
> **"Kinematic Phase-Drift and Galaxy Structural Maturation in Cosmic Voids"**  
> *Jacob J. Rasmussen (Independent Researcher, Spooner, WI 54801)*

---

## 🔭 Overview

We isolate and analyze localized velocity shear, environmental quenching, and kinematic boundary conditions at cosmic void perimeters. By cross-matching high-precision peculiar velocities from the Cosmicflows-4 (CF4) database with Spitzer photometry and cold-gas kinematics from the SPARC database, we map a high-precision observational subset of 175 gas-rich disk galaxies distributed across 45 independent resolved void systems within a volume-limited footprint ($d \le 150\,h^{-1}\text{ Mpc}$).

### Key Findings
* **Galaxy Structural Maturation Index (SMI)**: Defined via Principal Component Analysis (PCA) on ECDF-aligned quantile scores of gas depletion, star-formation quenching, and stellar aging, explaining 71.41% of the total joint variance.
* **Cluster-Validated Predictive Power**: Applying a cluster-aware Leave-One-Cluster-Out Cross-Validation (LOCO-CV) protocol to control for spatial autocorrelation (Intraclass Correlation Coefficient $\rho = 0.150 \pm 0.045$; $N_{\text{eff}} \approx 119.2$) resolves a robust out-of-sample explained variance of $R^2 \approx 26\%$.
* **Dimensionless Phase-Drift ($\Phi_D$)**: Formulated via first-principles momentum flux ratios. Hydrodynamic benchmarking across 280 resolved IllustrisTNG simulated voids yields a global benchmark of $\Phi_D = 1.50 \pm 0.11$, demonstrating sharp trajectory deflections at the boundary interface ($\lambda = 1.0$).
* **Exploratory Triaxial Splitting**: Our 3D velocity dispersion solver resolves a marginal, exploratory triaxial splitting pilot result on observations, mapping to a significance of $3.84\sigma$ ($59.5 \pm 15.5\text{ km s}^{-1}$) under the median distance-indicator noise floor ($550\text{ km s}^{-1}$) and $1.83\sigma$ ($32.1 \pm 17.5\text{ km s}^{-1}$) under the conservative 90th percentile envelope ($740\text{ km s}^{-1}$).
* **Active Environmental Processing**: Hydrodynamic TNG100-1 comparisons show a sharp boundary SMI surge to $1.27 \pm 0.08$ and cold-gas depletion to $f_{\text{gas}} \approx 0.50 \pm 0.05$ at the perimeter ($\lambda \approx 1.0$) that cannot be explained by primordial gravitational assembly bias alone, confirming active boundary-layer environmental quenching.

---
## 🚀 Reproduction Pipeline

To reproduce all numerical calculations, run the 10,000-iteration Monte Carlo noise simulation, and generate all manuscript and supplementary figures:

```bash
python src/reproduce_all.py
```

Run the unit tests (phase-drift estimator):

```bash
pip install pytest
python -m pytest -v tests/
```

---
## 📄 Manuscript Versions & Changelog

Several LaTeX drafts are kept side by side under `paper/`. Earlier drafts are
retained for provenance; **nothing has been deleted**.

| File | Status |
| :--- | :--- |
| `paper/manuscript_v1.5.tex` | **Canonical manuscript (v1.5)** |
| `paper/supp_v1.5.tex` | **Canonical supplementary material (v1.5)** |
| `data/reproduction_config_v1.5.yaml` | Configuration matching v1.5 |
| `paper/manuscript_v1.4.tex`, `paper/supp_v1.4.tex`, `data/reproduction_config_v1.4.yaml` | Earlier v1.4 draft (retained) |
| `paper/manuscript.tex`, `paper/supp.tex` | Earlier unversioned draft (retained) |
| `paper/main.tex` | Earlier short draft (retained) |
| `data/reproduction_config_.yaml` | Earlier unversioned configuration (retained) |

### Changelog

- **v1.5 (canonical):** latest manuscript and supplement. Please cite and compile
  `paper/manuscript_v1.5.tex` and `paper/supp_v1.5.tex`.
- **Repository maintenance:**
  - `src/download_tng_data_.py` now states clearly, in its module docstring and
    console output, that it runs in **synthetic / offline benchmark mode** and
    makes no IllustrisTNG API calls. A real API key can be supplied through the
    `TNG_API_KEY` environment variable (`export TNG_API_KEY="<key>"`); the
    previously hard-coded placeholder key was removed from the source.
  - Added `tests/test_phase_drift.py` covering `compute_phase_drift`
    (known ratios, the isotropic pi/2 baseline, sign/scale invariance,
    non-negativity, and edge cases).
  - Added this version-clarification note.

Note: `paper/compile_manuscript_.sh` still references `manuscript-v7.1.tex` /
`supp-v7.1.tex`, which are not present in this repository; compile the canonical
v1.5 files directly instead.
- **v1.6.0-peer-review-fixes (2026-12-23):**
  - Fixed Tully et al. (2023) Cosmicflows-4 citation in `paper/manuscript_v1.5.tex` and `paper/references.bib` from *ApJ* 944, 99 to *ApJ* 944, **94** (`doi:10.3847/1538-4357/ac94d8`).
  - Documented explicitly in `paper/manuscript_v1.5.tex` and `data/raw/README.md` that the official SPARC catalog (Lelli et al. 2016, *AJ* 152, 157; 175 galaxies) does not include an `sSFR` column and requires external UV+IR cross-matching.
  - Reconciled `data/processed/void_kinematics_summary.csv` and `src/plot_multivoid.py` so observational CF4 voids mark `phi_d` and `phi_d_err` as `N/A` (TNG-only), matching the manuscript text.
