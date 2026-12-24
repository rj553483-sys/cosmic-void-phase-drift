# Changelog

## Repository Metadata Polish - 2026-12-24

- Added live GitHub Actions CI badge to `README.md` and a Zenodo DOI badge.
- Synchronized `CITATION.cff` (author Jacob James Rasmussen, ORCID 0009-0009-7084-6523).
- Added `.zenodo.json` deposition metadata (used by Zenodo for any future archived release).

## Complete Manifest Cataloging — 2026-12-24 (Final Compliance Cleanup)

- `data/manifest.json` now lists **every tracked file** in the repository (45 entries; `data/manifest.json` itself excluded) with SHA-256 and byte size. No historical draft was deleted.
- Older manuscript and supplement drafts (`paper/main.tex`, `paper/manuscript.tex`, `paper/manuscript_v1.4.tex`, `paper/supp.tex`, `paper/supp_v1.5.tex`) are catalogued with `data_tier: archival_draft`; `paper/manuscript_v1.6.tex` is catalogued as the current manuscript (`metadata`).
- Legacy reproduction configs `data/reproduction_config_.yaml` and `data/reproduction_config_v1.4.yaml` relabelled `legacy_config`; `data/reproduction_config_v1.5.yaml` remains `config`.
- Pipeline sources, tests, figures, bibliography, and repository documentation are catalogued as `code`, `figure`, `metadata`, or the new `documentation` tier.
- `scripts/validate_manifest.py` accepts the new tiers and now fails if any tracked file is missing from the manifest.

## Compliance Pass — 2026-12-24 (GitHub Repository Compliance Checklist)

- Added Tier 1 Scope & Status banner with validity boundary (raw CF4 + TNG300 ingestion required before MNRAS/ApJ) and code vs. prose/figures licensing note.
- Added `data/manifest.json` (SHA-256, dataset versions, `data_tier` raw/summary labels) and `scripts/validate_manifest.py`.
- CI: `pytest -v` -> `python -m pytest -v`, plus manifest validation step; extended `.gitignore` artifact policy.
- Fixed `CITATION.cff` license `MIT` -> `Apache-2.0` to match the Apache 2.0 `LICENSE`.


All notable changes to **Cosmic Void Phase-Drift** are documented in this file.

## [v1.6.0-peer-review-fixes] - 2026-12-23

### Peer-Reviewed Manuscript, Data & Code Fixes
- **Tully et al. (2023) Citation (`paper/manuscript_v1.5.tex`, `paper/references.bib`, `data/raw/README.md`):** Corrected Cosmicflows-4 citation from *ApJ* 944, **99** to *ApJ* 944, **94** (`doi:10.3847/1538-4357/ac94d8`).
- **SPARC `sSFR` Provenance (`paper/manuscript_v1.5.tex`, `data/raw/README.md`, `README.md`):** Explicitly documented that the official SPARC catalog (Lelli, McGaugh & Schombert 2016, *AJ* 152, 157, `doi:10.3847/0004-6256/152/6/157`; 175 galaxies) provides $3.6\,\mu\text{m}$ photometry and H\,\textsc{i} cold-gas masses but does **not** include an `sSFR` column, documenting the external UV+IR star-formation catalog cross-matching requirement.
- **Observational `phi_d` Reconciliation (`data/processed/void_kinematics_summary.csv`, `src/plot_multivoid.py`, `tests/test_phase_drift.py`):** Marked `phi_d` and `phi_d_err` as `N/A` with explicit `phi_d_scope = TNG-only (3D simulation metric; CF4 is LOS-only)` for all 10 observational CF4 voids so the summary table matches the manuscript text. Updated `src/plot_multivoid.py` to handle `N/A` cleanly and added a unit test verifying the schema.
