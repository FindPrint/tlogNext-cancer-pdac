#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Extraction et jugement §8.105 — GSE313117, consolidation à 200 nuls.
Adapté de extract_8101.py (SHA 5d623974c03117b8f8c082c27d4a745ca6fff2e33f1481cc46ea5f96636f3fdb ;
consolidation §8.101 à 200 nuls) pour la structure (garde-fou lot complet,
scores compagnons, verdict_200) et de extract_8102.py (SHA
bbba0e4451d2d5ede3ac41d000bb78becf8ff99f688ebdd903f5b68dc643bf05 ;
mapping KRAS GSE313117) pour les valeurs KRAS.
Protocole gelé : PROTOCOL_8105_gse313117_200nulls.md.

Lit, pour chaque run, master_results.json :
  - run_pipeline/threshold_metadata/threshold_optimization/best_config
    (metrics : max_separation, s_norm, stabilité, robustesse, sharpness ; threshold)
  - MC pipeline = 0,3*s_norm + 0,3*stabilité + 0,2*robustesse + 0,2*sharpness
    (formule réplique §8.93 ; facteur 0,8 non appliqué : w_size fast 80 >= n//10 = 7)
  - reading_synthesis.Delta_tension (Delta) et falsification_vs_null
    (delta_vs_null, is_significant_nonlinearity)
  - prediction_levels.L7a_coherence (direction, confiance globale)
  - prediction_levels.L7b_robustesse (verdict, mode)
  - five_threshold_cascade (max_F1_velocity, max_F2_curvature, T_-2..T_+2)
    = dérivés F1/F2 (vitesse F1, courbure F2) avant/après seuil.
Verdict selon la règle gelée §8.93 §4 (plancher 0,07 ; SOLIDE / FRAGILE / NON)
contre la distribution des 200 nuls (10 anciens s9511–s9520 + 180 GitHub
s9521–s9700 + 10 locaux s9701–s9710 ; s42 exclu, comme en §8.102).
Tests directs : Spearman de chaque flux vs KRAS (valeurs KRAS relues depuis
le supplément TPM, dans l'ordre des lignes du CSV réel — même mapping que
extract_8102.py).

GARDE-FOU : le script REFUSE d'agréger un lot incomplet (exit 2 + liste des
master_results.json manquants). Ne jamais le lancer avant que les 190 runs
soient terminés (10 locaux + 180 GitHub, artefacts récupérés et décompressés
dans results_fast_gha_8105_gse313117_nul_s<graine>/).

A2 / LOO : le registre appartient au coordinateur (§8.99.4). Ce script ne
met à jour AUCUN registre : il publie le verdict à 200 nuls de GSE313117 et
les lectures comptables possibles, à charge pour le coordinateur de trancher.

Usage : python3 extract_8105.py
Sortie : extraction_8105.json + table imprimée.
"""
import hashlib
import json
import sys

import numpy as np
import pandas as pd

PDAC = "/home/hatch/workspace/runs/pdac-v6"
DATA = PDAC + "/data"
REAL_CSV = PDAC + "/pdac_8102_gse313117_fluxes.csv"
PLANCHER = 0.07

# 200 nuls : 10 anciens (§8.102) + 180 GitHub (§8.105, blocs 0-17) + 10 locaux (§8.105, bloc 18).
RUNS = {"reel": "results_fast_v62_8102_gse313117"}
for s in range(9511, 9521):
    RUNS[f"nul_s{s}"] = f"results_fast_v62_8102_gse313117_nul_s{s}"
for s in range(9521, 9701):
    RUNS[f"nul_s{s}"] = f"results_fast_gha_8105_gse313117_nul_s{s}"
for s in range(9701, 9711):
    RUNS[f"nul_s{s}"] = f"results_fast_v62_8105_gse313117_nul_s{s}"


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
    """Valeurs KRAS TPM des 79 patients, ordre croissant (= ordre du CSV)."""
    tpm = pd.read_csv(f"{DATA}/GSE313117_tpm_whole_transcriptome.csv.gz",
                      index_col=0)
    vals = tpm.loc["KRAS"].astype(float)
    return np.sort(vals.values)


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
    # Garde-fou : lot complet exigé (201 master_results.json : 1 réel + 200 nuls).
    manquants = [label for label, d in RUNS.items()
                 if not __import__("os").path.isfile(f"{PDAC}/{d}/master_results.json")]
    if manquants:
        print(f"REFUS : lot incomplet — {len(manquants)}/201 master_results.json manquants :")
        print(" ", ", ".join(manquants[:20]) + (" ..." if len(manquants) > 20 else ""))
        print("  Attendre la fin des 190 runs (locaux + artefacts GitHub récupérés).")
        return 2
    rows = {}
    for label, d in RUNS.items():
        rows[label] = read_best(d)
    reel = rows["reel"]
    nuls = np.array([rows[f"nul_s{s}"]["maxsep"] for s in range(9511, 9711)])
    nuls_mc = np.array([rows[f"nul_s{s}"]["mc"] for s in range(9511, 9711)])
    nuls_anciens = np.array([rows[f"nul_s{s}"]["maxsep"] for s in range(9511, 9521)])
    verdict, p95, med, pct = verdict_200(reel["maxsep"], nuls)
    verdict10, p95_10, med10, pct10 = verdict_200(reel["maxsep"], nuls_anciens)
    d_med = reel["maxsep"] - med
    d_p95 = reel["maxsep"] - p95
    rang = int(1 + np.sum(nuls < reel["maxsep"]))

    # ---- Tests directs : Spearman flux vs KRAS ----
    df = pd.read_csv(REAL_CSV)
    fluxes = [c for c in df.columns if c != "step"]
    kras = kras_values()
    assert len(kras) == len(df), (len(kras), len(df))
    rhos = {}
    for f in fluxes:
        rhos[f] = float(pd.Series(df[f].values).corr(
            pd.Series(kras), method="spearman"))
    rhov = np.array(list(rhos.values()))
    d_rho_med = float(np.median(rhov))
    n_pos = int(np.sum(rhov > 0))

    # ---- Lecture A2 (sans mise à jour de registre) ----
    # Table §8.98 : 15 paires (dont HP35). GSE184585 (§8.101) FRAGILE à 200 nuls
    # ne change rien au compte ; GSE313117 est la 17e paire.
    # Protocole §5 : A2-distrib aujourd'hui 5/16 paires PDAC (6/16 avec HP35) ;
    # si GSE313117 SOLIDE à 200 nuls : 6/16 PDAC (7/16 avec HP35).
    a2_note = None
    try:
        tab = json.load(open(f"{PDAC}/nulls_dist_893_table.json"))
        table15 = tab["table"]
        solides15 = sum(1 for v in table15.values()
                        if isinstance(v, dict) and v.get("verdict") == "SOLIDE")
        a2_note = {"table_15_paires_solides": f"{solides15}/15",
                   "avec_gse313117_solide_200nuls": f"{solides15 + 1}/17"
                   if verdict == "SOLIDE" else f"{solides15}/17",
                   "lecture_pdac_protocole_8105_s5": "5/16 PDAC (6/16 avec HP35) "
                   "aujourd'hui ; 6/16 PDAC (7/16 avec HP35) si GSE313117 SOLIDE",
                   "note": "Registre A2/LOO au coordinateur (§8.99.4) ; "
                           "ce script ne met à jour aucun registre."}
    except Exception as e:  # noqa: BLE001 — table absente = note absente, pas un échec
        a2_note = {"erreur_lecture_table": str(e)}

    out = {"reel": reel,
           "nuls_maxsep": {f"s{s}": rows[f"nul_s{s}"]["maxsep"] for s in range(9511, 9711)},
           "nuls_mc": {f"s{s}": rows[f"nul_s{s}"]["mc"] for s in range(9511, 9711)},
           "n_nulls": 200,
           "p95_nuls": p95, "mediane_nuls": med,
           "pct_sous_plancher": pct,
           "d_contre_mediane": d_med, "d_contre_p95": d_p95,
           "rang_sur_201": rang, "verdict_200nuls": verdict,
           "verdict_10nuls_rappel": verdict10,
           "p95_10nuls": p95_10, "mediane_10nuls": med10, "pct_10nuls": pct10,
           "spearman_vs_kras": rhos, "delta_rho_median": d_rho_med,
           "n_flux_positifs": n_pos,
           "mc_reel": reel["mc"], "p95_mc_nuls": float(np.percentile(nuls_mc, 95)),
           "mediane_mc_nuls": float(np.median(nuls_mc)),
           "scores_compagnons_reel": {
               "delta": reel["delta"],
               "falsification_delta_vs_null": reel["falsification_delta_vs_null"],
               "falsification_significative": reel["falsification_significative"],
               "l7a_direction": reel["l7a_direction"],
               "l7a_confiance": reel["l7a_confiance"],
               "l7b_verdict": reel["l7b_verdict"], "l7b_mode": reel["l7b_mode"],
               "f1_vitesse_max": reel["f1_vitesse_max"],
               "f2_courbure_max": reel["f2_courbure_max"],
               "cascade_T": reel["cascade_T"]},
           "a2_lecture": a2_note}
    with open(f"{PDAC}/extraction_8105.json", "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2, ensure_ascii=False)
    print(f"maxsep réel : {reel['maxsep']:.4f} (seuil {reel['seuil']:.4f})")
    print(f"nuls maxsep (200) : min {nuls.min():.4f} médiane {med:.4f} "
          f"p95 {p95:.4f} max {nuls.max():.4f}")
    print(f"% nuls sous plancher 0,07 : {pct:.1f} %")
    print(f"d contre médiane : {d_med:+.4f} ; d contre p95 : {d_p95:+.4f}")
    print(f"rang réel : {rang}/201")
    print(f"MC réel : {reel['mc']:.4f} ; MC nuls médiane "
          f"{out['mediane_mc_nuls']:.4f} p95 {out['p95_mc_nuls']:.4f}")
    print(f"Delta réel : {reel['delta']:.4f} ; falsification Δ vs nul : "
          f"{reel['falsification_delta_vs_null']:.4f} "
          f"(significative : {reel['falsification_significative']})")
    print(f"L7a réel : {reel['l7a_direction']} (confiance {reel['l7a_confiance']:.4f}) ; "
          f"L7b réel : {reel['l7b_verdict']} ({reel['l7b_mode']})")
    print(f"F1 vitesse max : {reel['f1_vitesse_max']:.4f} ; "
          f"F2 courbure max : {reel['f2_courbure_max']:.4f}")
    print("Spearman vs KRAS :",
          " ".join(f"{k}={v:+.3f}" for k, v in rhos.items()))
    print(f"Δρ médian : {d_rho_med:+.4f} ; flux positifs : {n_pos}/{len(fluxes)}")
    print(f"VERDICT 10 nuls (rappel §8.102) : {verdict10}")
    print(f"VERDICT 200 nuls : {verdict}")
    print(f"A2 lecture : {a2_note}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
