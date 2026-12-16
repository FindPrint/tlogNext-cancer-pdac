# PROVENANCE §8.120 — GSE205154 au nul stratifié sur le devenir métastatique

Date : 14 décembre 2026 (gel 19h03 EST ; lot 19h03–22h29 EST /
00h03–03h29 UTC le 15 déc.). Go de Zackary : 14 déc. 2026 18h51
(« Fait tout cela », lot §8.119 + §8.120 + §8.121). Verdict :
**NON-stratifié à 200 nuls** (réel maxsep 0,2123, rang 190/201,
30/200 = 15,0 % sous le plancher 0,07) ; lecture gelée : la
sélection mesurée n'explique pas seule le NON ordinaire §8.117 ;
capture contre cohorte non tranché ; registre ordinaire inchangé
8/20. Formulation en analyse uniquement, jamais en prédiction ;
aucune affirmation clinique.

## Sources (complètes, avec URL)

- Série GEO GSE205154 :
  https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE205154
  (« Bulk RNA-Seq gene expression data for 289 primary and
  metastatic pancreatic ductal adenocarcinoma (PDAC) tumor
  samples from FFPE blocks », OHSU Portland, contact Rosalie C.
  Sears, soumise 31 mai 2022, publique 30 sept. 2024,
  plateforme GPL20301, sous-série de GSE281129, PMID 39789181).
  Matrice déposée `GSE205154_Gene_Level_TPM_Estimates.txt.gz`
  SHA-256
  `686582f0c00467de844d9ee93356e192da2c03c047f804f2b9d5270c4b62f152` ;
  série SHA-256
  `9df141a429da8a69984a71c72a4bbbeba910c8f0f7264df05ae596165daf172b`
  (tenues depuis §8.117). Nature des valeurs : TPM estimé
  (kallisto/tximport), blocs FFPE, capture d'exome xGEN
  (extraction/séquençage Tempus, revue pathologique OHSU +
  Tempus) — mesures instrumentales déposées, prises telles que
  déposées, sans re-transformation, sans mise à l'échelle, sans
  imputation. Le dépôt GEO ne contient que 3 lignes de
  caractéristiques (tumor type, tissue, cell type) : aucune
  variable de devenir par primaire.
- Article source : Link, J. M. et al., « … », Nature Cancer
  2025, PMID 39789181, DOI 10.1038/s43018-024-00881-3.
  Cohorte clinique : cohorte foie = métastases hépatiques
  développées (130 patients), cohorte poumon = métastases
  pulmonaires sans foie (35 patients) ; primaires foie-ou-poumon
  n = 76 (Fig. 1i). Données brutes dbGaP phs003597.v1.p1 en
  accès contrôlé : **non utilisées** (budget zéro, ressources
  libres seulement).
- Variable de devenir : `Supplemental_Dataset_1.xlsx` du dépôt
  des auteurs `engjen/Liver_Lung_PDAC` (cité dans la déclaration
  de disponibilité des données de l'article), SHA-256
  `62ad13428601b8a216284d4f5b75569035d96849b4d99866564b6f4d06ef6e98`,
  293 616 octets. Feuilles utilisées : `RNA_Specimen_Metadata`
  (289 spécimens : Liver_Met_Present, Lung_Met_Present) et
  `Patient_Metadata` (422 patients : Cohort Liver/Lung/vide).
  Lecture par visualisation simple du fichier converti et
  transcription manuelle des colonnes nécessaires dans des CSV
  propres au projet ; aucun code du dépôt exécuté, chargé ou
  importé. Nature des valeurs : étiquettes cliniques de devenir
  (indicateurs foie/poumon par spécimen et par patient) —
  mots/étiquettes humaines cliniques transcrites, pas des
  mesures instrumentales. Blanc = NA (README du dépôt) = non
  documenté.
- Transcriptions auditées (portes avant gel,
  `build_strates_8120.py` SHA-256
  `7febca65cf78aebfee2e74ada565dcd25b4493f9c8ef461ad70f29c3cf3076cd`,
  rapport `audit_8120_report.json` SHA-256
  `8ceb155805989c2c1020da077e51c61937ba60e734ff50e3d1335be73ef16851`) :
  - `audit_8120_specimens_transcription.csv` SHA-256
    `78030b9fcfc399bea153d909881f947ce9c59d0b0a79fce8efaefc9627027e28` :
    289/289 identifiants égaux aux titres GEO, 0 doublon, 218
    Primary/Pancreas, 71 Met ; 3 écarts de site sur des Met
    exclues (ST-00020064-M, ST-00020092-M, ST-00020154-M),
    nommés, sans effet sur les 218.
  - `audit_8120_patients_cohort_transcription.csv` SHA-256
    `dbad02e9c55119c36532461bc1fec07eb4478cf81b61b9184ca0248dfbcab768` :
    130 Liver + 35 Lung + 257 vide = 422 patients, conforme à
    l'article.
  - Porte croisée : indicateurs de spécimen = Cohort patient
    pour 289/289 spécimens, 0 écart ; primaires foie-ou-poumon
    76/218 (Fig. 1i) ; foie+poumon simultanés 19/218.
  - Reconstruction : CSV de flux §8.117 revérifié valeur par
    valeur depuis la matrice TPM déposée, écart absolu maximal
    0,0.
- Strates : `strates_8120_gse205154.csv` SHA-256
  `fbb81a8189dbadd2923896a769563e6765ba0001703d7ee121f448b95e7fb385`
  (step,strate ; fichier séparé, jamais une colonne de flux) :
  foie 58/218 (58 patients), poumon_sans_foie 18/218 (17
  patients, ST-00019598 en double), ni_foie_ni_poumon_documente
  142/218 (141 patients, ST-00017945 en double).
- CSV de flux réel §8.117 : `pdac_8117_gse205154_fluxes.csv`
  SHA-256
  `847b3e847a6f030c90191e2876331b433a4ff24e940b0d1b01ed87d949cfdf9f`
  (218 lignes, step 0..217 ordre KRAS croissant + 12 flux ordre
  v4 : PGC, REG4, CLDN18, MUC17, MUCL3, CR2, KRT20, MUC2,
  GSTM1, CEACAM5, CLCA1, MUC16 ; KRAS axe, jamais colonne).

## Protocole, code, portes

- Protocole gelé : `PROTOCOL_8120_gse205154_stratifie.md`
  SHA-256
  `a97fe3e3c71243562ff68fd62daa17baa59991735166477e8838e81050d62a65`
  (14 déc. 2026 19h03 EST, avant toute construction de nul
  stratifié et tout run §8.120 ; lecture gelée §1, règle §4,
  livrables §5).
- Pipeline v6.2 : `~/workspace/runs/biophysique-hp35/universal_v6.2.0_cohen.py`
  SHA-256
  `f07567c48a5625060c6c4dd7dbed3dd2df915b5c24c91ed6e8a4b735e5ec3abf`,
  jamais modifié, `--mode fast`. Pipeline aveugle à T/Tc ;
  contrôle `step` jamais flux analysé ; strates dans le harnais
  de nul seulement.
- Builder stratifié gelé :
  `nulls_lot_next/scripts/build_null_895_stratifie.py` SHA-256
  `d93eb2f69fe2bcdc492873ad20b8ae5864e66143c8c16e0f45b2155491e6aaf2`
  (permutation de lignes entières à l'intérieur des strates,
  `default_rng(graine)`, contrôle `step` inchangé, minimum de
  strate 10, `--strata` obligatoire).
- Builder ordinaire (porte d'équivalence seulement) :
  `nulls_lot_next/scripts/build_null_894.py` SHA-256
  `298a7791b3c91cd4f9f4d49a077d0ffc5ed686fa43124be3168b2195fa3ce683`.
- Porte d'équivalence (§3, avant tout run, revérifiée à
  l'extraction) : strate unique + graine 12401 → builder 895 =
  builder 894 octet à octet ;
  `test_8120_nul_894_s12401.csv` et
  `test_8120_nul_895_unique_s12401.csv` SHA-256 identiques
  `0af3e2106771a49c9821c77ef41c60ac4ee07b9d8d16e76b0cd31e71f762b117`
  (`cmp` sans différence). Porte passée.
- CSV nuls porte+ancre générés localement (20) :
  `pdac_8120_gse205154_fluxes_strat_nul_s<graine>.csv`
  (s12401–s12410, s12591–s12600), vérifiés par la vérification
  indépendante (step inchangé, multiset de lignes par strate
  conservé, 0 NaN, même forme) : 20/20 intègres. Les CSV GitHub
  sont régénérés sur runner sous SHA vérifiés (mêmes entrées,
  même builder déterministe) : nuls identiques octet à octet.
- Extraction : `extract_8120.py` SHA-256
  `c03aa87c1dea0f7e2eb44da98d29be9b78591023499c9b45157211a817d19688`
  (après adaptation de venue ; avant adaptation
  `2f3bffee601e5c18f4154a76f9e8c23c53db77a5756ac1f25de29a98d863fffe`).
  Vérification indépendante : `verify_8120_independent.py`
  SHA-256
  `6593679304eeabb2201f1eda1fce2b5cc5aaea84daf0510428a30fbcb413dbd9`
  (avant adaptation
  `b86b6745f0aa9ed7bcdd57a52fc162e87289ff2218b539ae6516adb952f92959`).
  Adaptation limitée aux chemins de lecture des 16 graines du
  complément (dossiers GHA) + champ `deviation_venue`/`venues`
  dans la sortie ; aucun paramètre de verdict modifié.

## Runs et venues (déviation documentée)

Distribution gelée : 10 porte locale (s12401–s12410) + 180
GitHub (s12411–s12590) + 10 ancre locale (s12591–s12600) = 200.

- **Local v62, 4/200 terminés** : s12401–s12404,
  `results_fast_v62_8120_gse205154_strat_nul_s<graine>/`
  (`master_results.json` présents ; lanceur reprenable
  `run_lot_8120.sh`, journal `lot_8120.log`, journaux par run
  `logs_8120__nul_s<graine>.log`). Lot tué 4 fois par
  redémarrages machine (19h31, 20h54, ~21h28, ~21h58 EST ;
  relances check-lot-8120b/c/d consignées au journal), arrêté
  volontairement le 14 déc. 2026 à 22h00 EST. Figures partielles
  s12405/s12406 (4 PNG, sans `master_results.json`) : ignorées,
  jamais comptées.
- **GitHub principal, 180/200** : s12411–s12590,
  `results_fast_gha_8120_gse205154_strat_nul_s<graine>/`
  (`master_results.json` + `master_results.json.gz`), workflow
  `pipeline-nulls-lot-8120-stratifie.yml` (copie locale tenue ;
  matrice 18 blocs × 10, SHA vérifiés sur le runner, versions
  épinglées numpy 1.26.4 / pandas 2.1.4 / scipy 1.11.4 /
  matplotlib 3.6.3 / seaborn 0.13.2, Python 3.12). 18 artefacts
  `nulls-8120-gse205154-strat-s<début>-s<fin>` téléchargés le
  14 déc. 2026 (~20h16–20h20 EST) dans
  `~/workspace/browser_downloads/sess-3890637166/` ; SHA-256 et
  tailles des 18 zip dans `gha_8120_zips_sha256.txt` (SHA-256 du
  fichier
  `b14344b828cf7e09747466d785f2e2cfd4b10c0c829491d369fdbc2801b9262a`).
  Identifiant du run principal : non consigné dans les fichiers
  locaux tenus (dette nommée en §8.120.7) ; les 180 dossiers
  sont présents et relus écart 0.
- **GitHub complément, 16/200 — déviation de venue** :
  s12405–s12410 + s12591–s12600 exécutés sur GitHub Actions au
  lieu de la machine locale (mêmes graines, mêmes entrées
  SHA-vérifiées, même builder gelé ; décision documentée 22h00–
  22h02 EST après les 4 kills). Run :
  https://github.com/FindPrint/tlogNext-cancer-pdac/actions/runs/49451751482
  (workflow `pipeline-nulls-lot-8120-complement` #1, commit
  `b77227d`, branche main, déclenché manuellement par FindPrint
  le 14 déc. 2026 à 22h02 EST ; Success 2/2 jobs : `nulls (0)`
  20m 27s fini 22h23 EST, `nulls (1)` 20m 19s fini 22h22 EST ;
  durée totale affichée 20m 31s ; 2 avertissements Node.js 20
  déprécié non bloquants). Vérifié en lecture seule le 14 déc.
  2026 à 22h28 EST ; le dépôt `FindPrint/tlogNext-pipeline-actions`
  est archivé depuis le 27 nov. 2026 (dernier commit `111b1e6`,
  contenu fusionné dans `FindPrint/tlogNext-cancer-pdac`) et ne
  contient pas ce run — correction de dépôt nommée, aucune
  relance ni modification. Artefacts téléchargés dans
  `~/workspace/browser_downloads/sess-1688847224/` :
  - `nulls-8120-complement-s12405-s12410.zip` : 6 684 023 octets,
    SHA-256
    `55064e1601561a56772ade3385e88b4db5bf8e3749cbbc33425bd536609bbf12`
    (= digest affiché par GitHub) ; 6 fichiers
    `results_fast_gha_8120_gse205154_strat_nul_s1240{5..10}/master_results.json.gz`.
  - `nulls-8120-complement-s12591-s12600.zip` : 11 124 284 octets,
    SHA-256
    `f2db07a6aa2acb10998e1859801b278253a16750c9d760c7aa12ce9e654fca96`
    (= digest affiché par GitHub) ; 10 fichiers
    `results_fast_gha_8120_gse205154_strat_nul_s1259{1..9}/…` et
    `s12600/…`.
  Décompression dans `~/workspace/runs/pdac-v6/` +
  `gunzip -k` (même forme que les dossiers du lot principal) ;
  16/16 `master_results.json` parsés (de s12405, maxsep 0,1801,
  à s12600, maxsep 0,2054 ; valeurs des 16 graines en §8.120.4).
- **Réel** : run §8.117 `results_fast_v62_8117_gse205154/`
  relu, non relancé (même CSV SHA `847b3e84…`, pipeline
  déterministe) : maxsep 0,21231912079864898, seuil
  14,035087719298245, MC 0,3328219927327244 — identiques aux
  valeurs gelées au protocole.

## Extraction, vérification, livrables

- Extraction exécutée le 14 déc. 2026 à 22h29 EST (exit 0) :
  `extraction_8120.json` SHA-256
  `dd36036434dacb988d84c7a2eac3622b0a027cca81de3f6ed19bddc602e9bf55`
  (mode `200nuls_stratifies` ; réel, 200 nuls détaillés, venues,
  champ `deviation_venue`, descriptif des strates, comparaison
  au pool ordinaire §8.117) ; `table_8120_200nuls_stratifies.csv`
  SHA-256
  `8f4493e7a88fb1dc44e0151fe8b0c9639c9738c868f0c3bbe05678c96bfc0f48`
  (200 lignes : graine, maxsep, MC, écart, sous plancher) ;
  journal `extraction_8120_stdout.log` SHA-256
  `53f1b0e5637c539653b9453e5f0c1308fefbda42c29d4650f5d827e317713acd`.
  Avant l'arrivée du complément, l'extracteur adapté refusait
  le lot sur exactement les 16 graines manquantes (exit 2) —
  garde-fou gelé vérifié.
- Vérification indépendante (exit 0) : **ECART 0** — 201 scores
  relus par un second chemin de code, p95/médiane/plancher/
  rang/verdict recomposés (NON-stratifié, 30/200, rang 190/201),
  comparaison champ par champ sans écart, 20/20 CSV porte+ancre
  intègres par strate ; journal `verify_8120_stdout.log`
  SHA-256
  `a3ab5002894045a73b9eac66b2207e9a8c1a660b54d1851728bb6c74fe7e65dc`.
- Section : `section_8.120_gse205154_stratifie.md` SHA-256
  `ce778ec7adbeb5bbc15574bbe8ec13942176a71ecdfa8d3a3f9cffc2804003cf`
  (table des 200 nuls générée par script depuis
  `extraction_8120.json`, concordance CSV vérifiée : 0 écart).
- Reproduction : depuis `/home/hatch/workspace/runs/pdac-v6/` —
  `python3 extract_8120.py` puis
  `python3 verify_8120_independent.py` (exit 0 et « ECART 0 »
  attendus).
- Publication : fusion FR+EN, PDF, poussée et Release par le
  parent après ce verdict (publication conjointe §8.119–§8.121).
  Aucune fusion/PDF/Release faite dans ce chantier.

## Ce qui manque / limites de provenance

- Données brutes dbGaP phs003597.v1.p1 (accès contrôlé) : non
  utilisées ; la variable de devenir publique est celle du
  supplément des auteurs, transcrite et auditée (portes §0).
- Stratification plus fine (Recurrence_Sites_4) : non lancée ;
  l'hétérogénéité interne du résidu 142/218 n'est pas préservée.
- Q1–Q6 et 29 estimateurs par nul : présents dans chaque
  `master_results.json` tenu, non consignés par l'extracteur
  (même limite qu'en §8.117) ; aucune conclusion n'en dépend.
- Identifiant du run GitHub principal (180 nuls) : non consigné
  localement ; artefacts et SHA tenus, dossiers relus écart 0.
- Environnement runner GitHub ≠ machine locale (versions
  épinglées dans le workflow) ; aucun test de venue gelé ni
  revendiqué ; cohérence des médianes par venue rapportée en
  descriptif seulement (§8.120.2).
- Dépôts `tlogNext-pdac-phase2`, `universal-log-research` et
  Kaggle jamais touchés ; budget zéro ; aucun fichier de travail
  en /tmp.
