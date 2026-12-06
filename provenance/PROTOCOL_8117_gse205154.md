# PROTOCOLE GELÉ §8.117 — Vingtième paire : GSE205154 (12 flux v4, MUCL3 ex-DPCR1)

Date de gel : 5 décembre 2026, ~19h00 EST (Montréal), AVANT toute
construction de CSV de flux et avant tout run §8.117. Go de Zackary
5 déc. 2026 18h57 : « Fait tout cela » (20e paire + synthèse §8.118).
Aucun paramètre ne change après les résultats. Livre blanc non édité
ici ; section autonome + provenance dans `~/workspace/runs/pdac-v6/` ;
YAML navigateur, fusion/PDF/Release par le parent.
Pipeline v6.2 `~/workspace/runs/biophysique-hp35/universal_v6.2.0_cohen.py`
SHA-256 `f07567c48a5625060c6c4dd7dbed3dd2df915b5c24c91ed6e8a4b735e5ec3abf`
(re-vérifié avant ce gel, jamais modifié).
Builder nuls gelé `build_null_894.py` SHA-256
`298a7791b3c91cd4f9f4d49a077d0ffc5ed686fa43124be3168b2195fa3ce683`
(`--control` obligatoire, permutation de lignes entières).
`tlogNext-pdac-phase2`, `universal-log-research`, Kaggle : jamais touchés.
Registre avant lot : 8 SOLIDES / 19 paires jugées à 200 nuls.

## 0. Cohorte — établie au criblage §8.115, aucune association lue

GSE205154 était le repli nommé du criblage §8.115
(`criblage_8115/RAPPORT_criblage_8115.md`) : portes (a)–(e) passées
par fichiers réels, écartée alors par la hiérarchie gelée
(whole-transcriptome > effectif) au profit de GSE181273. Aucune
corrélation, aucun ρ, aucun maxsep lu pour GSE205154 avant ce gel ;
seuls métadonnées, présence des gènes et comptages de manquantes
(criblage §8.115, re-vérifiés 5 déc. avant ce gel : SHA des deux
fichiers conformes, croisement caractéristiques ci-dessous).

- Source : NCBI GEO GSE205154, « Bulk RNA-Seq gene expression data
  for 289 primary and metastatic pancreatic ductal adenocarcinoma
  (PDAC) tumor samples from FFPE blocks », OHSU Portland (contact
  Rosalie C. Sears), soumise 31 mai 2022, publique 30 sept. 2024,
  PMID 39789181, plateforme GPL20301, sous-série de GSE281129.
  URL : https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE205154
- (a) 289 échantillons ; `tumor type: Primary` = 218, tous
  `tissue: Pancreas` (croisement vérifié : 218 Primary/Pancreas ;
  71 Met exclues, dont 1 Met/Pancreas). Régions tumorales grattées
  (scraped tumor, > 20 % selon criblage). 218 ≥ 40. PASSE.
- (b) Matrice déposée `GSE205154_Gene_Level_TPM_Estimates.txt.gz`
  SHA-256 `686582f0c00467de844d9ee93356e192da2c03c047f804f2b9d5270c4b62f152`,
  60 554 lignes × 289 échantillons (+5 colonnes annotation :
  ID, ensembl_gene_id, hgnc_symbol, gene_biotype, gene_name).
  12/12 symboles HGNC v4 (MUCL3 pour DPCR1, remappage HGNC:21666
  vérifié §8.109), 1 ligne chacun, 0 manquante sur les 218,
  cas complets 218/218 (criblage ; re-vérifié à la construction,
  arrêt si écart). PASSE.
- (c) KRAS présent. Axe, jamais colonne. PASSE.
- (d) OHSU Portland ≠ centres des cohortes tenues ; aucun
  recouvrement déclaré. Même standard que §8.102/§8.109/§8.115.
  Limite nommée : unicité patient non démontrable (titres ST-
  uniques, pas d'ID patient). PASSE au standard du projet.
- (e) Matrice traitée libre sur GEO FTP. PASSE.
- Nature des valeurs : TPM estimé (kallisto/tximport), FFPE,
  **capture d'exome xGEN** (extraction/séquençage Tempus, revue
  pathologique OHSU + Tempus), prises telles que déposées, sans
  re-transformation, sans échelle, sans imputation.
- Limite nommée : primaires sélectionnées sur devenir métastatique
  (foie vs poumon) — cohorte enrichie, pas populationnelle.

## 0.1 Question nommée d'avance (hypothèse, pas conclusion)

La nature capture exome change-t-elle le verdict par rapport aux
paires whole-transcriptome ? Hypothèse écrite avant runs : si la
capture dégrade le signal de structure (gènes hors capture appauvris,
bruit FFPE), le verdict §8.117 sera plus faible que la médiane des
paires whole-transcriptome à effectif comparable ; si le signal est
robuste à la nature de mesure, GSE205154 (n=218, plus gros effectif
jamais testé) peut atteindre SOLIDE. Les deux issues sont
informatives ; aucune n'est importée comme conclusion. La lecture
comparative se fera en §8.118 (synthèse), pas par ajustement ici.

## 1. Construction du CSV

- Colonnes : `step` + PGC, REG4, CLDN18, MUC17, MUCL3, CR2, KRT20,
  MUC2, GSTM1, CEACAM5, CLCA1, MUC16 (ordre v4).
- Lignes : 218 primaires ordonnées par KRAS croissant, `step`
  0..217, tri stable. KRAS jamais colonne.
- Sélection par métadonnées série : `tumor type: Primary` ET
  `tissue: Pancreas` (218 attendus). Colonnes matrice = titres
  échantillons (ensemble égal vérifié ; ordre matrice ≠ ordre série,
  appariement par titre).
- Gènes par `hgnc_symbol` exact, unicité exigée (1 ligne chacun).
- Constructeur `build_fluxes_8117_gse205154.py` : vérifie SHA
  matrice + série, portes, écrit `pdac_8117_gse205154_fluxes.csv`
  + rapport JSON. Arrêt si porte échouée, aucun run.

## 2. Runs — porte 10 nuls, puis consolidation 200 (inconditionnelle)

Même justification gelée qu'en §8.115 : verdict à 10 nuls instable
dans les deux sens (§8.101, §8.105) ; registre jugé à 200 ;
consolidation lancée quel que soit le verdict de porte.

- Porte locale : réel + 10 nuls frais graines 12001–12010 + nul s42
  (A2 classique, hors distribution). Graines nouvelles sans
  recouvrement (dernières 11801–11987 §8.116 ; §8.118 sans graines).
- Consolidation : 190 nuls frais graines 12011–12200 ; GitHub
  Actions blocs 0–17 (12011–12190, 180 runs), ancre locale
  (12191–12200, 10 runs). Distribution finale = 10 + 190 = 200.
  Workflow YAML préparé ici, poussé/déclenché par le parent
  (navigateur) ; flux CSV poussé par connecteur, SHA vérifié runner.
- Commande : `python3 /home/hatch/workspace/runs/biophysique-hp35/universal_v6.2.0_cohen.py --input <csv> --mode fast --output <dossier>`.
  Nuls : `build_null_894.py --real <csv> --seed <graine> --control step --out <csv nul>`.
- n=218 : run plus long qu'à n=61/79 ; timeout workflow 180 min/job.
- Dossiers jamais écrasés, lanceur reprenable, systemd-run chemins
  absolus /home/hatch. Exit 0 exigé. Intégrité nuls vérifiée :
  contrôle inchangé, même multiset de lignes, 0 NaN, même forme.

## 3. Extraction et règle de verdict gelée (§8.93 §4)

- maxsep = `run_pipeline.threshold_metadata.threshold_optimization.best_config.metrics.max_separation`.
  MC secondaire = 0,3·s_norm + 0,3·stability + 0,2·robustness +
  0,2·sharpness. MC jamais seul, batterie complète rapportée
  (29 estimateurs, Q1–Q6, 4 tests de bruit, F1/F2 avant/après,
  L7a/L7b, falsification, Delta).
- Plancher 0,07. SOLIDE si réel > p95 ET ≥95 % sous le plancher ;
  FRAGILE si réel > médiane mais ≤ p95, ou 50–95 % ; NON si
  réel ≤ médiane ou <50 %. Percentile linéaire numpy. Porte rang
  /11, registre rang /201.
- s42 séparé (A2 classique), ne décide pas. Tests directs
  (Spearman flux vs KRAS, Δρ médian, positifs) ne décident pas.
- Extraction indépendante vérifiée écart 0 exigée avant verdict.
- Analyse uniquement, jamais prédiction, aucune affirmation
  clinique. Contrôle jamais flux analysé ; pipeline aveugle T/Tc.

## 4. Livrables

- `section_8.117_gse205154.md` (### 8.117 …, ## 8.117.N,
  — Fin de la §8.117. —), verdict d'abord, tables de nuls.
- `PROVENANCE_8117.md`, `extraction_8117.json`, table des nuls CSV.
- Aucune fusion/PDF/Release dans ce chantier.

## 5. Arrêt

Porte échouée à la construction, SHA ≠ gel, exit ≠ 0 non résolu,
chevauchement déclaré découvert : arrêt, rapport honnête.
