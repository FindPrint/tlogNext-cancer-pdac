#!/usr/bin/env python3
"""Insertion de la §8.105 dans le livre blanc ANGLAIS.

- §8.105 traduite (vague_10a_en.md) : inseree telle quelle avant
  l'ancre « ### 8.5 Synthesis... ».
- Blocs vague_10b_en.md : B (ligne « Ce qui tient » 6 -> 7 paires
  SOLIDES), C (puce « Levels of proof » 5/16 (6/16) -> 6/17 (7/17)),
  D (ligne §6 6/16 -> 7/17), E (ligne 111 au §7, apres la ligne 110),
  F (ligne de completion apres la phrase d'intro §8.101).
- En-tete : nombre de lignes et version mis a jour (reste a
  28,861 / §8.103 depuis la publication §8.103).

Source : copie du livre blanc EN dans le dossier du goal (28 222
lignes, avec les entrees de journal §8.104 fusion + poussee) — pas
la copie de travail des ameliorations (28 218 lignes, pre-journal).
Apres fusion, synchroniser la copie de travail sur le fichier du goal.

Regles : aucune modification du texte des livrables ; verification
des SHA avant et apres ; sauvegarde `.bak-8105` avant ecriture.
"""
import hashlib
import pathlib
import re
import sys

RUNS = pathlib.Path("/home/hatch/workspace/runs/pdac-v6")
AMEL = RUNS / "ameliorations_20261128"
GOAL = pathlib.Path("/home/hatch/workspace/goals/pdac-pseudo-time-validation-tlog28-cancer-project/files")
EN = GOAL / "livre-blanc-pdac-v6-en.md"
EN_MASTER = AMEL / "livre-blanc-pdac-v6-en.md"
BACKUP = EN.with_suffix(".md.bak-8105")
S105 = AMEL / "traduction" / "vague_10a_en.md"
BLOCS = AMEL / "traduction" / "vague_10b_en.md"

EXPECTED = {
    "en": "28cd52c1c5d9d85ac1f927ef7fa249c2680ed8e8ca082bd438fd5d24cd3973d6",
    "s105": "e330f0d33c1e2192aa498ecc29b5c4061576ec159ea4976380417bac67152af5",
    "blocs": "fdefce5f6feaddee29d8932a275ad3ab3746156d87854aa22d38763a4ccb3e9d",
}


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def fail(msg):
    print("ERREUR:", msg, file=sys.stderr)
    sys.exit(1)


def replace_unique(lines, anchor, new_line, what):
    hits = [k for k, l in enumerate(lines) if l.startswith(anchor)]
    if len(hits) != 1:
        fail(f"{what} : {len(hits)} occurrences de l'ancre, 1 attendue")
    lines[hits[0]] = new_line
    return hits[0]


# --- 1. Verifications d'entree -------------------------------------------
en_text = EN.read_text(encoding="utf-8")
en_lines = en_text.split("\n")
print("livre blanc EN avant insertion:", len(en_lines) - 1, "lignes, SHA",
      sha256(EN)[:16])
if sha256(EN) != EXPECTED["en"]:
    fail("SHA du livre blanc EN != attendu 28cd52c1...")
if len(en_lines) - 1 != 28222:
    fail(f"lignes attendues 28222, lues {len(en_lines) - 1}")
if sha256(S105) != EXPECTED["s105"]:
    fail("SHA vague_10a_en.md != attendu e330f0d3...")
if sha256(BLOCS) != EXPECTED["blocs"]:
    fail("SHA vague_10b_en.md != attendu fdefce5f...")
print("SHAs d'entree OK : livre blanc EN, §8.105 10a, blocs 10b")

# --- 2. Section §8.105 EN --------------------------------------------------
s105_lines = S105.read_text(encoding="utf-8").split("\n")
while s105_lines and s105_lines[-1] == "":
    s105_lines.pop()
if s105_lines[0] != ("### 8.105 Consolidation of GSE313117 to 200 nulls — SOLID: "
                     "the FRAGILE at 10 nulls does not survive (28 November 2026)"):
    fail("titre §8.105 EN inattendu")
if s105_lines[-1] != "— End of §8.105. —":
    fail("marqueur de fin §8.105 EN absent")
n_sub = sum(1 for l in s105_lines if re.match(r"^## 8\.105\.\d+ ", l))
if n_sub != 9:
    fail(f"sous-sections §8.105 EN : {n_sub}, 9 attendues")
print("§8.105 EN OK :", len(s105_lines), "lignes, 9 sous-sections, marqueur present")

# --- 3. Blocs B-F ----------------------------------------------------------
blocs_text = BLOCS.read_text(encoding="utf-8")
parts = {}
cur = None
for l in blocs_text.split("\n"):
    m = re.match(r"^## BLOC ([B-F])\s*$", l)
    if m:
        cur = m.group(1)
        parts[cur] = []
        continue
    if cur is not None:
        parts[cur].append(l)
blocs = {}
for k, v in parts.items():
    while v and v[0] == "":
        v.pop(0)
    while v and v[-1] == "":
        v.pop()
    if len(v) != 1:
        fail(f"bloc {k} : {len(v)} lignes de contenu, 1 attendue")
    blocs[k] = v[0]
print("blocs B-F lus :", sorted(blocs))

# --- 4. Ancre §8.5 EN -------------------------------------------------------
hits85 = [k for k, l in enumerate(en_lines) if re.match(r"^### 8\.5 ", l)]
if len(hits85) != 1:
    fail(f"ancre EN §8.5 : {len(hits85)} occurrences, 1 attendue")
en_lines[hits85[0]:hits85[0]] = s105_lines + [""]
print("§8.105 EN inseree avant l'ancre §8.5")

# --- 5. Ligne 111 au §7 EN --------------------------------------------------
idx110 = None
for k, l in enumerate(en_lines):
    if l.startswith("| 110 |"):
        idx110 = k
        break
if idx110 is None:
    fail("ligne 110 du §7 EN introuvable")
en_lines.insert(idx110 + 1, blocs["E"])
print("ligne 111 du §7 EN ajoutee")

# --- 6. Resume executif EN --------------------------------------------------
replace_unique(en_lines, "| 6 SOLID pairs at 200 nulls |",
               blocs["B"], "ligne Ce qui tient EN")
replace_unique(en_lines, "- **Levels of proof**:",
               blocs["C"], "puce Levels of proof EN")
replace_unique(en_lines, "| 6/16 SOLID at 200 nulls (5/16 PDAC pairs + HP35) |",
               blocs["D"], "ligne §6 EN")
hits_intro = [k for k, l in enumerate(en_lines)
              if l.rstrip().endswith("consolidation to 200 nulls: FRAGILE).")]
if len(hits_intro) != 1:
    fail(f"phrase d'intro §8.101 EN : {len(hits_intro)} occurrences, 1 attendue")
en_lines.insert(hits_intro[0] + 1, blocs["F"])
print("resume executif EN mis a jour (3 remplacements + ligne de completion)")

# --- 7. En-tete EN : nombre de lignes et version ----------------------------
n_final = len(en_lines) - 1
hits_head = [k for k, l in enumerate(en_lines)
             if l.startswith("White book: `livre-blanc-pdac-v6.md`,")]
if len(hits_head) != 1:
    fail(f"ligne d'en-tete EN : {len(hits_head)} occurrences, 1 attendue")
old_head = en_lines[hits_head[0]]
m = re.search(r"(\d[\d,]*) lines \(§8\.103 version, 28 Nov\. 2026\)", old_head)
if not m:
    fail("format de la ligne d'en-tete EN inattendu")
n_str = f"{n_final:,}"
new_head = re.sub(r"\d[\d,]* lines \(§8\.103 version, 28 Nov\. 2026\)",
                  f"{n_str} lines (§8.105 version, 28 November 2026)", old_head)
en_lines[hits_head[0]] = new_head
print(f"en-tete EN : {m.group(0)} -> {n_str} lines (§8.105 version, 28 November 2026)")

# --- 8. Verifications --------------------------------------------------------
text2 = "\n".join(en_lines)
n_doubled = len(re.findall(r"^### 8\.8\.", text2, flags=re.M))
n_head105 = len(re.findall(r"^### 8\.105 ", text2, flags=re.M))
n_mark105 = text2.count("— End of §8.105. —")
n_row111 = text2.count("| 111 | 28 Nov. 2026 |")
n_row110 = text2.count("| 110 | 28 Nov. 2026 |")
n_sol7 = text2.count("7 SOLID pairs at 200 nulls")
n_niv = text2.count("A2-distrib 6/17 PDAC pairs (7/17 counting HP35")
n_s6 = text2.count("7/17 SOLID at 200 nulls (6/17 PDAC pairs + HP35)")
n_comp = text2.count(blocs["F"])
n_old6 = text2.count("6 SOLID pairs at 200 nulls")
n_old16 = text2.count("6/16 SOLID at 200 nulls (5/16 PDAC pairs + HP35)")
print("verifications EN : titres doubles =", n_doubled,
      "| titre §8.105 =", n_head105,
      "| marqueur §8.105 =", n_mark105,
      "| ligne 111 =", n_row111, "| ligne 110 =", n_row110,
      "| solides 7 =", n_sol7, "| niveaux =", n_niv, "| §6 =", n_s6,
      "| completion =", n_comp,
      "| anciennes lignes =", n_old6, "/", n_old16)
if n_doubled != 0 or n_head105 != 1 or n_mark105 != 1:
    fail("verification post-insertion EN echouee (titres/marqueur §8.105)")
if n_row111 != 1 or n_row110 != 1 or n_sol7 != 1 or n_niv != 1:
    fail("verification post-insertion EN echouee (§7/resume)")
if n_s6 != 1 or n_comp != 1:
    fail("verification post-insertion EN echouee (§6/completion)")
if n_old6 != 0 or n_old16 != 0:
    fail("anciennes lignes 6/16 EN encore presentes")

# --- 9. Ecriture --------------------------------------------------------------
BACKUP.write_text(en_text, encoding="utf-8")
EN.write_text(text2, encoding="utf-8")
EN_MASTER.write_text(text2, encoding="utf-8")
print("sauvegarde :", BACKUP)
print("livre blanc EN fusionne :", len(en_lines) - 1, "lignes, SHA",
      sha256(EN))
print("copie de travail synchronisee :", EN_MASTER, "SHA", sha256(EN_MASTER)[:16])
print("INSERTION EN TERMINEE")
