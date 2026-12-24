"""
Core Phase-Drift (Phi_D) Kinematic Estimator.

Calculates momentum/energy partitioning between 2D transverse shear (v_t) and
1D radial expansion (v_r) relative to a cosmic void centroid.

Two mathematically distinct definitions are supported and explicitly labelled:

- L1 amplitude ratio (default, norm="l1"):
      Phi_D^(L1) = <||v_t||> / <|v_r|>
  For an isotropic 3D Gaussian velocity field with component dispersion sigma,
  ||v_t|| ~ Rayleigh(sigma) has mean sigma*sqrt(pi/2) and |v_r| ~ HalfNormal(sigma)
  has mean sigma*sqrt(2/pi), giving an exact isotropic baseline of:
      Phi_D,iso^(L1) = pi / 2  (~ 1.5708).

- L2 kinetic-energy ratio (norm="l2"):
      Phi_D^(L2) = sum(||v_t||^2) / sum(v_r^2) = <||v_t||^2> / <v_r^2>
  For an isotropic 3D Gaussian velocity field, E[||v_t||^2] = 2*sigma^2 and
  E[v_r^2] = sigma^2, giving an exact isotropic baseline of:
      Phi_D,iso^(L2) = 2.0.

Note: Direct 3D evaluation of Phi_D requires full 3D velocity vectors (available
in cosmological simulations such as IllustrisTNG100-1). Line-of-sight peculiar
velocity catalogs such as Cosmicflows-4 provide only 1D radial projections
v_los; see src/cf4_real_void_analysis.py for the LOS-projected limb-to-cap
estimator R_LOS^(L1) and R_LOS^(L2) with isotropic baseline 1.0.
"""

import numpy as np

ISOTROPIC_BASELINE_L1 = float(np.pi / 2.0)
ISOTROPIC_BASELINE_L2 = 2.0


def compute_phase_drift(v_radial, v_tangential, norm="l1"):
    """
    Compute the phase-drift ratio Phi_D under either the L1 or L2 definition.

    Parameters
    ----------
    v_radial : array-like
        Radial velocity components relative to void centroid (km/s).
    v_tangential : array-like
        2D tangential velocity magnitudes ||v_t|| (km/s).
    norm : {"l1", "l2"}, optional
        "l1" (default) computes <||v_t||> / <|v_r|> (isotropic baseline pi/2).
        "l2" computes sum(||v_t||^2) / sum(v_r^2) (isotropic baseline 2.0).

    Returns
    -------
    float
        Observed phase-drift ratio Phi_D.
    """
    vr = np.asarray(v_radial, dtype=float)
    vt = np.asarray(v_tangential, dtype=float)

    norm_key = str(norm).lower()
    if norm_key == "l1":
        mean_vt = np.mean(np.abs(vt))
        mean_vr = np.mean(np.abs(vr))
        if mean_vr == 0:
            raise ValueError("Mean radial velocity cannot be zero.")
        return float(mean_vt / mean_vr)
    if norm_key == "l2":
        mean_vt2 = np.mean(vt ** 2)
        mean_vr2 = np.mean(vr ** 2)
        if mean_vr2 == 0:
            raise ValueError("Mean squared radial velocity cannot be zero.")
        return float(mean_vt2 / mean_vr2)
    raise ValueError(f"Unsupported norm {norm!r}; expected 'l1' or 'l2'.")


def compute_phase_drift_l2(v_radial, v_tangential):
    """Convenience wrapper for the L2 kinetic-energy ratio Phi_D^(L2)."""
    return compute_phase_drift(v_radial, v_tangential, norm="l2")


def bootstrap_phase_drift(
    v_radial,
    v_tangential,
    n_boot=500,
    random_state=42,
    norm="l1",
):
    """
    Compute bootstrap mean, standard error, and 95% confidence interval for Phi_D.
    """
    vr = np.asarray(v_radial, dtype=float)
    vt = np.asarray(v_tangential, dtype=float)
    rng = np.random.default_rng(random_state)
    n_samples = len(vr)
    boot_ratios = np.empty(n_boot, dtype=float)

    for i in range(n_boot):
        idx = rng.choice(n_samples, size=n_samples, replace=True)
        boot_ratios[i] = compute_phase_drift(vr[idx], vt[idx], norm=norm)

    std_err = float(np.std(boot_ratios))
    ci_lower, ci_upper = np.percentile(boot_ratios, [2.5, 97.5])

    return float(np.mean(boot_ratios)), std_err, (float(ci_lower), float(ci_upper))


if __name__ == "__main__":
    print(f"Theoretical Isotropic Baseline L1 (pi/2): {ISOTROPIC_BASELINE_L1:.4f}")
    print(f"Theoretical Isotropic Baseline L2 (2.0):  {ISOTROPIC_BASELINE_L2:.4f}")
