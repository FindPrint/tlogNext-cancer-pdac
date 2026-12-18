#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Extraction §8.122 — rotation des contrôles sur les paires FRAGILES.

Protocole gelé : PROTOCOL_8122_rotation_fragiles.md
(SHA 89115c2dff971a21565277168a63f851440e61ee8e022540603dff58c7bf02a9).

24 rotations (12 flux de contrôle × 2 paires GSE181273/GSE184585).
Par rotation : 1 réel + 200 nuls (5 ancres locales, dossiers v62 ;
195 GitHub Actions, dossiers gha). Total 4 824 scores.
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
Lignes de comparaison `step` (contrôle KRAS) : réutilisées de
§8.115 (extraction_8115.json) et §8.101 (extraction_8101.json),
recalculées depuis leurs nuls, aucun re-run.
DÉVIATION MÉCANIQUE nommée : matrice GitHub scindée nulls-a/nulls-b
(limite 256 jobs/matrice ; run 1 49929779849 porte réussie, matrice
refusée ; run 2 49932351513). Graines/entrées/builder/porte inchangés.
DÉVIATION DE VENUE — CORRIGÉE le 17 déc. 2026 à l'extraction : le lot
local, lent sous contention CPU (~8 runs/h mesurés, 20/144 en ~2h08,
redémarrages 23h36 et 01h43 UTC), a finalement terminé 144/144 en
local. Un workflow complément GitHub (pipeline-nulls-lot-8122-
complement.yml) avait été préparé le 17 déc. ~01h45 UTC, mais il n'a
pas été téléversé dans le dépôt (API contents : 404 sur
.github/workflows/pipeline-nulls-lot-8122-complement.yml, vérifié
17 déc. ~14h35 UTC ; liste des runs non vérifiable, limite API 403
atteinte — limite nommée) et aucun artefact complément n'existe sur
disque (0 dossier results_fast_gha_8122_* sans _nul_s). Venue réelle :
144 runs locaux + 4 680 runs GitHub (run 49932351513). Le texte
d'origine de ce docstring décrivait le complément comme exécuté :
corrigé avant extraction, aucun score affecté (la règle de venue
« dossier local si présent » donne les 144 dossiers locaux).

GARDE-FOU : REFUSE un lot incomplet (exit 2 + compte des manquants).
Usage : python3 extract_8122.py
Sorties : extraction_8122.json, table_8122_rotations.csv,
table_8122_4800nuls.csv.
"""
import csv
import json
import os
import sys

import numpy as np
import pandas as pd

PDAC = "/home/hatch/workspace/runs/pdac-v6"
PLANCHER = 0.07
ROTS = json.load(open(f"{PDAC}/rotations_8122_sha.json"))
FLUX_V4 = ["PGC", "REG4", "CLDN18", "MUC17", "MUCL3", "CR2", "KRT20",
           "MUC2", "GSTM1", "CEACAM5", "CLCA1", "MUC16"]


def dirs_for(v):
    tag = f"8122_{v['paire']}_rot_{v['controle'].lower()}"

    def pick(local_dir, gha_dir):
        if os.path.isfile(f"{PDAC}/{local_dir}/master_results.json"):
            return local_dir, "local"
        return gha_dir, "github_complement"

    reel, reel_venue = pick(f"results_fast_v62_{tag}", f"results_fast_gha_{tag}")
    nuls, venues = {}, {}
    for s in range(v["graines_locales"][0], v["graines_locales"][1] + 1):
        d, venue = pick(f"results_fast_v62_{tag}_nul_s{s}",
                        f"results_fast_gha_{tag}_nul_s{s}")
        nuls[s] = d
        venues[s] = venue
    for s in range(v["graines_github"][0], v["graines_github"][1] + 1):
        nuls[s] = f"results_fast_gha_{tag}_nul_s{s}"
        venues[s] = "github"
    return reel, reel_venue, nuls, venues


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
        # Par flux analysé : signes des dérivées par estimateur (29)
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
        # Phases F1/F2 avant/après seuil par flux (estimator_four_tests)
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
        # Diagnostics par flux (variance proxy etc.)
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


def comparaison_step():
    """Lignes step (contrôle KRAS) réutilisées §8.115/§8.101, recalculées."""
    out = {}
    for paire, fn, ref in (("gse181273", "extraction_8115.json", "§8.115"),
                           ("gse184585", "extraction_8101.json", "§8.101")):
        d = json.load(open(f"{PDAC}/{fn}"))
        reel = float(d["reel"]["maxsep"])
        nuls = np.array([d["nuls_maxsep"][k] for k in sorted(d["nuls_maxsep"], key=lambda x: int(x[1:]))])
        v, p95, med, pct = verdict_rotation(reel, nuls)
        out[paire] = {"reel_maxsep": reel, "mediane_nuls": med, "p95_nuls": p95,
                      "n_sous_plancher": int(np.sum((reel - nuls) > PLANCHER)),
                      "pct_sous_plancher": pct, "rang": int(1 + np.sum(nuls < reel)),
                      "verdict": v, "source": f"{fn} ({ref}, réutilisé, aucun re-run)"}
    return out


def main():
    manquants = []
    plan = {}
    for k, v in ROTS.items():
        reel, reel_venue, nuls, venues = dirs_for(v)
        plan[v["rotation"]] = (v, reel, reel_venue, nuls, venues)
        if not os.path.isfile(f"{PDAC}/{reel}/master_results.json"):
            manquants.append(reel)
        for s, d in nuls.items():
            if not os.path.isfile(f"{PDAC}/{d}/master_results.json"):
                manquants.append(d)
    if manquants:
        print(f"REFUS lot incomplet : {len(manquants)} manquants / 4824")
        for m in manquants[:20]:
            print("  ", m)
        return 2

    rotations = {}
    nul_rows = []
    equiv_both = 0
    equiv_ecarts = []
    for r in sorted(plan):
        v, reel_dir, reel_venue, nuls_dirs, venues = plan[r]
        reel = read_best(reel_dir, full=True)
        # Égalité inter-venues là où local ET complément existent
        tag = f"8122_{v['paire']}_rot_{v['controle'].lower()}"
        paires_both = [(f"results_fast_v62_{tag}", f"results_fast_gha_{tag}", "reel")]
        for s in range(v["graines_locales"][0], v["graines_locales"][1] + 1):
            paires_both.append((f"results_fast_v62_{tag}_nul_s{s}",
                                f"results_fast_gha_{tag}_nul_s{s}", f"s{s}"))
        for dl, dg, lab in paires_both:
            if (os.path.isfile(f"{PDAC}/{dl}/master_results.json")
                    and os.path.isfile(f"{PDAC}/{dg}/master_results.json")):
                equiv_both += 1
                a = read_best(dl)["maxsep"]
                b = read_best(dg)["maxsep"]
                if a != b:
                    equiv_ecarts.append({"rotation": r, "run": lab, "local": a, "github": b})
        # Spearman par flux analysé contre le contrôle (CSV de rotation)
        df = pd.read_csv(f"{PDAC}/{v['fichier']}")
        ctrl = v["controle"]
        flux_analyses = [f for f in FLUX_V4 if f != ctrl]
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
            "reel": reel,
            "nuls_maxsep": {f"s{s}": nuls_detail[s]["maxsep"] for s in seeds},
            "nuls_mc": {f"s{s}": nuls_detail[s]["mc"] for s in seeds},
            "nuls_detail": {f"s{s}": nuls_detail[s] for s in seeds},
            "venues": {"reel": reel_venue,
                       "local_v62": [s for s in seeds if venues[s] == "local"],
                       "github_complement": [s for s in seeds if venues[s] == "github_complement"],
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
        print(f"r{r:2d} {v['paire']} ctrl={ctrl:8s} reel {reel['maxsep']:.4f} "
              f"med {med:.4f} p95 {p95:.4f} sous {rotations[f'r{r}']['n_sous_plancher']}/200 "
              f"rang {rang}/201 MC>= {rotations[f'r{r}']['n_mc_nuls_ge_reel']} -> {verdict}")

    out = {"protocole_sha256": "89115c2dff971a21565277168a63f851440e61ee8e022540603dff58c7bf02a9",
           "run_github": "49932351513 (run 2 ; run 1 49929779849 : porte réussie, matrice refusée >256 jobs)",
           "deviation_mecanique": ("Matrice GitHub scindée en nulls-a (rotations 0–11) / "
                                   "nulls-b (rotations 12–23), 156 jobs chacune, après refus "
                                   "de la matrice unique 312 jobs (limite 256). Graines, "
                                   "entrées SHA-vérifiées, builder 894 et porte inchangés ; "
                                   "aucun run n'avait démarré dans la matrice refusée."),
           "deviation_venue": ("Lot local lent sous contention CPU mesurée "
                               "(20/144 en ~2h08 ; redémarrages 23h36 et 01h43 UTC le "
                               "17 déc. 2026), terminé 144/144 en local. Workflow "
                               "complément GitHub préparé (pipeline-nulls-lot-8122-"
                               "complement.yml) mais jamais téléversé (API contents "
                               "404 vérifiée 17 déc. ~14h35 UTC ; liste des runs non "
                               "vérifiable, limite API atteinte — limite nommée) et "
                               "aucun artefact complément sur disque. Venue réelle : "
                               "144 locaux + 4 680 GitHub run 49932351513. Texte "
                               "d'origine corrigé avant extraction ; aucun score "
                               "affecté."),
           "equivalence_inter_venues": {"n_runs_both": equiv_both, "ecarts": equiv_ecarts},
           "rotations": rotations,
           "comparaison_step": comparaison_step(),
           "registre_ordinaire": "inchangé 8/20 (gel §2)",
           "n_scores": 4824}
    json.dump(out, open(f"{PDAC}/extraction_8122.json", "w"), indent=2, ensure_ascii=False)

    with open(f"{PDAC}/table_8122_rotations.csv", "w", newline="") as f:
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
            w.writerow(["step", paire, "step(KRAS)", "", c["reel_maxsep"], "", "",
                        c["mediane_nuls"], c["p95_nuls"], "", "", c["n_sous_plancher"],
                        c["pct_sous_plancher"], c["rang"], c["verdict"], "", "", "",
                        "", "", "", "", "", "", ""])

    with open(f"{PDAC}/table_8122_4800nuls.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["rotation", "paire", "controle", "graine", "venue", "maxsep",
                    "mc", "ecart_reel_moins_nul", "sous_plancher_0_07"])
        w.writerows(nul_rows)
    print("extraction_8122.json + tables écrites")
    return 0


if __name__ == "__main__":
    sys.exit(main())
