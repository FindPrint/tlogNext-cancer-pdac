# PROVENANCE §8.113 — GSE313117, les deux variantes stratifiées (5 décembre 2026)

Provenance complète du lot §8.113 (variante A strate
`PurIST_tempus` 57/22 graines 11201–11400 ; variante B strate
`PurIST_rnaseq` 72/7 minimum abaissé à 7 graines 11401–11600 ;
200 nuls par variante). Règle permanente : provenance toujours
nommée — source complète, nature des lignes, comment chaque
valeur a été produite, hachages des données, ce qui manque.
Aucune valeur inventée ; chaque nombre de la section §8.113 est
relu depuis `extraction_8113.json`, le protocole gelé ou un
fichier listé ici. Formulation en analyse uniquement, jamais en
prédiction ; aucun jugement clinique.

## 1. Source des données — reprise §8.102/§8.111, re-vérifiée au gel

- **Série :** NCBI GEO **GSE313117**, PMID 41422185, Lee et
  coll., *NPJ Precision Oncology*, 20 déc. 2025, DOI
  10.1038/s41698-025-01228-6. Provenance complète des données
  déposées : `PROVENANCE_8111.md` (fichier clinique récupéré et
  haché au §8.111, appariement 79/79 écart 0,0).
- **CSV de flux tenu :** `pdac_8102_gse313117_fluxes.csv`,
  SHA-256
  `6b83243f7ddf26ec2b206373b4f0afaa3808572e336079b4f0ceb0ea999224b7`,
  79 lignes × 13 colonnes (`step` 0..78 + 12 flux v4), ordre
  KRAS ascendant, contrôle `step`, KRAS jamais un flux (§8.102).
  Nature des valeurs : expression TPM whole-transcriptome
  déposée, mesurée instrumentalement par les auteurs ; aucune
  transformation supplémentaire par ce projet.
- **Clinique GEO tenue :**
  `data/GSE313117_deidentified_clinical_data_final.csv.gz`,
  SHA-256
  `1c064fb4edff26b7e84643bdc77764b195d6fae08c6903442e445f1b721193f4`,
  URL exacte
  https://ftp.ncbi.nlm.nih.gov/geo/series/GSE313nnn/GSE313117/suppl/GSE313117_deidentified_clinical_data_final.csv.gz.
  Colonnes `PurIST_rnaseq` (Classical 72 / Basal-like 7) et
  `PurIST_tempus` (Classical 57 / Basal-like 22), 0 manquant,
  croisé 57/15/0/7, accord 64/79 = 81,0 %. PurIST est un
  classifieur d'expression publié, pas calculé ici ; les
  étiquettes sont des mots d'un classifieur déposé, pas des
  mesures de ce projet.
- **TPM tenu :** `data/GSE313117_tpm_whole_transcriptome.csv.gz`,
  SHA-256
  `28c946c4bfdf3fc23cd2fc787d3eb15d45e5bf093078e49cfd0171351d1a15b6`.
- **Réel relu, aucun run réel nouveau :** réel maxsep 0,426095,
  réel MC 0,363686, ordinaire §8.105 (médiane des 200 nuls
  ordinaires 0,237431, p95 0,347021, 193/200 sous le plancher,
  rang 201/201 ; MC 20/200 nuls ≥ réel), re-dérivé §8.111
  depuis `nulls_8105_gse313117_table.csv`.

## 2. Protocole gelé et décision

- **Décision :** Zackary, 5 déc. 2026 13h27, « Les deux
  variantes » (les deux verdicts rapportés tels quels même
  divergents, aucun choix après coup).
- **Protocole :** `PROTOCOL_8113_gse313117_variantes.md`,
  SHA-256
  `e59d6001456bf555319b482d915df56437fd95115ae4c21eacc2b25789db166a`,
  gelé 5 déc. 2026 13h28 EST (18h28 UTC), avant toute
  construction de nul et tout run §8.113. Portes, schéma de
  permutation, règle de verdict §8.93 §4 (plancher 0,07,
  définitions §8.106), conditions de renversement, lectures du
  compte (« 6/7 » / « 5/7 » sous chaque variante nommée,
  divergence rapportée sans moyenne) et limites écrits avant
  tout résultat. Aucun paramètre changé après les résultats.

## 3. Strates, builders, nuls

- **Strates A :** `strates_8113_gse313117_purist_tempus.csv`,
  SHA-256
  `9354a00aa6e36158eccb4932c707380ba6d9f0a0fcf1ce14f5a25ba32931ef66`
  (fichier séparé `step,strate`, jamais une colonne du CSV de
  flux ; le pipeline ne voit jamais les strates).
- **Strates B :** `strates_8113_gse313117_purist_rnaseq.csv`,
  SHA-256
  `3bfe476d353b71ec9d92f8f8593d91a03c9a9a43e50ccc7bf2cb331d772bdbe8`.
- **Builder gelé (A) :** `build_null_895_stratifie.py`,
  SHA-256
  `d93eb2f69fe2bcdc492873ad20b8ae5864e66143c8c16e0f45b2155491e6aaf2`,
  `--control` + `--strata` obligatoires, minimum de strate 10,
  jamais modifié.
- **Copie min7 (B) :** `build_null_8113_min7.py`, SHA-256
  `681b6583d3a3a4147df08c1e893e6645f7c1bdc3de55061aa03e204f4dd50f97`,
  diff minimal nommé (`MIN_STRATUM = 10` → `7` + en-tête),
  tests avant le lot : rejet d'une strate de 6, non-régression
  octet à octet vs original sur la strate tempus 57/22,
  original rejette toujours 72/7.
- **Schéma :** `rng = default_rng(graine)`, étiquettes en ordre
  trié, `perm[idx] = idx[rng.permutation(len(idx))]`, lignes
  entières permutées intra-strate, contrôle `step` inchangé,
  assertions du builder actives sur chaque nul.
- **Nuls :** 400 CSV construits localement
  (`lot_8113/pdac_8113_gse313117_fluxes_nul<A|B>_s<graine>.csv`),
  graines A 11201–11400 (réserve §8.106/§8.111), B 11401–11600
  (plage nouvelle, disjointe) ; SHA des 400 nuls dans
  `nulls_8113_sha256.json`, SHA-256
  `094645679634123345bd9d5cf19f0e970f48d05e4a3a3f6d8575b8a51ba2c970`.
  Nature des lignes des nuls : lignes réelles entières
  réassignées à l'intérieur de leur strate — aucune valeur
  synthétique, aucun échantillon hypothétique.

## 4. Pipeline et runs

- **Pipeline :** v6.2, `~/workspace/runs/biophysique-hp35/universal_v6.2.0_cohen.py`,
  SHA-256
  `f07567c48a5625060c6c4dd7dbed3dd2df915b5c24c91ed6e8a4b735e5ec3abf`,
  re-vérifié après le lot (5 déc. 2026, ce contrôle), jamais
  modifié. CLI `python3 <pipeline> --input <csv> --mode fast
  --output <dir>`. Score principal maxsep, MC secondaire.
  Aveugle : il ne voit ni T, ni Tc, ni les strates ; `step`
  n'est jamais un flux analysé.
- **Temps d'un run mesuré** avant routage : 9 min 51 s (run
  local nulA s11201, hors comptage, §6) → route GitHub +
  ancre locale.
- **GitHub (380 runs) :** workflow
  `pipeline-nulls-lot-8113-variantes.yml`, SHA-256
  `374a05e141563f96ca608560f07e38fcc140a5d98f6c47db8c10a9b4a13f9ca6`,
  poussé sur `main` de `FindPrint/tlogNext-cancer-pdac`,
  commit `37433b11e1c1b4b4ee7bdc3b9d9ff1a5e1c5a2d8` (description
  étendue préremplie par GitHub restée associée au commit,
  nommée au journal du jour) ; prérequis poussés par connecteur,
  commit `03e3453a`, vérifiés bit à bit à distance. Run
  **47556301264**,
  https://github.com/FindPrint/tlogNext-cancer-pdac/actions/runs/47556301264,
  matrice A/B × blocs 0–18 (38 jobs, 10 runs séquentiels par
  job, `ubuntu-latest`, Python 3.12, dépendances épinglées aux
  versions locales), **38/38 succès**, terminé 19h47 UTC le
  5 déc. 2026. Nuls régénérés sur le runner par le builder de
  la variante à partir du CSV réel ; le workflow vérifie les
  SHA du pipeline, du CSV réel, des strates et du builder avant
  de tourner et échoue si un SHA diffère.
- **Artefacts :** 38 × `nulls-8113-<A|B>-s<first>-s<last>`
  (A s11201–s11390 par blocs de 10 ; B s11401–s11590),
  master_results.json gzippés seulement, rétention 7 jours.
  Téléchargés par navigateur le 5 déc. 2026 16h11–16h17 EST,
  **38/38**, dans
  `~/workspace/browser_downloads/sess-898848238/`
  (350 Mo au total) ; API artefacts non utilisée (401/403
  connus). Premier essai sur `FindPrint/tlogNext-pipeline-actions`
  = 404, 0 artefact, nommé ; dépôt corrigé depuis le journal
  du jour (`tlogNext-cancer-pdac`).
- **Ancre locale (20 runs) :** `run_anchor_8113.sh` (lanceur
  reprenable, saute les terminés, n'écrase jamais un dossier de
  run, chemins absolus `/home/hatch`), unité systemd
  `lot-8113-anchor`, 2 workers. A s11391–s11400, B
  s11591–s11600. Démarrée 18h50:46 UTC ; redémarrage machine
  15h13 EST (20h13 UTC) l'a tuée à 16/20 (A 10/10, B 6/10,
  s11597–s11598 interrompus, dossiers vides) ; relancée
  15h41 EST (20h41:10 UTC), reprise s11597+s11598 ; journal
  `lot_8113/anchor_8113.log` : END B s11600 rc=0 et
  « ANCRE TERMINÉE » 20h48:33 UTC, **20/20**.
- **Déballage :** `unpack_8113_artifacts.py`, SHA-256
  `56b086ce089ab90a5948fe7840335a1adaca892766d920928c5377a5e98f8f77`
  (écrit pour ce contrôle ; contrôle 38/38 artefacts, 10
  membres par zip, dossier et graine de chaque membre, refus
  d'écraser un master_results.json existant différent) →
  `lot_8113/results_fast_gha_8113_gse313117_nul<A|B>_s<graine>/master_results.json`,
  **380/380 GitHub + 20/20 locale** vérifiés.

## 5. Extraction, vérification, verdicts

- **Extraction :** `extract_8113.py`, SHA-256
  `307b0fcfee07a08452ad78bf4a399abed68dfeb6ed006c8c756bd30ec67066bf`
  (adapté d'`extract_8110.py`, garde-fou refusant un lot
  incomplet par variante, exit 2 + manquants) →
  `extraction_8113.json`, SHA-256
  `8befcefdeffc9a391352333a26ac2dff7c5d806516e490be2e93794da07f4a48` ;
  `nulls_8113_table.csv`, SHA-256
  `4de8be7ed4d2ea544e7e2be5b5598f1709e3c41062a492ffa32213d5d71e88e6`
  (400 lignes : variante, graine, source github/local, maxsep,
  MC, seuil, Delta, écart réel − nul).
- **Vérification indépendante :** `verify_8113_independent.py`,
  SHA-256
  `1db4434ec563da997b2e1a9939873be274dab02b5cd94d094a099370a73eca56`
  (re-lecture des 400 master_results.json par un chemin de code
  séparé, aucun import partagé, recomposition MC, verdicts
  recalculés) : écart **0 sur les 800 scores** (maxsep et MC
  des 400 nuls), médianes, % sous plancher, rangs et verdicts
  concordants ; écart maximal sur 806 comparaisons =
  **1,11×10⁻¹⁶**, uniquement l'interpolation linéaire du p95
  (formule manuelle vs `numpy.percentile`, dernier bit
  flottant, A et B). Le script sort en code 1 sur ce critère
  strict ; nommé tel quel dans la section, script non retouché
  après coup. Aucun verdict n'en dépend (marges au p95
  +0,1026 et +0,0955).
- **Verdicts (règle gelée §8.93 §4) :** A — médiane 0,245680,
  p95 0,323470, 197/200 = 98,5 % sous le plancher, rang 201/201,
  **SOLIDE-stratifié (variante A)**, lecture « 6/7 sous la
  variante A » ; B — médiane 0,241848, p95 0,330640, 194/200 =
  97,0 %, rang 201/201, **SOLIDE-stratifié (variante B)**,
  lecture « 6/7 sous la variante B ». MC secondaire : A 25/200
  nuls ≥ réel MC, B 27/200 — ne sépare pas, rapporté à côté.
- **Section :** `section_8.113_gse313117_variantes_stratifiees.md`
  (SHA-256 calculé à la publication conjointe par le parent).
  Aucune fusion livre blanc, aucun PDF, aucune poussée, aucune
  Release dans cette piste (parent) ; publication conjointe
  §8.113 + §8.114 ensuite.

## 6. Hors comptage, nommé

- Run local `lot_8113/results_fast_8113_gse313117_nulA_s11201/`
  (mesure de temps avant routage) : maxsep 0,390510074006384,
  identique au bit près au run GitHub s11201 — contrôle de
  déterminisme, graine comptée une seule fois via GitHub,
  jamais dans les 200 de la variante A en double.
- Premier téléchargement tenté sur le mauvais dépôt
  (`tlogNext-pipeline-actions`, 404) : 0 fichier, aucun effet.

## 7. Fichiers du chantier (SHA-256)

| Fichier | SHA-256 |
|---|---|
| `PROTOCOL_8113_gse313117_variantes.md` | `e59d6001456bf555319b482d915df56437fd95115ae4c21eacc2b25789db166a` |
| `pipeline-nulls-lot-8113-variantes.yml` | `374a05e141563f96ca608560f07e38fcc140a5d98f6c47db8c10a9b4a13f9ca6` |
| `strates_8113_gse313117_purist_tempus.csv` | `9354a00aa6e36158eccb4932c707380ba6d9f0a0fcf1ce14f5a25ba32931ef66` |
| `strates_8113_gse313117_purist_rnaseq.csv` | `3bfe476d353b71ec9d92f8f8593d91a03c9a9a43e50ccc7bf2cb331d772bdbe8` |
| `build_null_8113_min7.py` | `681b6583d3a3a4147df08c1e893e6645f7c1bdc3de55061aa03e204f4dd50f97` |
| `nulls_8113_sha256.json` | `094645679634123345bd9d5cf19f0e970f48d05e4a3a3f6d8575b8a51ba2c970` |
| `unpack_8113_artifacts.py` | `56b086ce089ab90a5948fe7840335a1adaca892766d920928c5377a5e98f8f77` |
| `extract_8113.py` | `307b0fcfee07a08452ad78bf4a399abed68dfeb6ed006c8c756bd30ec67066bf` |
| `verify_8113_independent.py` | `1db4434ec563da997b2e1a9939873be274dab02b5cd94d094a099370a73eca56` |
| `extraction_8113.json` | `8befcefdeffc9a391352333a26ac2dff7c5d806516e490be2e93794da07f4a48` |
| `nulls_8113_table.csv` | `4de8be7ed4d2ea544e7e2be5b5598f1709e3c41062a492ffa32213d5d71e88e6` |
| pipeline v6.2 `universal_v6.2.0_cohen.py` | `f07567c48a5625060c6c4dd7dbed3dd2df915b5c24c91ed6e8a4b735e5ec3abf` |

Runs bruts : `lot_8113/results_fast_gha_8113_…` (380 dossiers,
master_results.json seulement), `lot_8113/results_fast_8113_…`
(20 dossiers d'ancre complets + s11201 hors comptage),
`lot_8113/anchor_8113.log`, 400 CSV de nuls dans `lot_8113/`,
38 zip dans `~/workspace/browser_downloads/sess-898848238/`.

## 8. Nature des lignes et ce qui manque

- Réel : 79 tumeurs PDAC déposées, expression TPM mesurée par
  les auteurs, ordre KRAS ascendant construit au §8.102 ;
  étiquettes PurIST déposées (classifieur publié, deux bras).
- Nuls : permutations intra-strate des lignes réelles entières,
  graines nommées, aucune valeur inventée ni hypothétique.
- Ce qui manque : le test strict même-bras à minimum 10 reste
  impossible sur ces données (§8.111) ; une seule structure
  préservée à la fois ; ni pureté, ni stade, ni fichiers bruts
  RNA-seq déposés ; compagnons du réel non relus dans ce lot ;
  archivage durable des 38 zip et des 400 master_results.json à
  la publication conjointe par le parent (rétention GitHub
  7 jours). Aucun remède démontré ; verdicts en analyse,
  jamais en prédiction.
- Interdits respectés : `tlogNext-pdac-phase2`,
  `universal-log-research` et Kaggle non touchés ; pipeline et
  builder original jamais modifiés ; aucune troisième variante.
