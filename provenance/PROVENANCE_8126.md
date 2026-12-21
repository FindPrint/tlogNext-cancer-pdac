# PROVENANCE §8.126 — 21e paire : CPTAC-3 PDAC RNA-seq (préparation, 19 décembre 2026)

## 1. Source des données

- **Cohorte** : Clinical Proteomic Tumor Analysis Consortium (CPTAC),
  projet GDC **CPTAC-3**, cas pancréas. Publication : Cao L. et al.,
  « Proteogenomic characterization of pancreatic ductal
  adenocarcinoma », *Cell* 2021;184(19):5031–5052.e26, PMID 34534465,
  DOI 10.1016/j.cell.2021.08.023, PMC8654574. Cohorte publiée : 140
  tumeurs treatment-naive (135 PDAC + 5 adénosquameux), 67 tissus
  normaux adjacents, 9 canaux normaux ; tissus FF cryopulvérisés ;
  collecte prospective multi-sites CPTAC.
- **Voie d'accès réelle** : API du NCI Genomic Data Commons
  (`https://api.gdc.cancer.gov`), accès ouvert sans authentification.
  Requête de sélection (19 déc. 2026) : `files` filtrés CPTAC-3 /
  primary_site Pancreas / data_type « Gene Expression Quantification »
  / workflow « STAR - Counts » / access open / sample_type « Primary
  Tumor » → 179 fichiers, 161 cas uniques, tous diagnostic
  « infiltrating duct carcinoma, NOS » (requête `cases` croisée).
  Téléchargement par `https://api.gdc.cancer.gov/data/<file_id>`
  (POST par lots de 40 + 1 fichier unitaire).
- **Date de téléchargement** : 19 décembre 2026 (session §8.126).
- **Sélection gelée avant toute association** : 1 fichier par cas
  (plus petit sample submitter_id « Primary Tumor », puis plus petit
  file_id) ; 18 fichiers aliquotes dupliquées exclus ; 66 fichiers
  « solid tissue normal » non téléchargés. Manifeste :
  `criblage_8126/cptac_8126_manifest.json`, SHA-256
  `8423dd2619fff34ccb352d1608c1055b26a7ff8318fb09e4a9cfc94e5e968fc7`.

## 2. Fichiers téléchargés (vérifiés)

- 161 fichiers `*.rna_seq.augmented_star_gene_counts.tsv` (GENCODE
  v36) sous `criblage_8126/cptac_star/` (~647 Mo au total avant le
  dernier fichier). SHA-256 de chaque fichier : champ
  `star_files_sha256` de `build_fluxes_8126_report.json` (SHA-256 du
  rapport : `f546fe51600eff9fc6b670c1c67f1b10abbf4e98d2a460d98d97332096b273f0`).
- Requêtes et listes : `criblage_8126/gdc_cptac_pdac_files.json`,
  `gdc_cptac_pdac_cases.json`, `query_8126.py/.log`,
  `esearch_*.json`, `esummary_*.json`, `candidates_bulk40.json`.
- Candidates téléchargées pour les portes (non retenues) :
  `GSE343673_COMPaC_RNA_expression_matrix.tsv.gz` SHA-256
  `7b6da2c0d12324c4ca068e8bc03102cfc9a5b1db601e8ff34a03267e47c5fb4b` ;
  `GSE85916_series_matrix.txt.gz`
  `c07b247e475535e950aea858ba49c85f76c1ca67330ac5e37ce0ed902605098f` ;
  `GSE242915_counts.tsv.gz`
  `d635d1065dadb2bd6c5aa0f4a218ba52a290394d03ddc564990cd1cccc20dd3e`.

## 3. Nature des lignes et production des valeurs

- Chaque valeur du CSV de flux est un `tpm_unstranded` produit par le
  pipeline STAR-Counts du GDC à partir des lectures RNA-seq du tissu
  tumoral FF cryopulvérisé : mesure instrumentale d'abondance
  transcriptomique normalisée, pas un mot humain, pas une valeur
  inventée. Aucune re-transformation, aucune mise à l'échelle, aucune
  imputation de notre côté.
- Gènes : lignes GENCODE v36 par ENSG (version retirée), symbole
  vérifié ligne à ligne par le constructeur. 12/12 gènes v4 + KRAS,
  1 ligne chacun, 0 manquante, cas complets 161/161. DPCR1 : aucune
  ligne séparée en GENCODE v36 ; MUCL3 (ENSG00000168631) est le locus
  remappé (remappage HGNC vérifié §8.109).
- Ordre : cas triés par submitter_id croissant, puis tri stable par
  KRAS TPM croissant ; `step` 0..160. KRAS : 161 valeurs distinctes,
  0 égalité. KRAS est l'axe de contrôle, jamais une colonne de flux.
- Constructeur : `build_fluxes_8126_cptac.py` SHA-256
  `58579f1b773d666654b861b73cbbf9aecafe73f2bc815f6f2ef00acc009eaa60`.
  Sortie : `pdac_8126_cptac_fluxes.csv` SHA-256
  `6755ade8c72c1cb1fe7f82f549808fdc422b5be705f6d986e39d89c8b2ffef73`.
- Nul d'ancrage (construction seulement, aucun run) : graine 26001,
  builder `build_null_894.py` SHA-256
  `298a7791b3c91cd4f9f4d49a077d0ffc5ed686fa43124be3168b2195fa3ce683`,
  sortie `pdac_8126_cptac_fluxes_nul_s26001.csv` SHA-256
  `3428a31663979c02d88b034be0620e03f04bdf934e5c3d11944012a1da2eeda4`.
- Pipeline (non lancé dans ce chantier) :
  `universal_v6.2.0_cohen.py` SHA-256
  `f07567c48a5625060c6c4dd7dbed3dd2df915b5c24c91ed6e8a4b735e5ec3abf`.
- Protocole gelé : `PROTOCOL_8126_21e_paire.md` SHA-256
  `7aefe09551ccbf7e48483f0c6c8ded952816a1374bec8e9f3b741bc1b5687ec1`.
  Workflow : `pipeline-nulls-lot-8126-21e-paire.yml` SHA-256
  `5245f8388ea450b69b37f4f25117d5d518effe9875541eb7ae9d6ce12ba5d562`.
  Criblage : `criblage_8126/RAPPORT_criblage_8126.md` SHA-256
  `4a6b9688c7ca5e9db33af3f7c62fd54aa5336e4e7d9801ef097dd5687a8bb2b1`.

## 4. Ce qui manque / limites

- Non-chevauchement patient par patient avec les 20 paires tenues non
  prouvable entre systèmes d'identifiants (C3L/C3N contre TCGA/GSM/
  ICGC) ; établi au standard du projet : 0 barcode TCGA dans la
  requête, collecte prospective CPTAC distincte des banques tenues.
- État GDC (161 cas) ≠ cohorte exacte de Cao 2021 (140 tumeurs) :
  §8.126 juge l'état GDC filtré par diagnostic au 19 déc. 2026.
- Aucun filtre de cellularité néoplasique appliqué (Cao 2021 retient
  105/140 pour ses analyses) ; les 161 cas sont pris tels que déposés.
- Échelle TPM STAR/GDC, différente des échelles des autres paires du
  registre (nommé au protocole §6).
- La confirmation protéomique CPTAC de novembre 2026 (68 tumeurs
  UMich, hors registre) partage une partie des patients ; la paire
  §8.126 est transcriptomique et indépendante des 20 paires du
  registre.
- Aucun run pipeline lancé, aucune poussée GitHub dans ce chantier de
  préparation ; verdict et section §8.126 restent à produire après
  les runs, sur le mot de Zackary.

## 5. Faits de run (ajoutés après exécution, 19–20 déc. 2026)

Les parties gelées ci-dessus (§1–§4, version de préparation) ne sont pas
réécrites. Les faits ci-dessous complètent la provenance avec
l'exécution réelle.

- **Poussées de préparation** (19 déc. 2026) : CSV + protocole +
  provenance + constructeur + criblage poussés au commit
  `dcd2b0aae9157d617cb50414f84898181327c8ed` ; workflow
  `pipeline-nulls-lot-8126-21e-paire.yml` (SHA
  `5245f8388ea450b69b37f4f25117d5d518effe9875541eb7ae9d6ce12ba5d562`)
  téléversé via navigateur au commit `71ecb05`. Vérification distante
  bit-à-bit des fichiers poussés : MATCH.
- **Run GitHub 50515581690**
  (https://github.com/FindPrint/tlogNext-cancer-pdac/actions/runs/50515581690) :
  terminé succès 20/20 jobs (porte 1 + 19 blocs), durée 1 h 45 min 32 s,
  19 artefacts `nulls-8126-b0` à `b18`. Téléchargés 19/19 dans
  `~/workspace/browser_downloads/sess-2015556366/`. Inventaire
  (`inventory_8126.py`, SHA `08843691…`) : couverture graines
  26011–26200 = 190/190, 0 manquant, 0 doublon, 0 hors plage ;
  manifeste `artefacts_8126_sha.json` SHA
  `1591f7a778193931e7cfbf55410057f0f74da9b569f31d80c847c8b633ca0571`
  (SHA-256 des 19 zips, empreintes par bloc).
- **Ancre locale** : unité `pdac-8126-local`, lanceur reprenable
  `run_lot_8126.sh` SHA
  `81c5060694ac2a80e935c4e14a81625c0691f7d1bcf70d49644c17b1464452c0`
  (parallélisé xargs -P 2 le 19 déc. 14 h 16 EST ; mêmes graines, mêmes
  dossiers, mêmes règles de reprise — seul l'ordonnancement a changé ;
  cette version du lanceur n'était pas dans la poussée `dcd2b0aa`, elle
  part avec la poussée des résultats). 21 runs : réel + porte
  26001–26010 + ancres jugement 26201–26210. Journal `lot_8126.log`
  SHA `1bf217c1aee0db70dd1f5be1ae682cfa0b4865a805a5e7c8360513f1f1962419` :
  « LOT 8126 LOCAL TERMINE 2026-12-20T00:15:12Z », 21/21 OK, 0 échec.
- **Incidents nommés** (aucun checkpoint perdu, aucune correction
  silencieuse) : (1) redémarrage plateforme ~20 h 07 UTC le 19 déc. —
  unité ancre et unité de veille tuées ; lanceur reprenable relancé,
  SKIP vérifiés, veille réinstallée depuis le workspace (la copie /tmp
  avait été effacée par le redémarrage) ; (2) quota disque transitoire
  ~23 h 12 UTC le 19 déc. — écritures refusées (Errno 122), ancre tuée
  à 17/21 ; ~2,3 Go de copies de transport §8.123 déjà publiées
  (sessions navigateur du 18 déc.) supprimées, écritures restaurées,
  lanceur relancé à 17/21 ; (3) redémarrage plateforme pendant la
  première tentative de vérification indépendante (~00 h 21 UTC le
  20 déc., processus SIGTERM) — vérification relancée et terminée.
- **Extraction** : `extract_8126.py` SHA
  `1362d90983d675cff5fe3a97b771582a984b16a642f2935edb63e13e186eaffe`,
  en flux par bloc avec checkpoints incrémentaux (aucune décompression
  globale en mémoire ; aucune copie datée nécessaire, le quota n'a pas
  bloqué l'extraction). `extraction_8126_github.json` SHA
  `0d36d8ac7fdee57cd67c558b5aff76c5c1db3fb1bd36af32f2720d2f75427f91`
  (190/190) ; `extraction_8126.json` SHA
  `d9d3f3df50406b689d0553dd925247ddc75bf8d91b7d65dd15912ae4a73a214d`
  (201 scores de jugement + 11 de porte, batterie complète du réel).
- **Vérification indépendante** : `verify_8126_independent.py` SHA
  `283606acd05a9c84a5b2dd1ecb18df4f238062f2ea134a251b79b54f4d7a529e`
  (chemin séparé, percentile linéaire manuel, règle réimplémentée
  depuis le protocole) → **écart 0**, `verification_8126.json` SHA
  `dd64807988bd3ee1fc51ccccb8b5c41389e5bdb97b8cb9c27e0314d62c8b5ea5`.
- **Verdicts** : porte NON (réel 0,1832, médiane 0,1789, p95 0,2237,
  0/10 sous plancher, rang 6/11) ; jugement NON (réel 0,1832, médiane
  0,1769, p95 0,2211, 0/200 sous plancher, rang 117/201, MC ≥ réel
  87/200) ; registre 8/21. Section : `section_8.126_21e_paire.md`.
  Tables : `table_8126_porte.csv` SHA `a3f2a418…`,
  `table_8126_jugement.csv` SHA `b433e844…`.
- **Ce qui reste à faire** : publication (traduction, fusions, PDF,
  poussées, Release) sur le mot de Zackary uniquement ; rien n'a été
  poussé par le chantier d'extraction.
