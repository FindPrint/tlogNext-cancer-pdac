#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Vérification indépendante §8.124 — chemin séparé de extract_8124.py.

Protocole gelé : PROTOCOL_8124_cldn18_stratifie.md
(SHA-256 742432b03da74cd5803a0198bfbec893cd6d887c9cada3e1e5c93a01ce2fcdfd) §5 :
ré-extraction indépendante des 603 scores, écart 0 exigé avant verdict
(écarts flottants ≤ 1e-15 sur les percentiles nommés).

Indépendances par rapport à l'extraction :
- SHA-256 des 39 zips recalculés et comparés à artefacts_8124_sha.json.
- Scores GitHub ré-extraits directement des zips (lecture gzip en flux,
  localisation de best_config par chemin explicite avec repli récursif,
  code écrit séparément de l'extraction).
Note d'exécution (19 déc. 20h38 EST) : première version à recherche
récursive seule tuée après 18 min sans finir (49 s CPU sous contention,
recherche trop lente sur 564 JSON de 8–15 Mo) ; chemin explicite
ajouté, logique de comparaison inchangée.
- Scores locaux ré-extraits des dossiers results_fast_v62_8124_*.
- Percentiles recalculés par interpolation linéaire manuelle
  (pas np.percentile), rangs et % sous plancher recomptés.
- Spearman compagnons recomputés par corrélation de Pearson sur les
  rangs moyens (implémentation manuelle, pas pandas).
- Couverture des graines revérifiée (200/rotation = 12 locales +
  188 GitHub, 0 recouvrement), conformité des 3 réels aux scores
  §8.123 (0,8709 / 0,6334 / 0,4957 à 5e-5 près).

Sortie : verification_8124.json ; exit 0 si écart 0 partout (tolérance
percentiles 1e-15), exit 2 sinon avec écarts nommés. Aucun verdict
n'est émis ici : ce script compare, extract_8124.py final juge.
"""
import gzip
import hashlib
import io
import json
import math
import os
import sys
import zipfile

PDAC = "/home/hatch/workspace/runs/pdac-v6"
DL = "/home/hatch/workspace/browser_downloads/sess-2015556366"
PLANCHER = 0.07
REELS_ATTENDUS = {0: 0.8709, 1: 0.6334, 2: 0.4957}
PAIRES = {0: "tcga_v4", 1: "icgc", 2: "gse313117"}
ecarts = []


def note_ecart(quoi, attendu, obtenu):
    ecarts.append({"quoi": quoi, "attendu": attendu, "obtenu": obtenu})
    print(f"ECART {quoi} : attendu {attendu} obtenu {obtenu}")


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def trouve_best_config(obj):
    """Localise threshold_optimization.best_config : chemin explicite
    d'abord (rapide), recherche récursive en repli seulement."""
    try:
        bc = obj["run_pipeline"]["threshold_metadata"]["threshold_optimization"]["best_config"]
        if isinstance(bc, dict) and "metrics" in bc:
            return bc
    except (KeyError, TypeError):
        pass
    if isinstance(obj, dict):
        if "threshold_optimization" in obj:
            bc = obj["threshold_optimization"].get("best_config")
            if isinstance(bc, dict) and "metrics" in bc:
                return bc
        for v in obj.values():
            r = trouve_best_config(v)
            if r is not None:
                return r
    elif isinstance(obj, list):
        for v in obj:
            r = trouve_best_config(v)
            if r is not None:
                return r
    return None


def scores_depuis_json(j):
    bc = trouve_best_config(j)
    m = bc["metrics"]
    mc = (0.3 * float(m["s_norm"]) + 0.3 * float(m["stability"])
          + 0.2 * float(m["robustness"]) + 0.2 * float(m["sharpness"]))
    return float(m["max_separation"]), mc


def percentile_lineaire(valeurs, q):
    """Interpolation linéaire manuelle (méthode numpy 'linear')."""
    xs = sorted(valeurs)
    n = len(xs)
    if n == 1:
        return xs[0]
    rang = (q / 100.0) * (n - 1)
    lo = math.floor(rang)
    hi = math.ceil(rang)
    if lo == hi:
        return xs[int(rang)]
    return xs[lo] + (xs[hi] - xs[lo]) * (rang - lo)


def rangs_moyens(xs):
    ordre = sorted(range(len(xs)), key=lambda i: xs[i])
    rangs = [0.0] * len(xs)
    i = 0
    while i < len(ordre):
        j = i
        while j + 1 < len(ordre) and xs[ordre[j + 1]] == xs[ordre[i]]:
            j += 1
        moy = (i + j) / 2.0 + 1.0
        for k in range(i, j + 1):
            rangs[ordre[k]] = moy
        i = j + 1
    return rangs


def pearson(a, b):
    n = len(a)
    ma = sum(a) / n
    mb = sum(b) / n
    num = sum((a[i] - ma) * (b[i] - mb) for i in range(n))
    den = math.sqrt(sum((x - ma) ** 2 for x in a) * sum((x - mb) ** 2 for x in b))
    return num / den


def spearman(x, y):
    return pearson(rangs_moyens(x), rangs_moyens(y))


def reextrait_zip(item):
    """Ré-extraction d'un zip d'artefacts (fonction de module, Pool)."""
    nom, inv = item
    out = {}
    with zipfile.ZipFile(f"{DL}/{inv['fichier_telecharge']}") as z:
        for n in z.namelist():
            if not n.endswith("master_results.json.gz"):
                continue
            s = int(n.split("_nul_s")[1].split("/")[0])
            r = int(n.split("_r")[1].split("_")[0])
            j = json.load(gzip.GzipFile(fileobj=io.BytesIO(z.read(n))))
            out[(r, s)] = scores_depuis_json(j)
    return out


def verdict(reel, nuls):
    p95 = percentile_lineaire(nuls, 95)
    med = percentile_lineaire(nuls, 50)
    pct = 100.0 * sum(1 for x in nuls if reel - x > PLANCHER) / len(nuls)
    if reel > p95 and pct >= 95.0:
        v = "SOLIDE-stratifié"
    elif reel > med and pct >= 50.0:
        v = "FRAGILE-stratifié"
    else:
        v = "NON-stratifié"
    return v, p95, med, pct


def main():
    ext = json.load(open(f"{PDAC}/extraction_8124.json"))
    art = json.load(open(f"{PDAC}/artefacts_8124_sha.json"))
    rots = json.load(open(f"{PDAC}/rotations_8124_sha.json"))["rotations"]

    # 1. SHA des zips
    for nom, inv in art["artefacts"].items():
        sha = sha256_file(f"{DL}/{inv['fichier_telecharge']}")
        if sha != inv["sha256"]:
            note_ecart(f"sha zip {nom}", inv["sha256"], sha)
    print(f"SHA zips : {len(art['artefacts'])} vérifiés")

    # 2. Ré-extraction indépendante GitHub (parallèle sur les zips :
    # ordonnancement seulement, comparaisons inchangées ; ajouté le
    # 19 déc. 20h58 EST après deux arrêts pour lenteur sous contention)
    from multiprocessing import Pool

    gh = {}
    with Pool(3) as pool:
        for part in pool.imap_unordered(reextrait_zip, list(art["artefacts"].items())):
            gh.update(part)
            print(f"ré-extraction GitHub : {len(gh)}/564", flush=True)
    print(f"ré-extraction GitHub : {len(gh)} runs")

    # 3. Ré-extraction indépendante locale + comparaison complète
    resume = {}
    for paire, v in rots.items():
        r = v["r"]
        base = 22001 + 200 * r
        tag = f"8124_r{r}_{paire}_rot_cldn18"
        reel_ms, reel_mc = scores_depuis_json(json.load(open(
            f"{PDAC}/results_fast_v62_{tag}/master_results.json")))
        loc = {}
        for s in range(base, base + 12):
            loc[s] = scores_depuis_json(json.load(open(
                f"{PDAC}/results_fast_v62_{tag}_nul_s{s}/master_results.json")))
        # couverture
        graines_gh = sorted(s for (rr, s) in gh if rr == r)
        if graines_gh != list(range(base + 12, base + 200)):
            note_ecart(f"couverture graines github r{r}", f"{base+12}..{base+199}",
                       f"{len(graines_gh)} graines")
        if set(loc) & set(graines_gh):
            note_ecart(f"recouvrement graines r{r}", "∅", sorted(set(loc) & set(graines_gh)))
        # comparaison à l'extraction
        x = ext["rotations"][f"r{r}"]
        if reel_ms != x["reel"]["maxsep"]:
            note_ecart(f"réel maxsep r{r}", x["reel"]["maxsep"], reel_ms)
        if reel_mc != x["reel"]["mc"]:
            note_ecart(f"réel mc r{r}", x["reel"]["mc"], reel_mc)
        if abs(reel_ms - REELS_ATTENDUS[r]) > 5e-5:
            note_ecart(f"réel vs §8.123 r{r}", REELS_ATTENDUS[r], reel_ms)
        nuls_ms, nuls_mc = [], []
        for s in range(base, base + 200):
            ms, mc = loc[s] if s in loc else gh[(r, s)]
            nuls_ms.append(ms)
            nuls_mc.append(mc)
            if ms != x["nuls_maxsep"][f"s{s}"]:
                note_ecart(f"maxsep r{r} s{s}", x["nuls_maxsep"][f"s{s}"], ms)
            if mc != x["nuls_mc"][f"s{s}"]:
                note_ecart(f"mc r{r} s{s}", x["nuls_mc"][f"s{s}"], mc)
        # verdict recomputé indépendamment
        v_, p95, med, pct = verdict(reel_ms, nuls_ms)
        rang = 1 + sum(1 for t in nuls_ms if t < reel_ms)
        n_sous = sum(1 for t in nuls_ms if reel_ms - t > PLANCHER)
        n_mc_ge = sum(1 for t in nuls_mc if t >= reel_mc)
        for quoi, attendu, obtenu, tol in (
                ("verdict", x["verdict"], v_, None),
                ("mediane", x["mediane_nuls"], med, 1e-15),
                ("p95", x["p95_nuls"], p95, 1e-15),
                ("pct_sous_plancher", x["pct_sous_plancher"], pct, 1e-15),
                ("rang", x["rang"], rang, None),
                ("n_sous_plancher", x["n_sous_plancher"], n_sous, None),
                ("n_mc_ge", x["n_mc_nuls_ge_reel"], n_mc_ge, None)):
            if tol is None:
                if attendu != obtenu:
                    note_ecart(f"{quoi} r{r}", attendu, obtenu)
            elif abs(attendu - obtenu) > tol:
                note_ecart(f"{quoi} r{r}", attendu, obtenu)
        # compagnons Spearman indépendants
        import csv as csvmod
        with open(f"{PDAC}/{v['csv']}") as f:
            lignes = list(csvmod.DictReader(f))
        with open(f"{PDAC}/{v['strates']}") as f:
            strates = [row["strate"] for row in csvmod.DictReader(f)]
        ctrl = [float(row["CLDN18"]) for row in lignes]
        rhos = {}
        intra_med = []
        for flux in v["flux_analyses"]:
            xs = [float(row[flux]) for row in lignes]
            rhos[flux] = spearman(xs, ctrl)
            par = {}
            for strate in sorted(set(strates)):
                idx = [i for i, s_ in enumerate(strates) if s_ == strate]
                par[strate] = spearman([xs[i] for i in idx], [ctrl[i] for i in idx])
            intra_med.append(percentile_lineaire(list(par.values()), 50))
            if abs(rhos[flux] - x["reel"]["spearman_vs_cldn18"][flux]) > 1e-12:
                note_ecart(f"spearman {flux} r{r}",
                           x["reel"]["spearman_vs_cldn18"][flux], rhos[flux])
        drho = percentile_lineaire(list(rhos.values()), 50)
        intra = percentile_lineaire(intra_med, 50)
        if abs(drho - x["reel"]["delta_rho_median"]) > 1e-12:
            note_ecart(f"delta_rho_median r{r}", x["reel"]["delta_rho_median"], drho)
        if abs(intra - x["reel"]["spearman_intra_strate_median"]) > 1e-12:
            note_ecart(f"spearman_intra_strate_median r{r}",
                       x["reel"]["spearman_intra_strate_median"], intra)
        resume[f"r{r}"] = {"verdict": v_, "reel_maxsep": reel_ms, "mediane": med,
                           "p95": p95, "pct_sous_plancher": pct, "rang": rang,
                           "n_sous_plancher": n_sous, "n_mc_ge": n_mc_ge,
                           "delta_rho_median": drho, "spearman_intra_strate_median": intra}
        print(f"r{r} {paire} : vérifié (verdict {v_}, rang {rang}/201)")

    out = {"protocole_sha256": "742432b03da74cd5803a0198bfbec893cd6d887c9cada3e1e5c93a01ce2fcdfd",
           "n_scores_verifies": 603,
           "n_ecarts": len(ecarts),
           "ecarts": ecarts,
           "resume_par_rotation": resume,
           "resultat": "PASS écart 0" if not ecarts else "ECHEC écarts nommés"}
    json.dump(out, open(f"{PDAC}/verification_8124.json", "w"), indent=2, ensure_ascii=False)
    print(f"verification_8124.json : {out['resultat']} ({len(ecarts)} écarts)")
    return 0 if not ecarts else 2


if __name__ == "__main__":
    sys.exit(main())
