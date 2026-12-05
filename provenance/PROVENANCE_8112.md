# PROVENANCE_8112 — Validation thérapeutique mesurée §8.112

Provenance toujours nommée : source, auteur, date, dépôt, URL
exacte, nature des lignes, production de chaque valeur, SHA-256,
ce qui manque. Contrôles et téléchargements : 5 décembre 2026.
Go de Zackary : 5 décembre 2026. Protocole gelé avant tout accès
aux valeurs de réponse :
`PROTOCOL_8112_validation_therapeutique.md`, 5 déc. 2026 11 h 32
EST (16 h 32 UTC), SHA-256
`34559a493cb9c8c1d6824aaaa162b4cb50f30f08186f7823e46efa3d2176dbbc`.
Pipeline v6.2
`~/workspace/runs/biophysique-hp35/universal_v6.2.0_cohen.py`,
SHA-256 `f07567c48a5625060c6c4dd7dbed3dd2df915b5c24c91ed6e8a4b735e5ec3abf`,
jamais modifié. Avant le gel : métadonnées seulement (noms de
champs, comptages, en-têtes, dimensions, identifiants Entrez).
Aucune valeur de réponse inspectée avant le gel, pour aucun
candidat.

## 1. Jeu retenu : PRINCE via cBioPortal iAtlas

- Publication : Padrón, Maurer, O'Hara et al., « Sotigalimab
  and/or nivolumab with chemotherapy in first-line metastatic
  pancreatic cancer: clinical and immunologic analyses from the
  randomized phase 2 PRINCE trial », *Nature Medicine* 28,
  1167–1177, juin 2022, DOI 10.1038/s41591-022-01829-9,
  PMID 35662283, essai NCT03214250. Régime : gemcitabine +
  nab-paclitaxel pour tous, plus nivolumab et/ou sotigalimab
  selon le bras ; réponse objective RECIST v1.1 (CR+PR),
  définitions ClinicalTrials.gov NCT03214250.
- Dépôt : CRI iAtlas harmonisé dans cBioPortal, étude
  `paad_iatlas_prince_2022`, publique, sans compte. Import
  cBioPortal daté 2026-02-16 dans les métadonnées de l'étude.
- URLs exactes utilisées :
  - `https://www.cbioportal.org/api/studies/paad_iatlas_prince_2022`
  - `https://www.cbioportal.org/api/studies/paad_iatlas_prince_2022/molecular-profiles`
  - `https://www.cbioportal.org/api/studies/paad_iatlas_prince_2022/clinical-attributes`
  - `https://www.cbioportal.org/api/studies/paad_iatlas_prince_2022/patients?projection=SUMMARY`
  - `https://www.cbioportal.org/api/studies/paad_iatlas_prince_2022/samples?projection=SUMMARY`
  - POST `https://www.cbioportal.org/api/molecular-profiles/paad_iatlas_prince_2022_rna_seq_mrna/molecular-data/fetch?projection=SUMMARY`
    corps `{"entrezGeneIds":[5225,83998,51208,140453,135656,1380,54474,4583,2944,1048,1179,94025,3845],"sampleIds":[...93 identifiants...]}`
  - `https://www.cbioportal.org/api/studies/paad_iatlas_prince_2022/clinical-data?clinicalDataType=PATIENT&projection=SUMMARY`
  - `https://www.cbioportal.org/api/studies/paad_iatlas_prince_2022/clinical-data?clinicalDataType=SAMPLE&projection=SUMMARY`
  - Gènes : `https://www.cbioportal.org/api/genes/<SYMBOLE>` pour
    les 12 marqueurs, MUCL3, DPCR1 (absent de l'index), KRAS.
  - Tarball datahub essayé et refusé (403) :
    `https://cbioportal-datahub.s3.amazonaws.com/paad_iatlas_prince_2022.tar.gz` ;
    l'API a donc servi de source, réponses JSON archivées telles
    quelles sous `data_8112/`.
- Nature des lignes : un patient métastatique PDAC de première
  ligne par ligne d'analyse (74 patients, 93 échantillons au
  dépôt ; un échantillon retenu par patient, premier `sampleId`
  lexicographique, règle gelée). Expression : biopsie tumorale
  pré-traitement bulk, log2 de comptes normalisés upper-quartile
  tels que déposés par iAtlas, aucune re-normalisation. Réponse :
  mot clinique humain codé par l'essai (`RESPONDER`, `RESPONSE`),
  pas une mesure instrumentale ; PFS en mois tel que déposé,
  censure ignorée dans le secondaire descriptif, nommée.
- Fichiers bruts archivés :
  - `data_8112/prince_samples.json`, SHA-256
    `77db8233713de9567b0fa5450988189f49c9fdf53ba55962a59719505e83423f`
    (un premier téléchargement avait donné un SHA différent,
    ordre de réponse API non stable ; le fichier archivé fait foi).
  - `data_8112/prince_expression_13genes.json`, 1 209
    enregistrements = 93 × 13, SHA-256
    `4b1ef1baea85192db7f24563e1f2896a2f9e8398954632ca08b8de1dd8ebd5dd`.
  - `data_8112/prince_clinical_patient.json`, SHA-256 0e3a185513e63784c9cba9c9fcd661a172f9e31f4edd74f124b3f543101cb02e.
  - `data_8112/prince_clinical_sample.json`, SHA-256 5d52d67ac9be6f7b2f434ab31d7e642bb52447a2a6f53e3a0ab0037aeffd660f.
- Construction aveugle : `build_fluxes_8112_prince.py`, SHA-256
  `eb42b622d4c49676725f7ded1f0af98e9e11c4518a5b6a790a10fe71a2ca7088`
  (curl en sous-processus : urllib tronquait la réponse POST,
  IncompleteRead constaté le 5 déc. 2026, échecs nommés dans le
  journal de travail). Sorties :
  `pdac_8112_prince_fluxes.csv` SHA-256
  `e2c68557a3b9c20bda2da12697598b31fe6719a27bd2ab497a81481f68aad39e`,
  `pdac_8112_prince_jointure.csv` SHA-256
  `86842ffc1c8e28b4e7673040a1fad4a14e0730974b30c2875c9a7991fd298a34`.
  74 patients, 12/12 flux retenus, KRAS 10,7593–13,8351 (log2 UQ).
- Nuls de lignes : `build_nulls_8112.py`, SHA-256
  `0b651c8efda99a0fadf9487077dba2646a23e80c098478fc54c398def3158094`,
  graines 9811–9820 et 42, SHA des 11 CSV dans le journal du lot
  et recalculables par le script.
- Runs : réel mesuré 2 min 33 s, exit 0, journal
  `logs_8112_reel.txt` ; 11 nuls par `run_lot_8112.sh`, SHA-256
  `06f5c59701016aef70108f1b592abaf1624da40e5d35ce539f91908b0a44f398`,
  unité systemd `v62-8112-prince`, journaux `logs_8112_lot.txt`
  et `logs_8112_nul_s*.txt`. Commande identique aux lots
  précédents, mode fast, aucun paramètre ajouté.
- Extraction/jugement : `extract_8112.py`, SHA-256
  `d464b81383ffee81715d46f296af0f046072ec68328b6296546359e918f13aa1`,
  sortie `extraction_8112.json` SHA-256 2ab83d9b2735de5f012eb0f1cafae7c93836826e0b32b94af92efa43821aedd3.
  Vérification indépendante : `verify_8112.py`, SHA-256
  `7578c79444218212294215c90000fa54aebdc7a58b61773215c80327571d2fd2`,
  écart 0 exigé et constaté le 5 déc. 2026 (flux cellule par cellule, maxsep/MC/seuil 12 runs, Δp et p_perm recalculés depuis les JSON bruts).
- Production de chaque valeur : maxsep/seuil/MC lus dans
  `master_results.json` de chaque run (chemins gelés au protocole
  §4) ; Δp et p_perm calculés par permutation des étiquettes
  `RESPONDER` (10 000, graine 8112) ; secondaires graines
  8113–8115 ; Spearman scipy 1.11.4, numpy 1.26.4, pandas 2.1.4.

## 2. Candidats écartés : sources et fichiers inspectés

- Li et al. 2025, *Cell Stem Cell* 32, 1369–1389.e14,
  DOI 10.1016/j.stem.2025.07.008, PMID 40812300. Texte :
  `https://www.cell.com/cell-stem-cell/fulltext/S1934-5909(25)00265-6`
  (curl direct : challenge Cloudflare 403, pages temporaires
  supprimées). Suppléments CDN Elsevier, motif
  `https://ars.els-cdn.com/content/image/1-s2.0-S1934590925002656-mmc{N}.xlsx` :
  mmc2 SHA `3cdc16142d9a622a051962be91255c361fa1db6795b1c29f839de57e4361e76c`,
  mmc3 `120b0e73bc618a71eeebc7a107e041a658c91841682053e9a92cb0811c7956da`,
  mmc4 `cbb896a0086b09516598404b986133405cabf6f1ed0bb44360774870f5c42887`,
  mmc5 `973f9bce6e7a72abc97fbce81ac00c3bec429c8e7f966293987e8a74b1f2faaa`
  (AUC 183 échantillons, en-têtes seulement),
  mmc6 `bbb15a4df082c1fde0b52506517a5cfea9eb44164dc5dc3f4666c993af6fea3d`,
  mmc7 `0919deaa3bc8fbd4d7cbe2c1cc4502ae2445f18a379bcef100e72acede17c938`,
  mmc8 `61c811bffb8e20dc586dcb7bc6a1a8ff0c782fbd80ca12f703fc11083548ebc3`.
  Dépôts : GSA-Human HRA007290, NODE OEP004966, OMIX009187
  (page `https://ngdc.cncb.ac.cn/omix/release/OMIX009187`
  archivée `data_8112/omix009187.html`, SHA
  `d70a98be891153003b2f024c3aa3a7c28e61dcd2cc4d9c768ec665f168650acb`,
  « Controlled-access »), OMIX006355, OMIX009209, OMIX009185.
  Type d'accès exact HRA007290/OEP004966 : non tranché par une
  page directe, nommé comme manque ; aucune matrice d'expression
  traitée dans les suppléments, fait vérifié feuille par feuille.
- Shi et al. 2022, *Nat. Commun.* 13, 2169,
  DOI 10.1038/s41467-022-29857-6. Matrice GEO déjà détenue :
  `https://ftp.ncbi.nlm.nih.gov/geo/series/GSE194nnn/GSE194249/suppl/GSE194249_PDPCOs_FPKM.txt.gz`,
  SHA `479517fbed1d8f5bb9d141b6b932b6ab56ba2ba72d4394d13aea2a3da0a50f27`
  (§8.86). Suppléments Springer, motif
  `https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-022-29857-6/MediaObjects/41467_2022_29857_MOESM{N}_ESM.xlsx`,
  en-têtes/dimensions seulement : MOESM4
  `a89e694d1271454272d237e60d087cd3954a6e03cc27f188a8ad8920bb97f621`,
  MOESM6 `7bc8eaff5e422753c03221eca8622e674d475163bc4e648e0e8fcdcd32428b25`,
  MOESM7 `fbb86501353a243e5185dbf9023116e84d7fc793cc9606d064874ec27f6c2944`,
  MOESM8 `46697821e586aaf00f98e318eb80ee85c5b589ebe2d9884ccbe145bd1d6e2e0d`,
  MOESM10 `8741a4c5be80e6229f58c6c4450fd3ccb3464cfa9d7273615b424d48156c50b8`,
  MOESM11 `68843d04c8871619ab3c1666dea5d8e5d90bdffc64b0ab41e1f27d21ff0e3503`
  (AUC normalisée, 66 × 40, 39 PDO, valeurs non inspectées),
  MOESM12 `728fd48f7975c61c4cf074c3d84b9a5a494b2202ff7cc25743a4fc3254dbf59f`.
  MOESM5 (73 Mo) et MOESM9 (24 Mo) non téléchargés, tailles par
  en-têtes HTTP seulement.
- Tiriac et al. 2018, *Cancer Discov.* 8, 1112–1129,
  DOI 10.1158/2159-8290.CD-18-0349, PMC6125219, dbGaP
  phs001611.v1.p1. Europe PMC
  `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6125219/supplementaryFiles`
  a renvoyé « Article with id PMC6125219 is not open access one »,
  archivé `data_8112/tiriac2018_supp.zip` (XML, pas un zip), SHA
  `9e60c6796e1dc61555d777226844d4faeba69a3cc19d871270cd5baf90267113`.
  Déjà couru dans le projet (§8.78), bundle dans le dépôt interdit
  non touché.
- Driehuis et al. 2019, *PNAS* 116, 26580–26590,
  DOI 10.1073/pnas.1911273116, PMC6936689, EGA EGAS00001003369
  (le texte cite aussi EGAS00001000369, coquille probable, les
  deux formes nommées). Suppléments PNAS non inspectés en détail,
  n = 30 suffit à écarter.
- Seino et al. 2018, *Cell Stem Cell* 22, 454–467,
  DOI 10.1016/j.stem.2017.12.009, GEO GSE107610 (39 PDAC,
  microarray PrimeView), dépendance Wnt, pas de panneau
  gemcitabine par PDO établi.
- Grossman et al. 2022, *Clin. Cancer Res.* 28, 708–718,
  DOI 10.1158/1078-0432.CCR-20-4116, PMC8866201 : IC50
  Supplementary Table S4, disponibilité « will be deposited » /
  « on request » vérifiée dans le texte.
- Le Blanc et al. 2021, bioRxiv DOI 10.1101/2021.08.26.457743,
  Europe PMC PPR388153, non open access, aucune publication
  journal ni matrice libre trouvée au 5 déc. 2026.
- Fraunhoffer et al. 2022, *Cancer Commun.* 42, 1028–1031,
  DOI 10.1002/cac2.12335, PMC9558692 ; XML Europe PMC archivé
  `data_8112/fraunhoffer2022.xml`, SHA
  `8a687f23be586e0296e6c680101c8ed62a98ea42dee659fed2684c28736d15fa` ;
  disponibilité : ICGC PACA-AU, TCGA-PAAD, PDX E-MTAB-5039.
- Boilève et al. 2024, *Gastroenterology* 167, 961–976.e13,
  DOI 10.1053/j.gastro.2024.05.032 : 54 PDO, 25 thérapies,
  expression par PDO non établie, suppléments non inspectés
  fichier par fichier, nommé.
- Hirt et al. 2022, *Cell Genomics* 2, 100095,
  DOI 10.1016/j.xgen.2022.100095 : 31 lignées, n < 40.
- Nicholson et al. 2024 et Feizi et al. AACR 2025 : repris de
  `section_8.78_inventaire_depots.md` du projet, suppléments déjà
  inspectés alors, non ré-inspectés ici, nommé.
- COMPASS/PanCuRx : EGA `https://ega-archive.org/studies/EGAS00001002543`
  page lue le 5 déc. 2026 (18 jeux ; EGAD00001006081 : 195
  RNA-seq, RECIST 157 ; EGAD00001009409 hENT1). Accès restreint.
- Puleo et al. 2018, DOI 10.1053/j.gastro.2018.08.033,
  E-MTAB-6134 : BioStudies
  `https://www.ebi.ac.uk/biostudies/api/v1/studies/E-MTAB-6134`
  et `/files` lus ; CEL bruts Affymetrix U219, aucune réponse
  drogue mesurée jointe établie.
- Lignées : GDSC2/PRISM/DepMap déjà utilisés, provenances du
  projet (`PROVENANCE_gdsc.md`, `PROVENANCE_prism_secondary.md`) ;
  CTRP v2 gemcitabine 30 lignées pancréas (Chen et al. 2023,
  *Front. Oncol.* 13, 1132424, DOI 10.3389/fonc.2023.1132424).
- NCI PDMR : `https://www.cbioportal.org/api/studies/pancan_pdmr_2025`
  et `/clinical-attributes` lus ; 0 mRNA, aucun attribut réponse.
- Petits jeux : Farshadi et al. 2021, GEO GSE169321, 10 PDO ;
  Schuth et al. 2022, DOI 10.1186/s13046-022-02519-7,
  PMC9588250, EGA EGAS00001006661 ; EUS-FNA *Sci. Rep.* 2025,
  DOI 10.1038/s41598-025-09395-z, 15 PDO.
- Chen 2025 : déjà exploré §8.84–§8.89, piste fermée, non refait.

## 3. Ce qui manque, nommé

- Aucune AUC/IC50 ex vivo dans le jeu retenu : la réponse est
  clinique, au régime combiné avec immunothérapie, sans bras
  chimiothérapie seule ; l'effet propre de la gemcitabine n'est
  pas identifiable dans PRINCE.
- Définition exacte du champ `RESPONDER` iAtlas non documentée
  dans les métadonnées lues ; codage gelé appliqué tel quel,
  valeurs brutes distinctes rapportées dans la section.
- Biopsies bulk métastatiques : stroma/immunité mélangés au
  signal tumoral ; site de biopsie non utilisé (aucun sous-groupe
  ajouté après le gel).
- Type d'accès exact HRA007290/OEP004966 (Li 2025) non tranché
  par page directe ; suppléments Boilève/Driehuis non inspectés
  fichier par fichier ; recouvrement de patients Li/Shi/Chen non
  prouvé ni réfuté.
- Aucune fusion, aucun PDF, aucune poussée, aucune Release :
  parent.
