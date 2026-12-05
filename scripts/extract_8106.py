#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Extraction et agrégation §8.106 phase B — nuls stratifiés, 6 paires.

Protocole gelé : PROTOCOL_8106_nulls_stratifies.md
(SHA-256 04c5694b8acb4a439a9103f093c78842dea8965b76c8c4c6d9d50df99d076d89),
§1 paires/strates, §2 graines, §4 règle de verdict gelée (§8.93 §4,
plancher 0,07) appliquée aux 200 nuls STRATIFIÉS de chaque paire,
rapportée à côté du verdict nul ordinaire, jamais en remplacement.

Provenance des entrées (rien n'est relancé, pipeline jamais modifié) :
- GitHub blocs 0-18 : 114 zips de ~/workspace/browser_downloads/
  sess-4076545776/ (unzip -t 114/114, gzip -t 1140/1140 vérifiés avant
  extraction, aucun dossier cible préexistant), extraits dans
  results_fast_gha_8106_<paire>_nulstrat_s<graine>/master_results.json
  (.gz conservé à côté). 190 nuls stratifiés par paire.
- Local bloc 19 (ancre) : results_fast_v62_8106_<paire>_nulstrat_s<graine>/
  (marqueur LOT_8106_LOCAL_DONE 60/60), recoupé contre
  extraction_8106_local.json (SHA-256
  407d18e36cfb77060ffe692d0e5d37722a86faee8849d07143e55a93f06381aa).
  10 nuls stratifiés par paire. Total 200/paire, 1200 runs.
- Réels tenus (aucun run réel nouveau, protocole §3) : master_results.json
  des runs réels v6.2 tenus nommés dans PAIRS ci-dessous ; vérifiés à
  l'arrondi près contre les réels du protocole §1 et contre
  histogrammes_8108/extraction_8108.json (reel arrondi, distributions
  des 200 nuls ordinaires §8.98, graines s9101-s9300) et
  histogrammes_8108/valeurs_tracees_8108.json (résumés publiés §8.98).
- Nature des lignes : nuls stratifiés = lignes entières permutées
  intra-strate (échantillons hypothétiques, pas des mesures) ;
  réels = mesures tenues inchangées. Strates jamais vues par le pipeline.

Lecture par run (même chemin que extract_8110.py) :
  run_pipeline.threshold_metadata.threshold_optimization.best_config
  .metrics.max_separation (score principal maxsep) ; MC secondaire,
  jamais seul, calculé (pas une clé stockée) :
  MC = 0.3*s_norm + 0.3*stability + 0.2*robustness + 0.2*sharpness.
Compagnons du réel, sans décider : Delta (reading_synthesis.
Delta_tension), falsification_vs_null, L7a_coherence, L7b_robustesse,
seuil best_config.threshold, F1/F2 (five_threshold_cascade
max_F1_velocity / max_F2_curvature + cascade T_-2..T_+2).

Définitions (identiques aux lots précédents, cf. extract_8110.py
verdict_200) : médiane = numpy.median ; p95 = numpy.percentile(x, 95),
interpolation linéaire par défaut ; % sous plancher =
100 * mean(réel - nul > 0,07) ; rang = 1 + #{nuls < réel} sur 201.
Verdict stratifié (§4 gelé) : SOLIDE-stratifié si réel > p95 ET
>= 95 % sous le plancher ; FRAGILE-stratifié si réel > médiane mais
<= p95, ou 50-95 % sous le plancher ; NON-stratifié si réel <= médiane
ou < 50 % sous le plancher. Formulation en analyse, jamais en prédiction.

GARDE-FOU : refuse d'agréger un lot incomplet ou incohérent (JSON
invalide, manquant, doublon de graine, graine hors plage du protocole,
réel incohérent avec le protocole, ancre locale incohérente avec
extraction_8106_local.json) : exit 2, aucune sortie écrite.

Usage : python3 extract_8106.py
Sorties : extraction_8106.json + nulls_8106_table.csv + résumé imprimé.
CSV : une ligne par nul (paire,graine,piste,maxsep,mc,ecart_au_reel,
sous_plancher oui/non) + une ligne réel par paire (graine vide,
piste=reel, ecart_au_reel=0, sous_plancher vide).
"""
import csv
import hashlib
import json
import os
import sys

import numpy as np

PDAC = "/home/hatch/workspace/runs/pdac-v6"
PLANCHER = 0.07

# paire -> (pair_start, dossier run réel tenu, réel protocole §1 arrondi)
PAIRS = {
    "tcga_v4":     (10001, "results_fast_v62_tcga_v4",       0.4623),
    "immune_tcga": (10201, "results_fast_v62_immune_tcga",   0.5309),
    "parp_tcga":   (10401, "results_fast_v62_parp_tcga",     0.3680),
    "geo57495":    (10601, "results_fast_v62_879_geo57495",  0.6381),
    "icgc":        (10801, "results_fast_v62_icgc",          0.4080),
    "hp35":        (11001, "results_fast_v62_hp35",          1.7718),
}


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def read_best(path):
    """Lit un master_results.json tenu ; lève si JSON invalide."""
    with open(path, encoding="utf-8") as f:
        j = json.load(f)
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
    return {
        "maxsep": float(m["max_separation"]),
        "s_norm": float(m["s_norm"]),
        "stabilite": float(m["stability"]),
        "robustesse": float(m["robustness"]),
        "sharpness": float(m["sharpness"]),
        "mc": mc,
        "seuil": float(bc["threshold"]) if bc.get("threshold") is not None else None,
        "delta": float(rs["Delta_tension"]) if rs.get("Delta_tension") is not None else None,
        "falsification_delta_vs_null": (float(fals["delta_vs_null"])
                                        if fals.get("delta_vs_null") is not None else None),
        "falsification_significative": (bool(fals["is_significant_nonlinearity"])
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
        "cascade_T": [ftc.get(k) for k in ("T_-2_F2_pre_onset", "T_-1_F1_pre_inflection",
                                           "T_0_Monte_Carlo_Central",
                                           "T_+1_F1_post_deceleration",
                                           "T_+2_F2_post_attractor")],
    }


def verdict(reel, nuls):
    """Règle gelée §8.93 §4 / protocole §8.106 §4 (cf. extract_8110.py)."""
    p95 = float(np.percentile(nuls, 95))  # interpolation linéaire (défaut numpy)
    med = float(np.median(nuls))
    pct = float(100.0 * np.mean((reel - nuls) > PLANCHER))
    if reel > p95 and pct >= 95.0:
        v = "SOLIDE"
    elif reel > med and pct >= 50.0:
        v = "FRAGILE"
    elif reel > p95 and 50.0 <= pct < 95.0:
        v = "FRAGILE"
    else:
        v = "NON"
    return v, med, p95, pct


def main():
    erreurs = []

    # --- Sources tenues annexes ---
    with open(f"{PDAC}/extraction_8106_local.json", encoding="utf-8") as f:
        local_tenu = json.load(f)
    with open(f"{PDAC}/histogrammes_8108/extraction_8108.json", encoding="utf-8") as f:
        distrib_8108 = json.load(f)
    with open(f"{PDAC}/histogrammes_8108/valeurs_tracees_8108.json", encoding="utf-8") as f:
        tracees_8108 = {v["slug"]: v for v in json.load(f)}

    out = {
        "lot": "8106 phase B — nuls stratifiés, 6 paires, 200 nuls stratifiés/paire "
               "(190 GitHub blocs 0-18 + 10 locaux bloc 19)",
        "protocole": "PROTOCOL_8106_nulls_stratifies.md",
        "protocole_sha256": sha256(f"{PDAC}/PROTOCOL_8106_nulls_stratifies.md"),
        "regle_verdict": "§8.93 §4 / protocole §8.106 §4, plancher 0,07 : "
                         "SOLIDE-stratifié si réel > p95 et >=95 % des nuls sous le plancher ; "
                         "FRAGILE-stratifié si réel > médiane mais <= p95, ou 50-95 % sous le plancher ; "
                         "NON-stratifié si réel <= médiane ou <50 % sous le plancher. "
                         "Analyse, jamais prédiction ; MC secondaire, jamais seul.",
        "definition_p95": "numpy.percentile(x, 95), interpolation linéaire par défaut "
                          "(même définition que extract_8110.py verdict_200) ; "
                          "médiane numpy.median ; % sous plancher = 100*mean(réel-nul > 0,07) ; "
                          "rang = 1 + #{nuls < réel} /201",
        "definition_mc": "MC = 0.3*s_norm + 0.3*stability + 0.2*robustness + 0.2*sharpness "
                         "depuis best_config.metrics (pas une clé stockée)",
        "chemin_maxsep": "run_pipeline.threshold_metadata.threshold_optimization."
                         "best_config.metrics.max_separation",
        "provenance_github": "114 zips ~/workspace/browser_downloads/sess-4076545776/ "
                             "(unzip -t 114/114, gzip -t 1140/1140, aucun dossier cible "
                             "préexistant), extraits en results_fast_gha_8106_<paire>_"
                             "nulstrat_s<graine>/master_results.json (.gz conservé)",
        "provenance_local": "results_fast_v62_8106_<paire>_nulstrat_s<graine>/ "
                            "(LOT_8106_LOCAL_DONE 60/60), recoupé contre "
                            "extraction_8106_local.json",
        "extraction_8106_local_sha256": sha256(f"{PDAC}/extraction_8106_local.json"),
        "provenance_ordinaire": "histogrammes_8108/extraction_8108.json (distributions "
                                "§8.98 des 200 nuls ordinaires, graines s9101-s9300) + "
                                "histogrammes_8108/valeurs_tracees_8108.json (résumés publiés)",
        "extraction_8108_sha256": sha256(f"{PDAC}/histogrammes_8108/extraction_8108.json"),
        "valeurs_tracees_8108_sha256": sha256(f"{PDAC}/histogrammes_8108/valeurs_tracees_8108.json"),
        "nature_lignes": "nuls stratifiés = lignes entières permutées intra-strate "
                         "(échantillons hypothétiques) ; réels = mesures tenues inchangées",
        "paires": {},
    }
    csv_rows = []

    for pair, (start, reel_dir, reel_protocole) in PAIRS.items():
        graines_github = list(range(start, start + 190))
        graines_locales = list(range(start + 190, start + 200))
        graines = graines_github + graines_locales
        if len(set(graines)) != 200:
            erreurs.append(f"{pair}: doublon de graine dans le schéma")
            continue

        # --- Réel tenu ---
        reel_path = f"{PDAC}/{reel_dir}/master_results.json"
        try:
            reel = read_best(reel_path)
        except Exception as e:
            erreurs.append(f"{pair}: réel illisible {reel_path}: {e}")
            continue
        if round(reel["maxsep"], 4) != reel_protocole:
            erreurs.append(f"{pair}: réel exact {reel['maxsep']} arrondi "
                           f"{round(reel['maxsep'], 4)} != protocole {reel_protocole}")
        if round(distrib_8108[pair]["reel"], 4) != reel_protocole:
            erreurs.append(f"{pair}: reel extraction_8108 {distrib_8108[pair]['reel']} "
                           f"!= protocole {reel_protocole}")

        # --- 200 nuls stratifiés ---
        nuls = []
        for seed in graines:
            piste = "github" if seed in graines_github else "local"
            d = (f"results_fast_gha_8106_{pair}_nulstrat_s{seed}" if piste == "github"
                 else f"results_fast_v62_8106_{pair}_nulstrat_s{seed}")
            path = f"{PDAC}/{d}/master_results.json"
            if not os.path.isfile(path):
                erreurs.append(f"{pair} s{seed}: manquant {d}/master_results.json")
                continue
            try:
                r = read_best(path)
            except Exception as e:
                erreurs.append(f"{pair} s{seed}: JSON invalide {d}: {e}")
                continue
            nuls.append({"graine": seed, "piste": piste, "dossier": d,
                         "maxsep": r["maxsep"], "mc": r["mc"], "seuil": r["seuil"]})
        if len(nuls) != 200:
            erreurs.append(f"{pair}: {len(nuls)}/200 nuls lus")
            continue
        if sorted(n["graine"] for n in nuls) != graines:
            erreurs.append(f"{pair}: graines lues != plage protocole {start}-{start + 199}")
            continue

        # Recoupement ancre locale contre extraction_8106_local.json
        tenu = {r["seed"]: r for r in local_tenu["runs"] if r["pair"] == pair}
        for n in nuls:
            if n["piste"] == "local":
                t = tenu.get(n["graine"])
                if t is None or t["maxsep"] != n["maxsep"] or t["mc"] != n["mc"]:
                    erreurs.append(f"{pair} s{n['graine']}: ancre locale incohérente "
                                   f"avec extraction_8106_local.json")

        x = np.array([n["maxsep"] for n in nuls])
        x_mc = np.array([n["mc"] for n in nuls])
        x_gh = np.array([n["maxsep"] for n in nuls if n["piste"] == "github"])
        x_loc = np.array([n["maxsep"] for n in nuls if n["piste"] == "local"])
        v, med, p95, pct = verdict(reel["maxsep"], x)
        ecarts = reel["maxsep"] - x
        i_min = int(np.argmin(ecarts))
        au_dessus = [{"graine": n["graine"], "piste": n["piste"],
                      "maxsep": n["maxsep"], "ecart": float(reel["maxsep"] - n["maxsep"])}
                     for n in nuls if reel["maxsep"] - n["maxsep"] <= PLANCHER]
        au_dessus.sort(key=lambda t: t["ecart"])
        mc_ge = [n["graine"] for n in nuls if n["mc"] >= reel["mc"]]

        # --- Nul ordinaire tenu (§8.98, extraction_8108) à côté ---
        ord_x = np.array(distrib_8108[pair]["nuls_maxsep"], dtype=float)
        if len(ord_x) != 200:
            erreurs.append(f"{pair}: distribution ordinaire {len(ord_x)}/200")
        v_ord, med_ord, p95_ord, pct_ord = verdict(reel["maxsep"], ord_x)
        pub = tracees_8108[pair]

        out["paires"][pair] = {
            "graines": {"pair_start": start, "github": [graines_github[0], graines_github[-1]],
                        "local": [graines_locales[0], graines_locales[-1]],
                        "n_github": 190, "n_local": 10, "n_total": 200},
            "reel": dict(reel, dossier=reel_dir,
                         source=f"{reel_dir}/master_results.json (run réel v6.2 tenu, "
                                f"aucun run nouveau)",
                         master_results_sha256=sha256(reel_path),
                         reel_protocole_arrondi=reel_protocole,
                         reel_extraction_8108_arrondi=distrib_8108[pair]["reel"]),
            "nuls_stratifies": nuls,
            "agregats_stratifies": {
                "n": 200, "min": float(x.min()), "mediane": med, "p95": p95,
                "max": float(x.max()),
                "graine_max": nuls[int(np.argmax(x))]["graine"],
                "pct_sous_plancher": pct,
                "n_sous_plancher": int(np.sum(ecarts > PLANCHER)),
                "rang_sur_201": int(1 + np.sum(x < reel["maxsep"])),
                "n_nuls_ge_reel": int(np.sum(x >= reel["maxsep"])),
                "graines_nuls_ge_reel": [n["graine"] for n in nuls
                                         if n["maxsep"] >= reel["maxsep"]],
                "ecart_reel_moins_mediane": float(reel["maxsep"] - med),
                "ecart_reel_moins_p95": float(reel["maxsep"] - p95),
                "plus_petit_ecart": float(ecarts[i_min]),
                "graine_plus_petit_ecart": nuls[i_min]["graine"],
                "piste_plus_petit_ecart": nuls[i_min]["piste"],
                "nuls_au_dessus_plancher": au_dessus,
                "verdict_stratifie": f"{v}-stratifié",
            },
            "compagnons_sans_decider": {
                "mc_reel": reel["mc"],
                "mc_nuls_stratifies": {
                    "min": float(x_mc.min()), "mediane": float(np.median(x_mc)),
                    "p95": float(np.percentile(x_mc, 95)), "max": float(x_mc.max()),
                    "n_nuls_mc_ge_reel": len(mc_ge), "graines_mc_ge_reel": mc_ge},
                "delta_reel": reel["delta"],
                "falsification_delta_vs_null_reel": reel["falsification_delta_vs_null"],
                "falsification_significative_reel": reel["falsification_significative"],
                "l7a_direction_reel": reel["l7a_direction"],
                "l7a_confiance_reel": reel["l7a_confiance"],
                "l7b_verdict_reel": reel["l7b_verdict"],
                "l7b_mode_reel": reel["l7b_mode"],
                "seuil_reel": reel["seuil"],
                "f1_vitesse_max_reel": reel["f1_vitesse_max"],
                "f2_courbure_max_reel": reel["f2_courbure_max"],
                "cascade_T_reel": reel["cascade_T"],
            },
            "ancre_locale_descriptif": {
                "n_local": 10, "valeurs_locales": [float(vv) for vv in x_loc],
                "mediane_locale": float(np.median(x_loc)),
                "min_local": float(x_loc.min()), "max_local": float(x_loc.max()),
                "mediane_github": float(np.median(x_gh)),
                "min_github": float(x_gh.min()), "max_github": float(x_gh.max()),
                "n_locaux_dans_plage_github": int(np.sum((x_loc >= x_gh.min())
                                                         & (x_loc <= x_gh.max()))),
                "ecart_mediane_locale_moins_github": float(np.median(x_loc)
                                                          - np.median(x_gh)),
                "note": "descriptif, aucun verdict",
            },
            "ordinaire_200nuls_tenu_8098": {
                "source": "histogrammes_8108/extraction_8108.json nuls_maxsep "
                          "(graines s9101-s9300) ; agrégats recalculés ici avec le "
                          "réel exact tenu et la même définition p95",
                "n": int(len(ord_x)), "min": float(ord_x.min()), "mediane": med_ord,
                "p95": p95_ord, "max": float(ord_x.max()),
                "pct_sous_plancher": pct_ord, "verdict_ordinaire": v_ord,
                "publie_valeurs_tracees_8108": {
                    "reel": pub["reel"], "mediane": pub["mediane"], "p95": pub["p95"],
                    "pct_sous_plancher": pub["pct_sous_plancher"],
                    "min_nuls": pub["min_nuls"], "max_nuls": pub["max_nuls"],
                    "verdict": pub["verdict"], "section_jugement": pub["section_jugement"]},
            },
        }
        csv_rows.append({"paire": pair, "graine": "", "piste": "reel",
                         "maxsep": reel["maxsep"], "mc": reel["mc"],
                         "ecart_au_reel": 0.0, "sous_plancher": ""})
        for n in nuls:
            e = reel["maxsep"] - n["maxsep"]
            csv_rows.append({"paire": pair, "graine": n["graine"], "piste": n["piste"],
                             "maxsep": n["maxsep"], "mc": n["mc"],
                             "ecart_au_reel": e,
                             "sous_plancher": "oui" if e > PLANCHER else "non"})

    if erreurs:
        print(f"REFUS : {len(erreurs)} erreur(s), aucune sortie écrite :")
        for e in erreurs[:50]:
            print(" ", e)
        return 2

    with open(f"{PDAC}/extraction_8106.json", "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2, ensure_ascii=False)
    with open(f"{PDAC}/nulls_8106_table.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["paire", "graine", "piste", "maxsep", "mc",
                                          "ecart_au_reel", "sous_plancher"])
        w.writeheader()
        w.writerows(csv_rows)

    for pair, d in out["paires"].items():
        a = d["agregats_stratifies"]
        c = d["compagnons_sans_decider"]
        o = d["ordinaire_200nuls_tenu_8098"]
        an = d["ancre_locale_descriptif"]
        print(f"{pair}: réel {d['reel']['maxsep']:.10f} ({d['reel']['dossier']}) | "
              f"stratifiés min {a['min']:.4f} méd {a['mediane']:.4f} p95 {a['p95']:.4f} "
              f"max {a['max']:.4f} (s{a['graine_max']}) | {a['pct_sous_plancher']:.1f} % "
              f"sous plancher ({a['n_sous_plancher']}/200) | rang {a['rang_sur_201']}/201 | "
              f"réel-méd {a['ecart_reel_moins_mediane']:+.4f} réel-p95 "
              f"{a['ecart_reel_moins_p95']:+.4f} plus petit écart "
              f"{a['plus_petit_ecart']:+.4f} (s{a['graine_plus_petit_ecart']}, "
              f"{a['piste_plus_petit_ecart']}) | VERDICT {a['verdict_stratifie']} || "
              f"ordinaire méd {o['mediane']:.4f} p95 {o['p95']:.4f} "
              f"{o['pct_sous_plancher']:.1f} % {o['verdict_ordinaire']}")
        print(f"  au-dessus du plancher ({len(a['nuls_au_dessus_plancher'])}): " +
              (", ".join(f"s{t['graine']}({t['piste']},maxsep {t['maxsep']:.4f},"
                         f"écart {t['ecart']:+.4f})"
                         for t in a["nuls_au_dessus_plancher"]) or "aucun"))
        print(f"  MC réel {c['mc_reel']:.4f} | MC nuls strat méd "
              f"{c['mc_nuls_stratifies']['mediane']:.4f} p95 "
              f"{c['mc_nuls_stratifies']['p95']:.4f} max "
              f"{c['mc_nuls_stratifies']['max']:.4f} | nuls MC>=réel "
              f"{c['mc_nuls_stratifies']['n_nuls_mc_ge_reel']} | Delta {c['delta_reel']} | "
              f"falsif Δ {c['falsification_delta_vs_null_reel']} "
              f"(signif {c['falsification_significative_reel']}) | L7a "
              f"{c['l7a_direction_reel']} {c['l7a_confiance_reel']:.4f} | L7b "
              f"{c['l7b_verdict_reel']} ({c['l7b_mode_reel']}) | seuil "
              f"{c['seuil_reel']:.4f} | F1 {c['f1_vitesse_max_reel']:.4f} "
              f"F2 {c['f2_courbure_max_reel']:.4f}")
        print(f"  ancre locale: méd locale {an['mediane_locale']:.4f} vs méd GitHub "
              f"{an['mediane_github']:.4f} (écart {an['ecart_mediane_locale_moins_github']:+.4f}) | "
              f"locaux dans plage GitHub [{an['min_github']:.4f},{an['max_github']:.4f}] : "
              f"{an['n_locaux_dans_plage_github']}/10")
    print(f"OK : 6 paires, 1200 nuls stratifiés, 0 invalide/manquant/doublon ; "
          f"extraction_8106.json + nulls_8106_table.csv ({len(csv_rows)} lignes) écrits")
    return 0


if __name__ == "__main__":
    sys.exit(main())
