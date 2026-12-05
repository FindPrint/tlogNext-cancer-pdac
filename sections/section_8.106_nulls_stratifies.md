### 8.106 Nuls stratifiés des paires SOLIDES — 5 SOLIDE-stratifié sur 6 testables, ICGC tombe FRAGILE-stratifié, PARP exactement au seuil (4–5 décembre 2026)

Piste de l'audit externe, condition de renversement du résumé
exécutif ; protocole gelé 4 déc. 2026 17h46 EST (22h46 UTC) avant
toute construction de nul et tout run du lot
(`PROTOCOL_8106_nulls_stratifies.md`, SHA-256
`04c5694b8acb4a439a9103f093c78842dea8965b76c8c4c6d9d50df99d076d89`) ;
provenance `PROVENANCE_8106.md`. Pipeline v6.2, SHA
`f07567c48a5625060c6c4dd7dbed3dd2df915b5c24c91ed6e8a4b735e5ec3abf`,
jamais modifié, aucun run réel nouveau : les réels sont ceux des
verdicts à 200 nuls ordinaires, relus tels quels. 1 200 runs de nuls
stratifiés (200 par paire × 6 paires testables) : 1 140 GitHub
Actions (run 47447394432, 114 jobs de 10, terminé en succès 114/114
le 4 déc. 2026 22h43 EST) + 60 locaux (ancre bloc 19, 10 par paire,
marqueur `LOT_8106_LOCAL_DONE 60/60`). Go de Zackary : « Lance les
deux lots, publie tout ensemble », 4 déc. 18h29 EST.

## Verdict d'abord

**Cinq des six paires SOLIDES testables restent SOLIDE contre le nul
stratifié ; ICGC tombe FRAGILE-stratifié ; PARP TCGA passe
exactement au seuil.** Le nul stratifié permute les lignes entières
à l'intérieur des strates seulement (sous-type, stade, bloc
temporel), colonne contrôle `step` inchangée : il préserve
l'association ordre↔strate et ne brise que l'ordre intra-strate.
Règle gelée §8.93 §4 (plancher 0,07) appliquée à la distribution des
200 nuls stratifiés de chaque paire, rapportée À CÔTÉ du verdict nul
ordinaire — jamais en remplacement, l'ancien compte A2-distrib
n'est pas réécrit par ce lot.

| Paire | Réel | Méd. strat. | p95 strat. | % sous plancher | Rang /201 | Verdict stratifié | Ordinaire §8.98 (méd. / p95 / %) |
|---|---|---|---|---|---|---|---|
| TCGA v4 | 0,4623 | 0,1921 | 0,2678 | 100,0 % (200/200) | 201 | **SOLIDE-stratifié** | 0,1852 / 0,2716 / 100,0 % SOLIDE |
| Immunitaire TCGA | 0,5309 | 0,1930 | 0,3417 | 100,0 % (200/200) | 201 | **SOLIDE-stratifié** | 0,1802 / 0,3047 / 100,0 % SOLIDE |
| PARP TCGA | 0,3680 | 0,1973 | 0,2907 | **95,0 % (190/200)** | 200 | **SOLIDE-stratifié, à la limite exacte** | 0,1763 / 0,2804 / 97,0 % SOLIDE |
| GSE57495 | 0,6381 | 0,2518 | 0,4161 | 100,0 % (200/200) | 201 | **SOLIDE-stratifié** | 0,2712 / 0,4177 / 100,0 % SOLIDE |
| ICGC | 0,4080 | 0,2519 | 0,3756 | **88,5 % (177/200)** | 197 | **FRAGILE-stratifié** | 0,2372 / 0,3365 / 95,5 % SOLIDE |
| HP35 | 1,7718 | 1,1734 | 1,5154 | 100,0 % (200/200) | 201 | **SOLIDE-stratifié** | 0,1056 / 0,1787 / 100,0 % SOLIDE |

Lecture selon les critères écrits avant tout résultat (protocole
§4) : pour TCGA v4, Immunitaire TCGA, PARP TCGA, GSE57495 et HP35,
l'écart mesuré survit à la préservation de la strate retenue — la
structure de strate ne suffit pas à l'expliquer, pour cette strate.
Pour ICGC, le verdict tombe FRAGILE-stratifié : l'association
ordre↔sous-type Bailey suffit à produire une part substantielle de
l'écart mesuré contre le nul ordinaire, et son SOLIDE ordinaire doit
être relu comme porté par la structure de strate — correction du
résumé exécutif à faire par le parent à la fusion, non faite ici.
**GSE313117 reste SOLIDE ordinaire non testé en stratifié** (aucune
métadonnée joinable tenue, fichier clinique PurIST déposé non tenu) :
aucun compte « 7/7 stratifié » ne peut être énoncé. Formulation en
analyse uniquement, jamais en prédiction ; aucun jugement clinique.

Deux nuances honnêtes d'emblée. PARP TCGA passe la branche
« ≥ 95 % sous le plancher » avec exactement 190/200 : un nul de plus
au-dessus du plancher et le verdict tombait FRAGILE-stratifié ; un
nul stratifié (s10538, 0,3700) dépasse même le réel (0,3680). HP35 :
la distribution stratifiée (médiane 1,1734) est très au-dessus de
l'ordinaire (médiane 0,1056) — les blocs temporels portent
l'essentiel du niveau de séparation — mais le réel (1,7718) reste
au-dessus des 200 nuls stratifiés, plus petit écart +0,1024.

## 8.106.1 — Question, méthode, règle gelée

### La question

Les 7 paires SOLIDES à 200 nuls ordinaires (§8.98, §8.105)
tiennent-elles contre un nul plus strict qui préserve la structure ?
Le nul ordinaire (permutation de lignes entières, contrôle inchangé)
brise toute association entre l'ordre (`step`) et les flux ; le nul
stratifié préserve l'association entre l'ordre et la strate
(sous-type / stade / bloc temporel) et ne brise que l'ordre à
l'intérieur de chaque strate. Si l'écart réel−nul survit, la
structure de strate ne suffit pas à l'expliquer ; s'il tombe,
l'association ordre↔strate suffit à produire l'essentiel de l'écart.

### Paires et strates (protocole §1, gelé avant tout run)

Minimum de strate gelé : ≥ 10 lignes par strate, ≥ 2 strates. Une
paire qui ne satisfait pas ce minimum avec une variable tenue est
inutilisable, jamais forcée ni regroupée après coup (seul
regroupement pré-enregistré : stade GSE57495).

| Paire | n | Réel | Strate retenue (tailles) |
|---|---|---|---|
| tcga_v4 | 178 | 0,4623 | Moffitt Classical 85 / Basal-like 65 / non classé 28 |
| immune_tcga | 178 | 0,5309 | Moffitt 85 / 65 / 28 |
| parp_tcga | 178 | 0,3680 | Moffitt 85 / 65 / 28 |
| geo57495 | 63 | 0,6381 | Stade I 13 / II 50 |
| icgc | 70 | 0,4080 | Bailey Progenitor 19 / Immunogenic 19 / Squamous 18 / ADEX 14 |
| hp35 | 1000 | 1,7718 | 10 blocs temporels × 100 frames (50 ns) |
| gse313117 | 79 | 0,4261 | **INUTILISABLE en l'état tenu** |

Sources exactes des strates : TCGA, colonne `Moffitt.Clusters` de
`purity_855_sampinfo.csv` (transcription du sampInfo pdacR /
Raphael et coll., Cancer Cell 2017, Table S1), jointure barcode
178/178, les 28 non-whitelistés en strate explicite `non_classe` ;
GSE57495, `Stage` des characteristics GEO (Moffitt Cancer Center,
GPL15048), regroupé I (1, 1B) vs II (2A, 2B) avant tout run, aucun
sous-type tenu ; ICGC, colonne `expression subtype` Bailey et coll.,
Nature 2016 (PACA-AU via Xena), jointe 70/70 ; HP35, blocs contigus
de 100 frames sur `step` (trajectoire Wang, Bian et Ma, Zenodo
23895045, pas 0,5 ns). Détail et limites : `audit_8106_strates.md`
(SHA `44dd504761095f0936d1dee17aedc02d88ff3f23b7d506877095e3410a7a79e3`).
Nature des lignes : flux = mesures tenues inchangées ; étiquettes =
classifications publiées (sous-type, stade) ou découpage temporel
humain ; nuls = lignes entières permutées intra-strate (échantillons
hypothétiques, pas des mesures). Le sous-type est un classifieur
d'expression publié, pas calculé ici ; il peut partager de
l'information avec les flux — c'est la structure préservée, nommée.

### Le lot — 1 200 nuls stratifiés, graines 10001–11200

Builder `build_null_895_stratifie.py` (SHA
`d93eb2f69fe2bcdc492873ad20b8ae5864e66143c8c16e0f45b2155491e6aaf2`,
`--control` et `--strata` obligatoires, fichier de strates séparé —
jamais une colonne du CSV de flux ; tests 3/3, dont non-régression
byte-identique au builder 894 sans strates). 200 nuls stratifiés par
paire, 6 paires = 1 200 runs. Répartition gelée : GitHub blocs 0–18
(190 par paire, 1 140 runs, 114 jobs de 10, max-parallel 20,
timeout 120 min/job) + local bloc 19 (10 par paire, 60 runs, ancre
de recoupement). Graines fraîches disjointes par paire et de toutes
les précédentes : tcga_v4 10001–10200, immune_tcga 10201–10400,
parp_tcga 10401–10600, geo57495 10601–10800, icgc 10801–11000,
hp35 11001–11200 ; réserve 11201–11400 non allouée (GSE313117
éventuel, inutilisable sans addendum gelé). Formule
`FIRST = pair_start + bloc*10`.

### Règle de verdict gelée (§8.93 §4, protocole §4)

Appliquée à la distribution des 200 nuls stratifiés de chaque paire,
rapportée à côté du verdict nul ordinaire : **SOLIDE-stratifié** si
réel > p95 des nuls stratifiés ET ≥ 95 % des nuls stratifiés sous le
plancher (réel − nul > 0,07) ; **FRAGILE-stratifié** si réel >
médiane mais ≤ p95, ou 50–95 % sous le plancher ;
**NON-stratifié** si réel ≤ médiane ou < 50 % sous le plancher.
Score principal `maxsep` ; MC secondaire, jamais seul ; batterie
(Delta, L7a/L7b, falsification) rapportée en analyse, pas en
condition du verdict. Définitions : p95 = `numpy.percentile(x, 95)`,
interpolation linéaire (même définition que `extract_8110.py`) ;
médiane `numpy.median` ; % sous plancher =
100·mean(réel − nul > 0,07) ; rang = 1 + #{nuls < réel} /201.

### Application de la correction de Zackary du 21 novembre 2026

Le contrôle `step` n'est jamais un flux analysé ; les strates ne
sont jamais des flux et le pipeline ne les voit pas (fichier séparé,
lu par le builder seul). Même un flux non monotone en axe de contrôle
peut donner un seuil différent : c'est de l'information, pas une
erreur. Le pipeline est avant tout un pipeline d'analyse : les
verdicts ci-dessous décrivent ce que les données montrent, jamais
une prédiction.

## 8.106.2 — Le lot : exécution

GitHub : workflow `pipeline-nulls-lot-8106-stratifies.yml` (SHA
corrigé `ad88e8d3b1bea6336d6505dc538c7f981c8640081dc918e52d31593f6fd8b5c2` ;
coquille SHA corrigée avant poussée, voir provenance), matrice réelle
`pair × block`, `workflow_dispatch` seulement, vérifications SHA
pipeline + CSV de flux + fichier de strates + builder avant run,
artefacts `nulls-8106-<paire>-s<first>-s<last>`. Run 47447394432,
114 jobs, terminé en succès 114/114 le 4 déc. 2026 22h43 EST
(105/114 à 21h52, 108/114 à 22h20, les jobs HP35 en dernier ; aucune
annulation au timeout 120 min, contrairement au précédent §8.98).
Artefacts téléchargés par le parent : 114 zips dans
`~/workspace/browser_downloads/sess-4076545776/`, chacun exactement
10 `master_results.json.gz` (1 140 au total).

Local : 60 runs bloc 19, même builder et commande v6.2 fast,
lanceur reprenable + surveillance ; marqueur
`LOT_8106_LOCAL_DONE 60/60 2026-12-05T02:39:29Z V6_SHA_OK`. Un
redémarrage machine pendant le lot local (16/60 valides au
redémarrage) : reprise sans perte, 0 dossier écrasé.

Extraction (phase B, 5 déc. 2026) : `unzip -t` 114/114 OK,
structure interne vérifiée avant extraction (1 140 entrées uniques,
190 par paire, aucun dossier cible préexistant — aucun écrasement),
`gzip -t` 1 140/1 140 OK, décompression en `master_results.json`
dans `results_fast_gha_8106_<paire>_nulstrat_s<graine>/`, `.gz`
conservé. Lot complet : 200 nuls stratifiés par paire (190 GitHub +
10 locaux), **0 JSON invalide, 0 manquant, 0 doublon de graine**,
graines exactement dans les plages gelées. Agrégation
`extract_8106.py` (SHA
`7247b3e6348362e613526bffde4b79410800483f7bda14ba452d6050571a337c`),
sorties `extraction_8106.json` (SHA
`b07b78b8d085ca557a23c00acbcbcf888249ff1748c16990c398cec4757bec09`)
et `nulls_8106_table.csv` (SHA
`3530af6f0bcc4b386a5aa960af8f289693f2e4db2569dd7245bf42719bf1507f`,
1 206 lignes de données : 1 140 github + 60 local + 6 réel).

Contre-vérification indépendante (`verify_8106_independent.py`, SHA
`1bdfdc6214d04abc9d82c1b17c6b565e91e5d444daa6d197052483d010c38b0c`,
code séparé, relecture directe des 1 206 `master_results.json`) :
**écart maximal 0,0 exact** sur les 1 200 maxsep de nuls + 6 réels,
les MC, les seuils, les agrégats re-dérivés (médiane, p95, % sous
plancher, rang, verdicts) et le CSV ligne par ligne. Les 6 verdicts
annoncés sont confirmés par la seconde route.

Réels tenus, aucun run nouveau : tcga_v4
`results_fast_v62_tcga_v4` (master_results SHA `1506f23d…`),
immune_tcga `results_fast_v62_immune_tcga` (`c6cccebf…`), parp_tcga
`results_fast_v62_parp_tcga` (`bd4f1427…`), geo57495
`results_fast_v62_879_geo57495` (`4b97f493…`), icgc
`results_fast_v62_icgc` (`81c7e2a9…`), hp35 `results_fast_v62_hp35`
(`07a1b5e0…`) — SHA complets dans `extraction_8106.json`. Réels
exacts conformes au protocole à l'arrondi près. Distributions
ordinaires §8.98 tenues dans `histogrammes_8108/extraction_8108.json`
(SHA `e716973d…`, 200 nuls ordinaires par paire, graines
s9101–s9300) ; agrégats ordinaires recalculés avec le réel exact et
la même définition p95, identiques aux résumés publiés
(`histogrammes_8108/valeurs_tracees_8108.json`, SHA `1f166c71…`) à
l'arrondi près.

## 8.106.3 — Table complète — réel vs 200 nuls stratifiés, ordinaire à côté

| Paire | Réel exact | Méd. strat. | p95 strat. | Min–max strat. | Écart méd. | Écart p95 | Plus petit écart | % sous plancher | Rang |
|---|---|---|---|---|---|---|---|---|---|
| tcga_v4 | 0,4623423210 | 0,1921 | 0,2678 | 0,1054–0,3244 | +0,2702 | +0,1945 | +0,1379 (s10152) | 100,0 % | 201/201 |
| immune_tcga | 0,5308805471 | 0,1930 | 0,3417 | 0,0642–0,4177 | +0,3379 | +0,1892 | +0,1132 (s10262) | 100,0 % | 201/201 |
| parp_tcga | 0,3680484450 | 0,1973 | 0,2907 | 0,0437–0,3700 | +0,1708 | +0,0774 | −0,0020 (s10538) | 95,0 % | 200/201 |
| geo57495 | 0,6381160120 | 0,2518 | 0,4161 | 0,1056–0,5279 | +0,3863 | +0,2220 | +0,1102 (s10743) | 100,0 % | 201/201 |
| icgc | 0,4079739797 | 0,2519 | 0,3756 | 0,1518–0,4840 | +0,1561 | +0,0324 | −0,0760 (s10895) | 88,5 % | 197/201 |
| hp35 | 1,7717831624 | 1,1734 | 1,5154 | 1,0847–1,6694 | +0,5984 | +0,2564 | +0,1024 (s11038) | 100,0 % | 201/201 |

Nuls au-dessus du plancher (réel − nul ≤ 0,07), nommés par graine.
tcga_v4, immune_tcga, geo57495, hp35 : aucun. parp_tcga (10, tous
GitHub) : s10538 (0,3700, écart −0,0020), s10428 (0,3504, +0,0176),
s10483 (0,3293, +0,0387), s10480 (0,3222, +0,0459), s10556 (0,3106,
+0,0575), s10555 (0,3101, +0,0579), s10502 (0,3079, +0,0602),
s10539 (0,3070, +0,0610), s10410 (0,3061, +0,0619), s10463 (0,3027,
+0,0653) ; un seul nul ≥ réel : s10538. icgc (23) : s10895 (0,4840,
−0,0760), s10859 (0,4401, −0,0321), s10927 (0,4337, −0,0257),
s10871 (0,4248, −0,0168), s10886 (0,4049, +0,0031), s10919 (0,4005,
+0,0074), s10998 (local, 0,3896, +0,0184), s10876 (0,3861, +0,0219),
s10910 (0,3828, +0,0251), s10878 (0,3787, +0,0292), s10942 (0,3754,
+0,0326), s10811 (0,3721, +0,0359), s10975 (0,3674, +0,0405),
s10874 (0,3668, +0,0412), s10936 (0,3639, +0,0441), s10914 (0,3620,
+0,0460), s10831 (0,3616, +0,0464), s10944 (0,3598, +0,0482),
s10822 (0,3521, +0,0559), s10897 (0,3462, +0,0618), s10906 (0,3407,
+0,0672), s10838 (0,3399, +0,0680), s10894 (0,3384, +0,0696) ;
quatre nuls ≥ réel : s10859, s10871, s10895, s10927.

Ancre locale (descriptif, aucun verdict) : les 10 locaux de chaque
paire sont dans la plage GitHub de leur paire, 10/10 pour les 6
paires. Médianes locale vs GitHub : tcga_v4 0,1782 vs 0,1922 ;
immune_tcga 0,1947 vs 0,1930 ; parp_tcga 0,1854 vs 0,1981 ;
geo57495 0,2732 vs 0,2481 ; icgc 0,2718 vs 0,2502 ; hp35 1,1859 vs
1,1721. Aucun effet de plateforme visible (descriptif, 10 locaux par
paire). Recoupement des 60 locaux contre `extraction_8106_local.json`
(SHA `407d18e3…`) : maxsep et MC identiques.

## 8.106.4 — Lecture par paire

**TCGA v4 — SOLIDE-stratifié, marge large.** Réel 0,4623 au-dessus
des 200 nuls stratifiés (max 0,3244), plus petit écart +0,1379,
près de deux fois le plancher. La distribution stratifiée ressemble
à l'ordinaire (médiane 0,1921 vs 0,1852, p95 0,2678 vs 0,2716) : le
sous-type Moffitt ne porte pas l'écart de cette paire.

**Immunitaire TCGA — SOLIDE-stratifié, marge large.** Réel 0,5309
au-dessus des 200 nuls (max 0,4177), plus petit écart +0,1132. Le
p95 stratifié monte par rapport à l'ordinaire (0,3417 vs 0,3047) —
la préservation du sous-type élargit la queue haute — mais le réel
reste nettement au-dessus.

**PARP TCGA — SOLIDE-stratifié à la limite exacte.** Réel 0,3680 >
p95 stratifié 0,2907 (branche 1 passée, écart +0,0774), mais
exactement 190/200 nuls sous le plancher (branche 2 passée au seuil
≥ 95 %, marge zéro nul). Un nul stratifié dépasse le réel (s10538,
0,3700). Contre le nul ordinaire, la paire était à 97,0 % sous le
plancher : la stratification coûte 2 points et toute la marge. Le
verdict tient selon la règle gelée ; sa fragilité est nommée.

**GSE57495 — SOLIDE-stratifié, marge large, strate faible.** Réel
0,6381 au-dessus des 200 nuls (max 0,5279), plus petit écart
+0,1102. La strate est le stade (I 13 / II 50), pas le sous-type —
aucun sous-type n'est tenu pour cette cohorte : le test est plus
faible que pour les paires TCGA/ICGC, et le verdict le dit. La
distribution stratifiée est proche de l'ordinaire (médiane 0,2518
vs 0,2712, p95 0,4161 vs 0,4177).

**ICGC — FRAGILE-stratifié : le renversement du lot.** Réel 0,4080 >
p95 stratifié 0,3756 (branche 1 passée de justesse, écart +0,0324),
mais seulement 177/200 nuls sous le plancher (88,5 % < 95 %,
branche 2 échouée) ; quatre nuls stratifiés dépassent le réel, rang
197/201. Contre le nul ordinaire, la paire passait à 95,5 %
(191/200) : la préservation du sous-type Bailey déplace la
distribution vers le réel (médiane 0,2372 → 0,2519, p95 0,3365 →
0,3756). Selon le critère écrit avant résultats, l'association
ordre↔sous-type suffit à produire une part substantielle de l'écart
mesuré contre le nul ordinaire ; le SOLIDE ordinaire d'ICGC doit
être relu comme porté par la structure de strate. Cela ne réécrit
pas le compte A2-distrib ordinaire (§8.98) ; cela qualifie ce que le
verdict ordinaire d'ICGC démontre.

**HP35 — SOLIDE-stratifié, niveau porté par les blocs.** Réel
1,7718 au-dessus des 200 nuls stratifiés (max 1,6694), plus petit
écart +0,1024. Mais la distribution stratifiée (médiane 1,1734,
p95 1,5154) n'a rien à voir avec l'ordinaire (médiane 0,1056, p95
0,1787) : préserver des blocs temporels de 100 frames préserve
l'autocorrélation de la trajectoire, et l'essentiel du niveau de
séparation vient de là. Ce qui survit au nul strict, c'est l'écart
du réel au-dessus de cette distribution déjà haute — pas le niveau
absolu.

**GSE313117 — non testé.** SOLIDE ordinaire (§8.105) inchangé,
aucune strate joinable tenue ; graines 11201–11400 réservées,
inutilisables sans récupération et hachage du fichier clinique
officiel GEO puis addendum gelé avant run. Aucun « 7/7 stratifié »
énonçable.

## 8.106.5 — Scores compagnons (sans décider)

MC = 0,3·s_norm + 0,3·stability + 0,2·robustness + 0,2·sharpness
depuis `best_config.metrics` (pas une clé stockée). MC jamais seul,
cohérent avec §8.35 : sur les paires PDAC, des nuls stratifiés
dépassent le MC réel en nombre (13 à 83 sur 200) ; seul HP35 sépare
en MC aussi (0/200).

| Paire | MC réel | MC nuls strat. méd. / p95 / max | Nuls MC ≥ réel | Delta réel | Falsification Δ vs nul (signif.) | L7a (direction, confiance) | L7b | Seuil réel |
|---|---|---|---|---|---|---|---|---|
| tcga_v4 | 0,3720 | 0,3321 / 0,5220 / 0,5401 | 26/200 | 4,181387 | 0,849386 (oui) | down, 0,4052 | FRAGILE | 10,8696 |
| immune_tcga | 0,3785 | 0,3491 / 0,5320 / 0,5478 | 83/200 | 4,209604 | 0,985052 (oui) | down, 0,1835 | FRAGILE | 79,3478 |
| parp_tcga | 0,3555 | 0,3343 / 0,5200 / 0,5316 | 43/200 | 4,298945 | 0,867062 (oui) | up, 0,1726 | FRAGILE | 35,8696 |
| geo57495 | 0,3920 | 0,3381 / 0,4343 / 0,5456 | 13/200 | 1,403249 | 0,447639 (non) | up, 0,3386 | FRAGILE | 29,0323 |
| icgc | 0,3600 | 0,3381 / 0,4025 / 0,4871 | 18/200 | 1,444299 | 0,237857 (non) | up, 0,1811 | FRAGILE | 70,5882 |
| hp35 | 0,7544 | 0,5499 / 0,6663 / 0,7367 | 0/200 | 4,482534 | 1,265592 (oui) | up, 0,3779 | FRAGILE | 6,6239 |

Toutes les valeurs exactes (réels, 1 200 nuls, agrégats, compagnons,
ancre locale, ordinaire tenu) : `extraction_8106.json`.

## 8.106.6 — Ce que cela change et ne change pas

Ce qui change : sur 6 paires SOLIDES testables, 5 survivent au nul
strict qui préserve la strate retenue ; ICGC ne survit pas
(FRAGILE-stratifié) et son SOLIDE ordinaire est relu comme porté par
la structure de sous-type Bailey ; PARP TCGA survit sans marge
(exactement 190/200). Le résumé exécutif doit être corrigé en
conséquence à la fusion (condition de renversement écrite avant
résultats, protocole §4) — correction au parent, non faite ici.

Ce qui ne change pas : les verdicts ordinaires à 200 nuls (§8.98,
§8.105, §8.110) et le compte A2-distrib ne sont pas réécrits ; le
verdict stratifié est rapporté à côté, jamais en remplacement.
GSE313117 reste SOLIDE ordinaire non testé en stratifié. Aucun
jugement clinique ; aucune prédiction ; le « remède » n'est ni
confirmé ni infirmé par ce lot — c'est un test de robustesse de
l'analyse, pas un test thérapeutique.

## 8.106.7 — Limites et dettes

- GSE313117 non testable en l'état tenu (fichier clinique PurIST
  déposé non tenu) : le compte stratifié porte sur 6 paires, pas 7.
- Strate stade faible pour GSE57495 (I 13 / II 50, pas le sous-type,
  aucun sous-type tenu) : son SOLIDE-stratifié est un test plus
  faible que celui des paires à sous-type.
- Sous-types Moffitt/Bailey = classifieurs d'expression publiés :
  ils peuvent partager de l'information avec les flux — c'est la
  structure préservée, nommée ; un échec stratifié (ICGC) montre que
  l'association ordre↔strate suffit, pas quel mécanisme la produit.
- 28 TCGA non classés regroupés en une strate hétérogène
  (`non_classe`) ; une seule strate par paire (pas de croisement
  sous-type × pureté × lot) ; taille de bloc HP35 unique (100
  frames, pas de sensibilité) — toute variante = nouveau protocole.
- PARP TCGA exactement au seuil 95,0 % : le verdict dépend d'un nul ;
  nommé, pas arrondi.
- Les CSV des 1 140 nuls stratifiés GitHub ne sont pas détenus
  localement (artefacts = master_results seuls, rétention 7 jours) ;
  reconstructibles par le builder gelé, les graines et les fichiers
  de strates poussés au dépôt.

## 8.106.8 — Provenance

Protocole gelé `PROTOCOL_8106_nulls_stratifies.md` (SHA
`04c5694b8acb4a439a9103f093c78842dea8965b76c8c4c6d9d50df99d076d89`,
4 déc. 2026 17h46 EST, avant tout nul et tout run du lot). Audit
`audit_8106_strates.md` (SHA `44dd5047…`). Builder
`build_null_895_stratifie.py` (SHA `d93eb2f6…`, tests 3/3). Pipeline
v6.2 (SHA `f07567c4…`), jamais modifié. Lot GitHub run 47447394432
(114/114 succès, 4 déc. 2026 22h43 EST), artefacts 114 zips
(`~/workspace/browser_downloads/sess-4076545776/`), extraction
`results_fast_gha_8106_*/` (1 140 dossiers, `.json` + `.gz`). Ancre
locale `results_fast_v62_8106_*/` (60 dossiers, marqueur
`LOT_8106_LOCAL_DONE 60/60`), `extraction_8106_local.json` (SHA
`407d18e3…`). Agrégation `extract_8106.py` (SHA `7247b3e6…`),
`extraction_8106.json` (SHA `b07b78b8…`), `nulls_8106_table.csv`
(SHA `3530af6f…`). Contre-vérification indépendante
`verify_8106_independent.py` (SHA `1bdfdc62…`, écart maximal 0,0).
Ordinaire tenu `histogrammes_8108/extraction_8108.json` (SHA
`e716973d…`). Détail complet, y compris la coquille SHA du YAML
corrigée avant poussée : `PROVENANCE_8106.md`. Fusion FR+EN, PDF,
poussée et Release par le parent après ce rapport. Dépôts
`tlogNext-pdac-phase2`, `universal-log-research` et Kaggle jamais
touchés.

— Fin de la §8.106. —
