#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Audit + strates §8.120 — GSE205154, devenir métastatique.

Reconstruit l'ordre KRAS depuis la matrice TPM déposée, vérifie le CSV
de flux §8.117 valeur par valeur (écart max), attache la strate de
devenir métastatique par spécimen (transcriptions auditées
audit_8120_specimens_transcription.csv +
audit_8120_patients_cohort_transcription.csv), écrit
strates_8120_gse205154.csv (step,strate) + audit_8120_report.json.
Aucun run pipeline ici. Arrêt si une porte échoue.
"""
import csv
import gzip
import hashlib
import json
from collections import Counter

import pandas as pd

BASE = "/home/hatch/workspace/runs/pdac-v6"
MATRIX = f"{BASE}/criblage_8115/GSE205154_Gene_Level_TPM_Estimates.txt.gz"
SERIES = f"{BASE}/criblage_8115/GSE205154_series_matrix.txt.gz"
FLUX = f"{BASE}/pdac_8117_gse205154_fluxes.csv"
SPEC_TR = f"{BASE}/audit_8120_specimens_transcription.csv"
PAT_TR = f"{BASE}/audit_8120_patients_cohort_transcription.csv"
OUT_STRATES = f"{BASE}/strates_8120_gse205154.csv"
OUT_REPORT = f"{BASE}/audit_8120_report.json"
SHA_MATRIX = "686582f0c00467de844d9ee93356e192da2c03c047f804f2b9d5270c4b62f152"
SHA_SERIES = "9df141a429da8a69984a71c72a4bbbeba910c8f0f7264df05ae596165daf172b"
SHA_FLUX = "847b3e847a6f030c90191e2876331b433a4ff24e940b0d1b01ed87d949cfdf9f"
GENES = ["PGC", "REG4", "CLDN18", "MUC17", "MUCL3", "CR2", "KRT20",
         "MUC2", "GSTM1", "CEACAM5", "CLCA1", "MUC16"]


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


def patient_of(specimen):
    return "-".join(specimen.split("-")[:2])


def strate_of(row):
    if row["liver_present"] == "1":
        return "foie"
    if row["lung_present"] == "1":
        return "poumon_sans_foie"
    return "ni_foie_ni_poumon_documente"


assert sha256(MATRIX) == SHA_MATRIX, "SHA matrice != gel §8.117"
assert sha256(SERIES) == SHA_SERIES, "SHA série != gel §8.117"
assert sha256(FLUX) == SHA_FLUX, "SHA flux §8.117 != gel"

# --- GEO : titres + caractéristiques (même lecture que §8.117) ---
titles, chars = None, []
with gzip.open(SERIES, "rt", errors="replace") as f:
    for line in f:
        parts = line.rstrip("\n").split("\t")
        if parts[0] == "!Sample_title":
            titles = [t.strip().strip('"') for t in parts[1:]]
        elif parts[0] == "!Sample_characteristics_ch1":
            chars.append([t.strip().strip('"') for t in parts[1:]])
        elif line.startswith("!series_matrix_table_begin"):
            break
assert titles and len(titles) == 289 and len(chars) >= 2
geo = {t: (chars[0][i].replace("tumor type: ", ""),
           chars[1][i].replace("tissue: ", ""))
       for i, t in enumerate(titles)}
primary = [t for t in titles if geo[t] == ("Primary", "Pancreas")]
assert len(primary) == 218, len(primary)

# --- Transcription spécimens : portes ---
spec = list(csv.DictReader(open(SPEC_TR)))
assert len(spec) == 289, len(spec)
ids = [r["specimen"] for r in spec]
assert len(set(ids)) == 289 and set(ids) == set(titles), "IDs != GEO"
mismatch_prim = [r["specimen"] for r in spec
                 if geo[r["specimen"]][0] == "Primary"
                 and (r["tumor_type"], r["site"]) != geo[r["specimen"]]]
assert not mismatch_prim, mismatch_prim
mismatch_met_site = sorted(
    (r["specimen"], r["site"], geo[r["specimen"]][1]) for r in spec
    if geo[r["specimen"]][0] == "Met" and r["site"] != geo[r["specimen"]][1])
prim_spec = [r for r in spec if (r["tumor_type"], r["site"]) == ("Primary", "Pancreas")]
assert len(prim_spec) == 218
assert set(r["specimen"] for r in prim_spec) == set(primary)

# --- Transcription patients/cohorte : porte croisée ---
pat = {r["patient"]: r["cohort"] for r in csv.DictReader(open(PAT_TR))}
assert Counter(pat.values()) == {"Liver": 130, "Lung": 35}, Counter(pat.values())
expected = {"foie": "Liver", "poumon_sans_foie": "Lung",
            "ni_foie_ni_poumon_documente": None}
cross_bad = []
for r in spec:
    exp = expected[strate_of(r)]
    got = pat.get(patient_of(r["specimen"]))
    if got != exp:
        cross_bad.append((r["specimen"], strate_of(r), got))
assert not cross_bad, cross_bad

# --- Reconstruction KRAS + vérification du CSV de flux ---
df = pd.read_csv(MATRIX, sep="\t")
assert set(df.columns[5:]) == set(titles)
rows = {}
for sym in GENES + ["KRAS"]:
    sub = df[df["hgnc_symbol"] == sym]
    assert len(sub) == 1, (sym, len(sub))
    rows[sym] = sub.iloc[0][primary].astype(float)
kras = rows["KRAS"]
order = list(kras.sort_values(kind="stable").index)
flux = pd.read_csv(FLUX)
assert list(flux.columns) == ["step"] + GENES and len(flux) == 218
assert flux["step"].tolist() == list(range(218))
maxdiff = 0.0
for sym in GENES:
    rebuilt = rows[sym].loc[order].to_numpy()
    maxdiff = max(maxdiff, float(abs(rebuilt - flux[sym].to_numpy()).max()))
assert maxdiff < 1e-9, maxdiff

# --- Strates alignées sur step ---
spec_by_id = {r["specimen"]: r for r in prim_spec}
strates = [strate_of(spec_by_id[t]) for t in order]
counts = Counter(strates)
assert set(counts) == {"foie", "poumon_sans_foie", "ni_foie_ni_poumon_documente"}
assert min(counts.values()) >= 10, counts
with open(OUT_STRATES, "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["step", "strate"])
    for i, s in enumerate(strates):
        w.writerow([i, s])

patients_by_strate = {}
for s in sorted(counts):
    ps = [patient_of(t) for t, st in zip(order, strates) if st == s]
    patients_by_strate[s] = {"specimens": len(ps), "patients": len(set(ps)),
                             "dup_patients": sorted(k for k, v in Counter(ps).items() if v > 1)}
kras_sorted = [float(kras[t]) for t in order]
report = {
    "sha_matrix": SHA_MATRIX, "sha_series": SHA_SERIES, "sha_flux": SHA_FLUX,
    "sha_specimens_transcription": sha256(SPEC_TR),
    "sha_patients_transcription": sha256(PAT_TR),
    "n_specimens_geo": 289, "n_primary_pancreas": 218, "n_met_excluded": 71,
    "transcription_ids_match_geo": True,
    "primary_type_site_mismatches": 0,
    "met_site_mismatches_geo_vs_supplement": mismatch_met_site,
    "cross_sheet_mismatches": 0,
    "cohort_lists": {"Liver": 130, "Lung": 35, "blank_rows_165_421": 257},
    "liver_or_lung_primaries": counts["foie"] + counts["poumon_sans_foie"],
    "both_liver_lung_primaries": sum(
        1 for r in prim_spec if r["liver_present"] == "1" and r["lung_present"] == "1"),
    "flux_reconstruction_max_abs_diff": maxdiff,
    "strata_counts": dict(counts),
    "patients_by_strate": patients_by_strate,
    "kras_order_titles": order,
    "kras_values_sorted": kras_sorted,
    "strates_sha256": sha256(OUT_STRATES),
}
json.dump(report, open(OUT_REPORT, "w"), indent=1, ensure_ascii=False)
print(json.dumps({k: report[k] for k in (
    "strata_counts", "patients_by_strate", "liver_or_lung_primaries",
    "both_liver_lung_primaries", "flux_reconstruction_max_abs_diff",
    "met_site_mismatches_geo_vs_supplement", "strates_sha256")}, indent=1))
print("OK audit §8.120 : portes passées, strates écrites")
