#!/usr/bin/env python3
"""Fusion FR §8.128+§8.129 (22 déc. 2026, go Zackary 10h52).
Même mécanique que fusion_8127_fr.py : sections insérées avant §8.5
dans l'ordre 8.128 < 8.129, marqueurs de fin, lignes §7 n°134-135,
ligne « Complété le… » résumé exécutif, compte de lignes à jour.
Journal §10 entrée §8.127 déjà ajoutée localement (entre ici)."""
import hashlib, re, shutil

GOAL = "/home/hatch/workspace/goals/pdac-pseudo-time-validation-tlog28-cancer-project/files"
RUNS = "/home/hatch/workspace/runs/pdac-v6"
WB = f"{GOAL}/livre-blanc-pdac-v6.md"

def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()

assert sha(WB) == "323360a47874cab1fec029bcdf4abe37db5e6cc8592265152dc087e828567dea", sha(WB)
assert sha(f"{RUNS}/section_8.128_synthese.md") == "4f195f127f393b0960f9bfb029d0b821daf1b0b0a570249aa9a0cd236255fdac"
assert sha(f"{RUNS}/section_8.129_gdc_profondeur.md") == "efbf82c3ca3c85e3bcbef5209b0e495be9556b562e016b859fa347bf3f2491ec"
shutil.copy(WB, WB + ".bak-avant-fusion-8129-20261222")

txt = open(WB, encoding="utf-8").read()
lines = txt.split("\n")
idx85 = next(i for i, l in enumerate(lines) if l.startswith("### 8.5 Synthèse des 4 versions"))
assert lines[idx85 - 3].strip() == "— Fin de la §8.127. —", lines[idx85 - 3]
assert lines[idx85 - 2].strip() == "" and lines[idx85 - 1].strip() == ""

s128 = open(f"{RUNS}/section_8.128_synthese.md", encoding="utf-8").read().rstrip("\n")
s129 = open(f"{RUNS}/section_8.129_gdc_profondeur.md", encoding="utf-8").read().rstrip("\n")
assert s128.startswith("### 8.128") and s129.startswith("### 8.129")
block = s128 + "\n\n— Fin de la §8.128. —\n\n" + s129 + "\n\n— Fin de la §8.129. —\n"
txt = "\n".join(lines[:idx85 - 1] + block.split("\n") + lines[idx85 - 1:])

anchor133 = "Détail au §8.127. |"
assert txt.count(anchor133) == 1
row134 = ("\n| 134 | 22 déc. 2026 | **Synthèse d'ensemble (§8.128)** (choix de Zackary 22 déc. 2026 06h09 ; "
    "aucun run nouveau : relecture vérifiée des 21 paires sous KRAS, CLDN18, REG4 et nuls stratifiés, chaque cellule "
    "contrôlée contre sa section source, « non testé » nommé là où non testé ; rédigée avant le verdict §8.129 puis "
    "mise à jour le 22 déc. avec ce verdict, correction datée en tête de section) : registre **8 SOLIDES / 6 FRAGILES / "
    "7 NON** sous KRAS ; CLDN18 SOLIDE partout où testé sauf GDC_ORGANOID (NON) et PARP (FRAGILE) ; après §8.129, plus "
    "aucune paire NON sous toutes les loupes testées ; le seuil ne sépare pas la réponse thérapeutique mesurée (§8.112, "
    "non retesté) ; aucun remède démontré par le pipeline, positifs cliniques attribués à la littérature. Détail au §8.128. |")
row135 = ("\n| 135 | 22 déc. 2026 | **GDC_ORGANOID en profondeur, les 10 loupes restantes (§8.129)** (go de Zackary "
    "22 déc. 2026 06h09 ; protocole gelé SHA `e437d9b0…` avant tout run ; 10 rotations complétant les 12 loupes sur "
    "44 organoïdes, 200 nuls par rotation, 2 010 runs ; run GitHub 51043557171, 391/391 jobs, ancre locale 60/60, "
    "artefacts 390/390) : **1 SOLIDE / 2 FRAGILE / 7 NON** — MUC17 SOLIDE (réel 0,3474, médiane des nuls 0,1997, "
    "p95 0,2705, 194/200 sous le plancher, rang 201/201, MC 1/200), MUCL3 FRAGILE (0,3353, rang 200/201, 181/200), "
    "MUC16 FRAGILE (0,3001, rang 191/201, 144/200), NON : PGC, MUC2, CEACAM5, CLCA1, GSTM1, KRT20, CR2 ; 12 loupes "
    "au total 1 SOLIDE / 2 FRAGILE / 9 NON ; extraction 2 010 scores vérifiée écart 0. Lecture gelée appliquée mot "
    "pour mot : la structure existe sous une autre loupe, GDC_ORGANOID rejoint les paires basculées, la question devient "
    "quelle loupe porte le pas ; multiplicité nommée (1 SOLIDE parmi 12 loupes), organoïdes ≠ patients. Registre "
    "ordinaire inchangé par construction : **8 SOLIDES / 21 paires jugées**. Détail au §8.129. |")
txt = txt.replace(anchor133, anchor133 + row134 + row135, 1)

anchor_exec = "GDC_ORGANOID reste la seule paire NON robuste aux trois loupes ; registre inchangé 8 SOLIDES / 21 paires jugées).\n"
assert txt.count(anchor_exec) == 1
txt = txt.replace(anchor_exec, anchor_exec +
    "Complété le 22 déc. 2026 avec la synthèse d'ensemble §8.128 et le verdict §8.129 (GDC_ORGANOID sous les 10 loupes "
    "restantes : MUC17 SOLIDE rang 201/201, MUCL3 et MUC16 FRAGILE, 7 NON — GDC rejoint les paires basculées selon la "
    "lecture gelée, plus aucune paire NON sous toutes les loupes testées ; registre inchangé 8 SOLIDES / 21 paires jugées).\n", 1)

for _ in range(5):
    n = txt.count("\n") + 1
    txt2 = re.sub(r"Livre blanc : `livre-blanc-pdac-v6\.md`\s+[\d ]+ lignes \(version §8\.12[0-9]\s+[^)]+\)",
                  f"Livre blanc : `livre-blanc-pdac-v6.md`  {n:,} lignes (version §8.129  22 déc. 2026)".replace(",", " "), txt, count=1)
    if txt2 == txt:
        break
    txt = txt2

open(WB, "w", encoding="utf-8").write(txt)
print("lignes:", txt.count("\n") + 1)
print("SHA:", sha(WB))
