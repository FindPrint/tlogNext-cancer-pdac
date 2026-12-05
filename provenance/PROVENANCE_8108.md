# Provenance §8.108 — histogrammes réel contre nuls (4 décembre 2026)

Projet PDAC de Zackary Drasse-Ménard, pipeline UNIVERSAL_LOG v6.2. Chantier §8.108 : 17 histogrammes réel contre 200 nuls (`maxsep`), un par paire jugée. **Aucun run pipeline, aucun recalcul de score, aucun nouveau jugement** — lecture et tracé de nombres tenus, vérification écart 0 contre les verdicts publiés.

## Protocole gelé avant génération

- `PROTOCOL_8108_histogrammes.md` — gelé le 4 décembre 2026 à 17 h 43 EST (America/Toronto), avant la première figure — SHA-256 `fcb9e95c7f5017a74f4c6712ce849e2f4d71d865f22c9f67f0b38806ae83910f`.

## Sources lues (nature des lignes, production des valeurs)

- `nulls_lot_next/nulls_lot_next_table.json` — résumés et verdicts publiés des 15 paires §8.98 (15 lignes) — 6179 octets — SHA-256 `351d929c8a923f678a9c6658dc359fd4b0c66d468386e8a80561ac87ce488565`
- `nulls_lot_next/nulls_lot_next_table.csv` — même table, format CSV — 1450 octets — SHA-256 `80b2cf14624f30b0332a176573ed5efbb55fd38909a06730bbb783428c75e0ac`
- `nulls_lot_next/ledger.csv` — registre des 2850 runs nuls graines 9111–9300 (paire, graine, piste, entrée, dossier de sortie, statut) — source de vérité des dossiers — 353828 octets — SHA-256 `10669164ef4fb325939f0cd3701568f482df10c5bd7c7f77b850bbd0766bed69`
- `nulls_lot_next/analyse_lot_next.py` — agrégateur tenu §8.98 ; chemin JSON et définition des quantiles repris — 6744 octets — SHA-256 `c8d7d23fc57bc54411366cefe209f9d2dc8060377764ba7dbf0007eca3f3ca05`
- `nulls_8101_gse184585_table.csv` — réel + 200 nuls GSE184585, graines s9301–s9500, maxsep à 6 décimales — 8152 octets — SHA-256 `c3dfc1f932bac6075883104f0313208fe98e34f77846234ba690dd6862bfe227`
- `extraction_8101.json` — résumé publié §8.101 (médiane, p95, %, rang) — 15857 octets — SHA-256 `34f1b79ff2278e225166eac89ed5232328590e5e95cb457a5cbafd0b7f873002`
- `nulls_8105_gse313117_table.csv` — réel + 200 nuls GSE313117, graines s9511–s9710, maxsep à 6 décimales — 8252 octets — SHA-256 `f91b76f7687fd450fad705948e3a73b1cbd25f11844b6e5a0df225968e735baa`
- `extraction_8105.json` — résumé publié §8.105 (médiane, p95, %, rang) — 15991 octets — SHA-256 `5f543dc611606c8fcf64b8854a7b6d178742046fcf728cc2d98180caffc9e000`
- `ameliorations_20261128/insertion_figures.md` — modèle de format des blocs d'insertion et légendes (§8.104) — 35903 octets — SHA-256 `54892b96f44a692b3cd48cee1776388fe96a4faff4da47ffe91d2efbd4f07b3a`
- `results_fast_*_893_<slug>_nul_s<graine>/master_results.json` (3000 dossiers, graines 9101–9300, 15 paires) — chaque valeur est le `max_separation` du `best_config` produit par le pipeline v6.2 lors du lot §8.98, lu au chemin `run_pipeline.threshold_metadata.threshold_optimization.best_config.metrics.max_separation`, exactement comme `analyse_lot_next.py`. Nature : mesure instrumentale tenue, pas un mot humain, pas un échantillon hypothétique. Les 3400 valeurs lues sont recopiées dans `histogrammes_8108/extraction_8108.json` (SHA dans le manifeste).

## Production

- `histogrammes_8108/generer_histogrammes_8108.py` — SHA-256 `ede905d4996376046df7c460172ce524126b694899af636efefe4cca114c49ef` — lit les sources ci-dessus, trace 25 classes sur l'intervalle des nuls, marqueurs réel/médiane/p95/plancher, écrit les 17 PNG, `extraction_8108.json` et `valeurs_tracees_8108.json`. Première génération puis régénération après correction cosmétique du pied de figure (texte tronqué au bord droit sur les figures à source longue) — mêmes nombres, mêmes paramètres gelés, seul le pied de figure passe sur deux lignes.
- `histogrammes_8108/verifier_histogrammes_8108.py` — SHA-256 `2c3162d53356dcd6ef54df51c502416866b3fb7f877c5e092ab2fe15d0a4446f` — relecture automatisée : 98 nombres et 17 verdicts comparés aux sources publiées, écart 0 ; rapport dans `histogrammes_8108/rapport_verification_8108.md`.
- `histogrammes_8108/rediger_8108.py` — SHA-256 `efdf484372ff813e9f4061877e7148da2a7fb6a5ab95fcd8b32641e519a0dd20` — rédige insertion, section, manifeste et ce fichier depuis `valeurs_tracees_8108.json` et les SHA réels ; aucun nombre saisi à la main.
- Contrôle visuel : 3 PNG ouverts et lus comme images (HP35, GSE184585, GSE71729) après la première génération ; la régénération ne change que le pied de figure.

## Sorties

- `insertion_histogrammes.md` — 22985 octets — SHA-256 `7ffed0e533224bd7ba217f24b076d1c250cdbd05296477359af04375657ba119`
- `section_8.108_histogrammes.md` — 25018 octets — SHA-256 `67db7bcd6b00e280231ed8dc2bec3586a7993ee9d21d82228ff8730f5e89d50b`
- `histogrammes_8108/` : 17 PNG (poids total 2921961 octets, 2.92 Mo), scripts, extraction, valeurs tracées, rapport de vérification, `MANIFESTE.md` (SHA-256 complets des PNG).

## Ce qui manque

- Aucune table tenue ne contenait les distributions des 15 paires §8.98 avant ce chantier : lecture des `master_results.json` tenue, extraction écrite pour l'avenir.
- Valeurs §8.101/§8.105 tracées depuis les CSV arrondis à 6 décimales (écart à la pleine précision < 5×10⁻⁷).
- Contrôle visuel partiel : 3/17 figures regardées, 14 vérifiées par les nombres seulement.
- Pas d'histogramme MC, pas de fusion livre blanc, pas de PDF, pas de poussée GitHub, pas de Release — hors périmètre, au parent.
