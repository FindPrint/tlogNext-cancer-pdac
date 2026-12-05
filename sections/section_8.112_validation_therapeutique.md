### 8.112 Validation thérapeutique mesurée — échec du critère principal sur PRINCE, structure SOLIDE sans lien à la réponse, aucun jeu organoïde libre indépendant (5 décembre 2026)

Piste 2 de l'audit externe (§8.90), go de Zackary le 5 décembre
2026. Protocole gelé le 5 décembre 2026 à 11 h 32 EST
(16 h 32 UTC), avant tout accès aux valeurs de réponse et avant
toute construction de flux (`PROTOCOL_8112_validation_therapeutique.md`,
SHA-256 `34559a493cb9c8c1d6824aaaa162b4cb50f30f08186f7823e46efa3d2176dbbc`) ;
provenance `PROVENANCE_8112.md`. Pipeline v6.2, SHA
`f07567c48a5625060c6c4dd7dbed3dd2df915b5c24c91ed6e8a4b735e5ec3abf`,
jamais modifié, 12 runs mode fast (réel + 10 nuls frais graines
9811–9820 + s42), tous exit 0. Extraction vérifiée
indépendamment, écart 0 partout (`verify_8112.py`). Formulation en
analyse uniquement, jamais en prédiction clinique.

## 8.112.1 Verdict d'abord

**Le critère principal gelé échoue, sans ambiguïté.** Sur PRINCE
(Padrón et al. 2022, gemcitabine/nab-paclitaxel + nivolumab et/ou
sotigalimab, première ligne métastatique), le seuil du pipeline
(step 22,22 sur l'axe d'expression KRAS, 23 patients en dessous,
51 au-dessus) ne sépare pas la réponse clinique mesurée :
proportion de répondeurs 0,478 sous le seuil (11/23) contre 0,465
au-dessus (20/43), Δp = −0,0131, p de permutation bilatéral = 1,000
(10 000 permutations d'étiquettes, graine 8112). Le critère écrit
d'avance exigeait p_perm < 0,05 ET |Δp| ≥ 0,20 : les deux branches
échouent. La structure, elle, est SOLIDE au sens du compagnon
gelé §8.93 §4 : maxsep réel 0,7134 contre médiane des nuls 0,2127,
p95 0,2856, 10/10 nuls sous le plancher 0,07, rang 11/11,
d contre médiane +0,5007 ; MC secondaire 0,4028 contre médiane des
nuls 0,3317. Lecture honnête : dans ce jeu, le régime détecté le
long de l'axe KRAS sur les 12 marqueurs est réel contre le nul de
permutation de lignes, mais il n'est pas relié à la réponse
thérapeutique mesurée. Le signal de structure et la réponse sont
deux faits séparés ; ce test ne les relie pas.

Deux nuances d'emblée. Premièrement, aucun jeu organoïde/lignée
public gratuit indépendant avec expression traitée libre et
AUC/IC50 gemcitabine par échantillon à n ≥ 40 n'a été trouvé
(§8.112.2) : le test porte donc sur une réponse clinique au régime
combiné avec immunothérapie, sans bras chimiothérapie seule, et
l'effet propre de la gemcitabine n'y est pas identifiable.
Deuxièmement, un secondaire pré-enregistré descriptif va dans
l'autre sens pour la PFS (médianes 9,03 mois sous le seuil contre
5,59 au-dessus, différence −3,44 mois, p_perm = 0,025, censure
ignorée) : il ne renverse pas le verdict principal, il est rapporté
tel quel comme piste descriptive, pas comme succès.

## 8.112.2 Cadrage honnête des candidats publics gratuits

Critères d'utilisabilité écrits avant le choix (protocole §0) :
(a) expression génique traitée librement téléchargeable par
échantillon ; (b) réponse thérapeutique mesurée par
échantillon/patient jointe par identifiant ; (c) n ≥ 40 ;
(d) marqueurs du projet présents ; (e) indépendance nommée
vis-à-vis des jeux déjà utilisés (TCGA, GSE71729, GSE62452, ICGC,
CPTAC, GSE57495, GSE60979, GSE79668, GSE131050, GSE21501,
GSE194249, GSE184585, GSE313117, GSE310252, DepMap, Chen, GDSC,
PRISM, Tiriac 2018). Vérification par fichiers/pages réels les
5 décembre 2026 ; avant le gel du protocole, seuls en-têtes,
dimensions, noms de drogues/champs et comptages ont été inspectés,
aucune valeur de réponse d'aucun candidat.

**Constat central du cadrage : aucun jeu public gratuit
indépendant organoïde/lignée PDAC avec expression traitée libre ET
AUC/IC50 de gemcitabine par échantillon à n ≥ 40 n'existe dans ce
qui a été examiné.** Les grandes biobanques organoïdes publient
l'AUC en supplément libre mais gardent l'expression brute en accès
contrôlé, ou l'inverse ; les jeux complets libres sont trop
petits, déjà utilisés, ou sans drogue PDAC mesurée par échantillon.
Le seul jeu indépendant librement téléchargeable réunissant
expression par échantillon et réponse thérapeutique mesurée par
patient à n ≥ 40 est clinique, pas ex vivo : PRINCE (§8.112.3).

| Candidat | Publication / dépôt | n | Expression libre | Réponse par échantillon | Pourquoi écarté ou retenu |
|---|---|---|---|---|---|
| Li et al. 2025, PancO | *Cell Stem Cell* 32, 1369–1389.e14, DOI 10.1016/j.stem.2025.07.008 ; suppléments Elsevier CDN ; RNA-seq GSA-Human HRA007290 + NODE OEP004966 | 260 lignées, AUC 183 échantillons × 98 drogues (Table S4, feuille « Normalized drug AUC », 99 × 184 vérifiée) | Non : aucune matrice traitée dans les 7 suppléments inspectés feuille par feuille ; brut en dépôts à accès non librement téléchargeable sans demande (protéomique OMIX009187 « Controlled-access » vérifié sur la page) | Oui, AUC normalisée, gemcitabine/paclitaxel/oxaliplatin/irinotecan et combinaisons GEM+nab-paclitaxel etc. | Expression non libre. Même laboratoire Gao que Shi 2022/Chen, identifiants DAC-* : recouvrement possible non prouvé. |
| Shi et al. 2022, PDPCO | *Nat. Commun.* 13, 2169, DOI 10.1038/s41467-022-29857-6 ; GEO GSE194249 | 84 PDO expression, AUC supplément MOESM11 39 PDO (66 × 40 vérifié, en-têtes CAS-DAC-*) | Oui, FPKM GEO déjà détenue | Oui, AUC normalisée 283 composés épigénétiques + 5 chimiothérapies | Déjà utilisé (§8.86/§8.88, seuil publié), n drogue 39 < 40. Non indépendant. |
| Tiriac et al. 2018 | *Cancer Discov.* 8, 1112–1129, DOI 10.1158/2159-8290.CD-18-0349 ; PMC6125219 ; dbGaP phs001611.v1.p1 | 66 PDO pharmacotypés (5 chimiothérapies, AUC Table S4A), RNA-seq 44 PDO | Brut dbGaP accès autorisé ; quantification RNA-seq ouverte signalée côté GDC (bucket `gdc-organoid-pancreatic-phs001611-2-open`), suppléments AACR non récupérés (Europe PMC : article non open access, réponse archivée) | Oui, AUC gemcitabine/paclitaxel/SN-38/5-FU/oxaliplatin | Déjà couru dans le projet (v5.9.4, §8.78 : 60 PDO, 26 AUC). Non indépendant. |
| Driehuis et al. 2019 | *PNAS* 116, 26580–26590, DOI 10.1073/pnas.1911273116 ; EGA EGAS00001003369 | 30 PDO, 76 agents | Non : WGS/RNA-seq EGA accès contrôlé | Oui, criblage 76 composés | n = 30 < 40 et expression contrôlée. |
| Seino et al. 2018 | *Cell Stem Cell* 22, 454–467, DOI 10.1016/j.stem.2017.12.009 ; GEO GSE107610 | 39 PDAC (microarray) | Oui, GEO | Non pour une drogue PDAC : dépendance Wnt/R-spondine, sensibilité aux inhibiteurs de porcupine | Pas de panneau gemcitabine par PDO ; n < 40. |
| Grossman et al. 2022, HOPE | *Clin. Cancer Res.* 28, 708–718, DOI 10.1158/1078-0432.CCR-20-4116 ; PMC8866201 | 76 inclus, test de drogue réussi sur une minorité (12 sujets au résumé AACR 2020) | Non : séquençage « will be deposited » en GEO, accession et données « available from the corresponding author on request » (texte vérifié) | IC50 en Supplementary Table S4 (PDF) | Expression non libre, n testé petit. |
| Le Blanc et al. 2021 | bioRxiv DOI 10.1101/2021.08.26.457743, toujours preprint au contrôle (Europe PMC PPR388153, non open access) | 51 PDO réséqués, génomique/transcriptomique + criblage + devenir clinique annoncés | Non établie : aucune matrice librement téléchargeable trouvée | Annoncée, matrice ligne à ligne non trouvée | Préprint sans dépôt exploitable vérifié. |
| Fraunhoffer et al. 2022 | *Cancer Commun.* 42, 1028–1031, DOI 10.1002/cac2.12335 ; PMC9558692 | 43 PDO, 54 PDC, 18 PDX, AUC 4 drogues | Déclaration de disponibilité vérifiée : ICGC PACA-AU, TCGA-PAAD, PDX E-MTAB-5039 ; matrices PDO/PDC non déposées | AUC gemcitabine/5-FU/oxaliplatin/irinotecan annoncées, matrice non déposée | Réutilise ICGC/TCGA déjà utilisés ; matrice PDO absente. |
| Boilève et al. 2024 | *Gastroenterology* 167, 961–976.e13, DOI 10.1053/j.gastro.2024.05.032 | 87 patients, 54 PDO, panneau 25 thérapies, 34 évaluables | Non établie : mutations rapportées (KRAS 96 %), expression génique par PDO non établie | Chemogram par PDO annoncé, matrice libre non établie | Expression par PDO absente/non vérifiée. |
| Hirt et al. 2022 | *Cell Genomics* 2, 100095, DOI 10.1016/j.xgen.2022.100095 | 31 lignées, 1 172 composés | Brut non librement établi | Criblage, matrice par lignée non établie | n = 31 < 40. |
| Nicholson et al. 2024 / Feizi et al. 2025 | §8.78 du projet | 95 PDO / ~120 PDO | Non | IC50 5 agents / criblage, sans matrice PDO × médicament dans les suppléments inspectés (§8.78) | Pas de matrice ligne à ligne liée. |
| COMPASS / PanCuRx | Aung et al. 2018, DOI 10.1158/1078-0432.CCR-17-2994 ; EGA EGAS00001002543 (page vérifiée : 18 jeux, EGAD00001006081, 195 RNA-seq, RECIST 157, mFOLFIRINOX et gemcitabine/nab-paclitaxel) | 195 patients | Non : EGA accès restreint, demande et accord requis | Oui, RECIST clinique | Le plus proche cliniquement, mais accès contrôlé : hors budget zéro sans demande. |
| Puleo et al. 2018 | *Gastroenterology* 155, 1999–2013.e3, DOI 10.1053/j.gastro.2018.08.033 ; ArrayExpress E-MTAB-6134 | 309 réséqués FFPE, microarray U219 | CEL bruts libres (BioStudies vérifié), pas de matrice traitée jointe à une réponse | Non : bénéfice adjuvant analysé dans des articles secondaires, aucune réponse drogue mesurée par échantillon dans le dépôt | Pas de réponse mesurée jointe. |
| Lignées GDSC/CTRP/PRISM/DepMap | GDSC2 et PRISM déjà utilisés (provenances du projet) ; CTRP v2 via CTD² | Pancréas : GDSC2 31, PRISM 33, CTRP gemcitabine 30 lignées | Oui (CCLE/DepMap) | Oui, IC50/AUC gemcitabine | n < 40 et recouvrement DepMap/GDSC/PRISM déjà utilisés. |
| NCI PDMR | cBioPortal `pancan_pdmr_2025` (API vérifiée : 6 272 échantillons) | PDX/PDOrg pan-cancer | Non dans cBioPortal : 0 échantillon mRNA, aucun attribut de réponse drogue | Non dans le portail | Pas d'expression ni de réponse jointe libre. |
| Petits jeux | Farshadi 2021 GSE169321 (10 PDO) ; Schuth 2022, DOI 10.1186/s13046-022-02519-7 (scRNA 3 paires, EGA EGAS00001006661) ; EUS-FNA 15 PDO, DOI 10.1038/s41598-025-09395-z | 10–15 | Partielle | Gemcitabine/FOLFIRINOX selon le jeu | n très inférieur à 40. |
| **PRINCE (retenu)** | Padrón et al. 2022, *Nat. Med.* 28, 1167–1177, DOI 10.1038/s41591-022-01829-9, NCT03214250 ; cBioPortal iAtlas `paad_iatlas_prince_2022`, API publique sans compte | 74 patients, 93 échantillons | Oui : profil `rna_seq_mrna`, log2 comptes normalisés upper-quartile, 93 échantillons | Oui : `RESPONDER` patient, `RESPONSE` échantillon, RECIST v1.1, régime gemcitabine/nab-paclitaxel + nivolumab et/ou sotigalimab | Indépendant des jeux utilisés ; limite majeure nommée : réponse clinique au régime combiné avec immunothérapie, aucun bras chimiothérapie seule, biopsies métastatiques bulk. |

Ce qu'il faudrait pour le test ex vivo idéal, absent aujourd'hui en
libre : une biobanque PDO indépendante d'au moins 40 lignées avec,
dans le même dépôt librement téléchargeable et jointes par
identifiant, une matrice d'expression traitée (TPM/FPKM/log) et une
matrice AUC/IC50 gemcitabine (et idéalement nab-paclitaxel,
FOLFIRINOX/composants) par lignée, plus KRAS/MTAP par lignée.
Li et al. 2025 a presque tout sauf l'expression libre ; une
libération traitée de HRA007290/OEP004966, ou un accès COMPASS
accordé, rendrait le test possible sans changer le protocole de
fond.

## 8.112.3 Jeu retenu, construction aveugle et portes

PRINCE, harmonisé CRI iAtlas dans cBioPortal
(`paad_iatlas_prince_2022`, API publique sans compte, URLs exactes
dans `PROVENANCE_8112.md`) : 74 patients, 93 échantillons,
expression log2 de comptes normalisés upper-quartile telle que
déposée, aucune re-normalisation. Un échantillon par patient
(premier `sampleId` lexicographique, règle gelée), flux = les
12 marqueurs du projet dans l'ordre gelé (PGC, REG4, CLDN18,
MUC17, MUCL3 pour le flux DPCR1/MUCL3, CR2, KRT20, MUC2, GSTM1,
CEACAM5, CLCA1, MUC16), contrôle = expression KRAS, jamais flux,
lignes triées par KRAS croissant, `step` = rang 0–73. Portes du
protocole toutes passées : n = 74 ≥ 40, 12/12 flux présents et de
variance > 0, KRAS complet (10,7593–13,8351 en log2 UQ), 0 NaN.
La réponse n'a été téléchargée et jointe qu'après les runs, par le
script d'extraction. Indépendance : PRINCE ne recoupe aucun des
jeux déjà utilisés listés au protocole ; c'est une cohorte
d'essai américaine métastatique, distincte de TCGA/ICGC/CPTAC et
des GEO du projet.

## 8.112.4 Runs et batterie complète

12 runs v6.2 mode fast, commande identique aux lots précédents,
réel mesuré 2 min 33 s, lot de nuls en `systemd-run`
(`v62-8112-prince`), 12/12 exit 0, aucun dossier écrasé.

| Run | maxsep | MC | Écart réel − nul |
|---|---|---|---|
| Réel | 0,7134 | 0,4028 | — |
| nul s9811 | 0,1797 | 0,3259 | +0,5338 |
| nul s9812 | 0,1769 | 0,3263 | +0,5366 |
| nul s9813 | 0,3259 | 0,3484 | +0,3875 |
| nul s9814 | 0,2035 | 0,3310 | +0,5100 |
| nul s9815 | 0,2288 | 0,3327 | +0,4846 |
| nul s9816 | 0,1555 | 0,3235 | +0,5580 |
| nul s9817 | 0,2179 | 0,3326 | +0,4955 |
| nul s9818 | 0,2246 | 0,3324 | +0,4889 |
| nul s9819 | 0,2364 | 0,3324 | +0,4771 |
| nul s9820 | 0,2075 | 0,3311 | +0,5059 |
| nul s42 (hors distribution) | 0,3015 | — | +0,4120 |

Nuls frais : min 0,1555, médiane 0,2127, p95 0,2856, max 0,3259 ;
d contre médiane +0,5007, d contre p95 +0,4279, d_min +0,3875,
100 % (10/10) sous le plancher 0,07, rang 11/11 : compagnon
structure SOLIDE (règle §8.93 §4). MC secondaire : réel 0,4028
(s_norm 0,3423, stabilité 0,9913, robustesse ~0, sharpness
0,0135) contre médiane des nuls 0,3317, p95 0,3413 ; MC n'est
jamais lu seul et ne décide rien ici. Seuil réel : step 22,22,
soit entre les rangs 22 et 23, KRAS 11,8492 et 11,8740 en log2 UQ
(traduction post-hoc dans le harnais, aucun retour dans un
paramètre).

Batterie du run réel, rapportée complète : 29 estimateurs calculés
(BoxCounting, CorrelationD2, DANCo, DFA, Fisher,
GrassbergerProcaccia, Higuchi, Hurst, Hurst2mH, InformationD1,
Katz, KolmogorovLZ, LevinaBickel, LocalPCA, Lyapunov, MFA,
MultifractalDeltaAlpha, PCAIntrinsic, PermutationEntropy,
PersistentHomology, Petrosian, SampleEn, Sevcik, SingularityFmax,
SpectralBeta, SpectralDimension, TwoNN, VisibilityGraph) ;
Q1–Q6 présents (clés Q1_Calme_vs_Chaos, Q2_Tension_Seuil,
Q3_Agressivite, Q4_Persistence, Q5_Actif_Receptif,
Q6_Actif_Receptif_Echelle, signatures de tête MUC2_CorrelationD2,
PGC_InformationD1, MUC16_Higuchi, REG4_KolmogorovLZ) ; 4 tests de
bruit terminés sur les 29 trajectoires (statut completed,
diagnostic « Scores proxy complets indisponibles », 0 score
complet : limite nommée, pas un succès) ; consensus CSD completed,
310 estimateurs calculés, 122 signatures ; cascade F1/F2 :
T−2 = 0,00, T−1 (F1 pré-inflexion) = 17,25, T0 Monte Carlo =
25,21, T+1 (F1 post-décélération) = 30,52, T+2 (F2
post-attracteur) = 52,24 en unités step, vélocité F1 max 0,5055,
courbure F2 max 0,1359 ; L7a cohérence UP (confiance globale
0,3467, vote interne, ne prouve rien) ; L7b robustesse FRAGILE en
mode light (check stabilité walk-forward FAIL, t0_std 19,92 ;
horizon et cohérence PASS) ; falsification : non-linéarité non
significative contre le cadre nul spectral (delta_vs_null 0,2835
sous le seuil 0,5) ; Delta = 1,5067, régime dominant criticality,
D_vec = [1,4933, 2,2391, 3,0000, 2,5227]. Spearman flux contre
KRAS (descriptif, ordre du CSV) : CEACAM5 +0,569, KRT20 +0,559,
MUC16 +0,553, MUC17 +0,363, MUC2 +0,359, CLDN18 +0,303,
MUCL3 +0,269, PGC +0,202, REG4 +0,145, CLCA1 +0,072,
GSTM1 −0,044, CR2 −0,199.

## 8.112.5 Test principal de réponse et secondaires

Porte réponse passée : `RESPONDER` codé pour 66/74 patients
(valeurs brutes distinctes « True », « False », « None » ;
31 répondeurs, 35 non-répondeurs, 8 manquants nommés), partage
interprétable (23 sous le seuil, 51 au-dessus ; codés 23 et 43).
Principal : p_bas = 11/23 = 0,478, p_haut = 20/43 = 0,465,
Δp = −0,0131, p_perm bilatéral = 1,000 (10 000 permutations,
graine 8112). **Échec du critère gelé** (p < 0,05 et |Δp| ≥ 0,20
exigés). Le signe négatif minuscule n'est pas interprété.

Secondaires pré-enregistrés, descriptifs, sans pouvoir de
renverser le verdict : (1) `RESPONSE` ordinal de l'échantillon
retenu (Partial Response / Stable Disease / Progressive Disease,
aucun Complete Response, n = 66) : différence de moyennes
−0,225, p_perm = 0,302 (graine 8113). (2) Permutation stratifiée
par `ICI_RX` : Δp inchangé −0,0131, p_perm = 1,000 (graine 8114 ;
strates telles que déposées : Nivolumab n = 44, « None Ici Rx »
n = 22 ; le sotigalimab n'apparaît pas dans ce champ, limite du
dépôt nommée). (3) Spearman contre `RESPONDER` : KRAS rho =
−0,071, p = 0,572 ; flux : PGC rho = −0,280, p = 0,023, q_BH =
0,274, aucun flux sous q < 0,05 après correction (les 11 autres
|rho| ≤ 0,194, q_BH ≥ 0,387). (4) PFS médianes (n = 73, censure
ignorée) : 9,03 mois sous le seuil contre 5,59 au-dessus,
différence −3,44 mois, p_perm = 0,025 (graine 8115). Ce
secondaire PFS, descriptif et sans censure, ne transforme pas
l'échec principal en succès ; il dit seulement que le partage
n'est pas neutre sur tout, et qu'un protocole futur sur la survie
devrait être gelé pour lui-même, avec censure, avant d'être lu.

## 8.112.6 Limites et ce qui manque

La réponse testée est clinique, au régime combiné
gemcitabine/nab-paclitaxel + immunothérapie, sans bras
chimiothérapie seule : même un succès n'aurait pas isolé la
gemcitabine, et l'échec ne dit rien d'une sensibilité ex vivo.
Biopsies bulk métastatiques : stroma et immunité mélangés au
signal, marqueurs d'origine gastrique/intestinale lus dans un
contexte métastatique, site de biopsie non utilisé (aucun
sous-groupe ajouté après le gel). Définition exacte du champ
`RESPONDER` iAtlas non documentée dans les métadonnées lues ;
codage gelé appliqué tel quel. n = 66 codés : un effet modéré
(|Δp| ~ 0,20) aurait pu passer sous le seuil de permutation, mais
l'effet observé est quasi nul (−0,013), pas un effet manqué de
peu. Le test ex vivo idéal reste impossible en libre aujourd'hui
(§8.112.2) : il faudrait une biobanque PDO indépendante ≥ 40
lignées avec expression traitée et AUC gemcitabine jointes par
identifiant dans un dépôt libre, ou l'ouverture traitée de
HRA007290/OEP004966 (Li et al. 2025), ou un accès COMPASS accordé.
Aucun retour d'un résultat dans un paramètre ; aucun autre seuil,
aucune autre drogue, aucun sous-groupe ajouté après coup.
Provenance complète, URLs exactes et SHA-256 :
`PROVENANCE_8112.md`. Aucune fusion, aucun PDF, aucune poussée,
aucune Release : parent.

— Fin de la §8.112. —
