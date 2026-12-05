#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Extraction et jugement §8.109 — GSE310252 (12 runs v6.2 fast).

Protocole gelé PROTOCOL_8109_gse310252.md (4 déc. 2026 22h46 UTC,
SHA 56a7cec5...), écrit avant les résultats.
maxsep = run_pipeline.threshold_metadata.threshold_optimization
.best_config.metrics.max_separation ; MC = 0,3*s_norm +
0,3*stability + 0,2*robustness + 0,2*sharpness (best_config.metrics).
Verdict règle gelée §8.93 §4 (plancher 0,07) contre 10 nuls frais
graines 9711-9720 ; s42 rapporté séparément (A2 classique).
Tests directs : Spearman flux vs KRAS (KRAS relu de la matrice
déposée, ENSG00000133703, trié croissant = ordre du CSV réel).
Compagnons : Delta, L7a, L7b, falsification, cascade F1/F2,
Q1-Q6, 29 estimateurs / 4 tests de bruit (statuts et comptes).
Usage : python3 extract_8109.py
Sortie : extraction_8109.json + table imprimée.
"""
import hashlib
import json
import sys

import numpy as np
import pandas as pd

PDAC = "/home/hatch/workspace/runs/pdac-v6"
REAL_CSV = PDAC + "/pdac_8109_gse310252_fluxes.csv"
MATRIX = PDAC + "/GSE310252_matrix2log_20251117.txt.gz"
KRAS_ENSG = "ENSG00000133703"
RUNS = {"reel": "results_fast_v62_8109_gse310252"}
for s in range(9711, 9721):
    RUNS[f"nul_s{s}"] = f"results_fast_v62_8109_gse310252_nul_s{s}"
RUNS["nul_s42"] = "results_fast_v62_8109_gse310252_nul_s42"
PLANCHER = 0.07


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def clean(obj):
    if isinstance(obj, dict):
        return {k: clean(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [clean(v) for v in obj]
    if isinstance(obj, float) and (np.isnan(obj) or np.isinf(obj)):
        return None
    return obj


def read_run(d):
    path = f"{PDAC}/{d}/master_results.json"
    j = json.load(open(path))
    bc = j["run_pipeline"]["threshold_metadata"][
        "threshold_optimization"]["best_config"]
    m = bc["metrics"]
    mc = (0.3 * float(m["s_norm"]) + 0.3 * float(m["stability"])
          + 0.2 * float(m["robustness"]) + 0.2 * float(m["sharpness"]))
    out = {"dossier": d, "master_results_sha256": sha(path),
           "version": j.get("version"),
           "maxsep": float(m["max_separation"]),
           "s_norm": float(m["s_norm"]),
           "stabilite": float(m["stability"]),
           "robustesse": float(m["robustness"]),
           "sharpness": float(m["sharpness"]),
           "mc": mc,
           "seuil": float(bc["threshold"]) if bc["threshold"] is not None else None}
    # Compagnons (lecture seule, ne décident pas)
    try:
        h = j.get("holographic_tension_state") or {}
        out["delta"] = h.get("Delta_tension")
        out["dominant_regime"] = h.get("dominant_regime")
        out["falsification"] = h.get("falsification_vs_null")
        out["d_vector"] = h.get("D_vector")
    except Exception as e:
        out["delta"] = None
        out["compagnons_erreur"] = str(e)
    try:
        pl = j.get("prediction_levels") or {}
        out["l7a"] = pl.get("L7a_coherence")
        out["l7b"] = pl.get("L7b_robustesse")
    except Exception:
        out["l7a"] = out["l7b"] = None
    try:
        casc = j.get("five_threshold_cascade") or {}
        out["cascade"] = {k: casc.get(k) for k in [
            "status", "T_-2_F2_pre_onset", "T_-1_F1_pre_inflection",
            "T_0_Monte_Carlo_Central", "T_+1_F1_post_deceleration",
            "T_+2_F2_post_attractor", "zones", "max_F1_velocity",
            "max_F2_curvature"]}
    except Exception:
        out["cascade"] = None
    try:
        scores = j["run_pipeline"].get("scores") or {}
        out["q_scores_cles"] = sorted(scores.keys())
        top = j["run_pipeline"].get("top_signatures") or {}
        out["q_top_signatures"] = {
            k: (v[:3] if isinstance(v, list) else v)
            for k, v in top.items()}
        ta = j["run_pipeline"].get("transition_analysis") or {}
        out["estimateurs_29"] = sorted(ta.keys())
        out["n_estimateurs"] = len(ta)
        nd = j["run_pipeline"].get("noise_diagnostic") or {}
        eft = nd.get("estimator_four_tests") or {}
        out["bruit_4_tests"] = {
            "status": eft.get("status"),
            "method": eft.get("method"),
            "n_estimators_requested": eft.get("n_estimators_requested"),
            "diagnostic_label": nd.get("diagnostic_label"),
            "avg_variance_proxy_score": nd.get("avg_variance_proxy_score"),
            "n_complete_scores": nd.get("n_complete_scores")}
        csc = nd.get("csd_estimator_consensus") or {}
        out["csd_consensus"] = {
            "status": csc.get("status"),
            "n_estimators_computed": csc.get("n_estimators_computed"),
            "n_estimator_signatures": csc.get("n_estimator_signatures")}
    except Exception as e:
        out["q_erreur"] = str(e)
    return clean(out)


def kras_sorted():
    mat = pd.read_csv(MATRIX, sep="\t", index_col=0)
    vals = mat.loc[KRAS_ENSG].astype(float).values
    return np.sort(vals)


def main():
    rows = {label: read_run(d) for label, d in RUNS.items()}
    reel = rows["reel"]
    nuls = np.array([rows[f"nul_s{s}"]["maxsep"] for s in range(9711, 9721)])
    nuls_mc = np.array([rows[f"nul_s{s}"]["mc"] for s in range(9711, 9721)])
    p95 = float(np.percentile(nuls, 95))
    med = float(np.median(nuls))
    pct = float(100.0 * np.mean((reel["maxsep"] - nuls) > PLANCHER))
    rang = int(1 + np.sum(nuls < reel["maxsep"]))
    if reel["maxsep"] > p95 and pct >= 95.0:
        verdict = "SOLIDE"
    elif reel["maxsep"] > med and pct >= 50.0:
        verdict = "FRAGILE"
    else:
        verdict = "NON"

    df = pd.read_csv(REAL_CSV)
    fluxes = [c for c in df.columns if c != "step"]
    kras = kras_sorted()
    assert len(kras) == len(df), (len(kras), len(df))
    rhos = {f: float(pd.Series(df[f].values).corr(
        pd.Series(kras), method="spearman")) for f in fluxes}
    rhov = np.array(list(rhos.values()))

    out = {"reel": reel,
           "nuls": {f"s{s}": rows[f"nul_s{s}"] for s in range(9711, 9721)},
           "nul_s42": rows["nul_s42"],
           "mediane_nuls": med, "p95_nuls": p95,
           "min_nuls": float(nuls.min()), "max_nuls": float(nuls.max()),
           "pct_sous_plancher": pct,
           "n_sous_plancher": int(np.sum((reel["maxsep"] - nuls) > PLANCHER)),
           "d_contre_mediane": reel["maxsep"] - med,
           "d_contre_p95": reel["maxsep"] - p95,
           "d_min": float(np.min(reel["maxsep"] - nuls)),
           "rang_sur_11": rang, "verdict": verdict,
           "d_s42": reel["maxsep"] - rows["nul_s42"]["maxsep"],
           "mc_reel": reel["mc"],
           "mediane_mc_nuls": float(np.median(nuls_mc)),
           "p95_mc_nuls": float(np.percentile(nuls_mc, 95)),
           "spearman_vs_kras": rhos,
           "delta_rho_median": float(np.median(rhov)),
           "n_flux_positifs": int(np.sum(rhov > 0))}
    with open(f"{PDAC}/extraction_8109.json", "w", encoding="utf-8") as f:
        json.dump(clean(out), f, indent=2, ensure_ascii=False)

    print(f"maxsep réel : {reel['maxsep']:.4f} (seuil {reel['seuil']})")
    for s in range(9711, 9721):
        r = rows[f"nul_s{s}"]
        print(f"nul s{s} : maxsep {r['maxsep']:.4f} MC {r['mc']:.4f} "
              f"écart {reel['maxsep'] - r['maxsep']:+.4f}")
    print(f"s42 : maxsep {rows['nul_s42']['maxsep']:.4f} "
          f"MC {rows['nul_s42']['mc']:.4f} écart {out['d_s42']:+.4f}")
    print(f"nuls : min {nuls.min():.4f} médiane {med:.4f} "
          f"p95 {p95:.4f} max {nuls.max():.4f}")
    print(f"% sous plancher 0,07 : {pct:.1f} % "
          f"({out['n_sous_plancher']}/10) ; d_min {out['d_min']:+.4f}")
    print(f"d médiane {out['d_contre_mediane']:+.4f} ; "
          f"d p95 {out['d_contre_p95']:+.4f} ; rang {rang}/11")
    print(f"MC réel {reel['mc']:.4f} ; MC nuls médiane "
          f"{out['mediane_mc_nuls']:.4f} p95 {out['p95_mc_nuls']:.4f}")
    print("Spearman vs KRAS :",
          " ".join(f"{k}={v:+.3f}" for k, v in rhos.items()))
    print(f"Δρ médian {out['delta_rho_median']:+.4f} ; positifs "
          f"{out['n_flux_positifs']}/{len(fluxes)}")
    print(f"VERDICT : {verdict}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
