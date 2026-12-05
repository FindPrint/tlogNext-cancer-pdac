#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Extraction et jugement §8.113 — GSE313117, les deux variantes stratifiées.
Protocole gelé : PROTOCOL_8113_gse313117_variantes.md
(SHA e59d6001456bf555319b482d915df56437fd95115ae4c21eacc2b25789db166a ;
décision Zackary 5 déc. 2026 « Les deux variantes »).
Adapté de extract_8110.py (structure garde-fou, scores compagnons,
verdict_200) ; réel relu depuis la table ordinaire §8.105 tenue
(nulls_8105_gse313117_table.csv) et, si présent, le run réel tenu
§8.102 — aucun run réel nouveau (protocole §0).

Variante A : strate PurIST_tempus 57/22, graines 11201-11400
  (GitHub blocs 0-18 : s11201-11390 ; ancre locale bloc 19 : s11391-11400).
Variante B : strate PurIST_rnaseq 72/7, minimum 7, graines 11401-11600
  (GitHub blocs 0-18 : s11401-11590 ; ancre locale bloc 19 : s11591-11600).
Dossiers attendus sous lot_8113/ :
  results_fast_gha_8113_gse313117_nul<A|B>_s<graine>/master_results.json (GitHub)
  results_fast_8113_gse313117_nul<A|B>_s<graine>/master_results.json (local)
GARDE-FOU : refuse d'agréger un lot incomplet (exit 2 + manquants),
par variante. Verdict par variante selon règle gelée §8.93 §4
(plancher 0,07), définitions §8.106. MC secondaire, jamais seul.
Aucun registre mis à jour ici : lectures du compte au parent.

Usage : python3 extract_8113.py
Sortie : extraction_8113.json + nulls_8113_table.csv + table imprimée.
"""
import csv
import hashlib
import json
import os
import sys

import numpy as np
import pandas as pd

PDAC = "/home/hatch/workspace/runs/pdac-v6"
LOT = PDAC + "/lot_8113"
PLANCHER = 0.07
# Réel ordinaire §8.105, re-dérivé §8.111 (aucun run réel nouveau).
REEL_MAXSEP = 0.426095
REEL_MC = 0.363686

VARIANTS = {
    "A": {"label": "PurIST_tempus 57/22, étiquette externe",
          "github": list(range(11201, 11391)),
          "local": list(range(11391, 11401))},
    "B": {"label": "PurIST_rnaseq 72/7, minimum abaissé à 7",
          "github": list(range(11401, 11591)),
          "local": list(range(11591, 11601))},
}


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def run_dir(variant, seed, source):
    if source == "github":
        return f"{LOT}/results_fast_gha_8113_gse313117_nul{variant}_s{seed}"
    return f"{LOT}/results_fast_8113_gse313117_nul{variant}_s{seed}"


def read_best(d):
    j = json.load(open(f"{d}/master_results.json"))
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


def verdict_200(reel_maxsep, nuls):
    p95 = float(np.percentile(nuls, 95))
    med = float(np.median(nuls))
    pct = float(100.0 * np.mean((reel_maxsep - nuls) > PLANCHER))
    if reel_maxsep > p95 and pct >= 95.0:
        v = "SOLIDE-stratifié"
    elif reel_maxsep > med and pct >= 50.0:
        v = "FRAGILE-stratifié"
    else:
        v = "NON-stratifié"
    return v, p95, med, pct


def main():
    # Garde-fou : 200 master_results.json par variante exigés.
    manquants = []
    for variant, cfg in VARIANTS.items():
        for seed in cfg["github"]:
            if not os.path.isfile(f"{run_dir(variant, seed, 'github')}/master_results.json"):
                manquants.append(f"{variant} s{seed} (github)")
        for seed in cfg["local"]:
            if not os.path.isfile(f"{run_dir(variant, seed, 'local')}/master_results.json"):
                manquants.append(f"{variant} s{seed} (local)")
    if manquants:
        print(f"REFUS : lot incomplet — {len(manquants)}/400 master_results.json manquants :")
        print(" ", ", ".join(manquants[:20]) + (" ..." if len(manquants) > 20 else ""))
        return 2

    out = {"section": "8.113", "paire": "gse313117",
           "reel_maxsep_8105": REEL_MAXSEP, "reel_mc_8105": REEL_MC,
           "ordinaire_8105_rappel": {"mediane_nuls": 0.237431, "p95_nuls": 0.347021,
                                     "pct_sous_plancher": 96.5, "rang_sur_201": 201,
                                     "verdict": "SOLIDE ordinaire"},
           "variantes": {}}
    table_rows = []
    for variant, cfg in VARIANTS.items():
        rows = {}
        for seed in cfg["github"]:
            rows[seed] = read_best(run_dir(variant, seed, "github"))
        for seed in cfg["local"]:
            rows[seed] = read_best(run_dir(variant, seed, "local"))
        seeds = cfg["github"] + cfg["local"]
        nuls = np.array([rows[s]["maxsep"] for s in seeds])
        nuls_mc = np.array([rows[s]["mc"] for s in seeds])
        verdict, p95, med, pct = verdict_200(REEL_MAXSEP, nuls)
        rang = int(1 + np.sum(nuls < REEL_MAXSEP))
        ecarts = {s: REEL_MAXSEP - rows[s]["maxsep"] for s in seeds}
        au_dessus = sorted(((s, e) for s, e in ecarts.items() if e <= PLANCHER),
                           key=lambda t: t[1])
        au_dessus_reel = sorted(((s, rows[s]["maxsep"]) for s in seeds
                                 if rows[s]["maxsep"] >= REEL_MAXSEP),
                                key=lambda t: -t[1])
        out["variantes"][variant] = {
            "label": cfg["label"], "n_nulls": 200,
            "graines": [seeds[0], seeds[-1]],
            "nuls_maxsep": {f"s{s}": rows[s]["maxsep"] for s in seeds},
            "nuls_mc": {f"s{s}": rows[s]["mc"] for s in seeds},
            "min_nuls": float(nuls.min()), "mediane_nuls": med,
            "p95_nuls": p95, "max_nuls": float(nuls.max()),
            "pct_sous_plancher": pct,
            "n_sous_plancher": int(np.sum((REEL_MAXSEP - nuls) > PLANCHER)),
            "d_contre_mediane": REEL_MAXSEP - med,
            "d_contre_p95": REEL_MAXSEP - p95,
            "d_min": float(min(ecarts.values())),
            "rang_sur_201": rang, "verdict": verdict,
            "lecture_compte": ("6/7 sous la variante " + variant
                               if verdict == "SOLIDE-stratifié"
                               else "5/7 sous la variante " + variant),
            "nuls_au_dessus_plancher": [
                {"graine": s, "ecart": e, "maxsep": rows[s]["maxsep"]}
                for s, e in au_dessus],
            "nuls_au_dessus_reel": [
                {"graine": s, "maxsep": v} for s, v in au_dessus_reel],
            "mc_mediane_nuls": float(np.median(nuls_mc)),
            "mc_p95_nuls": float(np.percentile(nuls_mc, 95)),
            "mc_n_nuls_au_dessus_reel": int(np.sum(nuls_mc >= REEL_MC)),
            "compagnons_medians_nuls": {
                "delta": float(np.median([rows[s]["delta"] for s in seeds
                                          if rows[s]["delta"] is not None])),
                "f1_vitesse_max": float(np.median(
                    [rows[s]["f1_vitesse_max"] for s in seeds
                     if rows[s]["f1_vitesse_max"] is not None])),
                "f2_courbure_max": float(np.median(
                    [rows[s]["f2_courbure_max"] for s in seeds
                     if rows[s]["f2_courbure_max"] is not None]))},
        }
        for s in seeds:
            table_rows.append({"variante": variant, "graine": s,
                               "source": "github" if s in cfg["github"] else "local",
                               "maxsep": rows[s]["maxsep"], "mc": rows[s]["mc"],
                               "seuil": rows[s]["seuil"], "delta": rows[s]["delta"],
                               "ecart_reel_moins_nul": ecarts[s]})
        v = out["variantes"][variant]
        print(f"Variante {variant} ({cfg['label']}) : nuls maxsep min {v['min_nuls']:.4f} "
              f"médiane {med:.4f} p95 {p95:.4f} max {v['max_nuls']:.4f}")
        print(f"  % sous plancher 0,07 : {pct:.1f} % ({v['n_sous_plancher']}/200) ; "
              f"rang réel {rang}/201 ; d p95 {v['d_contre_p95']:+.4f}")
        print(f"  MC nuls médiane {v['mc_mediane_nuls']:.4f} p95 {v['mc_p95_nuls']:.4f} ; "
              f"nuls MC ≥ réel : {v['mc_n_nuls_au_dessus_reel']}/200")
        print(f"  VERDICT variante {variant} : {verdict} — {v['lecture_compte']}")

    with open(f"{PDAC}/extraction_8113.json", "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2, ensure_ascii=False)
    with open(f"{PDAC}/nulls_8113_table.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(table_rows[0].keys()))
        w.writeheader()
        w.writerows(table_rows)
    print(f"Écrit : extraction_8113.json SHA {sha(PDAC + '/extraction_8113.json')}")
    print(f"Écrit : nulls_8113_table.csv SHA {sha(PDAC + '/nulls_8113_table.csv')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
