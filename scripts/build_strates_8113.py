#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Strates §8.113 — GSE313117, les deux variantes (décision Zackary 5 déc. 2026).

Protocole gelé PROTOCOL_8113_gse313117_variantes.md (avant tout nul/run).
Reconstruit l'ordre des 79 lignes du CSV de flux tenu depuis le TPM tenu
(KRAS ascendant, constructeur §8.102), écart maximal 0 exigé, jointure
rnaseq_name 79/79, puis écrit les deux fichiers de strates :
  variante A : PurIST_tempus 57/22 -> strates_8113_gse313117_purist_tempus.csv
  variante B : PurIST_rnaseq 72/7  -> strates_8113_gse313117_purist_rnaseq.csv
+ rapport JSON. Portes du protocole §2 : SHA conformes, appariement
complet, tailles conformes au gel — sinon arrêt nommé, rien d'écrit
au-delà du rapport d'échec.

Nature des lignes : flux = TPM déposées (mesures instrumentales) ;
étiquettes = appels PurIST publiés par les auteurs (mots), bras
whole-transcriptome (B, même bras que les flux) et bras exome-capture
(A, étiquette externe assumée). Aucune valeur inventée ni imputée.

Usage : python3 build_strates_8113.py
"""
import hashlib
import json
import sys
from collections import Counter

import pandas as pd

BASE = "/home/hatch/workspace/runs/pdac-v6"
TPM = f"{BASE}/data/GSE313117_tpm_whole_transcriptome.csv.gz"
CLIN = f"{BASE}/data/GSE313117_deidentified_clinical_data_final.csv.gz"
FLUX = f"{BASE}/pdac_8102_gse313117_fluxes.csv"
OUT_A = f"{BASE}/strates_8113_gse313117_purist_tempus.csv"
OUT_B = f"{BASE}/strates_8113_gse313117_purist_rnaseq.csv"
OUT_REPORT = f"{BASE}/strates_8113_report.json"

EXPECTED_SHA = {
    TPM: "28c946c4bfdf3fc23cd2fc787d3eb15d45e5bf093078e49cfd0171351d1a15b6",
    CLIN: "1c064fb4edff26b7e84643bdc77764b195d6fae08c6903442e445f1b721193f4",
    FLUX: "6b83243f7ddf26ec2b206373b4f0afaa3808572e336079b4f0ceb0ea999224b7",
}
FLUX_GENES = ["PGC", "REG4", "CLDN18", "MUC17", "MUCL3", "CR2", "KRT20",
              "MUC2", "GSTM1", "CEACAM5", "CLCA1", "MUC16"]
EXPECTED_SIZES = {"A_tempus": {"Classical": 57, "Basal-like": 22},
                  "B_rnaseq": {"Classical": 72, "Basal-like": 7}}


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    for path, expected in EXPECTED_SHA.items():
        got = sha(path)
        if got != expected:
            print(f"ERREUR SHA {path} : lu {got}, attendu {expected} — arrêt.",
                  file=sys.stderr)
            return 1
    print("SHA TPM + clinique + flux vérifiés (empreintes gelées §0).")

    tpm = pd.read_csv(TPM, index_col=0)
    clin = pd.read_csv(CLIN)
    flux = pd.read_csv(FLUX)
    cc = tpm.loc[["KRAS"] + FLUX_GENES].dropna(axis=1)
    order = cc.loc["KRAS"].sort_values(ascending=True).index.tolist()
    recon = cc.loc[FLUX_GENES, order].T.reset_index(drop=True)
    max_diff = float(abs(flux[FLUX_GENES].values - recon.values).max())
    print(f"Ordre reconstruit : {len(order)} échantillons ; "
          f"max|diff| flux tenu vs reconstruit = {max_diff}")
    if len(order) != 79 or max_diff != 0.0 or flux["step"].tolist() != list(range(79)):
        print("ERREUR : reconstruction non exacte — arrêt nommé.", file=sys.stderr)
        return 1

    dup = int(clin["rnaseq_name"].duplicated().sum())
    clin_idx = clin.set_index("rnaseq_name")
    unmatched_flux = [s for s in order if s not in clin_idx.index]
    unmatched_clin = [s for s in clin["rnaseq_name"] if s not in set(order)]
    print(f"Doublons rnaseq_name : {dup} ; non appariés flux->clinique : "
          f"{unmatched_flux} ; clinique->flux : {unmatched_clin}")
    if dup or unmatched_flux or unmatched_clin:
        print("ERREUR : appariement incomplet — arrêt nommé (protocole §2-2).",
              file=sys.stderr)
        return 1

    variants = {}
    for key, col, out_path in [("A_tempus", "PurIST_tempus", OUT_A),
                               ("B_rnaseq", "PurIST_rnaseq", OUT_B)]:
        labels = clin_idx.loc[order, col].tolist()
        counts = Counter(labels)
        print(f"Variante {key} ({col}) tailles : {dict(counts)} ; "
              f"steps Basal-like : {[i for i, x in enumerate(labels) if x == 'Basal-like']}")
        if dict(counts) != EXPECTED_SIZES[key] or any(
                not isinstance(x, str) or not x.strip() for x in labels):
            print(f"ERREUR : tailles variante {key} non conformes au gel "
                  f"({EXPECTED_SIZES[key]}) — arrêt nommé (protocole §2-3).",
                  file=sys.stderr)
            return 1
        pd.DataFrame({"step": range(len(labels)), "strate": labels}).to_csv(
            out_path, index=False)
        print(f"Écrit : {out_path} SHA {sha(out_path)}")
        variants[key] = {"colonne": col, "tailles": dict(counts),
                         "steps_basal_like": [i for i, x in enumerate(labels)
                                              if x == "Basal-like"],
                         "fichier": out_path, "sha256": sha(out_path)}

    cross = pd.crosstab(clin["PurIST_rnaseq"], clin["PurIST_tempus"])
    report = {
        "section": "8.113", "paire": "gse313117", "controle": "step", "n": 79,
        "decision": "Zackary 5 déc. 2026 13h27 : les deux variantes",
        "appariement": "79/79, 0 doublon, 0 non apparié",
        "max_diff_flux_reconstruit": max_diff,
        "variantes": variants,
        "croise_purist_rnaseq_tempus": {
            str(r): {str(c): int(cross.loc[r, c]) for c in cross.columns}
            for r in cross.index},
        "accord_inter_bras": "64/79 = 81,0 %",
        "sha256_entrees": {p: sha(p) for p in [TPM, CLIN, FLUX]},
    }
    with open(OUT_REPORT, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    print(f"Écrit : {OUT_REPORT} SHA {sha(OUT_REPORT)}")
    print("PORTES OK : les deux variantes conformes au gel.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
