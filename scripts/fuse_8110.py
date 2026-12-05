#!/usr/bin/env python3
"""Fusion des §8.106-§8.110 dans le livre blanc PDAC v6 (FR).

- §8.106-§8.110 : sections inserees telles quelles, dans l'ordre, avant
  l'ancre `### 8.5` (titres, sous-sections et marqueurs de fin deja en
  place dans les fichiers sources). Les histogrammes vivent dans la
  §8.108 autonome (17 figures) ; les blocs d'insertion par section
  (insertion_histogrammes.md) ne sont PAS aussi inseres, pour ne pas
  dupliquer les figures (avertissement du fichier d'insertion lui-meme).
- Lignes 112-116 au §7 (table Experiences), apres la ligne 111.
- Resume executif mis a jour : 8 paires SOLIDES sur 18, A2-distrib
  7/17 paires PDAC / 8/18 avec HP35 (lecture §8.101.7 nommee),
  A2 classique 13/18, correction ICGC au nul stratifie (§8.106,
  condition de renversement pre-ecrite), acces UE daraxonrasib et
  NCT vopimetostat au 4 dec. (§8.107), matrice §6, §7 en cours,
  §8 prochaines etapes, pied de resume §8.1-§8.110, en-tete lignes
  et version.

Regles : aucune modification du texte source des sections ; SHA
verifies avant ; sauvegarde `.bak-8110` avant ecriture ; zero titre
double, zero marqueur en double.
"""
import hashlib
import pathlib
import re
import sys

RUNS = pathlib.Path("/home/hatch/workspace/runs/pdac-v6")
GOAL = pathlib.Path("/home/hatch/workspace/goals/pdac-pseudo-time-validation-tlog28-cancer-project/files")
W = GOAL / "livre-blanc-pdac-v6.md"
BACKUP = W.with_suffix(".md.bak-8110")

SECTIONS = [
    ("8.106", RUNS / "section_8.106_nulls_stratifies.md",
     "5030941095684b5520ebb046bb60e26667c250371bb9068d6d425a1d7e004955", 8),
    ("8.107", RUNS / "section_8.107_vopimetostat_verification.md",
     "c7c313126b0b1d4e1913f0ab49933b31bc8e000c40f5342adca736ba1249d5d1", 9),
    ("8.108", RUNS / "section_8.108_histogrammes.md",
     "67db7bcd6b00e280231ed8dc2bec3586a7993ee9d21d82228ff8730f5e89d50b", 17),
    ("8.109", RUNS / "section_8.109_gse310252.md",
     "c97ee076347a4312b04a03fac3ec770a32a659968cde76aad1f0ccf2c4d8acec", 8),
    ("8.110", RUNS / "section_8.110_consolidation_gse310252_200nuls.md",
     "45716402b322962ffb6308c6639451a91ab868ee6f1406046688dc8168b09d49", 9),
]
EXPECTED_WHITE = "459d03b7d4c11af4be2faffcd8b969153637ae42e157c7f1477722fb8272dfe0"

ROWS_7 = [
    ("| 112 | 4–5 déc. 2026 | **Nuls stratifiés des paires SOLIDES (§8.106)** "
     "(protocole gelé 4 déc. 17h46 ; constructeur `build_null_895_stratifie.py` SHA `d93eb2f6…`, "
     "permutation dans les strates, contrôle et strate préservés ; 6 paires testables × 200 nuls "
     "stratifiés = 1 200 runs : GitHub run 47447394432, 114/114 jobs success, + ancre locale 60/60 ; "
     "GSE313117 inutilisable en l'état tenu, jamais forcé) : **5 SOLIDE-stratifié sur 6** — "
     "TCGA v4, IMMUNE_TCGA, GSE57495, HP35 à 200/200 nuls sous le plancher, rang 201/201 ; "
     "PARP_TCGA SOLIDE-stratifié à la limite exacte (190/200, marge zéro nul) ; **ICGC tombe "
     "FRAGILE-stratifié** (177/200 = 88,5 % sous le plancher, 4 nuls au-dessus du réel) — son "
     "SOLIDE ordinaire est relu comme porté par la structure de sous-type Bailey, résumé exécutif "
     "corrigé à cette fusion ; MC ne sépare pas sur les paires PDAC (13 à 83 nuls MC ≥ réel), "
     "seul HP35 sépare aussi en MC (0/200). Détail au §8.106. |"),
    ("| 113 | 4 déc. 2026 | **Vérification vopimetostat + daraxonrasib (§8.107)** "
     ": **NON CHANGÉ pour la combinaison** (aucune donnée nouvelle depuis l'ESMO 2026 ; phase 3 "
     "randomisée toujours sans numéro NCT au 4 déc. 2026 ; deux combinaisons PRMT5+RAS annoncées "
     "sans données) ; **CHANGÉ pour l'accès européen à daraxonrasib seul** (Italie 3 déc., "
     "Allemagne et Autriche 4 déc. 2026 — faits d'accès, pas d'efficacité) ; limite nommée : "
     "ClinicalTrials.gov inaccessible en lecture directe le 4 déc. (reCAPTCHA), absence de NCT "
     "sur communiqués, page pipeline Tango et inventaires datés. Détail au §8.107. |"),
    ("| 114 | 4 déc. 2026 | **Histogrammes réel contre nuls, 17 paires (§8.108)** "
     "(figure nommée manquante au §8.104 ; aucun run, aucun recalcul : 200 scores maxsep de nuls "
     "par paire, réel, médiane, p95, plancher réel − 0,07, verdict ; vérification automatisée "
     "98 nombres + 17 verdicts contre les tables tenues, écart 0 ; extraction complète des "
     "3 400 valeurs écrite ; contrôle visuel 3/17 ; 17 PNG, 2,92 Mo). Détail au §8.108. |"),
    ("| 115 | 4 déc. 2026 | **Dix-huitième paire GSE310252 — SOLIDE à 10 nuls (§8.109)** "
     "(118 tumeurs PDAC primaires réséquées, Dutch Pancreas Parel / Amsterdam UMC ; portes gelées "
     "passées : 12/12 gènes + KRAS, 118/118 cas complets, 0 NaN ; réel maxsep 0,4090 contre "
     "médiane des 10 nuls frais 0,2147 et p95 0,2614 ; 10/10 écarts > 0,07, plus petit +0,1308, "
     "rang 11/11 ; s42 0,1630, écart +0,2461 → A2 classique 13/18 ; tests directs Δρ médian "
     "+0,0557, 10/12 positifs ; MC réel 0,3611 sous le p95 MC des nuls, Delta 1,953 dans la "
     "distribution nulle — compagnons nommés, sans décider). Détail au §8.109. |"),
    ("| 116 | 4–5 déc. 2026 | **Consolidation GSE310252 à 200 nuls — SOLIDE (§8.110)** "
     "(protocole gelé 4 déc. 18h30 ; 190 nuls frais graines 12001–12190 : GitHub run 47453560189, "
     "18/18 jobs success, + 10 locaux ; réel 0,4090 > p95 des 200 nuls 0,3050 (+0,1040) et "
     "195/200 nuls sous le plancher (97,5 %, marge 5 nuls) ; rang 200/201, un nul au-dessus du "
     "réel (s12151, 0,5497), nommé ; le SOLIDE à 10 nuls tient — ni le renversement §8.101 ni "
     "celui §8.105 ; MC ne sépare pas (25/200 nuls MC ≥ réel) ; registre : 8 SOLIDES sur "
     "18 paires jugées à 200 nuls (7 PDAC + HP35), A2-distrib 7/17 paires PDAC / 8/18 avec "
     "HP35, A2 classique inchangé 13/18). Détail au §8.110. |"),
]

COMPLETION_LINE = ("Complété le 5 déc. 2026 avec les verdicts §8.106–§8.110 (nuls stratifiés : "
                   "5/6 SOLIDE-stratifié, ICGC FRAGILE-stratifié ; GSE310252 SOLIDE à 200 nuls, "
                   "18e paire).")

ROW_SOLIDES_NEW = ("| 8 paires SOLIDES à 200 nuls | GSE310252, GSE313117, GSE57495, HP35, ICGC, "
                   "IMMUNE_TCGA, PARP_TCGA, TCGA_v4 — sur 18 paires jugées à 200 nuls, 200 nuls "
                   "par paire (GSE184585 FRAGILE, §8.101) ; au nul stratifié (§8.106), 5 des "
                   "6 SOLIDES testables survivent, ICGC tombe FRAGILE-stratifié (88,5 % sous le "
                   "plancher), PARP_TCGA passe à la limite exacte (190/200), GSE313117 non testé "
                   "en stratifié | §8.98, §8.101, §8.105, §8.106, §8.110 |")

ROW_A2_NEW = ("| A2 classique : 13/18 | Registre des paires dont l'écart réel − nul graine 42 "
              "dépasse 0,07 ; dernière entrée : GSE310252 (+0,2461, 4 déc. 2026), LOO pire cas "
              "12/17 | §8.71–§8.109 |")

BULLET_NIVEAUX_NEW = ("- **Niveaux de preuve** : A2-distrib 7/17 paires PDAC (8/18 en comptant "
                      "HP35 ; lecture §8.101.7, dénominateur = 18 paires jugées : 7/18 et 8/18 ; "
                      "§8.98 + §8.101 + §8.105 + §8.110) contre A2 classique 13/18 — les deux "
                      "lectures coexistent ; la distribution à 200 nuls est la plus exigeante ; "
                      "le nul stratifié (§8.106) est le test le plus dur à ce jour : 5/6 "
                      "SOLIDES testables y survivent, ICGC non.")

ROW_S6_BLOCS_NEW = ("| Blocs de co-expression | 3 cohortes + 4e cœur, jamais dans les nuls | "
                    "Testés au nul stratifié sur les paires SOLIDES (§8.106) : 5/6 survivent, "
                    "ICGC tombe ; reste GSE313117 stratifié |")

ROW_S6_SOLIDES_NEW = ("| 8/18 SOLIDES à 200 nuls (7/17 paires PDAC + HP35) | 18 paires × 200 "
                      "nuls, règle gelée §8.93 §4 ; nul stratifié §8.106 : 5/6 testables "
                      "survivent, ICGC FRAGILE-stratifié | GSE313117 au nul stratifié ; "
                      "validation sur variable thérapeutique mesurée |")

MATRICE_LINE_NEW = ("Matrice complète des 17 paires (verdicts classique, à 10 et 200 nuls, tests "
                    "directs, survie) : voir §8.104 ; 18e paire GSE310252 : §8.109–§8.110 ; "
                    "histogrammes réel contre nuls des 17 paires : §8.108.")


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


def replace_block(lines, start_anchor, end_anchor, new_block, what):
    """Remplace les lignes de start_anchor (incluse) a end_anchor (exclue)."""
    starts = [k for k, l in enumerate(lines) if l.startswith(start_anchor)]
    ends = [k for k, l in enumerate(lines) if l.startswith(end_anchor)]
    if len(starts) != 1 or len(ends) != 1 or ends[0] <= starts[0]:
        fail(f"{what} : ancres introuvables ou ambigues ({len(starts)}/{len(ends)})")
    lines[starts[0]:ends[0]] = new_block
    return starts[0]


# --- 1. Verifications d'entree -------------------------------------------
white = W.read_text(encoding="utf-8")
lines = white.split("\n")
print("livre blanc avant fusion:", len(lines) - 1, "lignes, SHA", sha256(W)[:16])
if sha256(W) != EXPECTED_WHITE:
    fail("SHA du livre blanc != attendu 459d03b7...")
if len(lines) - 1 != 29859:
    fail(f"lignes attendues 29859, lues {len(lines) - 1}")

sec_blocks = []
for num, path, exp_sha, exp_sub in SECTIONS:
    if sha256(path) != exp_sha:
        fail(f"SHA section §{num} != attendu")
    sec_lines = path.read_text(encoding="utf-8").split("\n")
    while sec_lines and sec_lines[-1] == "":
        sec_lines.pop()
    if not sec_lines[0].startswith(f"### {num} "):
        fail(f"titre §{num} inattendu : {sec_lines[0][:60]}")
    if sec_lines[-1] != f"— Fin de la §{num}. —":
        fail(f"marqueur de fin §{num} absent")
    n_sub = sum(1 for l in sec_lines if re.match(rf"^## {re.escape(num)}\.\d+ ", l))
    if n_sub != exp_sub:
        fail(f"sous-sections §{num} : {n_sub}, {exp_sub} attendues")
    print(f"section §{num} OK : {len(sec_lines)} lignes, {n_sub} sous-sections")
    sec_blocks.append(sec_lines)

# --- 2. Insertion avant l'ancre §8.5 --------------------------------------
hits85 = [k for k, l in enumerate(lines) if re.match(r"^### 8\.5 ", l)]
if len(hits85) != 1:
    fail(f"ancre §8.5 : {len(hits85)} occurrences, 1 attendue")
insert = []
for block in sec_blocks:
    insert += block + [""]
lines[hits85[0]:hits85[0]] = insert
print("§8.106-§8.110 inserees avant l'ancre §8.5")

# --- 3. Lignes 112-116 au §7 ----------------------------------------------
idx111 = None
for k, l in enumerate(lines):
    if l.startswith("| 111 |"):
        idx111 = k
        break
if idx111 is None:
    fail("ligne 111 du §7 introuvable")
lines[idx111 + 1:idx111 + 1] = ROWS_7
print("lignes 112-116 du §7 ajoutees")

# --- 4. Resume executif ----------------------------------------------------
replace_unique(lines, "| 7 paires SOLIDES à 200 nuls |", ROW_SOLIDES_NEW, "ligne Ce qui tient")
replace_unique(lines, "| A2 classique : 12/17 |", ROW_A2_NEW, "ligne A2 classique")
replace_unique(lines, "- **Niveaux de preuve** :", BULLET_NIVEAUX_NEW, "puce Niveaux de preuve")
replace_unique(lines, "| Blocs de co-expression |", ROW_S6_BLOCS_NEW, "ligne §6 blocs")
replace_unique(lines, "| 7/17 SOLIDES à 200 nuls (6/17 paires PDAC + HP35) |",
               ROW_S6_SOLIDES_NEW, "ligne §6 solides")
replace_unique(lines, "Matrice complète des 17 paires", MATRICE_LINE_NEW, "ligne matrice §6")

hits_comp = [k for k, l in enumerate(lines)
             if l.startswith("Complété le 28 nov. 2026 avec le verdict §8.105")]
if len(hits_comp) != 1:
    fail(f"ligne de completion §8.105 : {len(hits_comp)} occurrences, 1 attendue")
lines.insert(hits_comp[0] + 1, COMPLETION_LINE)
print("resume executif : remplacements de lignes + completion §8.106-§8.110")

# §5 daraxonrasib : acces UE debut dec.
hits_dara = [k for k, l in enumerate(lines)
             if l.strip().endswith("européenne le 16 nov. 2026 ; première ligne en cours (ORR 60,7 %,")]
if len(hits_dara) != 1:
    fail(f"ligne daraxonrasib §5 : {len(hits_dara)} occurrences, 1 attendue")
lines[hits_dara[0]] = lines[hits_dara[0]].replace(
    "européenne le 16 nov. 2026 ; première ligne en cours (ORR 60,7 %,",
    "européenne le 16 nov. 2026, accès Italie/Allemagne/Autriche début déc. 2026 (§8.107) ; "
    "première ligne en cours (ORR 60,7 %,")

# §5 vopimetostat : NCT au 4 dec.
hits_vopi = [k for k, l in enumerate(lines) if "toujours sans" in l and "numéro NCT" in l]
if len(hits_vopi) != 1:
    fail(f"lignes NCT §5 : {len(hits_vopi)} occurrences, 1 attendue")
k = hits_vopi[0]
lines[k] = lines[k].replace("**toujours sans", "**toujours sans")
lines[k + 1] = lines[k + 1].replace("numéro NCT au 21 nov. 2026** (vérifié §8.92).",
                                    "numéro NCT au 4 déc. 2026** (vérifié §8.107).")
if "4 déc. 2026" not in lines[k + 1]:
    fail("remplacement NCT §5 non applique")
print("resume executif §5 : daraxonrasib UE + NCT au 4 dec.")

# §7 en cours : remplacer les puces §8.101/§8.102/§8.103 par §8.106-§8.110
NEW_S7 = [
    "- **§8.106 — Nuls stratifiés : 5/6 SOLIDE-stratifié, ICGC FRAGILE-stratifié**",
    "  (4–5 déc. 2026). 1 200 runs (GitHub 114/114 jobs + ancre locale 60/60).",
    "  TCGA v4, IMMUNE_TCGA, GSE57495, HP35 : 200/200 nuls stratifiés sous le",
    "  plancher. PARP_TCGA : 190/200, limite exacte, marge zéro nul. ICGC :",
    "  177/200 (88,5 %), 4 nuls au-dessus du réel — son SOLIDE ordinaire est",
    "  relu comme porté par la structure de sous-type Bailey. GSE313117 non",
    "  testé en stratifié (inutilisable en l'état tenu, jamais forcé).",
    "- **§8.107 — Vopimetostat + daraxonrasib : NON CHANGÉ pour la combinaison**",
    "  (4 déc. 2026) ; accès européen à daraxonrasib seul : Italie 3 déc.,",
    "  Allemagne et Autriche 4 déc. 2026. Phase 3 toujours sans numéro NCT.",
    "- **§8.108 — Histogrammes réel contre nuls des 17 paires** (4 déc. 2026) :",
    "  figure nommée manquante au §8.104, produite sans run ni recalcul,",
    "  vérification écart 0 (98 nombres + 17 verdicts).",
    "- **§8.109–§8.110 — GSE310252, 18e paire, SOLIDE à 10 puis 200 nuls**",
    "  (4–5 déc. 2026). Réel 0,4090, p95 des 200 nuls 0,3050, 195/200 sous le",
    "  plancher, rang 200/201 (un nul au-dessus, nommé). Registre : 8 SOLIDES",
    "  sur 18 paires jugées à 200 nuls (7 PDAC + HP35) ; A2 classique 13/18.",
]
replace_block(lines, "- **§8.101 — GSE184585, FRAGILE à 200 nuls**",
              "- **Corrections de l'audit externe", NEW_S7, "puces §7 en cours")

# Manques nommes : nuls stratifies faits sauf GSE313117 ; traduction faite
replace_block(lines, "- **Manques nommés** :", "- **Kaggle** :",
              ["- **Manques nommés** : GSE313117 au nul stratifié (fichier clinique",
               "  PurIST déposé non tenu ; graines de réserve 11201–11400, addendum",
               "  gelé requis) ; validation pré-enregistrée sur une variable",
               "  thérapeutique mesurée (ex. réponse à la gemcitabine en organoïdes",
               "  indépendants) ; alignement des trois copies de `build_pdf.py`",
               "  (divergence nommée §8.100)."],
              "puce manques nommes")

# §8 prochaines etapes
replace_block(lines, "1. Terminer §8.101", "*Fin du résumé exécutif",
              ["1. Terminer §8.101 (local + GitHub), agréger, compléter ce résumé. — Fait le 28 nov. 2026 : FRAGILE à 200 nuls.",
               "2. Publier §8.101 + §8.102 + §8.103 ensemble (fusion, PDF, poussée,",
               "   Release) avec les corrections de l'audit. — Fait le 28 nov. 2026.",
               "3. Consolider GSE313117 à 200 nuls (décisif pour FRAGILE → SOLIDE).",
               "   — Fait le 28 nov. 2026 : SOLIDE (§8.105).",
               "4. Poster l'archive du lot §8.98 (2 850 nuls, ~2,3 Go, ~46 morceaux)",
               "   en Release dédiée. — Fait le 27 nov. 2026 (Release v6.2-8.98-nulls-2850, 46 actifs).",
               "5. Nuls stratifiés comme nuls secondaires. — Fait les 4–5 déc. 2026",
               "   (§8.106 : 5/6 SOLIDE-stratifié, ICGC FRAGILE-stratifié) ; reste",
               "   GSE313117 stratifié (fichier clinique à récupérer et hacher,",
               "   addendum gelé).",
               "6. Lancer la validation pré-enregistrée sur variable thérapeutique",
               "   mesurée (organoïdes indépendants) — l'étape la plus forte selon",
               "   l'audit externe, toujours ouverte.",
               "",
               "---",
               ""],
              "§8 prochaines etapes")

# Pied du resume
hits_foot = [k for k, l in enumerate(lines) if "(§8.1–§8.103), `PROVENANCE_*.md`" in l]
if len(hits_foot) != 1:
    fail(f"pied de resume : {len(hits_foot)} occurrences, 1 attendue")
lines[hits_foot[0]] = lines[hits_foot[0]].replace("(§8.1–§8.103)", "(§8.1–§8.110)")
print("resume executif §7/§8/pied mis a jour")

# --- 5. En-tete : nombre de lignes et version ------------------------------
n_final = len(lines) - 1
hits_head = [k for k, l in enumerate(lines)
             if l.startswith("Livre blanc : `livre-blanc-pdac-v6.md`,")]
if len(hits_head) != 1:
    fail(f"ligne d'en-tete : {len(hits_head)} occurrences, 1 attendue")
old_head = lines[hits_head[0]]
if "29 855 lignes (version §8.105, 28 nov. 2026)" not in old_head:
    fail("format de la ligne d'en-tete inattendu")
n_str = f"{n_final:,}".replace(",", " ")
lines[hits_head[0]] = old_head.replace(
    "29 855 lignes (version §8.105, 28 nov. 2026)",
    f"{n_str} lignes (version §8.110, 5 déc. 2026)")
print(f"en-tete -> {n_str} lignes (version §8.110, 5 déc. 2026)")

# --- 6. Verifications post-fusion -----------------------------------------
text2 = "\n".join(lines)
checks = {
    "titres doubles": (len(re.findall(r"^### 8\.8\.", text2, flags=re.M)), 0),
    "completion": (text2.count(COMPLETION_LINE), 1),
    "solides 8": (text2.count("8 paires SOLIDES à 200 nuls"), 1),
    "a2 13/18": (text2.count("| A2 classique : 13/18 |"), 1),
    "niveaux": (text2.count("A2-distrib 7/17 paires PDAC (8/18 en comptant"), 1),
    "s6 solides": (text2.count("8/18 SOLIDES à 200 nuls (7/17 paires PDAC + HP35)"), 1),
    "anciennes solides 7": (text2.count("| 7 paires SOLIDES à 200 nuls |"), 0),
    "ancien a2": (text2.count("| A2 classique : 12/17 |"), 0),
    "ancien s6": (text2.count("7/17 SOLIDES à 200 nuls (6/17 paires PDAC + HP35)"), 0),
    "images histogrammes": (text2.count("figures/histogrammes/fig_"), 17),
}
for num, _, _, _ in SECTIONS:
    checks[f"titre §{num}"] = (len(re.findall(rf"^### {re.escape(num)} ", text2, flags=re.M)), 1)
    checks[f"marqueur §{num}"] = (text2.count(f"— Fin de la §{num}. —"), 1)
for row in (112, 113, 114, 115, 116):
    checks[f"ligne {row}"] = (len(re.findall(rf"^\| {row} \|", text2, flags=re.M)), 1)
bad = {k: v for k, v in checks.items() if v[0] != v[1]}
print("verifications :", checks)
if bad:
    fail(f"verification post-fusion echouee : {bad}")

# --- 7. Ecriture ------------------------------------------------------------
BACKUP.write_text(white, encoding="utf-8")
W.write_text(text2, encoding="utf-8")
print("sauvegarde :", BACKUP)
print("livre blanc fusionne :", len(lines) - 1, "lignes, SHA", sha256(W))
print("FUSION FR TERMINEE")
