#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Complétion §8.125 r1-b7 selon l'addendum gelé du 20 décembre 2026.

Script auxiliaire séparé : il ne modifie ni extract_8125.py ni
verify_8125_independent.py. Il réutilise extrait_depuis_json() et
identite() de extract_8125.py pour extraire les 15 scores GitHub du
run 50653492464, inventorie les trois artefacts b7a/b/c, compare les
scores GitHub aux scores locaux bit à bit (maxsep et MC), puis — seulement
si la concordance est d'écart 0 — fusionne les 15 scores dans
extraction_8125_github.json après sauvegarde de l'état 2 325 scores
GitHub (2 385 nuls au total avec les 60 ancres locales).

Il prépare aussi nulls-8125-r1-b7.zip, reconditionnement de transport
des 15 membres .gz inchangés, parce que le vérificateur gelé
verify_8125_independent.py reconnaît le nom historique b7 et scanne le
dossier pdac-v6 comme complément éventuel. Les trois zips d'origine
restent intacts et sont les artefacts inventoriés.
"""
import gzip
import hashlib
import io
import json
import os
import re
import shutil
import sys
import zipfile

PDAC = "/home/hatch/workspace/runs/pdac-v6"
DL_DIR = "/home/hatch/workspace/browser_downloads/sess-354626607"
ADDENDUM_SHA = "d39d581a44ee5a3a020a664751b625b3a511ba833a746798b04c61867a35a883"
RUN_COMPLETION = "50653492464"
RUN_INITIAL = "50515535693"
ATTENDUS = {
    "nulls-8125-r1-b7a": list(range(23311, 23316)),
    "nulls-8125-r1-b7b": list(range(23316, 23321)),
    "nulls-8125-r1-b7c": list(range(23321, 23326)),
}
MEMBRE_RE = re.compile(r"^results_fast_gha_8125_r1_nul_s(\d+)/master_results\.json\.gz$")

sys.path.insert(0, PDAC)
import extract_8125 as ex  # noqa: E402


def sha256_bytes(data):
    return hashlib.sha256(data).hexdigest()


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def dump_json(path, obj):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, indent=2, ensure_ascii=False)
        f.write("\n")


def trouver_zip(artefact):
    suffixe = f"-{artefact}.zip"
    trouves = [os.path.join(DL_DIR, f) for f in sorted(os.listdir(DL_DIR))
               if f.endswith(suffixe)]
    if len(trouves) != 1:
        raise SystemExit(f"REFUS : {len(trouves)} fichier(s) pour {artefact} dans {DL_DIR}")
    return trouves[0]


def main():
    inventaire = {
        "addendum_sha256": ADDENDUM_SHA,
        "run_github_completion": RUN_COMPLETION,
        "rotation": "r1",
        "paire": "GSE62452",
        "controle": "CLDN18",
        "dossier_telechargement": DL_DIR,
        "artefacts": {},
        "problemes": [],
    }
    scores_github = {}
    membres_par_graine = {}

    for artefact, graines_attendues in ATTENDUS.items():
        path = trouver_zip(artefact)
        membres = []
        with zipfile.ZipFile(path) as z:
            noms = [n for n in z.namelist() if n.endswith("master_results.json.gz")]
            graines = []
            for nom in sorted(noms):
                m = MEMBRE_RE.match(nom)
                if not m:
                    inventaire["problemes"].append(f"{artefact}: membre inattendu {nom}")
                    continue
                s = int(m.group(1))
                graines.append(s)
                raw_gz = z.read(nom)
                j = json.load(gzip.GzipFile(fileobj=io.BytesIO(raw_gz)))
                problemes = ex.identite(j, 1, ex.ROTS["r1"], f"{artefact} s{s}")
                inventaire["problemes"] += problemes
                det = ex.extrait_depuis_json(j, full=False)
                det["venue"] = "github"
                det["artefact"] = artefact
                scores_github[f"r1_s{s}"] = det
                membres_par_graine[s] = raw_gz
                membres.append({
                    "graine": s,
                    "dossier": nom.split("/")[0],
                    "chemin_dans_zip": nom,
                    "octets_gz": len(raw_gz),
                    "sha256_master_results_json_gz": sha256_bytes(raw_gz),
                })
        graines = sorted(graines)
        if graines != graines_attendues:
            inventaire["problemes"].append(
                f"{artefact}: graines {graines} != attendues {graines_attendues}")
        if len(membres) != 5:
            inventaire["problemes"].append(f"{artefact}: {len(membres)} membres != 5")
        inventaire["artefacts"][artefact] = {
            "fichier_telecharge": os.path.basename(path),
            "sha256_zip": sha256_file(path),
            "octets_zip": os.path.getsize(path),
            "n_runs": len(membres),
            "graines": graines,
            "membres": membres,
        }

    inventaire["n_artefacts"] = len(inventaire["artefacts"])
    inventaire["n_runs_total"] = sum(a["n_runs"] for a in inventaire["artefacts"].values())
    inventaire["graines"] = sorted(membres_par_graine)
    dump_json(f"{PDAC}/artefacts_8125_r1b7_sha.json", inventaire)
    if inventaire["problemes"]:
        print("REFUS inventaire/identité :", inventaire["problemes"])
        return 2

    extraction_r1b7 = {
        "addendum_sha256": ADDENDUM_SHA,
        "run_github_completion": RUN_COMPLETION,
        "run_github_initial": RUN_INITIAL,
        "n_scores_github": len(scores_github),
        "artefacts": list(ATTENDUS),
        "graines": list(range(23311, 23326)),
        "methode": "extrait_depuis_json() de extract_8125.py, identité vérifiée par identite()",
        "scores": {k: scores_github[k] for k in sorted(scores_github)},
    }
    dump_json(f"{PDAC}/extraction_8125_github_r1b7.json", extraction_r1b7)

    # Concordance locale : extraction complète depuis les dossiers locaux,
    # avec la même fonction ; le fichier scores_8125_r1b7_local.json ne
    # contient que maxsep (mc=null), donc MC est relu à la source.
    scores_locaux_fournis = json.load(open(f"{PDAC}/scores_8125_r1b7_local.json"))
    lignes = {}
    problemes_concordance = []
    for s in range(23311, 23326):
        dossier = f"{PDAC}/results_fast_v62_8125_r1_gse62452_rot_cldn18_nul_s{s}"
        j = json.load(open(f"{dossier}/master_results.json"))
        problemes_concordance += ex.identite(j, 1, ex.ROTS["r1"], f"local s{s}")
        local = ex.extrait_depuis_json(j, full=False)
        github = scores_github[f"r1_s{s}"]
        fourni = scores_locaux_fournis[str(s)]["maxsep"]
        ecart_maxsep = github["maxsep"] - local["maxsep"]
        ecart_mc = github["mc"] - local["mc"]
        lignes[str(s)] = {
            "graine": s,
            "github": {"maxsep": github["maxsep"], "mc": github["mc"],
                       "maxsep_hex": github["maxsep"].hex(), "mc_hex": github["mc"].hex()},
            "local": {"maxsep": local["maxsep"], "mc": local["mc"],
                      "maxsep_hex": local["maxsep"].hex(), "mc_hex": local["mc"].hex()},
            "maxsep_local_fourni": fourni,
            "ecart_maxsep_github_moins_local": ecart_maxsep,
            "ecart_mc_github_moins_local": ecart_mc,
            "maxsep_bit_a_bit": github["maxsep"].hex() == local["maxsep"].hex(),
            "mc_bit_a_bit": github["mc"].hex() == local["mc"].hex(),
            "maxsep_local_conforme_au_fichier_fourni": local["maxsep"].hex() == float(fourni).hex(),
        }

    ecart_zero = (
        not problemes_concordance
        and all(v["maxsep_bit_a_bit"] and v["mc_bit_a_bit"]
                and v["maxsep_local_conforme_au_fichier_fourni"] for v in lignes.values())
    )
    concordance = {
        "addendum_sha256": ADDENDUM_SHA,
        "run_github_completion": RUN_COMPLETION,
        "graines": list(range(23311, 23326)),
        "methode": "maxsep et MC extraits par extrait_depuis_json() des deux côtés ; égalité bit à bit par float.hex()",
        "n_scores_compares": len(lignes),
        "n_maxsep_bit_a_bit": sum(1 for v in lignes.values() if v["maxsep_bit_a_bit"]),
        "n_mc_bit_a_bit": sum(1 for v in lignes.values() if v["mc_bit_a_bit"]),
        "ecart_absolu_max_maxsep": max(abs(v["ecart_maxsep_github_moins_local"]) for v in lignes.values()),
        "ecart_absolu_max_mc": max(abs(v["ecart_mc_github_moins_local"]) for v in lignes.values()),
        "problemes_identite": problemes_concordance,
        "ecart_zero": ecart_zero,
        "par_graine": lignes,
    }
    dump_json(f"{PDAC}/concordance_8125_r1b7.json", concordance)
    print(f"concordance : {'ÉCART 0' if ecart_zero else 'ÉCART NON NUL'} "
          f"(maxsep {concordance['n_maxsep_bit_a_bit']}/15, MC {concordance['n_mc_bit_a_bit']}/15)")
    if not ecart_zero:
        print("BLOCAGE : aucun merge dans extraction_8125_github.json")
        return 3

    # Reconditionnement de transport pour le vérificateur gelé : mêmes
    # octets .gz, mêmes chemins internes, nom historique b7.
    zip_combine = f"{PDAC}/nulls-8125-r1-b7.zip"
    with zipfile.ZipFile(zip_combine, "w", compression=zipfile.ZIP_DEFLATED) as z:
        for s in range(23311, 23326):
            nom = f"results_fast_gha_8125_r1_nul_s{s}/master_results.json.gz"
            info = zipfile.ZipInfo(nom, date_time=(2026, 12, 20, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(info, membres_par_graine[s])

    # Fusion dans l'extraction GitHub historique, après sauvegarde.
    ancien_path = f"{PDAC}/extraction_8125_github.json"
    sauvegarde_path = f"{PDAC}/extraction_8125_github_2385.json"
    if os.path.exists(sauvegarde_path):
        if sha256_file(sauvegarde_path) != sha256_file(ancien_path):
            # Ne pas écraser une sauvegarde différente : l'état courant doit
            # déjà être la fusion si la sauvegarde 2385 existe.
            courant = json.load(open(ancien_path))
            if courant.get("n_scores_github") != 2340:
                print("REFUS : sauvegarde 2385 existante différente et extraction courante non fusionnée")
                return 4
    else:
        shutil.copyfile(ancien_path, sauvegarde_path)

    fusion = json.load(open(ancien_path))
    if fusion.get("n_scores_github") == 2340 and all(k in fusion["scores"] for k in scores_github):
        print("extraction_8125_github.json déjà fusionnée (2 340 scores GitHub)")
    else:
        doublons = [k for k in scores_github if k in fusion["scores"]]
        if doublons:
            print("REFUS doublons avant fusion :", doublons)
            return 5
        fusion["scores"].update(scores_github)
        fusion["n_scores_github"] = len(fusion["scores"])
        fusion["artefact_manquant"] = None
        fusion["graines_manquantes"] = []
        fusion["run_github_completion_r1b7"] = RUN_COMPLETION
        fusion["artefacts_completion_r1b7"] = list(ATTENDUS)
        fusion["addendum_sha256"] = ADDENDUM_SHA
        fusion["note_comptage"] = ("2 340 scores GitHub (195×12) + 60 ancres locales = 2 400 nuls ; "
                                   "l'état antérieur comptait 2 325 scores GitHub et 2 385 nuls au total")
        dump_json(ancien_path, fusion)
        print(f"extraction_8125_github.json fusionnée : {fusion['n_scores_github']} scores GitHub")

    print(f"artefacts_8125_r1b7_sha.json, extraction_8125_github_r1b7.json, "
          f"concordance_8125_r1b7.json, nulls-8125-r1-b7.zip écrits")
    return 0


if __name__ == "__main__":
    sys.exit(main())
