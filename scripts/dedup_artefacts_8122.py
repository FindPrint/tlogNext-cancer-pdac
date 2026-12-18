#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""§8.122 — déduplication des zips d'artefacts par nom d'artefact + SHA consignés.

326 fichiers zip dans sess-1874117562 (312 du premier téléchargement dont
14 doublons, + 14 re-téléchargés r2-b0 et r3-b0..b12). Nom d'artefact =
suffixe « nulls-8122-r<R>-b<B> » du nom de fichier. Attendu : 312 artefacts
uniques (24 rotations × 13 blocs), doublons SHA-identiques.
Sortie : artefacts_8122_sha.json (manifeste) + rapport console.
Exit 0 si 312 uniques et doublons identiques, exit 3 sinon.
"""
import hashlib
import json
import os
import re
import sys

DL = "/home/hatch/workspace/browser_downloads/sess-1874117562"
PDAC = "/home/hatch/workspace/runs/pdac-v6"
pat = re.compile(r"(nulls-8122-r\d+-b\d+)\.zip$")

by_art = {}
for fn in sorted(os.listdir(DL)):
    m = pat.search(fn)
    if not m:
        print("NOM NON RECONNU :", fn)
        sys.exit(3)
    by_art.setdefault(m.group(1), []).append(fn)

attendus = {f"nulls-8122-r{r}-b{b}" for r in range(24) for b in range(13)}
print(f"fichiers zip : {sum(len(v) for v in by_art.values())}")
print(f"artefacts uniques : {len(by_art)} (attendus 312)")
manquants = attendus - set(by_art)
extra = set(by_art) - attendus
print("artefacts manquants :", sorted(manquants) or "aucun")
print("artefacts inattendus :", sorted(extra) or "aucun")

manifeste = {}
doublons = []
for art in sorted(by_art):
    entrees = []
    for fn in by_art[art]:
        p = os.path.join(DL, fn)
        h = hashlib.sha256()
        with open(p, "rb") as f:
            for bloc in iter(lambda: f.read(1 << 20), b""):
                h.update(bloc)
        entrees.append({"fichier": fn, "octets": os.path.getsize(p),
                        "sha256": h.hexdigest()})
    shas = {e["sha256"] for e in entrees}
    manifeste[art] = {"n_fichiers": len(entrees),
                      "sha256": entrees[0]["sha256"],
                      "octets": entrees[0]["octets"],
                      "fichiers": [e["fichier"] for e in entrees],
                      "doublons_identiques": len(shas) == 1}
    if len(entrees) > 1:
        doublons.append((art, len(entrees), len(shas) == 1))

print(f"artefacts avec doublons : {len(doublons)}")
for art, n, ident in doublons:
    print(f"  {art} : {n} fichiers, SHA identiques = {ident}")

ok = (len(by_art) == 312 and not manquants and not extra
      and all(d[2] for d in doublons))
json.dump({"run_github": "49932351513",
           "dossier": DL,
           "n_fichiers_zip": sum(len(v) for v in by_art.values()),
           "n_artefacts_uniques": len(by_art),
           "n_artefacts_avec_doublons": len(doublons),
           "doublons_tous_identiques": all(d[2] for d in doublons),
           "artefacts": manifeste},
          open(f"{PDAC}/artefacts_8122_sha.json", "w"), indent=2, ensure_ascii=False)
print("artefacts_8122_sha.json écrit")
print("DEDUP :", "OK 312 uniques" if ok else "PROBLEME")
sys.exit(0 if ok else 3)
