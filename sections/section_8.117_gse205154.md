### 8.117 Vingtième paire : GSE205154 (218 tumeurs primaires FFPE, capture d'exome xGEN, OHSU/Tempus) — NON à 200 nuls : réel maxsep 0,2123 au rang 189/201, 39/200 = 19,5 % sous le plancher 0,07 (5 décembre 2026)

Go de Zackary le 5 déc. 2026 18h57 : « Fait tout cela » (20e paire
+ synthèse §8.118). Protocole gelé
`PROTOCOL_8117_gse205154.md` (SHA-256
`5d8ac6b3a401150f31548560c78a13c992df251e93f711d50c017e0124b27232`,
gelé 5 déc. 2026 ~19h00 EST, avant toute construction de CSV de
flux et tout run §8.117) ; provenance `PROVENANCE_8117.md`.
Pipeline v6.2 (`universal_v6.2.0_cohen.py`, SHA-256
`f07567c48a5625060c6c4dd7dbed3dd2df915b5c24c91ed6e8a4b735e5ec3abf`,
gelé au protocole, jamais modifié). Formulation en analyse
uniquement (« les données montrent »), jamais en prédiction ;
aucun jugement clinique. Le contrôle `step` (ordre KRAS
croissant, KRAS jamais colonne) n'est jamais un flux analysé
(correction de Zackary du 21 nov. 2026) ; le pipeline est
aveugle à T/Tc.

## Verdict d'abord

**NON à 200 nuls, rapporté tel quel.** Les données montrent un
réel au-dessus de la médiane des nuls, mais à l'intérieur de
leur distribution, loin du critère du plancher :

- Réel maxsep **0,2123**, seuil **14,04 %**, MC secondaire
  **0,3328** (jamais seul).
- 200 nuls maxsep : min **0,0509** (s12010), médiane
  **0,1656**, p95 **0,2187**, max
  **0,2540** (s12195). Écart réel − p95
  **-0,0063**, réel − médiane **+0,0468**.
  **12/200 nuls atteignent ou dépassent le réel** : rang
  **189/201**.
- **39/200 = 19,5 %** des nuls sont sous le
  plancher 0,07 (écart réel − nul > 0,07), sous les 50 % qui
  séparent FRAGILE de NON dans la règle gelée §8.93 §4, et
  très loin des ≥ 95 % exigés pour SOLIDE. 161/200 nuls
  restent à ≤ 0,07 du réel. Verdict : **NON**.
- Porte 10 nuls, rapportée telle quelle avant consolidation :
  **NON** aussi (médiane 0,1581, p95
  0,2030, max 0,2218,
  1/10 = 10,0 % sous le plancher, rang
  10/11). La consolidation inconditionnelle gelée
  d'avance n'a pas renversé la porte ; elle l'a confirmée à
  200 nuls.
- Nul classique s42 (hors distribution, ne décide pas) :
  maxsep **0,2184**, écart **-0,0061** — le nul
  classique dépasse légèrement le réel.
- MC secondaire, jamais seul : médiane des nuls
  **0,3265**, p95 **0,4729**,
  **34/200 nuls ≥ réel MC (0,3328)**. Le MC ne
  sépare pas ici non plus ; il ne change pas le verdict, qui
  repose sur maxsep, score principal adopté le 20 nov. 2026.

**Conséquence registre : la 20e paire jugée à 200 nuls est
NON ; le registre devient 8 SOLIDES / 20 paires jugées à
200 nuls.** Aucun remède n'est démontré par ce lot.

## 8.117.1 — Question, cohorte, règle gelée

Question gelée (§0.1 du protocole, écrite avant runs) : la
nature capture d'exome change-t-elle le verdict par rapport
aux paires whole-transcriptome ? Hypothèse nommée d'avance :
si la capture dégrade le signal de structure, le verdict sera
plus faible que la médiane des paires whole-transcriptome à
effectif comparable ; si le signal est robuste à la nature de
mesure, GSE205154 (n = 218, plus gros effectif jamais testé)
peut atteindre SOLIDE. GSE205154 était le repli nommé du
criblage §8.115, écartée alors par la hiérarchie gelée
(whole-transcriptome > effectif) au profit de GSE181273 ;
aucune corrélation, aucun ρ, aucun maxsep lu pour GSE205154
avant le gel §8.117, seuls métadonnées, présence des gènes et
comptages de manquantes (criblage §8.115, re-vérifiés avant
le gel).

Cohorte : NCBI GEO **GSE205154**, « Bulk RNA-Seq gene
expression data for 289 primary and metastatic pancreatic
ductal adenocarcinoma (PDAC) tumor samples from FFPE
blocks », OHSU Portland (contact Rosalie C. Sears), soumise
31 mai 2022, publique 30 sept. 2024, PMID 39789181,
plateforme GPL20301, sous-série de GSE281129, URL
https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE205154.
289 échantillons ; `tumor type: Primary` ET `tissue:
Pancreas` = **218** retenus (71 métastatiques exclues, dont
1 Met/Pancreas ; croisement vérifié au protocole). Matrice
déposée `GSE205154_Gene_Level_TPM_Estimates.txt.gz` (SHA-256
`686582f0c00467de844d9ee93356e192da2c03c047f804f2b9d5270c4b62f152`,
60 554 lignes × 289 échantillons + 5 colonnes d'annotation) :
12/12 symboles HGNC v4 (PGC, REG4, CLDN18, MUC17, MUCL3
ex-DPCR1 remappage HGNC:21666 vérifié §8.109, CR2, KRT20,
MUC2, GSTM1, CEACAM5, CLCA1, MUC16), 1 ligne chacun,
0 manquante sur les 218, cas complets 218/218, KRAS présent
(axe, jamais colonne). Nature des valeurs : TPM estimé
(kallisto/tximport), FFPE, **capture d'exome xGEN**
(extraction/séquençage Tempus, revue pathologique OHSU +
Tempus), prises telles que déposées, sans re-transformation,
sans mise à l'échelle, sans imputation. Limites nommées
d'avance : primaires sélectionnées sur devenir métastatique
(foie vs poumon) — cohorte enrichie, pas populationnelle ;
unicité patient non démontrable (titres ST- uniques, pas
d'ID patient), indépendance au standard du projet
(OHSU ≠ centres des cohortes tenues).

CSV construit par `build_fluxes_8117_gse205154.py` (SHA-256
`48d2190964107b88d9608d55b3bf5aafc7aa80159a223af5b15de4d0df8aa318`) :
`pdac_8117_gse205154_fluxes.csv` (SHA-256
`847b3e847a6f030c90191e2876331b433a4ff24e940b0d1b01ed87d949cfdf9f`,
218 lignes + en-tête, `step` 0..217 + 12 flux ordre v4,
tumeurs ordonnées par KRAS croissant, tri stable) ; rapport
de construction `build_fluxes_8117_report.json` (SHA-256
`522fb20ec47afd1a012fc2d56f37a253304d59453d8278c6e679e86da4cef7a8`).

Règle de verdict gelée §8.93 §4 (plancher 0,07, percentile
linéaire numpy) : SOLIDE si réel > p95 des nuls ET ≥ 95 %
sous le plancher ; FRAGILE si réel > médiane mais ≤ p95, ou
50–95 % sous le plancher ; NON si réel ≤ médiane ou < 50 %.
Appliquée à 10 nuls (porte, rang /11) puis à 200 (registre,
rang /201). Consolidation inconditionnelle gelée d'avance,
même justification qu'en §8.115 : verdict à 10 nuls instable
dans les deux sens (§8.101, §8.105), registre jugé à 200,
aucun arrêt conditionnel, aucun biais de sélection.

## 8.117.2 — Exécution du lot

202 runs fast v6.2 au total comptés : réel + porte 10 nuls
(graines 12001–12010) + nul s42 + consolidation 190 nuls
(12011–12200). Nuls construits par le builder gelé
`build_null_894.py` (SHA-256
`298a7791b3c91cd4f9f4d49a077d0ffc5ed686fa43124be3168b2195fa3ce683`,
`--control step`, permutation de lignes entières, contrôle
inchangé, même multiset de lignes, 0 NaN). Graines sans
recouvrement (dernières utilisées 11801–11987 en §8.116 ;
§8.118 sans graines).

- **Porte locale** : lanceur reprenable `run_lot_8117.sh`
  (SHA-256 `8ffc6b5bc66b16b7f4a579e56976249f05ed72d5d058ce1b4f4c2245c9ac876b`), journal
  `lot_8117.log`, « PORTE TERMINEE » 6 déc. 2026
  00h46:36 UTC (5 déc. 19h46 EST), réel + 10 nuls + s42
  rc=0. Verdict de porte NON, rapporté tel quel ;
  consolidation lancée quand même, comme gelé.
- **GitHub Actions** : workflow
  `pipeline-nulls-lot-8117-consolidation.yml` (SHA-256
  `64b4e380f48f471f89488d295c0b941caaed5182d2bcd53ebf4fd00072dbb8d3`),
  dépôt FindPrint/tlogNext-cancer-pdac, run **47589756373**,
  déclenché manuellement (`workflow_dispatch`) le 5 déc. 2026
  19h48 EST (heure affichée sur la page du run), commit
  `1fa450f`, durée affichée 37 min 40 s, **18/18 jobs
  succès** (`nulls (gse205154, 0)` à `(gse205154, 17)`,
  durées 27 min 19 s à 36 min 54 s), 180 runs graines
  12011–12190. Seules annotations : 18 avertissements
  Node.js 20 déprécié (actions forcées sur Node.js 24),
  sans effet sur le succès. Artefacts
  `nulls-8117-gse205154-s<first>-s<last>` (18 zip,
  ~10,6 MB chacun) téléchargés par navigateur le 5 déc. 2026
  20h42–20h45 EST dans
  `~/workspace/browser_downloads/sess-1961581506/` et
  décompressés (chaque zip : 10 `master_results.json.gz`,
  intégrité zip vérifiée, JSON relu) dans
  `results_fast_gha_8117_gse205154_nul_s<graine>/` :
  **180/180 `master_results.json`** vérifiés, graines
  12011–12190 sans trou ni doublon ; manifeste avec SHA-256
  de chaque fichier décompressé :
  `manifest_8117_gha_180.json` (SHA-256
  `93abafd80c3904a02310299006c1102a09e264236336ea114575f0dc579ada33`).
- **Ancre locale** : graines 12191–12200, même journal
  `lot_8117.log`, « ANCRE TERMINEE » 6 déc. 2026
  01h26:17 UTC (5 déc. 20h26 EST), **10/10 rc=0**, dossiers
  `results_fast_v62_8117_gse205154_nul_s<graine>/`,
  `master_results.json` présents 10/10 au contrôle du
  5 déc. 20h40 EST (unité `lot-8117-porte` inactive, lot
  terminé, aucune relance nécessaire).
- **Extraction** : `extract_8117.py` (SHA-256
  `9e5bef9146ad1ca91799d069825c112d53e4d98ed8cc1d25b8c59b875bdcecbf`, rc=0) →
  `extraction_8117.json` (SHA-256
  `e9d747e359315b688541df8e7eec25aab9834286bd530e66a1819463c805bbae`) ; porte :
  `extraction_8117_porte.json` (SHA-256
  `7e867c1d5b488a1bcb3705850977e25b114bc1e246d30eaf8db29c666cb4b9b0`). Table CSV des
  200 nuls : `table_8117_200nuls.csv` (SHA-256
  `0f551ae3abaf5a6c4e630b283894695c0d061aa390cb081489fe223332054b03`), générée depuis
  `extraction_8117.json` par `generate_section_8117.py`
  (SHA-256 `68147a6fc5ad83072cea8f6bb0ba28fee11cac2aa51ebf741ddd1b0a210dd3d6`), qui
  génère aussi cette section et `PROVENANCE_8117.md` sans
  nombre de résultat saisi à la main.
- **Vérification indépendante** :
  `verify_8117_independent.py` (SHA-256
  `ff16d83be9c6b91b4fb5fed63a375c92a25316511259996022e2e406b86b6da3`) : **202 runs
  relus** (réel + 200 nuls + s42), **écart max des scores
  0**, p95/médiane/% sous plancher concordants
  (« VERIFICATION INDEPENDANTE OK ecart 0 »).

## 8.117.3 — Tables de verdict : porte 10, puis 200 nuls

| | Porte 10 nuls | Consolidation 200 nuls (registre) |
|---|---|---|
| Réel maxsep | 0,2123 | 0,2123 |
| Seuil réel | 14,04 % | 14,04 % |
| MC réel (secondaire) | 0,3328 | 0,3328 |
| Nuls min | 0,0509 | 0,0509 (s12010) |
| Nuls médiane | 0,1581 | 0,1656 |
| Nuls p95 | 0,2030 | 0,2187 |
| Nuls max | 0,2218 | 0,2540 (s12195) |
| Sous plancher 0,07 | 1/10 (10,0 %) | 39/200 (19,5 %) |
| Rang du réel | 10/11 | 189/201 |
| Écart réel − p95 | +0,0093 | -0,0063 |
| Écart réel − médiane | +0,0542 | +0,0468 |
| Nuls ≥ réel | 1/10 | 12/200 |
| MC nuls médiane / p95 | 0,3253 / 0,4030 | 0,3265 / 0,4729 |
| MC nuls ≥ réel | 2/10 | 34/200 |
| Verdict (règle §8.93 §4) | **NON** | **NON** |

Les 12 nuls qui atteignent ou dépassent le réel, du plus haut
au plus bas : s12195 0,2540 (écart -0,0416) ; s12197 0,2413 (écart -0,0289) ; s12047 0,2406 (écart -0,0282) ; s12155 0,2385 (écart -0,0261) ; s12149 0,2355 (écart -0,0232) ; s12036 0,2305 (écart -0,0181) ; s12084 0,2249 (écart -0,0126) ; s12043 0,2220 (écart -0,0096) ; s12008 0,2218 (écart -0,0094) ; s12019 0,2215 (écart -0,0091) ; s12048 0,2185 (écart -0,0062) ; s12191 0,2131 (écart -0,0008).

Lecture honnête des marges : le réel dépasse la médiane des
nuls de +0,0468, mais il est sous le p95
(-0,0063), 12 nuls le dépassent, et seuls
19,5 % des nuls sont à plus de 0,07 sous lui —
c'est le profil NON de la règle gelée, sans ambiguïté de
seuil : ni le rang, ni le plancher, ni le MC ne séparent.
C'est un résultat d'analyse sur la structure d'expression de
cette cohorte FFPE en capture d'exome, pas une prédiction et
pas un jugement clinique. Par rapport à l'hypothèse gelée
§0.1 : le verdict est du côté « plus faible » — mais ce lot
seul ne permet pas d'attribuer le NON à la capture d'exome :
cohorte enrichie sur devenir métastatique, FFPE, centre et
sélection diffèrent aussi des paires whole-transcriptome ;
la comparaison reste descriptive, et §8.118 (synthèse des
19 paires, terminée avant ce verdict) n'est pas réécrite ici.

Table de la porte (10 nuls, graines 12001–12010) :

| Graine | maxsep nul | MC nul | Écart réel − nul |
|---|---|---|---|
| s12001 | 0,149244 | 0,323719 | +0,063076 |
| s12002 | 0,150752 | 0,324457 | +0,061567 |
| s12003 | 0,180126 | 0,327352 | +0,032193 |
| s12004 | 0,176799 | 0,325489 | +0,035520 |
| s12005 | 0,158866 | 0,328883 | +0,053453 |
| s12006 | 0,157342 | 0,322745 | +0,054977 |
| s12007 | 0,165387 | 0,325201 | +0,046932 |
| s12008 | 0,221761 | 0,334304 | -0,009442 |
| s12009 | 0,155604 | 0,324613 | +0,056716 |
| s12010 | 0,050949 | 0,459183 | +0,161370 |

## 8.117.4 — Table complète des 200 nuls

| Graine | Source | maxsep nul | MC nul | Écart réel − nul |
|---|---|---|---|---|
| s12001 | porte locale | 0,149244 | 0,323719 | +0,063076 |
| s12002 | porte locale | 0,150752 | 0,324457 | +0,061567 |
| s12003 | porte locale | 0,180126 | 0,327352 | +0,032193 |
| s12004 | porte locale | 0,176799 | 0,325489 | +0,035520 |
| s12005 | porte locale | 0,158866 | 0,328883 | +0,053453 |
| s12006 | porte locale | 0,157342 | 0,322745 | +0,054977 |
| s12007 | porte locale | 0,165387 | 0,325201 | +0,046932 |
| s12008 | porte locale | 0,221761 | 0,334304 | -0,009442 |
| s12009 | porte locale | 0,155604 | 0,324613 | +0,056716 |
| s12010 | porte locale | 0,050949 | 0,459183 | +0,161370 |
| s12011 | GitHub | 0,201617 | 0,330306 | +0,010702 |
| s12012 | GitHub | 0,129708 | 0,320409 | +0,082611 |
| s12013 | GitHub | 0,154481 | 0,323740 | +0,057838 |
| s12014 | GitHub | 0,194393 | 0,329512 | +0,017926 |
| s12015 | GitHub | 0,158605 | 0,325627 | +0,053714 |
| s12016 | GitHub | 0,164124 | 0,325024 | +0,048196 |
| s12017 | GitHub | 0,192220 | 0,329173 | +0,020099 |
| s12018 | GitHub | 0,144636 | 0,324934 | +0,067683 |
| s12019 | GitHub | 0,221467 | 0,332463 | -0,009148 |
| s12020 | GitHub | 0,172118 | 0,326111 | +0,040201 |
| s12021 | GitHub | 0,135087 | 0,321359 | +0,077232 |
| s12022 | GitHub | 0,151748 | 0,523032 | +0,060571 |
| s12023 | GitHub | 0,176902 | 0,330002 | +0,035418 |
| s12024 | GitHub | 0,134378 | 0,522282 | +0,077941 |
| s12025 | GitHub | 0,178816 | 0,325563 | +0,033503 |
| s12026 | GitHub | 0,165938 | 0,326112 | +0,046381 |
| s12027 | GitHub | 0,161962 | 0,325737 | +0,050357 |
| s12028 | GitHub | 0,165998 | 0,324826 | +0,046321 |
| s12029 | GitHub | 0,148255 | 0,323556 | +0,064064 |
| s12030 | GitHub | 0,209384 | 0,329985 | +0,002935 |
| s12031 | GitHub | 0,159207 | 0,324864 | +0,053112 |
| s12032 | GitHub | 0,191379 | 0,330493 | +0,020940 |
| s12033 | GitHub | 0,142600 | 0,323051 | +0,069719 |
| s12034 | GitHub | 0,208959 | 0,332362 | +0,003360 |
| s12035 | GitHub | 0,115249 | 0,319449 | +0,097070 |
| s12036 | GitHub | 0,230450 | 0,335740 | -0,018131 |
| s12037 | GitHub | 0,180609 | 0,327549 | +0,031710 |
| s12038 | GitHub | 0,172278 | 0,332722 | +0,040041 |
| s12039 | GitHub | 0,117299 | 0,331531 | +0,095020 |
| s12040 | GitHub | 0,184295 | 0,327966 | +0,028024 |
| s12041 | GitHub | 0,166675 | 0,326422 | +0,045644 |
| s12042 | GitHub | 0,146988 | 0,324372 | +0,065331 |
| s12043 | GitHub | 0,221955 | 0,334344 | -0,009635 |
| s12044 | GitHub | 0,161733 | 0,326048 | +0,050587 |
| s12045 | GitHub | 0,136820 | 0,320834 | +0,075499 |
| s12046 | GitHub | 0,169452 | 0,325208 | +0,042867 |
| s12047 | GitHub | 0,240566 | 0,440941 | -0,028247 |
| s12048 | GitHub | 0,218506 | 0,333998 | -0,006187 |
| s12049 | GitHub | 0,107183 | 0,316965 | +0,105136 |
| s12050 | GitHub | 0,193997 | 0,329738 | +0,018322 |
| s12051 | GitHub | 0,189128 | 0,327684 | +0,023191 |
| s12052 | GitHub | 0,154004 | 0,323705 | +0,058315 |
| s12053 | GitHub | 0,164281 | 0,325995 | +0,048038 |
| s12054 | GitHub | 0,142092 | 0,321909 | +0,070227 |
| s12055 | GitHub | 0,209568 | 0,330963 | +0,002751 |
| s12056 | GitHub | 0,162357 | 0,325032 | +0,049962 |
| s12057 | GitHub | 0,185622 | 0,328809 | +0,026698 |
| s12058 | GitHub | 0,171952 | 0,325366 | +0,040367 |
| s12059 | GitHub | 0,189588 | 0,330466 | +0,022731 |
| s12060 | GitHub | 0,167685 | 0,325701 | +0,044634 |
| s12061 | GitHub | 0,171411 | 0,327753 | +0,040908 |
| s12062 | GitHub | 0,140621 | 0,322744 | +0,071698 |
| s12063 | GitHub | 0,124933 | 0,319641 | +0,087386 |
| s12064 | GitHub | 0,154684 | 0,325246 | +0,057635 |
| s12065 | GitHub | 0,143521 | 0,322674 | +0,068799 |
| s12066 | GitHub | 0,174101 | 0,327187 | +0,038218 |
| s12067 | GitHub | 0,136155 | 0,321085 | +0,076164 |
| s12068 | GitHub | 0,170345 | 0,327673 | +0,041974 |
| s12069 | GitHub | 0,183655 | 0,330290 | +0,028664 |
| s12070 | GitHub | 0,153865 | 0,323678 | +0,058454 |
| s12071 | GitHub | 0,174173 | 0,327661 | +0,038146 |
| s12072 | GitHub | 0,161074 | 0,324794 | +0,051245 |
| s12073 | GitHub | 0,198879 | 0,329824 | +0,013440 |
| s12074 | GitHub | 0,178423 | 0,327843 | +0,033896 |
| s12075 | GitHub | 0,194858 | 0,330564 | +0,017461 |
| s12076 | GitHub | 0,147979 | 0,323410 | +0,064340 |
| s12077 | GitHub | 0,145608 | 0,322793 | +0,066712 |
| s12078 | GitHub | 0,165201 | 0,326205 | +0,047118 |
| s12079 | GitHub | 0,192889 | 0,329383 | +0,019430 |
| s12080 | GitHub | 0,124037 | 0,320074 | +0,088282 |
| s12081 | GitHub | 0,111874 | 0,366637 | +0,100445 |
| s12082 | GitHub | 0,205135 | 0,332400 | +0,007184 |
| s12083 | GitHub | 0,168919 | 0,518151 | +0,043401 |
| s12084 | GitHub | 0,224919 | 0,337479 | -0,012599 |
| s12085 | GitHub | 0,123132 | 0,319627 | +0,089187 |
| s12086 | GitHub | 0,197630 | 0,328078 | +0,014689 |
| s12087 | GitHub | 0,192832 | 0,329964 | +0,019487 |
| s12088 | GitHub | 0,143297 | 0,322360 | +0,069022 |
| s12089 | GitHub | 0,184660 | 0,326618 | +0,027659 |
| s12090 | GitHub | 0,155460 | 0,323213 | +0,056860 |
| s12091 | GitHub | 0,167727 | 0,326219 | +0,044592 |
| s12092 | GitHub | 0,167397 | 0,326540 | +0,044922 |
| s12093 | GitHub | 0,134128 | 0,361687 | +0,078191 |
| s12094 | GitHub | 0,171122 | 0,326394 | +0,041197 |
| s12095 | GitHub | 0,147016 | 0,322598 | +0,065303 |
| s12096 | GitHub | 0,195174 | 0,330454 | +0,017145 |
| s12097 | GitHub | 0,177656 | 0,328133 | +0,034663 |
| s12098 | GitHub | 0,169513 | 0,323547 | +0,042806 |
| s12099 | GitHub | 0,152450 | 0,387868 | +0,059869 |
| s12100 | GitHub | 0,173879 | 0,326847 | +0,038440 |
| s12101 | GitHub | 0,132129 | 0,319846 | +0,080190 |
| s12102 | GitHub | 0,175106 | 0,324441 | +0,037213 |
| s12103 | GitHub | 0,126956 | 0,319952 | +0,085363 |
| s12104 | GitHub | 0,170305 | 0,326510 | +0,042014 |
| s12105 | GitHub | 0,139309 | 0,321549 | +0,073010 |
| s12106 | GitHub | 0,211644 | 0,436607 | +0,000675 |
| s12107 | GitHub | 0,175384 | 0,332073 | +0,036935 |
| s12108 | GitHub | 0,170712 | 0,326519 | +0,041607 |
| s12109 | GitHub | 0,163740 | 0,325473 | +0,048579 |
| s12110 | GitHub | 0,119954 | 0,437274 | +0,092365 |
| s12111 | GitHub | 0,153054 | 0,325131 | +0,059265 |
| s12112 | GitHub | 0,148806 | 0,323847 | +0,063513 |
| s12113 | GitHub | 0,160969 | 0,325508 | +0,051350 |
| s12114 | GitHub | 0,148759 | 0,323779 | +0,063560 |
| s12115 | GitHub | 0,205008 | 0,331405 | +0,007311 |
| s12116 | GitHub | 0,166991 | 0,366748 | +0,045328 |
| s12117 | GitHub | 0,165751 | 0,327608 | +0,046568 |
| s12118 | GitHub | 0,147450 | 0,525989 | +0,064869 |
| s12119 | GitHub | 0,138734 | 0,322419 | +0,073585 |
| s12120 | GitHub | 0,168036 | 0,326019 | +0,044284 |
| s12121 | GitHub | 0,170378 | 0,326965 | +0,041941 |
| s12122 | GitHub | 0,175392 | 0,327472 | +0,036927 |
| s12123 | GitHub | 0,163659 | 0,325138 | +0,048660 |
| s12124 | GitHub | 0,164348 | 0,521142 | +0,047972 |
| s12125 | GitHub | 0,127720 | 0,320541 | +0,084599 |
| s12126 | GitHub | 0,137061 | 0,321871 | +0,075258 |
| s12127 | GitHub | 0,175173 | 0,326588 | +0,037147 |
| s12128 | GitHub | 0,164117 | 0,325171 | +0,048202 |
| s12129 | GitHub | 0,151066 | 0,323252 | +0,061253 |
| s12130 | GitHub | 0,163575 | 0,325606 | +0,048744 |
| s12131 | GitHub | 0,118964 | 0,318536 | +0,093355 |
| s12132 | GitHub | 0,182934 | 0,498543 | +0,029385 |
| s12133 | GitHub | 0,172041 | 0,326598 | +0,040278 |
| s12134 | GitHub | 0,148448 | 0,324201 | +0,063871 |
| s12135 | GitHub | 0,151758 | 0,323062 | +0,060561 |
| s12136 | GitHub | 0,132655 | 0,320904 | +0,079665 |
| s12137 | GitHub | 0,179320 | 0,327719 | +0,032999 |
| s12138 | GitHub | 0,177804 | 0,326139 | +0,034515 |
| s12139 | GitHub | 0,181053 | 0,327919 | +0,031266 |
| s12140 | GitHub | 0,153785 | 0,324940 | +0,058534 |
| s12141 | GitHub | 0,129644 | 0,494614 | +0,082675 |
| s12142 | GitHub | 0,179816 | 0,328131 | +0,032503 |
| s12143 | GitHub | 0,166191 | 0,325082 | +0,046128 |
| s12144 | GitHub | 0,120993 | 0,318083 | +0,091326 |
| s12145 | GitHub | 0,183880 | 0,327059 | +0,028439 |
| s12146 | GitHub | 0,130564 | 0,329459 | +0,081755 |
| s12147 | GitHub | 0,172889 | 0,326626 | +0,039430 |
| s12148 | GitHub | 0,201918 | 0,331467 | +0,010401 |
| s12149 | GitHub | 0,235488 | 0,342340 | -0,023168 |
| s12150 | GitHub | 0,199089 | 0,331284 | +0,013230 |
| s12151 | GitHub | 0,155965 | 0,324306 | +0,056354 |
| s12152 | GitHub | 0,112381 | 0,516382 | +0,099938 |
| s12153 | GitHub | 0,152261 | 0,472574 | +0,060058 |
| s12154 | GitHub | 0,158035 | 0,324904 | +0,054284 |
| s12155 | GitHub | 0,238466 | 0,337273 | -0,026147 |
| s12156 | GitHub | 0,164331 | 0,323531 | +0,047988 |
| s12157 | GitHub | 0,149815 | 0,323227 | +0,062504 |
| s12158 | GitHub | 0,143184 | 0,322460 | +0,069135 |
| s12159 | GitHub | 0,137631 | 0,323018 | +0,074688 |
| s12160 | GitHub | 0,201853 | 0,332062 | +0,010466 |
| s12161 | GitHub | 0,142109 | 0,323158 | +0,070210 |
| s12162 | GitHub | 0,166197 | 0,326025 | +0,046122 |
| s12163 | GitHub | 0,198555 | 0,332361 | +0,013765 |
| s12164 | GitHub | 0,104677 | 0,510759 | +0,107642 |
| s12165 | GitHub | 0,174231 | 0,327030 | +0,038088 |
| s12166 | GitHub | 0,195523 | 0,330056 | +0,016796 |
| s12167 | GitHub | 0,135400 | 0,384920 | +0,076919 |
| s12168 | GitHub | 0,158352 | 0,326926 | +0,053967 |
| s12169 | GitHub | 0,154808 | 0,323831 | +0,057511 |
| s12170 | GitHub | 0,168253 | 0,326068 | +0,044067 |
| s12171 | GitHub | 0,150645 | 0,323177 | +0,061674 |
| s12172 | GitHub | 0,128014 | 0,319832 | +0,084306 |
| s12173 | GitHub | 0,172412 | 0,326557 | +0,039907 |
| s12174 | GitHub | 0,172655 | 0,326327 | +0,039664 |
| s12175 | GitHub | 0,169195 | 0,428771 | +0,043124 |
| s12176 | GitHub | 0,088827 | 0,479976 | +0,123492 |
| s12177 | GitHub | 0,197377 | 0,330519 | +0,014942 |
| s12178 | GitHub | 0,145801 | 0,323861 | +0,066518 |
| s12179 | GitHub | 0,174069 | 0,327723 | +0,038250 |
| s12180 | GitHub | 0,178464 | 0,328439 | +0,033856 |
| s12181 | GitHub | 0,153122 | 0,324284 | +0,059198 |
| s12182 | GitHub | 0,185618 | 0,327474 | +0,026701 |
| s12183 | GitHub | 0,169734 | 0,327228 | +0,042585 |
| s12184 | GitHub | 0,143708 | 0,327864 | +0,068611 |
| s12185 | GitHub | 0,155635 | 0,325493 | +0,056684 |
| s12186 | GitHub | 0,087293 | 0,365973 | +0,125026 |
| s12187 | GitHub | 0,169269 | 0,326727 | +0,043050 |
| s12188 | GitHub | 0,156389 | 0,323494 | +0,055930 |
| s12189 | GitHub | 0,170861 | 0,326130 | +0,041458 |
| s12190 | GitHub | 0,144849 | 0,324138 | +0,067470 |
| s12191 | ancre locale | 0,213070 | 0,351305 | -0,000750 |
| s12192 | ancre locale | 0,197857 | 0,331660 | +0,014462 |
| s12193 | ancre locale | 0,138550 | 0,322769 | +0,073769 |
| s12194 | ancre locale | 0,101294 | 0,383979 | +0,111025 |
| s12195 | ancre locale | 0,253955 | 0,342395 | -0,041636 |
| s12196 | ancre locale | 0,136780 | 0,466573 | +0,075539 |
| s12197 | ancre locale | 0,241255 | 0,342525 | -0,028936 |
| s12198 | ancre locale | 0,184121 | 0,329067 | +0,028198 |
| s12199 | ancre locale | 0,206447 | 0,332236 | +0,005872 |
| s12200 | ancre locale | 0,153943 | 0,323460 | +0,058376 |

## 8.117.5 — Compagnons du réel (rapportés, ne décident pas)

Relus depuis `extraction_8117.json` (réel et s42) et, pour la
batterie Q/estimateurs/bruit que l'extracteur ne consigne
pas, depuis
`results_fast_v62_8117_gse205154/master_results.json` —
source nommée, valeurs lues telles quelles, non extractible
= nommé.

- **Scores** : maxsep 0,2123 ; s_norm 0,1058 ;
  stabilité 0,9982 ; robustesse
  4.49e-43 ; sharpness 0,0082 ;
  MC = 0,3·s_norm + 0,3·stabilité + 0,2·robustesse +
  0,2·sharpness = 0,3328 ; seuil 14,04 %.
- **Delta** : 3,3856 (régime dominant
  « divergence »). Falsification vs nul :
  delta_vs_null 0,6238, seuil 0,5,
  significative = oui (cadre de mesure spectral,
  nommé tel quel dans le master ; ne décide pas du verdict
  maxsep, et ne le renverse pas).
- **L7a** : direction « up », confiance globale
  0,4180. **L7b** (mode light) : verdict
  **FRAGILE** — stabilité d'horizon
  FAIL (min
  0,750 ; L1
  0,750, L3
  1,000, L5
  0,917), walk-forward
  FAIL
  (t0_std 15,904), cohérence
  interne PASS. Graine/fenêtre/
  mélange/échelle non testés en mode light, nommé.
- **Cascade F1/F2** (5 seuils, % de progression, valeur brute
  du contrôle `step` entre parenthèses) : T−2 F2 pré-onset 16,34 % (step 35,0) ; T−1 F1 pré-inflexion 73,66 % (step 159,0) ; T0 Monte Carlo central 78,12 % (step 168,0) ; T+1 F1 post-décélération 85,39 % (step 184,0) ; T+2 F2 post-attracteur 85,39 % (step 184,0).
  F1 vitesse max 486,0675 ; F2 courbure max
  525,9426. À titre de lecture : le seuil du
  best_config (14,04 %) se situe avant T−2 de la
  cascade — les deux lectures sont rapportées, aucune ne
  remplace l'autre, et aucune ne décide du verdict NON.
- **s42 compagnons** : seuil 9,38 %, MC 0,3316,
  Delta 0,8467, falsification
  0,8350
  significative, L7a up
  confiance 0,4523, L7b FRAGILE
  (light), F1 539,1629,
  F2 455,3807, cascade
  9,32 / 26,50 / 30,95 / 78,12 / 78,12 %.
- **Tests directs Spearman flux vs KRAS** (ne décident pas ;
  KRAS axe, jamais flux) : Δρ médian +0,1119,
  11/12 flux positifs.

| Flux | ρ vs KRAS |
|---|---|
| PGC | -0,089 |
| REG4 | +0,126 |
| CLDN18 | +0,148 |
| MUC17 | +0,126 |
| MUCL3 | +0,136 |
| CR2 | +0,098 |
| KRT20 | +0,061 |
| MUC2 | +0,059 |
| GSTM1 | +0,017 |
| CEACAM5 | +0,259 |
| CLCA1 | +0,045 |
| MUC16 | +0,209 |

  Lecture descriptive seulement, et discordance nommée : les
  ρ directs sont majoritairement positifs (CEACAM5 et MUC16
  les plus forts, PGC seul négatif), alors que le maxsep du
  pipeline ne sépare pas le réel des nuls permutés. Les deux
  lectures coexistent ; le test direct ne décide pas et ne
  transforme pas le NON en FRAGILE ou SOLIDE.
- **Q1–Q6, top signatures du réel** (listes relues du master,
  scores tels quels ; Q1/Q3 dominées par des scores Lyapunov
  extrêmes, rapportés sans interprétation) :
- Q1_Calme_vs_Chaos : MUCL3_Lyapunov (6641331983416289,000), CLDN18_Lyapunov (4410789235774598,500), KRT20_Lyapunov (4228989066058308,000).
- Q2_Tension_Seuil : MUCL3_Higuchi (6,149), KRT20_SampleEn (5,807), KRT20_BoxCounting (5,218).
- Q3_Agressivite : MUCL3_Lyapunov (6641331983416289,000), CLDN18_Lyapunov (4410789235774598,500), KRT20_Lyapunov (4228989066058308,000).
- Q4_Persistence : PGC_Higuchi (0,401), PGC_DFA (0,401), PGC_Katz (0,401).
- Q5_Actif_Receptif : REG4_SpectralBeta (12,637), MUC2_SpectralBeta (12,224), REG4_Lyapunov (11,822).
- Q6_Actif_Receptif_Echelle : CLDN18_Petrosian (94,388), CLDN18_Katz (60,960), CLDN18_PermutationEntropy (59,432).
- **29 estimateurs du réel** (médianes brutes ; 29/29
  disponibles) :

| Estimateur | Médiane brute | Classe | cross-z |
|---|---|---|---|
| Higuchi | 2,0046 | saturation | -0,1850 |
| DFA | 1,6109 | saturation | -0,2778 |
| Katz | 1,0703 | saturation | -0,4053 |
| Hurst | 0,4051 | null_reference | -0,5622 |
| SampleEn | 0,7195 | null_reference | -0,4881 |
| Petrosian | 1,0414 | saturation | -0,4121 |
| Sevcik | 1,6265 | saturation | -0,2741 |
| BoxCounting | 1,3459 | saturation | -0,3403 |
| PermutationEntropy | 0,9791 | saturation | -0,4268 |
| CorrelationD2 | 1,5929 | criticality | -0,2821 |
| GrassbergerProcaccia | 1,6162 | criticality | -0,2766 |
| InformationD1 | 0,8340 | criticality | -0,4610 |
| VisibilityGraph | 1,9600 | criticality | -0,1955 |
| TwoNN | 1,8854 | criticality | -0,2131 |
| DANCo | 2,6693 | criticality | -0,0282 |
| Fisher | 5,0046 | criticality | 0,5225 |
| LevinaBickel | 6,5241 | divergence | 0,8808 |
| PCAIntrinsic | 7,1490 | divergence | 1,0282 |
| LocalPCA | 3,9611 | divergence | 0,2764 |
| GraphDimension | 1,3091 | divergence | -0,3490 |
| PersistentHomology | 0,5807 | divergence | -0,5208 |
| MFA | 6,0000 | divergence | 0,7572 |
| KolmogorovLZ | 23,0000 | divergence | 4,7663 |
| SpectralBeta | -0,0186 | null_reference | -0,6621 |
| SpectralDimension | 2,5093 | null_reference | -0,0660 |
| Hurst2mH | 1,5949 | saturation | -0,2816 |
| Lyapunov | 0,3850 | null_reference | -0,5669 |
| MultifractalDeltaAlpha | 0,5209 | null_reference | -0,5349 |
| SingularityFmax | 1,0000 | null_reference | -0,4219 |

- **4 tests de bruit** (`estimator_four_tests`, statut
  completed) ; diagnostic bruit global : étiquette
  « Mixte - Coexistence de bruit blanc et de proxies de variance résiduelle », niveau MEDIUM,
  score proxy moyen 0,509,
  12/12 scores complets,
  0 diagnostics partiels, colonne de bruit
  désignée PGC — rapporté tel quel. Le détail par
  flux × estimateur vit dans le master_results.json du réel.

## 8.117.6 — Ce que cela change et ne change pas

Change : le registre passe de 8 SOLIDES / 19 paires jugées à
200 nuls à **8 SOLIDES / 20 paires jugées à 200 nuls** ; la
20e paire (GSE205154, 218 primaires FFPE capture d'exome
OHSU/Tempus, plus gros effectif testé) est **NON**. Le compte
stratifié (6/7 sous chaque variante §8.113) n'est pas
touché : cette paire n'a pas été testée en stratifié, et
aucune strate n'est déposée ici. §8.118 (synthèse des
19 paires) reste telle quelle ; l'intégrer ou la prolonger
à 20 paires serait un nouveau travail, pas une réécriture
silencieuse.

Ne change pas : les 8 SOLIDES restent SOLIDES, aucun verdict
antérieur n'est réécrit ; le MC ne sépare toujours pas
(ici 34/200 ≥ réel, rapporté à côté) ; le seuil du
pipeline n'a pas séparé la réponse thérapeutique mesurée
(§8.112) ; aucun remède n'est démontré. Un NON sur la plus
grosse cohorte, en capture d'exome, est une information sur
cette paire et cette nature de mesure — pas une réfutation
des paires SOLIDES whole-transcriptome, et pas une preuve
que la capture seule explique l'écart (confondants nommés
§8.117.3).

## 8.117.7 — Limites et dettes

- Cohorte enrichie : primaires sélectionnées sur devenir
  métastatique (foie vs poumon), FFPE, capture d'exome xGEN ;
  pas populationnelle, généralisation non mesurée ici.
- Unicité patient non démontrable (pas d'ID patient) ;
  indépendance au standard du projet, absence de
  recouvrement non prouvable patient par patient.
- Nul = permutation conjointe des lignes entières, contrôle
  `step` intact : il ne teste que l'ordre KRAS, pas la
  structure marginale, la composition, ni un sous-type
  (aucune strate déposée ; pas de test stratifié).
- Le plancher 0,07 et les seuils 50 %/95 % sont des critères
  hérités de la règle gelée §8.93 §4, pas des lois
  physiques ; ici le NON tient loin des bornes (19,5 %
  contre 50 %, rang 189/201, 12 nuls ≥ réel) — les nombres
  sont rapportés ensemble.
- L7b en mode light seulement ; scores Lyapunov Q1/Q3
  extrêmes rapportés tels quels, non interprétés.
- Artefacts GitHub en rétention limitée (7 jours au YAML) ;
  les 180 master_results.json déballés vivent dans
  `results_fast_gha_8117_gse205154_nul_s<graine>/` et les
  18 zip dans `~/workspace/browser_downloads/sess-1961581506/`
  — archivage durable à la publication conjointe
  §8.117 + §8.118 par le parent.

## 8.117.8 — Provenance (résumé, détail dans PROVENANCE_8117.md)

Données : GEO GSE205154 (OHSU Portland, contact Rosalie C.
Sears, PMID 39789181), matrice TPM capture d'exome SHA-256
`686582f0…` ; CSV de flux SHA-256
`847b3e84…`
(218 × 13, ordre KRAS croissant) ; protocole gelé SHA-256
`5d8ac6b3…` ; builder de nuls SHA-256
`298a7791…` ; workflow SHA-256
`64b4e380…`, run GitHub 47589756373
(18/18) ; extraction SHA-256
`e9d747e3…`, porte SHA-256
`7e867c1d…` ; vérification indépendante
écart 0 sur 202 runs. Nature des lignes : 218 tumeurs
primaires FFPE mesurées instrumentalement par les auteurs
(TPM déposés, capture d'exome), pas des échantillons
hypothétiques ; nuls = permutations des lignes réelles
entières, graines 12001–12200 + s42. Ce qui manque :
§8.117.7. Publication conjointe §8.117 + §8.118 par le
parent, selon le mandat du jour ; aucune fusion livre
blanc, aucun PDF, aucune poussée dans ce chantier.

— Fin de la §8.117. —
