#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Flux §8.117 — GSE205154, 12 flux v4 (MUCL3 ex-DPCR1).
Protocole gelé PROTOCOL_8117_gse205154.md (SHA 5d8ac6b3...).
Vérifie SHA matrice+série, sélection Primary/Pancreas par
métadonnées, unicité hgnc_symbol, écrit CSV trié KRAS."""
import gzip, hashlib, json
import pandas as pd

BASE = "/home/hatch/workspace/runs/pdac-v6"
MATRIX = f"{BASE}/criblage_8115/GSE205154_Gene_Level_TPM_Estimates.txt.gz"
SERIES = f"{BASE}/criblage_8115/GSE205154_series_matrix.txt.gz"
SHA_MATRIX = "686582f0c00467de844d9ee93356e192da2c03c047f804f2b9d5270c4b62f152"
SHA_SERIES = "9df141a429da8a69984a71c72a4bbbeba910c8f0f7264df05ae596165daf172b"
OUT = f"{BASE}/pdac_8117_gse205154_fluxes.csv"
GENES = ["PGC","REG4","CLDN18","MUC17","MUCL3","CR2","KRT20","MUC2",
         "GSTM1","CEACAM5","CLCA1","MUC16"]

def sha256(p):
    h = hashlib.sha256()
    with open(p,"rb") as f:
        for c in iter(lambda: f.read(1<<20), b""): h.update(c)
    return h.hexdigest()

assert sha256(MATRIX) == SHA_MATRIX, "SHA matrice != gel"
assert sha256(SERIES) == SHA_SERIES, "SHA série != gel"
titles, chars = None, []
with gzip.open(SERIES,"rt",errors="replace") as f:
    for line in f:
        parts = line.rstrip("\n").split("\t")
        if parts[0] == "!Sample_title":
            titles = [t.strip().strip('"') for t in parts[1:]]
        elif parts[0] == "!Sample_characteristics_ch1":
            chars.append([t.strip().strip('"') for t in parts[1:]])
        elif line.startswith("!series_matrix_table_begin"):
            break
assert titles and len(titles) == 289 and len(chars) >= 2
primary = [t for t,a,b in zip(titles,chars[0],chars[1])
           if a == "tumor type: Primary" and b == "tissue: Pancreas"]
assert len(primary) == 218, len(primary)
df = pd.read_csv(MATRIX, sep="\t")
assert set(df.columns[5:]) == set(titles), "colonnes matrice != titres"
report = {"shape": list(df.shape), "n_primary": len(primary), "genes": {}}
rows = {}
for sym in GENES + ["KRAS"]:
    sub = df[df["hgnc_symbol"] == sym]
    report["genes"][sym] = {"n_rows": int(len(sub)),
        "ensg": sub["ensembl_gene_id"].tolist(),
        "n_missing_primary": int(sub[primary].isna().sum().sum()) if len(sub) else None}
    assert len(sub) == 1, (sym, len(sub))
    assert sub[primary].isna().sum().sum() == 0, sym
    rows[sym] = sub.iloc[0][primary].astype(float)
flux = pd.DataFrame({sym: rows[sym] for sym in GENES})
kras = rows["KRAS"]
order = kras.sort_values(kind="stable").index
flux = flux.loc[order].reset_index(drop=True)
flux.insert(0, "step", range(len(flux)))
assert len(flux) == 218 and flux.isna().sum().sum() == 0
flux.to_csv(OUT, index=False)
report["out"] = OUT; report["out_sha256"] = sha256(OUT)
report["kras_order_titles"] = list(order)
report["kras_values_sorted"] = [float(kras[t]) for t in order]
with open(f"{BASE}/build_fluxes_8117_report.json","w") as f:
    json.dump(report, f, indent=1)
print(json.dumps({k: report[k] for k in ("shape","n_primary","out","out_sha256")}, indent=1))
print("OK 218/218 cas complets, 12/12 + KRAS")
