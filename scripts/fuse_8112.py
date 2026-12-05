#!/usr/bin/env python3
"""Fusion des §8.111-§8.112 dans le livre blanc PDAC v6 (FR).

Sections inserees telles quelles avant l'ancre `### 8.5`, lignes
117-118 au §7, resume executif mis a jour (completion, manques nommes
corriges : GSE313117 strate 72/7 sous le minimum gele, validation
therapeutique faite et echouee §8.112 ; §7 en cours, §8 prochaines
etapes, pied §8.1-§8.112, en-tete lignes/version). SHA verifies,
sauvegarde `.bak-8112`, zero titre double.
"""
import hashlib
import pathlib
import re
import sys

RUNS = pathlib.Path("/home/hatch/workspace/runs/pdac-v6")
GOAL = pathlib.Path("/home/hatch/workspace/goals/pdac-pseudo-time-validation-tlog28-cancer-project/files")
W = GOAL / "livre-blanc-pdac-v6.md"
BACKUP = W.with_suffix(".md.bak-8112")

SECTIONS = [
    ("8.111", RUNS / "section_8.111_gse313117_stratifie.md", "7e737945", 7),
    ("8.112", RUNS / "section_8.112_validation_therapeutique.md", "bb6a1799", 6),
]

ROWS_7 = [
    ("| 117 | 5 déc. 2026 | **GSE313117 au nul stratifié PurIST — INUTILISABLE, nommé "
     "(§8.111)** (fichier clinique GEO récupéré, haché, apparié 79/79 ; strate du même bras "
     "que les flux `PurIST_rnaseq` : Classical 72 / Basal-like 7, sous le minimum gelé de 10 "
     "du §8.106 ; builder gelé appelé → erreur, aucun CSV nul écrit, graines 11201–11400 "
     "intactes, 0 run ; non-substitutions nommées : bras tempus 57/22 exclu dès §8.102, "
     "minimum non abaissé, aucune strate inventée) : compte stratifié inchangé **5/6 "
     "testées**, GSE313117 reste SOLIDE ordinaire non testé en stratifié ; variantes = "
     "nouveau protocole + go explicite. Détail au §8.111. |"),
    ("| 118 | 5 déc. 2026 | **Validation thérapeutique mesurée — critère principal ÉCHOUÉ "
     "(§8.112)** (cadrage : aucun jeu organoïde/lignée public gratuit indépendant avec "
     "expression traitée libre + AUC/IC50 gemcitabine par échantillon à n ≥ 40 parmi "
     "16 candidats vérifiés ; jeu retenu PRINCE, 74 patients, protocole gelé avant tout "
     "accès aux réponses, construction aveugle, 12/12 runs exit 0, extraction écart 0) : "
     "structure compagnon SOLIDE (maxsep réel 0,7134, p95 des nuls 0,2856, rang 11/11) "
     "mais **le seuil du pipeline ne sépare pas la réponse mesurée** (répondeurs 11/23 = "
     "0,478 sous le seuil contre 20/43 = 0,465 au-dessus, Δp = −0,0131, p_perm = 1,000 ; "
     "critère gelé p < 0,05 ET |Δp| ≥ 0,20, les deux branches échouent) ; limite majeure : "
     "régime gemcitabine/nab-paclitaxel + immunothérapie, effet gemcitabine non "
     "identifiable. Détail au §8.112. |"),
]

COMPLETION_LINE = ("Complété le 5 déc. 2026 avec les verdicts §8.111–§8.112 (GSE313117 "
                   "stratifié inutilisable nommé, strate 72/7 ; validation thérapeutique "
                   "PRINCE : critère principal échoué).")


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def fail(msg):
    print("ERREUR:", msg, file=sys.stderr)
    sys.exit(1)


def replace_block(lines, start_anchor, end_anchor, new_block, what):
    starts = [k for k, l in enumerate(lines) if l.startswith(start_anchor)]
    ends = [k for k, l in enumerate(lines) if l.startswith(end_anchor)]
    if len(starts) != 1 or len(ends) != 1 or ends[0] <= starts[0]:
        fail(f"{what} : ancres introuvables ou ambigues ({len(starts)}/{len(ends)})")
    lines[starts[0]:ends[0]] = new_block


white = W.read_text(encoding="utf-8")
lines = white.split("\n")
print("livre blanc avant fusion:", len(lines) - 1, "lignes, SHA", sha256(W)[:16])
if len(lines) - 1 != 31644:
    fail(f"lignes attendues 31644, lues {len(lines) - 1}")

sec_blocks = []
for num, path, exp_prefix, exp_sub in SECTIONS:
    if not sha256(path).startswith(exp_prefix):
        fail(f"SHA section §{num} != {exp_prefix}...")
    sec_lines = path.read_text(encoding="utf-8").split("\n")
    while sec_lines and sec_lines[-1] == "":
        sec_lines.pop()
    if not sec_lines[0].startswith(f"### {num} "):
        fail(f"titre §{num} inattendu")
    if sec_lines[-1] != f"— Fin de la §{num}. —":
        fail(f"marqueur de fin §{num} absent")
    n_sub = sum(1 for l in sec_lines if re.match(rf"^## {re.escape(num)}\.\d+ ", l))
    if n_sub != exp_sub:
        fail(f"sous-sections §{num} : {n_sub}, {exp_sub} attendues")
    print(f"section §{num} OK : {len(sec_lines)} lignes")
    sec_blocks.append(sec_lines)

hits85 = [k for k, l in enumerate(lines) if re.match(r"^### 8\.5 ", l)]
if len(hits85) != 1:
    fail("ancre §8.5 ambigue")
insert = []
for block in sec_blocks:
    insert += block + [""]
lines[hits85[0]:hits85[0]] = insert

idx116 = [k for k, l in enumerate(lines) if l.startswith("| 116 |")]
if len(idx116) != 1:
    fail("ligne 116 du §7 introuvable")
lines[idx116[0] + 1:idx116[0] + 1] = ROWS_7
print("sections + lignes 117-118 inserees")

hits_comp = [k for k, l in enumerate(lines)
             if l.startswith("Complété le 5 déc. 2026 avec les verdicts §8.106–§8.110")]
if len(hits_comp) != 1:
    fail("ligne de completion §8.106-§8.110 introuvable")
lines.insert(hits_comp[0] + 1, COMPLETION_LINE)

# §6 matrice : reverser validation faite
hits_s6 = [k for k, l in enumerate(lines) if l.startswith("| 8/18 SOLIDES à 200 nuls")]
if len(hits_s6) != 1:
    fail("ligne §6 solides introuvable")
lines[hits_s6[0]] = ("| 8/18 SOLIDES à 200 nuls (7/17 paires PDAC + HP35) | 18 paires × 200 "
                     "nuls, règle gelée §8.93 §4 ; nul stratifié §8.106 : 5/6 testables "
                     "survivent, ICGC FRAGILE-stratifié, GSE313117 inutilisable stratifié "
                     "(§8.111) | Validation thérapeutique faite et échouée (§8.112) ; un jeu "
                     "organoïde libre n ≥ 40 avec AUC mesurée |")

# §7 en cours : ajouter puces §8.111/§8.112 avant les corrections audit
hits_audit = [k for k, l in enumerate(lines)
              if l.startswith("- **Corrections de l'audit externe")]
if len(hits_audit) != 1:
    fail("puce corrections audit introuvable")
NEW_S7 = [
    "- **§8.111 — GSE313117 stratifié : INUTILISABLE, nommé** (5 déc. 2026).",
    "  Clinique PurIST récupéré et apparié 79/79, mais strate du même bras",
    "  Classical 72 / Basal-like 7, sous le minimum gelé de 10 : 0 run,",
    "  graines intactes, compte stratifié inchangé 5/6 testées.",
    "- **§8.112 — Validation thérapeutique : critère principal ÉCHOUÉ**",
    "  (5 déc. 2026). PRINCE, 74 patients, protocole gelé avant réponses :",
    "  le seuil du pipeline ne sépare pas la réponse mesurée (Δp = −0,0131,",
    "  p_perm = 1,000) ; structure compagnon SOLIDE (maxsep 0,7134). Aucun",
    "  jeu organoïde public gratuit utilisable parmi 16 candidats vérifiés.",
]
lines[hits_audit[0]:hits_audit[0]] = NEW_S7

replace_block(lines, "- **Manques nommés** :", "- **Kaggle** :",
              ["- **Manques nommés** : GSE313117 au nul stratifié (strate 72/7 sous",
               "  le minimum gelé ; variantes = nouveau protocole + go explicite) ;",
               "  un jeu organoïde indépendant ≥ 40 lignées avec expression traitée",
               "  + AUC gemcitabine en dépôt libre (le test ex vivo idéal, §8.112) ;",
               "  alignement des trois copies de `build_pdf.py` (divergence nommée",
               "  §8.100)."],
              "puce manques nommes")

replace_block(lines, "5. Nuls stratifiés comme nuls secondaires.", "*Fin du résumé exécutif",
              ["5. Nuls stratifiés comme nuls secondaires. — Fait les 4–5 déc. 2026",
               "   (§8.106 : 5/6 SOLIDE-stratifié, ICGC FRAGILE-stratifié) ;",
               "   GSE313117 stratifié tenté le 5 déc. 2026 : inutilisable nommé,",
               "   strate 72/7 sous le minimum gelé (§8.111) — variantes en attente",
               "   d'un go explicite.",
               "6. Validation pré-enregistrée sur variable thérapeutique mesurée. —",
               "   Faite le 5 déc. 2026 sur PRINCE (§8.112) : critère principal",
               "   échoué, le seuil ne sépare pas la réponse mesurée. Le test ex",
               "   vivo idéal attend un jeu organoïde libre n ≥ 40.",
               "",
               "---",
               ""],
              "§8 prochaines etapes")

hits_foot = [k for k, l in enumerate(lines) if "(§8.1–§8.110), `PROVENANCE_*.md`" in l]
if len(hits_foot) != 1:
    fail("pied de resume introuvable")
lines[hits_foot[0]] = lines[hits_foot[0]].replace("(§8.1–§8.110)", "(§8.1–§8.112)")

n_final = len(lines) - 1
hits_head = [k for k, l in enumerate(lines)
             if l.startswith("Livre blanc : `livre-blanc-pdac-v6.md`,")]
if len(hits_head) != 1:
    fail("ligne d'en-tete introuvable")
old_head = lines[hits_head[0]]
if "31 640 lignes (version §8.110, 5 déc. 2026)" not in old_head:
    fail("format en-tete inattendu")
n_str = f"{n_final:,}".replace(",", " ")
lines[hits_head[0]] = old_head.replace(
    "31 640 lignes (version §8.110, 5 déc. 2026)",
    f"{n_str} lignes (version §8.112, 5 déc. 2026)")
print(f"en-tete -> {n_str} lignes (version §8.112)")

text2 = "\n".join(lines)
checks = {
    "completion": (text2.count(COMPLETION_LINE), 1),
    "titres doubles": (len(re.findall(r"^### 8\.8\.", text2, flags=re.M)), 0),
}
for num, _, _, _ in SECTIONS:
    checks[f"titre §{num}"] = (len(re.findall(rf"^### {re.escape(num)} ", text2, flags=re.M)), 1)
    checks[f"marqueur §{num}"] = (text2.count(f"— Fin de la §{num}. —"), 1)
for row in (117, 118):
    checks[f"ligne {row}"] = (len(re.findall(rf"^\| {row} \|", text2, flags=re.M)), 1)
bad = {k: v for k, v in checks.items() if v[0] != v[1]}
print("verifications :", checks)
if bad:
    fail(f"verification echouee : {bad}")

BACKUP.write_text(white, encoding="utf-8")
W.write_text(text2, encoding="utf-8")
print("livre blanc fusionne :", len(lines) - 1, "lignes, SHA", sha256(W))
print("FUSION FR §8.111-§8.112 TERMINEE")
