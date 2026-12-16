#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Audit §8.119 — strates GSE310252 dans les données tenues.

Aucun run pipeline. Inventaire des fichiers tenus, audit des
caractéristiques déposées (series matrix), reconstruction de l'ordre
KRAS depuis la matrice tenue et comparaison aux valeurs du CSV de
flux tenu (§8.109/§8.110). Sortie : audit_8119_report.json.
"""
import gzip
import hashlib
import json
import os
from collections import Counter

import numpy as np
import pandas as pd

PDAC = "/home/hatch/workspace/runs/pdac-v6"
MATRIX = PDAC + "/GSE310252_matrix2log_20251117.txt.gz"
SERIES = PDAC + "/criblage_8109/GSE310252_series_matrix.txt.gz"
FLUX = PDAC + "/pdac_8109_gse310252_fluxes.csv"
OUT = PDAC + "/audit_8119_report.json"

GENES = [  # (symbole, ENSG) — ordre v4, MUCL3 ex-DPCR1 (PROTOCOL_8109)
    ("PGC", "ENSG00000096088"), ("REG4", "ENSG00000134193"),
    ("CLDN18", "ENSG00000066405"), ("MUC17", "ENSG00000169876"),
    ("MUCL3", "ENSG00000168631"), ("CR2", "ENSG00000117322"),
    ("KRT20", "ENSG00000171431"), ("MUC2", "ENSG00000198788"),
    ("GSTM1", "ENSG00000134184"), ("CEACAM5", "ENSG00000105388"),
    ("CLCA1", "ENSG00000016490"), ("MUC16", "ENSG00000181143"),
]
KRAS_ENSG = "ENSG00000133703"


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    rep = {}

    # 1. Inventaire des fichiers GSE310252 tenus (hors résultats de runs)
    inv = []
    for root, dirs, files in os.walk(PDAC):
        dirs[:] = [d for d in dirs if not d.startswith("results_fast")]
        for fn in files:
            if ("310252" in fn or "8109" in fn or "8110" in fn) and "8119" not in fn:
                p = os.path.join(root, fn)
                inv.append({"path": os.path.relpath(p, PDAC),
                            "bytes": os.path.getsize(p)})
    rep["inventaire"] = sorted(inv, key=lambda x: x["path"])

    # 2. Series matrix : lignes !Sample_* et !Series_supplementary_file
    sample_rows = {}
    suppl = []
    with gzip.open(SERIES, "rt", errors="replace") as f:
        for line in f:
            if line.startswith("!Series_supplementary_file"):
                suppl.append(line.rstrip("\n").split("\t", 1)[1].strip().strip('"'))
            elif line.startswith("!Sample_"):
                parts = line.rstrip("\n").split("\t")
                key = parts[0]
                vals = [p.strip().strip('"') for p in parts[1:]]
                sample_rows[key] = vals
    rep["series_supplementary_files"] = suppl
    rep["sample_rows"] = {}
    for k, vals in sorted(sample_rows.items()):
        c = Counter(vals)
        rep["sample_rows"][k] = {
            "n_values": len(vals),
            "n_distinct": len(c),
            "top": c.most_common(5),
        }

    titles = sample_rows.get("!Sample_title", [])
    rep["n_titles"] = len(titles)

    # 3. Matrice : colonnes et lignes des gènes requis
    needed = {e: s for s, e in GENES}
    needed[KRAS_ENSG] = "KRAS"
    rows = {}
    header = None
    with gzip.open(MATRIX, "rt", errors="replace") as f:
        for line in f:
            parts = line.rstrip("\n").split("\t")
            if header is None:
                header = [p.strip().strip('"') for p in parts]
                continue
            gene = parts[0].strip().strip('"')
            if gene in needed:
                rows[needed[gene]] = [float(x) for x in parts[1:]]
    rep["matrix_header_first"] = header[:3]
    rep["matrix_n_columns"] = len(header) - 1
    rep["matrix_columns_equal_titles"] = (header[1:] == titles)
    rep["genes_found"] = sorted(rows.keys())

    # 4. Reconstruction ordre KRAS croissant et comparaison au CSV tenu
    kras = np.array(rows["KRAS"])
    order = np.argsort(kras, kind="stable")
    flux = pd.read_csv(FLUX)
    rep["flux_shape"] = list(flux.shape)
    rep["flux_columns"] = list(flux.columns)
    maxdiff = 0.0
    for sym, _ in GENES:
        recon = np.array(rows[sym])[order]
        maxdiff = max(maxdiff, float(np.max(np.abs(recon - flux[sym].values))))
    rep["ordre_kras_maxdiff"] = maxdiff
    rep["kras_sorted"] = bool(np.all(np.diff(kras[order]) >= 0))
    rep["step_is_0_117"] = bool((flux["step"].values == np.arange(118)).all())

    # 5. Empreintes
    rep["sha256"] = {
        "matrice": sha(MATRIX),
        "series_matrix": sha(SERIES),
        "flux_csv": sha(FLUX),
        "pipeline_v62": sha("/home/hatch/workspace/runs/biophysique-hp35/universal_v6.2.0_cohen.py"),
        "builder_895": sha(PDAC + "/nulls_lot_next/scripts/build_null_895_stratifie.py"),
    }

    with open(OUT, "w") as f:
        json.dump(rep, f, indent=2, ensure_ascii=False)
    print(json.dumps({k: rep[k] for k in
                      ["series_supplementary_files", "n_titles",
                       "matrix_n_columns", "matrix_columns_equal_titles",
                       "genes_found", "flux_shape", "ordre_kras_maxdiff",
                       "kras_sorted", "step_is_0_117"]}, indent=2))
    print("Sample rows distinct counts:")
    for k, v in rep["sample_rows"].items():
        print(f"  {k}: n={v['n_values']} distinct={v['n_distinct']} top={v['top'][:2]}")


if __name__ == "__main__":
    main()
