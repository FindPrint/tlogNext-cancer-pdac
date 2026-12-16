# PROVENANCE §8.119 — GSE310252 au nul stratifié : inutilisable, nommé

Date : 14 décembre 2026 (~18h53–19h00 EST / 23h53–00h00 UTC).
Go de Zackary : 14 déc. 2026 18h51 (« Fait tout cela », piste 1
du lot §8.119–§8.121). Verdict : INUTILISABLE au nul stratifié en
l'état tenu — aucune étiquette par échantillon dans les données
tenues ni dans le dépôt GEO ; 0 nul construit, 0 run, graines
12201–12400 intactes. Formulation en analyse uniquement, jamais
en prédiction.

## Sources (complètes, avec URL)

- Série GEO GSE310252 : https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE310252
  (« Transcriptome-based classification of resected pancreatic
  ductal adenocarcinoma enhances prognostic modelling accuracy of
  overall survival following adjuvant treatment », publique
  14 avr. 2026, plateforme GPL24676).
- Matrice d'expression déposée (seul supplément de la série) :
  https://ftp.ncbi.nlm.nih.gov/geo/series/GSE310nnn/GSE310252/suppl/GSE310252_matrix2log_20251117.txt.gz
  — fichier tenu `GSE310252_matrix2log_20251117.txt.gz`,
  SHA-256 `d902a680aa7b6e2e26d0f477e6c457263e11797421cc5ac6c700afb75f80159c`.
  Nature des valeurs : log2, TPM isofox corrigés RIN, Ensembl
  GRCh37 v75, lignes = ENSG, colonnes = 118 tumeurs réséquées
  Dutch Pancreas Parel (mesures instrumentales déposées, valeurs
  telles que déposées, aucune transformation par nous).
- Series matrix tenue : `criblage_8109/GSE310252_series_matrix.txt.gz`,
  SHA-256 `aef313ecfa3b823ab2efa94f33e079e6637f4682dd7702eabc4e081f004cac25`
  (récupérée au §8.109 ; audit §8.119 relit les lignes
  `!Sample_*` : `!Sample_characteristics_ch1` = 1 valeur distincte
  sur 118, `tissue: Pancreatic ductal adenocarcinoma`).
- Article source : Lansbergen, M. F. et al., « Transcriptome-Based
  Classification of Resected Pancreatic Ductal Adenocarcinoma
  Enhances Prognostic Modelling Accuracy of Overall Survival
  Following Adjuvant Treatment », International Journal of Cancer
  2026, 159(5):1322–1336, doi:10.1002/ijc.70519, PMID 42041032.
  Texte lu le 14 déc. 2026 via le portail EUR (version de
  l'éditeur, CC BY) :
  https://pure.eur.nl/ws/files/252901889/Transcriptome-Based_Classification_of_Resected_Pancreatic_Ductal_Adenocarcinoma_Enhances_Prognostic_Modelling_Accuracy_of_Overall_Survival_Following_Adjuvant_Treatment.pdf
  Faits repris, cités comme contexte : 461 échantillons collectés,
  118 séquencés (cellularité tumorale > 30 %) ; PurIST :
  39,0 % basal-like / 61,0 % classical (pourcentages agrégés,
  aucune étiquette par échantillon) ; traitement néoadjuvant
  25,6 % ; déclaration de disponibilité : données normalisées à
  GEO (GSE310252), données brutes et variables cliniques en accès
  restreint Hartwig Medical Foundation sur Data Access Request
  (https://www.hartwigmedicalfoundation.nl/en/data/data-access-request/).
  Tables supplémentaires S1–S7 et Figures S1–S4 listées dans
  l'article : aucune table d'étiquettes par échantillon.
- Classifieurs cités pour les non-substitutions :
  - PurIST : Rashid, N. U. et al., Clin Cancer Res 2020,
    26(1):82–92, doi:10.1158/1078-0432.CCR-19-1467. Paires et
    coefficients vérifiés le 14 déc. 2026 dans le brevet publié
    https://www.patentsencyclopedia.com/app/20220170109 (paires
    GPR87/REG4 coef. 1,994 ; PTGES/CLDN18 coef. 0,922 ; base
    −6,815) et la validation Tempus
    https://www.tempus.com/wp-content/uploads/2024/10/Tempus-Onco_PurIST-Validation.pdf.
    Recouvrement avec les flux analysés : REG4, CLDN18.
  - Moffitt : Moffitt, R. A. et al., Nat Genet 2015, 47(10):
    1168–1178, doi:10.1038/ng.3398. Liste des 50 gènes vérifiée
    le 14 déc. 2026 :
    https://raw.githubusercontent.com/lazzaralab/Brown-et-al_PDAC-hypoxia-EMT/main/Bulk%20omics%20analyses/TCGA%20analysis/Moffitt_PDAC_signature.txt
    Recouvrement avec les flux analysés : REG4, KRT20 (signature
    classical).

## Données tenues et comment chaque valeur a été produite

- CSV de flux tenu `pdac_8109_gse310252_fluxes.csv`, SHA-256
  `32e874537fc6de7ff3120d5882e24bed1c1e30c47bf664014ebbdc8a0e2a19ed`
  (118 × 13 ; construit au §8.109 par
  `build_fluxes_8109_gse310252.py` depuis la matrice déposée,
  mapping HGNC→ENSG vérifié, ordre KRAS ascendant ; KRAS jamais
  un flux). Nature des lignes : mesures instrumentales déposées
  (expression log2), triées par KRAS ; aucune valeur inventée,
  aucune imputation.
- Audit §8.119 : `audit_8119_strates.py` (SHA-256
  `aafb9f31a40b3d4b1a755db5229bad19c76cabcc2cfe8750451be1c2ec45ff5c`)
  exécuté le 14 déc. 2026 → `audit_8119_report.json` (SHA-256
  `070a1b2b727ea5dcdf36d980aa0280c45d934cc462d3add39a2051a0ac55a1ba`) :
  inventaire des fichiers tenus, comptages de valeurs distinctes
  par ligne `!Sample_*`, reconstruction de l'ordre KRAS depuis la
  matrice tenue comparée au CSV tenu (max|diff| = 0,0), colonnes
  matrice = titres series matrix (118/118). Audit écrit :
  `audit_8119_strates.md` (SHA-256
  `3973f72629f9ca000c0feb69b1799be92a7eeb3f31840d50710bb73e02bc6cae`).
- Protocole gelé : `PROTOCOL_8119_gse310252_stratifie.md`, SHA-256
  `fb2223d6610bdbb8211a589a71d4107450478196fdf56bf298b5408d36db609e`
  (14 déc. 2026 ~18h55 EST, avant tout nul et tout run ; modèle
  `PROTOCOL_8106_nulls_stratifies.md` SHA
  `04c5694b8acb4a439a9103f093c78842dea8965b76c8c4c6d9d50df99d076d89`).
- Pipeline v6.2 : `~/workspace/runs/biophysique-hp35/universal_v6.2.0_cohen.py`,
  SHA-256 `f07567c48a5625060c6c4dd7dbed3dd2df915b5c24c91ed6e8a4b735e5ec3abf`,
  re-vérifié 14 déc. 2026, jamais modifié, aucun run §8.119.
- Builder stratifié : `nulls_lot_next/scripts/build_null_895_stratifie.py`,
  SHA-256 `d93eb2f69fe2bcdc492873ad20b8ae5864e66143c8c16e0f45b2155491e6aaf2`,
  non lancé (aucun fichier de strates recevable).
- Ordinaire tenu §8.110 : réel maxsep 0,4090, p95 ordinaire
  0,3050, 195/200 sous le plancher, rang 200/201 (relu tel quel,
  aucun run réel nouveau).

## Ce qui manque, nommé

- Étiquettes par échantillon (sous-type PurIST/Moffitt, stade
  UICC, traitement néoadjuvant, survie) : collectées par les
  auteurs, **non déposées** à GEO, **non publiées** par
  échantillon dans l'article ni ses tables supplémentaires ;
  accès restreint Hartwig sur demande — hors périmètre gelé
  (budget zéro, données libres). C'est le manque qui rend la
  paire inutilisable au nul stratifié.
- Effectifs exacts des strates PurIST des auteurs : seuls les
  pourcentages agrégés 39,0 % / 61,0 % sur 118 sont publiés
  (≈46/72) ; cités comme contexte, jamais convertis en
  étiquettes.
- Aucune vérification indépendante d'extraction n'existe pour
  cette piste : il n'y a rien à extraire (0 run). La vérification
  faite est celle de l'audit (reconstruction écart 0,0,
  comptages machine relus dans `audit_8119_report.json`).
- Suite possible : dépôt futur d'un fichier clinique libre par
  les auteurs, ou accès Hartwig accordé sur décision de Zackary ;
  addendum gelé avant tout run, graines réservées 12201–12400
  intactes.

## Registre et conséquences

- Compte stratifié inchangé : 6 SOLIDE-stratifié / 7 paires
  testées (§8.106 + §8.113). GSE310252 : SOLIDE ordinaire non
  testée en stratifié, inutilisable nommée à la porte.
- Registre ordinaire inchangé : 8 SOLIDES / 20 paires (§8.118).
- Aucun remède démontré. `tlogNext-pdac-phase2`,
  `universal-log-research` et Kaggle jamais touchés. Aucun
  fichier de travail en /tmp. Fusion FR+EN, PDF, poussée et
  Release par le parent.
