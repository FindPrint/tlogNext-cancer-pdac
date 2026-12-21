#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Extraction §8.125 — rotations CLDN18+REG4 sur les 6 paires NON.

Protocole gelé : PROTOCOL_8125_rotations_non.md
(SHA-256 8bc4816c9d3b0bf356432b71c2a3daaba3ecab821ab5458a14d7a3eb0436acca).

12 rotations : r0–r5 CLDN18, r6–r11 REG4 ; paires (ordre gelé)
GSE71729, GSE62452, GSE21501, GDC_ORGANOID, GSE194249, GSE205154.
Par rotation : 1 réel (local) + 200 nuls (5 ancres locales, graines
23001+r·200 .. 23005+r·200 ; 195 GitHub Actions run 50515535693,
graines 23006+r·200 .. 23200+r·200). Total 2 412 scores.

Incident nommé : le job GitHub « nulls-a (1, 7) » a été annulé par le
timeout-minutes 180 du workflow ; l'artefact nulls-8125-r1-b7
(graines 23311–23325) est ABSENT des 155 artefacts téléchargés.
La phase `github` inventorie et extrait les 2 325 scores présents
(2 340 attendus − 15 manquants nommés) et refuse tout autre écart.
La phase `final` REFUSE tant que les 2 412 scores ne sont pas
complets (r1-b7 inclus) : aucun verdict à 185/200 pour r1 sans
instruction explicite du parent.

Phase `github` : inventaire SHA-256 des 155 zips (deux dossiers de
téléchargement), extraction EN FLUX depuis les zips
(master_results.json.gz lu par zipfile+gzip, jamais décompressé en
bloc sur disque), checkpoint incrémental par zip
(extraction_8125_github_partiel.json), sorties
extraction_8125_github.json + artefacts_8125_sha.json. Identité de
chaque run vérifiée (metadata.control, target_used=PGC, n_samples).

Phase `final` : extraction locale (12 réels batterie complète + 60
ancres), fusion extraction_8125.json (2 412 scores), verdicts règle
§8.93 §4 (plancher 0,07, percentile linéaire numpy, rang /201) :
SOLIDE / FRAGILE / NON ; lecture gelée §4 (NON→SOLIDE sous CLDN18 =
propriété de la loupe KRAS, descriptif, registre inchangé 8/20 ;
REG4 lu en couple) ; compagnons directs (ne décident pas) : Spearman
de chaque flux analysé contre le contrôle, Δρ médian, flux positifs ;
comparaison `step` réutilisée §8.98/§8.117 (aucun re-run KRAS).

Par run : maxsep = run_pipeline.threshold_metadata.
threshold_optimization.best_config.metrics.max_separation ;
MC secondaire = 0,3·s_norm + 0,3·stability + 0,2·robustness +
0,2·sharpness (jamais seul) ; seuil best_config.threshold + unités
du contrôle, cascade F1/F2 (five_threshold_cascade), Delta_tension,
falsification, L7a/L7b ; réels : Q1–Q6, signes des dérivées par
flux (transition_analysis), phases F1/F2 avant/après seuil
(estimator_four_tests), diagnostics par flux
(all_flux_diagnostics) — extraits quand le JSON les porte, sinon
nommés non extractibles.

Usage : python3 extract_8125.py github | final
Sorties finales : extraction_8125.json, table_8125_rotations.csv,
table_8125_2400nuls.csv.
"""
import csv
import gzip
import hashlib
import io
import json
import os
import re
import sys
import zipfile

import numpy as np
import pandas as pd

PDAC = "/home/hatch/workspace/runs/pdac-v6"
DL_DIRS = ["/home/hatch/workspace/browser_downloads/sess-3863105574",
           "/home/hatch/workspace/browser_downloads/sess-1985252736"]
PLANCHER = 0.07
PROTO_SHA = "8bc4816c9d3b0bf356432b71c2a3daaba3ecab821ab5458a14d7a3eb0436acca"
ROTS = json.load(open(f"{PDAC}/rotations_8125_sha.json"))["rotations"]
# Artefact absent nommé : job « nulls-a (1, 7) » annulé (timeout 180 min)
ARTEFACT_MANQUANT = "nulls-8125-r1-b7"
GRAINES_MANQUANTES_ATTENDUES = list(range(23311, 23326))
# Comparaison step réutilisée (protocole §1 ; §8.98, GSE205154 §8.117)
STEP = {
    "gse71729": {"reel": 0.2593, "rang": 183, "pct": 45.5, "source": "§8.98"},
    "gse62452": {"reel": 0.3100, "rang": 176, "pct": 48.5, "source": "§8.98"},
    "gse21501": {"reel": 0.2121, "rang": 124, "pct": 3.0, "source": "§8.98"},
    "gdc_organoid": {"reel": 0.2542, "rang": 171, "pct": 24.0, "source": "§8.98"},
    "gse194249": {"reel": 0.2306, "rang": 111, "pct": 0.5, "source": "§8.98"},
    "gse205154": {"reel": 0.2123, "rang": 189, "pct": 19.5, "source": "§8.117"},
}
NOMS_PAIRES = {"gse71729": "GSE71729", "gse62452": "GSE62452",
               "gse21501": "GSE21501", "gdc_organoid": "GDC_ORGANOID",
               "gse194249": "GSE194249", "gse205154": "GSE205154"}


def graines(r):
    base = 23001 + 200 * r
    locales = list(range(base, base + 5))
    github = list(range(base + 5, base + 200))
    return locales, github


def tag_local(r, v):
    return f"8125_r{r}_{v['paire']}_rot_{v['controle'].lower()}"


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def identite(j, r, v, nom):
    """Vérifie control/target/n_samples ; retourne la liste des problèmes."""
    md = j.get("metadata") or {}
    problemes = []
    if md.get("control") != v["controle"]:
        problemes.append(f"{nom}: control={md.get('control')} != {v['controle']}")
    if md.get("target_used") != "PGC":
        problemes.append(f"{nom}: target={md.get('target_used')} != PGC")
    if md.get("n_samples") != v["n"]:
        problemes.append(f"{nom}: n_samples={md.get('n_samples')} != {v['n']}")
    return problemes


def extrait_depuis_json(j, full=False):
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
    tcu = (j.get("metadata") or {}).get("thresholds_in_control_units") or {}
    out = {"maxsep": float(m["max_separation"]),
           "s_norm": float(m["s_norm"]),
           "stabilite": float(m["stability"]),
           "robustesse": float(m["robustness"]),
           "sharpness": float(m["sharpness"]),
           "mc": mc,
           "seuil": float(bc["threshold"]) if bc["threshold"] is not None else None,
           "seuil_controle_brut": (tcu.get("T_0_Monte_Carlo_Central") or {}).get("control_value_raw"),
           "delta": float(rs["Delta_tension"]) if rs.get("Delta_tension") is not None else None,
           "falsification_delta_vs_null": (float(fals["delta_vs_null"])
                                           if fals.get("delta_vs_null") is not None else None),
           "falsification_significative": (bool(fals.get("is_significant_nonlinearity"))
                                           if fals.get("is_significant_nonlinearity") is not None else None),
           "l7a_direction": l7a.get("consensus_direction"),
           "l7a_confiance": (float(l7a["global_confidence"])
                             if l7a.get("global_confidence") is not None else None),
           "l7b_verdict": l7b.get("verdict"),
           "l7b_mode": l7b.get("mode"),
           "f1_vitesse_max": (float(ftc["max_F1_velocity"])
                              if ftc.get("max_F1_velocity") is not None else None),
           "f2_courbure_max": (float(ftc["max_F2_curvature"])
                               if ftc.get("max_F2_curvature") is not None else None),
           "cascade_T_pct": [ftc.get(k) for k in ("T_-2_F2_pre_onset", "T_-1_F1_pre_inflection",
                                                  "T_0_Monte_Carlo_Central",
                                                  "T_+1_F1_post_deceleration",
                                                  "T_+2_F2_post_attractor")],
           "cascade_T_brut": [(tcu.get(k) or {}).get("control_value_raw")
                              for k in ("T_-2_F2_pre_onset", "T_-1_F1_pre_inflection",
                                        "T_0_Monte_Carlo_Central",
                                        "T_+1_F1_post_deceleration",
                                        "T_+2_F2_post_attractor")]}
    if full:
        rp = j["run_pipeline"]
        out["scores_Q"] = rp.get("scores")
        out["top_signatures"] = rp.get("top_signatures")
        out["per_estimator"] = rs.get("per_estimator")
        out["dominant_regime"] = rs.get("dominant_regime")
        out["spectral_width_delta"] = rs.get("spectral_width_delta")
        out["control_monotonicity"] = (j.get("metadata") or {}).get("control_monotonicity")
        out["cible"] = (j.get("metadata") or {}).get("target_used")
        ta = rp.get("transition_analysis") or {}
        par_flux = {}
        for est, per in ta.items():
            for flux, e in (per or {}).items():
                if flux == "Tous" or not isinstance(e, dict):
                    continue
                pf = par_flux.setdefault(flux, {"n_est": 0, "d1_neg": 0, "d1_pos": 0,
                                                "d2_neg": 0, "d2_pos": 0, "ordres": {}})
                if e.get("status") == "success":
                    pf["n_est"] += 1
                    d1 = e.get("first_derivative"); d2 = e.get("second_derivative")
                    if d1 is not None:
                        pf["d1_neg" if d1 < 0 else "d1_pos"] += 1
                    if d2 is not None:
                        pf["d2_neg" if d2 < 0 else "d2_pos"] += 1
                    o = e.get("order")
                    if o:
                        pf["ordres"][o] = pf["ordres"].get(o, 0) + 1
        nd = rp.get("noise_diagnostic") or {}
        bf = (nd.get("estimator_four_tests") or {}).get("by_flux") or {}
        for flux, ests in bf.items():
            pf = par_flux.setdefault(flux, {"n_est": 0, "d1_neg": 0, "d1_pos": 0,
                                            "d2_neg": 0, "d2_pos": 0, "ordres": {}})
            for der in ("F1", "F2"):
                av = ap = 0
                for est, e in (ests or {}).items():
                    pc = (((e or {}).get("trajectories") or {}).get(der) or {}).get("phase_counts") or {}
                    av += pc.get("before_threshold") or 0
                    ap += pc.get("after_threshold") or 0
                pf[f"{der.lower()}_avant"] = av
                pf[f"{der.lower()}_apres"] = ap
        for e in nd.get("all_flux_diagnostics") or []:
            flux = e.get("flux_name")
            if flux in par_flux:
                par_flux[flux]["variance_proxy_score"] = e.get("variance_proxy_score")
                par_flux[flux]["delta_corr"] = e.get("delta_corr")
                par_flux[flux]["score_coverage"] = e.get("score_coverage")
        out["par_flux"] = par_flux
        out["noise_diagnostic_label"] = nd.get("diagnostic_label")
        out["noise_is_variance_proxy"] = nd.get("is_variance_proxy")
    return out


def phase_github():
    # Localiser les zips dans les deux dossiers de téléchargement
    trouves = {}  # nom artefact -> chemin
    doublons_fichiers = []
    for dl in DL_DIRS:
        for f in sorted(os.listdir(dl)):
            m = re.search(r"(nulls-8125-r\d+-b\d+)\.zip$", f)
            if not m:
                continue
            art = m.group(1)
            if art in trouves:
                doublons_fichiers.append((art, trouves[art], f"{dl}/{f}"))
            trouves[art] = f"{dl}/{f}"
    attendus = {f"nulls-8125-r{r}-b{b}" for r in range(12) for b in range(13)}
    absents = sorted(attendus - set(trouves))
    if absents not in ([], [ARTEFACT_MANQUANT]):
        print(f"REFUS : artefacts absents {absents} (attendu [] ou [{ARTEFACT_MANQUANT}])")
        return 2
    if doublons_fichiers:
        print(f"REFUS : artefacts en double {doublons_fichiers}")
        return 2
    r1b7_present = ARTEFACT_MANQUANT not in absents
    n_scores_attendu = 2340 if r1b7_present else 2325
    print(f"{len(trouves)} artefacts localisés, "
          f"{'r1-b7 présent (lot complet)' if r1b7_present else 'absent nommé : ' + ARTEFACT_MANQUANT}")

    partiel_path = f"{PDAC}/extraction_8125_github_partiel.json"
    partiel = {"zips_faits": {}, "scores": {}}
    if os.path.isfile(partiel_path):
        partiel = json.load(open(partiel_path))
    inventaire, problemes = {}, []
    for art in sorted(trouves):
        path = trouves[art]
        sha = sha256_file(path)
        with zipfile.ZipFile(path) as z:
            membres = [n for n in z.namelist() if n.endswith("master_results.json.gz")]
            graines_zip = sorted(int(n.split("_nul_s")[1].split("/")[0]) for n in membres)
            inventaire[art] = {"fichier_telecharge": os.path.basename(path),
                               "dossier": os.path.basename(os.path.dirname(path)),
                               "sha256": sha,
                               "octets": os.path.getsize(path),
                               "n_runs": len(membres),
                               "graines": graines_zip}
            if art in partiel["zips_faits"] and partiel["zips_faits"][art] == sha:
                print(f"SKIP {art} (déjà extrait, SHA identique)")
                continue
            for n in membres:
                s = int(n.split("_nul_s")[1].split("/")[0])
                r = int(n.split("_r")[1].split("_")[0])
                raw = z.read(n)
                j = json.load(gzip.GzipFile(fileobj=io.BytesIO(raw)))
                problemes += identite(j, r, ROTS[f"r{r}"], f"{art} s{s}")
                det = extrait_depuis_json(j, full=False)
                det["venue"] = "github"
                det["artefact"] = art
                partiel["scores"][f"r{r}_s{s}"] = det
            partiel["zips_faits"][art] = sha
            json.dump(partiel, open(partiel_path, "w"), ensure_ascii=False)
            print(f"OK {art} : {len(membres)} runs (total {len(partiel['scores'])}/{n_scores_attendu})")
    # couverture
    manquants, doublons, vus = [], [], {}
    for art, inv in inventaire.items():
        for s in inv["graines"]:
            if s in vus:
                doublons.append((s, vus[s], art))
            vus[s] = art
    for r in range(12):
        _, gh = graines(r)
        for s in gh:
            if s not in vus:
                manquants.append(s)
    json.dump({"run_github": "50515535693",
               "n_artefacts": len(inventaire),
               "n_runs_total": sum(i["n_runs"] for i in inventaire.values()),
               "artefact_manquant": None if r1b7_present else ARTEFACT_MANQUANT,
               "cause_artefact_manquant": ("job « nulls-a (1, 7) » annulé par timeout-minutes 180 du workflow ; "
                                           "artefact récupéré après relance du job annulé"
                                           if r1b7_present else
                                           "job « nulls-a (1, 7) » annulé par timeout-minutes 180 du workflow"),
               "graines_manquantes": manquants, "graines_en_doublon": doublons,
               "artefacts": inventaire},
              open(f"{PDAC}/artefacts_8125_sha.json", "w"), indent=2, ensure_ascii=False)
    print(f"couverture GitHub : {len(vus)} graines uniques, manquants {manquants}, doublons {doublons}")
    if problemes:
        print(f"REFUS identité : {problemes[:10]}")
        return 2
    manquants_attendus = [] if r1b7_present else GRAINES_MANQUANTES_ATTENDUES
    if manquants != manquants_attendus or doublons or len(partiel["scores"]) != n_scores_attendu:
        print("REFUS couverture inattendue (seul l'écart nommé r1-b7 est accepté)")
        return 2
    out = {"protocole_sha256": PROTO_SHA, "run_github": "50515535693",
           "n_scores_github": len(partiel["scores"]),
           "artefact_manquant": None if r1b7_present else ARTEFACT_MANQUANT,
           "graines_manquantes": manquants,
           "scores": partiel["scores"]}
    json.dump(out, open(f"{PDAC}/extraction_8125_github.json", "w"), indent=2, ensure_ascii=False)
    print(f"extraction_8125_github.json ({n_scores_attendu} scores) + artefacts_8125_sha.json écrits")
    return 0


def verdict_rotation(reel_maxsep, nuls):
    p95 = float(np.percentile(nuls, 95))
    med = float(np.median(nuls))
    pct = float(100.0 * np.mean((reel_maxsep - nuls) > PLANCHER))
    if reel_maxsep > p95 and pct >= 95.0:
        v = "SOLIDE"
    elif reel_maxsep > med and pct >= 50.0:
        v = "FRAGILE"
    else:
        v = "NON"
    return v, p95, med, pct


def compagnons(v):
    df = pd.read_csv(f"{PDAC}/{v['csv']}")
    assert len(df) == v["n"]
    ctrl = df[v["controle"]].values
    rhos = {}
    for f in v["flux_analyses"]:
        rhos[f] = float(pd.Series(df[f].values).corr(pd.Series(ctrl), method="spearman"))
    return {"spearman_vs_controle": rhos,
            "delta_rho_median": float(np.median(list(rhos.values()))),
            "n_flux_positifs": int(sum(1 for x in rhos.values() if x > 0))}


def phase_final():
    gh = json.load(open(f"{PDAC}/extraction_8125_github.json"))["scores"]
    manquants, plan = [], {}
    for r in range(12):
        v = ROTS[f"r{r}"]
        loc, ghg = graines(r)
        tag = tag_local(r, v)
        reel_dir = f"results_fast_v62_{tag}"
        if not os.path.isfile(f"{PDAC}/{reel_dir}/master_results.json"):
            manquants.append(reel_dir)
        for s in loc:
            d = f"results_fast_v62_{tag}_nul_s{s}"
            if not os.path.isfile(f"{PDAC}/{d}/master_results.json"):
                manquants.append(d)
        for s in ghg:
            if f"r{r}_s{s}" not in gh:
                manquants.append(f"github r{r}_s{s} (artefact {ARTEFACT_MANQUANT})")
        # SHA du CSV de rotation contre le manifeste gelé
        if sha256_file(f"{PDAC}/{v['csv']}") != v["sha_csv"]:
            manquants.append(f"SHA CSV r{r} != manifeste gelé")
        plan[r] = (v, reel_dir, loc, ghg)
    if manquants:
        print(f"REFUS lot incomplet : {len(manquants)} manquants / 2412")
        for m in manquants[:30]:
            print("  ", m)
        return 2

    rotations, nul_rows, problemes = {}, [], []
    for r in sorted(plan):
        v, reel_dir, loc, ghg = plan[r]
        tag = tag_local(r, v)
        j_reel = json.load(open(f"{PDAC}/{reel_dir}/master_results.json"))
        problemes += identite(j_reel, r, v, f"r{r} réel")
        reel = extrait_depuis_json(j_reel, full=True)
        reel.update(compagnons(v))
        nuls_detail = {}
        for s in loc:
            j = json.load(open(f"{PDAC}/results_fast_v62_{tag}_nul_s{s}/master_results.json"))
            problemes += identite(j, r, v, f"r{r} s{s} local")
            d = extrait_depuis_json(j)
            d["venue"] = "local"
            nuls_detail[s] = d
        for s in ghg:
            nuls_detail[s] = gh[f"r{r}_s{s}"]
        seeds = sorted(nuls_detail)
        nuls = np.array([nuls_detail[s]["maxsep"] for s in seeds])
        nuls_mc = np.array([nuls_detail[s]["mc"] for s in seeds])
        verdict, p95, med, pct = verdict_rotation(reel["maxsep"], nuls)
        rang = int(1 + np.sum(nuls < reel["maxsep"]))
        step = STEP[v["paire"]]
        rotations[f"r{r}"] = {
            "rotation": r, "paire": NOMS_PAIRES[v["paire"]], "controle": v["controle"],
            "cible": "PGC", "n": v["n"], "csv": v["csv"], "csv_sha256": v["sha_csv"],
            "source": v["source"], "source_sha256": v["sha_source"],
            "valeurs_egales_controle": v["valeurs_egales"],
            "lignes_en_egalite": v["lignes_en_egalite"],
            "flux_analyses": v["flux_analyses"],
            "reel": reel,
            "step_reutilise": {"reel_maxsep": step["reel"], "rang_sur_201": step["rang"],
                               "pct_sous_plancher": step["pct"], "verdict": "NON",
                               "source": step["source"] + " (réutilisé, aucun re-run KRAS)"},
            "nuls_maxsep": {f"s{s}": nuls_detail[s]["maxsep"] for s in seeds},
            "nuls_mc": {f"s{s}": nuls_detail[s]["mc"] for s in seeds},
            "nuls_detail": {f"s{s}": nuls_detail[s] for s in seeds},
            "venues": {"reel": "local", "local": loc, "github": ghg},
            "mediane_nuls": med, "p95_nuls": p95,
            "min_nuls": float(nuls.min()), "max_nuls": float(nuls.max()),
            "n_sous_plancher": int(np.sum((reel["maxsep"] - nuls) > PLANCHER)),
            "pct_sous_plancher": pct, "rang": rang, "rang_sur": 201,
            "verdict": verdict,
            "mc_reel": reel["mc"], "mediane_mc_nuls": float(np.median(nuls_mc)),
            "p95_mc_nuls": float(np.percentile(nuls_mc, 95)),
            "n_mc_nuls_ge_reel": int(np.sum(nuls_mc >= reel["mc"])),
            "nuls_au_dessus_plancher": [
                {"graine": int(s), "maxsep": nuls_detail[s]["maxsep"],
                 "ecart": reel["maxsep"] - nuls_detail[s]["maxsep"]}
                for s in seeds if reel["maxsep"] - nuls_detail[s]["maxsep"] <= PLANCHER]}
        for s in seeds:
            nul_rows.append([r, NOMS_PAIRES[v["paire"]], v["controle"], s, nuls_detail[s]["venue"],
                             nuls_detail[s]["maxsep"], nuls_detail[s]["mc"],
                             reel["maxsep"] - nuls_detail[s]["maxsep"],
                             int(reel["maxsep"] - nuls_detail[s]["maxsep"] > PLANCHER)])
        print(f"r{r} {NOMS_PAIRES[v['paire']]:12s} {v['controle']:6s} reel {reel['maxsep']:.4f} "
              f"med {med:.4f} p95 {p95:.4f} sous {rotations[f'r{r}']['n_sous_plancher']}/200 "
              f"rang {rang}/201 MC>= {rotations[f'r{r}']['n_mc_nuls_ge_reel']} -> {verdict} "
              f"(step {step['reel']:.4f} rang {step['rang']}/201 NON)")
    if problemes:
        print(f"ARRET identité : {problemes[:10]}")
        return 3

    # Lecture gelée §4 (descriptive, registre inchangé)
    lecture = {}
    for r in range(6):
        x = rotations[f"r{r}"]
        lecture[f"r{r}"] = {
            "paire": x["paire"], "verdict_cldn18": x["verdict"],
            "verdict_reg4": rotations[f"r{r+6}"]["verdict"],
            "lecture": ("NON→SOLIDE sous CLDN18 : le NON était une propriété de la loupe KRAS"
                        if x["verdict"] == "SOLIDE" else
                        "NON→FRAGILE sous CLDN18 : la loupe déplace le verdict sans le renverser franchement"
                        if x["verdict"] == "FRAGILE" else
                        "NON robuste aux loupes CLDN18/REG4 testées")}
    out = {"protocole_sha256": PROTO_SHA,
           "run_github": "50515535693 (pipeline-nulls-lot-8125-rotations-non, 156/157 jobs succès, "
                         "1 job annulé « nulls-a (1, 7) » timeout 180 min, relancé et complété)",
           "venues": "72 locaux (12 réels + 60 ancres) + 2340 GitHub Actions",
           "rotations": rotations,
           "lecture_gelee": lecture,
           "registre_ordinaire": "inchangé 8/20 (gel §4 : rotations sur paires existantes)",
           "n_scores": 2412}
    json.dump(out, open(f"{PDAC}/extraction_8125.json", "w"), indent=2, ensure_ascii=False)

    with open(f"{PDAC}/table_8125_rotations.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["rotation", "paire", "controle", "n", "reel_maxsep",
                    "seuil_pct", "seuil_controle_brut",
                    "mediane_nuls", "p95_nuls", "min_nuls", "max_nuls",
                    "n_sous_plancher", "pct_sous_plancher", "rang_sur_201", "verdict",
                    "mc_reel", "mediane_mc_nuls", "n_mc_nuls_ge_reel", "delta_rho_median",
                    "n_flux_positifs", "f1_vitesse_max", "f2_courbure_max", "delta_tension",
                    "l7a_direction", "l7b_verdict",
                    "step_reel_reutilise", "step_rang_reutilise", "step_pct_reutilise",
                    "step_source"])
        for r in sorted(plan):
            x = rotations[f"r{r}"]
            w.writerow([r, x["paire"], x["controle"], x["n"], x["reel"]["maxsep"],
                        x["reel"]["seuil"], x["reel"]["seuil_controle_brut"],
                        x["mediane_nuls"], x["p95_nuls"], x["min_nuls"], x["max_nuls"],
                        x["n_sous_plancher"], x["pct_sous_plancher"], x["rang"],
                        x["verdict"], x["mc_reel"], x["mediane_mc_nuls"],
                        x["n_mc_nuls_ge_reel"], x["reel"]["delta_rho_median"],
                        x["reel"]["n_flux_positifs"], x["reel"]["f1_vitesse_max"],
                        x["reel"]["f2_courbure_max"], x["reel"]["delta"],
                        x["reel"]["l7a_direction"], x["reel"]["l7b_verdict"],
                        x["step_reutilise"]["reel_maxsep"], x["step_reutilise"]["rang_sur_201"],
                        x["step_reutilise"]["pct_sous_plancher"], x["step_reutilise"]["source"]])
    with open(f"{PDAC}/table_8125_2400nuls.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["rotation", "paire", "controle", "graine", "venue", "maxsep",
                    "mc", "ecart_reel_moins_nul", "sous_plancher_0_07"])
        w.writerows(nul_rows)
    print("extraction_8125.json + tables écrites")
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in ("github", "final"):
        print("usage: extract_8125.py github|final")
        sys.exit(1)
    sys.exit(phase_github() if sys.argv[1] == "github" else phase_final())
