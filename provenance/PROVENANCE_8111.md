# PROVENANCE §8.111 — GSE313117 au nul stratifié PurIST : inutilisable, nommé (5 décembre 2026)

Provenance nommée partout, comme exigé par la règle permanente du
27 octobre 2026 : source complète (ouvrage/auteur/date/dépôt/URL
exacte), nature des lignes, comment chaque valeur a été produite,
hachages des données, et ce qui manque. Aucun résultat sans sa
provenance ; aucun run dans cette piste, la porte de strate ayant
échoué avant le lot.

## 1. Chantier et décision

- **Chantier :** Piste 1 §8.111 du projet PDAC, go de Zackary le
  5 déc. 2026. Exécutant : sous-agent (profondeur 2). Travail de
  bout en bout sauf fusion/PDF/Release (parent).
- **Décision :** addendum gelé avant tout nul et tout run
  (`PROTOCOL_8111_gse313117_stratifie.md`, 5 déc. 2026 11h30 EST /
  16h30 UTC, modèle PROTOCOL_8106) ; fichier clinique déposé
  récupéré, haché, apparié 79/79 ; **porte de strate ÉCHOUÉE**
  (PurIST même bras Classical 72 / Basal-like 7 < minimum gelé 10
  hérité §8.106) ; verdict **« inutilisable, nommé »** ; aucun nul
  construit, aucun run lancé, graines 11201–11400 non consommées.
- **Aucune association stratifiée** n'a été lue ni produite ; le
  réel ordinaire §8.105 (0,4261) est relu tel quel, sans run réel
  nouveau. Aucun retour d'un résultat dans un paramètre.

## 2. Sources des données

### 2.1 Série GSE313117 (cohorte tenue depuis §8.102)

- **Source :** NCBI GEO, série GSE313117, « Cross-platform
  comparison of gene expression-based cancer molecular subtyping
  reveals discrepancies with exome capture methods ».
- **URL série :** https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE313117
- **Auteurs / dépôt :** contributeurs Jen Jen Yeh, Jaewon Lee ;
  contact Jen Jen Yeh (jjyeh@med.unc.edu), University of North
  Carolina at Chapel Hill, 450 West Dr, CB7295, Chapel Hill, NC
  27599, USA (métadonnées SOFT de la série, lues le 5 déc. 2026).
  Essai PANCREAS NCT04683315 (Medical College of Wisconsin,
  phase 2, à partir de 2021). 158 échantillons GSM9361352… =
  79 patients PDAC × 2 mesures appariées (whole-transcriptome
  RNA-seq + capture d'exome commerciale Tempus xT/xR) ;
  plateformes GPL18573 / GPL24676 (Illumina NextSeq 500) ;
  organisme Homo sapiens. Fichiers bruts non déposés (données
  personnelles identifiables, déclaration des auteurs dans le
  résumé GEO).
- **Dates GEO :** soumise 10 déc. 2025, publique 15 déc. 2025,
  dernière mise à jour 10 févr. 2026 (métadonnées SOFT).
- **Publication :** PMID 41422185 ; Lee JJ, Aldakkak M, Morrison
  AB, Thalji SZ, Peng XL, Li Y, Gulley ML, Borazanci EH, Tsai S,
  Rashid NU, Yeh JJ, « Cross-platform comparison of gene
  expression-based cancer molecular subtyping reveals
  discrepancies with exome capture methods », NPJ Precision
  Oncology, 20 déc. 2025, DOI 10.1038/s41698-025-01228-6
  (E-utilities PubMed, lu le 5 déc. 2026).
- **Suppléments déposés (listing FTP vérifié le 5 déc. 2026,
  exactement 3) :**
  `GSE313117_deidentified_clinical_data_final.csv.gz`,
  `GSE313117_tpm_exome_capture.csv.gz`,
  `GSE313117_tpm_whole_transcriptome.csv.gz`, sous
  https://ftp.ncbi.nlm.nih.gov/geo/series/GSE313nnn/GSE313117/suppl/
  Aucun autre fichier clinique n'est déposé.

### 2.2 Fichier clinique récupéré dans cette piste

- **Fichier :** `data/GSE313117_deidentified_clinical_data_final.csv.gz`
- **URL exacte :**
  https://ftp.ncbi.nlm.nih.gov/geo/series/GSE313nnn/GSE313117/suppl/GSE313117_deidentified_clinical_data_final.csv.gz
- **Récupération :** 5 déc. 2026, `curl` depuis le FTP officiel
  NCBI ; en-têtes HTTP : 200 OK, Content-Length 1801,
  Last-Modified Wed, 10 Dec 2025 11:36:57 GMT.
- **Taille / SHA-256 :** 1 801 octets,
  `1c064fb4edff26b7e84643bdc77764b195d6fae08c6903442e445f1b721193f4`.
  (Au §8.102, ce fichier n'avait été consulté que pour sa
  structure et n'était pas tenu ; il est tenu et haché ici.)
- **Contenu exact :** 79 lignes × 15 colonnes, dans l'ordre :
  `subject`, `rnaseq_name`, `tempus_name`, `PurIST_rnaseq`,
  `PurIST.prob_rnaseq`, `PurIST_tempus`, `PurIST.prob_tempus`,
  `Time.to.os`, `Time.to.pfs`, `OS.code`, `PFS.code`, `NAT.FFX`,
  `NAT.5FU`, `NAT.GnP`, `NAT.Gem`.
- **Nature des lignes :** un patient PDAC par ligne, identifiants
  dépersonnalisés (`patient_XXXX`, `rnaseq_XXXX`, `tempus_XXXX`) ;
  `PurIST_rnaseq` / `PurIST_tempus` = appels de sous-type produits
  par le classifieur PurIST des auteurs sur chaque bras (mots /
  classifications publiées, pas des mesures instrumentales
  nouvelles, pas calculés ici) ; probabilités associées entre 0
  et 1 ; `Time.to.os/pfs`, `OS.code/PFS.code` = issues de survie
  (3 PFS manquants, 2 codes PFS manquants) ; `NAT.*` constantes
  (`Yes` 79/79 sur les 4 colonnes). Aucune valeur inventée,
  imputée ou transformée dans cette piste.
- **Valeurs lues (comptages, produits par comptage direct du
  fichier haché) :** `PurIST_rnaseq` Classical 72 / Basal-like 7,
  0 manquant ; `PurIST_tempus` Classical 57 / Basal-like 22,
  0 manquant ; tableau croisé rnaseq × tempus = 57 / 15 / 0 / 7
  (accord 64/79 = 81,0 %, conforme aux 81 % du résumé GEO —
  recoupement de provenance) ; probabilités rnaseq : Basal-like
  min > 0,5, Classical max 0,333336 (appels binaires déposés,
  aucune classe intermédiaire).

### 2.3 Données tenues réutilisées, inchangées

- **TPM whole-transcriptome :**
  `data/GSE313117_tpm_whole_transcriptome.csv.gz`, 6 480 071
  octets, SHA-256
  `28c946c4bfdf3fc23cd2fc787d3eb15d45e5bf093078e49cfd0171351d1a15b6`,
  URL
  https://ftp.ncbi.nlm.nih.gov/geo/series/GSE313nnn/GSE313117/suppl/GSE313117_tpm_whole_transcriptome.csv.gz
  ; 24 416 gènes × 79 échantillons `rnaseq_<patient>`, TPM
  déposées, 0 NaN (PROVENANCE_8102.md).
- **CSV de flux :** `pdac_8102_gse313117_fluxes.csv`, SHA-256
  `6b83243f7ddf26ec2b206373b4f0afaa3808572e336079b4f0ceb0ea999224b7`,
  79 lignes × 13 colonnes (`step` 0..78 = contrôle, ordre KRAS
  ascendant, KRAS jamais un flux ; 12 flux v4 PGC, REG4, CLDN18,
  MUC17, MUCL3 (ex-DPCR1, remappage HGNC vérifié §8.102), CR2,
  KRT20, MUC2, GSTM1, CEACAM5, CLCA1, MUC16). Nature des lignes :
  un patient par ligne, colonnes de flux = mesures instrumentales
  d'expression (RNA-seq TPM déposées), `step` = rang humain.
- **Ordinaire §8.105 :** `nulls_8105_gse313117_table.csv`, SHA-256
  `f91b76f7687fd450fad705948e3a73b1cbd25f11844b6e5a0df225968e735baa`
  (201 lignes : réel + 200 nuls ordinaires graines 9511–9710).
  Agrégats re-dérivés ici par comptage direct, définitions
  §8.106 (médiane numpy, p95 percentile linéaire, % sous plancher
  réel−nul > 0,07, rang 1+#{nuls<réel}) : réel maxsep 0,426095,
  médiane 0,237431, p95 0,347021, min 0,088764, max 0,415101,
  193/200 sous le plancher, rang 201/201 ; MC réel 0,363686,
  médiane des nuls 0,336329, p95 0,396465, 20/200 nuls ≥ réel
  (le MC ne sépare pas, secondaire, jamais seul). Conformes à la
  §8.105 à l'arrondi près.

## 3. Code et exécution (hachages)

- **Pipeline :** `~/workspace/runs/biophysique-hp35/universal_v6.2.0_cohen.py`,
  SHA-256 `f07567c48a5625060c6c4dd7dbed3dd2df915b5c24c91ed6e8a4b735e5ec3abf`,
  re-vérifié le 5 déc. 2026 ; jamais modifié ; **aucun run lancé**
  (porte échouée avant le lot ; ni mesure de temps de run, ni
  systemd-run, ni lanceur dans cette piste).
- **Builder stratifié :**
  `nulls_lot_next/scripts/build_null_895_stratifie.py`, SHA-256
  `d93eb2f69fe2bcdc492873ad20b8ae5864e66143c8c16e0f45b2155491e6aaf2`
  (`--control` + `--strata` obligatoires, permutation intra-strate,
  garde strate < 10). Appel de preuve le 5 déc. 2026 :
  `--real pdac_8102_gse313117_fluxes.csv --seed 11201 --control step
  --strata strates_8111_gse313117_purist_rnaseq.csv
  --out pdac_8111_gse313117_nulstrat_s11201.csv` → rejet
  `ValueError: strates sous le minimum 10 du protocole §8.106 :
  {'Basal-like': 7} (tailles : {'Classical': 72, 'Basal-like': 7})`,
  code de sortie 1, aucun CSV écrit (vérifié par `ls`). La graine
  11201 n'est consommée par aucun run ; la réserve 11201–11400
  reste intacte.
- **Script de strates (nouveau, cette piste) :**
  `build_strates_8111.py`, SHA-256
  `6828f9b3641de62c496f853ffd05b952aebf89dbb35797824ad9047efdafde65`.
  Comment il produit ses valeurs : vérifie les SHA gelés (TPM,
  clinique, flux), reconstruit l'ordre KRAS ascendant depuis le
  TPM comme le constructeur §8.102, exige écart maximal 0,0 contre
  le CSV tenu (obtenu : 0,0), joint `rnaseq_name` → `PurIST_rnaseq`
  ligne par ligne, écrit strates candidates + rapport, applique la
  porte ≥ 10 et sort en code 2 si échec (obtenu : code 2).
- **Addendum gelé :** `PROTOCOL_8111_gse313117_stratifie.md`,
  SHA-256 `f06856c520c286e9f9a6c3104c48eea916f27d0303b29ca9715eb59bf227cda2`
  (5 déc. 2026 11h30 EST, avant tout nul et tout run ; modèle
  PROTOCOL_8106 SHA `04c5694b…`).
- **Section :** `section_8.111_gse313117_stratifie.md` (SHA noté
  dans le rapport de la piste, fichier rédigé après la porte).

## 4. Données produites (hachages)

- **Strates candidates :** `strates_8111_gse313117_purist_rnaseq.csv`,
  SHA-256 `3bfe476d353b71ec9d92f8f8593d91a03c9a9a43e50ccc7bf2cb331d772bdbe8`,
  79 lignes `step,strate` dans l'ordre du CSV de flux
  (Classical 72, Basal-like 7 aux steps 10, 32, 43, 49, 59, 66,
  76). Fichier candidat seulement : la porte l'a déclaré
  inutilisable, il n'a servi à aucun nul.
- **Rapport d'appariement :** `strates_8111_report.json`, SHA-256
  `cda7a337192bb7f510bb2b2787238cd672e3c0f3e650f44a010b8b456bd07941`
  (appariement 79/79, 0 doublon, 0 non apparié, max|diff| 0,0,
  tailles, tableau croisé, SHA des entrées).
- **Fichier clinique tenu :** voir §2.2 (SHA `1c064fb4…`).
- **Aucun CSV de nul, aucun dossier de run, aucune extraction**
  produits dans cette piste.

## 5. Résultat (analyse uniquement, jamais de prédiction)

- **Verdict §8.111 : INUTILISABLE, nommé.** La strate PurIST du
  même bras que les flux (`PurIST_rnaseq`, Classical 72 /
  Basal-like 7) échoue le minimum gelé de 10 lignes par strate
  (§8.106 §1, garde mécanique du builder). Aucun nul stratifié,
  aucun run, aucune distribution stratifiée n'existe pour
  GSE313117 ; aucun verdict SOLIDE-/FRAGILE-/NON-stratifié n'est
  énoncé.
- **Compte stratifié inchangé :** 5 SOLIDE-stratifié / 6 paires
  testables (§8.106, ICGC FRAGILE-stratifié, PARP à la limite
  exacte 190/200). GSE313117 reste SOLIDE ordinaire (§8.105 :
  réel 0,4261, p95 ordinaire 0,3470, 193/200 sous le plancher,
  rang 201/201 ; MC ne sépare pas, 20/200 nuls ordinaires ≥ réel)
  **non testé en stratifié**, raison désormais chiffrée (72/7)
  et non plus « fichier non tenu ». Ni 6/7 ni 5/7 énonçable.
- **Non-substitutions, nommées :** `PurIST_tempus` 57/22 (bras
  exome-capture exclu dès §8.102, sur-appel Basal-like documenté
  par les auteurs, accord inter-bras 81,0 % ici) non substituée ;
  minimum non abaissé ; probabilités non seuillées ; survie/NAT
  non utilisés comme strate. Toute variante = nouveau protocole
  gelé avec go explicite (suites listées §8.111.5).

## 6. Ce qui manque

- Une strate recevable pour GSE313117 au nul strict gelé : le
  fichier clinique déposé ne contient ni pureté, ni stade, ni lot,
  ni plateforme par échantillon ; PurIST même bras est trop
  déséquilibré (7 Basal-like). Le test stratifié de la 7e paire
  SOLIDE reste ouvert.
- Fichiers bruts RNA-seq (non déposés par les auteurs : données
  personnelles identifiables).
- Décision parent/Zackary sur une éventuelle variante (strate
  Tempus assumée, minimum abaissé, autre structure) — aucune
  prise ici ; graines 11201–11400 réservées et intactes.
- Fusion FR+EN, PDF, poussée GitHub, Release : parent, non faits
  ici. Correction du résumé exécutif (« non testé, 72/7 » au lieu
  de « fichier non tenu ») : parent à la fusion.

## 7. Ce qui n'a pas été fait

- Aucun nul construit, aucun run pipeline, aucun lot systemd,
  aucune extraction, aucune vérification indépendante de scores
  (sans objet : aucun score produit).
- Aucune modification du livre blanc, aucun PDF, aucune Release,
  aucun push GitHub ; `tlogNext-pdac-phase2`,
  `universal-log-research` et Kaggle jamais touchés ; pipeline et
  builder jamais modifiés ; budget zéro ; aucun fichier de travail
  en /tmp.
- Aucune strate inventée, regroupée ou substituée après lecture
  des tailles ; aucun verdict importé d'un autre dépôt ou article.
