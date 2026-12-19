#!/usr/bin/env python3
"""Fusion FR §8.123 dans le livre blanc PDAC. Idempotent : refuse si déjà fusionné.
Adaptation de fusion_8122_fr.py, mécanique identique."""
import hashlib, shutil, sys
from pathlib import Path
from collections import Counter

WB = Path("/home/hatch/workspace/goals/pdac-pseudo-time-validation-tlog28-cancer-project/files/livre-blanc-pdac-v6.md")
SEC = Path("/home/hatch/workspace/runs/pdac-v6/section_8.123_cldn18_solides.md")

text = WB.read_text(encoding="utf-8")
sec = SEC.read_text(encoding="utf-8")

if "### 8.123" in text:
    sys.exit("DÉJÀ FUSIONNÉ : ### 8.123 présent, arrêt.")
assert text.count("\n### 8.5 Synthèse des 4 versions") == 1, "ancre 8.5 introuvable ou doublée"
assert "| 129 |" not in text, "ligne 129 déjà présente"
assert text.count("— Fin de la §8.122. —") == 1, "marqueur de fin §8.122 introuvable ou doublé"

bak = WB.with_suffix(".md.bak-avant-8123")
shutil.copy2(WB, bak)
print("sauvegarde :", bak, "SHA", hashlib.sha256(bak.read_bytes()).hexdigest()[:12])

# 1. Ligne §7 n°129 après la ligne 128
row129 = ("| 129 | 18 déc. 2026 | **CLDN18 comme contrôle sur les paires SOLIDES, "
"avec bras couple REG4 (§8.123)** (go 18 déc. 06h19 ; protocole gelé SHA `5da63501…` "
"avant toute construction ; 12 rotations = 5 cohortes indépendantes × 2 contrôles "
"(CLDN18, REG4) + 2 bras secondaires TCGA non indépendants, contrôle jamais analysé, "
"CLDN18 joint par code-barres aux bras secondaires après audit d'alignement ; 2 412 runs "
"= 12 réels + 2 400 nuls frais graines 18001–20400 ; run GitHub 50285632563, porte "
"d'équivalence passée, 157/157 jobs) : **11 SOLIDE / 1 FRAGILE / 0 NON** — CLDN18 "
"SOLIDE sur les 5 cohortes indépendantes (200/200 nuls sous le plancher et rang 201/201 "
"partout, réels 0,4957–0,8955) : CLDN18 porte la structure en général, le couple "
"(KRAS, CLDN18) devient une paire d'ordres de référence ; REG4 apparié SOLIDE 5/5 "
"(0,5125–0,8174) ; bras secondaire : IMMUNE SOLIDE (0,5686), PARP FRAGILE (0,2779, "
"156/200 sous le plancher, rang 196/201) ; discordances MC nommées (r10, r11) ; "
"extraction 2 412 scores vérifiée écart 0. Registre ordinaire inchangé par construction : "
"**8 SOLIDES / 20 paires**. Détail au §8.123. |")
lines = text.split("\n")
i128 = next(i for i, l in enumerate(lines) if l.startswith("| 128 |"))
lines.insert(i128 + 1, row129)
text = "\n".join(lines)

# 2. Résumé exécutif : ligne de complétion §8.123 après la ligne §8.122
anchor_comp = "Complété le 17 déc. 2026 avec le verdict §8.122"
assert text.count(anchor_comp) == 1
comp = ("\nComplété le 18 déc. 2026 avec le verdict §8.123 (CLDN18 comme contrôle sur "
"les paires SOLIDES, bras couple REG4 : 11 SOLIDE / 1 FRAGILE / 0 NON sur 12 rotations ; "
"CLDN18 SOLIDE sur les 5 cohortes indépendantes, REG4 apparié SOLIDE 5/5, PARP FRAGILE ; "
"CLDN18 porte la structure en général ; registre ordinaire inchangé 8/20).")
i = text.index(anchor_comp)
j = text.index("\n", i)
text = text[:j] + comp + text[j:]

# 3. Niveaux de preuve : lecture §8.123 ajoutée (comptes inchangés)
anchor_np = "CLDN18 seul contrôle SOLIDE sur les deux paires — registre inchangé 8/20."
assert text.count(anchor_np) == 1
text = text.replace(anchor_np, anchor_np[:-1] +
" ; CLDN18 comme contrôle sur les paires SOLIDES (§8.123) : SOLIDE sur les 5 cohortes "
"indépendantes (200/200 nuls sous le plancher, rang 201/201 partout), REG4 apparié "
"SOLIDE 5/5, bras secondaire IMMUNE SOLIDE et PARP FRAGILE (156/200) — CLDN18 porte "
"la structure en général, le couple (KRAS, CLDN18) est une paire d'ordres de "
"référence, registre inchangé 8/20.")

# 4. Tableau des preuves : cellule 8/20 augmentée
anchor_tab = "CLDN18 seul contrôle SOLIDE sur les deux paires |"
assert text.count(anchor_tab) == 1
text = text.replace(anchor_tab,
"CLDN18 seul contrôle SOLIDE sur les deux paires ; CLDN18 sur les paires SOLIDES "
"(§8.123) : 11 SOLIDE / 1 FRAGILE / 0 NON sur 12 rotations, CLDN18 et REG4 SOLIDE "
"sur les 5 cohortes indépendantes, PARP FRAGILE |")

# 5. Ligne « Matrice complète » : mention §8.123
anchor_mat = "Rotations des contrôles sur les paires FRAGILES : §8.122."
assert text.count(anchor_mat) == 1
text = text.replace(anchor_mat, anchor_mat +
" CLDN18 comme contrôle sur les paires SOLIDES, bras couple REG4 : §8.123.")

# 6. Insertion de la section avant ### 8.5, avec marqueur de fin
sec_body = sec.rstrip("\n") + "\n\n— Fin de la §8.123. —\n\n"
i85 = text.index("\n### 8.5 Synthèse des 4 versions") + 1
text = text[:i85] + sec_body + text[i85:]

# 7. Compteur de lignes / version dans le résumé (même ligne : pas de décalage)
n_lines = text.count("\n") + (0 if text.endswith("\n") else 1)
old_ver = "37 037 lignes (version §8.122, 17 déc. 2026)"
assert text.count(old_ver) == 1, "ligne de version introuvable"
new_ver = f"{n_lines:,}".replace(",", " ") + " lignes (version §8.123, 18 déc. 2026)"
text = text.replace(old_ver, new_ver)

# Vérifications
assert text.count("### 8.123") == 1
assert text.count("\n### 8.5 Synthèse des 4 versions") == 1
assert text.count("| 129 |") == 1
assert text.count("— Fin de la §8.123. —") == 1
assert text.count("— Fin de la §8.122. —") == 1
heads = [l for l in text.split("\n") if l.startswith("### 8.")]
dups = [h for h, c in Counter(heads).items() if c > 1]
assert not dups, f"en-têtes doublés : {dups}"

WB.write_text(text, encoding="utf-8")
data = WB.read_bytes()
print("lignes finales :", data.decode('utf-8').count('\n'))
print("SHA-256 :", hashlib.sha256(data).hexdigest())
print("en-têtes ### 8.x :", len(heads), "| doublons : 0")
print("FUSION FR OK")
