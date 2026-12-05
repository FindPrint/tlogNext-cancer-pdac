# PROTOCOLE GELÉ §8.115 — Dix-neuvième paire : GSE181273 (12 flux v4, MUCL3 ex-DPCR1)

Date de gel : 5 décembre 2026, ~16h55 EST (Montréal), AVANT toute
construction de CSV de flux et avant tout run. Go de Zackary
5 déc. 2026 16h46 : « Fait tout cela » (19e paire + consolidation
MTAP). Aucun paramètre ne change après les résultats. Le livre
blanc N'EST PAS édité dans ce chantier ; section autonome
`section_8.115_gse181273.md` + `PROVENANCE_8115.md` dans
`~/workspace/runs/pdac-v6/` ; fusion/PDF/poussées finales/Release
par le parent.
Pipeline : `~/workspace/runs/biophysique-hp35/universal_v6.2.0_cohen.py`,
SHA-256 `f07567c48a5625060c6c4dd7dbed3dd2df915b5c24c91ed6e8a4b735e5ec3abf`
(vérifié 5 déc. 2026 avant ce gel ; jamais modifié ; re-vérifié
avant/après le lot).
Builder de nuls gelé : `~/workspace/runs/pdac-v6/nulls_lot_next/scripts/build_null_894.py`,
SHA-256 `298a7791b3c91cd4f9f4d49a077d0ffc5ed686fa43124be3168b2195fa3ce683`
(`--control` obligatoire, permutation de lignes entières).
`tlogNext-pdac-phase2`, `universal-log-research`, Kaggle : jamais touchés.

## 0. Criblage — aucune association lue avant ce gel

Aucune corrélation, aucun ρ, aucun maxsep lu pour aucune candidate
avant ce gel. Seuls lus : titres, résumés, effectifs, plateformes,
caractéristiques, listes de fichiers, présence/absence des gènes,
comptages de manquantes, nature des valeurs (métadonnées).
Rapport complet : `criblage_8115/RAPPORT_criblage_8115.md`.

Portes gelées (reprises §8.109 §0.1) : (a) n ≥ 40 tumeurs PDAC
primaires bulk (pas spatial/sc/lignées/PDX/organoïdes/plasma/
cellules triées) ; (b) 12/12 gènes v4 (PGC, REG4, CLDN18, MUC17,
DPCR1→MUCL3 si remappage HGNC vérifié, CR2, KRT20, MUC2, GSTM1,
CEACAM5, CLCA1, MUC16), cas complets ≥ 40, aucune imputation ;
(c) KRAS présent ; (d) aucun chevauchement patients avec cohortes
tenues (TCGA, ICGC PACA-AU, GSE71729, GSE62452, GSE57495,
GSE60979, GSE79668, GSE21501, GSE131050, GSE194249, GSE184585,
GSE313117, GSE310252, DepMap, PRINCE) ; (e) matrice traitée
libre téléchargeable. Hiérarchie de choix (§8.109) : tumeurs
primaires bulk whole-transcriptome d'abord, puis effectif ;
FFPE/capture = replis documentés.

Résultats du criblage (5 déc. 2026) :
- GEO nouveau depuis 4 déc. : 1 série, GSE358234 (spatial IPMN),
  écartée (a).
- Listes §8.109 revérifiées (637 séries, 111 à n≥40) : 4 bulk
  plausibles non examinées passées aux portes par fichiers réels,
  toutes écartées — GSE224564 (d) prouvée (62 IDs patients
  partagés avec GSE62452 tenue) ; GSE310957 (d) non établie (même
  PI/tissuthèque UNC que GSE71729/GSE131050/GSE313117 tenues) ;
  GSE36924 (d) = ICGC PACA-AU tenue ; GSE102238 (b) non
  vérifiable (aucune annotation sonde→gène déposée).
- Trois replis §8.109 passent (a)–(e) par fichiers réels :
  GSE181273 (61 primaires stade I/II FFPE, whole-transcriptome
  total RNA SMARTer, TPM, 61/61 complets) ; GSE205154 (218
  primaires FFPE capture exome xGEN, 218/218) ; GSE293744 (40
  tumeurs FFPE capture SureSelectXT, comptes DESeq, 40/40).
- **Choix selon la hiérarchie gelée : GSE181273**, seul
  whole-transcriptome. Arbitrage nommé : la hiérarchie choisit la
  nature contre un effectif 3,6× plus grand (61 vs 218) ;
  GSE205154 reste repli documenté, non testé dans ce lot.

### 0.1 Cohorte retenue : GSE181273 — portes

- Source : NCBI GEO GSE181273, « The whole transcriptome RNA
  sequencing of tumor tissue samples from 61 pancreatic ductal
  adenocarcinoma patients », Wang P, Huang S, Fudan University,
  Shanghai. Soumise 1er août 2021, publique 3 août 2021, PMID
  34631279. URL : https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE181273
  Plateforme GPL11154 (Illumina HiSeq 2000). BioProject PRJNA751379.
- (a) 61 échantillons PDAC_FFPE_01..61, GSM5493952.., stade I/II,
  FFPE. « Réséqué » inféré du stade I/II, non écrit tel quel —
  limite nommée. Statut néoadjuvant absent des métadonnées —
  limite nommée. 61 ≥ 40. PASSE.
- (b) Matrice déposée `GSE181273_PDAC.TPM.rawdata.txt.gz`
  SHA-256 `c0d9bd67f9a76620f05ef140a89833f88b29fd70e4508735c599c8bf8e330894`,
  58 721 lignes × 61, identifiants Ensembl. 12/12 gènes v4
  (MUCL3 pour DPCR1, remappage HGNC:21666 vérifié §8.109),
  1 ligne chacun, 0 manquante, cas complets 61/61. PASSE.
- (c) KRAS présent, 0 manquante. Axe, jamais colonne. PASSE.
- (d) Fudan Shanghai ≠ centres des cohortes tenues ; aucun
  recouvrement déclaré. Même standard que §8.102/§8.109 (absence
  non prouvable patient par patient). PASSE au standard du projet.
- (e) Matrice traitée libre sur GEO FTP. PASSE.
- Nature des valeurs : TPM, ARN total FFPE (RNAstorm), SMARTer
  Stranded Total RNA-Seq Pico, STAR hg38, featureCounts
  GencodeV29. Prises telles que déposées, sans re-transformation,
  sans mise à l'échelle, sans imputation.

## 1. Construction du CSV

- Colonnes : `step` + PGC, REG4, CLDN18, MUC17, MUCL3, CR2,
  KRT20, MUC2, GSTM1, CEACAM5, CLCA1, MUC16 (ordre v4).
- Lignes : 61 tumeurs ordonnées par KRAS croissant, `step` 0..60,
  tri stable en cas d'égalité. KRAS jamais colonne.
- Mapping ENSG (HGNC vérifié §8.109) : PGC ENSG00000096088 ;
  REG4 ENSG00000134193 ; CLDN18 ENSG00000066405 ;
  MUC17 ENSG00000169876 ; MUCL3 ENSG00000168631 ;
  CR2 ENSG00000117322 ; KRT20 ENSG00000171431 ;
  MUC2 ENSG00000198788 ; GSTM1 ENSG00000134184 ;
  CEACAM5 ENSG00000105388 ; CLCA1 ENSG00000016490 ;
  MUC16 ENSG00000181143 ; KRAS ENSG00000133703.
- Constructeur `build_fluxes_8115_gse181273.py` : vérifie SHA
  matrice, unicité ENSG, portes, ordre des colonnes = titres
  matrice série, puis écrit `pdac_8115_gse181273_fluxes.csv`.
  Arrêt si porte échouée à la construction, aucun run.

## 2. Runs — porte 10 nuls, puis consolidation 200 (inconditionnelle)

Justification gelée : les renversements §8.101 (SOLIDE→FRAGILE)
et §8.105 (FRAGILE→SOLIDE) montrent que le verdict à 10 nuls est
instable dans les deux sens ; le registre juge à 200 nuls. La
consolidation est donc lancée quel que soit le verdict de porte
(pas d'arrêt conditionnel, pas de biais de sélection). Le verdict
de porte est rapporté tel quel, puis le verdict à 200 décide du
registre.

- Porte locale : réel + 10 nuls frais graines 11601–11610 + nul
  s42 (registre A2 classique, hors distribution). Graines sans
  recouvrement (dernières utilisées 11401–11600 §8.113).
- Consolidation : 190 nuls frais graines 11611–11800 ; GitHub
  Actions blocs 0–17 (11611–11790, 180 runs), ancre locale bloc
  18 (11791–11800, 10 runs). Distribution finale = porte 10 +
  190 = 200 nuls. Workflow YAML préparé par ce chantier, poussé
  et déclenché par le parent (navigateur) ; prérequis flux CSV
  poussé par connecteur, SHA vérifié sur le runner.
- Commande : `python3 /home/hatch/workspace/runs/biophysique-hp35/universal_v6.2.0_cohen.py --input <csv> --mode fast --output <dossier>`.
  Nuls : `build_null_894.py --real <csv> --seed <graine> --control step --out <csv nul>`.
- Dossiers jamais écrasés, lanceur reprenable (saute un run dont
  `master_results.json` existe), systemd-run chemins absolus.
  Exit 0 exigé ; échec rapporté tel quel.
- Intégrité nuls vérifiée : contrôle inchangé, même multiset de
  lignes, 0 NaN, même forme.

## 3. Extraction et règle de verdict gelée (§8.93 §4)

- maxsep = `run_pipeline.threshold_metadata.threshold_optimization.best_config.metrics.max_separation`.
  MC secondaire = 0,3·s_norm + 0,3·stability + 0,2·robustness +
  0,2·sharpness. MC jamais seul, batterie complète rapportée.
- Plancher 0,07. SOLIDE si réel > p95 des nuls ET ≥95 % sous le
  plancher ; FRAGILE si réel > médiane mais ≤ p95, ou 50–95 % ;
  NON si réel ≤ médiane ou <50 %. Percentile linéaire numpy.
  Appliquée à 10 nuls (porte, rang /11) puis à 200 (registre,
  rang /201).
- s42 rapporté séparément (A2 classique), ne décide pas.
- Tests directs (ne décident pas) : Spearman flux vs KRAS, Δρ
  médian, flux positifs.
- Compagnons : MC, seuil, stabilité, Delta, L7a, L7b,
  falsification, cascade F1/F2, Q1–Q6, 29 estimateurs, 4 tests
  de bruit. Non extractible = nommé, jamais inventé.
- Extraction indépendante vérifiée écart 0 exigée avant verdict.
- Analyse uniquement (« les données montrent »), jamais
  prédiction, aucune affirmation clinique. Contrôle jamais flux
  analysé ; pipeline aveugle à T/Tc.

## 4. Livrables

- `section_8.115_gse181273.md` (### 8.115 …, ## 8.115.N,
  — Fin de la §8.115. —), verdict d'abord, tables de nuls
  complètes (10 puis 200 ou état d'avancement nommé).
- `PROVENANCE_8115.md` : source/URL, nature des lignes,
  production des valeurs, SHA recalculés, ce qui manque.
- `extraction_8115.json`, table des nuls CSV.
- Aucune fusion/PDF/Release dans ce chantier.

## 5. Arrêt

Porte échouée à la construction, SHA matrice ≠ gel, exit ≠ 0 non
résolu, chevauchement déclaré découvert : arrêt, rapport honnête,
aucun verdict inventé.
