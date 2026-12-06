# PROVENANCE §8.117 — GSE205154, 20e paire (5 décembre 2026)

Provenance complète du lot §8.117, règle permanente du
27 oct. 2026 : source complète, nature des lignes, comment
chaque valeur a été produite, hachages, ce qui manque.
Verdict : **NON à 200 nuls** (réel maxsep 0,2123, rang
189/201, 39/200 = 19,5 % sous le plancher
0,07). Registre : 8 SOLIDES / 20 paires jugées à 200 nuls.
Analyse uniquement, jamais prédiction, aucun jugement
clinique. `tlogNext-pdac-phase2`, `universal-log-research`,
Kaggle : jamais touchés.

## 1. Source des données

- Base : NCBI GEO, accession **GSE205154**, « Bulk RNA-Seq
  gene expression data for 289 primary and metastatic
  pancreatic ductal adenocarcinoma (PDAC) tumor samples from
  FFPE blocks ». URL :
  https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE205154
- Origine : OHSU Portland, contact Rosalie C. Sears ;
  soumise 31 mai 2022, publique 30 sept. 2024, PMID
  39789181, plateforme GPL20301, sous-série de GSE281129.
  Extraction/séquençage Tempus, revue pathologique
  OHSU + Tempus (détails au protocole gelé §0).
- Fichier déposé : `GSE205154_Gene_Level_TPM_Estimates.txt.gz`,
  SHA-256
  `686582f0c00467de844d9ee93356e192da2c03c047f804f2b9d5270c4b62f152`,
  60 554 lignes × 289 échantillons (+5 colonnes annotation :
  ID, ensembl_gene_id, hgnc_symbol, gene_biotype, gene_name).
- Sélection : `tumor type: Primary` ET `tissue: Pancreas`
  = 218/289 (71 métastatiques exclues) ; 12/12 gènes v4
  (PGC, REG4, CLDN18, MUC17, MUCL3 ex-DPCR1 HGNC:21666,
  CR2, KRT20, MUC2, GSTM1, CEACAM5, CLCA1, MUC16), 1 ligne
  chacun, 0 manquante, cas complets 218/218 ; KRAS présent,
  axe d'ordre seulement, jamais colonne.
- Nature des valeurs : TPM estimé (kallisto/tximport),
  blocs FFPE, **capture d'exome xGEN**, prises telles que
  déposées : aucune re-transformation, aucune mise à
  l'échelle, aucune imputation. Ce sont des mesures
  instrumentales des auteurs, pas des échantillons
  hypothétiques, pas des mots humains.
- Limites de source : primaires sélectionnées sur devenir
  métastatique (foie vs poumon), cohorte enrichie non
  populationnelle ; unicité patient non démontrable (titres
  ST- uniques, pas d'ID patient) ; indépendance vis-à-vis
  des cohortes tenues au standard du projet (OHSU ≠ centres
  tenus, aucun recouvrement déclaré).
- Antériorité : repli nommé du criblage §8.115, écartée
  alors par hiérarchie gelée (whole-transcriptome >
  effectif) ; aucune association lue avant le gel §8.117.

## 2. Protocole gelé et décision

- Go de Zackary : 5 déc. 2026 18h57, « Fait tout cela »
  (20e paire + synthèse §8.118).
- Protocole : `PROTOCOL_8117_gse205154.md`, gelé 5 déc. 2026
  ~19h00 EST, avant toute construction de CSV et tout run ;
  SHA-256 `5d8ac6b3a401150f31548560c78a13c992df251e93f711d50c017e0124b27232`.
- Hypothèse gelée §0.1 : capture d'exome vs
  whole-transcriptome, deux issues informatives nommées
  d'avance, aucune importée comme conclusion.
- Règle de verdict gelée §8.93 §4 : plancher 0,07 ; SOLIDE
  si réel > p95 ET ≥ 95 % sous le plancher ; FRAGILE si
  réel > médiane mais ≤ p95, ou 50–95 % ; NON si réel ≤
  médiane ou < 50 %. Percentile linéaire numpy. Porte
  10 nuls puis consolidation 200 inconditionnelle, gelée
  d'avance.
- Score principal maxsep (adopté 20 nov. 2026), MC
  secondaire jamais seul ; s42 hors distribution ; tests
  directs Spearman ne décident pas ; contrôle `step` jamais
  flux analysé ; pipeline aveugle à T/Tc.

## 3. Construction du CSV et des nuls

- Constructeur : `build_fluxes_8117_gse205154.py`, SHA-256
  `48d2190964107b88d9608d55b3bf5aafc7aa80159a223af5b15de4d0df8aa318` ;
  rapport `build_fluxes_8117_report.json`, SHA-256
  `522fb20ec47afd1a012fc2d56f37a253304d59453d8278c6e679e86da4cef7a8`
  (forme matrice, n_primary = 218, gènes/ENSG, titres et
  valeurs KRAS triées).
- CSV réel : `pdac_8117_gse205154_fluxes.csv`, SHA-256
  `847b3e847a6f030c90191e2876331b433a4ff24e940b0d1b01ed87d949cfdf9f`,
  218 lignes + en-tête, `step` 0..217 + 12 flux ordre v4,
  ordre KRAS croissant, tri stable.
- Builder de nuls gelé : `build_null_894.py`, SHA-256
  `298a7791b3c91cd4f9f4d49a077d0ffc5ed686fa43124be3168b2195fa3ce683`,
  `--control step` obligatoire, permutation de lignes
  entières (default_rng(graine)), contrôle inchangé, même
  multiset de lignes, 0 NaN. Même script/graine/réel en
  local et sur runner GitHub.
- Graines : porte 12001–12010, s42 classique, consolidation
  GitHub 12011–12190, ancre locale 12191–12200 ; sans
  recouvrement (dernières 11801–11987 §8.116). Distribution
  finale 200 nuls + s42 séparé.

## 4. Pipeline et runs

- Pipeline : v6.2 `universal_v6.2.0_cohen.py`, SHA-256
  `f07567c48a5625060c6c4dd7dbed3dd2df915b5c24c91ed6e8a4b735e5ec3abf`,
  jamais modifié ; commande gelée : `--input <csv> --mode
  fast --output <dossier>`, exit 0 exigé, dossiers jamais
  écrasés, lanceur reprenable, systemd-run chemins absolus
  /home/hatch.
- Local (porte + ancre) : `run_lot_8117.sh` SHA-256
  `8ffc6b5bc66b16b7f4a579e56976249f05ed72d5d058ce1b4f4c2245c9ac876b` ; journal
  `lot_8117.log` SHA-256 `4f4112e9266284133b55c19e274e5d35bc6fb1ea17cfe43cb9059ff8b595f3b3` ;
  « PORTE TERMINEE » 2026-12-06T00:46:36Z, « ANCRE
  TERMINEE » 2026-12-06T01:26:17Z, tous rc=0 ; dossiers
  `results_fast_v62_8117_gse205154/` (réel),
  `..._nul_s12001..s12010`, `..._nul_s42`,
  `..._nul_s12191..s12200`, chacun avec `master_results.json`
  (ancre vérifiée 10/10 le 5 déc. 2026 20h40 EST, unité
  `lot-8117-porte` inactive car terminée).
- GitHub Actions : dépôt FindPrint/tlogNext-cancer-pdac
  (public), workflow `pipeline-nulls-lot-8117-consolidation`
  (fichier local `pipeline-nulls-lot-8117-consolidation.yml`,
  SHA-256 `64b4e380f48f471f89488d295c0b941caaed5182d2bcd53ebf4fd00072dbb8d3`),
  run **47589756373**, `workflow_dispatch` par FindPrint sur
  `main`, commit `1fa450f` (affiché sur la page du run),
  déclenché 5 déc. 2026 19h48 EST, durée affichée
  37 min 40 s, **18/18 jobs succès**, 180 runs graines
  12011–12190 ; avertissements Node.js 20 déprécié sans
  effet. URL : https://github.com/FindPrint/tlogNext-cancer-pdac/actions/runs/47589756373
  Le commit du CSV de flux poussé avant déclenchement
  (`776cc95a`) et celui du workflow (`1fa450f9`) sont ceux
  rapportés par le parent le 5 déc. 19h49 EST ; le commit
  affiché sur la page du run (`1fa450f`) a été relu au
  contrôle du 5 déc. 20h41 EST.
- Artefacts : 18 zip `nulls-8117-gse205154-s<first>-s<last>`
  (s12011-s12020 … s12181-s12190, ~10,5–10,7 MB),
  téléchargés par navigateur le 5 déc. 2026 20h42–20h45 EST
  dans `~/workspace/browser_downloads/sess-1961581506/` ;
  chaque zip contient 10 `master_results.json.gz` ;
  intégrité zip vérifiée (`testzip`), décompression gzip,
  JSON relu, dans
  `results_fast_gha_8117_gse205154_nul_s<graine>/master_results.json` ;
  **180/180**, graines 12011–12190 sans trou ni doublon ;
  manifeste `manifest_8117_gha_180.json` (zip source,
  membre, octets, SHA-256 par fichier), SHA-256
  `93abafd80c3904a02310299006c1102a09e264236336ea114575f0dc579ada33`.

## 5. Extraction, vérification, verdict

- Extracteur : `extract_8117.py`, SHA-256
  `9e5bef9146ad1ca91799d069825c112d53e4d98ed8cc1d25b8c59b875bdcecbf`, garde-fou lot complet
  (refuse un lot incomplet) ; maxsep lu à
  `run_pipeline.threshold_metadata.threshold_optimization.best_config.metrics.max_separation` ;
  MC = 0,3·s_norm + 0,3·stabilité + 0,2·robustesse +
  0,2·sharpness. Sorties : `extraction_8117.json` SHA-256
  `e9d747e359315b688541df8e7eec25aab9834286bd530e66a1819463c805bbae`,
  `extraction_8117_porte.json` SHA-256
  `7e867c1d5b488a1bcb3705850977e25b114bc1e246d30eaf8db29c666cb4b9b0`.
- Vérification indépendante : `verify_8117_independent.py`,
  SHA-256 `ff16d83be9c6b91b4fb5fed63a375c92a25316511259996022e2e406b86b6da3`,
  chemin de lecture distinct, **202 runs relus, écart max
  des scores 0**, p95/médiane/% concordants.
- Porte 10 : NON (réel 0,2123, médiane 0,1581, p95
  0,2030, 1/10 sous plancher, rang
  10/11, s42 écart -0,0061, MC nuls ≥ réel
  2/10).
- Consolidation 200 : **NON** (min 0,0509, médiane
  0,1656, p95 0,2187, max 0,2540,
  39/200 = 19,5 % sous plancher, rang
  189/201, 12/200 nuls ≥ réel, MC médiane
  0,3265, p95 0,4729,
  34/200 MC ≥ réel).
- Tests directs (ne décident pas) : Δρ médian
  +0,1119, 11/12 positifs, détail
  §8.117.5.
- Section : `section_8.117_gse205154.md` et cette
  provenance générées par `generate_section_8117.py`
  (SHA-256 `68147a6fc5ad83072cea8f6bb0ba28fee11cac2aa51ebf741ddd1b0a210dd3d6`) depuis
  les extractions et master du réel/s42, sans nombre de
  résultat saisi à la main ; table `table_8117_200nuls.csv`
  SHA-256 `0f551ae3abaf5a6c4e630b283894695c0d061aa390cb081489fe223332054b03`.
- Registre : 8 SOLIDES / 19 → **8 SOLIDES / 20 paires
  jugées à 200 nuls**. Publication conjointe §8.117 +
  §8.118 par le parent ; aucune fusion/PDF/Release dans ce
  chantier.

## 6. Fichiers du chantier (SHA-256 recalculés)

- `PROTOCOL_8117_gse205154.md` : `5d8ac6b3a401150f31548560c78a13c992df251e93f711d50c017e0124b27232`
- `build_fluxes_8117_gse205154.py` : `48d2190964107b88d9608d55b3bf5aafc7aa80159a223af5b15de4d0df8aa318`
- `build_fluxes_8117_report.json` : `522fb20ec47afd1a012fc2d56f37a253304d59453d8278c6e679e86da4cef7a8`
- `pdac_8117_gse205154_fluxes.csv` : `847b3e847a6f030c90191e2876331b433a4ff24e940b0d1b01ed87d949cfdf9f`
- `pipeline-nulls-lot-8117-consolidation.yml` : `64b4e380f48f471f89488d295c0b941caaed5182d2bcd53ebf4fd00072dbb8d3`
- `run_lot_8117.sh` : `8ffc6b5bc66b16b7f4a579e56976249f05ed72d5d058ce1b4f4c2245c9ac876b`
- `lot_8117.log` : `4f4112e9266284133b55c19e274e5d35bc6fb1ea17cfe43cb9059ff8b595f3b3`
- `extract_8117.py` : `9e5bef9146ad1ca91799d069825c112d53e4d98ed8cc1d25b8c59b875bdcecbf`
- `verify_8117_independent.py` : `ff16d83be9c6b91b4fb5fed63a375c92a25316511259996022e2e406b86b6da3`
- `extraction_8117.json` : `e9d747e359315b688541df8e7eec25aab9834286bd530e66a1819463c805bbae`
- `extraction_8117_porte.json` : `7e867c1d5b488a1bcb3705850977e25b114bc1e246d30eaf8db29c666cb4b9b0`
- `manifest_8117_gha_180.json` : `93abafd80c3904a02310299006c1102a09e264236336ea114575f0dc579ada33`
- `table_8117_200nuls.csv` : `0f551ae3abaf5a6c4e630b283894695c0d061aa390cb081489fe223332054b03`
- `generate_section_8117.py` : `68147a6fc5ad83072cea8f6bb0ba28fee11cac2aa51ebf741ddd1b0a210dd3d6`
- `section_8.117_gse205154.md`, `PROVENANCE_8117.md` :
  générés par le script ci-dessus (hachages à la
  publication, un fichier ne contient pas son propre
  hachage).
- Runs bruts : 202 dossiers `results_fast_*_8117_*` dans
  `~/workspace/runs/pdac-v6/` (réel, s42, 200 nuls),
  `master_results.json` chacun ; 18 zip sources dans
  `~/workspace/browser_downloads/sess-1961581506/`.

## 7. Nature des lignes et ce qui manque

- Lignes réelles : 218 tumeurs primaires PDAC FFPE mesurées
  instrumentalement (TPM capture d'exome déposés par les
  auteurs), ordonnées par KRAS croissant ; aucune ligne
  hypothétique, aucun mot humain comme valeur.
- Lignes nulles : permutations des lignes réelles entières
  (graines 12001–12200 + s42), contrôle `step` intact ;
  elles ne testent que l'ordre KRAS.
- Ce qui manque : ID patient (unicité non démontrable),
  strates/sous-types déposés (pas de test stratifié),
  L7b full (light seulement), archivage durable des
  artefacts GitHub (rétention limitée) et publication
  conjointe §8.117 + §8.118 (parent). Aucun remède
  démontré ; verdict d'analyse, pas de prédiction.
