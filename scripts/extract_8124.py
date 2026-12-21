#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Extraction §8.124 — CLDN18 sous nul stratifié par sous-type.

Protocole gelé : PROTOCOL_8124_cldn18_stratifie.md
(SHA-256 742432b03da74cd5803a0198bfbec893cd6d887c9cada3e1e5c93a01ce2fcdfd).

3 rotations CLDN18 (r0 TCGA_v4 Moffitt, r1 ICGC Bailey, r2 GSE313117
PurIST tempus). Par rotation : 1 réel (ancre locale) + 200 nuls
stratifiés (12 ancres locales, graines 22001+r·200 .. 22012+r·200 ;
188 GitHub Actions run 50515477752, graines 22013+r·200 .. 22200+r·200).
Total 603 scores.

Phase `github` : inventaire SHA-256 des 39 zips d'artefacts
(browser_downloads/sess-2015556366/*-nulls-8124-r<R>-b<B>.zip),
couverture des graines, extraction EN FLUX depuis les zips
(master_results.json.gz lu par zipfile+gzip, jamais décompressé en
bloc sur disque), checkpoint incrémental par zip
(extraction_8124_github_partiel.json), sortie
extraction_8124_github.json + artefacts_8124_sha.json.

Phase `final` : REFUSE un lot incomplet (exit 2 + compte des
manquants) ; extraction locale (3 réels batterie complète + 36 nuls),
fusion extraction_8124.json (603 scores), verdicts par rotation
règle §8.93 §4 sur le pool stratifié (plancher 0,07, percentile
linéaire numpy, rang /201) : SOLIDE-stratifié / FRAGILE-stratifié /
NON-stratifié ; conformité des 3 réels aux scores §8.123
(0,8709 / 0,6334 / 0,4957 à 5e-5 près, sinon arrêt nommé) ;
compagnons directs (ne décident pas) : Spearman de chaque flux
contre CLDN18, Δρ médian (médiane des ρ par flux, convention
§8.123), Spearman intra-strate médian (par flux : médiane sur les
strates du ρ intra-strate ; puis médiane sur les flux).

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

Usage : python3 extract_8124.py github | final
Sorties finales : extraction_8124.json, table_8124_rotations.csv,
table_8124_600nuls.csv.
"""
import csv
import gzip
import hashlib
import io
import json
import os
import sys
import zipfile

import numpy as np
import pandas as pd

PDAC = "/home/hatch/workspace/runs/pdac-v6"
DL = "/home/hatch/workspace/browser_downloads/sess-2015556366"
PLANCHER = 0.07
PROTO_SHA = "742432b03da74cd5803a0198bfbec893cd6d887c9cada3e1e5c93a01ce2fcdfd"
ROTS = json.load(open(f"{PDAC}/rotations_8124_sha.json"))["rotations"]
REELS_ATTENDUS = {0: 0.8709, 1: 0.6334, 2: 0.4957}  # §8.123 r0/r1/r3


def graines(r):
    base = 22001 + 200 * r
    locales = list(range(base, base + 12))
    github = list(range(base + 12, base + 200))
    return locales, github


def tag_local(r, paire):
    return f"8124_r{r}_{paire}_rot_cldn18"


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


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
    zips = sorted(f for f in os.listdir(DL) if f.endswith(".zip") and "nulls-8124-" in f)
    if len(zips) != 39:
        print(f"REFUS : {len(zips)} zips nulls-8124 trouvés, 39 attendus")
        return 2
    partiel_path = f"{PDAC}/extraction_8124_github_partiel.json"
    partiel = {"zips_faits": {}, "scores": {}}
    if os.path.isfile(partiel_path):
        partiel = json.load(open(partiel_path))
    inventaire = {}
    for zf in zips:
        # nom artefact : ...-nulls-8124-r<R>-b<B>.zip
        art = "nulls-8124-" + zf.split("-nulls-8124-")[1][:-4]
        path = f"{DL}/{zf}"
        sha = sha256_file(path)
        with zipfile.ZipFile(path) as z:
            membres = [n for n in z.namelist() if n.endswith("master_results.json.gz")]
            graines_zip = sorted(int(n.split("_nul_s")[1].split("/")[0]) for n in membres)
            inventaire[art] = {"fichier_telecharge": zf, "sha256": sha,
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
                det = extrait_depuis_json(j, full=False)
                det["venue"] = "github"
                det["artefact"] = art
                partiel["scores"][f"r{r}_s{s}"] = det
            partiel["zips_faits"][art] = sha
            json.dump(partiel, open(partiel_path, "w"), ensure_ascii=False)
            print(f"OK {art} : {len(membres)} runs (total {len(partiel['scores'])}/564)")
    # couverture
    manquants, doublons = [], []
    vus = {}
    for art, inv in inventaire.items():
        for s in inv["graines"]:
            if s in vus:
                doublons.append((s, vus[s], art))
            vus[s] = art
    for paire, v in ROTS.items():
        _, gh = graines(v["r"])
        for s in gh:
            if s not in vus:
                manquants.append(s)
    json.dump({"run_github": "50515477752", "n_artefacts": len(inventaire),
               "n_runs_total": sum(i["n_runs"] for i in inventaire.values()),
               "graines_manquantes": manquants, "graines_en_doublon": doublons,
               "artefacts": inventaire},
              open(f"{PDAC}/artefacts_8124_sha.json", "w"), indent=2, ensure_ascii=False)
    print(f"couverture GitHub : {len(vus)} graines uniques, manquants {manquants}, doublons {doublons}")
    if manquants or doublons or len(partiel["scores"]) != 564:
        print("REFUS couverture incomplète")
        return 2
    out = {"protocole_sha256": PROTO_SHA, "run_github": "50515477752",
           "n_scores_github": len(partiel["scores"]), "scores": partiel["scores"]}
    json.dump(out, open(f"{PDAC}/extraction_8124_github.json", "w"), indent=2, ensure_ascii=False)
    print("extraction_8124_github.json + artefacts_8124_sha.json écrits")
    return 0


def verdict_rotation(reel_maxsep, nuls):
    p95 = float(np.percentile(nuls, 95))
    med = float(np.median(nuls))
    pct = float(100.0 * np.mean((reel_maxsep - nuls) > PLANCHER))
    if reel_maxsep > p95 and pct >= 95.0:
        v = "SOLIDE-stratifié"
    elif reel_maxsep > med and pct >= 50.0:
        v = "FRAGILE-stratifié"
    else:
        v = "NON-stratifié"
    return v, p95, med, pct


def compagnons(v):
    df = pd.read_csv(f"{PDAC}/{v['csv']}")
    st = pd.read_csv(f"{PDAC}/{v['strates']}")
    assert len(df) == len(st) == v["n"]
    ctrl = df["CLDN18"].values
    flux_analyses = v["flux_analyses"]
    rhos, rho_intra = {}, {}
    for f in flux_analyses:
        x = df[f].values
        rhos[f] = float(pd.Series(x).corr(pd.Series(ctrl), method="spearman"))
        par_strate = {}
        for strate, idx in st.groupby("strate").groups.items():
            idx = np.array(sorted(idx))
            par_strate[strate] = float(pd.Series(x[idx]).corr(
                pd.Series(ctrl[idx]), method="spearman"))
        rho_intra[f] = {"par_strate": par_strate,
                        "median_strates": float(np.median(list(par_strate.values())))}
    return {"spearman_vs_cldn18": rhos,
            "delta_rho_median": float(np.median(list(rhos.values()))),
            "n_flux_positifs": int(sum(1 for x in rhos.values() if x > 0)),
            "spearman_intra_strate": rho_intra,
            "spearman_intra_strate_median": float(np.median(
                [rho_intra[f]["median_strates"] for f in flux_analyses]))}


def phase_final():
    gh = json.load(open(f"{PDAC}/extraction_8124_github.json"))["scores"]
    manquants = []
    plan = {}
    for paire, v in ROTS.items():
        r = v["r"]
        loc, ghg = graines(r)
        tag = tag_local(r, paire)
        reel_dir = f"results_fast_v62_{tag}"
        if not os.path.isfile(f"{PDAC}/{reel_dir}/master_results.json"):
            manquants.append(reel_dir)
        for s in loc:
            d = f"results_fast_v62_{tag}_nul_s{s}"
            if not os.path.isfile(f"{PDAC}/{d}/master_results.json"):
                manquants.append(d)
        for s in ghg:
            if f"r{r}_s{s}" not in gh:
                manquants.append(f"github r{r}_s{s}")
        plan[r] = (paire, v, reel_dir, loc, ghg)
    if manquants:
        print(f"REFUS lot incomplet : {len(manquants)} manquants / 603")
        for m in manquants[:30]:
            print("  ", m)
        return 2

    rotations, nul_rows = {}, []
    for r in sorted(plan):
        paire, v, reel_dir, loc, ghg = plan[r]
        reel = extrait_depuis_json(json.load(open(f"{PDAC}/{reel_dir}/master_results.json")), full=True)
        attendu = REELS_ATTENDUS[r]
        ecart_reel = abs(reel["maxsep"] - attendu)
        if ecart_reel > 5e-5:
            print(f"ARRET : réel r{r} maxsep {reel['maxsep']} != attendu §8.123 {attendu} "
                  f"(écart {ecart_reel}) — condition du protocole, aucun verdict")
            return 3
        comp = compagnons(v)
        reel.update(comp)
        nuls_detail = {}
        for s in loc:
            d = extrait_depuis_json(json.load(open(
                f"{PDAC}/results_fast_v62_{tag_local(r, paire)}_nul_s{s}/master_results.json")))
            d["venue"] = "local"
            nuls_detail[s] = d
        for s in ghg:
            nuls_detail[s] = gh[f"r{r}_s{s}"]
        seeds = sorted(nuls_detail)
        nuls = np.array([nuls_detail[s]["maxsep"] for s in seeds])
        nuls_mc = np.array([nuls_detail[s]["mc"] for s in seeds])
        verdict, p95, med, pct = verdict_rotation(reel["maxsep"], nuls)
        rang = int(1 + np.sum(nuls < reel["maxsep"]))
        rotations[f"r{r}"] = {
            "rotation": r, "paire": paire, "controle": "CLDN18", "cible": "PGC",
            "n": v["n"], "csv": v["csv"], "csv_sha256": v["sha_csv"],
            "strates": v["strates"], "strates_sha256": v["sha_strates"],
            "effectifs_strates": v["effectifs_strates"],
            "flux_analyses": v["flux_analyses"],
            "reel": reel,
            "reel_attendu_8123": attendu, "reel_ecart_attendu": ecart_reel,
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
            nul_rows.append([r, paire, "CLDN18", s, nuls_detail[s]["venue"],
                             nuls_detail[s]["maxsep"], nuls_detail[s]["mc"],
                             reel["maxsep"] - nuls_detail[s]["maxsep"],
                             int(reel["maxsep"] - nuls_detail[s]["maxsep"] > PLANCHER)])
        print(f"r{r} {paire:12s} reel {reel['maxsep']:.4f} (attendu {attendu}, écart {ecart_reel:.2e}) "
              f"med {med:.4f} p95 {p95:.4f} sous {rotations[f'r{r}']['n_sous_plancher']}/200 "
              f"rang {rang}/201 MC>= {rotations[f'r{r}']['n_mc_nuls_ge_reel']} -> {verdict}")

    out = {"protocole_sha256": PROTO_SHA,
           "run_github": "50515477752 (pipeline-nulls-lot-8124-stratifie, porte passée, 40/40 jobs succès, 39/39 artefacts)",
           "venues": "39 locaux (3 réels + 36 ancres) + 564 GitHub Actions",
           "rotations": rotations,
           "registre_ordinaire": "inchangé 8/20 (gel §4)",
           "n_scores": 603}
    json.dump(out, open(f"{PDAC}/extraction_8124.json", "w"), indent=2, ensure_ascii=False)

    with open(f"{PDAC}/table_8124_rotations.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["rotation", "paire", "controle", "strates", "n", "reel_maxsep",
                    "reel_attendu_8123", "seuil_pct", "seuil_controle_brut",
                    "mediane_nuls_stratifie", "p95_nuls_stratifie", "min_nuls", "max_nuls",
                    "n_sous_plancher", "pct_sous_plancher", "rang_sur_201", "verdict",
                    "mc_reel", "mediane_mc_nuls", "n_mc_nuls_ge_reel", "delta_rho_median",
                    "spearman_intra_strate_median", "n_flux_positifs", "f1_vitesse_max",
                    "f2_courbure_max", "delta_tension", "l7a_direction", "l7b_verdict"])
        for r in sorted(plan):
            x = rotations[f"r{r}"]
            w.writerow([r, x["paire"], "CLDN18",
                        ";".join(f"{k}:{n}" for k, n in x["effectifs_strates"].items()),
                        x["n"], x["reel"]["maxsep"], x["reel_attendu_8123"],
                        x["reel"]["seuil"], x["reel"]["seuil_controle_brut"],
                        x["mediane_nuls"], x["p95_nuls"], x["min_nuls"], x["max_nuls"],
                        x["n_sous_plancher"], x["pct_sous_plancher"], x["rang"],
                        x["verdict"], x["mc_reel"], x["mediane_mc_nuls"],
                        x["n_mc_nuls_ge_reel"], x["reel"]["delta_rho_median"],
                        x["reel"]["spearman_intra_strate_median"],
                        x["reel"]["n_flux_positifs"], x["reel"]["f1_vitesse_max"],
                        x["reel"]["f2_courbure_max"], x["reel"]["delta"],
                        x["reel"]["l7a_direction"], x["reel"]["l7b_verdict"]])
    with open(f"{PDAC}/table_8124_600nuls.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["rotation", "paire", "controle", "graine", "venue", "maxsep",
                    "mc", "ecart_reel_moins_nul", "sous_plancher_0_07"])
        w.writerows(nul_rows)
    print("extraction_8124.json + tables écrites")
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in ("github", "final"):
        print("usage: extract_8124.py github|final")
        sys.exit(1)
    sys.exit(phase_github() if sys.argv[1] == "github" else phase_final())
