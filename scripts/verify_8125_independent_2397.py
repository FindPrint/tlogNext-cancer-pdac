#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Vérification indépendante §8.125 à 2 397 scores (r1 incomplète).

Compagnon de finaliser_8125.py ; verify_8125_independent.py (gelé
pour le lot complet 2 412) reste intact et servira quand le bloc
nulls-8125-r1-b7 existera. Ici : ré-extraction des 2 397 scores
depuis les sources brutes (155 zips GitHub en flux + 72 masters
locaux), code d'extraction réécrit sans import de extract_8125,
recomptage médiane/p95 (percentile linéaire manuel) / % sous
plancher 0,07 / rang / verdicts §8.93 §4 (11 rotations complètes ;
r1 sans verdict), comparaison à extraction_8125.json +
resume_8125.json. Écart 0 exigé (tolérance 1e-12 nommée).
Sortie : verification_8125.json. Exit ≠ 0 si écart.
"""
import gzip
import hashlib
import json
import math
import os
import re
import sys
import zipfile

PDAC = "/home/hatch/workspace/runs/pdac-v6"
DL_DIRS = ["/home/hatch/workspace/browser_downloads/sess-3863105574",
           "/home/hatch/workspace/browser_downloads/sess-1985252736"]
PLANCHER = 0.07
TOL = 1e-12
ROTS = json.load(open(f"{PDAC}/rotations_8125_sha.json"))["rotations"]
STEP_PROTO = {
    "gse71729": (0.2593, 183, 45.5), "gse62452": (0.3100, 176, 48.5),
    "gse21501": (0.2121, 124, 3.0), "gdc_organoid": (0.2542, 171, 24.0),
    "gse194249": (0.2306, 111, 0.5), "gse205154": (0.2123, 189, 19.5),
}


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def scores_depuis_master(j):
    m = (j["run_pipeline"]["threshold_metadata"]
         ["threshold_optimization"]["best_config"]["metrics"])
    mc = (0.3 * m["s_norm"] + 0.3 * m["stability"]
          + 0.2 * m["robustness"] + 0.2 * m["sharpness"])
    return float(m["max_separation"]), mc


def percentile_lineaire(valeurs, q):
    xs = sorted(valeurs)
    n = len(xs)
    pos = q / 100.0 * (n - 1)
    bas = math.floor(pos)
    haut = math.ceil(pos)
    if bas == haut:
        return xs[int(pos)]
    return xs[bas] + (xs[haut] - xs[bas]) * (pos - bas)


def mediane(valeurs):
    xs = sorted(valeurs)
    n = len(xs)
    if n % 2:
        return xs[n // 2]
    return (xs[n // 2 - 1] + xs[n // 2]) / 2.0


def main():
    ecarts = []
    verif = {}
    zips = {}
    for dl in DL_DIRS:
        for f in sorted(os.listdir(dl)):
            m = re.search(r"(nulls-8125-r\d+-b\d+)\.zip$", f)
            if m:
                zips[m.group(1)] = f"{dl}/{f}"
    if len(zips) != 155:
        ecarts.append(f"zips: {len(zips)} != 155")
    for art, path in sorted(zips.items()):
        with zipfile.ZipFile(path) as z:
            for nom in z.namelist():
                if not nom.endswith("master_results.json.gz"):
                    continue
                g = int(nom.split("_nul_s")[1].split("/")[0])
                r = int(re.search(r"8125_r(\d+)_", nom).group(1))
                j = json.loads(gzip.decompress(z.read(nom)))
                md = j["metadata"]
                v = ROTS[f"r{r}"]
                if md["control"] != v["controle"] or md["target_used"] != "PGC" \
                        or md["n_samples"] != v["n"]:
                    ecarts.append(f"{art} s{g}: identité")
                ms, mc = scores_depuis_master(j)
                verif[f"r{r}_s{g}"] = {"maxsep": ms, "mc": mc, "rotation": r,
                                       "graine": g, "type": "nul",
                                       "source": "github"}
                del j
    for r in range(12):
        v = ROTS[f"r{r}"]
        tag = f"8125_r{r}_{v['paire']}_rot_{v['controle'].lower()}"
        j = json.load(open(f"{PDAC}/results_fast_v62_{tag}/master_results.json"))
        md = j["metadata"]
        if md["control"] != v["controle"] or md["target_used"] != "PGC" \
                or md["n_samples"] != v["n"]:
            ecarts.append(f"r{r} reel: identité")
        ms, mc = scores_depuis_master(j)
        verif[f"r{r}_reel"] = {"maxsep": ms, "mc": mc, "rotation": r,
                               "graine": None, "type": "reel", "source": "local"}
        del j
        for g in range(23001 + 200 * r, 23006 + 200 * r):
            j = json.load(open(f"{PDAC}/results_fast_v62_{tag}_nul_s{g}/master_results.json"))
            ms, mc = scores_depuis_master(j)
            verif[f"r{r}_s{g}"] = {"maxsep": ms, "mc": mc, "rotation": r,
                                   "graine": g, "type": "nul", "source": "local"}
            del j
    if len(verif) != 2397:
        ecarts.append(f"n scores ré-extraits {len(verif)} != 2397")

    ext = json.load(open(f"{PDAC}/extraction_8125.json"))
    if set(ext["scores"]) != set(verif):
        ecarts.append("ensembles de clés différents")
    max_ecart = 0.0
    for cle, e in verif.items():
        ref = ext["scores"].get(cle)
        if ref is None:
            continue
        for champ in ("maxsep", "mc"):
            d = abs(e[champ] - ref[champ])
            max_ecart = max(max_ecart, d)
            if d > TOL:
                ecarts.append(f"{cle} {champ}: {e[champ]} vs {ref[champ]}")
        if e["source"] != ref["source"] or e["rotation"] != ref["rotation"] \
                or e["graine"] != ref["graine"] or e["type"] != ref["type"]:
            ecarts.append(f"{cle}: provenance différente")

    resume = json.load(open(f"{PDAC}/resume_8125.json"))
    recompte = {}
    for r in range(12):
        reel = verif[f"r{r}_reel"]["maxsep"]
        reel_mc = verif[f"r{r}_reel"]["mc"]
        nuls = sorted([e for e in verif.values()
                       if e["rotation"] == r and e["type"] == "nul"],
                      key=lambda e: e["graine"])
        ms = [e["maxsep"] for e in nuls]
        med = mediane(ms)
        p95 = percentile_lineaire(ms, 95)
        sous = sum(1 for x in ms if x < reel - PLANCHER) / len(ms) * 100.0
        rang = sum(1 for x in ms if x < reel) + 1
        mc_ge = sum(1 for e in nuls if e["mc"] >= reel_mc)
        if len(nuls) == 200:
            if reel > p95 and sous >= 95.0:
                v = "SOLIDE"
            elif reel <= med or sous < 50.0:
                v = "NON"
            else:
                v = "FRAGILE"
        else:
            v = "SANS VERDICT (incomplète 185/200)"
        recompte[str(r)] = {"mediane": med, "p95": p95,
                            "pct_sous_plancher": sous, "rang": rang,
                            "verdict": v, "mc_nuls_ge_reel": mc_ge,
                            "n_nuls": len(nuls)}
        ref = resume[str(r)]
        for champ in ("mediane", "p95", "pct_sous_plancher"):
            if abs(recompte[str(r)][champ] - ref[champ]) > 1e-9:
                ecarts.append(f"r{r} {champ}: {recompte[str(r)][champ]} vs {ref[champ]}")
        if recompte[str(r)]["rang"] != ref["rang"] \
                or recompte[str(r)]["verdict"] != ref["verdict"] \
                or recompte[str(r)]["mc_nuls_ge_reel"] != ref["mc_nuls_ge_reel"]:
            ecarts.append(f"r{r}: rang/verdict/MC différents")
        st = STEP_PROTO[ROTS[f"r{r}"]["paire"]]
        if (ref["step_reutilise"]["reel"], ref["step_reutilise"]["rang"],
                ref["step_reutilise"]["pct"]) != st:
            ecarts.append(f"r{r}.step: {ref['step_reutilise']} vs protocole {st}")

    sortie = {"protocole_sha256": "8bc4816c9d3b0bf356432b71c2a3daaba3ecab821ab5458a14d7a3eb0436acca",
              "methode": ("ré-extraction indépendante 2 397 scores (155 zips + 72 masters locaux), "
                          "percentile linéaire manuel, règle §8.93 §4 réimplémentée ; "
                          "r1 sans verdict (185/200)"),
              "n_scores_verifies": len(verif),
              "ecart_max_absolu": max_ecart, "tolerance": TOL,
              "ecarts": ecarts, "ecart_0": len(ecarts) == 0,
              "recompte": recompte}
    with open(f"{PDAC}/verification_8125.json", "w") as f:
        json.dump(sortie, f, indent=1, ensure_ascii=False)
    print("verification_8125.json", sha256_file(f"{PDAC}/verification_8125.json"))
    print("écart max :", max_ecart, "| écarts :", len(ecarts))
    for e in ecarts[:20]:
        print(" ", e)
    return 0 if not ecarts else 1


if __name__ == "__main__":
    sys.exit(main())
