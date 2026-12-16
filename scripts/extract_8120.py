#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Extraction §8.120 — GSE205154, nul stratifié sur le devenir métastatique.

Protocole gelé : PROTOCOL_8120_gse205154_stratifie.md
(SHA a97fe3e3c71243562ff68fd62daa17baa59991735166477e8838e81050d62a65).

Lit, pour chaque run, master_results.json (mêmes champs que §8.117) :
  - best_config.metrics : max_separation (principal), s_norm, stability,
    robustness, sharpness ; MC = 0,3·s_norm + 0,3·stability +
    0,2·robustness + 0,2·sharpness (secondaire, jamais seul)
  - reading_synthesis.Delta_tension, falsification_vs_null
  - prediction_levels L7a/L7b, five_threshold_cascade (F1/F2, T_-2..T_+2)
Réel : run §8.117 (results_fast_v62_8117_gse205154), même CSV, non relancé.
Verdict selon la règle gelée §8.93 §4 (plancher 0,07) contre les 200 nuls
stratifiés (10 porte s12401–s12410 + 180 GitHub s12411–s12590 + 10 ancre
s12591–s12600) : SOLIDE-stratifié / FRAGILE-stratifié / NON-stratifié.

DÉVIATION DE VENUE documentée (14 déc. 2026, 22h00–22h02 EST) : le lot
local a été tué 4 fois par des redémarrages machine (19h31, 20h54,
~21h28, ~21h58) puis arrêté volontairement à 22h00 avec 4/20 runs
terminés (s12401–s12404, dossiers v62). Les 16 graines restantes
(s12405–s12410 + s12591–s12600) ont été exécutées sur GitHub Actions
(workflow pipeline-nulls-lot-8120-complement, run 49451751482,
commit b77227d2) : mêmes graines, mêmes entrées SHA-vérifiées, même
builder gelé build_null_895_stratifie.py (d93eb2f6…), nuls identiques
octet à octet à la génération locale (porte d'équivalence §3 :
test_8120_nul_894_s12401.csv == test_8120_nul_895_unique_s12401.csv,
SHA 0af3e210…). L'extraction lit donc ces 16 graines depuis les
dossiers results_fast_gha_8120_… et non les chemins v62 locaux
(s12405/s12406 locaux = figures partielles sans master_results.json,
ignorées). Pool final : 4 locaux + 180 GitHub principal + 16 GitHub
complément = 200. Aucun paramètre du protocole gelé n'a changé.
Registre ordinaire inchangé 8/20 quel que soit le verdict (gel §1).
Descriptif gelé (ne décide pas) : strates le long de l'ordre KRAS,
comparaison au pool ordinaire §8.117 (extraction_8117.json).

GARDE-FOU : REFUSE un lot incomplet (exit 2 + liste des manquants).
Usage : python3 extract_8120.py [--porte]
Sortie : extraction_8120.json (+ table_8120_200nuls_stratifies.csv).
"""
import csv
import json
import os
import sys
from collections import Counter

import numpy as np
import pandas as pd

PDAC = "/home/hatch/workspace/runs/pdac-v6"
REAL_CSV = PDAC + "/pdac_8117_gse205154_fluxes.csv"
STRATES_CSV = PDAC + "/strates_8120_gse205154.csv"
AUDIT_JSON = PDAC + "/audit_8120_report.json"
EXTRACTION_8117 = PDAC + "/extraction_8117.json"
PLANCHER = 0.07
GRAINES_PORTE = list(range(12401, 12411))
GRAINES_GITHUB = list(range(12411, 12591))
GRAINES_ANCRE = list(range(12591, 12601))
GRAINES = GRAINES_PORTE + GRAINES_GITHUB + GRAINES_ANCRE
RUNS = {"reel": "results_fast_v62_8117_gse205154"}
# Déviation de venue (voir docstring) : seuls s12401–s12404 sont des
# runs locaux terminés ; s12405–s12410 + s12591–s12600 viennent du
# complément GitHub Actions (run 49451751482) et se lisent en dossiers GHA.
GRAINES_LOCALES_COMPLETES = list(range(12401, 12405))
GRAINES_COMPLEMENT_GHA = list(range(12405, 12411)) + list(range(12591, 12601))
for s in GRAINES_LOCALES_COMPLETES:
    RUNS[f"nul_s{s}"] = f"results_fast_v62_8120_gse205154_strat_nul_s{s}"
for s in GRAINES_GITHUB + GRAINES_COMPLEMENT_GHA:
    RUNS[f"nul_s{s}"] = f"results_fast_gha_8120_gse205154_strat_nul_s{s}"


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


def verdict_stratifie(reel_maxsep, nuls):
    p95 = float(np.percentile(nuls, 95))
    med = float(np.median(nuls))
    pct = float(100.0 * np.mean((reel_maxsep - nuls) > PLANCHER))
    if reel_maxsep > p95 and pct >= 95.0:
        v = "SOLIDE-stratifié"
    elif reel_maxsep > med and pct >= 50.0:
        v = "FRAGILE-stratifié"
    elif reel_maxsep > p95 and 50.0 <= pct < 95.0:
        v = "FRAGILE-stratifié"
    else:
        v = "NON-stratifié"
    return v, p95, med, pct


def descriptif_strates():
    st = pd.read_csv(STRATES_CSV, dtype={"strate": str})
    audit = json.load(open(AUDIT_JSON))
    kras = np.array(audit["kras_values_sorted"])
    labels = st["strate"].tolist()
    out = {"tailles": dict(Counter(labels)), "par_strate": {}}
    tiers = np.array_split(np.arange(len(labels)), 3)
    out["tiers_kras"] = [dict(Counter(labels[i] for i in t)) for t in tiers]
    for lab in sorted(set(labels)):
        pos = np.array([i for i, x in enumerate(labels) if x == lab])
        out["par_strate"][lab] = {
            "n": int(len(pos)),
            "rang_kras_median": float(np.median(pos)),
            "rang_kras_min": int(pos.min()), "rang_kras_max": int(pos.max()),
            "kras_median": float(np.median(kras[pos])),
            "patients": audit["patients_by_strate"][lab]}
    return out


def main():
    porte = "--porte" in sys.argv
    graines = GRAINES_PORTE if porte else GRAINES
    labels = ["reel"] + [f"nul_s{s}" for s in graines]
    manquants = [l for l in labels if not os.path.isfile(f"{PDAC}/{RUNS[l]}/master_results.json")]
    if manquants:
        print(f"REFUS lot incomplet {len(manquants)}/{len(labels)}:", ", ".join(manquants[:20]))
        return 2
    rows = {l: read_best(RUNS[l]) for l in labels}
    reel = rows["reel"]
    nuls = np.array([rows[f"nul_s{s}"]["maxsep"] for s in graines])
    nuls_mc = np.array([rows[f"nul_s{s}"]["mc"] for s in graines])
    verdict, p95, med, pct = verdict_stratifie(reel["maxsep"], nuls)
    rang = int(1 + np.sum(nuls < reel["maxsep"]))
    ex8117 = json.load(open(EXTRACTION_8117))
    ord_nuls = np.array([ex8117["nuls_maxsep"][k] for k in sorted(ex8117["nuls_maxsep"])])
    out = {"mode": "porte10" if porte else "200nuls_stratifies", "reel": reel,
      "reel_source": "results_fast_v62_8117_gse205154 (run §8.117, non relancé)",
      "nuls_maxsep": {f"s{s}": rows[f"nul_s{s}"]["maxsep"] for s in graines},
      "nuls_mc": {f"s{s}": rows[f"nul_s{s}"]["mc"] for s in graines},
      "nuls_detail": {f"s{s}": rows[f"nul_s{s}"] for s in graines},
      "n_nulls": len(graines), "p95_nuls": p95, "mediane_nuls": med,
      "min_nuls": float(nuls.min()), "max_nuls": float(nuls.max()),
      "pct_sous_plancher": pct, "n_sous_plancher": int(np.sum((reel["maxsep"] - nuls) > PLANCHER)),
      "rang": rang, "rang_sur": len(graines) + 1, "verdict": verdict,
      "mc_reel": reel["mc"], "mediane_mc_nuls": float(np.median(nuls_mc)),
      "p95_mc_nuls": float(np.percentile(nuls_mc, 95)),
      "n_mc_nuls_ge_reel": int(np.sum(nuls_mc >= reel["mc"])),
      "nuls_au_dessus_plancher": [{"graine": int(s), "maxsep": rows[f"nul_s{s}"]["maxsep"],
        "ecart": reel["maxsep"] - rows[f"nul_s{s}"]["maxsep"]} for s in graines
        if reel["maxsep"] - rows[f"nul_s{s}"]["maxsep"] <= PLANCHER],
      "comparaison_pool_ordinaire_8117": {
        "mediane": float(np.median(ord_nuls)), "p95": float(np.percentile(ord_nuls, 95)),
        "min": float(ord_nuls.min()), "max": float(ord_nuls.max()),
        "n_sous_plancher": ex8117["n_sous_plancher"], "rang_reel": ex8117["rang"],
        "verdict": ex8117["verdict"]},
      "descriptif_strates": descriptif_strates(),
      "deviation_venue": ("Lot local tué 4 fois par redémarrages machine puis arrêté "
        "volontairement le 14 déc. 2026 à 22h00 EST (4/20 terminés : s12401–s12404). "
        "Les 16 graines restantes (s12405–s12410 + s12591–s12600) ont été exécutées "
        "sur GitHub Actions, workflow pipeline-nulls-lot-8120-complement, run "
        "49451751482, commit b77227d2 : mêmes graines/entrées SHA-vérifiées/builder "
        "gelé, nuls identiques octet à octet (porte d'équivalence §3). Extraction "
        "depuis les dossiers GHA pour ces 16 graines ; figures partielles locales "
        "s12405/s12406 ignorées. Aucun paramètre gelé modifié."),
      "venues": {"local_v62": GRAINES_LOCALES_COMPLETES,
                 "github_principal": GRAINES_GITHUB,
                 "github_complement_run_49451751482": GRAINES_COMPLEMENT_GHA},
      "registre_ordinaire": "inchangé 8/20 (gel §1)"}
    fn = "extraction_8120_porte.json" if porte else "extraction_8120.json"
    json.dump(out, open(f"{PDAC}/{fn}", "w"), indent=2, ensure_ascii=False)
    if not porte:
        with open(f"{PDAC}/table_8120_200nuls_stratifies.csv", "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["graine", "maxsep", "mc", "ecart_reel_moins_nul", "sous_plancher_0_07"])
            for s in graines:
                m = rows[f"nul_s{s}"]["maxsep"]
                w.writerow([s, m, rows[f"nul_s{s}"]["mc"], reel["maxsep"] - m,
                            int(reel["maxsep"] - m > PLANCHER)])
    print(f"reel maxsep {reel['maxsep']:.4f} seuil {reel['seuil']} MC {reel['mc']:.4f}")
    print(f"nuls stratifiés n={len(graines)} min {nuls.min():.4f} med {med:.4f} p95 {p95:.4f} max {nuls.max():.4f}")
    print(f"sous plancher {out['n_sous_plancher']}/{len(graines)} ({pct:.1f}%) rang {rang}/{len(graines) + 1}")
    print(f"pool ordinaire §8.117 : med {out['comparaison_pool_ordinaire_8117']['mediane']:.4f} "
          f"p95 {out['comparaison_pool_ordinaire_8117']['p95']:.4f} rang réel {ex8117['rang']}/201")
    print(f"MC nuls med {out['mediane_mc_nuls']:.4f} p95 {out['p95_mc_nuls']:.4f} >=reel {out['n_mc_nuls_ge_reel']}")
    print(f"VERDICT {'porte 10 (non décisionnel)' if porte else '200 nuls stratifiés'} : {verdict}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
