### 8.108 Histogrammes réel contre nuls — les 17 paires (4 décembre 2026)

**Verdict d'abord : 17/17 histogrammes produits, écart 0 à la vérification.** Pour chacune des 17 paires jugées à 200 nuls (7 SOLIDES, 5 FRAGILES, 5 NON), la distribution des 200 scores `maxsep` nuls est tracée avec le marqueur du réel, la médiane et le p95 des nuls, et la ligne plancher (réel − 0,07). C'est la figure nommée manquante au §8.104 : aucun PNG réel-contre-nuls n'existait, les scripts d'agrégation ne produisant que JSON/CSV. Aucun run pipeline, aucun recalcul de score, aucun nouveau jugement : les nombres tracés sont ceux des verdicts publiés (§8.98 pour 15 paires, §8.101 pour GSE184585, §8.105 pour GSE313117), vérifiés par relecture automatisée — 98 nombres et 17 verdicts comparés, écart 0 à l'arrondi publié (4 décimales, % à 1 décimale). Pipeline d'analyse, pas de prédiction : chaque figure décrit une distribution observée et sa lecture selon la règle gelée §8.93 §4 (plancher 0,07).

**Méthode.** Protocole gelé et haché avant génération (`PROTOCOL_8108_histogrammes.md`, SHA-256 `fcb9e95c7f50…`). Une figure par paire, 25 classes de largeur égale sur l'intervalle [min, max] des nuls de la paire — la distribution des nuls définit les classes, le réel n'écrase pas l'échelle (cas HP35 : réel 1,7718, nuls ≤ 0,2263, le marqueur rouge se tient loin à droite, et c'est l'information). Axe x linéaire étendu pour inclure réel, médiane, p95 et plancher. Quantiles par interpolation linéaire p·(n−1), même définition que l'agrégateur tenu `analyse_lot_next.py`. Constat vérifié avant gel : la table §8.98 (`nulls_lot_next_table.json`) tient les résumés et verdicts des 15 paires, pas leurs 200 valeurs ; celles-ci vivent dans les `master_results.json` des runs nuls, référencés par `ledger.csv` (source de vérité). Le script §8.108 les lit par le même chemin JSON que l'agrégateur tenu, sans recalcul, et écrit l'extraction complète des 3400 valeurs (`histogrammes_8108/extraction_8108.json`) pour que plus jamais une figure n'ait à relire 3000 dossiers. Pour GSE184585 et GSE313117, les valeurs sont lues dans les tables tenues `nulls_8101_gse184585_table.csv` et `nulls_8105_gse313117_table.csv` (200 lignes de nuls chacune, arrondies à 6 décimales ; écart à la pleine précision des extractions JSON < 5×10⁻⁷, sans effet à l'arrondi publié).

| Paire | Section | Réel | Médiane nuls | p95 nuls | Sous plancher | Verdict |
|---|---|---|---|---|---|---|
| TCGA v4 | §8.4 | 0,4623 | 0,1852 | 0,2716 | 100,0 % | SOLIDE |
| GSE71729 | §8.10 | 0,2593 | 0,1916 | 0,2722 | 45,5 % | NON |
| GSE62452 | §8.13 | 0,3100 | 0,2415 | 0,3539 | 48,5 % | NON |
| ICGC | §8.16 | 0,4080 | 0,2372 | 0,3365 | 95,5 % | SOLIDE |
| Immunitaire TCGA | §8.23 | 0,5309 | 0,1802 | 0,3047 | 100,0 % | SOLIDE |
| PARP TCGA | §8.24 | 0,3680 | 0,1763 | 0,2804 | 97,0 % | SOLIDE |
| DepMap | §8.30 | 0,4436 | 0,2777 | 0,4087 | 87,0 % | FRAGILE |
| HP35 (biophysique) | §8.31 | 1,7718 | 0,1056 | 0,1787 | 100,0 % | SOLIDE |
| GSE21501 | §8.69 | 0,2121 | 0,2016 | 0,2820 | 3,0 % | NON |
| GSE79668 | §8.70 | 0,4104 | 0,2811 | 0,3666 | 90,0 % | FRAGILE |
| GSE60979 | §8.71 | 0,4418 | 0,2842 | 0,3879 | 92,0 % | FRAGILE |
| GSE131050 Yeh FF | §8.74 | 0,3220 | 0,2110 | 0,2900 | 78,0 % | FRAGILE |
| GSE57495 | §8.79 | 0,6381 | 0,2712 | 0,4177 | 100,0 % | SOLIDE |
| GDC ORGANOID (organoïde) | §8.85 | 0,2542 | 0,2079 | 0,2778 | 24,0 % | NON |
| GSE194249 | §8.88 | 0,2306 | 0,2244 | 0,2825 | 0,5 % | NON |
| GSE184585 | §8.101 | 0,3712 | 0,2257 | 0,3014 | 94,0 % | FRAGILE |
| GSE313117 | §8.102 | 0,4261 | 0,2374 | 0,3470 | 96,5 % | SOLIDE |

**Lecture d'ensemble (analyse, pas prédiction).** Les 7 SOLIDES montrent un réel au-delà de la queue des nuls avec au moins 95 % des nuls sous le plancher ; les 5 FRAGILES dépassent toutes le p95 mais échouent au critère du plancher (78,0 % à 94,0 %) — leur histogramme montre exactement où la queue nulle franchit la ligne plancher ; les 5 NON ont un réel à l'intérieur de la distribution nulle, sous son p95. La figure ne change aucun verdict : elle rend visible la distance que les nombres du tableau résument.

## 8.108.1 TCGA v4 — SOLIDE

![TCGA v4 — histogramme réel contre 200 nuls](figures/histogrammes/fig_tcga_v4_histogramme-reel-nuls.png)

**Figure — Histogramme réel contre nuls, TCGA v4.** Distribution des 200 scores `maxsep` des runs nuls (25 classes sur l'intervalle des nuls), marqueur rouge = réel, tiret-point bleu = médiane des nuls, pointillés orange = p95 des nuls, pointillés gris = plancher (réel − 0,07). Scores `maxsep` (§8.98, 200 nuls) : réel 0,4623, médiane des nuls 0,1852, p95 des nuls 0,2716, 100,0 % des nuls sous le plancher 0,07 — verdict **SOLIDE**. Lecture d'analyse : le réel se tient au-delà du p95 des nuls et au moins 95 % des nuls sont sous le plancher — la séparation observée dépasse la distribution nulle selon la règle gelée §8.93 §4. Provenance : valeurs lues dans master_results.json des 200 runs nuls (ledger.csv, graines 9101-9300), SHA-256 `10669164ef4f…` ; PNG généré par `generer_histogrammes_8108.py` (§8.108, protocole gelé `PROTOCOL_8108_histogrammes.md`), SHA-256 `494cefc4b1ac…` (SHAs complets : `figures/histogrammes/MANIFESTE.md`). Aucun recalcul de score.

## 8.108.2 GSE71729 — NON

![GSE71729 — histogramme réel contre 200 nuls](figures/histogrammes/fig_geo71729_histogramme-reel-nuls.png)

**Figure — Histogramme réel contre nuls, GSE71729.** Distribution des 200 scores `maxsep` des runs nuls (25 classes sur l'intervalle des nuls), marqueur rouge = réel, tiret-point bleu = médiane des nuls, pointillés orange = p95 des nuls, pointillés gris = plancher (réel − 0,07). Scores `maxsep` (§8.98, 200 nuls) : réel 0,2593, médiane des nuls 0,1916, p95 des nuls 0,2722, 45,5 % des nuls sous le plancher 0,07 — verdict **NON**. Lecture d'analyse : le réel reste sous le p95 des nuls et moins de 50 % des nuls sont sous le plancher — la séparation observée ne se distingue pas de la distribution nulle selon la règle gelée §8.93 §4. Provenance : valeurs lues dans master_results.json des 200 runs nuls (ledger.csv, graines 9101-9300), SHA-256 `10669164ef4f…` ; PNG généré par `generer_histogrammes_8108.py` (§8.108, protocole gelé `PROTOCOL_8108_histogrammes.md`), SHA-256 `a37d1c7484af…` (SHAs complets : `figures/histogrammes/MANIFESTE.md`). Aucun recalcul de score.

## 8.108.3 GSE62452 — NON

![GSE62452 — histogramme réel contre 200 nuls](figures/histogrammes/fig_geo62452_histogramme-reel-nuls.png)

**Figure — Histogramme réel contre nuls, GSE62452.** Distribution des 200 scores `maxsep` des runs nuls (25 classes sur l'intervalle des nuls), marqueur rouge = réel, tiret-point bleu = médiane des nuls, pointillés orange = p95 des nuls, pointillés gris = plancher (réel − 0,07). Scores `maxsep` (§8.98, 200 nuls) : réel 0,3100, médiane des nuls 0,2415, p95 des nuls 0,3539, 48,5 % des nuls sous le plancher 0,07 — verdict **NON**. Lecture d'analyse : le réel reste sous le p95 des nuls et moins de 50 % des nuls sont sous le plancher — la séparation observée ne se distingue pas de la distribution nulle selon la règle gelée §8.93 §4. Provenance : valeurs lues dans master_results.json des 200 runs nuls (ledger.csv, graines 9101-9300), SHA-256 `10669164ef4f…` ; PNG généré par `generer_histogrammes_8108.py` (§8.108, protocole gelé `PROTOCOL_8108_histogrammes.md`), SHA-256 `1f3a7d2fcb04…` (SHAs complets : `figures/histogrammes/MANIFESTE.md`). Aucun recalcul de score.

## 8.108.4 ICGC — SOLIDE

![ICGC — histogramme réel contre 200 nuls](figures/histogrammes/fig_icgc_histogramme-reel-nuls.png)

**Figure — Histogramme réel contre nuls, ICGC.** Distribution des 200 scores `maxsep` des runs nuls (25 classes sur l'intervalle des nuls), marqueur rouge = réel, tiret-point bleu = médiane des nuls, pointillés orange = p95 des nuls, pointillés gris = plancher (réel − 0,07). Scores `maxsep` (§8.98, 200 nuls) : réel 0,4080, médiane des nuls 0,2372, p95 des nuls 0,3365, 95,5 % des nuls sous le plancher 0,07 — verdict **SOLIDE**. Lecture d'analyse : le réel se tient au-delà du p95 des nuls et au moins 95 % des nuls sont sous le plancher — la séparation observée dépasse la distribution nulle selon la règle gelée §8.93 §4. Provenance : valeurs lues dans master_results.json des 200 runs nuls (ledger.csv, graines 9101-9300), SHA-256 `10669164ef4f…` ; PNG généré par `generer_histogrammes_8108.py` (§8.108, protocole gelé `PROTOCOL_8108_histogrammes.md`), SHA-256 `f2c30c67c875…` (SHAs complets : `figures/histogrammes/MANIFESTE.md`). Aucun recalcul de score.

## 8.108.5 Immunitaire TCGA — SOLIDE

![Immunitaire TCGA — histogramme réel contre 200 nuls](figures/histogrammes/fig_immune_tcga_histogramme-reel-nuls.png)

**Figure — Histogramme réel contre nuls, Immunitaire TCGA.** Distribution des 200 scores `maxsep` des runs nuls (25 classes sur l'intervalle des nuls), marqueur rouge = réel, tiret-point bleu = médiane des nuls, pointillés orange = p95 des nuls, pointillés gris = plancher (réel − 0,07). Scores `maxsep` (§8.98, 200 nuls) : réel 0,5309, médiane des nuls 0,1802, p95 des nuls 0,3047, 100,0 % des nuls sous le plancher 0,07 — verdict **SOLIDE**. Lecture d'analyse : le réel se tient au-delà du p95 des nuls et au moins 95 % des nuls sont sous le plancher — la séparation observée dépasse la distribution nulle selon la règle gelée §8.93 §4. Provenance : valeurs lues dans master_results.json des 200 runs nuls (ledger.csv, graines 9101-9300), SHA-256 `10669164ef4f…` ; PNG généré par `generer_histogrammes_8108.py` (§8.108, protocole gelé `PROTOCOL_8108_histogrammes.md`), SHA-256 `258cc3f5093e…` (SHAs complets : `figures/histogrammes/MANIFESTE.md`). Aucun recalcul de score.

## 8.108.6 PARP TCGA — SOLIDE

![PARP TCGA — histogramme réel contre 200 nuls](figures/histogrammes/fig_parp_tcga_histogramme-reel-nuls.png)

**Figure — Histogramme réel contre nuls, PARP TCGA.** Distribution des 200 scores `maxsep` des runs nuls (25 classes sur l'intervalle des nuls), marqueur rouge = réel, tiret-point bleu = médiane des nuls, pointillés orange = p95 des nuls, pointillés gris = plancher (réel − 0,07). Scores `maxsep` (§8.98, 200 nuls) : réel 0,3680, médiane des nuls 0,1763, p95 des nuls 0,2804, 97,0 % des nuls sous le plancher 0,07 — verdict **SOLIDE**. Lecture d'analyse : le réel se tient au-delà du p95 des nuls et au moins 95 % des nuls sont sous le plancher — la séparation observée dépasse la distribution nulle selon la règle gelée §8.93 §4. Provenance : valeurs lues dans master_results.json des 200 runs nuls (ledger.csv, graines 9101-9300), SHA-256 `10669164ef4f…` ; PNG généré par `generer_histogrammes_8108.py` (§8.108, protocole gelé `PROTOCOL_8108_histogrammes.md`), SHA-256 `b8c26463639d…` (SHAs complets : `figures/histogrammes/MANIFESTE.md`). Aucun recalcul de score.

## 8.108.7 DepMap — FRAGILE

![DepMap — histogramme réel contre 200 nuls](figures/histogrammes/fig_depmap_histogramme-reel-nuls.png)

**Figure — Histogramme réel contre nuls, DepMap.** Distribution des 200 scores `maxsep` des runs nuls (25 classes sur l'intervalle des nuls), marqueur rouge = réel, tiret-point bleu = médiane des nuls, pointillés orange = p95 des nuls, pointillés gris = plancher (réel − 0,07). Scores `maxsep` (§8.98, 200 nuls) : réel 0,4436, médiane des nuls 0,2777, p95 des nuls 0,4087, 87,0 % des nuls sous le plancher 0,07 — verdict **FRAGILE**. Lecture d'analyse : le réel dépasse le p95 des nuls, mais moins de 95 % des nuls sont sous le plancher — la séparation observée ne satisfait pas le critère complet de la règle gelée §8.93 §4. Provenance : valeurs lues dans master_results.json des 200 runs nuls (ledger.csv, graines 9101-9300), SHA-256 `10669164ef4f…` ; PNG généré par `generer_histogrammes_8108.py` (§8.108, protocole gelé `PROTOCOL_8108_histogrammes.md`), SHA-256 `7e11d4e20f27…` (SHAs complets : `figures/histogrammes/MANIFESTE.md`). Aucun recalcul de score.

## 8.108.8 HP35 (biophysique) — SOLIDE

![HP35 (biophysique) — histogramme réel contre 200 nuls](figures/histogrammes/fig_hp35_histogramme-reel-nuls.png)

**Figure — Histogramme réel contre nuls, HP35 (biophysique).** Distribution des 200 scores `maxsep` des runs nuls (25 classes sur l'intervalle des nuls), marqueur rouge = réel, tiret-point bleu = médiane des nuls, pointillés orange = p95 des nuls, pointillés gris = plancher (réel − 0,07). Scores `maxsep` (§8.98, 200 nuls) : réel 1,7718, médiane des nuls 0,1056, p95 des nuls 0,1787, 100,0 % des nuls sous le plancher 0,07 — verdict **SOLIDE**. Lecture d'analyse : le réel se tient au-delà du p95 des nuls et au moins 95 % des nuls sont sous le plancher — la séparation observée dépasse la distribution nulle selon la règle gelée §8.93 §4. Provenance : valeurs lues dans master_results.json des 200 runs nuls (ledger.csv, graines 9101-9300), SHA-256 `10669164ef4f…` ; PNG généré par `generer_histogrammes_8108.py` (§8.108, protocole gelé `PROTOCOL_8108_histogrammes.md`), SHA-256 `1b43cff9d874…` (SHAs complets : `figures/histogrammes/MANIFESTE.md`). Aucun recalcul de score.

## 8.108.9 GSE21501 — NON

![GSE21501 — histogramme réel contre 200 nuls](figures/histogrammes/fig_geo21501_histogramme-reel-nuls.png)

**Figure — Histogramme réel contre nuls, GSE21501.** Distribution des 200 scores `maxsep` des runs nuls (25 classes sur l'intervalle des nuls), marqueur rouge = réel, tiret-point bleu = médiane des nuls, pointillés orange = p95 des nuls, pointillés gris = plancher (réel − 0,07). Scores `maxsep` (§8.98, 200 nuls) : réel 0,2121, médiane des nuls 0,2016, p95 des nuls 0,2820, 3,0 % des nuls sous le plancher 0,07 — verdict **NON**. Lecture d'analyse : le réel reste sous le p95 des nuls et moins de 50 % des nuls sont sous le plancher — la séparation observée ne se distingue pas de la distribution nulle selon la règle gelée §8.93 §4. Provenance : valeurs lues dans master_results.json des 200 runs nuls (ledger.csv, graines 9101-9300), SHA-256 `10669164ef4f…` ; PNG généré par `generer_histogrammes_8108.py` (§8.108, protocole gelé `PROTOCOL_8108_histogrammes.md`), SHA-256 `90bdf66a4221…` (SHAs complets : `figures/histogrammes/MANIFESTE.md`). Aucun recalcul de score.

## 8.108.10 GSE79668 — FRAGILE

![GSE79668 — histogramme réel contre 200 nuls](figures/histogrammes/fig_geo79668_histogramme-reel-nuls.png)

**Figure — Histogramme réel contre nuls, GSE79668.** Distribution des 200 scores `maxsep` des runs nuls (25 classes sur l'intervalle des nuls), marqueur rouge = réel, tiret-point bleu = médiane des nuls, pointillés orange = p95 des nuls, pointillés gris = plancher (réel − 0,07). Scores `maxsep` (§8.98, 200 nuls) : réel 0,4104, médiane des nuls 0,2811, p95 des nuls 0,3666, 90,0 % des nuls sous le plancher 0,07 — verdict **FRAGILE**. Lecture d'analyse : le réel dépasse le p95 des nuls, mais moins de 95 % des nuls sont sous le plancher — la séparation observée ne satisfait pas le critère complet de la règle gelée §8.93 §4. Provenance : valeurs lues dans master_results.json des 200 runs nuls (ledger.csv, graines 9101-9300), SHA-256 `10669164ef4f…` ; PNG généré par `generer_histogrammes_8108.py` (§8.108, protocole gelé `PROTOCOL_8108_histogrammes.md`), SHA-256 `6f35d1b939f8…` (SHAs complets : `figures/histogrammes/MANIFESTE.md`). Aucun recalcul de score.

## 8.108.11 GSE60979 — FRAGILE

![GSE60979 — histogramme réel contre 200 nuls](figures/histogrammes/fig_geo60979_histogramme-reel-nuls.png)

**Figure — Histogramme réel contre nuls, GSE60979.** Distribution des 200 scores `maxsep` des runs nuls (25 classes sur l'intervalle des nuls), marqueur rouge = réel, tiret-point bleu = médiane des nuls, pointillés orange = p95 des nuls, pointillés gris = plancher (réel − 0,07). Scores `maxsep` (§8.98, 200 nuls) : réel 0,4418, médiane des nuls 0,2842, p95 des nuls 0,3879, 92,0 % des nuls sous le plancher 0,07 — verdict **FRAGILE**. Lecture d'analyse : le réel dépasse le p95 des nuls, mais moins de 95 % des nuls sont sous le plancher — la séparation observée ne satisfait pas le critère complet de la règle gelée §8.93 §4. Provenance : valeurs lues dans master_results.json des 200 runs nuls (ledger.csv, graines 9101-9300), SHA-256 `10669164ef4f…` ; PNG généré par `generer_histogrammes_8108.py` (§8.108, protocole gelé `PROTOCOL_8108_histogrammes.md`), SHA-256 `6d0e3285d6b4…` (SHAs complets : `figures/histogrammes/MANIFESTE.md`). Aucun recalcul de score.

## 8.108.12 GSE131050 Yeh FF — FRAGILE

![GSE131050 Yeh FF — histogramme réel contre 200 nuls](figures/histogrammes/fig_yeh_ff_histogramme-reel-nuls.png)

**Figure — Histogramme réel contre nuls, GSE131050 Yeh FF.** Distribution des 200 scores `maxsep` des runs nuls (25 classes sur l'intervalle des nuls), marqueur rouge = réel, tiret-point bleu = médiane des nuls, pointillés orange = p95 des nuls, pointillés gris = plancher (réel − 0,07). Scores `maxsep` (§8.98, 200 nuls) : réel 0,3220, médiane des nuls 0,2110, p95 des nuls 0,2900, 78,0 % des nuls sous le plancher 0,07 — verdict **FRAGILE**. Lecture d'analyse : le réel dépasse le p95 des nuls, mais moins de 95 % des nuls sont sous le plancher — la séparation observée ne satisfait pas le critère complet de la règle gelée §8.93 §4. Provenance : valeurs lues dans master_results.json des 200 runs nuls (ledger.csv, graines 9101-9300), SHA-256 `10669164ef4f…` ; PNG généré par `generer_histogrammes_8108.py` (§8.108, protocole gelé `PROTOCOL_8108_histogrammes.md`), SHA-256 `2b64d64df6f1…` (SHAs complets : `figures/histogrammes/MANIFESTE.md`). Aucun recalcul de score.

## 8.108.13 GSE57495 — SOLIDE

![GSE57495 — histogramme réel contre 200 nuls](figures/histogrammes/fig_geo57495_histogramme-reel-nuls.png)

**Figure — Histogramme réel contre nuls, GSE57495.** Distribution des 200 scores `maxsep` des runs nuls (25 classes sur l'intervalle des nuls), marqueur rouge = réel, tiret-point bleu = médiane des nuls, pointillés orange = p95 des nuls, pointillés gris = plancher (réel − 0,07). Scores `maxsep` (§8.98, 200 nuls) : réel 0,6381, médiane des nuls 0,2712, p95 des nuls 0,4177, 100,0 % des nuls sous le plancher 0,07 — verdict **SOLIDE**. Lecture d'analyse : le réel se tient au-delà du p95 des nuls et au moins 95 % des nuls sont sous le plancher — la séparation observée dépasse la distribution nulle selon la règle gelée §8.93 §4. Provenance : valeurs lues dans master_results.json des 200 runs nuls (ledger.csv, graines 9101-9300), SHA-256 `10669164ef4f…` ; PNG généré par `generer_histogrammes_8108.py` (§8.108, protocole gelé `PROTOCOL_8108_histogrammes.md`), SHA-256 `6c84889a0533…` (SHAs complets : `figures/histogrammes/MANIFESTE.md`). Aucun recalcul de score.

## 8.108.14 GDC ORGANOID (organoïde) — NON

![GDC ORGANOID (organoïde) — histogramme réel contre 200 nuls](figures/histogrammes/fig_gdc_organoid_histogramme-reel-nuls.png)

**Figure — Histogramme réel contre nuls, GDC ORGANOID (organoïde).** Distribution des 200 scores `maxsep` des runs nuls (25 classes sur l'intervalle des nuls), marqueur rouge = réel, tiret-point bleu = médiane des nuls, pointillés orange = p95 des nuls, pointillés gris = plancher (réel − 0,07). Scores `maxsep` (§8.98, 200 nuls) : réel 0,2542, médiane des nuls 0,2079, p95 des nuls 0,2778, 24,0 % des nuls sous le plancher 0,07 — verdict **NON**. Lecture d'analyse : le réel reste sous le p95 des nuls et moins de 50 % des nuls sont sous le plancher — la séparation observée ne se distingue pas de la distribution nulle selon la règle gelée §8.93 §4. Provenance : valeurs lues dans master_results.json des 200 runs nuls (ledger.csv, graines 9101-9300), SHA-256 `10669164ef4f…` ; PNG généré par `generer_histogrammes_8108.py` (§8.108, protocole gelé `PROTOCOL_8108_histogrammes.md`), SHA-256 `e8d3f5c9528f…` (SHAs complets : `figures/histogrammes/MANIFESTE.md`). Aucun recalcul de score.

## 8.108.15 GSE194249 — NON

![GSE194249 — histogramme réel contre 200 nuls](figures/histogrammes/fig_gse194249_histogramme-reel-nuls.png)

**Figure — Histogramme réel contre nuls, GSE194249.** Distribution des 200 scores `maxsep` des runs nuls (25 classes sur l'intervalle des nuls), marqueur rouge = réel, tiret-point bleu = médiane des nuls, pointillés orange = p95 des nuls, pointillés gris = plancher (réel − 0,07). Scores `maxsep` (§8.98, 200 nuls) : réel 0,2306, médiane des nuls 0,2244, p95 des nuls 0,2825, 0,5 % des nuls sous le plancher 0,07 — verdict **NON**. Lecture d'analyse : le réel reste sous le p95 des nuls et moins de 50 % des nuls sont sous le plancher — la séparation observée ne se distingue pas de la distribution nulle selon la règle gelée §8.93 §4. Provenance : valeurs lues dans master_results.json des 200 runs nuls (ledger.csv, graines 9101-9300), SHA-256 `10669164ef4f…` ; PNG généré par `generer_histogrammes_8108.py` (§8.108, protocole gelé `PROTOCOL_8108_histogrammes.md`), SHA-256 `6da30c356f76…` (SHAs complets : `figures/histogrammes/MANIFESTE.md`). Aucun recalcul de score.

## 8.108.16 GSE184585 — FRAGILE

![GSE184585 — histogramme réel contre 200 nuls](figures/histogrammes/fig_gse184585_histogramme-reel-nuls.png)

**Figure — Histogramme réel contre nuls, GSE184585.** Distribution des 200 scores `maxsep` des runs nuls (25 classes sur l'intervalle des nuls), marqueur rouge = réel, tiret-point bleu = médiane des nuls, pointillés orange = p95 des nuls, pointillés gris = plancher (réel − 0,07). Scores `maxsep` (§8.101, 200 nuls) : réel 0,3712, médiane des nuls 0,2257, p95 des nuls 0,3014, 94,0 % des nuls sous le plancher 0,07 — verdict **FRAGILE**. Lecture d'analyse : le réel dépasse le p95 des nuls, mais moins de 95 % des nuls sont sous le plancher — la séparation observée ne satisfait pas le critère complet de la règle gelée §8.93 §4. Provenance : valeurs lues dans nulls_8101_gse184585_table.csv, SHA-256 `c3dfc1f932ba…` ; PNG généré par `generer_histogrammes_8108.py` (§8.108, protocole gelé `PROTOCOL_8108_histogrammes.md`), SHA-256 `67328f3d1f6d…` (SHAs complets : `figures/histogrammes/MANIFESTE.md`). Aucun recalcul de score.

## 8.108.17 GSE313117 — SOLIDE

![GSE313117 — histogramme réel contre 200 nuls](figures/histogrammes/fig_gse313117_histogramme-reel-nuls.png)

**Figure — Histogramme réel contre nuls, GSE313117.** Distribution des 200 scores `maxsep` des runs nuls (25 classes sur l'intervalle des nuls), marqueur rouge = réel, tiret-point bleu = médiane des nuls, pointillés orange = p95 des nuls, pointillés gris = plancher (réel − 0,07). Scores `maxsep` (§8.105, 200 nuls) : réel 0,4261, médiane des nuls 0,2374, p95 des nuls 0,3470, 96,5 % des nuls sous le plancher 0,07 — verdict **SOLIDE**. Lecture d'analyse : le réel se tient au-delà du p95 des nuls et au moins 95 % des nuls sont sous le plancher — la séparation observée dépasse la distribution nulle selon la règle gelée §8.93 §4. Provenance : valeurs lues dans nulls_8105_gse313117_table.csv, SHA-256 `f91b76f7687f…` ; PNG généré par `generer_histogrammes_8108.py` (§8.108, protocole gelé `PROTOCOL_8108_histogrammes.md`), SHA-256 `23782ee5f40e…` (SHAs complets : `figures/histogrammes/MANIFESTE.md`). Aucun recalcul de score.

**Limites.** (1) Les classes dépendent de l'intervalle des nuls de chaque paire : les largeurs de classe ne sont pas comparables entre figures, seuls les marqueurs et les nombres le sont. (2) Pour les 15 paires §8.98, la lecture des `master_results.json` est établie par l'accord simultané réel/médiane/p95/min/max/%/verdict avec la table publiée (écart 0) ; la vérification ne re-parse pas les 3000 dossiers une seconde fois. (3) Contrôle visuel : 3 figures ouvertes et lues comme images (HP35 SOLIDE à échelle extrême, GSE184585 FRAGILE, GSE71729 NON) — marqueurs lisibles, aucun débordement ; les 14 autres sont produites par le même code et vérifiées par les nombres, pas regardées une à une. (4) L'histogramme ne montre que `maxsep` : ni MC, ni les 29 estimateurs, ni F1/F2 — il complète les figures §8.104, il ne les remplace pas.

**Ce qui manque, nommé.** Aucune table tenue ne contenait les distributions des 15 paires §8.98 avant ce chantier (extraction écrite ici) ; les valeurs §8.101/§8.105 tracées sont celles des tables CSV arrondies à 6 décimales, pas la pleine précision ; aucun histogramme MC réel-contre-nuls n'est produit (hors protocole gelé).

— Fin de la §8.108. —
