#!/usr/bin/env python3
"""Audit d'alignement §8.123 — bras secondaire TCGA (IMMUNE/PARP).

Question : les lignes de pdac_tcga_fluxes_v4.csv (ordre = résidu KRAS
croissant), pdac_immune_tcga_fluxes.csv et pdac_tcga_fluxes_parp.csv
(ordre = KRAS brut croissant) désignent-elles les mêmes tumeurs, et
comment importer l'ordre CLDN18 (valeurs résiduelles v4) dans les bras
secondaires sans ambiguïté ?

Méthode : reconstruction déterministe des trois ordres depuis le tarball
Firehose (MD5 gelé), comparaison valeur par valeur aux CSV existants,
jointure par code-barres d'échantillon. Aucune rotation construite ici.
Sorties : audit_8123_alignement.json + alignement_8123_tcga.csv
(sample, rang_v4, rang_brut, kras_brut, kras_residu, cldn18_residu).
"""
import hashlib
import json
import tarfile

import numpy as np
import pandas as pd

BASE = "/home/hatch/workspace/runs/pdac-v6"
TARBALL = f"{BASE}/data/tcga_paad_rsem.tar.gz"
TARBALL_MD5 = "b09569ce3f4721f514bc137bd109ac0a"

ACINAR = ["PNLIP", "CTRB2", "CELA3A", "CTRB1", "CPA1", "CELA2A",
          "CPB1", "CELA3B", "CLPS", "CTRC", "CPA2"]
ISLET = ["INS", "GCG", "PPY", "SST"]
IMMUNE = ["CD8A", "CD8B", "CD4", "FOXP3", "CD68", "CD163", "CD274",
          "PDCD1", "CTLA4", "GZMB", "IFNG", "CD19"]
PARP = ["PARP1", "PARP2", "BRCA1", "BRCA2", "ATM", "ATR", "CHEK1",
        "CHEK2", "RAD51", "XRCC1", "POLQ", "FANCD2"]


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def md5(p):
    return hashlib.md5(open(p, "rb").read()).hexdigest()


def maxdiff(a, b):
    return float(np.max(np.abs(np.asarray(a, dtype=float) - np.asarray(b, dtype=float))))


def main():
    assert md5(TARBALL) == TARBALL_MD5, "MD5 tarball != gel"
    with tarfile.open(TARBALL, "r:gz") as tf:
        member = [m for m in tf.getmembers() if m.name.endswith(".data.txt")][0]
        df = pd.read_csv(tf.extractfile(member), sep="\t", index_col=0, low_memory=False)
    df.index = df.index.to_series().str.split("|").str[0]
    df = df[~df.index.duplicated(keep="first")]
    cols = df.columns.to_series()
    tumor_cols = cols[cols.str[13:15] == "01"]
    mat = df[tumor_cols].apply(pd.to_numeric, errors="coerce")
    logmat_full = np.log2(mat + 1.0)

    # --- Ordre brut (immune/parp) : KRAS brut croissant ---
    kras_raw = logmat_full.loc["KRAS"].sort_values(ascending=True)
    order_raw = list(kras_raw.index)
    order_file = pd.read_csv(f"{BASE}/immune_kras_order_tcga.csv")
    order_immune_file = list(order_file["sample"])
    assert order_raw == order_immune_file, "ordre KRAS brut reconstruit != immune_kras_order_tcga.csv"
    assert maxdiff(kras_raw.values, order_file["kras_raw"].values) < 1e-9

    # --- v4 : résidus pureté + ordre résidu KRAS (réplication build_fluxes_tcga_v4.py) ---
    mat_v4 = mat[~mat.isna().any(axis=1)]
    logmat = np.log2(mat_v4 + 1.0)
    score_ac = logmat.loc[[g for g in ACINAR if g in logmat.index]].median(axis=0)
    score_is = logmat.loc[[g for g in ISLET if g in logmat.index]].median(axis=0)
    X = np.column_stack([np.ones(len(logmat.columns)), score_ac.values, score_is.values])
    Y = logmat.values
    beta, *_ = np.linalg.lstsq(X, Y.T, rcond=None)
    resid = Y - (X @ beta).T
    resid_df = pd.DataFrame(resid, index=logmat.index, columns=logmat.columns)
    kras_res = resid_df.loc["KRAS"].sort_values(ascending=True)
    order_v4 = list(kras_res.index)

    # --- Comparaisons valeur par valeur aux CSV gelés ---
    v4csv = pd.read_csv(f"{BASE}/pdac_tcga_fluxes_v4.csv")
    flux_v4 = list(v4csv.columns[1:])
    d_v4 = maxdiff(resid_df.loc[flux_v4, order_v4].T.values, v4csv[flux_v4].values)
    immcsv = pd.read_csv(f"{BASE}/pdac_immune_tcga_fluxes.csv")
    d_imm = maxdiff(logmat_full.loc[IMMUNE, order_raw].T.values, immcsv[IMMUNE].values)
    parpcsv = pd.read_csv(f"{BASE}/pdac_tcga_fluxes_parp.csv")
    d_parp = maxdiff(logmat_full.loc[PARP, order_raw].T.values, parpcsv[PARP].values)

    # --- Correspondance des ordres ---
    same_order = order_v4 == order_raw
    pos_raw = {s: i for i, s in enumerate(order_raw)}
    n_diff_pos = sum(1 for i, s in enumerate(order_v4) if pos_raw[s] != i)
    cldn18_resid = resid_df.loc["CLDN18"]
    d_cldn18_csv = maxdiff(cldn18_resid[order_v4].values, v4csv["CLDN18"].values)

    align = pd.DataFrame({
        "sample": order_raw,
        "rang_brut": range(len(order_raw)),
        "kras_brut": kras_raw.values,
        "kras_residu": resid_df.loc["KRAS", order_raw].values,
        "cldn18_residu": cldn18_resid[order_raw].values,
        "rang_v4": [order_v4.index(s) for s in order_raw],
    })
    align.to_csv(f"{BASE}/alignement_8123_tcga.csv", index=False)

    out = {
        "tarball_md5": TARBALL_MD5,
        "n_tumeurs": int(len(order_raw)),
        "ordre_brut_egal_fichier_immune": True,
        "maxdiff_kras_brut_fichier": maxdiff(kras_raw.values, order_file["kras_raw"].values),
        "maxdiff_flux_v4_reconstruit_vs_csv": d_v4,
        "maxdiff_flux_immune_reconstruit_vs_csv": d_imm,
        "maxdiff_flux_parp_reconstruit_vs_csv": d_parp,
        "maxdiff_cldn18_csv_vs_residu": d_cldn18_csv,
        "ordre_v4_egal_ordre_brut": bool(same_order),
        "positions_differentes_v4_vs_brut": int(n_diff_pos),
        "kras_residu_valeurs_distinctes": int(resid_df.loc["KRAS"].nunique()),
        "kras_brut_valeurs_distinctes": int(kras_raw.nunique()),
        "cldn18_residu_valeurs_distinctes": int(cldn18_resid.nunique()),
        "flux_v4": flux_v4,
        "sha_csv": {f: sha(f"{BASE}/{f}") for f in
                    ["pdac_tcga_fluxes_v4.csv", "pdac_immune_tcga_fluxes.csv",
                     "pdac_tcga_fluxes_parp.csv", "immune_kras_order_tcga.csv"]},
        "alignement_csv_sha256": sha(f"{BASE}/alignement_8123_tcga.csv"),
    }
    json.dump(out, open(f"{BASE}/audit_8123_alignement.json", "w"), indent=1, ensure_ascii=False)
    print(json.dumps(out, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
