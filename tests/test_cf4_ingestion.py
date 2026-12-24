"""Tests for the Cosmicflows-4 ingestion parser and the peer-benchmark schema.

These tests read only committed files (no network access).
"""
import csv
import hashlib
import importlib.util
import json
import os
import re

ROOT = os.path.join(os.path.dirname(__file__), "..")
SLICE = os.path.join(ROOT, "data", "external", "cf4_groups_dist_le_150mpc.csv")
PROV = os.path.join(ROOT, "data", "external", "cf4_groups_provenance.json")
BENCH = os.path.join(ROOT, "data", "peer_benchmarks.json")

_spec = importlib.util.spec_from_file_location(
    "fetch_cosmicflows4", os.path.join(ROOT, "scripts", "fetch_cosmicflows4.py")
)
cf4 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(cf4)

# Minimal synthetic VizieR-style TSV exercising header, units, separator and blank cells.
_FIXTURE = (
    "#   VizieR Astronomical Server vizier.cfa.harvard.edu\n"
    "#    Date: 2026-01-01T00:00:00 [V7.6.1]\n"
    "recno\t1PGC\tNgal\tDMzp\te_DMzp\tDist\tVcmb\tV3k\tfV3k\tVpec\tGLON\tGLAT\tSGL\tSGB\tSGX\tSGY\tSGZ\n"
    " \t \t \tmag\tmag\tMpc\tkm/s\tkm/s\tkm/s\tkm/s\tdeg\tdeg\tdeg\tdeg\tkm/s\tkm/s\tkm/s\n"
    "------\t-------\t---\t------\t------\t-----\t-----\t-----\t-----\t-----\t--------\t--------\t--------\t--------\t------\t------\t------\n"
    "     1\t     12\t  1\t34.995\t 0.410\t 99.8\t 6179\t 6179\t 6280\t -468\t 90.1922\t-65.9300\t286.4249\t 11.3510\t  1848\t -6271\t  1312\n"
    "     2\t     14\t  1\t36.095\t 0.380\t165.6\t11474\t11474\t11820\t -244\t101.6600\t-52.5465\t300.8070\t 15.3909\t  5942\t -9967\t  3194\n"
    "     3\t     35\t  1\t29.730\t 0.100\t  8.8\t   28\t   28\t   28\t -510\t112.3102\t-22.3207\t333.3464\t 20.3429\t   518\t   260\t   215\n"
)


def _sha256(path):
    with open(path, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()


def test_parser_reads_vizier_tsv_fixture():
    rows = cf4.parse_vizier_tsv(_FIXTURE)
    assert len(rows) == 3
    assert rows[0]["1PGC"] == "12"
    assert rows[0]["Vpec"] == "-468"
    assert rows[2]["Dist"] == "8.8"


def test_slice_selection_and_integer_normalisation():
    rows = cf4.parse_vizier_tsv(_FIXTURE)
    sl = cf4.select_slice(rows, dist_max=150.0)
    assert [r["1PGC"] for r in sl] == ["12", "35"]  # 165.6 Mpc row excluded; sorted by 1PGC
    assert sl[0]["SGX"] == "1848"


def test_parser_rejects_missing_columns():
    bad = _FIXTURE.replace("\tVpec", "\tVxxx", 1)
    try:
        cf4.parse_vizier_tsv(bad)
    except ValueError:
        return
    raise AssertionError("parser accepted a table without the Vpec column")


def test_committed_cf4_slice_matches_provenance():
    with open(PROV, encoding="utf-8") as fh:
        prov = json.load(fh)
    assert prov["vizier_table"] == "J/ApJ/944/94/groups"
    assert prov["reference_doi"] == "10.3847/1538-4357/ac94d8"
    assert prov["source_url"].startswith("https://vizier.")
    assert prov["raw_rows_parsed"] == 38053
    assert _sha256(SLICE) == prov["slice_sha256"]
    assert os.path.getsize(SLICE) == prov["slice_bytes"]
    with open(SLICE, newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        assert reader.fieldnames == prov["slice_columns"]
        rows = list(reader)
    assert len(rows) == prov["slice_rows"] == 13844


def test_committed_cf4_slice_values_are_physical_and_within_cut():
    with open(SLICE, newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    ids = [int(r["1PGC"]) for r in rows]
    assert ids == sorted(ids)
    assert len(set(ids)) == len(ids)
    for r in rows:
        assert 0.0 < float(r["Dist"]) <= 150.0
        assert 15.0 < float(r["DMzp"]) < 40.0
        assert int(r["Ngal"]) >= 0
    # Spot check: first VizieR row (1PGC 12) values as distributed by VizieR.
    first = next(r for r in rows if r["1PGC"] == "12")
    assert first["Dist"] == "99.8" and first["Vpec"] == "-468" and first["DMzp"] == "34.995"


def test_peer_benchmark_schema():
    with open(BENCH, encoding="utf-8") as fh:
        bench = json.load(fh)
    assert bench["schema_version"]
    ids = set()
    doi_re = re.compile(r"^10\.\d{4,9}/\S+$")
    for b in bench["benchmarks"]:
        for key in ("id", "citation", "doi", "peer_reviewed", "topic", "values"):
            assert key in b, f"{b.get('id')}: missing {key}"
        assert b["id"] not in ids
        ids.add(b["id"])
        assert doi_re.match(b["doi"]), b["doi"]
        assert b["peer_reviewed"] is True
        for v in b["values"]:
            assert "quantity" in v and "value" in v and "source_location" in v
    assert "tully2023_cf4" in ids
    for s in bench["peer_software"]:
        assert s["url"].startswith("https://")
