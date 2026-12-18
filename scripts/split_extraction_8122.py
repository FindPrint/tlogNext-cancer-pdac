#!/usr/bin/env python3
"""Scinde extraction_8122.json (9,79 Mo > limite de poussée ~4 Mo) en deux
fichiers par paire, sans perte : métadonnées communes + 12 rotations chacun.
Vérifie que la réunion des deux parties redonne l'original à l'identique
(égalité d'objets JSON). L'original reste intact ; il part en Release."""
import json, hashlib
from pathlib import Path

RUNS = Path("/home/hatch/workspace/runs/pdac-v6")
orig = json.loads((RUNS / "extraction_8122.json").read_text(encoding="utf-8"))
meta_keys = [k for k in orig if k != "rotations"]

parts = {}
for pair, rkeys in (("gse181273", [f"r{i}" for i in range(0, 12)]),
                    ("gse184585", [f"r{i}" for i in range(12, 24)])):
    part = {k: orig[k] for k in meta_keys}
    part["partie"] = (f"Scission de publication de extraction_8122.json par paire "
                      f"(limite de poussée ~4 Mo) : rotations {rkeys[0]}–{rkeys[-1]}, "
                      f"paire {pair}. La réunion des deux parties redonne "
                      f"extraction_8122.json à l'identique (vérifié par "
                      f"split_extraction_8122.py) ; l'original complet est joint "
                      f"à la Release v6.2-8.122.")
    part["rotations"] = {k: orig["rotations"][k] for k in rkeys}
    assert all(v["paire"] == pair for v in part["rotations"].values())
    parts[pair] = part

# Vérification sans perte : réunion == original (hors clé "partie" ajoutée)
rebuilt = {k: orig[k] for k in meta_keys}
rebuilt["rotations"] = {}
for part in parts.values():
    rebuilt["rotations"].update(part["rotations"])
assert rebuilt == orig, "ÉCART : la réunion des parties diffère de l'original"

for pair, part in parts.items():
    out = RUNS / f"extraction_8122_{pair}.json"
    out.write_text(json.dumps(part, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    data = out.read_bytes()
    print(out.name, len(data), "octets, SHA", hashlib.sha256(data).hexdigest())
print("SCISSION OK — réunion identique à l'original, écart 0")
