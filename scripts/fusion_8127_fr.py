#!/usr/bin/env python3
"""Fusion FR §8.127 dans le livre blanc (21 déc. 2026, go Zackary 22h06).
Même mécanique que fusion_8124_8126_fr.py : section insérée avant §8.5,
marqueur « — Fin de la §8.127. — », ligne §7 n°133, ligne
« Complété le… » au résumé exécutif, clause « Niveaux de preuve »,
compte de lignes mis à jour. Le journal §10 local (entrée
post-publication §8.126 du 21 déc.) est déjà dans le fichier local
mais absent des PDF publiés v6.2-8.126 : il entre dans les PDF de
cette publication. Aucune nouvelle entrée journal ici (elle entre
après le rendu PDF, comme les précédentes)."""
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

assert sha(WB) == "b7653276a1ea9757cb2e8360e52de9eb87f137030aefe09106057434f9d8ae33", "SHA livre blanc FR inattendu"
assert sha(f"{RUNS}/section_8.127_cptac_loupes.md") == "f3f04c1e87a088e3009c770be128d78fc8256588b6101122e3e479b2b7fab654"
shutil.copy(WB, WB + ".bak-avant-fusion-8127-20261221")

txt = open(WB, encoding="utf-8").read()
lines = txt.split("\n")

# 1. Insertion de la section avant §8.5
idx85 = next(i for i, l in enumerate(lines) if l.startswith("### 8.5 Synthèse des 4 versions"))
# deux lignes blanches entre le marqueur §8.126 et §8.5 (héritage fusion
# précédente) : insertion après la première, structure reproduite à l'identique
assert lines[idx85 - 3].strip() == "— Fin de la §8.126. —", lines[idx85 - 3]
assert lines[idx85 - 2].strip() == "" and lines[idx85 - 1].strip() == ""

s = open(f"{RUNS}/section_8.127_cptac_loupes.md", encoding="utf-8").read().rstrip("\n")
assert s.startswith("### 8.127"), s[:60]
block = s + "\n\n— Fin de la §8.127. —\n"
txt = "\n".join(lines[:idx85 - 1] + block.split("\n") + lines[idx85 - 1:])

# 2. Ligne §7 n°133 après la ligne 132
anchor132 = "Détail au §8.126. |"
assert txt.count(anchor132) == 1
row133 = ("\n| 133 | 21 déc. 2026 | **CPTAC-3 sous les loupes CLDN18 et REG4 (§8.127)** "
    "(go de Zackary « Gèle et lance §8.127 », 21 déc. 2026 19h02 ; protocole gelé SHA `763f7a83…` avant tout run ; "
    "2 rotations sur la 21e paire CPTAC-3 (161 cas), cible PGC : r0 CLDN18 primaire graines 27001–27200, "
    "r1 REG4 couple graines 27201–27400, 200 nuls par rotation, 402 runs ; run GitHub 50932044059, 79/79 jobs "
    "(porte d'équivalence franchie, blocs de 5), ancre locale 12/12) : **2 SOLIDE / 2** — r0 CLDN18 réel 0,3225, "
    "médiane des nuls 0,1818, p95 0,2348, 194/200 nuls sous le plancher (97,0 %), rang 201/201 ; r1 REG4 réel 0,3507, "
    "médiane 0,1760, p95 0,2244, 200/200 sous le plancher, rang 201/201 ; comparaison KRAS réutilisée (§8.126, aucun "
    "re-run) : réel 0,1832, rang 117/201, 0/200, NON ; écarts réel−médiane +0,006 (KRAS) → +0,141 (CLDN18) → +0,175 "
    "(REG4) ; seuils tardifs (86,75 % et 87,95 %) ; bloc mucus positif, MUC16 négatif ; CLDN18–REG4 corrélés +0,57 "
    "(2 SOLIDE non indépendants, nommé) ; discordances nommées (MC secondaire 16/200 et 9/200, falsification r0 non "
    "significative) ; extraction 402 scores vérifiée écart 0. Lecture gelée appliquée mot pour mot : le NON §8.126 "
    "était une propriété de la loupe KRAS (descriptif) ; il ne reste qu'une paire NON robuste aux trois loupes, "
    "GDC_ORGANOID. Registre ordinaire inchangé par construction : **8 SOLIDES / 21 paires jugées**. Détail au §8.127. |")
txt = txt.replace(anchor132, anchor132 + row133, 1)

# 3. Ligne « Complété le… » du résumé exécutif
anchor_exec = "registre 8 SOLIDES / 21 paires jugées).\n"
assert txt.count(anchor_exec) == 1, txt.count(anchor_exec)
txt = txt.replace(anchor_exec, anchor_exec +
    "Complété le 21 déc. 2026 avec le verdict §8.127 (CPTAC-3 sous les loupes CLDN18 et REG4 : 2 SOLIDE / 2, "
    "rangs 201/201 — le NON §8.126 sous KRAS était une propriété de la loupe KRAS, lecture descriptive gelée ; "
    "GDC_ORGANOID reste la seule paire NON robuste aux trois loupes ; registre inchangé 8 SOLIDES / 21 paires jugées).\n", 1)

# 4. Bullet « Niveaux de preuve » : clause §8.127 après la clause §8.126
old = "21e paire CPTAC-3 (§8.126) : NON à 200 nuls (réel 0,1832, rang 117/201, 0/200 sous le plancher) — registre 8 SOLIDES / 21 paires jugées."
assert txt.count(old) == 1
txt = txt.replace(old, old[:-1] +
    " ; CPTAC-3 sous les loupes CLDN18 et REG4 (§8.127) : 2 SOLIDE / 2 (réels 0,3225 et 0,3507, rangs 201/201, "
    "194/200 et 200/200 nuls sous le plancher) — le NON §8.126 était une propriété de la loupe KRAS (lecture "
    "descriptive gelée), GDC_ORGANOID seule paire NON robuste aux trois loupes, registre inchangé 8 SOLIDES / 21 paires jugées.", 1)

# 5. Compte de lignes (auto-référent : itérer jusqu'à stabilité)
for _ in range(5):
    n = txt.count("\n") + 1
    txt2 = re.sub(r"Livre blanc : `livre-blanc-pdac-v6\.md`, [\d ]+ lignes \(version §8\.12[0-9], [^)]+\)",
                  f"Livre blanc : `livre-blanc-pdac-v6.md`, {n:,} lignes (version §8.127, 21 déc. 2026)".replace(",", " "), txt, count=1)
    if txt2 == txt:
        break
    txt = txt2

open(WB, "w", encoding="utf-8").write(txt)
print("lignes:", txt.count("\n") + 1)
print("SHA:", sha(WB))
