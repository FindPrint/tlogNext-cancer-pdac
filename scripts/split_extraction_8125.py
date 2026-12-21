#!/usr/bin/env python3
"""Scinde extraction_8125.json (2 412 scores, 4 940 550 octets) en deux
moitiés r0–r5 / r6–r11 pour la limite de poussée ~4 Mo (précédent
§8.123 : split_extraction_8123.py). L'original part en Release.
Chaque moitié garde l'en-tête complet + ses 6 rotations + le champ
`partie` ; la réunion des deux moitiés restitue l'original."""
import json, hashlib

SRC = "/home/hatch/workspace/runs/pdac-v6/extraction_8125.json"
e = json.load(open(SRC, encoding="utf-8"))
assert e["n_scores"] == 2412
head = {k: v for k, v in e.items() if k != "rotations"}
for name, keys in (("r0-r5", [f"r{i}" for i in range(6)]),
                   ("r6-r11", [f"r{i}" for i in range(6, 12)])):
    part = dict(head)
    part["partie"] = name
    part["rotations"] = {k: e["rotations"][k] for k in keys}
    path = f"/home/hatch/workspace/runs/pdac-v6/extraction_8125_{name}.json"
    with open(path, "w", encoding="utf-8") as f:
        json.dump(part, f, ensure_ascii=False, indent=1)
    data = open(path, "rb").read()
    print(name, len(data), hashlib.sha256(data).hexdigest())
# contrôle de réunion
a = json.load(open("/home/hatch/workspace/runs/pdac-v6/extraction_8125_r0-r5.json", encoding="utf-8"))
b = json.load(open("/home/hatch/workspace/runs/pdac-v6/extraction_8125_r6-r11.json", encoding="utf-8"))
assert {**a["rotations"], **b["rotations"]} == e["rotations"]
print("réunion des moitiés = original : OK")
