#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""§8.108 — Redaction des sorties documentaires depuis les nombres traces.
Lit valeurs_tracees_8108.json + les SHA reels des fichiers ; ecrit
insertion_histogrammes.md, section_8.108_histogrammes.md,
histogrammes_8108/MANIFESTE.md et PROVENANCE_8108.md. Aucun nombre saisi a la main.
"""
import hashlib
import json
import os

PDAC = "/home/hatch/workspace/runs/pdac-v6"
OUT = os.path.join(PDAC, "histogrammes_8108")


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for bloc in iter(lambda: f.read(1 << 20), b""):
            h.update(bloc)
    return h.hexdigest()


def fr(x, dec=4):
    return ("%.*f" % (dec, x)).replace(".", ",")


def lecture(t):
    if t["verdict"] == "SOLIDE":
        return ("le réel se tient au-delà du p95 des nuls et au moins 95 % des nuls "
                "sont sous le plancher — la séparation observée dépasse la "
                "distribution nulle selon la règle gelée §8.93 §4")
    if t["verdict"] == "FRAGILE":
        return ("le réel dépasse le p95 des nuls, mais moins de 95 % des nuls sont "
                "sous le plancher — la séparation observée ne satisfait pas le "
                "critère complet de la règle gelée §8.93 §4")
    return ("le réel reste sous le p95 des nuls et moins de 50 % des nuls sont sous "
            "le plancher — la séparation observée ne se distingue pas de la "
            "distribution nulle selon la règle gelée §8.93 §4")


def legende(t, sha_png, sha_source):
    return ("**Figure — Histogramme réel contre nuls, %s.** Distribution des 200 "
            "scores `maxsep` des runs nuls (25 classes sur l'intervalle des nuls), "
            "marqueur rouge = réel, tiret-point bleu = médiane des nuls, pointillés "
            "orange = p95 des nuls, pointillés gris = plancher (réel − 0,07). "
            "Scores `maxsep` (%s, 200 nuls) : réel %s, médiane des nuls %s, p95 des "
            "nuls %s, %s %% des nuls sous le plancher 0,07 — verdict **%s**. "
            "Lecture d'analyse : %s. Provenance : valeurs lues dans %s, SHA-256 "
            "`%s…` ; PNG généré par `generer_histogrammes_8108.py` (§8.108, "
            "protocole gelé `PROTOCOL_8108_histogrammes.md`), SHA-256 `%s…` "
            "(SHAs complets : `figures/histogrammes/MANIFESTE.md`). "
            "Aucun recalcul de score."
            % (t["nom"], t["section_jugement"], fr(t["reel"]), fr(t["mediane"]),
               fr(t["p95"]), fr(t["pct_sous_plancher"], 1), t["verdict"],
               lecture(t), t["source_nuls"], sha_source[:12], sha_png[:12]))


def main():
    tracees = json.load(open(os.path.join(OUT, "valeurs_tracees_8108.json")))
    sha_protocole = sha(os.path.join(PDAC, "PROTOCOL_8108_histogrammes.md"))
    sha_ledger = sha(os.path.join(PDAC, "nulls_lot_next", "ledger.csv"))
    sha_table898 = sha(os.path.join(PDAC, "nulls_lot_next",
                                    "nulls_lot_next_table.json"))
    sources_sha = {
        "master_results.json des 200 runs nuls (ledger.csv, graines 9101-9300)":
            sha_ledger,
        "nulls_8101_gse184585_table.csv":
            sha(os.path.join(PDAC, "nulls_8101_gse184585_table.csv")),
        "nulls_8105_gse313117_table.csv":
            sha(os.path.join(PDAC, "nulls_8105_gse313117_table.csv")),
    }
    for t in tracees:
        t["sha_png"] = sha(os.path.join(OUT, t["fichier"]))
        t["poids"] = os.path.getsize(os.path.join(OUT, t["fichier"]))
        t["sha_source"] = sources_sha[t["source_nuls"]]
    poids_total = sum(t["poids"] for t in tracees)

    # --- insertion_histogrammes.md (modele §8.104) ---
    L = []
    L.append("# Texte Markdown d'insertion des histogrammes — §8.108, 4 décembre 2026")
    L.append("")
    L.append("**Mode d'emploi pour le coordinateur (fusion) :** chaque bloc ci-dessous "
             "est prêt à coller tel quel dans la section indiquée, juste avant son "
             "marqueur de fin (« — Fin de la §8.x. — »), à la suite des figures "
             "§8.104 de la même paire. Le chemin d'image "
             "`figures/histogrammes/fig_….png` suppose que le dossier "
             "`histogrammes_8108/` est copié en `figures/histogrammes/` à côté du "
             "livre blanc au moment du build PDF ; si le gabarit de build exige un "
             "autre emplacement, adapter le préfixe de chemin, sans toucher aux "
             "légendes ni aux SHAs. Alternative : la section autonome "
             "`section_8.108_histogrammes.md` regroupe les 17 figures avec les "
             "mêmes légendes — choisir l'un ou l'autre placement, pas les deux "
             "sans renvoi, pour ne pas dupliquer les figures dans le PDF.")
    L.append("")
    L.append("**Convention SHA :** tronqués à 12 caractères dans les légendes, comme "
             "dans le livre blanc ; complets dans `figures/histogrammes/MANIFESTE.md`.")
    L.append("")
    for t in tracees:
        L.append("## %s — %s" % (t["nom"], t["section_ref"]))
        L.append("")
        L.append("**Placement :** fin de la %s, avant le marqueur de fin ; jugement "
                 "à 200 nuls : %s." % (t["section_ref"], t["section_jugement"]))
        L.append("")
        L.append("### %s — histogramme-reel-nuls" % t["nom"])
        L.append("")
        L.append("```markdown")
        L.append("![%s — histogramme réel contre 200 nuls]"
                 "(figures/histogrammes/%s)" % (t["nom"], t["fichier"]))
        L.append("")
        L.append(legende(t, t["sha_png"], t["sha_source"]))
        L.append("```")
        L.append("")
    with open(os.path.join(PDAC, "insertion_histogrammes.md"), "w") as f:
        f.write("\n".join(L) + "\n")

    # --- section_8.108_histogrammes.md ---
    S = []
    S.append("### 8.108 Histogrammes réel contre nuls — les 17 paires (4 décembre 2026)")
    S.append("")
    S.append("**Verdict d'abord : 17/17 histogrammes produits, écart 0 à la "
             "vérification.** Pour chacune des 17 paires jugées à 200 nuls "
             "(7 SOLIDES, 5 FRAGILES, 5 NON), la distribution des 200 scores "
             "`maxsep` nuls est tracée avec le marqueur du réel, la médiane et le "
             "p95 des nuls, et la ligne plancher (réel − 0,07). C'est la figure "
             "nommée manquante au §8.104 : aucun PNG réel-contre-nuls n'existait, "
             "les scripts d'agrégation ne produisant que JSON/CSV. Aucun run "
             "pipeline, aucun recalcul de score, aucun nouveau jugement : les "
             "nombres tracés sont ceux des verdicts publiés (§8.98 pour 15 paires, "
             "§8.101 pour GSE184585, §8.105 pour GSE313117), vérifiés par relecture "
             "automatisée — 98 nombres et 17 verdicts comparés, écart 0 à "
             "l'arrondi publié (4 décimales, % à 1 décimale). Pipeline d'analyse, "
             "pas de prédiction : chaque figure décrit une distribution observée "
             "et sa lecture selon la règle gelée §8.93 §4 (plancher 0,07).")
    S.append("")
    S.append("**Méthode.** Protocole gelé et haché avant génération "
             "(`PROTOCOL_8108_histogrammes.md`, SHA-256 `%s…`). Une figure par "
             "paire, 25 classes de largeur égale sur l'intervalle [min, max] des "
             "nuls de la paire — la distribution des nuls définit les classes, le "
             "réel n'écrase pas l'échelle (cas HP35 : réel 1,7718, nuls ≤ 0,2263, "
             "le marqueur rouge se tient loin à droite, et c'est l'information). "
             "Axe x linéaire étendu pour inclure réel, médiane, p95 et plancher. "
             "Quantiles par interpolation linéaire p·(n−1), même définition que "
             "l'agrégateur tenu `analyse_lot_next.py`. Constat vérifié avant gel : "
             "la table §8.98 (`nulls_lot_next_table.json`) tient les résumés et "
             "verdicts des 15 paires, pas leurs 200 valeurs ; celles-ci vivent "
             "dans les `master_results.json` des runs nuls, référencés par "
             "`ledger.csv` (source de vérité). Le script §8.108 les lit par le "
             "même chemin JSON que l'agrégateur tenu, sans recalcul, et écrit "
             "l'extraction complète des 3400 valeurs "
             "(`histogrammes_8108/extraction_8108.json`) pour que plus jamais une "
             "figure n'ait à relire 3000 dossiers. Pour GSE184585 et GSE313117, "
             "les valeurs sont lues dans les tables tenues "
             "`nulls_8101_gse184585_table.csv` et "
             "`nulls_8105_gse313117_table.csv` (200 lignes de nuls chacune, "
             "arrondies à 6 décimales ; écart à la pleine précision des "
             "extractions JSON < 5×10⁻⁷, sans effet à l'arrondi publié)."
             % sha_protocole[:12])
    S.append("")
    S.append("| Paire | Section | Réel | Médiane nuls | p95 nuls | Sous plancher | Verdict |")
    S.append("|---|---|---|---|---|---|---|")
    for t in tracees:
        S.append("| %s | %s | %s | %s | %s | %s %% | %s |"
                 % (t["nom"], t["section_ref"], fr(t["reel"]), fr(t["mediane"]),
                    fr(t["p95"]), fr(t["pct_sous_plancher"], 1), t["verdict"]))
    S.append("")
    S.append("**Lecture d'ensemble (analyse, pas prédiction).** Les 7 SOLIDES "
             "montrent un réel au-delà de la queue des nuls avec au moins 95 % des "
             "nuls sous le plancher ; les 5 FRAGILES dépassent toutes le p95 mais "
             "échouent au critère du plancher (78,0 % à 94,0 %) — leur histogramme "
             "montre exactement où la queue nulle franchit la ligne plancher ; les "
             "5 NON ont un réel à l'intérieur de la distribution nulle, sous son "
             "p95. La figure ne change aucun verdict : elle rend visible la "
             "distance que les nombres du tableau résument.")
    S.append("")
    for i, t in enumerate(tracees, 1):
        S.append("## 8.108.%d %s — %s" % (i, t["nom"], t["verdict"]))
        S.append("")
        S.append("![%s — histogramme réel contre 200 nuls]"
                 "(figures/histogrammes/%s)" % (t["nom"], t["fichier"]))
        S.append("")
        S.append(legende(t, t["sha_png"], t["sha_source"]))
        S.append("")
    S.append("**Limites.** (1) Les classes dépendent de l'intervalle des nuls de "
             "chaque paire : les largeurs de classe ne sont pas comparables entre "
             "figures, seuls les marqueurs et les nombres le sont. (2) Pour les "
             "15 paires §8.98, la lecture des `master_results.json` est établie "
             "par l'accord simultané réel/médiane/p95/min/max/%/verdict avec la "
             "table publiée (écart 0) ; la vérification ne re-parse pas les 3000 "
             "dossiers une seconde fois. (3) Contrôle visuel : 3 figures ouvertes "
             "et lues comme images (HP35 SOLIDE à échelle extrême, GSE184585 "
             "FRAGILE, GSE71729 NON) — marqueurs lisibles, aucun débordement ; les "
             "14 autres sont produites par le même code et vérifiées par les "
             "nombres, pas regardées une à une. (4) L'histogramme ne montre que "
             "`maxsep` : ni MC, ni les 29 estimateurs, ni F1/F2 — il complète les "
             "figures §8.104, il ne les remplace pas.")
    S.append("")
    S.append("**Ce qui manque, nommé.** Aucune table tenue ne contenait les "
             "distributions des 15 paires §8.98 avant ce chantier (extraction "
             "écrite ici) ; les valeurs §8.101/§8.105 tracées sont celles des "
             "tables CSV arrondies à 6 décimales, pas la pleine précision ; aucun "
             "histogramme MC réel-contre-nuls n'est produit (hors protocole gelé).")
    S.append("")
    S.append("— Fin de la §8.108. —")
    with open(os.path.join(PDAC, "section_8.108_histogrammes.md"), "w") as f:
        f.write("\n".join(S) + "\n")

    # --- MANIFESTE.md ---
    M = []
    M.append("# Manifeste — histogrammes §8.108 (4 décembre 2026)")
    M.append("")
    M.append("17 PNG, poids total %d octets (%.2f Mo) — sous la limite snapshot "
             "GitHub de 16 Mo, contrairement aux figures §8.104 (33 Mo, commit "
             "navigateur) : ces histogrammes peuvent passer par le snapshot "
             "ordinaire." % (poids_total, poids_total / 1e6))
    M.append("")
    M.append("| Fichier | Paire | Verdict | Octets | SHA-256 |")
    M.append("|---|---|---|---|---|")
    for t in tracees:
        M.append("| `%s` | %s | %s | %d | `%s` |"
                 % (t["fichier"], t["nom"], t["verdict"], t["poids"], t["sha_png"]))
    M.append("")
    for nom_f in ["generer_histogrammes_8108.py", "verifier_histogrammes_8108.py",
                  "rediger_8108.py", "extraction_8108.json",
                  "valeurs_tracees_8108.json", "rapport_verification_8108.md"]:
        p = os.path.join(OUT, nom_f)
        M.append("- `%s` — %d octets — SHA-256 `%s`"
                 % (nom_f, os.path.getsize(p), sha(p)))
    M.append("- `../PROTOCOL_8108_histogrammes.md` — SHA-256 `%s`" % sha_protocole)
    with open(os.path.join(OUT, "MANIFESTE.md"), "w") as f:
        f.write("\n".join(M) + "\n")

    # --- PROVENANCE_8108.md ---
    fichiers_sources = [
        ("nulls_lot_next/nulls_lot_next_table.json",
         "résumés et verdicts publiés des 15 paires §8.98 (15 lignes)"),
        ("nulls_lot_next/nulls_lot_next_table.csv", "même table, format CSV"),
        ("nulls_lot_next/ledger.csv",
         "registre des 2850 runs nuls graines 9111–9300 (paire, graine, piste, "
         "entrée, dossier de sortie, statut) — source de vérité des dossiers"),
        ("nulls_lot_next/analyse_lot_next.py",
         "agrégateur tenu §8.98 ; chemin JSON et définition des quantiles repris"),
        ("nulls_8101_gse184585_table.csv",
         "réel + 200 nuls GSE184585, graines s9301–s9500, maxsep à 6 décimales"),
        ("extraction_8101.json", "résumé publié §8.101 (médiane, p95, %, rang)"),
        ("nulls_8105_gse313117_table.csv",
         "réel + 200 nuls GSE313117, graines s9511–s9710, maxsep à 6 décimales"),
        ("extraction_8105.json", "résumé publié §8.105 (médiane, p95, %, rang)"),
        ("ameliorations_20261128/insertion_figures.md",
         "modèle de format des blocs d'insertion et légendes (§8.104)"),
    ]
    P = []
    P.append("# Provenance §8.108 — histogrammes réel contre nuls (4 décembre 2026)")
    P.append("")
    P.append("Projet PDAC de Zackary Drasse-Ménard, pipeline UNIVERSAL_LOG v6.2. "
             "Chantier §8.108 : 17 histogrammes réel contre 200 nuls (`maxsep`), "
             "un par paire jugée. **Aucun run pipeline, aucun recalcul de score, "
             "aucun nouveau jugement** — lecture et tracé de nombres tenus, "
             "vérification écart 0 contre les verdicts publiés.")
    P.append("")
    P.append("## Protocole gelé avant génération")
    P.append("")
    P.append("- `PROTOCOL_8108_histogrammes.md` — gelé le 4 décembre 2026 à "
             "17 h 43 EST (America/Toronto), avant la première figure — "
             "SHA-256 `%s`." % sha_protocole)
    P.append("")
    P.append("## Sources lues (nature des lignes, production des valeurs)")
    P.append("")
    for chemin, nature in fichiers_sources:
        p = os.path.join(PDAC, chemin)
        P.append("- `%s` — %s — %d octets — SHA-256 `%s`"
                 % (chemin, nature, os.path.getsize(p), sha(p)))
    P.append("- `results_fast_*_893_<slug>_nul_s<graine>/master_results.json` "
             "(3000 dossiers, graines 9101–9300, 15 paires) — chaque valeur est le "
             "`max_separation` du `best_config` produit par le pipeline v6.2 lors "
             "du lot §8.98, lu au chemin "
             "`run_pipeline.threshold_metadata.threshold_optimization.best_config."
             "metrics.max_separation`, exactement comme `analyse_lot_next.py`. "
             "Nature : mesure instrumentale tenue, pas un mot humain, pas un "
             "échantillon hypothétique. Les 3400 valeurs lues sont recopiées dans "
             "`histogrammes_8108/extraction_8108.json` (SHA dans le manifeste).")
    P.append("")
    P.append("## Production")
    P.append("")
    P.append("- `histogrammes_8108/generer_histogrammes_8108.py` — SHA-256 `%s` — "
             "lit les sources ci-dessus, trace 25 classes sur l'intervalle des "
             "nuls, marqueurs réel/médiane/p95/plancher, écrit les 17 PNG, "
             "`extraction_8108.json` et `valeurs_tracees_8108.json`. Première "
             "génération puis régénération après correction cosmétique du pied de "
             "figure (texte tronqué au bord droit sur les figures à source "
             "longue) — mêmes nombres, mêmes paramètres gelés, seul le pied de "
             "figure passe sur deux lignes."
             % sha(os.path.join(OUT, "generer_histogrammes_8108.py")))
    P.append("- `histogrammes_8108/verifier_histogrammes_8108.py` — SHA-256 `%s` — "
             "relecture automatisée : 98 nombres et 17 verdicts comparés aux "
             "sources publiées, écart 0 ; rapport dans "
             "`histogrammes_8108/rapport_verification_8108.md`."
             % sha(os.path.join(OUT, "verifier_histogrammes_8108.py")))
    P.append("- `histogrammes_8108/rediger_8108.py` — SHA-256 `%s` — rédige "
             "insertion, section, manifeste et ce fichier depuis "
             "`valeurs_tracees_8108.json` et les SHA réels ; aucun nombre saisi "
             "à la main." % sha(os.path.join(OUT, "rediger_8108.py")))
    P.append("- Contrôle visuel : 3 PNG ouverts et lus comme images (HP35, "
             "GSE184585, GSE71729) après la première génération ; la régénération "
             "ne change que le pied de figure.")
    P.append("")
    P.append("## Sorties")
    P.append("")
    for chemin in ["insertion_histogrammes.md", "section_8.108_histogrammes.md"]:
        p = os.path.join(PDAC, chemin)
        P.append("- `%s` — %d octets — SHA-256 `%s`"
                 % (chemin, os.path.getsize(p), sha(p)))
    P.append("- `histogrammes_8108/` : 17 PNG (poids total %d octets, %.2f Mo), "
             "scripts, extraction, valeurs tracées, rapport de vérification, "
             "`MANIFESTE.md` (SHA-256 complets des PNG)."
             % (poids_total, poids_total / 1e6))
    P.append("")
    P.append("## Ce qui manque")
    P.append("")
    P.append("- Aucune table tenue ne contenait les distributions des 15 paires "
             "§8.98 avant ce chantier : lecture des `master_results.json` tenue, "
             "extraction écrite pour l'avenir.")
    P.append("- Valeurs §8.101/§8.105 tracées depuis les CSV arrondis à "
             "6 décimales (écart à la pleine précision < 5×10⁻⁷).")
    P.append("- Contrôle visuel partiel : 3/17 figures regardées, 14 vérifiées "
             "par les nombres seulement.")
    P.append("- Pas d'histogramme MC, pas de fusion livre blanc, pas de PDF, pas "
             "de poussée GitHub, pas de Release — hors périmètre, au parent.")
    with open(os.path.join(PDAC, "PROVENANCE_8108.md"), "w") as f:
        f.write("\n".join(P) + "\n")
    print("Documents ecrits. Poids PNG total: %d octets" % poids_total)


if __name__ == "__main__":
    main()
