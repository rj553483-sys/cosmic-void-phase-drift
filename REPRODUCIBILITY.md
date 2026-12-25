# Reproducibility Map — cosmic-void-phase-drift v1.7.1

Author: Jacob J. Rasmussen — Independent Researcher, Wisconsin, USA (ORCID 0009-0009-7084-6523)

## Environment

```bash
python -m pip install -r requirements.txt
python -m pytest -q
python scripts/validate_manifest.py
```

## Artifact map

| Artifact | Generator | Inputs | Command |
|---|---|---|---|
| `figures/fig1_cf4_multivoid_kinematics.svg` — manuscript Figure 1 | `src/generate_publication_figures.py` | `data/processed/void_kinematics_summary.csv` | `python src/generate_publication_figures.py` |
| `figures/fig2_phase_drift_profiles_tng.svg` — manuscript Figure 2 | `src/generate_publication_figures.py` | TNG profile inputs used by `src/phase_drift.py` | `python src/generate_publication_figures.py` |
| `figures/fig3_monte_carlo_power_curves.svg` — manuscript Figure 3 | `src/generate_publication_figures.py` | `src/monte_carlo.py` (bootstrap seed 42 in the generator) | `python src/generate_publication_figures.py` |
| `figures/fig4_triaxiality_mixture_bias.svg` — manuscript Figure 4 | `src/generate_publication_figures.py` | `src/compute_mixture_bias.py` | `python src/generate_publication_figures.py` |
| Manuscript Table 1 (N = 10 local CF4 voids, pilot/methodology audit) | transcribed from | `data/processed/void_kinematics_summary.csv` | inspect the CSV |
| `docs/manuscript_v1.7.1.pdf` | `paper/published_build/manuscript_v1.7.1.tex` | `paper/published_build/figures/fig1.png` … `fig4.png` (raster copies of the published figure panels) | `cd paper/published_build && pdflatex manuscript_v1.7.1.tex && pdflatex manuscript_v1.7.1.tex` |
| Real CF4 void pipeline outputs | `src/cf4_real_void_analysis.py` | `data/external/cf4_groups_dist_le_150mpc.csv` | `python src/cf4_real_void_analysis.py` |

The published PDF embeds raster figure panels. The vector sources remain in `figures/`.
