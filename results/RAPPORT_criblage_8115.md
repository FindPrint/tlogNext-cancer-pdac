# Criblage §8.115 — portes seulement (5 décembre 2026)

Aucune corrélation, aucun ρ, aucun maxsep, aucun seuil, aucune
association flux-KRAS n'a été lu ni calculé pour aucune candidate.
Lus seulement : titres, résumés, effectifs, plateformes,
caractéristiques d'échantillons, listes de fichiers, présence/absence
des 12 gènes v4 (MUCL3 ex-DPCR1) + KRAS, comptages de valeurs
manquantes, nature des valeurs dans les métadonnées déposées.
Portes gelées §8.109 §0.1 (a)–(e), hiérarchie : whole-transcriptome
d'abord, puis effectif ; FFPE/capture = replis.
`tlogNext-pdac-phase2`, `universal-log-research`, Kaggle : non touchés.

## 1. Mise à jour GEO depuis le 4 déc. 2026

E-utilities NCBI `gds`, requêtes style §8.109 §0.2,
PDAT 2026/12/04:2026/12/05 (`query_geo_8115.py/.log`) :

| Candidate | n | Porte qui écarte |
|---|---|---|
| GSE358234 (PDAT 2026/12/04) | 95 | (a) spatial, IPMN prénéoplasique — pas PDAC primaire bulk |

Requête « pancreatic cancer » variante : 0 série. Aucune nouvelle
candidate. ArrayExpress non ré-interrogé dans ce chantier (hors
mission : GEO + listes §8.109 + replis) — nommé comme manquant.

## 2. Listes du criblage §8.109 — candidates non examinées ?

637 séries uniques dans `criblage_8109/*.json`, 111 avec n ≥ 40,
69 non nommées au protocole §8.109 (`check_8109_lists.py/.json`).
Classification par titre + examen une à une des ambiguës
(`classify_8109_unknown.py/.json`, `check_ambiguous_8109.py/.log`) :
spatial 3, single-cell 6, organoïdes 3, PDX/xénogreffes 3,
sang/plasma/muscle 4, modèles/lignées/perturbations 29,
examinées une à une 21, non classées 0.

Examinées une à une, déjà documentées avant §8.109 :
GSE62165 (118 réséquées, déjà tenue §8.66, porte (b) 10/12
documentée), GSE15471 (36 tumeurs < 40), GSE63158 (35 < 40 par
sous-série). Écartées (a) à l'examen des métadonnées : GSE17891
(microdisséquées + lignées), GSE235843 (PDX/EVOC), GSE310388
(spatial in situ, 39 patients), GSE217847 (sc/spatial + souris),
GSE141116/GSE223908/GSE105083/GSE55209 (lignées), GSE262627
(organoïdes + lignées), GSE281326 (super-série modèles, pas de
matrice), GSE243584 (régions intratumorales).

Quatre candidates bulk plausibles non examinées ont été passées aux
portes par les fichiers réels :

| Candidate | n primaire | Nature | Verdict portes |
|---|---|---|---|
| GSE224564 | 175 | RNA-seq tumeurs PDAC, cohortes German-1/2/3 + UMD-1/2/3, labo Hussain NCI, CPM_TMM | **Écartée (d)** : 62 identifiants patients partagés avec la cohorte tenue GSE62452 (même labo ; `overlap_check_8115.py/.json`). Aussi (b) : 8/12 symboles + DPCR1, KRT20/MUC2/CLCA1 absents de la matrice déposée (20 080 lignes) |
| GSE310957 | 129 | Bulk RNA-seq primaire PDAC flash-frozen, UNC Lineberger, TPM Salmon, 12/12 + KRAS, 129/129 complets | **Écartée (d) non établie** : même PI (Yeh/Peng) et même tissuthèque UNC que les cohortes tenues GSE71729, GSE131050, GSE313117 (et GSE21501 en partie). Aucun identifiant commun visible (Bulk### vs patient ####) : chevauchement ni prouvé ni exclu, indépendance non établissable au standard §8.109 §0.4(d) |
| GSE36924 | 90 (+1 réplicat) | Array Illumina HT-12, ICGC Pancreas, Garvan Sydney | **Écartée (d)** : résumé déposé = projet ICGC « Pancreatic Cancer (QCMG, AU) », soit la cohorte tenue ICGC PACA-AU. (b) : 11/12 + 1 sonde DPCR1, KRAS présent, 0 manquante |
| GSE102238 | 50 tumeurs + 50 normaux appariés | Array Agilent GPL19072 (CBC lncRNAmRNA V3), Ren Ji Shanghai, valeurs normalisées 75e percentile dans la matrice série | **Écartée (b) non vérifiable** : aucune annotation sonde→gène déposée (fichier design : GENE_SYMBOL vide 180 880/180 880 ; table plateforme GEO : ID/SPOT_ID/LOCATION/SEQUENCE, 71 816/71 884 sondes « unmapped »). Gènes ni prouvés présents ni absents ; il faudrait une annotation Agilent externe ou un alignement des séquences — hors portes déposées |

**Conclusion mission 1 : aucune candidate whole-transcriptome bulk
≥ 40 non examinée ne passe les portes.** Les deux plus grosses
(GSE224564, GSE310957) tombent sur l'indépendance (d), pas sur
l'effectif.

## 3. Les trois replis §8.109 §0.3 — portes par fichiers réels

Script `gates_8115.py`, sortie `gates_8115.json/.log`. Mapping ENSG :
protocole §8.109 §0.4 (HGNC vérifié 4 déc. 2026). 0 imputation.

| Repli | (a) primaires bulk | (b) 12/12 + cas complets | (c) KRAS | (d) indépendance | (e) matrice libre | Nature valeurs |
|---|---|---|---|---|---|---|
| **GSE181273** Fudan Shanghai, FFPE stade I/II | 61/61 titres PDAC_FFPE, source PDAC | 12/12 ENSG, 1 ligne chacun, 0 manquante, **61/61 complets** | présent, 0 manquante | Fudan ≠ centres tenus (UNC, NCI, Moffitt, Oslo, HudsonAlpha, MSK, CAS Shanghai organoids, Amsterdam, ICGC AU, TCGA) | TPM déposé, 58 721 lignes × 61 | **Whole-transcriptome** total RNA SMARTer Stranded, STAR hg38, featureCounts GencodeV29, TPM |
| **GSE205154** OHSU, FFPE | 218 « tumor type: Primary » (tous tissu Pancreas) / 289, 71 métastases exclues | 12/12 symboles HGNC, 1 ligne chacun, 0 manquante sur les 218, **218/218 complets** | présent | OHSU Portland ≠ centres tenus | TPM déposé, 60 554 lignes × 289 | FFPE + **capture d'exome xGEN**, régions tumorales grattées > 20 %, kallisto/tximport TPM. Design : primaires sélectionnées sur devenir métastatique foie vs poumon |
| **GSE293744** Univ. Alabama Birmingham, FFPE | 40 Tumor / 48 (8 Normal exclus ; File1 9T+3N, File2 31T+5N, bibliothèques toutes mappées) | 12/12 ENSG dans chaque fichier, 0 manquante sur les 40, **40/40 complets** | présent | Birmingham ≠ centres tenus | 2 matrices déposées (31 325 et 37 011 lignes — univers de gènes différent par fichier) | FFPE + **capture SureSelectXT target enrichment**, HTSeq hg38, **comptes normalisés DESeq** (pas TPM) |

Les trois replis passent (a)–(e). DPCR1 : 0 ligne partout, MUCL3
présent 1 ligne partout (remappage HGNC déjà vérifié §8.109).

Limites nommées : GSE181273 — statut néoadjuvant absent des
métadonnées, « réséqué » inféré du stade I/II FFPE, non écrit tel
quel. GSE205154 — unicité patient non démontrable (titres ST-
uniques, pas d'ID patient ; sélection sur devenir métastatique).
GSE293744 — primaire vs métastatique et stade absents par
échantillon (condition Tumor, tissu Pancreas seulement) ; n = 40
exactement au seuil ; deux fichiers à univers de gènes différent.

## 4. Recommandation (hiérarchie gelée : whole-transcriptome > effectif)

**GSE181273** — seul repli whole-transcriptome (total RNA, pas de
capture), 61 primaires stade I/II FFPE, 61/61 cas complets, TPM.
GSE205154 ensuite si l'effectif prime un jour sur la nature
(218 complets mais capture d'exome FFPE + sélection sur devenir
métastatique) ; GSE293744 en dernier (capture, comptes DESeq,
n = 40 au seuil, métadonnées primaires incomplètes).
Arbitrage nommé pour Zackary : la hiérarchie gelée choisit la
nature whole-transcriptome contre un effectif 3,6× plus grand —
si Zackary veut inverser pour cette paire, c'est sa décision,
aucune donnée d'association n'a été lue pour trancher.

## 5. Provenance — fichiers téléchargés (SHA-256)

Dossier : `/home/hatch/workspace/runs/pdac-v6/criblage_8115/`
Liste complète : `SHA256_all.txt` + `_sha256` dans `gates_8115.json`.

| Fichier | SHA-256 |
|---|---|
| GSE181273_PDAC.TPM.rawdata.txt.gz | c0d9bd67f9a76620f05ef140a89833f88b29fd70e4508735c599c8bf8e330894 |
| GSE181273_series_matrix.txt.gz | ded5eaa32eb603f0a1d3908299009878b5b221e00f138e6aa6daaecb312a3b45 |
| GSE205154_Gene_Level_TPM_Estimates.txt.gz | 686582f0c00467de844d9ee93356e192da2c03c047f804f2b9d5270c4b62f152 |
| GSE205154_series_matrix.txt.gz | 9df141a429da8a69984a71c72a4bbbeba910c8f0f7264df05ae596165daf172b |
| GSE293744_Matrix-File1.txt.gz | 99c9800520eb3c179905669360d3fb16580c35f0473b0ae0c0a2f0bd4af4a8e5 |
| GSE293744_Matrix-File2.txt.gz | dabdc15ffbd2c000825f94d5eee8a7f5bab4a2de67764ee0800f159fcee712be |
| GSE293744_series_matrix.txt.gz | 1c2b443d040b7da61fa1f21a2b0452ff3c0b353c8760eff205b7524ac4157f2a |
| GSE224564_RNAseq_Pancreatic_cancer_YO_Hussain_lab.txt.gz | a13bce3d860a81f6d172df783d171db2b11bc5058c3bdb6f891b458e85147377 |
| GSE310957_PDAC_DeCAF_Bulk_RNAseq_expression.csv.gz | e918b51b61682d3b817247e7ac56e0fda17c0a8b33a735d29c02d725f2278115 |
| GSE36924_series_matrix.txt.gz | d8efb74f59d3a6472dac67c5b14277876b50a28decfea798c2982742f8f0e29e |
| GSE102238_series_matrix.txt.gz | 4317eeec448ea4baac1c40b9eec1ed61a16ca807d9bb05c6289a9b4516e17a79 |
| GPL19072_052909_D_GEO_20130704.txt.gz | b1fe35bf11bafd589e86f0275e6ab8c6bc4969c3d677a360f45e4e6084a624a0 |
| GPL10558.annot.gz | c914fdbe1130906ce3b9c97f5a75280591c89c617c168fb687c641f683e76b45 |
| gates_8115.py | 01883d59c7625e5170fcf38a62604acbb4999e73e43210a89db9312a93baffcd |
| gates_8115.json | 14fd79dd9e333b19de59ad97b8a3b799808204c895c38bf2642ecc394fc64141 |

Sources : NCBI GEO FTP `https://ftp.ncbi.nlm.nih.gov/geo/series/…`,
E-utilities `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/`,
GEO SOFT `https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi`.
Scripts : `query_geo_8115.py`, `check_8109_lists.py`,
`check_ambiguous_8109.py`, `classify_8109_unknown.py`,
`held_cohort_origins.py`, `inspect_headers.py`,
`overlap_check_8115.py`, `gates_8115.py` (+ logs/JSON associés).
