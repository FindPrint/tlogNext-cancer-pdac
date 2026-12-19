# PROTOCOLE GELÉ §8.126 — Vingt-et-unième paire : CPTAC-3 PDAC RNA-seq (GDC)

Date de gel : 19 décembre 2026, avant tout run pipeline §8.126.
Préparation seulement dans ce chantier : aucun run lancé, aucune poussée
GitHub. Le livre blanc N'EST PAS édité ici ; section autonome
`section_8.126_cptac.md` + `PROVENANCE_8126.md` à produire après les
runs ; fusion/PDF/poussées/Release par le parent, sur le mot de Zackary.
Pipeline : `~/workspace/runs/biophysique-hp35/universal_v6.2.0_cohen.py`,
SHA-256 `f07567c48a5625060c6c4dd7dbed3dd2df915b5c24c91ed6e8a4b735e5ec3abf`
(vérifié 19 déc. 2026 ; jamais modifié ; re-vérifié avant/après le lot).
Builder de nuls gelé : `build_null_894.py`,
SHA-256 `298a7791b3c91cd4f9f4d49a077d0ffc5ed686fa43124be3168b2195fa3ce683`
(`--control` obligatoire, permutation de lignes entières, assertions
internes : contrôle inchangé, multiset des flux identique, 0 NaN).
`tlogNext-pdac-phase2`, Kaggle : jamais touchés.

## 0. Question

Le registre compte 20 paires jugées à 200 nuls (8 SOLIDES / 6 FRAGILES /
6 NON). §8.126 ajoute une 21e cohorte PDAC indépendante à données libres
et demande : la structure en deux temps le long de l'ordre KRAS survit-elle
sur une cohorte whole-transcriptome bulk FF treatment-naive de 161
tumeurs primaires, jamais touchée par le projet ? Lecture gelée du
registre : SOLIDE → 9/21 ; FRAGILE ou NON → 8/21 (HP35 compté dans le
dénominateur, comme au registre actuel). Analyse uniquement (« les
données montrent »), jamais prédiction, aucune affirmation clinique ; le
seuil ne prédit pas la réponse thérapeutique (§8.112, non retesté).

## 1. Criblage et choix (aucune association lue avant ce gel)

Aucune corrélation, aucun ρ, aucun maxsep lu pour aucune candidate avant
ce gel. Seuls lus : titres, résumés, effectifs, plateformes,
caractéristiques, listes de fichiers, présence/absence des gènes,
comptages de manquantes, nature des valeurs. Rapport complet :
`criblage_8126/RAPPORT_criblage_8126.md`.

Portes gelées (§8.109 §0.1) : (a) n ≥ 40 tumeurs PDAC primaires bulk ;
(b) 12/12 gènes v4 (PGC, REG4, CLDN18, MUC17, MUCL3 ex-DPCR1, CR2,
KRT20, MUC2, GSTM1, CEACAM5, CLCA1, MUC16), cas complets ≥ 40, aucune
imputation ; (c) KRAS présent ; (d) aucun chevauchement patients avec
les 20 paires tenues (HP35, TCGA_v4, GSE71729, GSE62452, ICGC PACA-AU,
IMMUNE_TCGA, PARP_TCGA, DEPMAP, GSE21501, GSE79668, GSE60979,
GSE131050, GSE57495, GDC_ORGANOID, GSE194249, GSE184585, GSE313117,
GSE310252, GSE181273, GSE205154) ; (e) matrice traitée libre
téléchargeable. Hiérarchie : whole-transcriptome d'abord, puis effectif.

Résultats (19 déc. 2026) :
- GEO nouveau depuis le 5 déc. : GSE343673 passe (a)–(e) ; 4 autres
  séries écartées (a).
- Quatre candidates passent (a)–(e) par fichiers réels : CPTAC-3 PDAC
  RNA-seq (161 cas, bulk FF, STAR TPM) ; GSE343673 (132, micro-disséquée,
  Salmon TPM) ; GSE85916 (80, array HG-U219 FFPE) ; GSE293744 (40,
  capture, repli §8.115).
- Écartées nommément : GSE242915 (chimio-naïves 21 < 40, comptes bruts
  seuls), GSE124230/124231 (EpCAM triées), GSE197613 (fractions triées),
  GSE248014 (avancé longitudinal), GSE278757 (PDX), GSE209952 (régions
  intratumorales), GSE93326/143584 (LCM), GSE196524 (panel NanoString),
  GSE60980/GSE131049 (super-séries de cohortes tenues), COMPASS (avancé
  mixte), E-MTAB-13007 (QuantSeq 3'). Rejets §8.115 maintenus :
  GSE224564, GSE310957, GSE36924, GSE102238.
- **Choix selon la hiérarchie gelée : CPTAC-3 PDAC RNA-seq**, plus
  grand effectif au niveau whole-transcriptome (161 > 132 > 80 > 40),
  bulk FF treatment-naive. GSE343673 première réserve, GSE85916
  deuxième, GSE293744 dernier repli — aucune n'est testée dans ce lot.

### 1.1 Cohorte retenue : CPTAC-3 PDAC — portes

- Source : NCI Genomic Data Commons, projet CPTAC-3. Publication :
  Cao L. et al., « Proteogenomic characterization of pancreatic ductal
  adenocarcinoma », *Cell* 2021, PMID 34534465, DOI
  10.1016/j.cell.2021.08.023, PMC8654574. Cohorte publiée : 140 tumeurs
  treatment-naive (135 PDAC + 5 adénosquameux), 67 NAT, 9 canaux
  normaux, tissus FF cryopulvérisés, collecte prospective CPTAC
  multi-sites. État GDC au 19 déc. 2026 : 170 cas pancréas (163
  « infiltrating duct carcinoma, NOS », 7 non rapportés) ; 161 cas avec
  RNA-seq tumeur primaire ouvert, tous « infiltrating duct carcinoma,
  NOS ».
- (a) 179 fichiers STAR « Primary Tumor » / 161 cas uniques ; 66
  fichiers « solid tissue normal » exclus ; 18 fichiers aliquotes
  dupliquées exclus par règle gelée (1 fichier par cas : plus petit
  sample submitter_id, puis plus petit file_id ; manifeste
  `criblage_8126/cptac_8126_manifest.json` SHA-256
  `8423dd2619fff34ccb352d1608c1055b26a7ff8318fb09e4a9cfc94e5e968fc7`).
  161 ≥ 40. PASSE.
- (b) Fichiers `*.rna_seq.augmented_star_gene_counts.tsv` (GENCODE
  v36, GDC STAR-Counts) : 12/12 ENSG v4, 1 ligne chacun, 0 manquante,
  cas complets 161/161. DPCR1 absent comme ligne séparée en GENCODE
  v36 ; MUCL3 (ENSG00000168631) = locus remappé (HGNC §8.109). PASSE.
- (c) KRAS (ENSG00000133703) présent, 161 valeurs TPM distinctes,
  0 égalité. PASSE.
- (d) Barcodes C3L/C3N, 0 cas TCGA dans la requête ; collecte CPTAC
  prospective distincte des banques tenues. Non-chevauchement patient
  par patient non prouvable entre systèmes d'ID — même standard que
  §8.115 (d), limite nommée. PASSE au standard du projet.
- (e) Fichiers traités ouverts : `https://api.gdc.cancer.gov/data/<file_id>`
  (161 téléchargés le 19 déc. 2026). PASSE.
- Nature des valeurs : `tpm_unstranded` tels que déposés, sans
  re-transformation, sans mise à l'échelle, sans imputation.

## 2. Construction du CSV (faite à la préparation, gelée ici)

- Colonnes : `step` + PGC, REG4, CLDN18, MUC17, MUCL3, CR2, KRT20,
  MUC2, GSTM1, CEACAM5, CLCA1, MUC16 (ordre v4). `step` = rang de KRAS
  (expression TPM) croissant, contrôle jamais flux analysé.
- Lignes : 161 cas ordonnés par KRAS croissant ; ordre pré-tri =
  submitter_id croissant, tri stable (0 égalité KRAS mesurée).
- Mapping ENSG : PGC ENSG00000096088 ; REG4 ENSG00000134193 ;
  CLDN18 ENSG00000066405 ; MUC17 ENSG00000169876 ;
  MUCL3 ENSG00000168631 ; CR2 ENSG00000117322 ; KRT20 ENSG00000171431 ;
  MUC2 ENSG00000198788 ; GSTM1 ENSG00000134184 ;
  CEACAM5 ENSG00000105388 ; CLCA1 ENSG00000016490 ;
  MUC16 ENSG00000181143 ; KRAS ENSG00000133703.
- Constructeur : `build_fluxes_8126_cptac.py` SHA-256
  `58579f1b773d666654b861b73cbbf9aecafe73f2bc815f6f2ef00acc009eaa60`
  (vérifie unicité ENSG, symboles, portes, cas complets).
- Sortie : `pdac_8126_cptac_fluxes.csv` SHA-256
  `6755ade8c72c1cb1fe7f82f549808fdc422b5be705f6d986e39d89c8b2ffef73`
  (162 lignes avec en-tête). Rapport : `build_fluxes_8126_report.json`
  (SHA des 161 fichiers STAR inclus).
- Nul d'ancrage construit à la préparation : graine 26001,
  `pdac_8126_cptac_fluxes_nul_s26001.csv` SHA-256
  `3428a31663979c02d88b034be0620e03f04bdf934e5c3d11944012a1da2eeda4`
  (assertions du builder passées ; aucun run pipeline lancé dessus).

## 3. Runs — porte 10 nuls, puis jugement 200 (inconditionnel)

Justification gelée (§8.115) : le verdict à 10 nuls est instable dans
les deux sens (§8.101, §8.105) ; le registre juge à 200 nuls. Le
jugement est donc lancé quel que soit le verdict de porte.

- **Porte locale** : 1 réel + 10 nuls graines **26001–26010**.
  Verdict de porte rapporté tel quel (rang /11), ne décide pas du
  registre.
- **Jugement** : 200 nuls graines **26011–26210** = GitHub Actions
  26011–26200 (190) + ancre locale 26201–26210 (10). Distribution de
  jugement = les 200 graines 26011–26210 (rang /201). Graines fraîches,
  sans recouvrement avec les lots antérieurs (dernier bloc connu
  18001–20400 §8.123).
- Workflow : `pipeline-nulls-lot-8126-21e-paire.yml` SHA-256
  `5245f8388ea450b69b37f4f25117d5d518effe9875541eb7ae9d6ce12ba5d562`,
  déclenchement manuel uniquement, job `porte` puis matrice `nulls`
  (19 blocs de 10 graines, sous la limite GitHub de 256), artefacts
  `nulls-8126-b{bloc}`, rétention 7 jours. Prérequis : CSV poussé dans
  `data_flux/` du dépôt, SHA vérifié sur le runner. YAML téléversé et
  déclenché par le parent, sur le mot de Zackary.
- **Porte d'équivalence (avant le lot)** : le job `porte` vérifie les
  SHA-256 du pipeline, du builder et du CSV, construit le nul graine
  26001 sur le runner et compare son SHA-256 au SHA local gelé
  (`3428a316…a4`). Écart ≠ 0 → la porte échoue, la matrice ne démarre
  pas (`needs`) ; STOP et rapport.
- **Ancre locale** : réel + porte 26001–26010 + ancres jugement
  26201–26210 en local (21 runs locaux), lanceur reprenable (saute un
  run dont `master_results.json` existe), systemd-run chemins absolus,
  dossiers jamais écrasés. Exit 0 exigé ; échec rapporté tel quel.
- Commande : `python3 universal_v6.2.0_cohen.py --input <csv> --mode fast --output <dossier>`.
  Nuls : `build_null_894.py --real <csv> --seed <graine> --control step --out <csv nul>`.
- Intégrité des nuls : assertions du builder (contrôle inchangé,
  multiset des flux identique, 0 NaN) + vérification indépendante à
  l'extraction.

## 4. Extraction et règle de verdict gelée (§8.93 §4)

- maxsep = `run_pipeline.threshold_metadata.threshold_optimization.best_config.metrics.max_separation`.
  MC secondaire = 0,3·s_norm + 0,3·stability + 0,2·robustness +
  0,2·sharpness. MC jamais seul ; batterie complète rapportée (seuils
  sur tous les flux, F1/F2 avant/après seuil, stabilité, Delta, L7a,
  L7b, falsification, Q1–Q6, 29 estimateurs, 4 tests de bruit — extraits
  quand le JSON les porte, sinon nommés non extractibles).
- Plancher 0,07. **SOLIDE** si réel > p95 des nuls ET ≥ 95 % des nuls
  sous le plancher ; **FRAGILE** si réel > médiane mais ≤ p95, ou
  50–95 % sous le plancher ; **NON** si réel ≤ médiane ou < 50 %.
  Percentile linéaire numpy. Appliquée à la porte (10 nuls, rang /11)
  puis au jugement (200 nuls, rang /201) ; seul le jugement décide du
  registre.
- Tests directs compagnons (ne décident pas) : Spearman flux vs KRAS,
  Δρ médian, flux positifs.
- Extraction indépendante vérifiée, écart 0 exigé avant verdict.
- Pipeline aveugle à T/Tc ; contrôle jamais flux analysé ; aucun retour
  d'un résultat dans un paramètre.

## 5. Lecture gelée du registre

- SOLIDE → registre **9/21** ; FRAGILE ou NON → **8/21** (HP35 dans le
  dénominateur). La paire est jugée sur sa propre preuve à 200 nuls ;
  aucun consensus avec les autres paires n'est exigé (règle du 10 nov. :
  plusieurs seuils critiques peuvent se succéder en chaîne causale ;
  lecture paire par paire des seuils, F1/F2 et Δρ).
- Comparaisons multiples descriptives : une seule paire nouvelle, aucun
  claim FWER sur l'ensemble du registre.

## 6. Limites nommées

- Non-chevauchement patient par patient avec les cohortes tenues non
  prouvable entre systèmes d'ID (barcodes CPTAC C3L/C3N contre GSM/TCGA/
  ICGC) ; établi au standard du projet (collecte prospective distincte,
  0 barcode TCGA, institutions du consortium ≠ banques tenues nommées).
- Le GDC porte 161 cas contre 140 tumeurs dans Cao 2021 : la cohorte
  §8.126 est l'état GDC du 19 déc. 2026 filtré par diagnostic
  (« infiltrating duct carcinoma, NOS » 161/161), pas la cohorte
  exacte de l'article ; les 5 adénosquameux de l'article ne sont pas
  dans le filtre diagnostic retenu.
- Cellularity néoplasique : Cao 2021 retient 105/140 tumeurs à
  cellularité suffisante pour ses analyses ; §8.126 prend les 161 cas
  tels que déposés, sans filtre de pureté (aucun paramètre ne change
  après les résultats ; la pureté reste une lecture compagnon nommée,
  pas un filtre).
- TPM STAR/GDC : échelle différente des TPM Salmon (GSE343673) et des
  log2(RSEM+1) TCGA ; le contrôle est un axe d'ordre, le mélange
  d'échelles entre paires est celui du design du registre et il est
  nommé.
- CPTAC protéomique (68 tumeurs UMich) a servi de confirmation en
  novembre 2026 hors registre ; la paire §8.126 est transcriptomique
  (RNA-seq), patients partiellement communs avec cette confirmation
  protéomique, indépendante des 20 paires du registre.

## 7. Livrables (après runs, hors ce chantier de préparation)

- `section_8.126_cptac.md` (langage simple d'abord, guide de lecture +
  glossaire, chaque nombre avec question/faire/exemple/sens/non-sens,
  seuils sur tous les flux, tables de nuls complètes 10 puis 200).
- `PROVENANCE_8126.md` : source/URL, nature des lignes, production des
  valeurs, SHA recalculés, ce qui manque.
- `extraction_8126.json`, table des 200 nuls, vérification indépendante.
- Aucune fusion/PDF/Release dans ce chantier (parent, sur le mot de
  Zackary).

## 8. Arrêt

Porte d'équivalence échouée, SHA ≠ gel, exit ≠ 0 non résolu, écart de
vérification ≠ 0, chevauchement patients déclaré découvert : arrêt,
rapport honnête, aucun verdict inventé.
