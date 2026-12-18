#!/usr/bin/env python3
"""Fusion FR §8.122 dans le livre blanc PDAC. Idempotent : refuse si déjà fusionné."""
import hashlib, shutil, sys
from pathlib import Path

WB = Path("/home/hatch/workspace/goals/pdac-pseudo-time-validation-tlog28-cancer-project/files/livre-blanc-pdac-v6.md")
SEC = Path("/home/hatch/workspace/runs/pdac-v6/section_8.122_rotation_fragiles.md")

text = WB.read_text(encoding="utf-8")
sec = SEC.read_text(encoding="utf-8")

if "### 8.122" in text:
    sys.exit("DÉJÀ FUSIONNÉ : ### 8.122 présent, arrêt.")
assert text.count("\n### 8.5 Synthèse des 4 versions") == 1, "ancre 8.5 introuvable ou doublée"
assert "| 128 |" not in text, "ligne 128 déjà présente"

bak = WB.with_suffix(".md.bak-avant-8122")
shutil.copy2(WB, bak)
print("sauvegarde :", bak, "SHA", hashlib.sha256(bak.read_bytes()).hexdigest()[:12])

# 1. Ligne §7 n°128 après la ligne 127
row128 = ("| 128 | 17 déc. 2026 | **Rotation des contrôles sur les paires FRAGILES "
"GSE181273 et GSE184585 (§8.122)** (go 16 déc. 18h11 ; protocole gelé SHA `89115c2d…` "
"avant toute construction ; 24 rotations = 12 flux × 2 paires, chaque flux contrôle à "
"tour de rôle, jamais analysé ; 4 824 runs = 24 réels + 4 800 nuls frais graines "
"13001–17800 ; porte d'équivalence passée deux fois, matrice GitHub scindée 156+156 "
"après refus limite 256, déviation nommée) : **6 SOLIDE / 9 FRAGILE / 9 NON** sur "
"24 rotations — GSE184585 tient sous presque tous les contrôles (5 SOLIDE, 6 FRAGILE, "
"MUC16 seul NON ; sous CLDN18, 200/200 nuls sous le plancher, réel 0,4725) ; "
"GSE181273 dépend du contrôle (1 SOLIDE CLDN18 197/200, 3 FRAGILE, 8 NON ; sous PGC "
"le réel tombe sous la médiane des nuls, rang 38/201) ; CLDN18 seul contrôle SOLIDE "
"sur les deux paires ; extraction 4 824 scores vérifiée écart 0. Registre ordinaire "
"inchangé par construction : **8 SOLIDES / 20 paires**. Détail au §8.122. |")
lines = text.split("\n")
i127 = next(i for i, l in enumerate(lines) if l.startswith("| 127 |"))
lines.insert(i127 + 1, row128)
text = "\n".join(lines)

# 2. Résumé exécutif : ligne de complétion
anchor_comp = "Complété le 14 déc. 2026 avec les verdicts §8.119–§8.121"
assert text.count(anchor_comp) == 1
comp = ("\nComplété le 17 déc. 2026 avec le verdict §8.122 (rotation des contrôles sur "
"les deux paires FRAGILES : 6 SOLIDE / 9 FRAGILE / 9 NON sur 24 rotations ; "
"GSE184585 tient sous presque tous les contrôles, GSE181273 dépend du contrôle ; "
"CLDN18 seul contrôle SOLIDE sur les deux paires ; registre ordinaire inchangé 8/20).")
i = text.index(anchor_comp)
j = text.index("\n", text.index("9 jours).", i))
text = text[:j] + comp + text[j:]

# 3. Niveaux de preuve : lecture rotations ajoutée (comptes inchangés)
anchor_np = "synthèse des 19 paires (§8.118) : aucun motif non circulaire fort, H0 non rejeté."
assert text.count(anchor_np) == 1
text = text.replace(anchor_np, anchor_np[:-1] +
" ; rotation des contrôles sur les paires FRAGILES (§8.122) : GSE184585 survit au "
"changement de loupe (5 SOLIDE, 6 FRAGILE, 1 NON sur 12 rotations), GSE181273 est "
"portée par un sous-ensemble de contrôles (1 SOLIDE, 3 FRAGILE, 8 NON), CLDN18 seul "
"contrôle SOLIDE sur les deux paires — registre inchangé 8/20.")

# 4. Tableau des preuves : cellule 8/20 augmentée
anchor_tab = "synthèse §8.118 : aucun motif non circulaire fort |"
assert text.count(anchor_tab) == 1
text = text.replace(anchor_tab,
"synthèse §8.118 : aucun motif non circulaire fort ; rotation des contrôles (§8.122) : "
"6 SOLIDE / 9 FRAGILE / 9 NON sur 24 rotations des deux paires FRAGILES, CLDN18 seul "
"contrôle SOLIDE sur les deux paires |")

# 5. Ligne « Matrice complète » : mention §8.122
anchor_mat = "histogrammes réel contre nuls des 17 paires : §8.108."
assert text.count(anchor_mat) == 1
text = text.replace(anchor_mat, anchor_mat +
" Rotations des contrôles sur les paires FRAGILES : §8.122.")

# 6. Insertion de la section avant ### 8.5, avec marqueur de fin
sec_body = sec.rstrip("\n") + "\n\n— Fin de la §8.122. —\n\n"
i85 = text.index("\n### 8.5 Synthèse des 4 versions") + 1
text = text[:i85] + sec_body + text[i85:]

# 7. Compteur de lignes / version dans le résumé (même ligne : pas de décalage)
n_lines = text.count("\n") + (0 if text.endswith("\n") else 1)
old_ver = "36 094 lignes (version §8.121, 14 déc. 2026)"
assert text.count(old_ver) == 1, "ligne de version introuvable"
new_ver = f"{n_lines:,}".replace(",", " ") + " lignes (version §8.122, 17 déc. 2026)"
text = text.replace(old_ver, new_ver)

# Vérifications
assert text.count("### 8.122") == 1
assert text.count("\n### 8.5 Synthèse des 4 versions") == 1
assert text.count("| 128 |") == 1
assert text.count("— Fin de la §8.122. —") == 1
heads = [l for l in text.split("\n") if l.startswith("### 8.")]
from collections import Counter
dups = [h for h, c in Counter(heads).items() if c > 1]
assert not dups, f"en-têtes doublés : {dups}"

WB.write_text(text, encoding="utf-8")
data = WB.read_bytes()
print("lignes finales :", data.decode('utf-8').count('\n'))
print("SHA-256 :", hashlib.sha256(data).hexdigest())
print("en-têtes ### 8.x :", len(heads), "| doublons : 0")
print("FUSION FR OK")
