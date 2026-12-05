#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Extraction et jugement §8.116 — consolidation série MTAP à 200 nuls.
Protocole gelé : PROTOCOL_8116_mtap_200nuls.md (5 déc. 2026, go Zackary
16h46 EST « Fait tout cela »), gelé avant tout nul/run §8.116.

Série : TCGA-PAAD v4 ordonnée CN MTAP croissant, 177 tumeurs, contrôle
MTAPCN, 12 flux ; CSV réel pdac_tcga_fluxes_v4_mtap.csv SHA
578b8d3b9b26099d0784ed23754d1cc9717be7f9292eb47e201d186cdbc90df6.
Pipeline v6.2 universal_v6.2.0_cohen.py SHA
f07567c48a5625060c6c4dd7dbed3dd2df915b5c24c91ed6e8a4b735e5ec3abf, jamais
modifié. Constructeur nuls frais build_null_894.py SHA
298a7791b3c91cd4f9f4d49a077d0ffc5ed686fa43124be3168b2195fa3ce683,
--control MTAPCN ; porte d'équivalence graine 1011 vérifiée avant
construction (SHA
e074becc18c253f6139ef2239066b51cbe7a43ed446f7af0e6afbccf632975a4 reproduit octet à octet).

201 master_results.json relus, aucun run relancé ici :
  réel tenu §8.50 : results_fast_v62_mtap_850/
  13 nuls existants §8.46/§8.50 : graines 42 (results_fast_v62_mtap_nul),
    7, 123, 1011, 2022, 3033, 4044, 5055, 6066, 7077, 8088, 9099, 11111
    (results_fast_v62_mtap_nul_s<graine>)
  180 nuls frais GitHub graines 11801-11980 :
    lot_8116/results_fast_gha_8116_mtap_nul_s<graine>/
  7 nuls frais ancre locale graines 11981-11987 :
    lot_8116/results_fast_8116_mtap_nul_s<graine>/
Pool jugé = 200 nuls. GARDE-FOU : refuse si le réel ou un nul manque
(exit 2, manquants listés) — aucun jugement sur lot incomplet.

Score principal : S_sep = max_separation x stability (best_config.
metrics), arbitrage d'origine §8.46/§8.50. Règle §8.93 §4, plancher
0,07 (écart réel - nul > 0,07, dépassement strict), p95 = quantile 95 %
interpolation linéaire numpy (méthode par défaut) :
  SOLIDE  si réel > p95 ET >= 95 % des nuls sous le plancher ;
  NON     si réel <= médiane OU < 50 % sous le plancher ;
  FRAGILE sinon (réel > médiane mais <= p95, ou 50-95 % sous plancher).
Secondaires nommés d'avance, jamais substitués : même règle sur
max_separation ; MC = 0,3*s_norm + 0,3*stability + 0,2*robustness
+ 0,2*sharpness (jamais seul) ; Delta (reading_synthesis.Delta_tension) ;
batterie du réel (29 estimateurs, Q1-Q6, 4 tests de bruit, F1/F2,
cascade, L7a/L7b, falsification). Comptages des 187 frais seuls aussi
rapportés. Hors registre des paires (même cohorte/flux que TCGA v4
contrôle KRAS) : registre inchangé quel que soit le verdict.
Verdicts en analyse, jamais en prédiction.

Usage : python3 extract_8116.py
Sortie : extraction_8116.json + nulls_8116_table.csv + résumé imprimé.
"""
import csv
import hashlib
import json
import os
import sys

import numpy as np

PDAC = "/home/hatch/workspace/runs/pdac-v6"
LOT = PDAC + "/lot_8116"
PLANCHER = 0.07

OLD_SEEDS = [42, 7, 123, 1011, 2022, 3033, 4044, 5055, 6066, 7077,
             8088, 9099, 11111]
GITHUB_SEEDS = list(range(11801, 11981))
ANCHOR_SEEDS = list(range(11981, 11988))
FRESH_SEEDS = GITHUB_SEEDS + ANCHOR_SEEDS
ALL_SEEDS = OLD_SEEDS + FRESH_SEEDS


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def run_dir(seed):
    """(dossier, source) pour une graine de nul."""
    if seed == 42:
        return f"{PDAC}/results_fast_v62_mtap_nul", "existant_846"
    if seed in OLD_SEEDS:
        src = "existant_846" if seed in (7, 123) else "existant_850"
        return f"{PDAC}/results_fast_v62_mtap_nul_s{seed}", src
    if seed in GITHUB_SEEDS:
        return f"{LOT}/results_fast_gha_8116_mtap_nul_s{seed}", "frais_github"
    return f"{LOT}/results_fast_8116_mtap_nul_s{seed}", "frais_ancre_locale"


def read_run(d):
    with open(f"{d}/master_results.json", encoding="utf-8") as f:
        j = json.load(f)
    bc = (j["run_pipeline"]["threshold_metadata"]["threshold_optimization"]
          ["best_config"])
    m = bc["metrics"]
    maxsep = float(m["max_separation"])
    stab = float(m["stability"])
    mc = (0.3 * float(m["s_norm"]) + 0.3 * stab
          + 0.2 * float(m["robustness"]) + 0.2 * float(m["sharpness"]))
    rs = j.get("reading_synthesis") or {}
    pl = j.get("prediction_levels") or {}
    ftc = j.get("five_threshold_cascade") or {}
    fals = rs.get("falsification_vs_null") or {}
    l7a = pl.get("L7a_coherence") or {}
    l7b = pl.get("L7b_robustesse") or {}
    return {
        "s_sep": maxsep * stab,
        "maxsep": maxsep,
        "stabilite": stab,
        "s_norm": float(m["s_norm"]),
        "robustesse": float(m["robustness"]),
        "sharpness": float(m["sharpness"]),
        "mc": mc,
        "seuil": float(bc["threshold"]) if bc["threshold"] is not None else None,
        "delta": (float(rs["Delta_tension"])
                  if rs.get("Delta_tension") is not None else None),
        "falsification_delta_vs_null": (
            float(fals["delta_vs_null"])
            if fals.get("delta_vs_null") is not None else None),
        "falsification_significative": (
            bool(fals["is_significant_nonlinearity"])
            if fals.get("is_significant_nonlinearity") is not None else None),
        "l7a_direction": l7a.get("consensus_direction"),
        "l7a_confiance": (float(l7a["global_confidence"])
                          if l7a.get("global_confidence") is not None else None),
        "l7b_verdict": l7b.get("verdict"),
        "l7b_mode": l7b.get("mode"),
        "f1_vitesse_max": (float(ftc["max_F1_velocity"])
                           if ftc.get("max_F1_velocity") is not None else None),
        "f2_courbure_max": (float(ftc["max_F2_curvature"])
                            if ftc.get("max_F2_curvature") is not None else None),
        "cascade_T": {k: ftc.get(k) for k in
                      ("T_-2_F2_pre_onset", "T_-1_F1_pre_inflection",
                       "T_0_Monte_Carlo_Central",
                       "T_+1_F1_post_deceleration",
                       "T_+2_F2_post_attractor")},
    }


def batterie_reel():
    """Batterie complète du réel tenu §8.50 (résumé fidèle, valeurs lues)."""
    with open(f"{PDAC}/results_fast_v62_mtap_850/master_results.json",
              encoding="utf-8") as f:
        j = json.load(f)
    rp = j["run_pipeline"]
    rs = j.get("reading_synthesis") or {}
    pl = j.get("prediction_levels") or {}
    nd = rp.get("noise_diagnostic") or {}
    eft = nd.get("estimator_four_tests") or {}
    l7a = pl.get("L7a_coherence") or {}
    l7b = pl.get("L7b_robustesse") or {}
    return {
        "per_estimator_29": rs.get("per_estimator"),
        "q_scores": {q: {"n_colonnes": len(v),
                         "top_signatures": (rp.get("top_signatures") or {})
                         .get(q)}
                     for q, v in (rp.get("scores") or {}).items()},
        "noise_diagnostic": {k: nd.get(k) for k in
                             ("noise_col", "opt_threshold", "summary_text",
                              "diagnostic_label", "verdict_level",
                              "avg_variance_proxy_score",
                              "max_variance_proxy_score",
                              "min_variance_proxy_score",
                              "n_complete_scores", "n_partial_diagnostics")},
        "estimator_four_tests": {
            **{k: eft.get(k) for k in
               ("status", "method", "stage", "axis_basis", "f1_f2_basis",
                "threshold", "threshold_status", "n_estimators_requested",
                "n_estimators_computed", "n_estimator_slots",
                "computed_estimators", "completeness")},
            "by_flux": eft.get("by_flux"),
        },
        "cascade": j.get("five_threshold_cascade"),
        "l7a_coherence": {k: l7a.get(k) for k in
                          ("status", "consensus_direction", "probabilities",
                           "global_confidence", "contradiction_penalty")},
        "l7b_robustesse": {k: l7b.get(k) for k in
                           ("version", "mode", "status", "verdict", "checks")},
        "falsification_vs_null": rs.get("falsification_vs_null"),
        "delta_tension": rs.get("Delta_tension"),
        "dominant_regime": rs.get("dominant_regime"),
    }


def juge(reel, nuls):
    """Règle §8.93 §4 (voir en-tête). nuls : np.array."""
    p95 = float(np.percentile(nuls, 95))  # interpolation linéaire numpy
    med = float(np.median(nuls))
    n_sous = int(np.sum((reel - nuls) > PLANCHER))
    pct = 100.0 * n_sous / len(nuls)
    if reel > p95 and pct >= 95.0:
        verdict = "SOLIDE"
    elif reel <= med or pct < 50.0:
        verdict = "NON"
    else:
        verdict = "FRAGILE"
    return {
        "verdict": verdict,
        "reel": float(reel),
        "n_nuls": int(len(nuls)),
        "min_nuls": float(nuls.min()),
        "mediane_nuls": med,
        "p95_nuls": p95,
        "max_nuls": float(nuls.max()),
        "n_sous_plancher": n_sous,
        "pct_sous_plancher": pct,
        "d_contre_mediane": float(reel - med),
        "d_contre_p95": float(reel - p95),
        "d_min": float(np.min(reel - nuls)),
        "rang_reel": int(1 + np.sum(nuls < reel)),
        "n_nuls_au_dessus_ou_egal_reel": int(np.sum(nuls >= reel)),
    }


def comptages(reel, nuls):
    """Mêmes comptages sans verdict (frais seuls, secondaire descriptif)."""
    out = juge(reel, nuls)
    out.pop("verdict")
    return out


def main():
    # Garde-fou : réel + 200 nuls exigés, sinon refus nommé.
    manquants = []
    if not os.path.isfile(f"{PDAC}/results_fast_v62_mtap_850/master_results.json"):
        manquants.append("reel results_fast_v62_mtap_850")
    for seed in ALL_SEEDS:
        d, src = run_dir(seed)
        if not os.path.isfile(f"{d}/master_results.json"):
            manquants.append(f"s{seed} ({src})")
    if manquants:
        print(f"REFUS : lot incomplet — {len(manquants)}/201 "
              f"master_results.json manquants :")
        print(" ", ", ".join(manquants[:20])
              + (" ..." if len(manquants) > 20 else ""))
        return 2

    reel = read_run(f"{PDAC}/results_fast_v62_mtap_850")
    rows = {}
    for seed in ALL_SEEDS:
        d, src = run_dir(seed)
        rows[seed] = {"source": src, **read_run(d)}

    def arr(seeds, key):
        return np.array([rows[s][key] for s in seeds], dtype=float)

    principal = juge(reel["s_sep"], arr(ALL_SEEDS, "s_sep"))
    secondaire = juge(reel["maxsep"], arr(ALL_SEEDS, "maxsep"))
    frais_ssep = comptages(reel["s_sep"], arr(FRESH_SEEDS, "s_sep"))
    frais_maxsep = comptages(reel["maxsep"], arr(FRESH_SEEDS, "maxsep"))
    mc_nuls = arr(ALL_SEEDS, "mc")
    delta_vals = [rows[s]["delta"] for s in ALL_SEEDS
                  if rows[s]["delta"] is not None]
    delta_nuls = np.array(delta_vals, dtype=float)

    def au_dessus_plancher(key):
        return [{"graine": s, "source": rows[s]["source"],
                 "ecart": reel[key] - rows[s][key], key: rows[s][key]}
                for s in sorted(ALL_SEEDS,
                                key=lambda s: reel[key] - rows[s][key])
                if reel[key] - rows[s][key] <= PLANCHER]

    out = {
        "section": "8.116",
        "serie": "pdac_tcga_fluxes_v4_mtap (TCGA-PAAD v4, controle MTAPCN, "
                 "177 tumeurs, 12 flux)",
        "protocole": "PROTOCOL_8116_mtap_200nuls.md (gele 5 dec. 2026)",
        "provenance": {
            "csv_reel_sha256":
                "578b8d3b9b26099d0784ed23754d1cc9717be7f9292eb47e201d186cdbc90df6",
            "pipeline_sha256":
                "f07567c48a5625060c6c4dd7dbed3dd2df915b5c24c91ed6e8a4b735e5ec3abf",
            "constructeur_sha256":
                "298a7791b3c91cd4f9f4d49a077d0ffc5ed686fa43124be3168b2195fa3ce683",
            "porte_equivalence_s1011_sha256":
                "e074becc18c253f6139ef2239066b51cbe7a43ed446f7af0e6afbccf632975a4",
            "graines_existantes": OLD_SEEDS,
            "graines_fraiches_github": [GITHUB_SEEDS[0], GITHUB_SEEDS[-1]],
            "graines_fraiches_ancre": [ANCHOR_SEEDS[0], ANCHOR_SEEDS[-1]],
            "lecture_registre": "hors registre des paires (meme cohorte/flux "
                                "que TCGA v4 KRAS) ; registre inchange",
        },
        "reel": reel,
        "batterie_reel": batterie_reel(),
        "principal_s_sep_200": principal,
        "secondaire_maxsep_200": secondaire,
        "comptages_frais_seuls_187": {"s_sep": frais_ssep,
                                      "maxsep": frais_maxsep},
        "mc_secondaire": {
            "reel": reel["mc"],
            "mediane_nuls": float(np.median(mc_nuls)),
            "p95_nuls": float(np.percentile(mc_nuls, 95)),
            "min_nuls": float(mc_nuls.min()),
            "max_nuls": float(mc_nuls.max()),
            "n_nuls_au_dessus_ou_egal_reel": int(np.sum(mc_nuls >= reel["mc"])),
        },
        "delta_secondaire": {
            "reel": reel["delta"],
            "n_nuls_avec_delta": int(len(delta_nuls)),
            "mediane_nuls": float(np.median(delta_nuls)),
            "p95_nuls": float(np.percentile(delta_nuls, 95)),
            "min_nuls": float(delta_nuls.min()),
            "max_nuls": float(delta_nuls.max()),
            "n_nuls_au_dessus_ou_egal_reel":
                int(np.sum(delta_nuls >= reel["delta"])),
        },
        "nuls_au_dessus_plancher_s_sep": au_dessus_plancher("s_sep"),
        "nuls_au_dessus_plancher_maxsep": au_dessus_plancher("maxsep"),
        "nuls": {f"s{s}": rows[s] for s in ALL_SEEDS},
    }

    with open(f"{PDAC}/extraction_8116.json", "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2, ensure_ascii=False)
    with open(f"{PDAC}/nulls_8116_table.csv", "w", newline="",
              encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["graine", "source", "s_sep", "maxsep", "stabilite",
                    "mc", "delta", "seuil", "ecart_s_sep", "ecart_maxsep"])
        for s in ALL_SEEDS:
            r = rows[s]
            w.writerow([s, r["source"], r["s_sep"], r["maxsep"],
                        r["stabilite"], r["mc"], r["delta"], r["seuil"],
                        reel["s_sep"] - r["s_sep"],
                        reel["maxsep"] - r["maxsep"]])

    for nom, v in (("S_sep principal", principal),
                   ("maxsep secondaire", secondaire)):
        print(f"{nom} : reel {v['reel']:.4f} ; nuls min {v['min_nuls']:.4f} "
              f"mediane {v['mediane_nuls']:.4f} p95 {v['p95_nuls']:.4f} "
              f"max {v['max_nuls']:.4f}")
        print(f"  sous plancher 0,07 : {v['n_sous_plancher']}/200 "
              f"({v['pct_sous_plancher']:.1f} %) ; rang reel "
              f"{v['rang_reel']}/201 ; d p95 {v['d_contre_p95']:+.4f} ; "
              f"VERDICT {v['verdict']}")
    print(f"Frais seuls (187) S_sep : sous plancher "
          f"{frais_ssep['n_sous_plancher']}/187 "
          f"({frais_ssep['pct_sous_plancher']:.1f} %), p95 "
          f"{frais_ssep['p95_nuls']:.4f}, rang {frais_ssep['rang_reel']}/188")
    print(f"MC reel {reel['mc']:.4f}, mediane nuls "
          f"{out['mc_secondaire']['mediane_nuls']:.4f}, nuls >= reel : "
          f"{out['mc_secondaire']['n_nuls_au_dessus_ou_egal_reel']}/200 "
          f"(jamais seul)")
    print(f"Delta reel {reel['delta']}, mediane nuls "
          f"{out['delta_secondaire']['mediane_nuls']:.4f}")
    print(f"Ecrit : extraction_8116.json SHA {sha(PDAC + '/extraction_8116.json')}")
    print(f"Ecrit : nulls_8116_table.csv SHA {sha(PDAC + '/nulls_8116_table.csv')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
