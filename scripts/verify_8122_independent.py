#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Vérification indépendante §8.122 — ré-extraction des 4 824 scores.

Chemin indépendant de extract_8122.py : lecture directe des
master_results.json, percentiles par interpolation linéaire écrite à la
main (pas numpy.percentile), Spearman par scipy (pas pandas), verdicts
re-dérivés de la règle gelée §8.93 §4. Compare à extraction_8122.json :
écart 0 exigé sur maxsep/MC (mêmes valeurs sources, égalité exacte) ;
écarts de percentiles ≤ 1e-15 nommés, pas masqués.
Sortie : rapport console + verification_8122.json. Exit 0 si écart 0,
exit 3 sinon.
"""
import csv
import json
import math
import os
import sys

from scipy import stats

PDAC = "/home/hatch/workspace/runs/pdac-v6"
PLANCHER = 0.07
ROTS = json.load(open(f"{PDAC}/rotations_8122_sha.json"))
FLUX_V4 = ["PGC", "REG4", "CLDN18", "MUC17", "MUCL3", "CR2", "KRT20",
           "MUC2", "GSTM1", "CEACAM5", "CLCA1", "MUC16"]


def percentile_lin(vals, p):
    xs = sorted(vals)
    if len(xs) == 1:
        return xs[0]
    rank = (p / 100.0) * (len(xs) - 1)
    lo = int(math.floor(rank))
    hi = min(lo + 1, len(xs) - 1)
    frac = rank - lo
    return xs[lo] + frac * (xs[hi] - xs[lo])


def mediane(vals):
    return percentile_lin(vals, 50)


def lire_score(d):
    with open(f"{PDAC}/{d}/master_results.json") as f:
        j = json.load(f)
    m = j["run_pipeline"]["threshold_metadata"]["threshold_optimization"]["best_config"]["metrics"]
    mc = 0.3 * m["s_norm"] + 0.3 * m["stability"] + 0.2 * m["robustness"] + 0.2 * m["sharpness"]
    return float(m["max_separation"]), float(mc)


def verdict(reel, nuls):
    p95 = percentile_lin(nuls, 95)
    med = mediane(nuls)
    pct = 100.0 * sum(1 for x in nuls if reel - x > PLANCHER) / len(nuls)
    if reel > p95 and pct >= 95.0:
        return "SOLIDE", p95, med, pct
    if reel > med and pct >= 50.0:
        return "FRAGILE", p95, med, pct
    if reel > p95 and 50.0 <= pct < 95.0:
        return "FRAGILE", p95, med, pct
    return "NON", p95, med, pct


def main():
    ext = json.load(open(f"{PDAC}/extraction_8122.json"))
    ecarts = []
    ecarts_pct = []
    n_scores = 0
    for k, v in sorted(ROTS.items(), key=lambda kv: kv[1]["rotation"]):
        r = v["rotation"]
        tag = f"8122_{v['paire']}_rot_{v['controle'].lower()}"

        def pick(local_dir, gha_dir):
            if os.path.isfile(f"{PDAC}/{local_dir}/master_results.json"):
                return local_dir
            return gha_dir

        reel_ms, reel_mc = lire_score(pick(f"results_fast_v62_{tag}",
                                           f"results_fast_gha_{tag}"))
        n_scores += 1
        nuls_ms, nuls_mc = [], []
        for s in range(v["graines"][0], v["graines"][1] + 1):
            if s <= v["graines_locales"][1]:
                d = pick(f"results_fast_v62_{tag}_nul_s{s}",
                         f"results_fast_gha_{tag}_nul_s{s}")
            else:
                d = f"results_fast_gha_{tag}_nul_s{s}"
            ms, mc = lire_score(d)
            nuls_ms.append(ms)
            nuls_mc.append(mc)
            n_scores += 1
            ref = ext["rotations"][f"r{r}"]
            if ms != ref["nuls_maxsep"][f"s{s}"]:
                ecarts.append(f"r{r} s{s} maxsep {ms!r} != {ref['nuls_maxsep'][f's{s}']!r}")
            if mc != ref["nuls_mc"][f"s{s}"]:
                ecarts.append(f"r{r} s{s} mc {mc!r} != {ref['nuls_mc'][f's{s}']!r}")
        ref = ext["rotations"][f"r{r}"]
        if reel_ms != ref["reel"]["maxsep"]:
            ecarts.append(f"r{r} reel maxsep {reel_ms!r} != {ref['reel']['maxsep']!r}")
        if reel_mc != ref["reel"]["mc"]:
            ecarts.append(f"r{r} reel mc {reel_mc!r} != {ref['reel']['mc']!r}")
        vv, p95, med, pct = verdict(reel_ms, nuls_ms)
        rang = 1 + sum(1 for x in nuls_ms if x < reel_ms)
        n_sous = sum(1 for x in nuls_ms if reel_ms - x > PLANCHER)
        n_mc_ge = sum(1 for x in nuls_mc if x >= reel_mc)
        if vv != ref["verdict"]:
            ecarts.append(f"r{r} verdict {vv} != {ref['verdict']}")
        if rang != ref["rang"]:
            ecarts.append(f"r{r} rang {rang} != {ref['rang']}")
        if n_sous != ref["n_sous_plancher"]:
            ecarts.append(f"r{r} n_sous {n_sous} != {ref['n_sous_plancher']}")
        if n_mc_ge != ref["n_mc_nuls_ge_reel"]:
            ecarts.append(f"r{r} mc_ge {n_mc_ge} != {ref['n_mc_nuls_ge_reel']}")
        for nom, a, b in (("p95", p95, ref["p95_nuls"]), ("mediane", med, ref["mediane_nuls"]),
                          ("pct", pct, ref["pct_sous_plancher"])):
            if a != b:
                ecarts_pct.append(f"r{r} {nom} {a!r} vs {b!r} diff {abs(a-b):.3e}")
        # Égalité inter-venues indépendante (local vs complément)
        both = [(f"results_fast_v62_{tag}", f"results_fast_gha_{tag}", "reel")]
        for s in range(v["graines_locales"][0], v["graines_locales"][1] + 1):
            both.append((f"results_fast_v62_{tag}_nul_s{s}",
                         f"results_fast_gha_{tag}_nul_s{s}", f"s{s}"))
        for dl, dg, lab in both:
            if (os.path.isfile(f"{PDAC}/{dl}/master_results.json")
                    and os.path.isfile(f"{PDAC}/{dg}/master_results.json")):
                a, _ = lire_score(dl)
                b, _ = lire_score(dg)
                if a != b:
                    ecarts.append(f"r{r} {lab} inter-venues {a!r} != {b!r}")
        # Spearman indépendant (scipy) sur le CSV de rotation
        rows = list(csv.DictReader(open(f"{PDAC}/{v['fichier']}")))
        ctrl = [float(x[v["controle"]]) for x in rows]
        for f in FLUX_V4:
            if f == v["controle"]:
                continue
            rho = float(stats.spearmanr([float(x[f]) for x in rows], ctrl).statistic)
            ref_rho = ref["reel"]["spearman_vs_controle"][f]
            if abs(rho - ref_rho) > 1e-12:
                ecarts.append(f"r{r} spearman {f} {rho!r} != {ref_rho!r}")
    # Lignes step recalculées indépendamment
    for paire, fn in (("gse181273", "extraction_8115.json"), ("gse184585", "extraction_8101.json")):
        d = json.load(open(f"{PDAC}/{fn}"))
        reel = float(d["reel"]["maxsep"])
        nuls = [d["nuls_maxsep"][kk] for kk in d["nuls_maxsep"]]
        vv, p95, med, pct = verdict(reel, nuls)
        ref = ext["comparaison_step"][paire]
        if vv != ref["verdict"] or (1 + sum(1 for x in nuls if x < reel)) != ref["rang"]:
            ecarts.append(f"step {paire} verdict/rang discordant")
    rapport = {"n_scores_verifies": n_scores,
               "ecarts": ecarts,
               "ecarts_percentiles": ecarts_pct,
               "verdict_verification": "ECART 0" if not ecarts else "ECARTS TROUVES"}
    json.dump(rapport, open(f"{PDAC}/verification_8122.json", "w"), indent=2, ensure_ascii=False)
    print(f"scores vérifiés : {n_scores}")
    print(f"écarts durs : {len(ecarts)}")
    for e in ecarts[:30]:
        print("  ", e)
    print(f"écarts percentiles (nommés) : {len(ecarts_pct)}")
    for e in ecarts_pct[:10]:
        print("  ", e)
    print("VERIFICATION :", rapport["verdict_verification"])
    return 0 if not ecarts else 3


if __name__ == "__main__":
    sys.exit(main())
