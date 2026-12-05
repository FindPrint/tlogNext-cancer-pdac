#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Vérification indépendante §8.113 — re-lecture des 400 master_results.json
par un chemin de code séparé d'extract_8113.py (accès JSON direct, pas
d'import partagé), recomposition MC, verdicts recalculés, comparaison
à extraction_8113.json : écart 0 exigé sur chaque score rapporté
(maxsep et MC des 400 nuls, agrégats, verdicts). Sortie code 1 si écart.

Usage : python3 verify_8113_independent.py
"""
import json
import math
import os
import sys

PDAC = "/home/hatch/workspace/runs/pdac-v6"
LOT = PDAC + "/lot_8113"
REEL = 0.426095
PLANCHER = 0.07
RANGES = {"A": (list(range(11201, 11391)), list(range(11391, 11401))),
          "B": (list(range(11401, 11591)), list(range(11591, 11601)))}


def percentile_linear(xs, q):
    xs = sorted(xs)
    pos = (len(xs) - 1) * q / 100.0
    lo, hi = math.floor(pos), math.ceil(pos)
    if lo == hi:
        return xs[int(pos)]
    return xs[lo] * (hi - pos) + xs[hi] * (pos - lo)


def main():
    ext = json.load(open(f"{PDAC}/extraction_8113.json"))
    ecarts = []
    for variant, (gh, loc) in RANGES.items():
        vals, mcs = {}, {}
        for seed in gh + loc:
            src = "gha_" if seed in gh else ""
            d = f"{LOT}/results_fast_{src}8113_gse313117_nul{variant}_s{seed}"
            j = json.load(open(f"{d}/master_results.json"))
            m = (j["run_pipeline"]["threshold_metadata"]
                 ["threshold_optimization"]["best_config"]["metrics"])
            vals[seed] = float(m["max_separation"])
            mcs[seed] = (0.3 * float(m["s_norm"]) + 0.3 * float(m["stability"])
                         + 0.2 * float(m["robustness"]) + 0.2 * float(m["sharpness"]))
        ev = ext["variantes"][variant]
        for seed in gh + loc:
            ecarts.append(abs(vals[seed] - ev["nuls_maxsep"][f"s{seed}"]))
            ecarts.append(abs(mcs[seed] - ev["nuls_mc"][f"s{seed}"]))
        xs = [vals[s] for s in gh + loc]
        med = percentile_linear(xs, 50)
        p95 = percentile_linear(xs, 95)
        pct = 100.0 * sum(1 for x in xs if REEL - x > PLANCHER) / len(xs)
        rang = 1 + sum(1 for x in xs if x < REEL)
        if REEL > p95 and pct >= 95.0:
            verdict = "SOLIDE-stratifié"
        elif REEL > med and pct >= 50.0:
            verdict = "FRAGILE-stratifié"
        else:
            verdict = "NON-stratifié"
        ecarts += [abs(med - ev["mediane_nuls"]), abs(p95 - ev["p95_nuls"]),
                   abs(pct - ev["pct_sous_plancher"])]
        ok = (rang == ev["rang_sur_201"] and verdict == ev["verdict"])
        print(f"Variante {variant} : médiane {med:.6f} p95 {p95:.6f} "
              f"% plancher {pct:.1f} rang {rang}/201 verdict {verdict} "
              f"concordance extraction : {ok}")
        if not ok:
            ecarts.append(1.0)
    print(f"Écart maximal sur {len(ecarts)} comparaisons : {max(ecarts)}")
    if max(ecarts) != 0.0:
        print("ÉCHEC : écart non nul.", file=sys.stderr)
        return 1
    print("VÉRIFICATION INDÉPENDANTE : écart 0 sur les 400 runs, verdicts concordants.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
