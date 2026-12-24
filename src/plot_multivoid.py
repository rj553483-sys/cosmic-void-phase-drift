"""
Multi-void summary figure generator.

Note (v1.6.0 peer-review reconciliation):
The 3D phase-drift ratio Phi_D = <||v_t||> / <|v_r|> requires full 3D velocity
vectors and is evaluated in IllustrisTNG (TNG-only). Observational Cosmicflows-4
voids provide line-of-sight velocities only, so `phi_d` and `phi_d_err` are
marked `N/A` in `data/processed/void_kinematics_summary.csv`. When observational
`phi_d` values are N/A, this script plots the observational dispersion tensor
ratio (`tensor_ratio` +/- `tensor_ratio_err`) across the N=10 local voids.
"""

import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# Load processed summary data
df = pd.read_csv("data/processed/void_kinematics_summary.csv", na_values=["N/A"])
phi_numeric = pd.to_numeric(df["phi_d"], errors="coerce")

plt.figure(figsize=(9, 5.5))

if phi_numeric.notna().any():
    valid = df[phi_numeric.notna()].copy()
    plt.axhline(y=np.pi / 2, color="black", linestyle="--", label=r"Isotropic Baseline ($\pi/2 \approx 1.571$)")
    plt.errorbar(
        valid["void_id"].str.replace("_", " "),
        pd.to_numeric(valid["phi_d"]),
        yerr=pd.to_numeric(valid["phi_d_err"]),
        fmt="o",
        color="crimson",
        ecolor="black",
        elinewidth=1.2,
        capsize=4,
        label=r"Phase-Drift Ratio ($\Phi_D$) $\pm$ Bootstrap Std"
    )
    plt.title("Multi-Void Boundary Kinematics Survey\nPhase-Drift Ratio (3D Simulation / TNG Benchmark)")
    plt.ylabel(r"Phase-Drift Ratio $\Phi_D = \langle\|V_t\|\rangle / \langle|V_r|\rangle$")
    plt.ylim(0.5, 2.5)
else:
    plt.errorbar(
        df["void_id"].str.replace("_", " "),
        df["tensor_ratio"],
        yerr=df["tensor_ratio_err"],
        fmt="o",
        color="crimson",
        ecolor="black",
        elinewidth=1.2,
        capsize=4,
        label=r"Observational Tensor Ratio $\pm$ Bootstrap Std ($\Phi_D$ is TNG-only)"
    )
    plt.title("Multi-Void Boundary Kinematics Survey ($N=10$ Local CF4 Voids)\nObservational Dispersion Tensor Ratio ($\Phi_D$ is TNG-only)")
    plt.ylabel("Dispersion Tensor Ratio")

plt.xlabel("Void Sample Index")
plt.grid(True, linestyle=":", alpha=0.6)
plt.legend(loc="upper right")
plt.tight_layout()

plt.savefig("paper/figures/Figure_6_multivoid_analysis.png", dpi=300)
print("Saved Figure_6_multivoid_analysis.png successfully.")
