#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Vérification indépendante §8.120 — écart 0 exigé avant verdict.

Second chemin de code, indépendant de extract_8120.py :
  1. relit les 201 master_results.json (réel §8.117 + 200 nuls stratifiés)
     par accès direct aux clés, recompose maxsep et MC ;
  2. recompose p95/médiane/plancher/rang/verdict (règle §8.93 §4) ;
  3. compare champ par champ à extraction_8120.json ;
  4. vérifie les CSV nuls générés localement (20/20 : porte + ancre) :
     contrôle step inchangé, multiset de lignes par strate conservé,
     0 NaN, même forme (les CSV GitHub sont régénérés sur runner sous
     SHA vérifiés ; seuls leurs master_results.json reviennent —
     relecture au point 1).

DÉVIATION DE VENUE (14 déc. 2026, 22h00–22h02 EST, voir extract_8120.py) :
seuls s12401–s12404 sont des runs locaux terminés (dossiers v62) ;
s12405–s12410 + s12591–s12600 viennent du complément GitHub Actions
(run 49451751482) et se relisent depuis les dossiers GHA. Les 20 CSV
porte+ancre générés localement restent vérifiés au point 4 : le runner
régénère les mêmes nuls octet à octet (même builder gelé déterministe,
mêmes entrées SHA-vérifiées, porte d'équivalence §3).
Sortie : « ECART 0 » et exit 0 si tout concorde ; sinon liste des écarts,
exit 1. Ne modifie rien.
"""
import json
import os
import sys

import numpy as np
import pandas as pd

PDAC = "/home/hatch/workspace/runs/pdac-v6"
PLANCHER = 0.07
GRAINES = list(range(12401, 12601))
# Dossiers de résultats : 4 locaux terminés, tout le reste en GHA
# (180 principal + 16 complément, déviation de venue documentée).
LOCALES = list(range(12401, 12405))
# CSV nuls générés localement et vérifiés par strate : porte + ancre.
CSV_LOCALES = list(range(12401, 12411)) + list(range(12591, 12601))


def dossier(s):
    if s in LOCALES:
        return f"results_fast_v62_8120_gse205154_strat_nul_s{s}"
    return f"results_fast_gha_8120_gse205154_strat_nul_s{s}"


def lire_scores(chemin):
    with open(chemin) as f:
        j = json.load(f)
    m = j["run_pipeline"]["threshold_metadata"]["threshold_optimization"]["best_config"]["metrics"]
    mc = 0.3 * m["s_norm"] + 0.3 * m["stability"] + 0.2 * m["robustness"] + 0.2 * m["sharpness"]
    return float(m["max_separation"]), float(mc)


def main():
    ecarts = []
    reel_ms, reel_mc = lire_scores(f"{PDAC}/results_fast_v62_8117_gse205154/master_results.json")
    ms, mcs = {}, {}
    for s in GRAINES:
        p = f"{PDAC}/{dossier(s)}/master_results.json"
        if not os.path.isfile(p):
            ecarts.append(f"manquant s{s}")
            continue
        ms[s], mcs[s] = lire_scores(p)
    if len(ms) != 200:
        print(f"ECHEC : {len(ms)}/200 nuls relus")
        for e in ecarts[:20]:
            print(" ", e)
        return 1
    nuls = np.array([ms[s] for s in GRAINES])
    p95 = float(np.percentile(nuls, 95))
    med = float(np.median(nuls))
    n_sous = int(np.sum((reel_ms - nuls) > PLANCHER))
    pct = 100.0 * n_sous / 200.0
    rang = int(1 + np.sum(nuls < reel_ms))
    if reel_ms > p95 and pct >= 95.0:
        verdict = "SOLIDE-stratifié"
    elif (reel_ms > med and pct >= 50.0) or (reel_ms > p95 and 50.0 <= pct < 95.0):
        verdict = "FRAGILE-stratifié"
    else:
        verdict = "NON-stratifié"
    ex = json.load(open(f"{PDAC}/extraction_8120.json"))
    def cmp(nom, a, b):
        if a != b:
            ecarts.append(f"{nom}: extraction={a!r} indépendant={b!r}")
    cmp("reel.maxsep", ex["reel"]["maxsep"], reel_ms)
    cmp("reel.mc", ex["reel"]["mc"], reel_mc)
    for s in GRAINES:
        cmp(f"nuls_maxsep.s{s}", ex["nuls_maxsep"][f"s{s}"], ms[s])
        cmp(f"nuls_mc.s{s}", ex["nuls_mc"][f"s{s}"], mcs[s])
    cmp("p95_nuls", ex["p95_nuls"], p95)
    cmp("mediane_nuls", ex["mediane_nuls"], med)
    cmp("n_sous_plancher", ex["n_sous_plancher"], n_sous)
    cmp("pct_sous_plancher", ex["pct_sous_plancher"], pct)
    cmp("rang", ex["rang"], rang)
    cmp("verdict", ex["verdict"], verdict)
    cmp("min_nuls", ex["min_nuls"], float(nuls.min()))
    cmp("max_nuls", ex["max_nuls"], float(nuls.max()))
    # CSV nuls locaux : intégrité par strate
    real = pd.read_csv(f"{PDAC}/pdac_8117_gse205154_fluxes.csv")
    st = pd.read_csv(f"{PDAC}/strates_8120_gse205154.csv", dtype={"strate": str})
    cols = [c for c in real.columns if c != "step"]
    for s in CSV_LOCALES:
        nul = pd.read_csv(f"{PDAC}/pdac_8120_gse205154_fluxes_strat_nul_s{s}.csv")
        if nul.shape != real.shape or nul.isna().any().any():
            ecarts.append(f"csv s{s}: forme/NaN")
            continue
        if not (nul["step"].values == real["step"].values).all():
            ecarts.append(f"csv s{s}: step modifié")
        for lab, pos in st.groupby("strate").groups.items():
            idx = list(pos)
            if sorted(map(tuple, nul[cols].values[idx].tolist())) != \
               sorted(map(tuple, real[cols].values[idx].tolist())):
                ecarts.append(f"csv s{s}: marginales strate {lab}")
    if ecarts:
        print(f"ECARTS ({len(ecarts)}) :")
        for e in ecarts[:30]:
            print(" ", e)
        return 1
    print(f"ECART 0 : 201 scores relus (4 locaux v62 + 196 GHA dont 16 complément "
          f"run 49451751482), verdict recomposé {verdict} "
          f"(reel {reel_ms:.4f}, sous plancher {n_sous}/200, rang {rang}/201), "
          f"20/20 CSV porte+ancre intègres par strate")
    return 0


if __name__ == "__main__":
    sys.exit(main())
