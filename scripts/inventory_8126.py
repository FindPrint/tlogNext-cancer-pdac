#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Inventaire des artefacts §8.126 — run GitHub 50515581690.

Protocole gelé : PROTOCOL_8126_21e_paire.md
(SHA-256 7aefe09551ccbf7e48483f0c6c8ded952816a1374bec8e9f3b741bc1b5687ec1).
19 artefacts nulls-8126-b0..b18 téléchargés dans
~/workspace/browser_downloads/sess-2015556366/ (noms préfixés par
l'horodatage de téléchargement). Pour chaque zip : SHA-256, taille,
graines contenues (entrées results_fast_gha_8126_nul_s<graine>/
master_results.json.gz). Vérifie la couverture 26011–26200 (190 nuls,
0 manquant, 0 doublon). Sortie : artefacts_8126_sha.json.
Usage : python3 inventory_8126.py
"""
import glob
import hashlib
import json
import os
import re
import sys
import zipfile

DL = "/home/hatch/workspace/browser_downloads/sess-2015556366"
PDAC = "/home/hatch/workspace/runs/pdac-v6"
RUN = "50515581690"


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    files = sorted(glob.glob(f"{DL}/*-nulls-8126-b*.zip"))
    artefacts = {}
    toutes_graines = []
    for path in files:
        m = re.search(r"-nulls-8126-b(\d+)\.zip$", path)
        bloc = int(m.group(1))
        z = zipfile.ZipFile(path)
        graines = []
        entrees = []
        for n in z.namelist():
            mm = re.match(r"results_fast_gha_8126_nul_s(\d+)/master_results\.json\.gz$", n)
            if mm:
                graines.append(int(mm.group(1)))
            entrees.append(n)
        graines.sort()
        toutes_graines += graines
        artefacts[f"b{bloc}"] = {
            "bloc": bloc,
            "fichier_telecharge": os.path.basename(path),
            "chemin": path,
            "taille_octets": os.path.getsize(path),
            "sha256": sha256(path),
            "n_entrees": len(entrees),
            "graines": graines,
            "graines_attendues": list(range(26011 + 10 * bloc, 26021 + 10 * bloc)),
        }
        print(f"b{bloc}: {len(graines)} graines {graines[0]}-{graines[-1]} "
              f"sha {artefacts[f'b{bloc}']['sha256'][:12]}…")

    attendues = list(range(26011, 26201))
    manquantes = [s for s in attendues if s not in toutes_graines]
    doublons = sorted({s for s in toutes_graines if toutes_graines.count(s) > 1})
    hors = [s for s in toutes_graines if s not in attendues]
    couverture_ok = (len(artefacts) == 19 and not manquantes and not doublons and not hors)
    out = {
        "run_github": RUN,
        "url": f"https://github.com/FindPrint/tlogNext-cancer-pdac/actions/runs/{RUN}",
        "protocole_sha256": "7aefe09551ccbf7e48483f0c6c8ded952816a1374bec8e9f3b741bc1b5687ec1",
        "dossier_telechargements": DL,
        "n_artefacts": len(artefacts),
        "n_artefacts_attendus": 19,
        "graines_couvertes": sorted(toutes_graines),
        "n_graines": len(toutes_graines),
        "graines_manquantes": manquantes,
        "graines_doublons": doublons,
        "graines_hors_plage": hors,
        "couverture_ok": couverture_ok,
        "artefacts": artefacts,
    }
    with open(f"{PDAC}/artefacts_8126_sha.json", "w") as f:
        json.dump(out, f, indent=2, ensure_ascii=False)
    print(f"couverture 26011-26200 : {len(toutes_graines)}/190, manquantes={manquantes}, "
          f"doublons={doublons}, hors={hors} -> {'OK' if couverture_ok else 'ÉCHEC'}")
    return 0 if couverture_ok else 2


if __name__ == "__main__":
    sys.exit(main())
