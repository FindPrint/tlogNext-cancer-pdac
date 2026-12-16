#!/usr/bin/env python3
"""Vérification indépendante §8.121 : les valeurs reprises de §8.114
doivent être identiques (écart 0) dans section_8.114 et section_8.121.

Lit les deux fichiers sur disque, extrait les valeurs de référence
par motifs, et compare. Écrit extraction_8121.json. Aucune valeur
n'est inventée : si un motif est absent d'un côté, écart nommé.
"""
import json
import re
import hashlib
from pathlib import Path

BASE = Path(__file__).resolve().parent
F114 = BASE / "section_8.114_mtap_prmt5.md"
F121 = BASE / "section_8.121_veille_vopimetostat.md"

t114 = F114.read_text(encoding="utf-8")
t121 = F121.read_text(encoding="utf-8")

# (nom, motif §8.114, motif §8.121, valeur attendue commune)
CHECKS = [
    ("ORR_pct", r"ORR 82 %", r"ORR 82 %"),
    ("ORR_num_den", r"18/22", r"18/22"),
    ("DCR", r"DCR 100 %", r"DCR 100 %"),
    ("PFS_9mois", r"PFS 9 mois 88 %", r"PFS à 9 mois 88 %"),
    ("coupure", r"20 août 2026", r"20 août\s+2026"),
    ("phase3_1H2027", r"1er semestre 2027", r"1er\s+semestre 2027"),
    ("mountaintap_maj", r"25 nov\. 2026", r"25 novembre 2026"),
    ("italie_decision", r"3 déc", r"3 déc"),
    ("italie_effective", r"5 déc\. 2026", r"5 déc\."),
    ("canada_non_soumis", r"Canada toujours non soumis", r"pas soumis à Santé Canada"),
    ("NCT07897734", r"NCT07897734", r"NCT07897734"),
    ("NCT07492680", r"NCT07492680", r"NCT07492680"),
    ("aucun_remede", r"Aucun remède démontré", r"Aucun remède démontré"),
]

results = []
all_ok = True
for name, p114, p121 in CHECKS:
    in114 = re.search(p114, t114) is not None
    in121 = re.search(p121, t121) is not None
    ok = in114 and in121
    all_ok = all_ok and ok
    results.append({"check": name, "in_8114": in114, "in_8121": in121, "ok": ok})

# Contrôles de cohérence arithmétique des fractions citées en §8.121
arith = []
for num, den, pct in [(18, 22, 82), (49, 500, 9.8), (62, 500, 12.4), (28, 500, 5.6)]:
    computed = round(100 * num / den, 1)
    ok = abs(computed - pct) <= 0.5 if pct == 82 else computed == pct
    arith.append({"num": num, "den": den, "pct_cite": pct,
                  "pct_calcule": computed, "ok": ok})
    all_ok = all_ok and ok

out = {
    "section_8114_sha256": hashlib.sha256(F114.read_bytes()).hexdigest(),
    "section_8121_sha256": hashlib.sha256(F121.read_bytes()).hexdigest(),
    "checks": results,
    "arithmetique": arith,
    "ecart_0": all_ok,
}
(BASE / "extraction_8121.json").write_text(
    json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
print(json.dumps(out, indent=2, ensure_ascii=False))
print("ECART 0" if all_ok else "ECART NON NUL — voir checks")
