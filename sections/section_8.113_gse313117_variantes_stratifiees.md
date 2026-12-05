### 8.113 GSE313117 aux deux variantes stratifiées — SOLIDE-stratifié sous les deux variantes : strate tempus 57/22 (197/200 sous le plancher) et strate rnaseq 72/7 minimum abaissé (194/200), rang 201/201 des deux côtés (5 décembre 2026)

Décision de Zackary le 5 déc. 2026 13h27 : « Les deux variantes ».
Protocole gelé `PROTOCOL_8113_gse313117_variantes.md` (SHA-256
`e59d6001456bf555319b482d915df56437fd95115ae4c21eacc2b25789db166a`,
gelé 5 déc. 2026 13h28 EST, avant toute construction de nul et
tout run §8.113) ; provenance `PROVENANCE_8113.md`. Pipeline v6.2
(`universal_v6.2.0_cohen.py`, SHA-256
`f07567c48a5625060c6c4dd7dbed3dd2df915b5c24c91ed6e8a4b735e5ec3abf`,
re-vérifié après le lot, jamais modifié). Formulation en analyse
uniquement, jamais en prédiction ; aucun jugement clinique. Le
contrôle `step` n'est jamais un flux analysé, les strates ne sont
jamais des flux et le pipeline ne les voit pas (correction de
Zackary du 21 nov. 2026).

## Verdict d'abord

**Les deux variantes donnent SOLIDE-stratifié, rapportées telles
quelles, sans choix entre elles.** Le SOLIDE ordinaire de
GSE313117 (réel maxsep 0,4261, §8.105) survit au nul qui préserve
la structure de sous-type PurIST sous chacune des deux définitions
gelées :

- **Variante A — strate `PurIST_tempus` 57/22, étiquette externe,
  graines 11201–11400** : nuls maxsep min 0,1144, médiane 0,2457,
  p95 0,3235, max 0,3905 ; **197/200 = 98,5 % sous le plancher
  0,07**, rang du réel **201/201**, écart au p95 **+0,1026**.
  Verdict : **SOLIDE-stratifié (variante A)** — lecture du compte
  « 6/7 sous la variante A ».
- **Variante B — strate `PurIST_rnaseq` 72/7 même bras, minimum
  abaissé à 7, graines 11401–11600** : nuls maxsep min 0,1251,
  médiane 0,2418, p95 0,3306, max 0,4159 ; **194/200 = 97,0 %
  sous le plancher**, rang **201/201**, écart au p95 **+0,0955**.
  Verdict : **SOLIDE-stratifié (variante B)** — lecture du compte
  « 6/7 sous la variante B ».

Aucun nul, dans aucune des deux variantes, n'atteint le réel
(0/200 ≥ 0,4261 des deux côtés). Les deux lectures du compte
concordent : **6/7 sous la variante A et 6/7 sous la variante B**,
chacune sous sa variante nommée. Le compte historique §8.106
(5 SOLIDE-stratifié sur 6 paires testables au protocole gelé,
ICGC FRAGILE-stratifié, GSE313117 inutilisable au gelé §8.111)
reste la référence et n'est pas réécrit : aucune des deux
variantes n'est le test gelé §8.106, et §8.111 reste le verdict
au protocole gelé — inutilisable, nommé.

MC secondaire, jamais seul, ne sépare toujours pas : nuls MC ≥
réel MC (0,3637) dans 25/200 cas (A) et 27/200 cas (B), comme à
l'ordinaire §8.105 (20/200). Le verdict repose sur maxsep, score
principal adopté le 20 nov. 2026 ; le MC est rapporté à côté,
pas en condition.

## 8.113.1 — Question, variantes, règle gelée

Question gelée d'avance, en deux lectures : le SOLIDE ordinaire
de GSE313117 (réel maxsep 0,426095, médiane des 200 nuls
ordinaires 0,237431, p95 0,347021, 193/200 = 96,5 % sous le
plancher, rang 201/201, §8.105) tient-il contre un nul qui
permute les lignes entières à l'intérieur des strates PurIST
seulement, contrôle `step` inchangé ? Le contrôle de la paire
est `step` (0..78, ordre KRAS ascendant, KRAS jamais un flux),
12 flux v4, n = 79. Aucun run réel nouveau : le réel ordinaire
est relu tel quel (protocole §0).

Les deux variantes, gelées avant tout résultat (protocole §1) :

- **A** : strate `PurIST_tempus` (Classical 57 / Basal-like 22),
  minimum gelé 10 respecté, builder gelé inchangé. Limite nommée
  d'avance : étiquette d'une autre mesure des mêmes tumeurs
  (bras exome-capture Tempus, exclu comme mesure dès §8.102),
  accord 81,0 % avec l'appel du bras des flux ; le nul A
  préserve une structure voisine mais non identique — lecture
  plus faible que le même-bras, nommée.
- **B** : strate `PurIST_rnaseq` même bras (72/7), copie
  documentée du builder gelé avec `MIN_STRATUM = 10` → `7` comme
  seul changement d'algorithme (SHA de la copie
  `681b6583…`, tests de rejet de strate de 6 et de non-régression
  octet à octet passés avant le lot). Limite nommée d'avance :
  7 lignes Basal-like = 5 040 permutations distinctes de ce bloc,
  nul moins strict que le gelé pour ces 7 lignes — prix explicite
  de la variante, décidé par Zackary.

Règle de verdict §8.93 §4 (plancher 0,07), appliquée séparément
à chaque distribution de 200 nuls, définitions §8.106 (p95 =
`numpy.percentile(x, 95)` linéaire, médiane `numpy.median`,
% sous plancher = 100·mean(réel − nul > 0,07), rang =
1 + #{nuls < réel}/201) : SOLIDE-stratifié si réel > p95 ET
≥ 95 % sous le plancher ; FRAGILE-stratifié si réel > médiane
mais ≤ p95, ou 50–95 % sous le plancher ; NON-stratifié sinon.
Conditions de renversement et lecture de divergence écrites dans
le protocole avant tout résultat ; la divergence ne s'est pas
produite.

## 8.113.2 — Exécution du lot

400 runs fast v6.2 (200 par variante), schéma de permutation du
builder gelé (`default_rng(graine)`, étiquettes triées,
permutation intra-strate des lignes entières, `step` inchangé,
assertions du builder actives). Répartition gelée : GitHub
blocs 0–18 (190/variante, 380 runs), ancre locale bloc 19
(10/variante, 20 runs), aucune graine recouvrante.

- **GitHub** : workflow `pipeline-nulls-lot-8113-variantes`
  (fichier SHA-256 `374a05e1…`, commit `37433b11…` sur `main`),
  run **47556301264** dans `FindPrint/tlogNext-cancer-pdac`
  (https://github.com/FindPrint/tlogNext-cancer-pdac/actions/runs/47556301264),
  38 jobs (A/B × blocs 0–18), **38/38 succès**, terminé
  19h47 UTC le 5 déc. 2026. Les nuls sont régénérés sur le runner
  par le builder de la variante (même script, même graine, mêmes
  strates = même nul que le local ; SHA des 400 nuls locaux dans
  `nulls_8113_sha256.json`, SHA-256 `09464567…`) ; le workflow
  vérifie les SHA du pipeline, du CSV réel, des strates et du
  builder avant de tourner. Artefacts : 38 ×
  `nulls-8113-<A|B>-s<first>-s<last>` (master_results.json
  gzippés, rétention 7 jours), téléchargés par navigateur le
  5 déc. 2026 16h11–16h17 EST, **38/38**, API artefacts non
  utilisée (401/403 connus, non insisté). Un premier essai sur le
  mauvais dépôt (`tlogNext-pipeline-actions`, 404, 0 artefact)
  est nommé ; la correction vers `tlogNext-cancer-pdac` vient du
  journal du jour.
- **Ancre locale** : lanceur reprenable `run_anchor_8113.sh`,
  unité systemd `lot-8113-anchor`, 2 workers, chemins absolus.
  Démarrée 18h50 UTC ; redémarrage machine 15h13 EST (20h13 UTC)
  l'a tuée à 16/20 (A 10/10, B 6/10, s11597–s11598 interrompus) ;
  relancée 15h41 EST, reprise s11597+s11598, terminés sautés ;
  journal `lot_8113/anchor_8113.log` : « ANCRE TERMINÉE »
  20h48:33 UTC, **20/20 rc=0**.
- **Déballage** : `unpack_8113_artifacts.py` (SHA-256
  `56b086ce…`, écrit pour ce lot, refus d'écraser un
  master_results.json différent, contrôle du dossier et de la
  graine de chaque membre) : **380/380 GitHub + 20/20 locale**
  vérifiés dans `lot_8113/results_fast_gha_8113_…` et
  `lot_8113/results_fast_8113_…`.
- **Hors comptage, nommé** : un run local supplémentaire
  `results_fast_8113_gse313117_nulA_s11201` (mesure de temps d'un
  run, 9 min 51 s, avant routage GitHub) donne maxsep
  0,390510074006384, **identique au bit près** au run GitHub de
  même graine s11201 — contrôle de déterminisme local/GitHub,
  graine comptée une seule fois (via GitHub).
- **Extraction** : `extract_8113.py` (SHA-256 `307b0fcf…`,
  garde-fou refusant un lot incomplet par variante) →
  `extraction_8113.json` (SHA-256 `8befcefd…`) +
  `nulls_8113_table.csv` (SHA-256 `4de8be7e…`, 400 lignes).
- **Vérification indépendante** : `verify_8113_independent.py`
  (SHA-256 `1db4434e…`, re-lecture des 400 master_results.json
  par un chemin de code séparé, recomposition MC, verdicts
  recalculés) : **écart 0 sur les 800 scores** (maxsep et MC des
  400 nuls), médianes, % sous plancher, rangs et verdicts
  concordants ; écart maximal sur les 806 comparaisons =
  **1,11×10⁻¹⁶**, porté uniquement par l'interpolation linéaire
  du p95 (formule manuelle vs `numpy.percentile`, arrondi
  flottant au dernier bit, les deux variantes). Nommé tel quel :
  le critère « écart 0 sur chaque score rapporté » du protocole
  est tenu sur les scores ; l'agrégat p95 diffère d'un ulp selon
  la formule d'interpolation, sans effet sur aucun verdict
  (marges au p95 +0,10 et +0,10). Le script n'a pas été retouché
  après coup pour forcer un 0.

## 8.113.3 — Table — réel vs 200 nuls stratifiés, par variante

| | Ordinaire §8.105 (rappel) | A tempus 57/22 | B rnaseq 72/7 min 7 |
|---|---|---|---|
| Réel maxsep | 0,4261 | 0,4261 | 0,4261 |
| Nuls min | — | 0,1144 | 0,1251 |
| Nuls médiane | 0,2374 | 0,2457 | 0,2418 |
| Nuls p95 | 0,3470 | 0,3235 | 0,3306 |
| Nuls max | — | 0,3905 | 0,4159 |
| Sous plancher 0,07 | 193/200 (96,5 %) | 197/200 (98,5 %) | 194/200 (97,0 %) |
| Rang du réel | 201/201 | 201/201 | 201/201 |
| Écart réel − p95 | +0,0791 | +0,1026 | +0,0955 |
| Écart réel − médiane | +0,1887 | +0,1804 | +0,1842 |
| Plus petit écart | — | +0,0356 | +0,0102 |
| Nuls ≥ réel | 0/200 | 0/200 | 0/200 |
| Verdict | SOLIDE ordinaire | SOLIDE-stratifié (A) | SOLIDE-stratifié (B) |

Nuls au-dessus du plancher (écart réel − nul ≤ 0,07), nommés :

- **A (3)** : s11201 maxsep 0,3905 (écart +0,0356) ; s11223
  0,3880 (+0,0380) ; s11286 0,3775 (+0,0486).
- **B (6)** : s11473 maxsep 0,4159 (écart +0,0102) ; s11549
  0,4092 (+0,0169) ; s11435 0,4052 (+0,0209) ; s11501 0,3967
  (+0,0294) ; s11524 0,3705 (+0,0556) ; s11433 0,3646 (+0,0615).

Lecture des marges, honnête : la variante B, même bras, est la
plus serrée des deux (plus petit écart +0,0102, 6 nuls au-dessus
du plancher contre 3 en A, p95 plus haut de 0,0072) — cohérent
avec un nul qui préserve la structure exacte des lignes
analysées et avec le bloc de 7 lignes moins strict. Elle reste
néanmoins au-dessus des deux seuils gelés avec marge (97,0 %
contre 95 % exigés, écart au p95 +0,0955). Les médianes
stratifiées (0,2457 et 0,2418) sont proches de la médiane
ordinaire (0,2374) et les p95 stratifiés sont *plus bas* que le
p95 ordinaire (0,3470) : préserver la structure PurIST, sous
l'une ou l'autre définition, ne produit pas l'écart du réel —
l'association ordre↔sous-type telle que chaque variante la
définit ne suffit pas à expliquer le SOLIDE ordinaire. C'est un
résultat d'analyse sur la structure d'expression, pas une
prédiction et pas un jugement clinique.

## 8.113.4 — Scores compagnons (rapportés, ne décident pas)

MC secondaire : réel MC 0,3637 ; nuls A médiane 0,3372, p95
0,4385, 25/200 ≥ réel ; nuls B médiane 0,3380, p95 0,5048,
27/200 ≥ réel. Le MC ne sépare pas, comme à l'ordinaire —
rapporté à côté du verdict maxsep, jamais seul (règle du
20 nov. 2026).

Compagnons médians des nuls (extraction, à titre de lecture) :
Delta A 1,4919 / B 1,4887 ; F1 vitesse max A 52,91 / B 55,01 ;
F2 courbure max A 18,28 / B 18,41. Les compagnons du réel ne
sont pas relus dans ce lot (aucun run réel nouveau, protocole
§0) ; aucune comparaison réel-vs-nuls sur ces scores n'est
énoncée ici.

## 8.113.5 — Ce que cela change et ne change pas

Change : GSE313117 n'est plus « SOLIDE ordinaire non testé en
stratifié ». Sous les deux variantes décidées par Zackary, le
verdict est SOLIDE-stratifié, avec les lectures du compte
« 6/7 sous la variante A » et « 6/7 sous la variante B », chacune
sous sa variante nommée, sans moyenne ni choix.

Ne change pas : le compte historique §8.106 (5/6 testables au
protocole gelé, ICGC FRAGILE-stratifié) reste la référence ;
§8.111 reste inutilisable au protocole gelé §8.106 (72/7 sous le
minimum 10 du même bras) et §8.113 ne le réécrit pas ; le test
strict même-bras à minimum 10 reste impossible sur ces données
déposées. Aucun remède n'est démontré par ce lot ; la structure
d'expression survit au nul stratifié sous deux définitions, le
MC ne sépare pas, et le seuil du pipeline n'a pas séparé la
réponse thérapeutique mesurée (§8.112) — ces trois faits
coexistent, aucun ne remplace l'autre. Publication conjointe
§8.113 + §8.114 par le parent, selon le mandat du jour.

## 8.113.6 — Limites et dettes

- Aucune des deux variantes n'est le test gelé §8.106 : A change
  d'étiquette (accord 81,0 %, 15 patients Classical en rnaseq
  appelés Basal-like en tempus, 0 dans l'autre sens), B abaisse
  le minimum à 7 (5 040 permutations du bloc Basal-like). §8.113
  mesure la sensibilité du verdict à la définition de la strate
  et au minimum ; il ne remplace pas le test strict.
- Une seule structure préservée à la fois (sous-type) ; pas de
  croisement sous-type × pureté × lot ; ni pureté ni stade
  déposés. PurIST est un classifieur d'expression publié, pas
  calculé ici, et peut partager de l'information avec les flux —
  c'est la structure préservée, nommée.
- Fichiers bruts RNA-seq non déposés (données personnelles
  identifiables, déclaration des auteurs) ; provenance complète
  des données dans `PROVENANCE_8111.md` et `PROVENANCE_8113.md`.
- Écart de vérification de 1,11×10⁻¹⁶ sur l'interpolation du
  p95, nommé §8.113.2 ; scores à écart 0.
- Artefacts GitHub en rétention 7 jours à compter du run ;
  les 400 master_results.json déballés vivent dans
  `lot_8113/` et les 38 zip téléchargés dans
  `~/workspace/browser_downloads/sess-898848238/` — archivage
  durable à la publication conjointe par le parent.

## 8.113.7 — Provenance (résumé, détail dans PROVENANCE_8113.md)

Données : série GEO GSE313117 (PMID 41422185, Lee et coll.,
*NPJ Precision Oncology*, 20 déc. 2025, DOI
10.1038/s41698-025-01228-6) ; CSV de flux tenu
`pdac_8102_gse313117_fluxes.csv` SHA-256 `6b83243f…` (79 × 13,
`step` 0..78 + 12 flux v4, ordre KRAS ascendant) ; clinique GEO
tenue SHA-256 `1c064fb4…`, TPM tenu SHA-256 `28c946c4…` ;
strates A `strates_8113_gse313117_purist_tempus.csv` SHA-256
`9354a00a…`, B `strates_8113_gse313117_purist_rnaseq.csv`
SHA-256 `3bfe476d…` ; builder gelé SHA-256 `d93eb2f6…`, copie
min7 SHA-256 `681b6583…` ; protocole gelé SHA-256 `e59d6001…` ;
workflow SHA-256 `374a05e1…`, run 47556301264
(`FindPrint/tlogNext-cancer-pdac`) ; extraction SHA-256
`8befcefd…`, table SHA-256 `4de8be7e…`. Nature des lignes :
mesures d'expression déposées (TPM whole-transcriptome) pour le
réel ; nuls = permutations intra-strate des lignes entières,
construites par les builders nommés, graines A 11201–11400,
B 11401–11600 ; chaque valeur rapportée est relue depuis
`extraction_8113.json` ou le protocole. Ce qui manque : §8.113.6.

— Fin de la §8.113. —
