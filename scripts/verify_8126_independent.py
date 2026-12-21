#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Vérification indépendante §8.126 — chemin séparé de extract_8126.py.

Protocole gelé : PROTOCOL_8126_21e_paire.md
(SHA-256 7aefe09551ccbf7e48483f0c6c8ded952816a1374bec8e9f3b741bc1b5687ec1).
Recompute, depuis les sources primaires (zips d'artefacts GitHub +
dossiers locaux), par un code écrit indépendamment :
  - maxsep et MC de chaque run (211 scores : réel + 210 nuls) ;
  - médiane, p95 (percentile linéaire implémenté à la main, sans
    numpy.percentile), rang, % sous plancher 0,07, verdicts porte et
    jugement selon la règle §8.93 §4 réimplémentée depuis le texte du
    protocole ;
  - identité de chaque run (csv_path, control=step, target=PGC,
    n_samples=161) ;
  - couverture des graines (porte 26001–26010, jugement 26011–26210).
Compare à extraction_8126.json : écart 0 exigé sur les scores (égalité
exacte des flottants relus) et sur les statistiques (tolérance 1e-12
nommée pour le percentile manuel contre numpy ; tout écart > 1e-12 =
échec). Sortie : verification_8126.json. Exit ≠ 0 si écart.
Usage : python3 verify_8126_independent.py
"""
import gzip
import json
import math
import os
import re
import sys
import zipfile

PDAC = "/home/hatch/workspace/runs/pdac-v6"
DL = "/home/hatch/workspace/browser_downloads/sess-2015556366"
PLANCHER = 0.07
TOL = 1e-12


def percentile_manuel(valeurs, q):
    """Percentile linéaire (méthode numpy 'linear') réimplémenté."""
    xs = sorted(valeurs)
    n = len(xs)
    if n == 1:
        return xs[0]
    pos = (n - 1) * (q / 100.0)
    lo = int(math.floor(pos))
    hi = int(math.ceil(pos))
    if lo == hi:
        return xs[lo]
    return xs[lo] + (pos - lo) * (xs[hi] - xs[lo])


def scores_depuis_json(j):
    m = j["run_pipeline"]["threshold_metadata"]["threshold_optimization"]["best_config"]["metrics"]
    mc = 0.3 * m["s_norm"] + 0.3 * m["stability"] + 0.2 * m["robustness"] + 0.2 * m["sharpness"]
    md = j.get("metadata") or {}
    return {"maxsep": m["max_separation"], "mc": mc,
            "csv_path": md.get("csv_path"), "control": md.get("control"),
            "cible": md.get("target_used"), "n_samples": md.get("n_samples")}


def verdict_depuis_texte(reel, nuls):
    """Règle §8.93 §4 réimplémentée depuis PROTOCOL_8126 §4."""
    med = percentile_manuel(nuls, 50)
    p95 = percentile_manuel(nuls, 95)
    pct = 100.0 * sum(1 for x in nuls if (reel - x) > PLANCHER) / len(nuls)
    if reel > p95 and pct >= 95.0:
        v = "SOLIDE"
    elif reel <= med or pct < 50.0:
        v = "NON"
    else:
        v = "FRAGILE"
    rang = 1 + sum(1 for x in nuls if x < reel)
    return {"verdict": v, "mediane": med, "p95": p95, "pct": pct,
            "rang": rang, "n_sous": sum(1 for x in nuls if (reel - x) > PLANCHER),
            "min": min(nuls), "max": max(nuls)}


def main():
    problemes = []
    # --- Sources GitHub ---
    gh = {}
    for fn in sorted(os.listdir(DL)):
        if not fn.endswith(".zip") or "nulls-8126-b" not in fn:
            continue
        z = zipfile.ZipFile(os.path.join(DL, fn))
        for n in z.namelist():
            m = re.match(r"results_fast_gha_8126_nul_s(\d+)/master_results\.json\.gz$", n)
            if not m:
                problemes.append(f"entrée inattendue {fn}:{n}")
                continue
            s = int(m.group(1))
            if s in gh:
                problemes.append(f"graine GitHub en double s{s}")
            with z.open(n) as fh:
                j = json.loads(gzip.decompress(fh.read()).decode("utf-8"))
            gh[s] = scores_depuis_json(j)
    # --- Sources locales ---
    reel = scores_depuis_json(json.load(open(f"{PDAC}/results_fast_v62_8126_cptac/master_results.json")))
    loc = {}
    for s in list(range(26001, 26011)) + list(range(26201, 26211)):
        loc[s] = scores_depuis_json(json.load(
            open(f"{PDAC}/results_fast_v62_8126_cptac_nul_s{s}/master_results.json")))

    # --- Couverture + identité ---
    if sorted(gh) != list(range(26011, 26201)):
        problemes.append(f"couverture GitHub {len(gh)}/190")
    if sorted(loc) != list(range(26001, 26011)) + list(range(26201, 26211)):
        problemes.append(f"couverture locale {len(loc)}/20")
    for nom, rec in [("reel", reel)] + [(f"s{s}", r) for s, r in list(gh.items()) + list(loc.items())]:
        if rec["control"] != "step":
            problemes.append(f"{nom}: control={rec['control']}")
        if rec["cible"] != "PGC":
            problemes.append(f"{nom}: cible={rec['cible']}")
        if rec["n_samples"] != 161:
            problemes.append(f"{nom}: n_samples={rec['n_samples']}")

    # --- Verdicts recomputés ---
    porte = verdict_depuis_texte(reel["maxsep"], [loc[s]["maxsep"] for s in range(26001, 26011)])
    jugement = verdict_depuis_texte(
        reel["maxsep"],
        [gh[s]["maxsep"] for s in range(26011, 26201)] + [loc[s]["maxsep"] for s in range(26201, 26211)])
    mc_ge_porte = sum(1 for s in range(26001, 26011) if loc[s]["mc"] >= reel["mc"])
    mc_ge_jug = (sum(1 for s in range(26011, 26201) if gh[s]["mc"] >= reel["mc"])
                 + sum(1 for s in range(26201, 26211) if loc[s]["mc"] >= reel["mc"]))

    # --- Comparaison à l'extraction ---
    ext = json.load(open(f"{PDAC}/extraction_8126.json"))
    ecarts = []
    def cmp(nom, a, b, tol=0.0):
        if a is None or b is None:
            if a is not b:
                ecarts.append(f"{nom}: extraction={a} verif={b}")
            return
        if abs(a - b) > tol:
            ecarts.append(f"{nom}: extraction={a!r} verif={b!r} ecart={abs(a-b):.3e}")
    cmp("reel.maxsep", ext["reel"]["maxsep"], reel["maxsep"])
    cmp("reel.mc", ext["reel"]["mc"], reel["mc"])
    for s in range(26001, 26211):
        src = gh.get(s) or loc.get(s)
        cmp(f"s{s}.maxsep", ext["nuls_maxsep"][f"s{s}"], src["maxsep"])
        cmp(f"s{s}.mc", ext["nuls_mc"][f"s{s}"], src["mc"])
    for nom, vb, ve in (("porte", porte, ext["porte"]), ("jugement", jugement, ext["jugement"])):
        cmp(f"{nom}.mediane", ve["mediane_nuls"], vb["mediane"], TOL)
        cmp(f"{nom}.p95", ve["p95_nuls"], vb["p95"], TOL)
        cmp(f"{nom}.pct", ve["pct_sous_plancher"], vb["pct"], TOL)
        cmp(f"{nom}.min", ve["min_nuls"], vb["min"])
        cmp(f"{nom}.max", ve["max_nuls"], vb["max"])
        if ve["rang"] != vb["rang"]:
            ecarts.append(f"{nom}.rang: extraction={ve['rang']} verif={vb['rang']}")
        if ve["n_sous_plancher"] != vb["n_sous"]:
            ecarts.append(f"{nom}.n_sous: extraction={ve['n_sous_plancher']} verif={vb['n_sous']}")
        if ve["verdict"] != vb["verdict"]:
            ecarts.append(f"{nom}.verdict: extraction={ve['verdict']} verif={vb['verdict']}")
    if ext["porte"]["n_mc_nuls_ge_reel"] != mc_ge_porte:
        ecarts.append(f"porte.mc_ge: extraction={ext['porte']['n_mc_nuls_ge_reel']} verif={mc_ge_porte}")
    if ext["jugement"]["n_mc_nuls_ge_reel"] != mc_ge_jug:
        ecarts.append(f"jugement.mc_ge: extraction={ext['jugement']['n_mc_nuls_ge_reel']} verif={mc_ge_jug}")
    registre_verif = "9/21" if jugement["verdict"] == "SOLIDE" else "8/21"
    if ext["registre"] != registre_verif:
        ecarts.append(f"registre: extraction={ext['registre']} verif={registre_verif}")

    ok = not problemes and not ecarts
    out = {"protocole_sha256": "7aefe09551ccbf7e48483f0c6c8ded952816a1374bec8e9f3b741bc1b5687ec1",
           "methode": "recomputation indépendante depuis zips GitHub + dossiers locaux ; "
                      "percentile linéaire manuel ; règle §8.93 §4 réimplémentée depuis le texte",
           "n_scores_verifies": 211,
           "couverture": {"github": len(gh), "local": len(loc), "reel": 1},
           "problemes": problemes, "ecarts": ecarts,
           "ecart_zero": ok,
           "porte_recalculee": porte, "jugement_recalcule": jugement,
           "mc_ge_porte": mc_ge_porte, "mc_ge_jugement": mc_ge_jug,
           "registre_recalcule": registre_verif}
    json.dump(out, open(f"{PDAC}/verification_8126.json", "w"), indent=2, ensure_ascii=False)
    print(f"vérification : {'ÉCART 0' if ok else 'ÉCARTS'} — problèmes={problemes} écarts={ecarts}")
    print(f"porte {porte['verdict']} rang {porte['rang']}/11 ; "
          f"jugement {jugement['verdict']} rang {jugement['rang']}/201 ; registre {registre_verif}")
    return 0 if ok else 2


if __name__ == "__main__":
    sys.exit(main())
