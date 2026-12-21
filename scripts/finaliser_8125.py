#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Finalisation §8.125 à 2 397 scores (r1 incomplète 185/200).

Déviation nommée : la phase `final` de extract_8125.py refuse tant que
les 2 412 scores ne sont pas complets (bloc nulls-8125-r1-b7 absent,
job GitHub annulé au timeout 180 min). Sur instruction explicite du
parent (20 déc. 2026), ce script séparé — extract_8125.py intact —
extrait l'ancre locale (72 scores), fusionne 2 397 scores, juge les
11 rotations complètes (200 nuls) selon la règle gelée §8.93 §4 et
rapporte r1 en descriptif à 185/200 SANS verdict gelé.

Protocole gelé : PROTOCOL_8125_rotations_non.md
SHA 8bc4816c9d3b0bf356432b71c2a3daaba3ecab821ab5458a14d7a3eb0436acca.
Sorties : extraction_8125.json, table_8125_rotations.csv,
table_8125_nuls.csv, resume_8125.json.
"""
import csv
import json
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, "/home/hatch/workspace/runs/pdac-v6")
from extract_8125 import (PDAC, PLANCHER, PROTO_SHA, ROTS, STEP,
                          NOMS_PAIRES, graines, tag_local, identite,
                          extrait_depuis_json, sha256_file)

GRAINES_MANQUANTES = list(range(23311, 23326))


def verdict(reel, nuls):
    med = float(np.median(nuls))
    p95 = float(np.percentile(nuls, 95))  # linéaire (défaut numpy)
    sous = float(np.mean(np.asarray(nuls) < reel - PLANCHER)) * 100.0
    rang = int(np.sum(np.asarray(nuls) < reel)) + 1
    if reel > p95 and sous >= 95.0:
        v = "SOLIDE"
    elif reel <= med or sous < 50.0:
        v = "NON"
    else:
        v = "FRAGILE"
    return {"mediane": med, "p95": p95, "pct_sous_plancher": sous,
            "rang": rang, "verdict": v,
            "ecart_reel_mediane": reel - med, "ecart_reel_p95": reel - p95,
            "nuls_min": float(np.min(nuls)), "nuls_max": float(np.max(nuls))}


def main():
    gh = json.load(open(f"{PDAC}/extraction_8125_github.json"))
    assert gh["n_scores_github"] == 2325, gh["n_scores_github"]
    scores = {}  # clé -> enregistrement
    for cle, s in gh["scores"].items():
        r = int(cle.split("_")[0][1:])
        g = int(cle.split("_s")[1])
        e = dict(s)
        e.update({"rotation": r, "graine": g, "type": "nul",
                  "source": "github"})
        scores[cle] = e

    # --- extraction locale (flux, un master à la fois) ---
    problemes = []
    reels = {}
    for r in range(12):
        v = ROTS[f"r{r}"]
        locales, _ = graines(r)
        tag = tag_local(r, v)
        # réel
        path = f"{PDAC}/results_fast_v62_{tag}/master_results.json"
        j = json.load(open(path))
        problemes += identite(j, r, v, f"r{r} reel")
        e = extrait_depuis_json(j, full=True)
        e.update({"rotation": r, "graine": None, "type": "reel",
                  "source": "local", "dossier": f"results_fast_v62_{tag}"})
        reels[r] = e
        scores[f"r{r}_reel"] = e
        del j
        for g in locales:
            path = f"{PDAC}/results_fast_v62_{tag}_nul_s{g}/master_results.json"
            j = json.load(open(path))
            problemes += identite(j, r, v, f"r{r} s{g}")
            e = extrait_depuis_json(j, full=False)
            e.update({"rotation": r, "graine": g, "type": "nul",
                      "source": "local", "dossier": f"results_fast_v62_{tag}_nul_s{g}"})
            scores[f"r{r}_s{g}"] = e
            del j
    if problemes:
        print("REFUS identité :", problemes)
        return 2
    n_total = len(scores)
    print(f"scores fusionnés : {n_total} (attendu 2397)")
    assert n_total == 2397, n_total

    # --- compagnons directs : Spearman flux vs contrôle (CSV de rotation) ---
    compagnons = {}
    for r in range(12):
        v = ROTS[f"r{r}"]
        df = pd.read_csv(f"{PDAC}/{v['csv']}")
        controle = v["controle"]
        rhos = {}
        for flux in df.columns:
            if flux == controle:
                continue
            rho = df[flux].corr(df[controle], method="spearman")
            rhos[flux] = float(rho)
        vals = np.array(list(rhos.values()))
        compagnons[r] = {"rho_par_flux": rhos,
                         "delta_rho_median": float(np.median(vals)),
                         "n_positifs": int(np.sum(vals > 0)),
                         "n_flux": len(vals)}

    # --- verdicts ---
    resume = {}
    for r in range(12):
        v = ROTS[f"r{r}"]
        reel = reels[r]
        nuls = [scores[k] for k in scores
                if scores[k]["rotation"] == r and scores[k]["type"] == "nul"]
        nuls.sort(key=lambda e: e["graine"])
        maxseps = [e["maxsep"] for e in nuls]
        mcs = [e["mc"] for e in nuls]
        res = verdict(reel["maxsep"], maxseps)
        mc_ge = int(np.sum(np.asarray(mcs) >= reel["mc"]))
        complete = (len(nuls) == 200)
        entree = {"rotation": r, "paire": NOMS_PAIRES[v["paire"]],
                  "controle": v["controle"], "n": v["n"],
                  "n_nuls": len(nuls), "complete": complete,
                  "reel_maxsep": reel["maxsep"], "reel_mc": reel["mc"],
                  "mc_nuls_ge_reel": mc_ge, "mc_nuls_mediane": float(np.median(mcs)),
                  "seuil_reel_pct": reel["seuil"],
                  "seuil_reel_brut": reel["seuil_controle_brut"],
                  "cascade_T_pct": reel["cascade_T_pct"],
                  "cascade_T_brut": reel["cascade_T_brut"],
                  "delta_reel": reel["delta"],
                  "falsification_significative": reel["falsification_significative"],
                  "l7b_verdict": reel["l7b_verdict"],
                  "compagnons": compagnons[r],
                  "step_reutilise": STEP[v["paire"]]}
        entree.update(res)
        if not complete:
            entree["verdict"] = "SANS VERDICT (incomplète 185/200)"
            entree["rang_sur"] = len(nuls) + 1
        resume[r] = entree
        print(f"r{r} {entree['paire']} {v['controle']}: reel {reel['maxsep']:.4f} "
              f"med {res['mediane']:.4f} p95 {res['p95']:.4f} "
              f"sous {res['pct_sous_plancher']:.1f}% rang {res['rang']}/{len(nuls)+1} "
              f"MC>= {mc_ge}/{len(nuls)} -> {entree['verdict']}")

    # --- sorties ---
    sortie = {"protocole_sha256": PROTO_SHA,
              "n_scores": n_total,
              "n_reels": 12, "n_nuls": n_total - 12,
              "artefact_manquant": "nulls-8125-r1-b7",
              "graines_manquantes": GRAINES_MANQUANTES,
              "note": ("Fusion à 2 397 scores : r1 incomplète (185/200), "
                       "verdict gelé r1 en attente des 15 nuls du bloc "
                       "nulls-8125-r1-b7 (relance = décision Zackary)."),
              "scores": scores}
    with open(f"{PDAC}/extraction_8125.json", "w") as f:
        json.dump(sortie, f, indent=1, ensure_ascii=False)
    with open(f"{PDAC}/resume_8125.json", "w") as f:
        json.dump(resume, f, indent=1, ensure_ascii=False)

    with open(f"{PDAC}/table_8125_rotations.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["rotation", "paire", "controle", "n", "n_nuls",
                    "reel_maxsep", "mediane_nuls", "p95_nuls",
                    "pct_sous_plancher", "rang", "rang_sur", "verdict",
                    "reel_mc", "mc_nuls_ge_reel", "mc_nuls_mediane",
                    "seuil_reel_pct", "seuil_reel_brut", "delta_reel",
                    "l7b_verdict", "delta_rho_median", "flux_positifs",
                    "n_flux", "step_reel_reutilise", "step_rang",
                    "step_pct", "step_source"])
        for r in range(12):
            e = resume[r]
            w.writerow([r, e["paire"], e["controle"], e["n"], e["n_nuls"],
                        e["reel_maxsep"], e["mediane"], e["p95"],
                        e["pct_sous_plancher"], e["rang"], e["n_nuls"] + 1,
                        e["verdict"], e["reel_mc"], e["mc_nuls_ge_reel"],
                        e["mc_nuls_mediane"], e["seuil_reel_pct"],
                        e["seuil_reel_brut"], e["delta_reel"],
                        e["l7b_verdict"],
                        e["compagnons"]["delta_rho_median"],
                        e["compagnons"]["n_positifs"],
                        e["compagnons"]["n_flux"],
                        e["step_reutilise"]["reel"], e["step_reutilise"]["rang"],
                        e["step_reutilise"]["pct"], e["step_reutilise"]["source"]])

    with open(f"{PDAC}/table_8125_nuls.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["rotation", "paire", "controle", "graine", "source",
                    "maxsep", "mc", "seuil", "delta", "l7b_verdict"])
        for r in range(12):
            v = ROTS[f"r{r}"]
            nuls = sorted([scores[k] for k in scores
                           if scores[k]["rotation"] == r
                           and scores[k]["type"] == "nul"],
                          key=lambda e: e["graine"])
            for e in nuls:
                w.writerow([r, NOMS_PAIRES[v["paire"]], v["controle"],
                            e["graine"], e["source"], e["maxsep"], e["mc"],
                            e["seuil"], e["delta"], e["l7b_verdict"]])
    for fn in ("extraction_8125.json", "resume_8125.json",
               "table_8125_rotations.csv", "table_8125_nuls.csv"):
        print(fn, sha256_file(f"{PDAC}/{fn}"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
