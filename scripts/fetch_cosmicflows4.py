#!/usr/bin/env python3
"""Fetch the public Cosmicflows-4 galaxy-group catalog (Tully et al. 2023) from VizieR.

Source catalog : VizieR J/ApJ/944/94, table "groups"
                 (CF4 Table 3 "Distances of galaxy groups" + Table 4 "peculiar velocities")
Reference      : Tully, Kourkchi, Courtois et al. 2023, ApJ 944, 94, doi:10.3847/1538-4357/ac94d8
VizieR DOI     : doi:10.26093/cds/vizier.19440094

Outputs (written under the repository root):
  data/external/cf4_groups_dist_le_150mpc.csv   documented slice: groups with Dist <= 150 Mpc,
                                                selected columns, original VizieR values only
  data/external/cf4_groups_provenance.json      exact query URL, UTC download timestamp,
                                                SHA-256 of the raw VizieR response (and a
                                                timestamp-independent content hash) and of the slice

Usage:
  python scripts/fetch_cosmicflows4.py                 # download from VizieR
  python scripts/fetch_cosmicflows4.py --from-file X   # rebuild the slice from a saved raw TSV

Standard library only (no network access is needed by the unit tests, which parse the
committed slice).
"""
from __future__ import annotations

import argparse
import csv
import datetime as _dt
import hashlib
import io
import json
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "data" / "external"
SLICE_PATH = OUT_DIR / "cf4_groups_dist_le_150mpc.csv"
PROV_PATH = OUT_DIR / "cf4_groups_provenance.json"

TABLE = "J/ApJ/944/94/groups"
# The CDS main host (vizier.cds.unistra.fr) returned HTTP 404 "Page unavailable" from our
# environment on 2026-12-24; the CfA mirror serves the identical VizieR ASU service.
QUERY_URLS = [
    "https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=J/ApJ/944/94/groups&-out.max=unlimited&-out.all",
    "https://vizier.cds.unistra.fr/viz-bin/asu-tsv?-source=J/ApJ/944/94/groups&-out.max=unlimited&-out.all",
]
EXPECTED_ROWS = 38053  # VizieR metadata: #INFO nrows=38053
DIST_MAX_MPC = 150.0
COLUMNS = [
    "1PGC", "Ngal", "DMzp", "e_DMzp", "Dist", "Vcmb", "V3k", "fV3k",
    "Vpec", "GLON", "GLAT", "SGL", "SGB", "SGX", "SGY", "SGZ",
]
INT_COLUMNS = {"1PGC", "Ngal", "Vcmb", "V3k", "fV3k", "Vpec", "SGX", "SGY", "SGZ"}


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def parse_vizier_tsv(text: str) -> list[dict[str, str]]:
    """Parse a VizieR ASU TSV response into a list of rows (strings, stripped)."""
    lines = [ln for ln in text.splitlines() if ln and not ln.startswith("#")]
    header_idx = next((i for i, ln in enumerate(lines) if ln.split("\t")[0].strip() == "recno"), None)
    if header_idx is None:
        raise ValueError("VizieR TSV header line starting with 'recno' not found")
    header = [h.strip() for h in lines[header_idx].split("\t")]
    rows: list[dict[str, str]] = []
    # header is followed by a units line and a dashed separator line
    for ln in lines[header_idx + 1:]:
        cells = [c.strip() for c in ln.split("\t")]
        if len(cells) != len(header):
            continue
        if not cells[0].isdigit():  # units / separator lines
            continue
        rows.append(dict(zip(header, cells)))
    missing = [c for c in COLUMNS if c not in header]
    if missing:
        raise ValueError(f"missing expected CF4 columns: {missing}")
    return rows


def select_slice(rows: list[dict[str, str]], dist_max: float = DIST_MAX_MPC) -> list[dict[str, str]]:
    out = []
    for r in rows:
        if r["Dist"] == "":
            continue
        if float(r["Dist"]) <= dist_max:
            rec = {}
            for c in COLUMNS:
                v = r[c]
                if v != "" and c in INT_COLUMNS:
                    v = str(int(float(v)))
                rec[c] = v
            out.append(rec)
    out.sort(key=lambda r: int(r["1PGC"]))
    return out


def slice_to_csv_bytes(rows: list[dict[str, str]]) -> bytes:
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=COLUMNS, lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    return buf.getvalue().encode("utf-8")


def content_sha256(raw: bytes) -> str:
    """SHA-256 of the VizieR response with its two per-request timestamp header lines removed.

    VizieR stamps each response with the query date ('#    Date:' and '#INFO request_date='),
    so the byte hash of the raw response changes between identical downloads. The content
    hash is stable and is the value to compare when re-running this script.
    """
    keep = [
        ln for ln in raw.split(b"\n")
        if not ln.startswith(b"#    Date:") and not ln.startswith(b"#INFO\trequest_date=")
    ]
    return sha256_bytes(b"\n".join(keep))


def download() -> tuple[bytes, str, str]:
    last_err = None
    for url in QUERY_URLS:
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "cosmic-void-phase-drift/cf4-fetch"})
            with urllib.request.urlopen(req, timeout=300) as resp:
                data = resp.read()
            if b"recno" not in data[:20000]:
                raise RuntimeError("response does not look like a VizieR TSV table")
            ts = _dt.datetime.now(_dt.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")
            return data, url, ts
        except Exception as exc:  # noqa: BLE001
            last_err = exc
            print(f"download failed for {url}: {exc}", file=sys.stderr)
    raise SystemExit(f"all VizieR endpoints failed: {last_err}")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--from-file", type=Path, help="parse a previously downloaded raw VizieR TSV instead of downloading")
    ap.add_argument("--timestamp", help="UTC download timestamp to record when using --from-file")
    ap.add_argument("--source-url", default=QUERY_URLS[0], help="source URL to record when using --from-file")
    args = ap.parse_args()

    if args.from_file:
        raw = args.from_file.read_bytes()
        url = args.source_url
        ts = args.timestamp or "unknown"
    else:
        raw, url, ts = download()

    rows = parse_vizier_tsv(raw.decode("utf-8"))
    if len(rows) != EXPECTED_ROWS:
        print(f"WARNING: parsed {len(rows)} rows, VizieR metadata lists {EXPECTED_ROWS}", file=sys.stderr)
    sl = select_slice(rows)
    csv_bytes = slice_to_csv_bytes(sl)

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    SLICE_PATH.write_bytes(csv_bytes)
    prov = {
        "dataset": "Cosmicflows-4 galaxy groups: distances (Table 3) and peculiar velocities (Table 4)",
        "reference": "Tully, Kourkchi, Courtois et al. 2023, ApJ 944, 94",
        "reference_doi": "10.3847/1538-4357/ac94d8",
        "vizier_catalog": "J/ApJ/944/94",
        "vizier_table": TABLE,
        "vizier_doi": "10.26093/cds/vizier.19440094",
        "source_url": url,
        "download_timestamp_utc": ts,
        "raw_response_sha256": sha256_bytes(raw),
        "raw_response_bytes": len(raw),
        "raw_content_sha256_excluding_query_timestamps": content_sha256(raw),
        "raw_rows_parsed": len(rows),
        "raw_rows_vizier_metadata": EXPECTED_ROWS,
        "slice_file": SLICE_PATH.relative_to(ROOT).as_posix(),
        "slice_selection": f"Dist <= {DIST_MAX_MPC} Mpc (Dist = luminosity distance from DMzp, as tabulated by VizieR)",
        "slice_rows": len(sl),
        "slice_columns": COLUMNS,
        "slice_sha256": sha256_bytes(csv_bytes),
        "slice_bytes": len(csv_bytes),
        "column_units": {
            "DMzp": "mag", "e_DMzp": "mag", "Dist": "Mpc",
            "Vcmb": "km/s", "V3k": "km/s (CMB frame)", "fV3k": "km/s", "Vpec": "km/s",
            "GLON": "deg", "GLAT": "deg", "SGL": "deg", "SGB": "deg",
            "SGX": "km/s (supergalactic Cartesian, observed-velocity units)",
            "SGY": "km/s (supergalactic Cartesian, observed-velocity units)",
            "SGZ": "km/s (supergalactic Cartesian, observed-velocity units)",
        },
        "notes": [
            "Values are copied verbatim from the VizieR table (whitespace stripped; integer columns normalized to integer text). No values were altered, imputed, or derived.",
            "SGX/SGY/SGZ are in observed-velocity units (km/s), not Mpc, per the VizieR column descriptions.",
            "Vpec is the CF4 peculiar velocity using the ramp of Eq. 11 of Tully et al. (2023).",
            "This slice is the raw public CF4 group catalog restricted by distance; it is not a void catalog and no void finding has been applied to it.",
        ],
    }
    PROV_PATH.write_text(json.dumps(prov, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"parsed {len(rows)} CF4 groups; wrote {len(sl)} rows with Dist <= {DIST_MAX_MPC} Mpc to {SLICE_PATH.relative_to(ROOT)}")
    print(f"raw sha256   {prov['raw_response_sha256']}")
    print(f"slice sha256 {prov['slice_sha256']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
