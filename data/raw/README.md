# Raw Catalog Data Access

Due to GitHub file size constraints, large raw astronomical catalogs are not tracked directly in this repository.

### 1. Cosmicflows-4 (CF4) Extragalactic Distance Database (EDD)
* **Source:** Tully et al. (2023)
* **Access Portal:** [http://edd.ifa.hawaii.edu/](http://edd.ifa.hawaii.edu/)
* **Files Needed:** CF4 full group table (`cf4_groups.csv`) and Baryonic Tully-Fisher relation table (`cf4_btf.csv`).

### 2. DESI Data Release 1 (DR1)
* **Source:** DESI Collaboration (2024)
* **Access Portal:** [https://data.desi.lbl.gov/public/dr1/](https://data.desi.lbl.gov/public/dr1/)
* **Catalog:** Luminous Red Galaxy (LRG) value-added catalogs ($z \le 0.5$).

### 3. SPARC Galaxy Database & External sSFR Provenance
* **Source:** Lelli, McGaugh & Schombert (2016), *AJ*, 152, 157 (`doi:10.3847/0004-6256/152/6/157`), 175 late-type disk galaxies.
* **Official Columns Used:** Spitzer $3.6\,\mu\text{m}$ luminosity ($L_{[3.6]}$), stellar mass-to-light ratio ($\Upsilon^{3.6}$), and H\,\textsc{i} cold-gas mass ($M_{\text{HI}}$) for computing the cold gas fraction $f_{\text{gas}}$.
* **External `sSFR` Cross-Match Requirement:** The official SPARC table does **not** include an `sSFR` column. Specific star-formation rates (`sSFR`) used in the Galaxy Structural Maturation Index (SMI) PCA must be joined on galaxy identifier (PGC / NGC / UGC name) from an external UV+IR star-formation catalog (e.g., GALEX+WISE / $z0$MGS, Leroy et al. 2019, *ApJS* 244, 24).
* **Tully et al. (2023) CF4 Citation:** *ApJ*, 944, 94 (`doi:10.3847/1538-4357/ac94d8`).
