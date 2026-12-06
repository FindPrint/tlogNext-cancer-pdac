#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Extraction §8.115 GSE205154 (adapté extract_8110.py).
Adapté de extract_8105.py (SHA 18a528b540b60b57516eecffd2d67c2fb70fcb25a614b12866fc3d162543e6e2 ;
consolidation §8.105 à 200 nuls) pour la structure (garde-fou lot complet,
scores compagnons, verdict_200) et de extract_8109.py (SHA
fb9b191876079a486fff7354164b138b96fdf83d8ff9c5991599d2b75dcd92af ;
lecture KRAS GSE310252) pour les valeurs KRAS.
Protocole gelé : PROTOCOL_8110_gse310252_200nulls.md
(SHA 46bdc2b37e8de88d768e842f40ffde6a3b81edf99b6057dcc37de7c175dfd46a).

Lit, pour chaque run, master_results.json :
  - run_pipeline/threshold_metadata/threshold_optimization/best_config
    (metrics : max_separation, s_norm, stabilité, robustesse, sharpness ; threshold)
  - MC pipeline = 0,3*s_norm + 0,3*stabilité + 0,2*robustesse + 0,2*sharpness
    (formule réplique §8.93)
  - reading_synthesis.Delta_tension (Delta) et falsification_vs_null
    (delta_vs_null, is_significant_nonlinearity)
  - prediction_levels.L7a_coherence (direction, confiance globale)
  - prediction_levels.L7b_robustesse (verdict, mode)
  - five_threshold_cascade (max_F1_velocity, max_F2_curvature, T_-2..T_+2)
    = dérivés F1/F2 (vitesse F1, courbure F2) avant/après seuil.
Verdict selon la règle gelée §8.93 §4 (plancher 0,07 ; SOLIDE / FRAGILE / NON)
contre la distribution des 200 nuls (10 anciens s9711–s9720 + 180 GitHub
s12001–s12180 + 10 locaux s12181–s12190 ; s42 exclu, comme en §8.109).
Tests directs : Spearman de chaque flux vs KRAS (KRAS relu de la matrice
déposée GSE310252_matrix2log_20251117.txt.gz, ENSG00000133703, trié
croissant = ordre du CSV réel ; même méthode qu'en §8.109).

GARDE-FOU : le script REFUSE d'agréger un lot incomplet (exit 2 + liste des
master_results.json manquants). Ne jamais le lancer avant que les 190 runs
soient terminés (10 locaux + 180 GitHub, artefacts récupérés et décompressés
dans results_fast_gha_8110_gse310252_nul_s<graine>/).

A2 / LOO : le registre appartient au coordinateur/parent (§8.99.4). Ce script
ne met à jour AUCUN registre : il publie le verdict à 200 nuls de GSE310252
et les lectures comptables du protocole §5, à charge pour le parent de
trancher à la fusion.

Usage : python3 extract_8110.py
Sortie : extraction_8110.json + table imprimée.
"""
import hashlib
import json
import os
import sys

import numpy as np
import pandas as pd

PDAC = "/home/hatch/workspace/runs/pdac-v6"
REAL_CSV = PDAC + "/pdac_8117_gse205154_fluxes.csv"
PLANCHER = 0.07
GRAINES_PORTE = list(range(12001, 12011))
GRAINES_GITHUB = list(range(12011, 12191))
GRAINES_LOCALES = list(range(12191, 12201))
GRAINES = GRAINES_PORTE + GRAINES_GITHUB + GRAINES_LOCALES
RUNS = {"reel": "results_fast_v62_8117_gse205154", "nul_s42": "results_fast_v62_8117_gse205154_nul_s42"}
for s in GRAINES_PORTE:
    RUNS[f"nul_s{s}"] = f"results_fast_v62_8117_gse205154_nul_s{s}"
for s in GRAINES_GITHUB:
    RUNS[f"nul_s{s}"] = f"results_fast_gha_8117_gse205154_nul_s{s}"
for s in GRAINES_LOCALES:
    RUNS[f"nul_s{s}"] = f"results_fast_v62_8117_gse205154_nul_s{s}"


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def read_best(d):
    j = json.load(open(f"{PDAC}/{d}/master_results.json"))
    bc = j["run_pipeline"]["threshold_metadata"]["threshold_optimization"]["best_config"]
    m = bc["metrics"]
    mc = (0.3 * float(m["s_norm"]) + 0.3 * float(m["stability"])
          + 0.2 * float(m["robustness"]) + 0.2 * float(m["sharpness"]))
    rs = j.get("reading_synthesis") or {}
    pl = j.get("prediction_levels") or {}
    ftc = j.get("five_threshold_cascade") or {}
    fals = rs.get("falsification_vs_null") or {}
    l7a = pl.get("L7a_coherence") or {}
    l7b = pl.get("L7b_robustesse") or {}
    return {"maxsep": float(m["max_separation"]),
            "s_norm": float(m["s_norm"]),
            "stabilite": float(m["stability"]),
            "robustesse": float(m["robustness"]),
            "sharpness": float(m["sharpness"]),
            "mc": mc,
            "seuil": float(bc["threshold"]) if bc["threshold"] is not None else None,
            "delta": float(rs["Delta_tension"]) if rs.get("Delta_tension") is not None else None,
            "falsification_delta_vs_null": (float(fals["delta_vs_null"])
                                            if fals.get("delta_vs_null") is not None else None),
            "falsification_significative": bool(fals.get("is_significant_nonlinearity"))
                                            if fals.get("is_significant_nonlinearity") is not None else None,
            "l7a_direction": l7a.get("consensus_direction"),
            "l7a_confiance": (float(l7a["global_confidence"])
                              if l7a.get("global_confidence") is not None else None),
            "l7b_verdict": l7b.get("verdict"),
            "l7b_mode": l7b.get("mode"),
            "f1_vitesse_max": (float(ftc["max_F1_velocity"])
                               if ftc.get("max_F1_velocity") is not None else None),
            "f2_courbure_max": (float(ftc["max_F2_curvature"])
                                if ftc.get("max_F2_curvature") is not None else None),
            "cascade_T": [ftc.get(k) for k in ("T_-2_F2_pre_onset", "T_-1_F1_pre_inflection",
                                               "T_0_Monte_Carlo_Central",
                                               "T_+1_F1_post_deceleration",
                                               "T_+2_F2_post_attractor")]}


def kras_values():
    rep = json.load(open(PDAC + "/build_fluxes_8117_report.json"))
    return np.array(rep["kras_values_sorted"])


def verdict_200(reel_maxsep, nuls):
    p95 = float(np.percentile(nuls, 95))
    med = float(np.median(nuls))
    pct = float(100.0 * np.mean((reel_maxsep - nuls) > PLANCHER))
    if reel_maxsep > p95 and pct >= 95.0:
        v = "SOLIDE"
    elif reel_maxsep > med and pct >= 50.0:
        v = "FRAGILE"
    elif reel_maxsep > p95 and 50.0 <= pct < 95.0:
        v = "FRAGILE"
    else:
        v = "NON"
    return v, p95, med, pct


def main():
    porte = "--porte" in sys.argv
    graines = GRAINES_PORTE if porte else GRAINES
    labels = ["reel", "nul_s42"] + [f"nul_s{s}" for s in graines]
    manquants = [l for l in labels if not os.path.isfile(f"{PDAC}/{RUNS[l]}/master_results.json")]
    if manquants:
        print(f"REFUS lot incomplet {len(manquants)}/{len(labels)}:", ", ".join(manquants[:20])); return 2
    rows = {l: read_best(RUNS[l]) for l in labels}
    reel = rows["reel"]
    nuls = np.array([rows[f"nul_s{s}"]["maxsep"] for s in graines])
    nuls_mc = np.array([rows[f"nul_s{s}"]["mc"] for s in graines])
    verdict, p95, med, pct = verdict_200(reel["maxsep"], nuls)
    rang = int(1 + np.sum(nuls < reel["maxsep"]))
    df = pd.read_csv(REAL_CSV); fluxes = [c for c in df.columns if c != "step"]
    kras = kras_values(); assert len(kras) == len(df)
    rhos = {f: float(pd.Series(df[f].values).corr(pd.Series(kras), method="spearman")) for f in fluxes}
    rhov = np.array(list(rhos.values()))
    out = {"mode": "porte10" if porte else "200nuls", "reel": reel,
      "nuls_maxsep": {f"s{s}": rows[f"nul_s{s}"]["maxsep"] for s in graines},
      "nuls_mc": {f"s{s}": rows[f"nul_s{s}"]["mc"] for s in graines},
      "s42": rows["nul_s42"], "ecart_s42": reel["maxsep"] - rows["nul_s42"]["maxsep"],
      "n_nulls": len(graines), "p95_nuls": p95, "mediane_nuls": med,
      "min_nuls": float(nuls.min()), "max_nuls": float(nuls.max()),
      "pct_sous_plancher": pct, "n_sous_plancher": int(np.sum((reel["maxsep"]-nuls) > PLANCHER)),
      "rang": rang, "rang_sur": len(graines)+1, "verdict": verdict,
      "mc_reel": reel["mc"], "mediane_mc_nuls": float(np.median(nuls_mc)),
      "p95_mc_nuls": float(np.percentile(nuls_mc, 95)),
      "n_mc_nuls_ge_reel": int(np.sum(nuls_mc >= reel["mc"])),
      "spearman_vs_kras": rhos, "delta_rho_median": float(np.median(rhov)),
      "n_flux_positifs": int(np.sum(rhov > 0)),
      "nuls_au_dessus_plancher": [{"graine": int(s), "maxsep": rows[f"nul_s{s}"]["maxsep"],
        "ecart": reel["maxsep"]-rows[f"nul_s{s}"]["maxsep"]} for s in graines
        if reel["maxsep"]-rows[f"nul_s{s}"]["maxsep"] <= PLANCHER]}
    fn = "extraction_8117_porte.json" if porte else "extraction_8117.json"
    json.dump(out, open(f"{PDAC}/{fn}","w"), indent=2, ensure_ascii=False)
    print(f"reel maxsep {reel['maxsep']:.4f} seuil {reel['seuil']} MC {reel['mc']:.4f}")
    print(f"nuls n={len(graines)} min {nuls.min():.4f} med {med:.4f} p95 {p95:.4f} max {nuls.max():.4f}")
    print(f"sous plancher {out['n_sous_plancher']}/{len(graines)} ({pct:.1f}%) rang {rang}/{len(graines)+1}")
    print(f"s42 {rows['nul_s42']['maxsep']:.4f} ecart {out['ecart_s42']:+.4f}")
    print(f"MC nuls med {out['mediane_mc_nuls']:.4f} p95 {out['p95_mc_nuls']:.4f} >=reel {out['n_mc_nuls_ge_reel']}")
    print("Spearman", " ".join(f"{k}={v:+.3f}" for k,v in rhos.items()))
    print(f"Delta_rho_med {out['delta_rho_median']:+.4f} positifs {out['n_flux_positifs']}/12")
    print(f"VERDICT {'porte 10' if porte else '200'} nuls : {verdict}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
