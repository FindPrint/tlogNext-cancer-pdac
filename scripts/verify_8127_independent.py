#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Vérification indépendante §8.127 — chemin séparé de extract_8127.py.

Protocole gelé : PROTOCOL_8127_cptac_loupes.md
(SHA-256 763f7a831a9208748a57608b31446fcfb9548ce54ccc870d2e69f9bf05341834),
gelé le 21 déc. 2026 avant tout run, mécanique §8.125 répliquée.
Recompute, depuis les sources primaires (zips d'artefacts GitHub
découverts sous ~/workspace/browser_downloads/sess-*/ + dossiers
locaux), par un code écrit indépendamment :
  - maxsep et MC de chaque run (402 scores : 2 réels + 400 nuls) ;
  - médiane, p95 (percentile linéaire implémenté à la main, sans
    numpy.percentile), rang, % sous plancher 0,07, verdicts des
    2 rotations selon la règle §8.93 §4 réimplémentée depuis le
    texte du protocole §3 ;
  - identité de chaque run (control = CLDN18/REG4 selon rotation,
    target=PGC, n_samples = 161) ;
  - couverture des graines (ancres 27001+r·200..27005+r·200,
    GitHub 27006+r·200..27200+r·200, r=0..1) ;
  - valeur `step` réutilisée contre le tableau §1 du protocole
    (transcription indépendante ci-dessous) ;
  - lecture gelée §3 contre les verdicts recalculés.
Compare à extraction_8127.json : écart 0 exigé sur les scores
(égalité exacte des flottants relus) et sur les statistiques
(tolérance 1e-12 nommée pour le percentile manuel contre numpy ;
tout écart > 1e-12 = échec). Sortie : verification_8127.json.
Exit ≠ 0 si écart.
Usage : python3 verify_8127_independent.py
"""
import gzip
import json
import math
import os
import re
import sys
import zipfile

PDAC = "/home/hatch/workspace/runs/pdac-v6"
DL_GLOB = "/home/hatch/workspace/browser_downloads"
PLANCHER = 0.07
TOL = 1e-12
# Transcription indépendante du tableau §1 du protocole (step réutilisé)
STEP_PROTO = {"cptac3": (0.1832, 117, 0.0)}
ROTS = json.load(open(f"{PDAC}/rotations_8127_sha.json"))["rotations"]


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
            "control": md.get("control"), "cible": md.get("target_used"),
            "n_samples": md.get("n_samples")}


def verdict_depuis_texte(reel, nuls):
    """Règle §8.93 §4 réimplémentée depuis PROTOCOL_8127 §3."""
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
    gh = {}  # (r, s) -> scores
    for sess in sorted(os.listdir(DL_GLOB)):
        dl = os.path.join(DL_GLOB, sess)
        if not os.path.isdir(dl):
            continue
        for fn in sorted(os.listdir(dl)):
            if not re.search(r"nulls-8127-r\d+-b\d+\.zip$", fn):
                continue
            z = zipfile.ZipFile(os.path.join(dl, fn))
            for n in z.namelist():
                m = re.match(r"results_fast_gha_8127_r(\d+)_nul_s(\d+)/master_results\.json\.gz$", n)
                if not m:
                    problemes.append(f"entrée inattendue {fn}:{n}")
                    continue
                r, s = int(m.group(1)), int(m.group(2))
                if (r, s) in gh:
                    problemes.append(f"graine GitHub en double r{r} s{s}")
                with z.open(n) as fh:
                    j = json.loads(gzip.decompress(fh.read()).decode("utf-8"))
                gh[(r, s)] = scores_depuis_json(j)
    # --- Sources locales ---
    reels, loc = {}, {}
    for r in range(2):
        v = ROTS[f"r{r}"]
        tag = f"8127_r{r}_{v['paire']}_rot_{v['controle'].lower()}"
        reels[r] = scores_depuis_json(json.load(
            open(f"{PDAC}/results_fast_v62_{tag}/master_results.json")))
        for s in range(27001 + 200 * r, 27006 + 200 * r):
            loc[(r, s)] = scores_depuis_json(json.load(
                open(f"{PDAC}/results_fast_v62_{tag}_nul_s{s}/master_results.json")))

    # --- Couverture + identité ---
    for r in range(2):
        v = ROTS[f"r{r}"]
        att_gh = [(r, s) for s in range(27006 + 200 * r, 27201 + 200 * r)]
        att_loc = [(r, s) for s in range(27001 + 200 * r, 27006 + 200 * r)]
        if sorted(k for k in gh if k[0] == r) != att_gh:
            problemes.append(f"r{r} couverture GitHub {sum(1 for k in gh if k[0]==r)}/195")
        if sorted(k for k in loc if k[0] == r) != att_loc:
            problemes.append(f"r{r} couverture locale {sum(1 for k in loc if k[0]==r)}/5")
        for nom, rec in [(f"r{r} reel", reels[r])] + \
                [(f"r{r} s{s}", gh[(r, s)]) for _, s in att_gh if (r, s) in gh] + \
                [(f"r{r} s{s}", loc[(r, s)]) for _, s in att_loc if (r, s) in loc]:
            if rec["control"] != v["controle"]:
                problemes.append(f"{nom}: control={rec['control']} != {v['controle']}")
            if rec["cible"] != "PGC":
                problemes.append(f"{nom}: cible={rec['cible']} != PGC")
            if rec["n_samples"] != v["n"]:
                problemes.append(f"{nom}: n_samples={rec['n_samples']} != {v['n']}")

    # --- Verdicts recomputés ---
    recalcules = {}
    for r in range(2):
        nuls = [gh[(r, s)]["maxsep"] for s in range(27006 + 200 * r, 27201 + 200 * r)] + \
               [loc[(r, s)]["maxsep"] for s in range(27001 + 200 * r, 27006 + 200 * r)]
        vb = verdict_depuis_texte(reels[r]["maxsep"], nuls)
        vb["mc_ge"] = sum(1 for s in range(27006 + 200 * r, 27201 + 200 * r)
                          if gh[(r, s)]["mc"] >= reels[r]["mc"]) + \
                      sum(1 for s in range(27001 + 200 * r, 27006 + 200 * r)
                          if loc[(r, s)]["mc"] >= reels[r]["mc"])
        recalcules[r] = vb

    # --- Comparaison à l'extraction ---
    ext = json.load(open(f"{PDAC}/extraction_8127.json"))
    ecarts = []
    def cmp(nom, a, b, tol=0.0):
        if a is None or b is None:
            if a is not b:
                ecarts.append(f"{nom}: extraction={a} verif={b}")
            return
        if abs(a - b) > tol:
            ecarts.append(f"{nom}: extraction={a!r} verif={b!r} ecart={abs(a-b):.3e}")
    for r in range(2):
        v = ROTS[f"r{r}"]
        x = ext["rotations"][f"r{r}"]
        vb = recalcules[r]
        cmp(f"r{r}.reel.maxsep", x["reel"]["maxsep"], reels[r]["maxsep"])
        cmp(f"r{r}.reel.mc", x["reel"]["mc"], reels[r]["mc"])
        for s in range(27001 + 200 * r, 27201 + 200 * r):
            src = gh.get((r, s)) or loc.get((r, s))
            cmp(f"r{r}.s{s}.maxsep", x["nuls_maxsep"][f"s{s}"], src["maxsep"])
            cmp(f"r{r}.s{s}.mc", x["nuls_mc"][f"s{s}"], src["mc"])
        cmp(f"r{r}.mediane", x["mediane_nuls"], vb["mediane"], TOL)
        cmp(f"r{r}.p95", x["p95_nuls"], vb["p95"], TOL)
        cmp(f"r{r}.pct", x["pct_sous_plancher"], vb["pct"], TOL)
        cmp(f"r{r}.min", x["min_nuls"], vb["min"])
        cmp(f"r{r}.max", x["max_nuls"], vb["max"])
        if x["rang"] != vb["rang"]:
            ecarts.append(f"r{r}.rang: extraction={x['rang']} verif={vb['rang']}")
        if x["n_sous_plancher"] != vb["n_sous"]:
            ecarts.append(f"r{r}.n_sous: extraction={x['n_sous_plancher']} verif={vb['n_sous']}")
        if x["verdict"] != vb["verdict"]:
            ecarts.append(f"r{r}.verdict: extraction={x['verdict']} verif={vb['verdict']}")
        if x["n_mc_nuls_ge_reel"] != vb["mc_ge"]:
            ecarts.append(f"r{r}.mc_ge: extraction={x['n_mc_nuls_ge_reel']} verif={vb['mc_ge']}")
        st = STEP_PROTO[v["paire"]]
        if (x["step_reutilise"]["reel_maxsep"], x["step_reutilise"]["rang_sur_201"],
                x["step_reutilise"]["pct_sous_plancher"]) != st:
            ecarts.append(f"r{r}.step: extraction={x['step_reutilise']} protocole={st}")
    # lecture gelée §3 contre verdicts recalculés
    v0, v1 = recalcules[0]["verdict"], recalcules[1]["verdict"]
    if v0 == "SOLIDE":
        att = ("NON→SOLIDE sous CLDN18 : le NON §8.126 était une propriété "
               "de la loupe KRAS (descriptif, registre inchangé)")
    elif v0 == "FRAGILE":
        att = ("NON→FRAGILE sous CLDN18 : la loupe déplace le verdict sans "
               "le renverser franchement (descriptif, registre inchangé)")
    elif v1 == "NON":
        att = ("NON sous CLDN18 et REG4 : NON robuste aux trois loupes, "
               "deuxième paire de ce type après GDC_ORGANOID (§8.125)")
    else:
        att = (f"NON sous CLDN18, {v1} sous REG4 : la loupe REG4 déplace "
               "le verdict, le bras primaire CLDN18 ne le renverse pas "
               "(descriptif, registre inchangé)")
    if ext["lecture_gelee"]["lecture"] != att:
        ecarts.append(f"lecture: extraction={ext['lecture_gelee']['lecture']} verif={att}")

    ok = not problemes and not ecarts
    out = {"protocole_sha256": "763f7a831a9208748a57608b31446fcfb9548ce54ccc870d2e69f9bf05341834",
           "methode": "recomputation indépendante depuis zips GitHub + dossiers locaux ; "
                      "percentile linéaire manuel ; règle §8.93 §4 réimplémentée depuis le texte ; "
                      "step contre transcription indépendante du protocole §1",
           "n_scores_verifies": 402,
           "couverture": {"github": len(gh), "local": len(loc), "reels": len(reels)},
           "problemes": problemes, "ecarts": ecarts,
           "ecart_zero": ok,
           "verdicts_recalcules": {f"r{r}": recalcules[r] for r in range(2)}}
    json.dump(out, open(f"{PDAC}/verification_8127.json", "w"), indent=2, ensure_ascii=False)
    print(f"vérification : {'ÉCART 0' if ok else 'ÉCARTS'} — problèmes={problemes[:5]} écarts={ecarts[:5]}")
    for r in range(2):
        vb = recalcules[r]
        print(f"r{r} {ROTS[f'r{r}']['paire']:12s} {ROTS[f'r{r}']['controle']:6s} "
              f"{vb['verdict']} rang {vb['rang']}/201 MC>= {vb['mc_ge']}")
    return 0 if ok else 2


if __name__ == "__main__":
    sys.exit(main())
