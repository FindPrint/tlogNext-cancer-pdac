# PROVENANCE §8.115 — GSE181273, 19e paire (5 décembre 2026)

Provenance complète du lot §8.115 (porte 10 nuls graines
11601–11610 + s42, consolidation 190 nuls graines 11611–11800,
verdict FRAGILE à 200 nuls). Règle permanente : provenance
toujours nommée — source complète (ouvrage/auteur/date/dépôt/
URL), nature des lignes, comment chaque valeur a été produite,
hachages des données, ce qui manque. Aucune valeur inventée ;
chaque nombre de la section §8.115 est relu depuis
`extraction_8115.json`, `extraction_8115_porte.json`, le
protocole gelé, un journal ou le master_results.json du réel,
nommés à chaque fois. Tous les SHA-256 ci-dessous ont été
recalculés par sha256sum le 5 déc. 2026 à la rédaction.
Formulation en analyse uniquement, jamais en prédiction ;
aucun jugement clinique.

## 1. Source des données

- **Série :** NCBI GEO **GSE181273**, « The whole transcriptome
  RNA sequencing of tumor tissue samples from 61 pancreatic
  ductal adenocarcinoma patients », Wang P, Huang S, Fudan
  University, Shanghai. Soumise 1er août 2021, publique
  3 août 2021, PMID 34631279. URL :
  https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE181273.
  Plateforme GPL11154 (Illumina HiSeq 2000). BioProject
  PRJNA751379.
- **Matrice déposée :** `criblage_8115/GSE181273_PDAC.TPM.rawdata.txt.gz`,
  SHA-256
  `c0d9bd67f9a76620f05ef140a89833f88b29fd70e4508735c599c8bf8e330894`
  (identique au SHA gelé au protocole), 58 721 lignes × 61
  échantillons, identifiants Ensembl. Source : GEO FTP
  `https://ftp.ncbi.nlm.nih.gov/geo/series/…` (rapport de
  criblage §5).
- **Matrice série :** `criblage_8115/GSE181273_series_matrix.txt.gz`,
  SHA-256
  `ded5eaa32eb603f0a1d3908299009878b5b221e00f138e6aa6daaecb312a3b45`.
- **Échantillons :** PDAC_FFPE_01..61 (GSM5493952..), stade
  I/II, FFPE. « Réséqué » inféré du stade I/II, non écrit tel
  quel ; statut néoadjuvant absent des métadonnées — limites
  nommées au protocole.
- **Nature des lignes :** 61 tumeurs FFPE réelles, expression
  TPM mesurée instrumentalement par les auteurs (ARN total
  RNAstorm, SMARTer Stranded Total RNA-Seq Pico, STAR hg38,
  featureCounts GencodeV29), pas des échantillons
  hypothétiques, pas des mots humains. Valeurs prises telles
  que déposées, sans re-transformation, sans mise à l'échelle,
  sans imputation.
- **Portes (a)–(e) gelées §8.109 §0.1**, vérifiées par fichiers
  réels au criblage (`criblage_8115/RAPPORT_criblage_8115.md`,
  SHA-256
  `10a0f7418ed57af31b7d373be34617128d2466ea163360f6641069ae1f2a2774` ;
  scripts et sorties dans `criblage_8115/`, SHA complets dans
  `criblage_8115/SHA256_all.txt`) : (a) 61 primaires bulk
  stade I/II FFPE ≥ 40 ; (b) 12/12 gènes v4 (MUCL3 ex-DPCR1,
  remappage HGNC:21666 vérifié §8.109), 1 ligne chacun,
  0 manquante, 61/61 cas complets ; (c) KRAS présent,
  0 manquante, axe jamais colonne ; (d) Fudan Shanghai ≠
  centres des cohortes tenues, aucun recouvrement déclaré,
  standard du projet (absence non prouvable patient par
  patient) ; (e) matrice traitée libre sur GEO FTP.
  Aucune association lue avant le gel.

## 2. Protocole gelé et décision

- **Décision :** Zackary, 5 déc. 2026 16h46, « Fait tout cela »
  (19e paire + consolidation MTAP §8.116).
- **Protocole :** `PROTOCOL_8115_gse181273.md`, SHA-256
  `1e51ff273a9a65ea2bbf502745001fa1c7ba718190c2ffe7f78a5a92f1917ba7`,
  gelé 5 déc. 2026 ~16h55 EST, avant toute construction de CSV
  de flux et tout run. Portes, hiérarchie de choix
  (whole-transcriptome d'abord), construction, porte +
  consolidation inconditionnelle, règle §8.93 §4, livrables et
  conditions d'arrêt écrits avant tout résultat. Aucun
  paramètre changé après les résultats.
- `tlogNext-pdac-phase2`, `universal-log-research`, Kaggle :
  jamais touchés.

## 3. Construction du CSV et des nuls

- **Mapping ENSG** (HGNC vérifié §8.109, protocole §1) : PGC
  ENSG00000096088 ; REG4 ENSG00000134193 ; CLDN18
  ENSG00000066405 ; MUC17 ENSG00000169876 ; MUCL3
  ENSG00000168631 ; CR2 ENSG00000117322 ; KRT20
  ENSG00000171431 ; MUC2 ENSG00000198788 ; GSTM1
  ENSG00000134184 ; CEACAM5 ENSG00000105388 ; CLCA1
  ENSG00000016490 ; MUC16 ENSG00000181143 ; KRAS
  ENSG00000133703.
- **Constructeur :** `build_fluxes_8115_gse181273.py`, SHA-256
  `2d20cdf0439fd9425972899bc0805cdbbb10c6f4f82df3568cb8e590b9fa5cbc`
  (vérifie SHA matrice, unicité ENSG, portes, ordre des
  colonnes ; arrêt si porte échouée, aucun run).
- **CSV de flux :** `pdac_8115_gse181273_fluxes.csv`, SHA-256
  `e44cd3907e0e410b9659654c53b129e89de802d3952a9a514badd3fc13ca0c13`,
  61 lignes × 13 colonnes (`step` 0..60 + PGC, REG4, CLDN18,
  MUC17, MUCL3, CR2, KRT20, MUC2, GSTM1, CEACAM5, CLCA1,
  MUC16, ordre v4), tumeurs ordonnées par KRAS croissant, tri
  stable. Rapport : `build_fluxes_8115_report.json`, SHA-256
  `c1205efa2099ec308522df5e9a259c756e9dcbb63b43de7b42672f6831cba3de`
  (forme 58 721 × 61, 1 ligne par gène, 0 manquante, ordre des
  titres et valeurs KRAS triées consignés).
- **Builder de nuls gelé :**
  `nulls_lot_next/scripts/build_null_894.py`, SHA-256
  `298a7791b3c91cd4f9f4d49a077d0ffc5ed686fa43124be3168b2195fa3ce683`,
  `--control step` obligatoire, permutation de lignes
  entières, contrôle inchangé, même multiset de lignes, 0 NaN,
  même forme. CSV nuls locaux porte/ancre/s42 :
  `pdac_8115_gse181273_fluxes_nul_s<graine>.csv` (graines
  11601–11610, 11791–11800, s42) ; les 180 nuls GitHub sont
  régénérés sur le runner par le même builder (même graine =
  même nul). Nature des lignes des nuls : lignes réelles
  entières réassignées, aucune valeur synthétique.

## 4. Pipeline et runs

- **Pipeline :** v6.2,
  `~/workspace/runs/biophysique-hp35/universal_v6.2.0_cohen.py`,
  SHA-256
  `f07567c48a5625060c6c4dd7dbed3dd2df915b5c24c91ed6e8a4b735e5ec3abf`,
  re-vérifié par sha256sum à la rédaction, jamais modifié.
  CLI `python3 <pipeline> --input <csv> --mode fast --output
  <dir>`. Score principal maxsep
  (`run_pipeline.threshold_metadata.threshold_optimization.best_config.metrics.max_separation`),
  MC secondaire = 0,3·s_norm + 0,3·stabilité + 0,2·robustesse
  + 0,2·sharpness, jamais seul. Aveugle à T/Tc ; `step` jamais
  flux analysé.
- **Porte locale (réel + 10 nuls + s42) :** lanceur reprenable
  `run_porte_8115.sh`, journal `lot_8115_porte.log` : START
  5 déc. 2026 22h03:18 UTC, réel DONE rc=0 22h10:19 UTC,
  « PORTE TERMINÉE » 22h30:45 UTC, 13 runs comptés rc=0
  (journaux par run `logs_8115_reel.log`,
  `logs_8115__nul_s11601.log` … `logs_8115__nul_s42.log`).
  Dossiers `results_fast_v62_8115_gse181273/`,
  `results_fast_v62_8115_gse181273_nul_s11601/` …
  `…_nul_s11610/`, `…_nul_s42/`.
- **Incident de collision, nommé :** premier lancement
  concurrent 21h54:47 UTC (journal
  `lot_8115_porte_collision.log`) ; dossier du réel écrit en
  double, quarantiné sous
  `results_fast_v62_8115_gse181273_CONTAMINE_collision/`, son
  `master_results.json` illisible à la relecture (« Extra
  data », deux écritures concurrentes), jamais compté ni
  utilisé. Le réel et s11601 comptés sont les runs propres du
  relancement (22h03:18 → 22h10:19 UTC). Aucun dossier de run
  compté n'a été écrasé.
- **GitHub Actions (180 runs, graines 11611–11790) :** workflow
  `pipeline-nulls-lot-8115-consolidation.yml`, SHA-256
  `1af7eeaedb1550e4f7410bc0d41e8faf76f5c4c7bcf815cfab911877aa799da4`,
  run **47577715456**, **18/18 jobs succès** (blocs de 10 runs
  séquentiels par job). Artefacts
  `nulls-8115-gse181273-s<first>-s<last>` : 18 zip téléchargés
  par navigateur dans
  `~/workspace/browser_downloads/sess-1808975319/`, décompressés
  dans `results_fast_gha_8115_gse181273_nul_s<graine>/`
  (master_results.json + .gz) : **180/180 master_results.json**
  vérifiés à la rédaction.
- **Ancre locale (10 runs, graines 11791–11800) :** lanceur
  `run_anchor_8115.sh`, journal `lot_8115_anchor.log` :
  « ANCRE TERMINÉE » 22h48:28 UTC, **10/10 rc=0**, dossiers
  `results_fast_v62_8115_gse181273_nul_s11791/` … `…_s11800/`,
  journaux `logs_8115_anchor_s11791.log` … `…_s11800.log`.

## 5. Extraction, vérification, verdict

- **Extraction :** `extract_8115.py`, SHA-256
  `1e692c5fcd983350be33a8126972336facdae183a043089e22f206f269b7d141`,
  rc=0 (`extraction_8115_stdout.log`) →
  `extraction_8115.json`, SHA-256
  `9298f4c9d601b323450aa50a2ea7d9fbd0ab25f11831cc0ea785a553d6466216`
  (mode 200nuls : réel, 200 maxsep/MC de nuls par graine, s42,
  médiane/p95/min/max, % sous plancher, rang, verdict, MC,
  Spearman vs KRAS, nuls au-dessus du plancher) ;
  `extraction_8115_porte.json`, SHA-256
  `b8c597a75ef399ca9874c6983490f194e6b529bf428146569b4f5aea254710eb`
  (mode porte10, mêmes champs sur 10 nuls).
- **Table CSV des nuls : non produite** par l'extracteur,
  alors que le protocole §4 la prévoyait — manque nommé ; la
  table complète de la section §8.115.4 est générée depuis
  `extraction_8115.json`, aucun nombre ajouté.
- **Batterie Q/estimateurs/bruit du réel :** non consignée
  dans `extraction_8115.json` ; relue à la rédaction depuis
  `results_fast_v62_8115_gse181273/master_results.json`
  (source nommée dans la section). Non extractibles nommés :
  6/29 estimateurs non disponibles (TwoNN, DANCo, LevinaBickel,
  Lyapunov, MultifractalDeltaAlpha, SingularityFmax), top
  signatures Q5/Q6 clés anglaises absentes, 2 scores Q6 NaN,
  diagnostic bruit 0 score complet / 12 partiels.
- **Vérification indépendante :**
  `verify_8115_independent.py`, SHA-256
  `d0ee240fea1cb754f31ac688047b8e00e704ecfd4d12edc066e6fcbd338a36fd` :
  **202 runs relus** (réel + 200 nuls + s42), **écart max des
  scores 0**, p95 0,3434151739, médiane 0,2576040747, 91,5 %
  concordants (`verify_8115_stdout.log`).
- **Verdicts (règle gelée §8.93 §4) :** porte 10 nuls
  **FRAGILE** (9/10 = 90,0 % sous le plancher, rang 11/11) ;
  200 nuls **FRAGILE** (réel 0,3932, médiane nuls 0,2576, p95
  0,3434, max 0,3873, 183/200 = 91,5 % sous le plancher, rang
  201/201, s42 0,2406 écart +0,1526, MC nuls médiane 0,3373,
  p95 0,3514, 6/200 ≥ réel). Registre : **8 SOLIDES / 19
  paires jugées à 200 nuls**.
- **Section :** `section_8.115_gse181273.md` (SHA-256 calculé
  à la publication conjointe par le parent). Aucune fusion
  livre blanc, aucun PDF, aucune poussée, aucune Release dans
  ce chantier ; publication conjointe §8.115 + §8.116 ensuite.

## 6. Fichiers du chantier (SHA-256 recalculés)

| Fichier | SHA-256 |
|---|---|
| `PROTOCOL_8115_gse181273.md` | `1e51ff273a9a65ea2bbf502745001fa1c7ba718190c2ffe7f78a5a92f1917ba7` |
| `criblage_8115/GSE181273_PDAC.TPM.rawdata.txt.gz` | `c0d9bd67f9a76620f05ef140a89833f88b29fd70e4508735c599c8bf8e330894` |
| `criblage_8115/GSE181273_series_matrix.txt.gz` | `ded5eaa32eb603f0a1d3908299009878b5b221e00f138e6aa6daaecb312a3b45` |
| `criblage_8115/RAPPORT_criblage_8115.md` | `10a0f7418ed57af31b7d373be34617128d2466ea163360f6641069ae1f2a2774` |
| `build_fluxes_8115_gse181273.py` | `2d20cdf0439fd9425972899bc0805cdbbb10c6f4f82df3568cb8e590b9fa5cbc` |
| `build_fluxes_8115_report.json` | `c1205efa2099ec308522df5e9a259c756e9dcbb63b43de7b42672f6831cba3de` |
| `pdac_8115_gse181273_fluxes.csv` | `e44cd3907e0e410b9659654c53b129e89de802d3952a9a514badd3fc13ca0c13` |
| `pipeline-nulls-lot-8115-consolidation.yml` | `1af7eeaedb1550e4f7410bc0d41e8faf76f5c4c7bcf815cfab911877aa799da4` |
| `extract_8115.py` | `1e692c5fcd983350be33a8126972336facdae183a043089e22f206f269b7d141` |
| `verify_8115_independent.py` | `d0ee240fea1cb754f31ac688047b8e00e704ecfd4d12edc066e6fcbd338a36fd` |
| `extraction_8115.json` | `9298f4c9d601b323450aa50a2ea7d9fbd0ab25f11831cc0ea785a553d6466216` |
| `extraction_8115_porte.json` | `b8c597a75ef399ca9874c6983490f194e6b529bf428146569b4f5aea254710eb` |
| builder de nuls `build_null_894.py` | `298a7791b3c91cd4f9f4d49a077d0ffc5ed686fa43124be3168b2195fa3ce683` |
| pipeline v6.2 `universal_v6.2.0_cohen.py` | `f07567c48a5625060c6c4dd7dbed3dd2df915b5c24c91ed6e8a4b735e5ec3abf` |

Runs bruts : `results_fast_v62_8115_gse181273/` (réel),
`results_fast_v62_8115_gse181273_nul_s<graine>/` (porte 10 +
ancre 10 + s42), `results_fast_gha_8115_gse181273_nul_s<graine>/`
(180 GitHub), dossier quarantiné
`results_fast_v62_8115_gse181273_CONTAMINE_collision/` (hors
comptage), journaux `lot_8115_porte.log`,
`lot_8115_porte_collision.log`, `lot_8115_anchor.log`,
`logs_8115_*.log`, 18 zip dans
`~/workspace/browser_downloads/sess-1808975319/`.

## 7. Nature des lignes et ce qui manque

- Réel : 61 tumeurs PDAC FFPE stade I/II déposées, TPM mesurés
  par les auteurs, ordre KRAS croissant construit ici.
- Nuls : permutations des lignes réelles entières, contrôle
  `step` intact, graines 11601–11800 + s42, aucune valeur
  inventée ni hypothétique.
- Ce qui manque : statut néoadjuvant et « réséqué » explicite ;
  aucune strate déposée (pas de test stratifié) ; pureté et
  sous-type non déposés ; L7b light seulement ; diagnostic
  bruit incomplet ; table CSV des nuls non produite par
  l'extracteur ; ArrayExpress non ré-interrogé au criblage ;
  archivage durable des 18 zip et des 180 master_results.json
  GitHub à la publication conjointe par le parent (rétention
  GitHub limitée). Aucun remède démontré ; verdict en analyse,
  jamais en prédiction.
- Interdits respectés : `tlogNext-pdac-phase2`,
  `universal-log-research` et Kaggle non touchés ; pipeline et
  builder gelés jamais modifiés ; aucun paramètre changé après
  les résultats.
