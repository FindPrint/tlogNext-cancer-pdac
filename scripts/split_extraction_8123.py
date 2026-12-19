#!/usr/bin/env python3
"""Scinde extraction_8123.json (6,06 Mo > limite de poussée ~4 Mo) en deux
fichiers par moitié de rotations, sans perte : métadonnées communes + 6 rotations chacun.
Vérifie que la réunion des deux parties redonne l'original à l'identique
(égalité d'objets JSON). L'original reste intact ; il part en Release.
Adaptation de split_extraction_8122.py."""
import json, hashlib
from pathlib import Path

RUNS = Path("/home/hatch/workspace/runs/pdac-v6")
orig = json.loads((RUNS / "extraction_8123.json").read_text(encoding="utf-8"))
meta_keys = [k for k in orig if k != "rotations"]

parts = {}
for label, rkeys in (("r0-r5", [f"r{i}" for i in range(0, 6)]),
                     ("r6-r11", [f"r{i}" for i in range(6, 12)])):
    part = {k: orig[k] for k in meta_keys}
    part["partie"] = (f"Scission de publication de extraction_8123.json par moitié de "
                      f"rotations (limite de poussée ~4 Mo) : rotations {rkeys[0]}–{rkeys[-1]}. "
                      f"La réunion des deux parties redonne extraction_8123.json à "
                      f"l'identique (vérifié par split_extraction_8123.py) ; l'original "
                      f"complet est joint à la Release v6.2-8.123.")
    part["rotations"] = {k: orig["rotations"][k] for k in rkeys}
    parts[label] = part

# Vérification sans perte : réunion == original (hors clé "partie" ajoutée)
rebuilt = {k: orig[k] for k in meta_keys}
rebuilt["rotations"] = {}
for part in parts.values():
    rebuilt["rotations"].update(part["rotations"])
assert rebuilt == orig, "ÉCART : la réunion des parties diffère de l'original"

for label, part in parts.items():
    out = RUNS / f"extraction_8123_{label}.json"
    out.write_text(json.dumps(part, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    data = out.read_bytes()
    print(out.name, len(data), "octets, SHA", hashlib.sha256(data).hexdigest())
print("SCISSION OK — réunion identique à l'original, écart 0")
