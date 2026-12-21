#!/usr/bin/env python3
"""Fusion FR §8.124–§8.126 dans le livre blanc (21 déc. 2026).
Mécanique des fusions précédentes : sections insérées avant §8.5,
marqueur « — Fin de la §X. — » après chaque section, lignes §7
130/131/132, ligne « Complété le… » au résumé exécutif, compte de
lignes mis à jour, bullet « Niveaux de preuve » complété.
Aucune entrée journal §10 (elle entre après le rendu PDF)."""
import hashlib, shutil, sys

GOAL = "/home/hatch/workspace/goals/pdac-pseudo-time-validation-tlog28-cancer-project/files"
RUNS = "/home/hatch/workspace/runs/pdac-v6"
WB = f"{GOAL}/livre-blanc-pdac-v6.md"

def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()

assert sha(WB) == "f29f908ae319a56f0c8ea74a3937b195d5f6982ee8e04e231aa0ba27cf8a75a4", "SHA livre blanc FR inattendu"
shutil.copy(WB, WB + ".bak-avant-fusion-8124-8126-20261221")

txt = open(WB, encoding="utf-8").read()
lines = txt.split("\n")

# 1. Insertion des sections avant §8.5
idx85 = next(i for i, l in enumerate(lines) if l.startswith("### 8.5 Synthèse des 4 versions"))
assert lines[idx85 - 2].strip() == "— Fin de la §8.123. —", lines[idx85 - 2]

def section_block(path, num):
    s = open(path, encoding="utf-8").read().rstrip("\n")
    assert s.startswith(f"### 8.{num}"), s[:60]
    return s + f"\n\n— Fin de la §8.{num}. —\n"

blocks = [
    section_block(f"{RUNS}/section_8.124_cldn18_stratifie.md", 124),
    section_block(f"{RUNS}/section_8.125_rotations_non.md", 125),
    section_block(f"{RUNS}/section_8.126_21e_paire.md", 126),
]
insert = "\n".join(blocks) + "\n"
new_lines = lines[:idx85] + insert.split("\n") + lines[idx85:]
txt = "\n".join(new_lines)

# 2. Lignes §7 130/131/132 après la ligne 129
row129_anchor = "Détail au §8.123. |"
assert txt.count(row129_anchor) == 1
rows = (
    "\n| 130 | 19 déc. 2026 | **CLDN18 sous nul stratifié par sous-type (§8.124)** (go de Zackary « Fait les 3 », 19 déc. 2026 11h16 ; protocole gelé SHA `742432b0…` avant tout run ; 3 rotations CLDN18 × 200 nuls stratifiés par sous-type extérieur (Moffitt TCGA_v4 85/65/28, Bailey ICGC 19/19/18/14, PurIST tempus GSE313117 57/22), graines 22001–22603 ; run GitHub 50515477752, 40/40 jobs ; réels locaux conformes 3/3 aux réels §8.123) : **3 SOLIDE-stratifié / 3** — 200/200 nuls sous le plancher et rang 201/201 partout (réels 0,8709 / 0,6334 / 0,4957) ; les pools stratifiés sont plus durs que les pools ordinaires §8.123 (médianes 0,3206/0,3311/0,2581 contre 0,1817/0,2526/0,2420) et le nul stratifié maximal reste sous le réel partout ; ICGC diverge entre loupes (KRAS FRAGILE-stratifié §8.106, CLDN18 SOLIDE-stratifié) ; discordances MC nommées (r0 19/200, r2 27/200) ; extraction 603 scores vérifiée écart 0. La lecture §8.123 survit à sa falsification désignée : la structure sous ordre CLDN18 existe au-delà de la composition en sous-types. Registre ordinaire inchangé. Détail au §8.124. |"
    "\n| 131 | 19–20 déc. 2026 | **Rotations CLDN18+REG4 sur les 6 paires NON (§8.125)** (go « Fait les 3 », 19 déc. 11h16 ; protocole gelé SHA `8bc4816c…` ; 12 rotations = 6 paires NON × 2 contrôles (CLDN18 r0–r5, REG4 r6–r11), cible PGC, 2 412 runs graines 23001–25412 ; run GitHub 50515535693 : job `nulls-a (1, 7)` annulé deux fois au timeout 180 min (essais 1 et 2), complété par l'addendum gelé du 20 déc. (SHA `d39d581a…`, décision Zackary 11h53 : production locale + blocs GitHub de 5, run 50653492464 succès, concordance bit à bit 15/15 écart 0)) : **10 SOLIDE / 0 FRAGILE / 2 NON** — 5 des 6 paires NON sous KRAS deviennent SOLIDE sous CLDN18 et REG4 (GSE71729, GSE62452, GSE21501, GSE194249, GSE205154) : leur NON était une propriété de la loupe KRAS (lecture gelée, descriptive) ; GDC_ORGANOID reste NON robuste sous les trois loupes (38,0 % et 40,5 % sous le plancher) ; r1 GSE62452/CLDN18 SOLIDE (réel 0,5094, 200/200, rang 201/201) ; extraction 2 412 scores vérifiée écart 0. Registre ordinaire inchangé par construction : **8 SOLIDES / 21 paires** (avec §8.126). Détail au §8.125. |"
    "\n| 132 | 19 déc. 2026 | **21e paire — CPTAC-3 PDAC (§8.126)** (go « Fait les 3 », 19 déc. 11h16 ; cohorte choisie avant tout run par la hiérarchie gelée §8.109 : CPTAC-3 PDAC RNA-seq GDC, 161 tumeurs primaires, Cao et al. Cell 2021 ; protocole gelé SHA `7aefe095…` ; porte locale 10 nuls puis jugement 200 nuls graines 26011–26210, run GitHub 50515581690 20/20) : **NON** — porte NON (réel 0,1832, rang 6/11), jugement NON (médiane 0,1769, p95 0,2211, 0/200 sous le plancher, rang 117/201) ; MC ne sépare pas non plus (87/200) ; extraction 212 scores vérifiée écart 0. Registre : **8 SOLIDES / 21 paires jugées**. Détail au §8.126. |"
)
txt = txt.replace(row129_anchor, row129_anchor + rows, 1)

# 3. Ligne « Complété le… » du résumé exécutif
anchor_exec = "CLDN18 porte la structure en général ; registre ordinaire inchangé 8/20).\n"
assert txt.count(anchor_exec) == 1, txt.count(anchor_exec)
txt = txt.replace(anchor_exec, anchor_exec +
    "Complété le 19 déc. 2026 avec les verdicts §8.124–§8.126 (CLDN18 sous nul stratifié par sous-type : 3 SOLIDE-stratifié / 3, la structure existe au-delà de la composition en sous-types ; rotations CLDN18+REG4 sur les paires NON : 10 SOLIDE / 2 NON, 5 des 6 NON sous KRAS deviennent SOLIDE sous CLDN18/REG4, GDC_ORGANOID NON robuste ; 21e paire CPTAC-3 : NON à 200 nuls ; registre 8 SOLIDES / 21 paires jugées).\n", 1)

# 4. Bullet « Niveaux de preuve » : clause 21e paire + clauses §8.124–§8.126
old = "20e paire GSE205154 NON à 200 nuls, §8.117"
assert txt.count(old) == 1
txt = txt.replace(old, "20e paire GSE205154 NON à 200 nuls, §8.117 ; 21e paire CPTAC-3 NON à 200 nuls, §8.126 — registre 8 SOLIDES / 21 paires jugées", 1)
old2 = "le couple (KRAS, CLDN18) est une paire d'ordres de référence, registre inchangé 8/20."
assert txt.count(old2) == 1
txt = txt.replace(old2, "le couple (KRAS, CLDN18) est une paire d'ordres de référence, registre inchangé 8/20 ; CLDN18 sous nul stratifié par sous-type (§8.124) : 3 SOLIDE-stratifié / 3 (200/200 sous le plancher partout, pools stratifiés plus durs que les pools ordinaires) — la structure sous ordre CLDN18 existe au-delà de la composition en sous-types, la lecture §8.123 tient ; rotations CLDN18+REG4 sur les paires NON (§8.125) : 10 SOLIDE / 2 NON sur 12 rotations, 5 des 6 NON sous KRAS deviennent SOLIDE sous CLDN18 et REG4 (leur NON était une propriété de la loupe KRAS, lecture descriptive), GDC_ORGANOID NON robuste sous les trois loupes — registre inchangé par construction ; 21e paire CPTAC-3 (§8.126) : NON à 200 nuls (réel 0,1832, rang 117/201, 0/200 sous le plancher) — registre 8 SOLIDES / 21 paires jugées.", 1)

# 5. Compte de lignes (auto-référent : itérer jusqu'à stabilité)
for _ in range(5):
    n = txt.count("\n") + 1
    import re
    txt2 = re.sub(r"Livre blanc : `livre-blanc-pdac-v6\.md`, [\d ]+ lignes \(version §8\.12[0-9], [^)]+\)",
                  f"Livre blanc : `livre-blanc-pdac-v6.md`, {n:,} lignes (version §8.126, 19 déc. 2026)".replace(",", " "), txt, count=1)
    if txt2 == txt:
        break
    txt = txt2

open(WB, "w", encoding="utf-8").write(txt)
print("lignes:", txt.count("\n") + 1)
print("SHA:", sha(WB))
