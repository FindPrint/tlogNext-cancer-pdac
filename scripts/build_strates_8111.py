#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Strates §8.111 — GSE313117, sous-type PurIST même bras (whole-transcriptome).

Addendum gelé PROTOCOL_8111_gse313117_stratifie.md (5 déc. 2026, avant
tout nul et tout run). Reconstruit l'ordre exact des 79 lignes du CSV de
flux tenu depuis le TPM tenu (KRAS ascendant, constructeur §8.102),
vérifie valeur par valeur contre le CSV tenu (écart maximal 0 exigé),
joint chaque rnaseq_<patient> à sa ligne du fichier clinique déposé
récupéré (colonne PurIST_rnaseq), écrit le fichier de strates candidat
step,strate et un rapport JSON, puis applique la porte héritée §8.106
(>= 10 lignes par strate, >= 2 strates). Porte échouée = sortie 2,
verdict « inutilisable, nommé », aucun nul construit par ce script.

Nature des lignes : flux = mesures instrumentales TPM déposées ;
étiquettes = appels PurIST publiés par les auteurs sur le même bras,
mots/classifications, pas des mesures nouvelles. Aucune valeur
inventée, imputée ou regroupée. La colonne PurIST_tempus (bras
exome-capture exclu dès §8.102) n'est lue que pour le tableau croisé
de provenance, jamais comme strate de substitution.

Usage : python3 build_strates_8111.py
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
OUT_STRATES = f"{BASE}/strates_8111_gse313117_purist_rnaseq.csv"
OUT_REPORT = f"{BASE}/strates_8111_report.json"

EXPECTED_SHA = {
    TPM: "28c946c4bfdf3fc23cd2fc787d3eb15d45e5bf093078e49cfd0171351d1a15b6",
    CLIN: "1c064fb4edff26b7e84643bdc77764b195d6fae08c6903442e445f1b721193f4",
    FLUX: "6b83243f7ddf26ec2b206373b4f0afaa3808572e336079b4f0ceb0ea999224b7",
}
FLUX_GENES = ["PGC", "REG4", "CLDN18", "MUC17", "MUCL3", "CR2", "KRT20",
              "MUC2", "GSTM1", "CEACAM5", "CLCA1", "MUC16"]
MIN_STRATUM = 10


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
    print("SHA TPM + clinique + flux vérifiés (empreintes gelées).")

    tpm = pd.read_csv(TPM, index_col=0)
    clin = pd.read_csv(CLIN)
    flux = pd.read_csv(FLUX)
    print(f"TPM {tpm.shape[0]} gènes x {tpm.shape[1]} échantillons ; "
          f"clinique {clin.shape[0]} lignes x {clin.shape[1]} colonnes ; "
          f"flux {flux.shape[0]} lignes x {flux.shape[1]} colonnes")
    print("Colonnes cliniques exactes :", list(clin.columns))

    # Ordre reconstruit comme le constructeur §8.102 : cas complets
    # KRAS + 12 flux, KRAS ascendant.
    cc = tpm.loc[["KRAS"] + FLUX_GENES].dropna(axis=1)
    order = cc.loc["KRAS"].sort_values(ascending=True).index.tolist()
    recon = cc.loc[FLUX_GENES, order].T.reset_index(drop=True)
    max_diff = float(abs(flux[FLUX_GENES].values - recon.values).max())
    print(f"Ordre reconstruit : {len(order)} échantillons ; "
          f"max|diff| flux tenu vs reconstruit = {max_diff}")
    if len(order) != 79 or max_diff != 0.0:
        print("ERREUR : reconstruction non exacte — arrêt.", file=sys.stderr)
        return 1
    if flux["step"].tolist() != list(range(79)):
        print("ERREUR : step != 0..78 — arrêt.", file=sys.stderr)
        return 1

    # Appariement échantillon par échantillon.
    dup = int(clin["rnaseq_name"].duplicated().sum())
    clin_idx = clin.set_index("rnaseq_name")
    unmatched_flux = [s for s in order if s not in clin_idx.index]
    unmatched_clin = [s for s in clin["rnaseq_name"] if s not in set(order)]
    print(f"Doublons rnaseq_name clinique : {dup} ; "
          f"non appariés flux->clinique : {unmatched_flux} ; "
          f"clinique->flux : {unmatched_clin}")
    if dup or unmatched_flux or unmatched_clin:
        print("ERREUR : appariement incomplet — arrêt nommé, aucun "
              "regroupement ni imputation (protocole §1-3).",
              file=sys.stderr)
        return 1

    labels = clin_idx.loc[order, "PurIST_rnaseq"].tolist()
    counts = Counter(labels)
    print("Tailles PurIST_rnaseq dans l'ordre du CSV de flux :", dict(counts))
    basal_steps = [i for i, x in enumerate(labels) if x == "Basal-like"]
    print("Steps Basal-like :", basal_steps)

    # Tableau croisé de provenance seulement (jamais une strate).
    cross = pd.crosstab(clin["PurIST_rnaseq"], clin["PurIST_tempus"])
    print("Croisé PurIST_rnaseq x PurIST_tempus (provenance) :")
    print(cross.to_string())
    print("Tailles PurIST_tempus (bras exclu, provenance) :",
          dict(Counter(clin["PurIST_tempus"])))

    out = pd.DataFrame({"step": range(len(labels)), "strate": labels})
    out.to_csv(OUT_STRATES, index=False)
    print(f"Écrit : {OUT_STRATES} SHA {sha(OUT_STRATES)}")

    gate_ok = len(counts) >= 2 and all(v >= MIN_STRATUM for v in counts.values())
    report = {
        "section": "8.111",
        "paire": "gse313117",
        "controle": "step",
        "strate_colonne": "PurIST_rnaseq",
        "n": len(labels),
        "tailles": dict(counts),
        "steps_basal_like": basal_steps,
        "appariement": "79/79, 0 doublon, 0 non apparié",
        "max_diff_flux_reconstruit": max_diff,
        "minimum_strate_gele_8106": MIN_STRATUM,
        "porte_passee": gate_ok,
        "verdict_porte": ("faisable" if gate_ok else
                          "INUTILISABLE, nommé : strate Basal-like "
                          f"{counts.get('Basal-like')} < {MIN_STRATUM}"),
        "sha256": {p: sha(p) for p in [TPM, CLIN, FLUX, OUT_STRATES]},
        "colonnes_cliniques": list(clin.columns),
        "croise_purist_rnaseq_tempus": {
            str(r): {str(c): int(cross.loc[r, c]) for c in cross.columns}
            for r in cross.index},
        "tailles_purist_tempus_provenance": dict(Counter(clin["PurIST_tempus"])),
    }
    with open(OUT_REPORT, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    print(f"Écrit : {OUT_REPORT} SHA {sha(OUT_REPORT)}")

    if not gate_ok:
        print(f"PORTE ÉCHEC : tailles {dict(counts)}, minimum gelé "
              f"{MIN_STRATUM} (§8.106) — paire INUTILISABLE en stratifié "
              "PurIST même bras, jamais forcée. Aucun nul, aucun run, "
              "graines 11201-11400 non consommées.", file=sys.stderr)
        return 2
    print("PORTE OK : strates faisables.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
