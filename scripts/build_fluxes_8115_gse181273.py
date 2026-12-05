#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Flux §8.115 — GSE181273, 12 flux v4 (MUCL3 ex-DPCR1).
Protocole gelé PROTOCOL_8115_gse181273.md (SHA 1e51ff27...).
Vérifie SHA matrice, portes, unicité ENSG (version .N retirée),
ordre colonnes = titres matrice série, écrit le CSV trié KRAS.
"""
import gzip, hashlib, json, sys
import pandas as pd

BASE = "/home/hatch/workspace/runs/pdac-v6"
MATRIX = f"{BASE}/criblage_8115/GSE181273_PDAC.TPM.rawdata.txt.gz"
SERIES = f"{BASE}/criblage_8115/GSE181273_series_matrix.txt.gz"
SHA_MATRIX = "c0d9bd67f9a76620f05ef140a89833f88b29fd70e4508735c599c8bf8e330894"
OUT = f"{BASE}/pdac_8115_gse181273_fluxes.csv"
GENES = [("PGC","ENSG00000096088"),("REG4","ENSG00000134193"),
 ("CLDN18","ENSG00000066405"),("MUC17","ENSG00000169876"),
 ("MUCL3","ENSG00000168631"),("CR2","ENSG00000117322"),
 ("KRT20","ENSG00000171431"),("MUC2","ENSG00000198788"),
 ("GSTM1","ENSG00000134184"),("CEACAM5","ENSG00000105388"),
 ("CLCA1","ENSG00000016490"),("MUC16","ENSG00000181143")]
KRAS = "ENSG00000133703"

def sha256(p):
    h = hashlib.sha256()
    with open(p,"rb") as f:
        for c in iter(lambda: f.read(1<<20), b""): h.update(c)
    return h.hexdigest()

assert sha256(MATRIX) == SHA_MATRIX, "SHA matrice != gel"
# titres matrice série
titles = None
with gzip.open(SERIES,"rt") as f:
    for line in f:
        if line.startswith("!Sample_title"):
            titles = [t.strip().strip('"') for t in line.rstrip("\n").split("\t")[1:]]
            break
assert titles and len(titles) == 61, titles
df = pd.read_csv(MATRIX, sep="\t", index_col=0)
assert list(df.columns) == titles, "colonnes != titres série"
assert df.shape[1] == 61
df.index = [str(i).split(".")[0] for i in df.index]
report = {"shape": list(df.shape), "genes": {}}
rows = {}
for sym, ensg in GENES + [("KRAS", KRAS)]:
    sub = df.loc[[ensg]] if ensg in df.index else df.iloc[0:0]
    report["genes"][sym] = {"ensg": ensg, "n_rows": int(len(sub)),
        "n_missing": int(sub.isna().sum().sum()) if len(sub) else None}
    assert len(sub) == 1, (sym, len(sub))
    assert sub.isna().sum().sum() == 0, sym
    rows[sym] = sub.iloc[0].astype(float)
flux = pd.DataFrame({sym: rows[sym] for sym,_ in GENES})
kras = rows["KRAS"]
order = kras.sort_values(kind="stable").index
flux = flux.loc[order].reset_index(drop=True)
flux.insert(0, "step", range(len(flux)))
assert len(flux) == 61 and flux.isna().sum().sum() == 0
flux.to_csv(OUT, index=False)
report["out"] = OUT; report["out_sha256"] = sha256(OUT)
report["kras_order_titles"] = list(order)
report["kras_values_sorted"] = [float(kras[t]) for t in order]
with open(f"{BASE}/build_fluxes_8115_report.json","w") as f:
    json.dump(report, f, indent=1)
print(json.dumps({k: report[k] for k in ("shape","out","out_sha256")}, indent=1))
print("OK 61/61 cas complets, 12/12 + KRAS")
