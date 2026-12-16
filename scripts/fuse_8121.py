#!/usr/bin/env python3
"""Fusion §8.119-§8.121 livre blanc PDAC v6 (FR). Modele fuse_8118.py."""
import hashlib, pathlib, re, sys
RUNS = pathlib.Path("/home/hatch/workspace/runs/pdac-v6")
GOAL = pathlib.Path("/home/hatch/workspace/goals/pdac-pseudo-time-validation-tlog28-cancer-project/files")
W = GOAL / "livre-blanc-pdac-v6.md"
BACKUP = W.with_suffix(".md.bak-8121")
SECTIONS = [
    ("8.119", RUNS / "section_8.119_gse310252_stratifie.md", "7b875321", 6),
    ("8.120", RUNS / "section_8.120_gse205154_stratifie.md", "ce778ec7", 8),
    ("8.121", RUNS / "section_8.121_veille_vopimetostat.md", "e3e4e4c5", 7),
]
ROWS_7 = [
    ("| 125 | 14 déc. 2026 | **GSE310252 au nul stratifié — INUTILISABLE, nommé (§8.119)** "
     "(audit machine avant tout gel : aucune étiquette par échantillon dans les données "
     "tenues ni dans le dépôt GEO — `!Sample_characteristics_ch1` = 1 valeur distincte "
     "sur 118, aucun fichier clinique déposé ; article source : PurIST agrégé seulement, "
     "variables cliniques en accès restreint Hartwig, hors budget zéro ; jointure "
     "démontrée exacte, max|diff| = 0,0) : 0 run, graines 12201–12400 intactes ; "
     "non-substitutions nommées (PurIST/Moffitt calculés par nous écartés, signatures "
     "contenant des flux analysés). Compte stratifié inchangé : **6 SOLIDE-stratifié / "
     "7 paires testées**, 8e paire nommée inutilisable ; registre ordinaire **8 SOLIDES "
     "/ 20 paires**. Détail au §8.119. |"),
    ("| 126 | 14 déc. 2026 | **Discrimination GSE205154 : nul stratifié sur le devenir "
     "métastatique — NON-stratifié à 200 nuls (§8.120)** (variable de devenir tenue : "
     "foie 58/218, poumon sans foie 18/218, ni l'un ni l'autre documenté 142/218 ; "
     "protocole gelé SHA `a97fe3e3…` avant tout run, lecture gelée ; déviation venue "
     "documentée : 16 graines sur GitHub après 4 redémarrages locaux, nuls identiques "
     "octet à octet) : réel maxsep 0,2123, rang 190/201, **30/200 = 15,0 %** sous le "
     "plancher 0,07 — NON-stratifié ; la sélection mesurée n'explique pas seule le NON "
     "ordinaire §8.117 ; capture vs cohorte non tranché. Registre ordinaire inchangé : "
     "**8 SOLIDES / 20 paires**. Détail au §8.120. |"),
    ("| 127 | 14 déc. 2026 | **Veille vopimetostat/daraxonrasib (§8.121)** (comparée à "
     "§8.114 du 5 déc., sources primaires) : **rien de clinique n'a bougé en 9 jours** — "
     "toujours aucun NCT de phase 3, aucune nouvelle donnée TNG462-C102 (dernier chiffre "
     "ORR 82 % = 18/22, coupure 20 août 2026), Canada toujours non soumis ; Europe : "
     "procédures nationales en cours (Norvège 7 déc., Pologne 10 déc., France droit "
     "commun HAS après refus de l'accès précoce par le laboratoire), aucun nouveau pays "
     "de disponibilité. Résultats trouvés dans la littérature, jamais prédits par le "
     "pipeline. Détail au §8.121. |"),
]
COMPLETION_LINE = ("Complété le 14 déc. 2026 avec les verdicts §8.119–§8.121 (GSE310252 "
                   "inutilisable au nul stratifié, nommé — compte stratifié 6/7 testées ; "
                   "GSE205154 NON-stratifié à 200 nuls, la sélection mesurée n'explique "
                   "pas seule le NON ordinaire ; veille vopimetostat : rien de clinique "
                   "n'a bougé en 9 jours).")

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
if len(lines) - 1 != 34721:
    fail(f"lignes attendues 34721, lues {len(lines) - 1}")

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

idx124 = [k for k, l in enumerate(lines) if l.startswith("| 124 |")]
if len(idx124) != 1:
    fail("ligne 124 §7")
lines[idx124[0] + 1:idx124[0] + 1] = ROWS_7

hits_comp = [k for k, l in enumerate(lines)
             if l.startswith("Complété le 5 déc. 2026 avec les verdicts §8.117–§8.118")]
if len(hits_comp) != 1:
    fail("completion §8.117-118")
lines.insert(hits_comp[0] + 1, COMPLETION_LINE)

# Niveaux de preuve : compte stratifié précisé (§8.119), discrimination §8.120
hits_niv = [k for k, l in enumerate(lines) if l.startswith("- **Niveaux de preuve** : A2-distrib 7/19")]
if len(hits_niv) != 1:
    fail("niveaux de preuve")
lines[hits_niv[0]] = ("- **Niveaux de preuve** : A2-distrib 7/19 paires PDAC (8/20 en comptant "
                      "HP35 ; lecture §8.101.7, dénominateur = 20 paires jugées : 7/20 et 8/20 ; "
                      "20e paire GSE205154 NON à 200 nuls, §8.117) contre A2 classique "
                      "13/20 — les deux lectures coexistent ; la distribution à 200 nuls est la "
                      "plus exigeante ; le nul stratifié (§8.106, §8.113) est le test le plus "
                      "dur à ce jour : 6/7 SOLIDES testables y survivent sous chaque variante, "
                      "ICGC non ; la 8e SOLIDE, GSE310252, est inutilisable au nul stratifié "
                      "faute d'étiquette par échantillon libre (§8.119) ; GSE205154 reste "
                      "NON-stratifié sur le devenir métastatique (30/200 sous le plancher, "
                      "§8.120) — la sélection mesurée n'explique pas seule son NON ordinaire ; "
                      "synthèse des 19 paires (§8.118) : aucun motif non circulaire fort, "
                      "H0 non rejeté.")

hits_s6 = [k for k, l in enumerate(lines) if l.startswith("| 8/20 SOLIDES à 200 nuls")]
if len(hits_s6) != 1:
    fail("ligne §6 solides")
lines[hits_s6[0]] = ("| 8/20 SOLIDES à 200 nuls (7/19 paires PDAC + HP35) | 20 paires × 200 "
                     "nuls, règle gelée §8.93 §4 ; 20e paire GSE205154 NON (§8.117) et "
                     "NON-stratifié sur le devenir (30/200, §8.120) ; nul stratifié : "
                     "6/7 SOLIDE-stratifié sous chaque variante (§8.113), ICGC "
                     "FRAGILE-stratifié, GSE310252 inutilisable faute d'étiquettes "
                     "libres (§8.119) ; synthèse §8.118 : aucun motif non circulaire fort "
                     "| Validation thérapeutique faite et échouée (§8.112) ; un jeu organoïde "
                     "libre n ≥ 40 avec AUC mesurée |")

hits_mat = [k for k, l in enumerate(lines) if l.startswith("Matrice complète des 17 paires")]
if len(hits_mat) != 1:
    fail("ligne matrice")
lines[hits_mat[0]] = ("Matrice complète des 17 paires (verdicts classique, à 10 et 200 nuls, "
                      "tests directs, survie) : voir §8.104 ; 18e paire GSE310252 : "
                      "§8.109–§8.110, stratifié inutilisable §8.119 ; 19e paire GSE181273 "
                      "FRAGILE : §8.115 ; 20e paire GSE205154 NON : §8.117, NON-stratifié "
                      "§8.120 ; synthèse des 19 paires : §8.118 ; veille "
                      "vopimetostat/daraxonrasib : §8.121 ; histogrammes réel contre nuls "
                      "des 17 paires : §8.108.")

hits_audit = [k for k, l in enumerate(lines)
              if l.startswith("- **Corrections de l'audit externe")]
if len(hits_audit) != 1:
    fail("puce audit")
NEW_S7 = [
    "- **§8.119 — GSE310252 au nul stratifié : INUTILISABLE, nommé**",
    "  (14 déc. 2026). Aucune étiquette par échantillon dans les",
    "  données libres (1 valeur distincte sur 118, aucun fichier",
    "  clinique déposé) ; 0 run, graines intactes. Compte stratifié :",
    "  6 SOLIDE-stratifié / 7 paires testées, 8e nommée inutilisable.",
    "- **§8.120 — Discrimination GSE205154 : NON-stratifié à 200 nuls**",
    "  (14 déc. 2026). Nul stratifié sur le devenir métastatique",
    "  (foie 58, poumon sans foie 18, ni l'un ni l'autre 142) : réel",
    "  0,2123, rang 190/201, 30/200 = 15,0 % sous le plancher. La",
    "  sélection mesurée n'explique pas seule le NON ordinaire",
    "  §8.117 ; capture vs cohorte non tranché.",
    "- **§8.121 — Veille vopimetostat/daraxonrasib** (14 déc. 2026).",
    "  Rien de clinique n'a bougé en 9 jours : aucun NCT de phase 3,",
    "  aucune nouvelle donnée, Canada non soumis ; Europe en",
    "  procédures. Trouvé dans la littérature, jamais prédit.",
]
lines[hits_audit[0]:hits_audit[0]] = NEW_S7

replace_block(lines, "8. 19e paire, nouvelle cohorte.", "*Fin du résumé exécutif",
              ["8. 19e paire, nouvelle cohorte. — Faite le 5 déc. 2026 (§8.115) :",
               "   GSE181273 FRAGILE à 200 nuls ; 20e paire faite le même jour",
               "   (§8.117) : GSE205154 NON à 200 nuls ; registre 8 SOLIDES / 20",
               "   paires jugées ; synthèse des 19 paires (§8.118) : aucun motif",
               "   non circulaire fort, H0 non rejeté. Suite faite le 14 déc.",
               "   2026 : GSE310252 inutilisable au nul stratifié, nommé",
               "   (§8.119) ; GSE205154 NON-stratifié sur le devenir",
               "   métastatique (§8.120) ; veille vopimetostat sans changement",
               "   clinique (§8.121). Une 21e paire exigerait une cohorte libre",
               "   nouvelle, critères gelés avant tout run.",
               "",
               "---",
               ""],
              "prochaines etapes")

hits_foot = [k for k, l in enumerate(lines) if "(§8.1–§8.118), `PROVENANCE_*.md`" in l]
if len(hits_foot) != 1:
    fail("pied resume")
lines[hits_foot[0]] = lines[hits_foot[0]].replace("(§8.1–§8.118)", "(§8.1–§8.121)")

n_final = len(lines) - 1
hits_head = [k for k, l in enumerate(lines)
             if l.startswith("Livre blanc : `livre-blanc-pdac-v6.md`,")]
if len(hits_head) != 1:
    fail("en-tete")
old_head = lines[hits_head[0]]
if "34 717 lignes (version §8.118, 5 déc. 2026)" not in old_head:
    fail("format en-tete")
n_str = f"{n_final:,}".replace(",", " ")
lines[hits_head[0]] = old_head.replace(
    "34 717 lignes (version §8.118, 5 déc. 2026)",
    f"{n_str} lignes (version §8.121, 14 déc. 2026)")

text2 = "\n".join(lines)
checks = {"completion": (text2.count(COMPLETION_LINE), 1)}
for num, _, _, _ in SECTIONS:
    checks[f"titre §{num}"] = (len(re.findall(rf"^### {re.escape(num)} ", text2, flags=re.M)), 1)
    checks[f"marqueur §{num}"] = (text2.count(f"— Fin de la §{num}. —"), 1)
for row in (125, 126, 127):
    checks[f"ligne {row}"] = (len(re.findall(rf"^\| {row} \|", text2, flags=re.M)), 1)
bad = {k: v for k, v in checks.items() if v[0] != v[1]}
print("verifications :", checks)
if bad:
    fail(f"verification echouee : {bad}")

BACKUP.write_text(white, encoding="utf-8")
W.write_text(text2, encoding="utf-8")
print("fusionne :", len(lines) - 1, "lignes, SHA", sha256(W))
print("FUSION FR §8.119-§8.121 TERMINEE")
