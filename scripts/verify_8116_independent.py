#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Vérification indépendante §8.116 — relecture des 201 master_results.json
(réel tenu §8.50 + 13 nuls existants + 180 GitHub + 7 ancre locale) par
un chemin de code séparé d'extract_8116.py (aucun import partagé, accès
JSON direct), recomposition S_sep = max_separation x stability et
MC = 0,3*s_norm + 0,3*stability + 0,2*robustness + 0,2*sharpness,
verdicts recalculés selon la règle gelée §8.93 §4 (plancher 0,07,
p95 quantile linéaire numpy — définition gelée du protocole
PROTOCOL_8116_mtap_200nuls.md), comparaison à extraction_8116.json :
écart 0 exigé sur S_sep, max_separation, MC, Delta de chaque run et
sur tous les agrégats/comptages de verdict. Code 1 si écart ou lot
incomplet.

Usage : python3 verify_8116_independent.py
"""
import json
import os
import sys

import numpy as np

PDAC = "/home/hatch/workspace/runs/pdac-v6"
LOT = PDAC + "/lot_8116"
PLANCHER = 0.07
OLD = [42, 7, 123, 1011, 2022, 3033, 4044, 5055, 6066, 7077, 8088,
       9099, 11111]
FRESH = list(range(11801, 11988))


def dossier(seed):
    if seed == 42:
        return PDAC + "/results_fast_v62_mtap_nul"
    if seed in OLD:
        return f"{PDAC}/results_fast_v62_mtap_nul_s{seed}"
    if seed <= 11980:
        return f"{LOT}/results_fast_gha_8116_mtap_nul_s{seed}"
    return f"{LOT}/results_fast_8116_mtap_nul_s{seed}"


def lire(d):
    with open(d + "/master_results.json", encoding="utf-8") as f:
        j = json.load(f)
    m = (j["run_pipeline"]["threshold_metadata"]["threshold_optimization"]
         ["best_config"]["metrics"])
    maxsep = float(m["max_separation"])
    stab = float(m["stability"])
    rs = j.get("reading_synthesis") or {}
    return {
        "s_sep": maxsep * stab,
        "maxsep": maxsep,
        "mc": (0.3 * float(m["s_norm"]) + 0.3 * stab
               + 0.2 * float(m["robustness"])
               + 0.2 * float(m["sharpness"])),
        "delta": (float(rs["Delta_tension"])
                  if rs.get("Delta_tension") is not None else None),
    }


def juge(reel, valeurs):
    xs = np.array(valeurs, dtype=float)
    p95 = float(np.percentile(xs, 95))
    med = float(np.median(xs))
    n_sous = int(np.sum((reel - xs) > PLANCHER))
    pct = 100.0 * n_sous / len(xs)
    if reel > p95 and pct >= 95.0:
        verdict = "SOLIDE"
    elif reel <= med or pct < 50.0:
        verdict = "NON"
    else:
        verdict = "FRAGILE"
    return {"verdict": verdict, "mediane_nuls": med, "p95_nuls": p95,
            "min_nuls": float(xs.min()), "max_nuls": float(xs.max()),
            "n_sous_plancher": n_sous, "pct_sous_plancher": pct,
            "rang_reel": int(1 + np.sum(xs < reel)),
            "n_nuls_au_dessus_ou_egal_reel": int(np.sum(xs >= reel))}


def main():
    chemins = {"reel": PDAC + "/results_fast_v62_mtap_850"}
    for s in OLD + FRESH:
        chemins[s] = dossier(s)
    manquants = [str(k) for k, d in chemins.items()
                 if not os.path.isfile(d + "/master_results.json")]
    if manquants:
        print(f"REFUS : lot incomplet, {len(manquants)}/201 manquants : "
              + ", ".join(manquants[:20]), file=sys.stderr)
        return 1
    if not os.path.isfile(PDAC + "/extraction_8116.json"):
        print("REFUS : extraction_8116.json absent.", file=sys.stderr)
        return 1
    with open(PDAC + "/extraction_8116.json", encoding="utf-8") as f:
        ext = json.load(f)

    reel = lire(chemins["reel"])
    nuls = {s: lire(chemins[s]) for s in OLD + FRESH}
    ecarts = []
    for cle in ("s_sep", "maxsep", "mc", "delta"):
        ecarts.append(abs(reel[cle] - ext["reel"][cle]))
        for s in OLD + FRESH:
            ecarts.append(abs(nuls[s][cle] - ext["nuls"][f"s{s}"][cle]))

    controles = [
        ("principal_s_sep_200", juge(reel["s_sep"],
                                     [nuls[s]["s_sep"] for s in OLD + FRESH])),
        ("secondaire_maxsep_200", juge(reel["maxsep"],
                                       [nuls[s]["maxsep"]
                                        for s in OLD + FRESH])),
    ]
    for nom, calc in controles:
        ref = ext[nom]
        for cle in ("mediane_nuls", "p95_nuls", "min_nuls", "max_nuls",
                    "pct_sous_plancher"):
            ecarts.append(abs(calc[cle] - ref[cle]))
        ok = (calc["verdict"] == ref["verdict"]
              and calc["n_sous_plancher"] == ref["n_sous_plancher"]
              and calc["rang_reel"] == ref["rang_reel"]
              and calc["n_nuls_au_dessus_ou_egal_reel"]
              == ref["n_nuls_au_dessus_ou_egal_reel"])
        print(f"{nom} : verdict {calc['verdict']} mediane "
              f"{calc['mediane_nuls']:.6f} p95 {calc['p95_nuls']:.6f} "
              f"sous plancher {calc['n_sous_plancher']}/200 "
              f"rang {calc['rang_reel']}/201 concordance : {ok}")
        if not ok:
            ecarts.append(1.0)

    for cle, ref_cle in (("s_sep", "s_sep"), ("maxsep", "maxsep")):
        calc = juge(reel[cle], [nuls[s][cle] for s in FRESH])
        ref = ext["comptages_frais_seuls_187"][ref_cle]
        for k in ("mediane_nuls", "p95_nuls", "pct_sous_plancher"):
            ecarts.append(abs(calc[k] - ref[k]))
        if (calc["n_sous_plancher"] != ref["n_sous_plancher"]
                or calc["rang_reel"] != ref["rang_reel"]):
            ecarts.append(1.0)
        print(f"frais seuls {cle} : sous plancher "
              f"{calc['n_sous_plancher']}/187 p95 {calc['p95_nuls']:.6f} "
              f"rang {calc['rang_reel']}/188")

    mc_xs = np.array([nuls[s]["mc"] for s in OLD + FRESH])
    ecarts.append(abs(float(np.median(mc_xs))
                      - ext["mc_secondaire"]["mediane_nuls"]))
    ecarts.append(abs(float(np.percentile(mc_xs, 95))
                      - ext["mc_secondaire"]["p95_nuls"]))
    if int(np.sum(mc_xs >= reel["mc"])) != \
            ext["mc_secondaire"]["n_nuls_au_dessus_ou_egal_reel"]:
        ecarts.append(1.0)
    d_xs = np.array([nuls[s]["delta"] for s in OLD + FRESH
                     if nuls[s]["delta"] is not None])
    ecarts.append(abs(float(np.median(d_xs))
                      - ext["delta_secondaire"]["mediane_nuls"]))
    ecarts.append(abs(float(np.percentile(d_xs, 95))
                      - ext["delta_secondaire"]["p95_nuls"]))
    if int(np.sum(d_xs >= reel["delta"])) != \
            ext["delta_secondaire"]["n_nuls_au_dessus_ou_egal_reel"]:
        ecarts.append(1.0)

    print(f"Ecart maximal sur {len(ecarts)} comparaisons : {max(ecarts)}")
    if max(ecarts) != 0.0:
        print("ECHEC : ecart non nul.", file=sys.stderr)
        return 1
    print("VERIFICATION INDEPENDANTE : ecart 0 sur les 201 runs, "
          "verdicts et comptages concordants.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
