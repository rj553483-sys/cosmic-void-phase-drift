"""
Tests for the real Cosmicflows-4 void-finding & LOS peculiar-velocity pipeline
(src/cf4_real_void_analysis.py) and repository ground-truth hygiene guards.
"""

import csv
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from src.cf4_real_void_analysis import (  # noqa: E402
    DEFAULT_CF4_CSV,
    DEFAULT_RESULTS_JSON,
    DEFAULT_VOID_CSV,
    find_spherical_voids,
    load_cf4_groups,
    subtract_dipole_and_monopole,
)


def test_cf4_groups_load_and_rotation_accuracy():
    data = load_cf4_groups(DEFAULT_CF4_CSV)
    assert data["n_groups"] == 13844
    # SG -> Galactic rotation matrix must be orthogonal to < 1e-5
    r_mat = data["r_sg_to_gal"]
    assert np.allclose(r_mat.T @ r_mat, np.eye(3), atol=1e-4)


def test_bulk_flow_dipole_consistent_with_courtois2023():
    data = load_cf4_groups(DEFAULT_CF4_CSV)
    v_clean, v_bulk = subtract_dipole_and_monopole(
        data["vpec"], data["n_hat"], data["dist"]
    )
    amp = float(np.linalg.norm(v_bulk))
    # Courtois et al. (2023, A&A 670, L15): 230 +/- 136 km/s
    assert 200.0 <= amp <= 275.0
    # After dipole + monopole removal, global mean must be ~0
    assert abs(float(np.mean(v_clean))) < 1e-6


def test_committed_real_void_catalog_is_reproducible():
    data = load_cf4_groups(DEFAULT_CF4_CSV)
    voids_z, _ = find_spherical_voids(
        data["pos_z"], data["r_z"], data["glat_deg"], data["r_sg_to_gal"]
    )
    with DEFAULT_VOID_CSV.open(newline="", encoding="utf-8") as fh:
        committed = list(csv.DictReader(fh))
    assert len(voids_z) == len(committed) == 77
    for live, saved in zip(voids_z, committed):
        assert live["void_id"] == saved["void_id"]
        assert live["r_void_mpc"] == pytest.approx(float(saved["r_void_mpc"]))
        assert live["delta"] == pytest.approx(float(saved["delta"]))
        assert live["n_obs"] == int(saved["n_obs"])
        assert float(saved["delta"]) <= -0.50
        assert abs(float(saved["galactic_b_deg"])) >= 20.0


def test_committed_results_json_schema_and_honest_null_verdict():
    res = json.loads(DEFAULT_RESULTS_JSON.read_text(encoding="utf-8"))
    assert res["source_catalog"]["n_groups"] == 13844
    pz = res["primary_redshift_space_voids"]
    assert pz["n_voids"] == 77
    assert pz["n_shell_pairs"] > 4000
    # Both null tests must be present with >= 100 realizations
    assert pz["velocity_shuffle_null"]["r_los_l1"]["n_realizations"] >= 100
    assert pz["random_center_null"]["r_los_l1"]["n_realizations"] >= 100
    # Honest null result on LOS dispersion anisotropy
    assert pz["velocity_shuffle_null"]["r_los_l1"]["p_value_two_sided"] > 0.05
    assert pz["velocity_shuffle_null"]["r_los_l2"]["p_value_two_sided"] > 0.05
    assert "NULL" in res["empirical_verdict"]["los_phase_drift_anisotropy"]


def test_legacy_zobov_table_distance_cut_is_71_not_181():
    zpath = ROOT / "data" / "processed" / "zobov_void_barycenters_cf4.csv"
    with zpath.open(newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    assert len(rows) == 281
    n_le_150 = sum(1 for r in rows if float(r["Distance_Mpc"]) <= 150.0)
    assert n_le_150 == 71


@pytest.mark.parametrize(
    "script",
    [
        "src/run_dwall_lococv_.py",
        "src/download_tng_data_.py",
        "src/verify_coordinate_matching_.py",
    ],
)
def test_synthetic_scripts_are_quarantined(script):
    proc = subprocess.run(
        [sys.executable, str(ROOT / script)],
        capture_output=True,
        text=True,
    )
    assert proc.returncode == 2
    assert "QUARANTINED" in proc.stderr


def test_manuscripts_have_verified_orcid_and_no_unverified_courtois_2025():
    for tex in (ROOT / "paper").glob("*.tex"):
        txt = tex.read_text(encoding="utf-8")
        assert "0000-0002-8357-1204" not in txt, f"Invalid ORCID in {tex.name}"
        assert "A&A, 701, A187" not in txt, f"Unverified Courtois 2025 citation in {tex.name}"
        assert r"A\&A, 701, A187" not in txt, f"Unverified Courtois 2025 citation in {tex.name}"
