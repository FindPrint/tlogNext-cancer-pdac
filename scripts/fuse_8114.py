#!/usr/bin/env python3
"""Fusion des §8.113-§8.114 dans le livre blanc PDAC v6 (FR).

Sections inserees telles quelles avant l'ancre `### 8.5`, lignes
119-120 au §7, resume executif mis a jour (completion, compte
stratifie 6/7 sous chaque variante §8.113, axe MTAP/PRMT5 §8.114,
manques nommes corriges, §7 en cours, §8 prochaines etapes, pied
§8.1-§8.114, en-tete lignes/version). SHA verifies, sauvegarde
`.bak-8114`, zero titre double.
"""
import hashlib
import pathlib
import re
import sys

RUNS = pathlib.Path("/home/hatch/workspace/runs/pdac-v6")
GOAL = pathlib.Path("/home/hatch/workspace/goals/pdac-pseudo-time-validation-tlog28-cancer-project/files")
W = GOAL / "livre-blanc-pdac-v6.md"
BACKUP = W.with_suffix(".md.bak-8114")

SECTIONS = [
    ("8.113", RUNS / "section_8.113_gse313117_variantes_stratifiees.md", "92e9d286", 7),
    ("8.114", RUNS / "section_8.114_mtap_prmt5.md", "94230729", 8),
]

ROWS_7 = [
    ("| 119 | 5 déc. 2026 | **GSE313117 aux deux variantes stratifiées — SOLIDE-stratifié "
     "sous les deux variantes (§8.113)** (décision de Zackary 5 déc. 13h27 « Les deux "
     "variantes », protocole gelé 13h28 avant tout nul/run, SHA `e59d6001…` ; variante A "
     "strate `PurIST_tempus` 57/22 assumée comme étiquette externe, graines 11201–11400 ; "
     "variante B strate `PurIST_rnaseq` 72/7, minimum abaissé à 7 sur copie documentée du "
     "builder, graines 11401–11600 ; 380 runs GitHub run 47556301264 38/38 + ancre locale "
     "20/20, extraction et vérification indépendante écart 0) : A **197/200** nuls sous le "
     "plancher, rang 201/201, MC 25/200 nuls ≥ réel ; B **194/200**, rang 201/201, MC "
     "27/200 — compte stratifié **6/7 sous la variante A et 6/7 sous la variante B** ; "
     "historique §8.106 (5/6 testées) et §8.111 (inutilisable en l'état tenu) inchangés. "
     "Détail au §8.113. |"),
    ("| 120 | 5 déc. 2026 | **Axe MTAP/PRMT5 en profondeur (§8.114)** (protocole gelé avant "
     "exécution, SHA `90353954…`) : scan CRISPR génome entier par statut MTAP (DepMap 24Q4, "
     "17 916 gènes) — pan-cancer **PRMT5 rang 9** (diff −0,186, FDR 3,2×10⁻¹¹), WDR77 rang "
     "4, critère « hit de tête » atteint ; pancréas seul : 0 gène à FDR < 0,05, PRMT5 rang "
     "80, puissance n = 47 nommée ; délétion MTAP et survie TCGA plus courte (médianes 15,9 "
     "contre 22,5 mois, HR ajusté 1,78, pronostique seulement) ; inhibiteurs PRMT5 des "
     "écrans toujours négatifs même pan-cancer ; veille vopimetostat inchangée, toujours "
     "sans NCT de phase 3. Aucun remède démontré. Détail au §8.114. |"),
]

COMPLETION_LINE = ("Complété le 5 déc. 2026 avec les verdicts §8.113–§8.114 (GSE313117 "
                   "SOLIDE-stratifié sous les deux variantes, compte stratifié 6/7 sous "
                   "chaque variante ; axe MTAP/PRMT5 : PRMT5 hit de tête pan-cancer "
                   "rang 9/17 916, pas en pancréas seul).")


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
if len(lines) - 1 != 32149:
    fail(f"lignes attendues 32149, lues {len(lines) - 1}")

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

idx118 = [k for k, l in enumerate(lines) if l.startswith("| 118 |")]
if len(idx118) != 1:
    fail("ligne 118 du §7 introuvable")
lines[idx118[0] + 1:idx118[0] + 1] = ROWS_7
print("sections + lignes 119-120 inserees")

hits_comp = [k for k, l in enumerate(lines)
             if l.startswith("Complété le 5 déc. 2026 avec les verdicts §8.111–§8.112")]
if len(hits_comp) != 1:
    fail("ligne de completion §8.111-§8.112 introuvable")
lines.insert(hits_comp[0] + 1, COMPLETION_LINE)

# §6 matrice : compte stratifie 6/7 sous chaque variante
hits_s6 = [k for k, l in enumerate(lines) if l.startswith("| 8/18 SOLIDES à 200 nuls")]
if len(hits_s6) != 1:
    fail("ligne §6 solides introuvable")
lines[hits_s6[0]] = ("| 8/18 SOLIDES à 200 nuls (7/17 paires PDAC + HP35) | 18 paires × 200 "
                     "nuls, règle gelée §8.93 §4 ; nul stratifié : 6/7 SOLIDE-stratifié sous "
                     "chaque variante GSE313117 (§8.113), ICGC FRAGILE-stratifié | Validation "
                     "thérapeutique faite et échouée (§8.112) ; un jeu organoïde libre "
                     "n ≥ 40 avec AUC mesurée |")

hits_blocs = [k for k, l in enumerate(lines) if l.startswith("| Blocs de co-expression |")]
if len(hits_blocs) != 1:
    fail("ligne §6 blocs introuvable")
lines[hits_blocs[0]] = ("| Blocs de co-expression | 3 cohortes + 4e cœur, jamais dans les "
                        "nuls | Testés au nul stratifié sur les paires SOLIDES : 6/7 "
                        "survivent sous chaque variante (§8.113), ICGC tombe |")

hits_prmt5 = [k for k, l in enumerate(lines) if l.startswith("| PRMT5 suit MTAP |")]
if len(hits_prmt5) != 1:
    fail("ligne §6 PRMT5 introuvable")
lines[hits_prmt5[0]] = ("| PRMT5 suit MTAP | 4 confirmations + scan génome entier pan-cancer "
                        "rang 9/17 916 (§8.114) | Pancréas seul sous-puissant (n = 47) ; "
                        "DepMap plus récent |")

# §7 en cours : ajouter puces §8.113/§8.114 avant les corrections audit
hits_audit = [k for k, l in enumerate(lines)
              if l.startswith("- **Corrections de l'audit externe")]
if len(hits_audit) != 1:
    fail("puce corrections audit introuvable")
NEW_S7 = [
    "- **§8.113 — GSE313117 : SOLIDE-stratifié sous les deux variantes**",
    "  (5 déc. 2026). Décision de Zackary « Les deux variantes », protocole",
    "  gelé avant runs : A strate tempus 57/22, 197/200 sous le plancher,",
    "  rang 201/201 ; B strate rnaseq 72/7 minimum abaissé à 7, 194/200,",
    "  rang 201/201. Compte stratifié 6/7 sous chaque variante ; historique",
    "  §8.106 (5/6) et §8.111 (inutilisable en l'état tenu) inchangés.",
    "- **§8.114 — Axe MTAP/PRMT5 en profondeur** (5 déc. 2026). Scan CRISPR",
    "  génome entier : PRMT5 rang 9/17 916 pan-cancer (FDR 3,2×10⁻¹¹),",
    "  WDR77 rang 4 ; pancréas seul : rien à FDR < 0,05 (n = 47, puissance",
    "  nommée). Délétion MTAP : survie TCGA plus courte (HR ajusté 1,78,",
    "  pronostique seulement). Inhibiteurs PRMT5 des écrans : négatifs.",
    "  Veille vopimetostat inchangée, toujours sans NCT de phase 3.",
]
lines[hits_audit[0]:hits_audit[0]] = NEW_S7

replace_block(lines, "- **Manques nommés** :", "- **Kaggle** :",
              ["- **Manques nommés** : un jeu organoïde indépendant ≥ 40 lignées",
               "  avec expression traitée + AUC gemcitabine en dépôt libre (le test",
               "  ex vivo idéal, §8.112) ; expression DepMap des lignées et",
               "  réplication DepMap > 24Q4 pour l'axe MTAP/PRMT5 (§8.114) ;",
               "  alignement des trois copies de `build_pdf.py` (divergence nommée",
               "  §8.100)."],
              "puce manques nommes")

replace_block(lines, "5. Nuls stratifiés comme nuls secondaires.", "*Fin du résumé exécutif",
              ["5. Nuls stratifiés comme nuls secondaires. — Fait les 4–5 déc. 2026",
               "   (§8.106 : 5/6 SOLIDE-stratifié, ICGC FRAGILE-stratifié) ;",
               "   GSE313117 stratifié : inutilisable en l'état tenu (§8.111), puis",
               "   SOLIDE-stratifié sous les deux variantes décidées par Zackary",
               "   (§8.113) — compte stratifié 6/7 sous chaque variante.",
               "6. Validation pré-enregistrée sur variable thérapeutique mesurée. —",
               "   Faite le 5 déc. 2026 sur PRINCE (§8.112) : critère principal",
               "   échoué, le seuil ne sépare pas la réponse mesurée. Le test ex",
               "   vivo idéal attend un jeu organoïde libre n ≥ 40.",
               "7. Axe MTAP/PRMT5 en profondeur. — Fait le 5 déc. 2026 (§8.114) :",
               "   PRMT5 hit de tête pan-cancer (rang 9/17 916), pas en pancréas",
               "   seul ; prochain point de veille : phase 3 vopimetostat (NCT",
               "   attendu 1H 2027) et données de janvier 2027.",
               "",
               "---",
               ""],
              "§8 prochaines etapes")

hits_foot = [k for k, l in enumerate(lines) if "(§8.1–§8.112), `PROVENANCE_*.md`" in l]
if len(hits_foot) != 1:
    fail("pied de resume introuvable")
lines[hits_foot[0]] = lines[hits_foot[0]].replace("(§8.1–§8.112)", "(§8.1–§8.114)")

n_final = len(lines) - 1
hits_head = [k for k, l in enumerate(lines)
             if l.startswith("Livre blanc : `livre-blanc-pdac-v6.md`,")]
if len(hits_head) != 1:
    fail("ligne d'en-tete introuvable")
old_head = lines[hits_head[0]]
if "32 145 lignes (version §8.112, 5 déc. 2026)" not in old_head:
    fail("format en-tete inattendu")
n_str = f"{n_final:,}".replace(",", " ")
lines[hits_head[0]] = old_head.replace(
    "32 145 lignes (version §8.112, 5 déc. 2026)",
    f"{n_str} lignes (version §8.114, 5 déc. 2026)")
print(f"en-tete -> {n_str} lignes (version §8.114)")

text2 = "\n".join(lines)
checks = {
    "completion": (text2.count(COMPLETION_LINE), 1),
    "titres doubles": (len(re.findall(r"^### 8\.8\.", text2, flags=re.M)), 0),
}
for num, _, _, _ in SECTIONS:
    checks[f"titre §{num}"] = (len(re.findall(rf"^### {re.escape(num)} ", text2, flags=re.M)), 1)
    checks[f"marqueur §{num}"] = (text2.count(f"— Fin de la §{num}. —"), 1)
for row in (119, 120):
    checks[f"ligne {row}"] = (len(re.findall(rf"^\| {row} \|", text2, flags=re.M)), 1)
bad = {k: v for k, v in checks.items() if v[0] != v[1]}
print("verifications :", checks)
if bad:
    fail(f"verification echouee : {bad}")

BACKUP.write_text(white, encoding="utf-8")
W.write_text(text2, encoding="utf-8")
print("livre blanc fusionne :", len(lines) - 1, "lignes, SHA", sha256(W))
print("FUSION FR §8.113-§8.114 TERMINEE")
