#!/usr/bin/env python3
"""Contre-verification independante Phase B S8.106 (nuls stratifies).

Code ecrit de zero pour cette verification : il ne reutilise ni n'importe
extract_8106.py. Relecture directe des master_results.json, comparaison
exacte (ecart 0.0 exige) a extraction_8106.json et nulls_8106_table.csv,
re-derivation des agregats et des verdicts selon la regle gelee.

Definitions (protocole S8.106) :
  maxsep = run_pipeline.threshold_metadata.threshold_optimization
           .best_config.metrics.max_separation
  MC = 0.3*s_norm + 0.3*stability + 0.2*robustness + 0.2*sharpness
       (best_config.metrics)
  p95 = numpy.percentile(x, 95) interpolation lineaire ; mediane numpy.median
  % sous plancher = 100*mean(reel - nul > 0.07)
  rang = 1 + #{nuls < reel}  (sur 201)
  SOLIDE si reel > p95 ET >= 95 % sous plancher ;
  NON si reel <= mediane OU < 50 % sous plancher ; sinon FRAGILE.
"""
import csv
import hashlib
import json
import re
import sys
from pathlib import Path

import numpy as np

BASE = Path(__file__).resolve().parent
PLANCHER = 0.07

# paires : (graine de depart, dossier reel tenu)
PAIRES = {
    "tcga_v4": (10001, "results_fast_v62_tcga_v4"),
    "immune_tcga": (10201, "results_fast_v62_immune_tcga"),
    "parp_tcga": (10401, "results_fast_v62_parp_tcga"),
    "geo57495": (10601, "results_fast_v62_879_geo57495"),
    "icgc": (10801, "results_fast_v62_icgc"),
    "hp35": (11001, "results_fast_v62_hp35"),
}
N_GITHUB, N_LOCAL = 190, 10
N_TOTAL = N_GITHUB + N_LOCAL

DIR_RE = re.compile(
    r"^results_fast_(gha|v62)_8106_(.+)_nulstrat_s(\d+)$")


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def read_metrics(dossier):
    """Lit master_results.json, retourne dict de metriques ou leve."""
    p = BASE / dossier / "master_results.json"
    with open(p, "r", encoding="utf-8") as f:
        master = json.load(f)
    bc = (master["run_pipeline"]["threshold_metadata"]
          ["threshold_optimization"]["best_config"])
    m = bc["metrics"]
    mc = (0.3 * m["s_norm"] + 0.3 * m["stability"]
          + 0.2 * m["robustness"] + 0.2 * m["sharpness"])
    return {
        "maxsep": m["max_separation"],
        "s_norm": m["s_norm"],
        "stability": m["stability"],
        "robustness": m["robustness"],
        "sharpness": m["sharpness"],
        "mc": mc,
        "seuil": bc["threshold"],
        "sha256": sha256_file(p),
    }


def verdict(reel, mediane, p95, pct):
    if reel > p95 and pct >= 95.0:
        return "SOLIDE-stratifie"
    if reel <= mediane or pct < 50.0:
        return "NON-stratifie"
    return "FRAGILE-stratifie"


def main():
    problems = []          # ecarts / anomalies, chaines descriptives
    max_abs_diff = {"maxsep": 0.0, "mc": 0.0, "seuil": 0.0,
                    "csv_maxsep": 0.0, "csv_mc": 0.0, "csv_ecart": 0.0,
                    "agregat": 0.0}
    n_compared = {"maxsep": 0, "mc": 0}

    def cmp_exact(label, mine, theirs, bucket=None):
        d = abs(mine - theirs)
        if bucket is not None and d > max_abs_diff[bucket]:
            max_abs_diff[bucket] = d
        if mine != theirs:
            problems.append(
                f"ECART {label}: relu={mine!r} extraction={theirs!r} "
                f"diff={mine - theirs!r}")
        return d

    # ---------- 4. comptes, graines, doublons (enumeration disque) ----------
    found = {}  # (paire, graine) -> (piste, dossier)
    n_github_dirs = n_local_dirs = 0
    for entry in sorted(BASE.iterdir()):
        if not entry.is_dir():
            continue
        mm = DIR_RE.match(entry.name)
        if not mm:
            continue
        piste = "github" if mm.group(1) == "gha" else "local"
        paire, graine = mm.group(2), int(mm.group(3))
        if piste == "github":
            n_github_dirs += 1
        else:
            n_local_dirs += 1
        key = (paire, graine)
        if key in found:
            problems.append(f"DOUBLON {paire} s{graine}: "
                            f"{found[key][1]} et {entry.name}")
        found[key] = (piste, entry.name)

    expected = {}
    for paire, (start, _reel_dir) in PAIRES.items():
        for i in range(N_TOTAL):
            graine = start + i
            piste = "github" if i < N_GITHUB else "local"
            prefix = "gha" if piste == "github" else "v62"
            expected[(paire, graine)] = (
                piste, f"results_fast_{prefix}_8106_{paire}_nulstrat_s{graine}")
    for key in sorted(set(expected) - set(found)):
        problems.append(f"MANQUANT {key[0]} s{key[1]} "
                        f"(attendu {expected[key][1]})")
    for key in sorted(set(found) - set(expected)):
        problems.append(f"EN TROP / HORS PLAGE {key[0]} s{key[1]} "
                        f"({found[key][1]})")
    for key in sorted(set(found) & set(expected)):
        if found[key] != expected[key]:
            problems.append(f"PISTE/DOSSIER {key[0]} s{key[1]}: "
                            f"disque={found[key]} attendu={expected[key]}")

    # ---------- extraction a verifier ----------
    with open(BASE / "extraction_8106.json", encoding="utf-8") as f:
        extraction = json.load(f)
    if set(extraction["paires"]) != set(PAIRES):
        problems.append(f"PAIRES extraction={sorted(extraction['paires'])} "
                        f"attendues={sorted(PAIRES)}")

    # ---------- 1+2. relecture directe, comparaison, agregats ----------
    relu = {}   # paire -> {"reel": metrics, "nuls": {graine: (piste, metrics)}}
    invalid_json = []
    for paire, (start, reel_dir) in PAIRES.items():
        ext = extraction["paires"][paire]

        # metadonnees graines de l'extraction
        g = ext["graines"]
        exp_g = {"pair_start": start,
                 "github": [start, start + N_GITHUB - 1],
                 "local": [start + N_GITHUB, start + N_TOTAL - 1],
                 "n_github": N_GITHUB, "n_local": N_LOCAL,
                 "n_total": N_TOTAL}
        if g != exp_g:
            problems.append(f"GRAINES META {paire}: {g} != {exp_g}")

        # reel tenu
        try:
            reel = read_metrics(reel_dir)
        except Exception as e:  # JSON invalide / chemin absent
            invalid_json.append(f"{reel_dir}: {e!r}")
            continue
        if ext["reel"]["dossier"] != reel_dir:
            problems.append(f"DOSSIER REEL {paire}: extraction="
                            f"{ext['reel']['dossier']} attendu={reel_dir}")
        cmp_exact(f"{paire} reel maxsep", reel["maxsep"],
                  ext["reel"]["maxsep"], "maxsep")
        cmp_exact(f"{paire} reel mc", reel["mc"], ext["reel"]["mc"], "mc")
        cmp_exact(f"{paire} reel seuil", reel["seuil"],
                  ext["reel"]["seuil"], "seuil")
        for champ, cle in (("s_norm", "s_norm"),
                           ("stabilite", "stability"),
                           ("robustesse", "robustness"),
                           ("sharpness", "sharpness")):
            cmp_exact(f"{paire} reel {champ}", reel[cle], ext["reel"][champ])
        if reel["sha256"] != ext["reel"]["master_results_sha256"]:
            problems.append(f"SHA REEL {paire}: relu={reel['sha256']} "
                            f"extraction={ext['reel']['master_results_sha256']}")
        n_compared["maxsep"] += 1
        n_compared["mc"] += 1

        # nuls : index extraction par graine
        ext_nuls = {}
        for e in ext["nuls_stratifies"]:
            if e["graine"] in ext_nuls:
                problems.append(f"DOUBLON extraction {paire} s{e['graine']}")
            ext_nuls[e["graine"]] = e
        if len(ext["nuls_stratifies"]) != N_TOTAL:
            problems.append(f"N NULS extraction {paire}: "
                            f"{len(ext['nuls_stratifies'])} != {N_TOTAL}")

        nuls = {}
        for i in range(N_TOTAL):
            graine = start + i
            piste, dossier = expected[(paire, graine)]
            try:
                met = read_metrics(dossier)
            except Exception as e:
                invalid_json.append(f"{dossier}: {e!r}")
                continue
            nuls[graine] = (piste, met)
            e = ext_nuls.get(graine)
            if e is None:
                problems.append(f"ABSENT extraction {paire} s{graine}")
                continue
            if e["piste"] != piste or e["dossier"] != dossier:
                problems.append(f"PISTE/DOSSIER extraction {paire} s{graine}: "
                                f"{e['piste']}/{e['dossier']} != "
                                f"{piste}/{dossier}")
            cmp_exact(f"{paire} s{graine} maxsep", met["maxsep"],
                      e["maxsep"], "maxsep")
            cmp_exact(f"{paire} s{graine} mc", met["mc"], e["mc"], "mc")
            cmp_exact(f"{paire} s{graine} seuil", met["seuil"],
                      e["seuil"], "seuil")
            n_compared["maxsep"] += 1
            n_compared["mc"] += 1
        relu[paire] = {"reel": reel, "nuls": nuls}

    # agregats re-derives
    agregats = {}
    for paire, (start, _rd) in PAIRES.items():
        if paire not in relu or len(relu[paire]["nuls"]) != N_TOTAL:
            problems.append(f"AGREGATS {paire}: relecture incomplete "
                            f"({len(relu.get(paire, {}).get('nuls', {}))} nuls)")
            continue
        reel = relu[paire]["reel"]["maxsep"]
        graines = [start + i for i in range(N_TOTAL)]
        x = np.array([relu[paire]["nuls"][s][1]["maxsep"] for s in graines],
                     dtype=float)
        mc_x = np.array([relu[paire]["nuls"][s][1]["mc"] for s in graines],
                        dtype=float)
        mediane = float(np.median(x))
        p95 = float(np.percentile(x, 95))
        ecarts = reel - x
        n_sous = int(np.sum(ecarts > PLANCHER))
        pct = 100.0 * float(np.mean(ecarts > PLANCHER))
        rang = 1 + int(np.sum(x < reel))
        i_max = int(np.argmax(x))
        i_min_ecart = int(np.argmin(ecarts))
        agg = {
            "n": N_TOTAL,
            "min": float(np.min(x)),
            "mediane": mediane,
            "p95": p95,
            "max": float(np.max(x)),
            "graine_max": graines[i_max],
            "pct_sous_plancher": pct,
            "n_sous_plancher": n_sous,
            "rang_sur_201": rang,
            "n_nuls_ge_reel": int(np.sum(x >= reel)),
            "graines_nuls_ge_reel": [graines[i] for i in range(N_TOTAL)
                                     if x[i] >= reel],
            "ecart_reel_moins_mediane": reel - mediane,
            "ecart_reel_moins_p95": reel - p95,
            "plus_petit_ecart": float(ecarts[i_min_ecart]),
            "graine_plus_petit_ecart": graines[i_min_ecart],
            "piste_plus_petit_ecart":
                relu[paire]["nuls"][graines[i_min_ecart]][0],
            "nuls_au_dessus_plancher": [
                {"graine": graines[i],
                 "piste": relu[paire]["nuls"][graines[i]][0],
                 "maxsep": float(x[i]),
                 "ecart_au_reel": float(ecarts[i])}
                for i in range(N_TOTAL) if not ecarts[i] > PLANCHER],
            "verdict": verdict(reel, mediane, p95, pct),
            "reel_maxsep": reel,
            "reel_mc": relu[paire]["reel"]["mc"],
            "mc_nuls": {
                "min": float(np.min(mc_x)),
                "mediane": float(np.median(mc_x)),
                "p95": float(np.percentile(mc_x, 95)),
                "max": float(np.max(mc_x)),
                "n_nuls_mc_ge_reel":
                    int(np.sum(mc_x >= relu[paire]["reel"]["mc"])),
                "graines_mc_ge_reel":
                    [graines[i] for i in range(N_TOTAL)
                     if mc_x[i] >= relu[paire]["reel"]["mc"]],
            },
        }
        agregats[paire] = agg

        ext_agg = extraction["paires"][paire]["agregats_stratifies"]
        for champ in ("n", "min", "mediane", "p95", "max", "graine_max",
                      "pct_sous_plancher", "n_sous_plancher", "rang_sur_201",
                      "n_nuls_ge_reel", "ecart_reel_moins_mediane",
                      "ecart_reel_moins_p95", "plus_petit_ecart",
                      "graine_plus_petit_ecart"):
            if isinstance(agg[champ], float):
                cmp_exact(f"{paire} agregat {champ}", agg[champ],
                          ext_agg[champ], "agregat")
            elif agg[champ] != ext_agg[champ]:
                problems.append(f"AGREGAT {paire} {champ}: relu={agg[champ]!r} "
                                f"extraction={ext_agg[champ]!r}")
        if agg["graines_nuls_ge_reel"] != ext_agg["graines_nuls_ge_reel"]:
            problems.append(f"AGREGAT {paire} graines_nuls_ge_reel: "
                            f"relu={agg['graines_nuls_ge_reel']} "
                            f"extraction={ext_agg['graines_nuls_ge_reel']}")
        if agg["piste_plus_petit_ecart"] != ext_agg["piste_plus_petit_ecart"]:
            problems.append(f"AGREGAT {paire} piste_plus_petit_ecart: "
                            f"relu={agg['piste_plus_petit_ecart']} "
                            f"extraction={ext_agg['piste_plus_petit_ecart']}")
        # nuls au-dessus du plancher : comparaison champ a champ
        ext_dessus = ext_agg["nuls_au_dessus_plancher"]
        if len(agg["nuls_au_dessus_plancher"]) != len(ext_dessus):
            problems.append(f"AGREGAT {paire} n_dessus_plancher: "
                            f"relu={len(agg['nuls_au_dessus_plancher'])} "
                            f"extraction={len(ext_dessus)}")
        else:
            ext_by_seed = {e["graine"]: e for e in ext_dessus}
            if set(ext_by_seed) != {m["graine"]
                                    for m in agg["nuls_au_dessus_plancher"]}:
                problems.append(f"AGREGAT {paire} dessus_plancher graines: "
                                f"relu={sorted(m['graine'] for m in agg['nuls_au_dessus_plancher'])} "
                                f"extraction={sorted(ext_by_seed)}")
            for mine in agg["nuls_au_dessus_plancher"]:
                theirs = ext_by_seed.get(mine["graine"])
                if theirs is None:
                    continue
                if mine["piste"] != theirs["piste"]:
                    problems.append(f"AGREGAT {paire} dessus_plancher piste "
                                    f"s{mine['graine']}: relu={mine['piste']} "
                                    f"extraction={theirs['piste']}")
                cmp_exact(f"{paire} dessus s{mine['graine']} maxsep",
                          mine["maxsep"], theirs["maxsep"], "agregat")
                cmp_exact(f"{paire} dessus s{mine['graine']} ecart",
                          mine["ecart_au_reel"], theirs["ecart"],
                          "agregat")
        # verdict : extraction suffixe "-stratifié" (accentue)
        ext_verdict_norm = (ext_agg["verdict_stratifie"]
                            .replace("stratifié", "stratifie"))
        if agg["verdict"] != ext_verdict_norm:
            problems.append(f"VERDICT {paire}: relu={agg['verdict']} "
                            f"extraction={ext_agg['verdict_stratifie']}")
        # compagnons MC (sans decider)
        ext_mc = (extraction["paires"][paire]["compagnons_sans_decider"]
                  ["mc_nuls_stratifies"])
        for champ in ("min", "mediane", "p95", "max"):
            cmp_exact(f"{paire} mc_nuls {champ}", agg["mc_nuls"][champ],
                      ext_mc[champ], "agregat")
        if agg["mc_nuls"]["n_nuls_mc_ge_reel"] != ext_mc["n_nuls_mc_ge_reel"]:
            problems.append(f"MC NULS {paire} n_ge_reel: "
                            f"relu={agg['mc_nuls']['n_nuls_mc_ge_reel']} "
                            f"extraction={ext_mc['n_nuls_mc_ge_reel']}")
        if agg["mc_nuls"]["graines_mc_ge_reel"] != ext_mc["graines_mc_ge_reel"]:
            problems.append(f"MC NULS {paire} graines_ge_reel differentes")

    # ---------- 3. CSV ----------
    csv_rows = 0
    csv_problems_before = len(problems)
    with open(BASE / "nulls_8106_table.csv", newline="",
              encoding="utf-8") as f:
        reader = csv.DictReader(f)
        header = reader.fieldnames
        rows = list(reader)
    if header != ["paire", "graine", "piste", "maxsep", "mc",
                  "ecart_au_reel", "sous_plancher"]:
        problems.append(f"CSV entete: {header}")
    csv_rows = len(rows)
    seen_csv = set()
    for r in rows:
        paire, piste = r["paire"], r["piste"]
        if paire not in relu:
            problems.append(f"CSV paire inconnue: {r}")
            continue
        reel = relu[paire]["reel"]["maxsep"]
        if piste == "reel":
            key = (paire, "reel")
            if r["graine"] != "" or r["sous_plancher"] != "":
                problems.append(f"CSV ligne reel {paire}: {r}")
            cmp_exact(f"CSV {paire} reel maxsep", relu[paire]["reel"]["maxsep"],
                      float(r["maxsep"]), "csv_maxsep")
            cmp_exact(f"CSV {paire} reel mc", relu[paire]["reel"]["mc"],
                      float(r["mc"]), "csv_mc")
            cmp_exact(f"CSV {paire} reel ecart", 0.0,
                      float(r["ecart_au_reel"]), "csv_ecart")
        else:
            graine = int(r["graine"])
            key = (paire, graine)
            if graine not in relu[paire]["nuls"]:
                problems.append(f"CSV graine inconnue {paire} s{graine}")
                continue
            piste_relu, met = relu[paire]["nuls"][graine]
            if piste != piste_relu:
                problems.append(f"CSV piste {paire} s{graine}: {piste} "
                                f"!= {piste_relu}")
            cmp_exact(f"CSV {paire} s{graine} maxsep", met["maxsep"],
                      float(r["maxsep"]), "csv_maxsep")
            cmp_exact(f"CSV {paire} s{graine} mc", met["mc"],
                      float(r["mc"]), "csv_mc")
            ecart = reel - met["maxsep"]
            cmp_exact(f"CSV {paire} s{graine} ecart", ecart,
                      float(r["ecart_au_reel"]), "csv_ecart")
            attendu = "oui" if ecart > PLANCHER else "non"
            if r["sous_plancher"] != attendu:
                problems.append(f"CSV sous_plancher {paire} s{graine}: "
                                f"{r['sous_plancher']} != {attendu} "
                                f"(ecart={ecart!r})")
        if key in seen_csv:
            problems.append(f"CSV doublon {key}")
        seen_csv.add(key)
    expected_csv_keys = {(p, "reel") for p in PAIRES} | set(expected)
    if seen_csv != expected_csv_keys:
        problems.append(f"CSV cles: manquantes="
                        f"{sorted(expected_csv_keys - seen_csv)[:10]} "
                        f"en trop={sorted(seen_csv - expected_csv_keys)[:10]}")
    csv_n_problems = len(problems) - csv_problems_before

    # ---------- rapport ----------
    print("=== VERIFICATION INDEPENDANTE S8.106 ===")
    print(f"dossiers github={n_github_dirs} locaux={n_local_dirs} "
          f"total={n_github_dirs + n_local_dirs} "
          f"(attendu 1140 + 60 = 1200)")
    print(f"JSON invalides/illisibles: {len(invalid_json)}")
    for s in invalid_json:
        print("  INVALIDE", s)
    print(f"comparaisons exactes: maxsep={n_compared['maxsep']} "
          f"mc={n_compared['mc']} (attendu 1206 chacune)")
    print(f"ecarts max |relu-extraction|: {max_abs_diff}")
    print(f"CSV: lignes de donnees={csv_rows} (attendu 1206), "
          f"problemes CSV={csv_n_problems}")
    print()
    for paire in PAIRES:
        a = agregats.get(paire)
        if a is None:
            print(f"{paire}: AGREGATS NON DERIVABLES")
            continue
        print(f"{paire}: reel={a['reel_maxsep']!r} mediane={a['mediane']!r} "
              f"p95={a['p95']!r} min={a['min']!r} max={a['max']!r} "
              f"(s{a['graine_max']}) pct={a['pct_sous_plancher']!r} "
              f"({a['n_sous_plancher']}/200) rang={a['rang_sur_201']}/201 "
              f"n_ge_reel={a['n_nuls_ge_reel']} "
              f"verdict={a['verdict']}")
    print()
    if problems:
        print(f"NON CONFORME : {len(problems)} probleme(s)")
        for p in problems:
            print(" -", p)
        return 1
    print("CONFORME : aucun ecart, tous les controles passent.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
