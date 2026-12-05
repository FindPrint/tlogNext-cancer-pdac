#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Déballage des 38 artefacts GitHub §8.113 (run 47556301264,
FindPrint/tlogNext-cancer-pdac) téléchargés par navigateur dans
~/workspace/browser_downloads/ (sous-dossiers de session inclus).

Chaque artefact nulls-8113-<A|B>-s<first>-s<last>.zip contient
results_fast_gha_8113_gse313117_nul<A|B>_s<graine>/master_results.json.gz
(10 graines). Décompresse vers lot_8113/<même dossier>/master_results.json.
Refuse d'écraser un master_results.json existant différent ; vérifie
380/380 GitHub + 20/20 ancre locale, liste les manquants.
"""
import glob
import gzip
import hashlib
import os
import sys
import zipfile

PDAC = "/home/hatch/workspace/runs/pdac-v6"
LOT = PDAC + "/lot_8113"
DL = "/home/hatch/workspace/browser_downloads"

EXPECTED = {}
for variant, start in (("A", 11201), ("B", 11401)):
    for block in range(19):
        first = start + block * 10
        EXPECTED[f"nulls-8113-{variant}-s{first}-s{first + 9}"] = (variant, first)


def main():
    zips = {}
    for path in glob.glob(DL + "/**/*.zip", recursive=True):
        name = os.path.splitext(os.path.basename(path))[0]
        # Préfixe navigateur "browser-download-<horodatage>-<n>-" et
        # suffixe éventuel " (1)" : ne garder que nulls-8113-...
        idx = name.find("nulls-8113-")
        base = name[idx:].split(" (")[0] if idx >= 0 else name
        if base in EXPECTED:
            zips.setdefault(base, []).append(path)
    manquants = [n for n in EXPECTED if n not in zips]
    print(f"Artefacts trouvés : {len(zips)}/38")
    if manquants:
        print("MANQUANTS :", ", ".join(sorted(manquants)))
        return 2

    extraits = 0
    for name, (variant, first) in sorted(EXPECTED.items()):
        path = sorted(zips[name], key=os.path.getmtime)[-1]
        with zipfile.ZipFile(path) as z:
            members = [m for m in z.namelist() if m.endswith("master_results.json.gz")]
            if len(members) != 10:
                print(f"REFUS {name} : {len(members)} master_results.json.gz (10 attendus)")
                return 2
            for member in members:
                parts = member.split("/")
                dossier = parts[-2]
                attendu_prefix = f"results_fast_gha_8113_gse313117_nul{variant}_s"
                if not dossier.startswith(attendu_prefix):
                    print(f"REFUS {name} : dossier inattendu {dossier}")
                    return 2
                seed = int(dossier[len(attendu_prefix):])
                if not (first <= seed <= first + 9):
                    print(f"REFUS {name} : graine {seed} hors bloc")
                    return 2
                data = gzip.decompress(z.read(member))
                dest_dir = f"{LOT}/{dossier}"
                dest = f"{dest_dir}/master_results.json"
                if os.path.isfile(dest):
                    old = open(dest, "rb").read()
                    if hashlib.sha256(old).hexdigest() != hashlib.sha256(data).hexdigest():
                        print(f"REFUS : {dest} existe et diffère, pas d'écrasement")
                        return 2
                    continue
                os.makedirs(dest_dir, exist_ok=True)
                with open(dest, "wb") as f:
                    f.write(data)
                extraits += 1
    print(f"master_results.json GitHub extraits (nouveaux) : {extraits}")

    gh = sum(1 for v, s in (("A", range(11201, 11391)), ("B", range(11401, 11591)))
             for seed in s
             if os.path.isfile(f"{LOT}/results_fast_gha_8113_gse313117_nul{v}_s{seed}/master_results.json"))
    loc = sum(1 for v, s in (("A", range(11391, 11401)), ("B", range(11591, 11601)))
              for seed in s
              if os.path.isfile(f"{LOT}/results_fast_8113_gse313117_nul{v}_s{seed}/master_results.json"))
    print(f"Vérification : GitHub {gh}/380, ancre locale {loc}/20")
    return 0 if (gh == 380 and loc == 20) else 2


if __name__ == "__main__":
    sys.exit(main())
