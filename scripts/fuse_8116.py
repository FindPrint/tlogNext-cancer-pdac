#!/usr/bin/env python3
"""Fusion §8.115-§8.116 livre blanc PDAC v6 (FR). Modele fuse_8114.py."""
import hashlib, pathlib, re, sys
RUNS = pathlib.Path("/home/hatch/workspace/runs/pdac-v6")
GOAL = pathlib.Path("/home/hatch/workspace/goals/pdac-pseudo-time-validation-tlog28-cancer-project/files")
W = GOAL / "livre-blanc-pdac-v6.md"
BACKUP = W.with_suffix(".md.bak-8116")
SECTIONS = [
    ("8.115", RUNS / "section_8.115_gse181273.md", "7515c6f0", 8),
    ("8.116", RUNS / "section_8.116_mtap_200nuls.md", "3f5ccd4c", 8),
]
ROWS_7 = [
    ("| 121 | 5 déc. 2026 | **19e paire GSE181273 — FRAGILE à 200 nuls (§8.115)** "
     "(61 tumeurs FFPE stade I/II, Fudan ; choix avant tout run, protocole gelé SHA "
     "`1e51ff27…`, consolidation inconditionnelle ; porte FRAGILE à 10 nuls puis 180 runs "
     "GitHub + ancre locale) : réel maxsep 0,3932 > p95 des 200 nuls 0,3434, rang 201/201, "
     "mais **183/200 = 91,5 %** sous le plancher 0,07, sous les 95 % exigés — FRAGILE ; "
     "MC 6/200 nuls ≥ réel, rapporté, ne décide pas. Registre : **8 SOLIDES / 19 paires "
     "jugées à 200 nuls** (7 PDAC + HP35). Détail au §8.115. |"),
    ("| 122 | 5 déc. 2026 | **Consolidation de la série MTAP à 200 nuls — SOLIDE sur "
     "S_sep (§8.116)** (protocole gelé SHA `5c99cfff…` ; pool 13 nuls existants §8.46/§8.50 "
     "+ 187 frais graines 11801–11987 ; lecture registre gelée : pas une paire indépendante, "
     "hors registre) : réel S_sep 0,3378 > p95 0,2663, **191/200 = 95,5 %** sous le "
     "plancher, rang 201/201 ; maxsep secondaire SOLIDE aussi au seuil exact 190/200 ; "
     "MC 55/200 ne sépare pas. Registre inchangé par cette piste. Détail au §8.116. |"),
]
COMPLETION_LINE = ("Complété le 5 déc. 2026 avec les verdicts §8.115–§8.116 (19e paire "
                   "GSE181273 FRAGILE à 200 nuls, registre 8 SOLIDES / 19 paires jugées ; "
                   "consolidation MTAP SOLIDE sur S_sep à 200 nuls, hors registre).")

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def fail(msg):
    print("ERREUR:", msg, file=sys.stderr); sys.exit(1)

def replace_block(lines, start_anchor, end_anchor, new_block, what):
    starts = [k for k, l in enumerate(lines) if l.startswith(start_anchor)]
    ends = [k for k, l in enumerate(lines) if l.startswith(end_anchor)]
    if len(starts) != 1 or len(ends) != 1 or ends[0] <= starts[0]:
        fail(f"{what} : ancres {len(starts)}/{len(ends)}")
    lines[starts[0]:ends[0]] = new_block

white = W.read_text(encoding="utf-8")
lines = white.split("\n")
print("avant fusion:", len(lines) - 1, "lignes, SHA", sha256(W)[:16])
if len(lines) - 1 != 32631:
    fail(f"lignes attendues 32631, lues {len(lines) - 1}")

sec_blocks = []
for num, path, exp_prefix, exp_sub in SECTIONS:
    if not sha256(path).startswith(exp_prefix):
        fail(f"SHA section §{num}")
    sec_lines = path.read_text(encoding="utf-8").split("\n")
    while sec_lines and sec_lines[-1] == "":
        sec_lines.pop()
    if not sec_lines[0].startswith(f"### {num} "):
        fail(f"titre §{num}")
    if sec_lines[-1] != f"— Fin de la §{num}. —":
        fail(f"marqueur §{num}")
    n_sub = sum(1 for l in sec_lines if re.match(rf"^## {re.escape(num)}\.\d+ ", l))
    if n_sub != exp_sub:
        fail(f"sous-sections §{num} : {n_sub} != {exp_sub}")
    print(f"section §{num} OK : {len(sec_lines)} lignes")
    sec_blocks.append(sec_lines)

hits85 = [k for k, l in enumerate(lines) if re.match(r"^### 8\.5 ", l)]
if len(hits85) != 1:
    fail("ancre §8.5")
insert = []
for block in sec_blocks:
    insert += block + [""]
lines[hits85[0]:hits85[0]] = insert

idx120 = [k for k, l in enumerate(lines) if l.startswith("| 120 |")]
if len(idx120) != 1:
    fail("ligne 120 §7")
lines[idx120[0] + 1:idx120[0] + 1] = ROWS_7

hits_comp = [k for k, l in enumerate(lines)
             if l.startswith("Complété le 5 déc. 2026 avec les verdicts §8.113–§8.114")]
if len(hits_comp) != 1:
    fail("completion §8.113-114")
lines.insert(hits_comp[0] + 1, COMPLETION_LINE)

# Niveaux de preuve : registre 8/19
hits_niv = [k for k, l in enumerate(lines) if l.startswith("- **Niveaux de preuve** : A2-distrib 7/17")]
if len(hits_niv) != 1:
    fail("niveaux de preuve")
lines[hits_niv[0]] = ("- **Niveaux de preuve** : A2-distrib 7/18 paires PDAC (8/19 en comptant "
                      "HP35 ; lecture §8.101.7, dénominateur = 19 paires jugées : 7/19 et 8/19 ; "
                      "19e paire GSE181273 FRAGILE à 200 nuls, §8.115) contre A2 classique "
                      "13/19 — les deux lectures coexistent ; la distribution à 200 nuls est la "
                      "plus exigeante ; le nul stratifié (§8.106, §8.113) est le test le plus "
                      "dur à ce jour : 6/7 SOLIDES testables y survivent sous chaque variante, "
                      "ICGC non.")

hits_s6 = [k for k, l in enumerate(lines) if l.startswith("| 8/18 SOLIDES à 200 nuls")]
if len(hits_s6) != 1:
    fail("ligne §6 solides")
lines[hits_s6[0]] = ("| 8/19 SOLIDES à 200 nuls (7/18 paires PDAC + HP35) | 19 paires × 200 "
                     "nuls, règle gelée §8.93 §4 ; 19e paire GSE181273 FRAGILE (§8.115) ; nul "
                     "stratifié : 6/7 SOLIDE-stratifié sous chaque variante (§8.113), ICGC "
                     "FRAGILE-stratifié | Validation thérapeutique faite et échouée (§8.112) ; "
                     "un jeu organoïde libre n ≥ 40 avec AUC mesurée |")

hits_pas = [k for k, l in enumerate(lines) if l.startswith("| Pas de niveau MTAP |")]
if len(hits_pas) != 1:
    fail("ligne pas MTAP")
lines[hits_pas[0]] = ("| Pas de niveau MTAP | Consolidé à 200 nuls : SOLIDE sur S_sep, "
                      "191/200 sous le plancher (§8.116, hors registre) | Nuls stratifiés, "
                      "autre métrique de pas |")

hits_mat = [k for k, l in enumerate(lines) if l.startswith("Matrice complète des 17 paires")]
if len(hits_mat) != 1:
    fail("ligne matrice")
lines[hits_mat[0]] = ("Matrice complète des 17 paires (verdicts classique, à 10 et 200 nuls, "
                      "tests directs, survie) : voir §8.104 ; 18e paire GSE310252 : "
                      "§8.109–§8.110 ; 19e paire GSE181273 FRAGILE : §8.115 ; histogrammes "
                      "réel contre nuls des 17 paires : §8.108.")

hits_audit = [k for k, l in enumerate(lines)
              if l.startswith("- **Corrections de l'audit externe")]
if len(hits_audit) != 1:
    fail("puce audit")
NEW_S7 = [
    "- **§8.115 — 19e paire GSE181273 : FRAGILE à 200 nuls** (5 déc. 2026).",
    "  61 tumeurs FFPE stade I/II (Fudan), choix et protocole gelés avant",
    "  tout run : réel maxsep 0,3932, rang 201/201, p95 des nuls 0,3434,",
    "  mais 183/200 = 91,5 % sous le plancher, sous les 95 % exigés.",
    "  Registre : 8 SOLIDES / 19 paires jugées à 200 nuls (7 PDAC + HP35).",
    "- **§8.116 — Consolidation MTAP à 200 nuls : SOLIDE sur S_sep**",
    "  (5 déc. 2026). Réel 0,3378, p95 0,2663, 191/200 = 95,5 % sous le",
    "  plancher, rang 201/201 ; maxsep secondaire au seuil exact 190/200 ;",
    "  MC 55/200 ne sépare pas. Hors registre (même cohorte/flux que",
    "  TCGA v4), lecture gelée avant runs.",
]
lines[hits_audit[0]:hits_audit[0]] = NEW_S7

replace_block(lines, "7. Axe MTAP/PRMT5 en profondeur.", "*Fin du résumé exécutif",
              ["7. Axe MTAP/PRMT5 en profondeur. — Fait le 5 déc. 2026 (§8.114) :",
               "   PRMT5 hit de tête pan-cancer (rang 9/17 916), pas en pancréas",
               "   seul ; consolidation de la série MTAP à 200 nuls faite le même",
               "   jour (§8.116) : SOLIDE sur S_sep, hors registre. Prochain point",
               "   de veille : phase 3 vopimetostat (NCT attendu 1H 2027) et",
               "   données de janvier 2027.",
               "8. 19e paire, nouvelle cohorte. — Faite le 5 déc. 2026 (§8.115) :",
               "   GSE181273 FRAGILE à 200 nuls ; registre 8 SOLIDES / 19 paires",
               "   jugées. Une 20e paire exigerait une cohorte libre nouvelle,",
               "   critères gelés avant tout run.",
               "",
               "---",
               ""],
              "prochaines etapes")

hits_foot = [k for k, l in enumerate(lines) if "(§8.1–§8.114), `PROVENANCE_*.md`" in l]
if len(hits_foot) != 1:
    fail("pied resume")
lines[hits_foot[0]] = lines[hits_foot[0]].replace("(§8.1–§8.114)", "(§8.1–§8.116)")

n_final = len(lines) - 1
hits_head = [k for k, l in enumerate(lines)
             if l.startswith("Livre blanc : `livre-blanc-pdac-v6.md`,")]
if len(hits_head) != 1:
    fail("en-tete")
old_head = lines[hits_head[0]]
if "32 627 lignes (version §8.114, 5 déc. 2026)" not in old_head:
    fail("format en-tete")
n_str = f"{n_final:,}".replace(",", " ")
lines[hits_head[0]] = old_head.replace(
    "32 627 lignes (version §8.114, 5 déc. 2026)",
    f"{n_str} lignes (version §8.116, 5 déc. 2026)")

text2 = "\n".join(lines)
checks = {"completion": (text2.count(COMPLETION_LINE), 1)}
for num, _, _, _ in SECTIONS:
    checks[f"titre §{num}"] = (len(re.findall(rf"^### {re.escape(num)} ", text2, flags=re.M)), 1)
    checks[f"marqueur §{num}"] = (text2.count(f"— Fin de la §{num}. —"), 1)
for row in (121, 122):
    checks[f"ligne {row}"] = (len(re.findall(rf"^\| {row} \|", text2, flags=re.M)), 1)
bad = {k: v for k, v in checks.items() if v[0] != v[1]}
print("verifications :", checks)
if bad:
    fail(f"verification echouee : {bad}")

BACKUP.write_text(white, encoding="utf-8")
W.write_text(text2, encoding="utf-8")
print("fusionne :", len(lines) - 1, "lignes, SHA", sha256(W))
print("FUSION FR §8.115-§8.116 TERMINEE")
