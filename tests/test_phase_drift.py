"""
Unit tests for src/phase_drift.py::compute_phase_drift (L1 and L2 forms).

Phi_D^(L1) = <||v_t||> / <|v_r|>          (isotropic Gaussian baseline: pi/2)
Phi_D^(L2) = sum(||v_t||^2) / sum(v_r^2)  (isotropic Gaussian baseline: 2.0)

Run from the repository root with:  python -m pytest -v tests/
"""

import os
import sys

import numpy as np
import pytest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.phase_drift import (  # noqa: E402
    ISOTROPIC_BASELINE_L1,
    ISOTROPIC_BASELINE_L2,
    bootstrap_phase_drift,
    compute_phase_drift,
    compute_phase_drift_l2,
)


def test_known_ratio_constant_inputs():
    assert compute_phase_drift([2.0, -2.0, 2.0, -2.0], [3.0, 3.0, -3.0, 3.0]) == pytest.approx(1.5)
    assert compute_phase_drift_l2([2.0, -2.0, 2.0, -2.0], [3.0, 3.0, -3.0, 3.0]) == pytest.approx(2.25)


def test_known_ratio_varying_inputs():
    v_r = np.array([100.0, -300.0, 200.0])      # mean|.| = 200, sum(.^2) = 140000
    v_t = np.array([50.0, 150.0, 100.0])        # mean|.| = 100, sum(.^2) = 35000
    assert compute_phase_drift(v_r, v_t, norm="l1") == pytest.approx(0.5)
    assert compute_phase_drift(v_r, v_t, norm="l2") == pytest.approx(0.25)


def test_equal_magnitudes_give_unity():
    v = np.array([10.0, -20.0, 30.0, -40.0])
    assert compute_phase_drift(v, v) == pytest.approx(1.0)
    assert compute_phase_drift(v, -v) == pytest.approx(1.0)
    assert compute_phase_drift(v, v, norm="l2") == pytest.approx(1.0)


def test_isotropic_baseline_analytic_limit():
    rng = np.random.default_rng(2026)
    n = 400_000
    s = 150.0
    v_r = rng.normal(0.0, s, n)
    v_t = np.hypot(rng.normal(0.0, s, n), rng.normal(0.0, s, n))
    assert compute_phase_drift(v_r, v_t, norm="l1") == pytest.approx(ISOTROPIC_BASELINE_L1, rel=0.01)
    assert compute_phase_drift(v_r, v_t, norm="l2") == pytest.approx(ISOTROPIC_BASELINE_L2, rel=0.01)


def test_sign_invariance_uses_absolute_values():
    v_r = np.array([120.0, -80.0, 50.0, -250.0])
    v_t = np.array([30.0, 90.0, -60.0, 10.0])
    base = compute_phase_drift(v_r, v_t)
    assert compute_phase_drift(-v_r, v_t) == pytest.approx(base)
    assert compute_phase_drift(v_r, -v_t) == pytest.approx(base)
    assert compute_phase_drift(-v_r, -v_t) == pytest.approx(base)


def test_scale_invariance():
    v_r = np.array([120.0, -80.0, 50.0])
    v_t = np.array([30.0, 90.0, -60.0])
    for norm in ("l1", "l2"):
        base = compute_phase_drift(v_r, v_t, norm=norm)
        assert compute_phase_drift(7.5 * v_r, 7.5 * v_t, norm=norm) == pytest.approx(base)


def test_accepts_python_lists_and_returns_float():
    result = compute_phase_drift([1.0, 2.0], [2.0, 4.0])
    assert isinstance(result, float)
    assert result == pytest.approx(2.0)


def test_zero_tangential_gives_zero():
    assert compute_phase_drift([100.0, -50.0], [0.0, 0.0]) == pytest.approx(0.0)
    assert compute_phase_drift([100.0, -50.0], [0.0, 0.0], norm="l2") == pytest.approx(0.0)


def test_zero_mean_radial_raises():
    with pytest.raises(ValueError):
        compute_phase_drift([0.0, 0.0, 0.0], [1.0, 2.0, 3.0], norm="l1")
    with pytest.raises(ValueError):
        compute_phase_drift([0.0, 0.0, 0.0], [1.0, 2.0, 3.0], norm="l2")


def test_invalid_norm_raises():
    with pytest.raises(ValueError):
        compute_phase_drift([1.0, 2.0], [1.0, 2.0], norm="l3")


def test_empty_input_returns_nan_without_raising():
    with np.errstate(all="ignore"):
        result = compute_phase_drift([], [])
    assert np.isnan(result)


def test_bootstrap_supports_l1_and_l2():
    rng = np.random.default_rng(7)
    v_r = rng.normal(0.0, 100.0, 200)
    v_t = np.hypot(rng.normal(0.0, 100.0, 200), rng.normal(0.0, 100.0, 200))
    m1, se1, (lo1, hi1) = bootstrap_phase_drift(v_r, v_t, n_boot=100, random_state=1, norm="l1")
    m2, se2, (lo2, hi2) = bootstrap_phase_drift(v_r, v_t, n_boot=100, random_state=1, norm="l2")
    assert lo1 < m1 < hi1 and se1 > 0
    assert lo2 < m2 < hi2 and se2 > 0
    assert m2 > m1


@pytest.mark.parametrize("seed", [0, 1, 2, 3, 4])
def test_non_negative_for_random_inputs(seed):
    rng = np.random.default_rng(seed)
    v_r = rng.normal(0.0, 200.0, 500)
    v_t = np.abs(rng.normal(0.0, 200.0, 500)) * rng.choice([-1.0, 1.0], 500)
    phi = compute_phase_drift(v_r, v_t)
    assert np.isfinite(phi)
    assert phi >= 0.0


def test_void_kinematics_summary_marks_observational_phi_d_as_na():
    import csv
    csv_path = os.path.join(
        os.path.dirname(__file__), "..", "data", "processed", "void_kinematics_summary.csv"
    )
    with open(csv_path, newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    assert len(rows) == 10
    for row in rows:
        assert row["phi_d"] == "N/A"
        assert row["phi_d_err"] == "N/A"
        assert "TNG-only" in row["phi_d_scope"]
