#!/usr/bin/env python3
"""Fusion de la §8.105 dans le livre blanc PDAC v6 (FR).

- §8.105 : `section_8.105_consolidation_gse313117_200nuls.md` inseree
  telle quelle avant l'ancre `### 8.5` (titre, 9 sous-sections 8.105.1-9
  et marqueur de fin deja en place dans le fichier source).
- Ligne 111 au §7 (table Experiences), apres la ligne 110.
- Resume executif : ligne « Ce qui tient » 6 -> 7 paires SOLIDES ;
  puce « Niveaux de preuve » 5/16 (6/16) -> 6/17 (7/17) ;
  ligne §6 6/16 -> 7/17 ; ajout d'une ligne de completion §8.105
  dans l'intro ; en-tete : nombre de lignes et version mis a jour
  (le nombre etait reste a 28 861 / §8.103 depuis la publication §8.103).

Regles : aucune modification du texte source de la section (sauf les
remplacements nommes ci-dessus dans le resume executif) ; verification
des SHA avant et apres ; sauvegarde `.bak-8105` avant ecriture ;
zero titre double, zero marqueur en double. Tranche du denominateur
A2-distrib appliquee (convention §8.101.7 : denominateur = nombre total
de paires jugees a 200 nuls, desormais 17) : 6/17 paires PDAC,
7/17 en comptant HP35 ; LOO 6/16 (5/15 paires PDAC).
"""
import hashlib
import pathlib
import re
import sys

RUNS = pathlib.Path("/home/hatch/workspace/runs/pdac-v6")
GOAL = pathlib.Path("/home/hatch/workspace/goals/pdac-pseudo-time-validation-tlog28-cancer-project/files")
W = GOAL / "livre-blanc-pdac-v6.md"
BACKUP = W.with_suffix(".md.bak-8105")
SECTION = RUNS / "section_8.105_consolidation_gse313117_200nuls.md"

EXPECTED = {
    "white": "8185a8e90a84136798b5c8458a85520164063bcc704549551524ffc836a61a11",
    "section": "1e017e85720cc95f4c474f9f59c4b47544aaab1b7da6ca40cb5a2cc81fc38ebc",
}

ROW111 = ("| 111 | 28 nov. 2026 | **Consolidation GSE313117 à 200 nuls — SOLIDE (§8.105)** "
          "(lot §8.105 terminé 28 nov. ; 180/180 GitHub (run 46178766261, ~29 min) + 10/10 locaux ; "
          "réel maxsep 0,4261 > p95 des nuls 0,3470 et 193/200 nuls sous le plancher 0,07 (96,5 %, "
          "il en fallait 190/200) ; rang 201/201, 0 nul au-dessus ; marge de 3 nuls sur la seconde "
          "branche, nul le plus haut à 0,0110 (s9667) ; le FRAGILE à 10 nuls du §8.102 ne survit "
          "pas — dans l'autre sens qu'au §8.101 ; MC réel 0,3637 (nuls médiane 0,3363, p95 0,3965, "
          "20/200 au-dessus — ne sépare pas), Delta 1,3785, falsification 1,0426 significative, "
          "L7a up (0,3479), L7b FRAGILE (light), F1 50,1368, F2 20,5942 ; A2-distrib 6/17 paires "
          "PDAC (7/17 avec HP35), LOO 6/16 (5/15 paires PDAC) ; A2 classique inchangé 12/17). "
          "Détail au §8.105. |")

ROW_SOLIDES_NEW = ("| 7 paires SOLIDES à 200 nuls | GSE313117, GSE57495, HP35, ICGC, IMMUNE_TCGA, "
                   "PARP_TCGA, TCGA_v4 — sur 17 paires jugées à 200 nuls, 200 nuls par paire "
                   "(GSE184585 FRAGILE, §8.101) | §8.98, §8.101, §8.105 |")

BULLET_NIVEAUX_NEW = ("- **Niveaux de preuve** : A2-distrib 6/17 paires PDAC (7/17 en comptant HP35, "
                      "§8.98 + §8.101 + §8.105) contre A2 classique 12/17 — les deux lectures "
                      "coexistent ; la distribution à 200 nuls est la plus exigeante.")

ROW_S6_NEW = ("| 7/17 SOLIDES à 200 nuls (6/17 paires PDAC + HP35) | 17 paires × 200 nuls, "
              "règle gelée §8.93 §4 | Une 18e paire à 200 nuls, ou des nuls stratifiés (audit) |")

COMPLETION_LINE = ("Complété le 28 nov. 2026 avec le verdict §8.105 (consolidation GSE313117 "
                   "à 200 nuls : SOLIDE).")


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
white = W.read_text(encoding="utf-8")
white_lines = white.split("\n")
print("livre blanc avant fusion:", len(white_lines) - 1, "lignes, SHA",
      sha256(W)[:16])
if sha256(W) != EXPECTED["white"]:
    fail("SHA du livre blanc != attendu 8185a8e9...")
if len(white_lines) - 1 != 29297:
    fail(f"lignes attendues 29297, lues {len(white_lines) - 1}")
sec = SECTION.read_text(encoding="utf-8")
if sha256(SECTION) != EXPECTED["section"]:
    fail("SHA section_8.105 != attendu 1e017e85...")
sec_lines = sec.split("\n")
while sec_lines and sec_lines[-1] == "":
    sec_lines.pop()
if sec_lines[0] != ("### 8.105 Consolidation GSE313117 à 200 nuls — SOLIDE : "
                    "le FRAGILE à 10 nuls ne survit pas (28 novembre 2026)"):
    fail("titre §8.105 inattendu")
if sec_lines[-1] != "— Fin de la §8.105. —":
    fail("marqueur de fin §8.105 absent")
n_sub = sum(1 for l in sec_lines if re.match(r"^## 8\.105\.\d+ ", l))
if n_sub != 9:
    fail(f"sous-sections §8.105 : {n_sub}, 9 attendues")
print("section §8.105 OK :", len(sec_lines), "lignes, 9 sous-sections, marqueur present")

# --- 2. Ancre §8.5 ---------------------------------------------------------
hits85 = [k for k, l in enumerate(white_lines) if re.match(r"^### 8\.5 ", l)]
if len(hits85) != 1:
    fail(f"ancre §8.5 : {len(hits85)} occurrences, 1 attendue")
anchor_85 = hits85[0]
white_lines[anchor_85:anchor_85] = sec_lines + [""]
print("§8.105 inseree avant l'ancre §8.5")

# --- 3. Ligne 111 au §7 ----------------------------------------------------
idx110 = None
for k, l in enumerate(white_lines):
    if l.startswith("| 110 |"):
        idx110 = k
        break
if idx110 is None:
    fail("ligne 110 du §7 introuvable")
white_lines.insert(idx110 + 1, ROW111)
print("ligne 111 du §7 ajoutee")

# --- 4. Resume executif ----------------------------------------------------
replace_unique(white_lines, "| 6 paires SOLIDES à 200 nuls |",
               ROW_SOLIDES_NEW, "ligne Ce qui tient")
replace_unique(white_lines, "- **Niveaux de preuve** :",
               BULLET_NIVEAUX_NEW, "puce Niveaux de preuve")
replace_unique(white_lines, "| 6/16 SOLIDES à 200 nuls (5/16 paires PDAC + HP35) |",
               ROW_S6_NEW, "ligne §6")
# ajout de la ligne de completion apres la phrase de l'intro se terminant
# par « à 200 nuls : FRAGILE). »
hits_intro = [k for k, l in enumerate(white_lines)
              if l.rstrip().endswith("à 200 nuls : FRAGILE).")]
if len(hits_intro) != 1:
    fail(f"phrase d'intro §8.101 : {len(hits_intro)} occurrences, 1 attendue")
white_lines.insert(hits_intro[0] + 1, COMPLETION_LINE)
print("resume executif mis a jour (3 remplacements + ligne de completion)")

# --- 5. En-tete : nombre de lignes et version ------------------------------
n_final = len(white_lines) - 1  # derniere ligne vide du split
hits_head = [k for k, l in enumerate(white_lines)
             if l.startswith("Livre blanc : `livre-blanc-pdac-v6.md`,")]
if len(hits_head) != 1:
    fail(f"ligne d'en-tete : {len(hits_head)} occurrences, 1 attendue")
old_head = white_lines[hits_head[0]]
m = re.search(r"(\d[\d ]*) lignes \(version §8\.103, 28 nov\. 2026\)", old_head)
if not m:
    fail("format de la ligne d'en-tete inattendu")
n_str = f"{n_final:,}".replace(",", " ")
new_head = re.sub(r"\d[\d ]* lignes \(version §8\.103, 28 nov\. 2026\)",
                  f"{n_str} lignes (version §8.105, 28 nov. 2026)", old_head)
white_lines[hits_head[0]] = new_head
print(f"en-tete : {m.group(0)} -> {n_str} lignes (version §8.105, 28 nov. 2026)")

# --- 6. Verifications post-fusion -----------------------------------------
text2 = "\n".join(white_lines)
n_doubled = len(re.findall(r"^### 8\.8\.", text2, flags=re.M))
n_head105 = len(re.findall(r"^### 8\.105 ", text2, flags=re.M))
n_mark105 = text2.count("— Fin de la §8.105. —")
n_row111 = text2.count("| 111 | 28 nov. 2026 |")
n_row110 = text2.count("| 110 | 28 nov. 2026 |")
n_sol7 = text2.count("7 paires SOLIDES à 200 nuls")
n_niv = text2.count("A2-distrib 6/17 paires PDAC (7/17 en comptant HP35")
n_s6 = text2.count("7/17 SOLIDES à 200 nuls (6/17 paires PDAC + HP35)")
n_comp = text2.count(COMPLETION_LINE)
n_ligne7 = text2.count("## Ligne §7")
n_ligne7_avant = white.count("## Ligne §7")
n_old6 = text2.count("6 paires SOLIDES à 200 nuls")
n_old16 = text2.count("6/16 SOLIDES à 200 nuls (5/16 paires PDAC + HP35)")
print("verifications : titres doubles =", n_doubled,
      "| titre §8.105 =", n_head105,
      "| marqueur §8.105 =", n_mark105,
      "| ligne 111 =", n_row111, "| ligne 110 =", n_row110,
      "| solides 7 =", n_sol7, "| niveaux =", n_niv, "| §6 =", n_s6,
      "| completion =", n_comp,
      "| 'Ligne §7' avant/apres =", n_ligne7_avant, "/", n_ligne7,
      "| anciennes lignes =", n_old6, "/", n_old16)
if n_doubled != 0 or n_head105 != 1 or n_mark105 != 1:
    fail("verification post-fusion echouee (titres/marqueur §8.105)")
if n_row111 != 1 or n_row110 != 1 or n_sol7 != 1 or n_niv != 1:
    fail("verification post-fusion echouee (§7/resume)")
if n_s6 != 1 or n_comp != 1 or n_ligne7 != n_ligne7_avant:
    fail("verification post-fusion echouee (§6/completion)")
if n_old6 != 0 or n_old16 != 0:
    fail("anciennes lignes 6/16 encore presentes")

# --- 7. Ecriture ------------------------------------------------------------
BACKUP.write_text(white, encoding="utf-8")
W.write_text(text2, encoding="utf-8")
print("sauvegarde :", BACKUP)
print("livre blanc fusionne :", len(white_lines) - 1, "lignes, SHA",
      sha256(W))
print("FUSION FR TERMINEE")
