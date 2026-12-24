"""
Unit tests for src/phase_drift.py::compute_phase_drift.

Phi_D = <||v_t||> / <|v_r|>

Run from the repository root with:  python -m pytest -v tests/
"""

import os
import sys

import numpy as np
import pytest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.phase_drift import compute_phase_drift  # noqa: E402


def test_known_ratio_constant_inputs():
    # mean|vt| = 3, mean|vr| = 2 -> 1.5
    assert compute_phase_drift([2.0, -2.0, 2.0, -2.0], [3.0, 3.0, -3.0, 3.0]) == pytest.approx(1.5)


def test_known_ratio_varying_inputs():
    v_r = np.array([100.0, -300.0, 200.0])      # mean|.| = 200
    v_t = np.array([50.0, 150.0, 100.0])        # mean|.| = 100
    assert compute_phase_drift(v_r, v_t) == pytest.approx(0.5)


def test_equal_magnitudes_give_unity():
    v = np.array([10.0, -20.0, 30.0, -40.0])
    assert compute_phase_drift(v, v) == pytest.approx(1.0)
    assert compute_phase_drift(v, -v) == pytest.approx(1.0)


def test_isotropic_baseline_analytic_limit():
    # Analytic isotropic expectation for Phi_D = <|v_perp|> / <|v_los|> is pi/2.
    # |v_los| ~ |N(0, s)|; |v_perp| ~ Rayleigh(s); ratio of means = pi/2.
    rng = np.random.default_rng(2026)
    n = 400_000
    s = 150.0
    v_r = rng.normal(0.0, s, n)
    v_t = np.hypot(rng.normal(0.0, s, n), rng.normal(0.0, s, n))
    assert compute_phase_drift(v_r, v_t) == pytest.approx(np.pi / 2, rel=0.01)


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
    base = compute_phase_drift(v_r, v_t)
    assert compute_phase_drift(7.5 * v_r, 7.5 * v_t) == pytest.approx(base)


def test_accepts_python_lists_and_returns_float():
    result = compute_phase_drift([1.0, 2.0], [2.0, 4.0])
    assert isinstance(float(result), float)
    assert result == pytest.approx(2.0)


def test_zero_tangential_gives_zero():
    assert compute_phase_drift([100.0, -50.0], [0.0, 0.0]) == pytest.approx(0.0)


def test_zero_mean_radial_raises():
    with pytest.raises(ValueError):
        compute_phase_drift([0.0, 0.0, 0.0], [1.0, 2.0, 3.0])


def test_empty_input_returns_nan_without_raising():
    # Edge case: empty arrays have an undefined (NaN) mean; the estimator
    # currently propagates NaN rather than raising.
    with np.errstate(all="ignore"):
        result = compute_phase_drift([], [])
    assert np.isnan(result)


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
