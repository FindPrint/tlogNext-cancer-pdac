# Criblage §8.126 — chasse à la 21e paire PDAC (19 décembre 2026)

Aucune corrélation, aucun ρ, aucun maxsep, aucun seuil, aucune association
flux-KRAS n'a été lu ni calculé pour aucune candidate. Lus seulement :
titres, résumés, effectifs, plateformes, caractéristiques d'échantillons,
listes de fichiers, présence/absence des 12 gènes v4 (MUCL3 ex-DPCR1) +
KRAS, comptages de valeurs manquantes, nature des valeurs dans les
métadonnées déposées. Portes gelées §8.109 §0.1 (a)–(e) : (a) n ≥ 40
tumeurs PDAC primaires bulk (pas spatial/sc/lignées/PDX/organoïdes/
plasma/cellules triées) ; (b) 12/12 gènes v4, cas complets ≥ 40, aucune
imputation ; (c) KRAS présent ; (d) aucun chevauchement patients avec les
cohortes tenues ; (e) matrice traitée libre téléchargeable. Hiérarchie de
choix (§8.109) : whole-transcriptome d'abord, puis effectif ;
FFPE/capture = replis documentés.

Méthode : E-utilities NCBI `gds` (`query_8126.py/.log`, 19 déc. 2026) —
mise à jour PDAT 2026/12/05:2026/12/19 + requêtes bulk RNA-seq (506
séries) et array (162 séries) ; 82 séries n ≥ 40 hors cohortes tenues/
déjà rejetées triées une à une ; fichiers réels téléchargés pour les
candidates sérieuses ; API GDC pour CPTAC-3 ; BioStudies/ArrayExpress
interrogé. Précédents §8.115 appliqués (GSE224564, GSE310957, GSE36924,
GSE102238 non reproposées).

## 1. Mise à jour GEO depuis le 5 décembre 2026

| Candidate | n | Porte qui écarte / statut |
|---|---|---|
| GSE343673 (PDAT 2026/12/09) | 132 | **Passe (a)–(e)** — voir §2 |
| GSE352710 | 15 | (a) n < 40 |
| GSE358254 | 6 | (a) lignée PANC-1, n < 40 |
| GSE313765 | 1 | (a) lignées, n < 40 |
| GSE313675 | 54 | (a) lignées cellulaires (ferroptose, traitement in vitro) |

## 2. Candidates sérieuses passées aux portes par fichiers réels

### 2.1 CPTAC-3 PDAC RNA-seq (GDC) — RETENUE

- Source : NCI Genomic Data Commons, projet CPTAC-3, cas pancréas,
  fichiers « Gene Expression Quantification », workflow « STAR - Counts »,
  accès open. Publication : Cao L. et al., *Cell* 2021, PMID 34534465,
  DOI 10.1016/j.cell.2021.08.023 (PMC8654574) — 140 tumeurs
  treatment-naive (135 PDAC + 5 adénosquameux), 67 tissus normaux
  adjacents, 9 canaux normaux ; tissus FF cryopulvérisés, collecte
  prospective CPTAC multi-sites. Le GDC porte aujourd'hui 161 cas
  pancréas avec RNA-seq tumeur primaire ouvert, tous « infiltrating duct
  carcinoma, NOS » (requête cases 19 déc. 2026).
- (a) 179 fichiers STAR tumeur primaire / 161 cas uniques ; 66 fichiers
  « solid tissue normal » exclus (non téléchargés) ; 18 fichiers
  aliquotes dupliquées exclus par règle gelée (1 fichier par cas :
  plus petit sample submitter_id, puis plus petit file_id). Tumeurs
  primaires bulk FF treatment-naive. 161 ≥ 40. PASSE.
- (b) Chaque fichier `*.rna_seq.augmented_star_gene_counts.tsv`
  (GENCODE v36) porte les 12 ENSG v4 + KRAS, 1 ligne chacun, 0
  manquante ; cas complets 161/161 (`build_fluxes_8126_cptac.py`).
  DPCR1 : aucune ligne séparée en GENCODE v36 ; MUCL3
  (ENSG00000168631) est le locus remappé (HGNC vérifié §8.109). PASSE.
- (c) KRAS présent (ENSG00000133703), 161 valeurs TPM distinctes,
  0 égalité. PASSE.
- (d) Barcodes CPTAC C3L/C3N ; 0 cas TCGA dans la requête ; collecte
  prospective CPTAC distincte des banques tenues (UNC/Moffitt, NCI
  Hussain, Oslo, Amsterdam, Fudan, OHSU, ICGC AU, TCGA). Aucun
  identifiant partagé possible entre systèmes d'ID ; non-chevauchement
  patient par patient non prouvable — même standard que §8.115 (d) pour
  GSE181273, limite nommée. PASSE au standard du projet.
- (e) Fichiers traités ouverts téléchargeables via
  `https://api.gdc.cancer.gov/data/<file_id>` (161 fichiers téléchargés
  le 19 déc. 2026, manifeste `cptac_8126_manifest.json`, SHA-256
  `8423dd2619fff34ccb352d1608c1055b26a7ff8318fb09e4a9cfc94e5e968fc7`).
  PASSE.
- Nature des valeurs : `tpm_unstranded` STAR/GDC tels que déposés,
  sans re-transformation. Whole-transcriptome bulk FF, n = 161 : tête
  de la hiérarchie gelée.

### 2.2 GSE343673 (COMPaC, Thomas Jefferson) — passe, non retenue (effectif moindre)

- GEO GSE343673, public 9 déc. 2026, BioProject PRJNA1512384, aucun
  PMID au 19 déc. 2026. Contact : Hien Dang, Thomas Jefferson
  University, Philadelphie. Cohorte institutionnelle COMPaC : 175
  patients réséqués, profilage moléculaire 148 tumeurs (résumé déposé).
- (a) 132 échantillons « PDAC tumor », RNA total, WTS NovaSeq 6000,
  RNA isolé de tumeur micro-disséquée. Micro-dissection = enrichissement
  tumoral, précédent GSE205154 (régions grattées) passé aux portes
  §8.115 ; pas de cellules triées. PASSE.
- (b) Matrice déposée `GSE343673_COMPaC_RNA_expression_matrix.tsv.gz`
  (SHA-256 `7b6da2c0d12324c4ca068e8bc03102cfc9a5b1db601e8ff34a03267e47c5fb4b`),
  59 970 gènes × 132, symboles ; 12/12 + MUCL3 + KRAS, 1 ligne chacun,
  0 manquante. PASSE. (c) KRAS présent. PASSE.
- (d) Jefferson/Philadelphie ≠ centres tenus ; GSM9959609+ nouveaux.
  PASSE au standard du projet. (e) Matrice TPM Salmon libre sur GEO
  FTP : `https://ftp.ncbi.nlm.nih.gov/geo/series/GSE343nnn/GSE343673/suppl/GSE343673_COMPaC_RNA_expression_matrix.tsv.gz`. PASSE.
- Non retenue : même niveau whole-transcriptome que CPTAC, effectif
  moindre (132 < 161) et tissu micro-disséquée contre bulk FF. Reste
  première réserve documentée pour une éventuelle 22e paire. Limites
  nommées : statut néoadjuvant absent des caractéristiques déposées
  (tissue, MASLD, survie seulement) ; aucune publication relue par les
  pairs au 19 déc. 2026.

### 2.3 GSE85916 (Brussels, Institut Jules Bordet) — passe, non retenue (array, effectif moindre)

- GEO GSE85916, 80 tumeurs PDA réséquées 1998–2010 (118 patients,
  exclusions préopératoires documentées), FFPE primaire, Affymetrix
  HG-U219 (GPL13667), contact Sylvain Brohée, Bruxelles. Aucun PMID
  dans la série.
- (a) 80 primaires FFPE bulk. PASSE. (b) Table plateforme GPL13667
  (SOFT complet lu le 19 déc. 2026) : sondes présentes pour les 12
  gènes (PGC 5, REG4 3, CLDN18 3, MUC17 1, DPCR1 1 [locus MUCL3],
  CR2 2, KRT20 1, MUC2 1, GSTM1 1, CEACAM5 3, CLCA1 1, MUC16 1) +
  KRAS 4 ; matrice série RMA déposée (`GSE85916_series_matrix.txt.gz`,
  SHA-256 `c07b247e475535e950aea858ba49c85f76c1ca67330ac5e37ce0ed902605098f`).
  Agrégation sonde→gène par médiane = règle §8.66 déjà gelée pour
  GPL13667. PASSE sous cette règle. (c) KRAS présent. (d) Bruxelles ≠
  centres tenus. (e) Matrice libre GEO FTP. PASSE.
- Non retenue : microarray whole-transcriptome mais effectif 80 < 132
  < 161 et FFPE ancien (1998–2010). Réserve documentée.

### 2.4 GSE293744 (UAB) — repli §8.115, toujours valide, non retenue (capture)

Portes déjà passées par fichiers réels en §8.115 (40 tumeurs FFPE,
capture SureSelectXT, comptes DESeq normalisés, 12/12, PMID 40616988,
DOI 10.1016/j.tranon.2025.102466). Reste dernier repli : capture +
n = 40 au seuil + statut primaire/métastatique absent par échantillon.
Fichiers : `https://ftp.ncbi.nlm.nih.gov/geo/series/GSE293nnn/GSE293744/suppl/GSE293744_Matrix-File1.txt.gz` et `.../GSE293744_Matrix-File2.txt.gz`.

## 3. Candidates écartées (portes nommées)

| Candidate | n | Raison |
|---|---|---|
| GSE242915 (Milan, PMID 37776595) | 79 (59 tumeurs + 20 ganglions) | (a)/(e) : tumeurs chimio-naïves 21 < 40 ; 38 tumeurs post-néoadjuvant (gem+nab 19, FOLFIRINOX 19) ; matrice déposée = comptes bruts (`GSE242915_counts.tsv.gz`), RPKM annoncé mais non déposé — pas de matrice normalisée libre au standard des paires tenues |
| GSE124231 / GSE124230 (Marseille, PMID 34031415) | 48 / 97 | (a) cellules EpCAM+ triées, pas bulk tumoral entier |
| GSE197613 (Johns Hopkins, PMID 35404390) | 91 | (a) fractions triées CD8/CD4/CD19/CD11b, néoadjuvant GVAX±nivo |
| GSE248014 | 45 | (a) PDAC avancé, biopsies longitudinales multi-temps (patients répétés), pas primaires réséquées |
| GSE278757 | 243 | (a) PDX (102 PDX / 14 primaires) + essais cliniques mélangés |
| GSE209952 / GSE208732 | 200 / 102 | (a) régions intratumorales multiples par patient (PeriInv), pas 1 ligne par tumeur primaire indépendante |
| GSE93326 / GSE143584 | 204 / 401 | (a) épithélium/stroma microdisséqués au laser (LCM), compartiments séparés |
| GSE196524 | 48 | (b) panel NanoString custom, pas whole-transcriptome |
| GSE60980 | 182 | (d) super-série périampullaire contenant GSE60979 tenue (Oslo) |
| GSE131049 | 249 | (d) super-série PurIST contenant GSE131050 tenue |
| GSE74629 | 50 | (a) sang périphérique |
| GSE202051, GSE199102, GSE263733, GSE113616 | — | (a) single-cell / spatial |
| GSE2109 (expO), GSE12630, GSE36133/GSE36139 (CCLE), GSE68950, GSE57083 | — | (a) lignées / multi-cancers sans cohorte PDAC primaire isolable aux portes |
| COMPASS (Nature 2025) | 253 RNA-seq | (a) PDAC avancé, biopsies primaires et métastatiques mélangées, pas primaires réséquées |
| E-MTAB-13007 (ArrayExpress) | — | (b) QuantSeq 3' FFPE microdisséquée (Nicolle/Marseille, même groupe que GSE124230) : comptage 3', pas whole-transcriptome pleine longueur ; inférieure à CPTAC/GSE343673 dans la hiérarchie |
| GSE224564, GSE310957, GSE36924, GSE102238 | — | Rejets §8.115 maintenus (62 IDs partagés GSE62452 ; tissuthèque UNC ; = ICGC ; invérifiable), aucun fait nouveau |

## 4. Choix selon la hiérarchie gelée (whole-transcriptome > effectif)

**CPTAC-3 PDAC RNA-seq (GDC)** — whole-transcriptome bulk FF
treatment-naive, 161 cas PDAC primaires complets, le plus grand
effectif au niveau whole-transcriptome. GSE343673 (132, micro-disséquée)
et GSE85916 (80, array FFPE) passent les portes et restent des réserves
documentées ; GSE293744 (40, capture) reste le dernier repli.

## 5. Provenance — fichiers de ce criblage

Dossier : `/home/hatch/workspace/runs/pdac-v6/criblage_8126/`
Requêtes : `query_8126.py/.log`, `esearch_*.json`, `esummary_*.json`,
`candidates_bulk40.json`, `summaries_top.log`, `suppl_listings.log`.
GDC : `gdc_cptac_pdac_files.json`, `gdc_cptac_pdac_cases.json`,
`cptac_8126_manifest.json` (SHA-256
`8423dd2619fff34ccb352d1608c1055b26a7ff8318fb09e4a9cfc94e5e968fc7`),
161 fichiers STAR sous `cptac_star/` (SHA par fichier dans
`build_fluxes_8126_report.json`).
GEO : `GSE343673_COMPaC_RNA_expression_matrix.tsv.gz` (SHA ci-dessus),
`GSE343673_series_matrix.txt.gz`
(`a465fd7e18d8c78386d1f919a7df9ff2d64e3b5273b8b7b778a0452076b3c3f3`),
`GSE242915_counts.tsv.gz`
(`d635d1065dadb2bd6c5aa0f4a218ba52a290394d03ddc564990cd1cccc20dd3e`),
`GSE85916_series_matrix.txt.gz` (SHA ci-dessus), `GPL13667_soft.txt`.
URLs exactes des matrices :
- CPTAC : `https://api.gdc.cancer.gov/data/<file_id>` (file_id par cas
  dans le manifeste) ; requête de sélection :
  `https://api.gdc.cancer.gov/files` (filtres CPTAC-3 / Pancreas /
  Gene Expression Quantification / STAR - Counts / open / Primary Tumor).
- GSE343673 : `https://ftp.ncbi.nlm.nih.gov/geo/series/GSE343nnn/GSE343673/suppl/GSE343673_COMPaC_RNA_expression_matrix.tsv.gz`
- GSE85916 : `https://ftp.ncbi.nlm.nih.gov/geo/series/GSE85nnn/GSE85916/matrix/GSE85916_series_matrix.txt.gz`
- GSE293744 : `https://ftp.ncbi.nlm.nih.gov/geo/series/GSE293nnn/GSE293744/suppl/GSE293744_Matrix-File1.txt.gz`, `.../GSE293744_Matrix-File2.txt.gz`
