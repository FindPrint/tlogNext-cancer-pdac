#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Extraction §8.123 — CLDN18 comme contrôle sur les paires SOLIDES, bras couple REG4.

Protocole gelé : PROTOCOL_8123_cldn18_solides.md
(SHA-256 5da635016403e5b1486275401cda585d64bf1d728e47e6a90304483346fd38c2).

12 rotations (0-4 CLDN18 primaire, 5-9 REG4 couple, 10-11 CLDN18 importé
IMMUNE/PARP). Par rotation : 1 réel + 200 nuls (5 ancres locales, dossiers
v62 ; 195 GitHub Actions run 50285632563, dossiers gha). Total 2 412 scores.
Lit, pour chaque run, master_results.json :
  - best_config.metrics : max_separation (principal), s_norm, stability,
    robustness, sharpness ; MC = 0,3·s_norm + 0,3·stability +
    0,2·robustness + 0,2·sharpness (secondaire, jamais seul)
  - seuil best_config.threshold + unités du contrôle (metadata
    thresholds_in_control_units), cascade F1/F2 (five_threshold_cascade)
  - Delta_tension, falsification, L7a/L7b
  - réels seulement : Q1–Q6 (scores), par flux analysé : Spearman contre
    le contrôle (CSV de rotation), signes des dérivées 1re/2e par
    estimateur (transition_analysis), phases F1/F2 avant/après seuil
    (estimator_four_tests), diagnostics par flux (all_flux_diagnostics)
Verdict par rotation selon la règle gelée §8.93 §4 (plancher 0,07,
percentile linéaire numpy, rang /201) : SOLIDE / FRAGILE / NON.
Lignes de comparaison `step` (contrôle KRAS) : réutilisées telles quelles,
aucun re-run — §8.98 (nulls_lot_next/nulls_lot_next_table.json, valeurs
publiées arrondies à 4 décimales, arrondi nommé) pour TCGA_v4, ICGC,
GSE57495, IMMUNE_TCGA, PARP_TCGA ; §8.105 (extraction_8105.json) pour
GSE313117 ; §8.110 (extraction_8110.json) pour GSE310252. Seuil et cascade
`step` lus dans le master_results.json du run réel d'origine de chaque
paire, acceptés seulement si metadata.csv_path = CSV source gelé,
metadata.control = step et maxsep = réel publié (à 5e-5 près) ; sinon
nommés non extractibles.
GARDE-FOU : REFUSE un lot incomplet (exit 2 + compte des manquants).
Usage : python3 extract_8123.py
Sorties : extraction_8123.json, table_8123_rotations.csv,
table_8123_2400nuls.csv.
"""
import csv
import json
import os
import sys

import numpy as np
import pandas as pd

PDAC = "/home/hatch/workspace/runs/pdac-v6"
PLANCHER = 0.07
ROTS = json.load(open(f"{PDAC}/rotations_8123_sha.json"))


def dirs_for(v):
    r = v["rotation"]
    tag_local = f"8123_r{r}_{v['paire']}_rot_{v['controle'].lower()}"
    reel = f"results_fast_v62_{tag_local}"
    nuls, venues = {}, {}
    for s in range(v["graines_locales"][0], v["graines_locales"][1] + 1):
        nuls[s] = f"results_fast_v62_{tag_local}_nul_s{s}"
        venues[s] = "local"
    for s in range(v["graines_github"][0], v["graines_github"][1] + 1):
        nuls[s] = f"results_fast_gha_8123_r{r}_nul_s{s}"
        venues[s] = "github"
    return reel, nuls, venues


def read_best(d, full=False):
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
    tcu = (j.get("metadata") or {}).get("thresholds_in_control_units") or {}
    out = {"maxsep": float(m["max_separation"]),
           "s_norm": float(m["s_norm"]),
           "stabilite": float(m["stability"]),
           "robustesse": float(m["robustness"]),
           "sharpness": float(m["sharpness"]),
           "mc": mc,
           "seuil": float(bc["threshold"]) if bc["threshold"] is not None else None,
           "seuil_controle_brut": (tcu.get("T_0_Monte_Carlo_Central") or {}).get("control_value_raw"),
           "delta": float(rs["Delta_tension"]) if rs.get("Delta_tension") is not None else None,
           "falsification_delta_vs_null": (float(fals["delta_vs_null"])
                                           if fals.get("delta_vs_null") is not None else None),
           "falsification_significative": (bool(fals.get("is_significant_nonlinearity"))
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
           "cascade_T_pct": [ftc.get(k) for k in ("T_-2_F2_pre_onset", "T_-1_F1_pre_inflection",
                                                  "T_0_Monte_Carlo_Central",
                                                  "T_+1_F1_post_deceleration",
                                                  "T_+2_F2_post_attractor")],
           "cascade_T_brut": [(tcu.get(k) or {}).get("control_value_raw")
                              for k in ("T_-2_F2_pre_onset", "T_-1_F1_pre_inflection",
                                        "T_0_Monte_Carlo_Central",
                                        "T_+1_F1_post_deceleration",
                                        "T_+2_F2_post_attractor")]}
    if full:
        rp = j["run_pipeline"]
        out["scores_Q"] = rp.get("scores")
        out["top_signatures"] = rp.get("top_signatures")
        out["per_estimator"] = rs.get("per_estimator")
        out["dominant_regime"] = rs.get("dominant_regime")
        out["spectral_width_delta"] = rs.get("spectral_width_delta")
        out["control_monotonicity"] = (j.get("metadata") or {}).get("control_monotonicity")
        out["cible"] = (j.get("metadata") or {}).get("target_used")
        ta = rp.get("transition_analysis") or {}
        par_flux = {}
        for est, per in ta.items():
            for flux, e in (per or {}).items():
                if flux == "Tous" or not isinstance(e, dict):
                    continue
                pf = par_flux.setdefault(flux, {"n_est": 0, "d1_neg": 0, "d1_pos": 0,
                                                "d2_neg": 0, "d2_pos": 0, "ordres": {}})
                if e.get("status") == "success":
                    pf["n_est"] += 1
                    d1 = e.get("first_derivative"); d2 = e.get("second_derivative")
                    if d1 is not None:
                        pf["d1_neg" if d1 < 0 else "d1_pos"] += 1
                    if d2 is not None:
                        pf["d2_neg" if d2 < 0 else "d2_pos"] += 1
                    o = e.get("order")
                    if o:
                        pf["ordres"][o] = pf["ordres"].get(o, 0) + 1
        nd = rp.get("noise_diagnostic") or {}
        bf = (nd.get("estimator_four_tests") or {}).get("by_flux") or {}
        for flux, ests in bf.items():
            pf = par_flux.setdefault(flux, {"n_est": 0, "d1_neg": 0, "d1_pos": 0,
                                            "d2_neg": 0, "d2_pos": 0, "ordres": {}})
            for der in ("F1", "F2"):
                av = ap = 0
                for est, e in (ests or {}).items():
                    pc = (((e or {}).get("trajectories") or {}).get(der) or {}).get("phase_counts") or {}
                    av += pc.get("before_threshold") or 0
                    ap += pc.get("after_threshold") or 0
                pf[f"{der.lower()}_avant"] = av
                pf[f"{der.lower()}_apres"] = ap
        for e in nd.get("all_flux_diagnostics") or []:
            flux = e.get("flux_name")
            if flux in par_flux:
                par_flux[flux]["variance_proxy_score"] = e.get("variance_proxy_score")
                par_flux[flux]["delta_corr"] = e.get("delta_corr")
                par_flux[flux]["score_coverage"] = e.get("score_coverage")
        out["par_flux"] = par_flux
        out["noise_diagnostic_label"] = nd.get("diagnostic_label")
        out["noise_is_variance_proxy"] = nd.get("is_variance_proxy")
    return out


def verdict_rotation(reel_maxsep, nuls):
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


STEP_REAL_DIRS = {
    "tcga_v4": "results_fast_v62_tcga_v4",
    "icgc": "results_fast_v62_icgc",
    "gse57495": "results_fast_v62_879_geo57495",
    "gse313117": "results_fast_v62_8102_gse313117",
    "gse310252": "results_fast_v62_8109_gse310252",
    "immune_tcga": "results_fast_v62_immune_tcga",
    "parp_tcga": "results_fast_v62_parp_tcga",
}
STEP_SOURCES = {  # paire -> (csv source gelé, réel publié §8.98/§8.105/§8.110)
    "tcga_v4": ("pdac_tcga_fluxes_v4.csv", 0.4623),
    "icgc": ("pdac_icgc_fluxes.csv", 0.4080),
    "gse57495": ("pdac_879_geo57495_fluxes.csv", 0.6381),
    "gse313117": ("pdac_8102_gse313117_fluxes.csv", 0.4260950356607953),
    "gse310252": ("pdac_8109_gse310252_fluxes.csv", 0.4090395028144837),
    "immune_tcga": ("pdac_immune_tcga_fluxes.csv", 0.5309),
    "parp_tcga": ("pdac_tcga_fluxes_parp.csv", 0.3680),
}


def step_reel_detail(paire):
    """Seuil/cascade du run réel step d'origine, seulement si identité vérifiée."""
    d = STEP_REAL_DIRS[paire]
    j = json.load(open(f"{PDAC}/{d}/master_results.json"))
    md = j.get("metadata") or {}
    csv_src, reel_pub = STEP_SOURCES[paire]
    bc = j["run_pipeline"]["threshold_metadata"]["threshold_optimization"]["best_config"]
    ms = float(bc["metrics"]["max_separation"])
    ok = (md.get("csv_path") == csv_src and md.get("control") == "step"
          and abs(ms - reel_pub) < 5e-5)
    if not ok:
        return {"dossier": d, "identite_verifiee": False,
                "csv_path": md.get("csv_path"), "control": md.get("control"),
                "maxsep": ms, "reel_publie": reel_pub}
    det = read_best(d, full=True)
    det["dossier"] = d
    det["identite_verifiee"] = True
    return det


def comparaison_step():
    """Lignes step (contrôle KRAS) réutilisées, aucun re-run."""
    out = {}
    # §8.105 / §8.110 : pleine précision, recalculées depuis leurs nuls
    for paire, fn, ref in (("gse313117", "extraction_8105.json", "§8.105"),
                           ("gse310252", "extraction_8110.json", "§8.110")):
        d = json.load(open(f"{PDAC}/{fn}"))
        reel = float(d["reel"]["maxsep"])
        nuls = np.array([d["nuls_maxsep"][k] for k in sorted(d["nuls_maxsep"], key=lambda x: int(x[1:]))])
        v, p95, med, pct = verdict_rotation(reel, nuls)
        out[paire] = {"reel_maxsep": reel, "mediane_nuls": med, "p95_nuls": p95,
                      "min_nuls": float(nuls.min()), "max_nuls": float(nuls.max()),
                      "n_sous_plancher": int(np.sum((reel - nuls) > PLANCHER)),
                      "pct_sous_plancher": pct, "rang": int(1 + np.sum(nuls < reel)),
                      "verdict": v, "source": f"{fn} ({ref}, réutilisé, aucun re-run)",
                      "reel_detail": step_reel_detail(paire)}
    # §8.98 : table publiée (arrondie 4 décimales, nommé)
    t = json.load(open(f"{PDAC}/nulls_lot_next/nulls_lot_next_table.json"))["table"]
    slugs = {"tcga_v4": "TCGA_v4", "icgc": "ICGC", "gse57495": "GSE57495",
             "immune_tcga": "IMMUNE_TCGA", "parp_tcga": "PARP_TCGA"}
    by_paire = {row["paire"]: row for row in t}
    for paire, cle in slugs.items():
        row = by_paire[cle]
        out[paire] = {"reel_maxsep": row["maxsep_reel"], "mediane_nuls": row["mediane_nuls"],
                      "p95_nuls": row["p95_nuls"], "min_nuls": row["min_nuls"],
                      "max_nuls": row["max_nuls"],
                      "n_sous_plancher": int(round(row["pct_nuls_sous_plancher"] * 2)),
                      "pct_sous_plancher": row["pct_nuls_sous_plancher"],
                      "rang": row["rang_reel_sur_201"], "verdict": row["verdict"],
                      "source": ("nulls_lot_next/nulls_lot_next_table.json (§8.98, "
                                 "réutilisé, aucun re-run ; valeurs publiées arrondies "
                                 "à 4 décimales)"),
                      "reel_detail": step_reel_detail(paire)}
    return out


def main():
    manquants = []
    plan = {}
    for k, v in ROTS.items():
        reel, nuls, venues = dirs_for(v)
        plan[v["rotation"]] = (v, reel, nuls, venues)
        if not os.path.isfile(f"{PDAC}/{reel}/master_results.json"):
            manquants.append(reel)
        for s, d in nuls.items():
            if not os.path.isfile(f"{PDAC}/{d}/master_results.json"):
                manquants.append(d)
    if manquants:
        print(f"REFUS lot incomplet : {len(manquants)} manquants / 2412")
        for m in manquants[:30]:
            print("  ", m)
        return 2

    rotations = {}
    nul_rows = []
    for r in sorted(plan):
        v, reel_dir, nuls_dirs, venues = plan[r]
        reel = read_best(reel_dir, full=True)
        df = pd.read_csv(f"{PDAC}/{v['fichier']}")
        ctrl = v["controle"]
        flux_analyses = v["flux_analyses"]
        rhos = {f: float(pd.Series(df[f].values).corr(pd.Series(df[ctrl].values),
                                                       method="spearman"))
                for f in flux_analyses}
        reel["spearman_vs_controle"] = rhos
        reel["delta_rho_median"] = float(np.median(list(rhos.values())))
        reel["n_flux_positifs"] = int(sum(1 for x in rhos.values() if x > 0))
        seeds = sorted(nuls_dirs)
        nuls_detail = {s: read_best(nuls_dirs[s]) for s in seeds}
        nuls = np.array([nuls_detail[s]["maxsep"] for s in seeds])
        nuls_mc = np.array([nuls_detail[s]["mc"] for s in seeds])
        verdict, p95, med, pct = verdict_rotation(reel["maxsep"], nuls)
        rang = int(1 + np.sum(nuls < reel["maxsep"]))
        rotations[f"r{r}"] = {
            "rotation": r, "paire": v["paire"], "controle": ctrl, "n": v["n"],
            "csv": v["fichier"], "csv_sha256": v["sha256"],
            "flux_analyses": flux_analyses, "cible": v.get("cible"),
            "controle_valeurs_distinctes": v.get("controle_valeurs_distinctes"),
            "controle_egalites": v.get("controle_egalites"),
            "reel": reel,
            "nuls_maxsep": {f"s{s}": nuls_detail[s]["maxsep"] for s in seeds},
            "nuls_mc": {f"s{s}": nuls_detail[s]["mc"] for s in seeds},
            "nuls_detail": {f"s{s}": nuls_detail[s] for s in seeds},
            "venues": {"reel": "local",
                       "local": [s for s in seeds if venues[s] == "local"],
                       "github": [s for s in seeds if venues[s] == "github"]},
            "mediane_nuls": med, "p95_nuls": p95,
            "min_nuls": float(nuls.min()), "max_nuls": float(nuls.max()),
            "n_sous_plancher": int(np.sum((reel["maxsep"] - nuls) > PLANCHER)),
            "pct_sous_plancher": pct, "rang": rang, "rang_sur": 201,
            "verdict": verdict,
            "mc_reel": reel["mc"], "mediane_mc_nuls": float(np.median(nuls_mc)),
            "p95_mc_nuls": float(np.percentile(nuls_mc, 95)),
            "n_mc_nuls_ge_reel": int(np.sum(nuls_mc >= reel["mc"])),
            "nuls_au_dessus_plancher": [
                {"graine": int(s), "maxsep": nuls_detail[s]["maxsep"],
                 "ecart": reel["maxsep"] - nuls_detail[s]["maxsep"]}
                for s in seeds if reel["maxsep"] - nuls_detail[s]["maxsep"] <= PLANCHER]}
        for s in seeds:
            nul_rows.append([r, v["paire"], ctrl, s, venues[s],
                             nuls_detail[s]["maxsep"], nuls_detail[s]["mc"],
                             reel["maxsep"] - nuls_detail[s]["maxsep"],
                             int(reel["maxsep"] - nuls_detail[s]["maxsep"] > PLANCHER)])
        print(f"r{r:2d} {v['paire']:12s} ctrl={ctrl:6s} reel {reel['maxsep']:.4f} "
              f"med {med:.4f} p95 {p95:.4f} sous {rotations[f'r{r}']['n_sous_plancher']}/200 "
              f"rang {rang}/201 MC>= {rotations[f'r{r}']['n_mc_nuls_ge_reel']} -> {verdict}")

    out = {"protocole_sha256": "5da635016403e5b1486275401cda585d64bf1d728e47e6a90304483346fd38c2",
           "run_github": "50285632563 (pipeline-nulls-lot-8123-rotations, porte passée, 157/157 jobs succès, 156/156 artefacts)",
           "venues": "72 locaux (12 réels + 60 ancres) + 2 340 GitHub Actions",
           "rotations": rotations,
           "comparaison_step": comparaison_step(),
           "registre_ordinaire": "inchangé 8/20 (gel §4)",
           "n_scores": 2412}
    json.dump(out, open(f"{PDAC}/extraction_8123.json", "w"), indent=2, ensure_ascii=False)

    with open(f"{PDAC}/table_8123_rotations.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["rotation", "paire", "controle", "n", "reel_maxsep", "seuil_pct",
                    "seuil_controle_brut", "mediane_nuls", "p95_nuls", "min_nuls",
                    "max_nuls", "n_sous_plancher", "pct_sous_plancher", "rang_sur_201",
                    "verdict", "mc_reel", "mediane_mc_nuls", "n_mc_nuls_ge_reel",
                    "delta_rho_median", "n_flux_positifs", "f1_vitesse_max",
                    "f2_courbure_max", "delta_tension", "l7a_direction", "l7b_verdict"])
        for r in sorted(plan):
            x = rotations[f"r{r}"]
            w.writerow([r, x["paire"], x["controle"], x["n"], x["reel"]["maxsep"],
                        x["reel"]["seuil"], x["reel"]["seuil_controle_brut"],
                        x["mediane_nuls"], x["p95_nuls"], x["min_nuls"], x["max_nuls"],
                        x["n_sous_plancher"], x["pct_sous_plancher"], x["rang"],
                        x["verdict"], x["mc_reel"], x["mediane_mc_nuls"],
                        x["n_mc_nuls_ge_reel"], x["reel"]["delta_rho_median"],
                        x["reel"]["n_flux_positifs"], x["reel"]["f1_vitesse_max"],
                        x["reel"]["f2_courbure_max"], x["reel"]["delta"],
                        x["reel"]["l7a_direction"], x["reel"]["l7b_verdict"]])
        for paire, c in out["comparaison_step"].items():
            det = c.get("reel_detail") or {}
            w.writerow(["step", paire, "step(KRAS)", "", c["reel_maxsep"],
                        det.get("seuil"), det.get("seuil_controle_brut"),
                        c["mediane_nuls"], c["p95_nuls"], c["min_nuls"], c["max_nuls"],
                        c["n_sous_plancher"], c["pct_sous_plancher"], c["rang"],
                        c["verdict"], "", "", "", "", "", "", "", "", "", ""])

    with open(f"{PDAC}/table_8123_2400nuls.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["rotation", "paire", "controle", "graine", "venue", "maxsep",
                    "mc", "ecart_reel_moins_nul", "sous_plancher_0_07"])
        w.writerows(nul_rows)
    print("extraction_8123.json + tables écrites")
    return 0


if __name__ == "__main__":
    sys.exit(main())
