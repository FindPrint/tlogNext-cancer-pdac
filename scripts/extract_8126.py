#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Extraction §8.126 — 21e paire CPTAC-3 PDAC (contrôle step = rang KRAS).

Protocole gelé : PROTOCOL_8126_21e_paire.md
(SHA-256 7aefe09551ccbf7e48483f0c6c8ded952816a1374bec8e9f3b741bc1b5687ec1).

Scores : porte locale (réel + 10 nuls 26001–26010, rang /11) ; jugement
(réel + 200 nuls 26011–26210 = 190 GitHub Actions run 50515581690 +
10 ancres locales 26201–26210, rang /201). Total 211 scores distincts
(réel compté une fois, présent dans les deux distributions).
Lit, pour chaque run, master_results.json (local) ou
master_results.json.gz (artefacts GitHub, extraction en flux zip par zip,
checkpoint par bloc, reprenable) :
  - best_config.metrics : max_separation (principal), s_norm, stability,
    robustness, sharpness ; MC = 0,3·s_norm + 0,3·stability +
    0,2·robustness + 0,2·sharpness (secondaire, jamais seul)
  - seuil best_config.threshold + unités du contrôle (metadata
    thresholds_in_control_units), cascade F1/F2 (five_threshold_cascade)
  - Delta_tension, falsification, L7a/L7b
  - réel seulement : Q1–Q6 (scores), par flux analysé : Spearman contre
    le contrôle step (rang KRAS ; Spearman invariant au rang, = contre
    KRAS TPM), signes des dérivées 1re/2e par estimateur
    (transition_analysis), phases F1/F2 avant/après seuil
    (estimator_four_tests), diagnostics par flux (all_flux_diagnostics),
    consensus CSD par flux
Verdicts selon la règle gelée §8.93 §4 (plancher 0,07, percentile
linéaire numpy) : porte (10 nuls) puis jugement (200 nuls) ; seul le
jugement décide du registre (SOLIDE → 9/21, sinon 8/21).
GARDE-FOU : --final REFUSE un lot incomplet (exit 2 + compte des
manquants). Aucun run pipeline lancé par ce script (extraction seule).
Usage : python3 extract_8126.py --github   (phase GitHub, checkpoint)
        python3 extract_8126.py --final    (fusion + verdicts + tables)
Sorties : extraction_8126_github.json, extraction_8126.json,
table_8126_porte.csv, table_8126_jugement.csv.
"""
import csv
import gzip
import hashlib
import json
import os
import re
import sys
import zipfile

import numpy as np
import pandas as pd

PDAC = "/home/hatch/workspace/runs/pdac-v6"
DL = "/home/hatch/workspace/browser_downloads/sess-2015556366"
PLANCHER = 0.07
FLUX = ["PGC", "REG4", "CLDN18", "MUC17", "MUCL3", "CR2", "KRT20",
        "MUC2", "GSTM1", "CEACAM5", "CLCA1", "MUC16"]
GRAINES_GITHUB = list(range(26011, 26201))
GRAINES_PORTE = list(range(26001, 26011))
GRAINES_ANCRE = list(range(26201, 26211))


def read_best(j, full=False):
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
    md = j.get("metadata") or {}
    tcu = md.get("thresholds_in_control_units") or {}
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
                                        "T_+2_F2_post_attractor")],
           "csv_path": md.get("csv_path"),
           "control": md.get("control"),
           "cible": md.get("target_used"),
           "n_samples": md.get("n_samples")}
    if full:
        rp = j["run_pipeline"]
        out["scores_Q"] = rp.get("scores")
        out["top_signatures"] = rp.get("top_signatures")
        out["per_estimator"] = rs.get("per_estimator")
        out["dominant_regime"] = rs.get("dominant_regime")
        out["spectral_width_delta"] = rs.get("spectral_width_delta")
        out["control_monotonicity"] = md.get("control_monotonicity")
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
        csd = (nd.get("csd_consensus") or {}).get("flux_results") or []
        for e in csd:
            flux = e.get("flux_name")
            if flux in par_flux:
                par_flux[flux]["csd_majorite"] = e.get("csd_detected")
                par_flux[flux]["csd_classification"] = e.get("classification")
        out["par_flux"] = par_flux
        out["noise_diagnostic_label"] = nd.get("diagnostic_label")
        out["noise_is_variance_proxy"] = nd.get("is_variance_proxy")
        out["csd_n_flux_majorite"] = (nd.get("csd_consensus") or {}).get("n_fluxes_csd_majority")
    return out


def verdict_regle(reel_maxsep, nuls):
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


def phase_github():
    inv = json.load(open(f"{PDAC}/artefacts_8126_sha.json"))
    assert inv["couverture_ok"], "inventaire artefacts non OK — STOP"
    out_path = f"{PDAC}/extraction_8126_github.json"
    done = {}
    if os.path.isfile(out_path):
        done = json.load(open(out_path)).get("nuls_detail", {})
        print(f"checkpoint existant : {len(done)} graines déjà extraites")
    for bloc in range(19):
        art = inv["artefacts"][f"b{bloc}"]
        z = zipfile.ZipFile(art["chemin"])
        for n in sorted(z.namelist()):
            m = re.match(r"results_fast_gha_8126_nul_s(\d+)/master_results\.json\.gz$", n)
            if not m:
                continue
            s = int(m.group(1))
            if f"s{s}" in done:
                continue
            with z.open(n) as fh:
                j = json.loads(gzip.decompress(fh.read()).decode("utf-8"))
            rec = read_best(j)
            rec["venue"] = "github"
            rec["bloc"] = bloc
            rec["entree_zip"] = n
            done[f"s{s}"] = rec
        # checkpoint par bloc
        json.dump({"run_github": "50515581690", "nuls_detail": done},
                  open(out_path, "w"), indent=2, ensure_ascii=False)
        print(f"b{bloc} extrait — total {len(done)}/190")
    manquantes = [s for s in GRAINES_GITHUB if f"s{s}" not in done]
    print(f"phase GitHub terminée : {len(done)}/190, manquantes={manquantes}")
    return 0 if not manquantes else 2


def phase_final():
    gh = json.load(open(f"{PDAC}/extraction_8126_github.json"))["nuls_detail"]
    reel_dir = "results_fast_v62_8126_cptac"
    manquants = []
    if not os.path.isfile(f"{PDAC}/{reel_dir}/master_results.json"):
        manquants.append(reel_dir)
    for s in GRAINES_PORTE + GRAINES_ANCRE:
        d = f"results_fast_v62_8126_cptac_nul_s{s}"
        if not os.path.isfile(f"{PDAC}/{d}/master_results.json"):
            manquants.append(d)
    for s in GRAINES_GITHUB:
        if f"s{s}" not in gh:
            manquants.append(f"github s{s}")
    if manquants:
        print(f"REFUS lot incomplet : {len(manquants)} manquants")
        for m in manquants[:30]:
            print("  ", m)
        return 2

    reel = read_best(json.load(open(f"{PDAC}/{reel_dir}/master_results.json")), full=True)
    df = pd.read_csv(f"{PDAC}/pdac_8126_cptac_fluxes.csv")
    rhos = {f: float(pd.Series(df[f].values).corr(pd.Series(df["step"].values),
                                                   method="spearman")) for f in FLUX}
    reel["spearman_vs_controle"] = rhos
    reel["delta_rho_median"] = float(np.median(list(rhos.values())))
    reel["n_flux_positifs"] = int(sum(1 for x in rhos.values() if x > 0))

    nuls_detail = {}
    for s in GRAINES_PORTE + GRAINES_ANCRE:
        rec = read_best(json.load(open(f"{PDAC}/results_fast_v62_8126_cptac_nul_s{s}/master_results.json")))
        rec["venue"] = "local"
        nuls_detail[f"s{s}"] = rec
    for s in GRAINES_GITHUB:
        nuls_detail[f"s{s}"] = gh[f"s{s}"]

    def bloc_verdict(graines):
        nuls = np.array([nuls_detail[f"s{s}"]["maxsep"] for s in graines])
        nuls_mc = np.array([nuls_detail[f"s{s}"]["mc"] for s in graines])
        v, p95, med, pct = verdict_regle(reel["maxsep"], nuls)
        rang = int(1 + np.sum(nuls < reel["maxsep"]))
        return {"verdict": v, "reel_maxsep": reel["maxsep"],
                "mediane_nuls": med, "p95_nuls": p95,
                "min_nuls": float(nuls.min()), "max_nuls": float(nuls.max()),
                "n_sous_plancher": int(np.sum((reel["maxsep"] - nuls) > PLANCHER)),
                "pct_sous_plancher": pct, "rang": rang, "rang_sur": len(graines) + 1,
                "mc_reel": reel["mc"], "mediane_mc_nuls": float(np.median(nuls_mc)),
                "p95_mc_nuls": float(np.percentile(nuls_mc, 95)),
                "n_mc_nuls_ge_reel": int(np.sum(nuls_mc >= reel["mc"])),
                "nuls_au_dessus_plancher": [
                    {"graine": int(s), "maxsep": nuls_detail[f"s{s}"]["maxsep"],
                     "ecart": reel["maxsep"] - nuls_detail[f"s{s}"]["maxsep"]}
                    for s in graines
                    if reel["maxsep"] - nuls_detail[f"s{s}"]["maxsep"] <= PLANCHER]}

    porte = bloc_verdict(GRAINES_PORTE)
    jugement = bloc_verdict(GRAINES_GITHUB + GRAINES_ANCRE)
    registre = "9/21" if jugement["verdict"] == "SOLIDE" else "8/21"

    out = {"protocole_sha256": "7aefe09551ccbf7e48483f0c6c8ded952816a1374bec8e9f3b741bc1b5687ec1",
           "run_github": "50515581690 (pipeline-nulls-lot-8126-21e-paire, porte passée, 20/20 jobs succès, 19/19 artefacts)",
           "venues": "21 locaux (réel + 10 porte + 10 ancres jugement) + 190 GitHub Actions",
           "paire": "CPTAC-3 PDAC (21e paire)", "controle": "step (rang KRAS)",
           "n": 161, "csv": "pdac_8126_cptac_fluxes.csv",
           "csv_sha256": "6755ade8c72c1cb1fe7f82f549808fdc422b5be705f6d986e39d89c8b2ffef73",
           "flux_analyses": FLUX, "cible": "PGC",
           "reel": reel,
           "nuls_maxsep": {f"s{s}": nuls_detail[f"s{s}"]["maxsep"]
                           for s in GRAINES_PORTE + GRAINES_GITHUB + GRAINES_ANCRE},
           "nuls_mc": {f"s{s}": nuls_detail[f"s{s}"]["mc"]
                       for s in GRAINES_PORTE + GRAINES_GITHUB + GRAINES_ANCRE},
           "nuls_detail": nuls_detail,
           "porte": porte, "jugement": jugement,
           "registre": registre, "n_scores": 211}
    json.dump(out, open(f"{PDAC}/extraction_8126.json", "w"), indent=2, ensure_ascii=False)

    def table(path, graines):
        with open(path, "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["graine", "venue", "maxsep", "mc", "s_norm", "stabilite",
                        "robustesse", "sharpness", "seuil_pct", "ecart_reel_moins_nul",
                        "sous_plancher_0_07"])
            w.writerow(["reel", "local", reel["maxsep"], reel["mc"], reel["s_norm"],
                        reel["stabilite"], reel["robustesse"], reel["sharpness"],
                        reel["seuil"], "", ""])
            for s in graines:
                d = nuls_detail[f"s{s}"]
                w.writerow([s, d["venue"], d["maxsep"], d["mc"], d["s_norm"],
                            d["stabilite"], d["robustesse"], d["sharpness"],
                            d["seuil"], reel["maxsep"] - d["maxsep"],
                            int(reel["maxsep"] - d["maxsep"] > PLANCHER)])
    table(f"{PDAC}/table_8126_porte.csv", GRAINES_PORTE)
    table(f"{PDAC}/table_8126_jugement.csv", GRAINES_GITHUB + GRAINES_ANCRE)

    for nom, b in (("PORTE", porte), ("JUGEMENT", jugement)):
        print(f"{nom}: reel {b['reel_maxsep']:.4f} med {b['mediane_nuls']:.4f} "
              f"p95 {b['p95_nuls']:.4f} sous {b['n_sous_plancher']}/{b['rang_sur']-1} "
              f"rang {b['rang']}/{b['rang_sur']} MC>= {b['n_mc_nuls_ge_reel']} -> {b['verdict']}")
    print(f"registre : {registre}")
    print("extraction_8126.json + tables écrites")
    return 0


if __name__ == "__main__":
    if "--github" in sys.argv:
        sys.exit(phase_github())
    elif "--final" in sys.argv:
        sys.exit(phase_final())
    else:
        print("usage: extract_8126.py --github | --final")
        sys.exit(1)
