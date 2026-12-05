# PROVENANCE_8114 — Axe MTAP/PRMT5 en profondeur (5 décembre 2026)

## Mandat et protocole

- Go Zackary 5 déc. 2026 13 h 26 (« Fait tout cela »), piste proposée
  après l'échec thérapeutique §8.112.
- Protocole gelé avant exécution : `PROTOCOL_8114_mtap_prmt5.md`,
  SHA-256 `903539543b2fea25…` (préfixe ; hachage complet recalculable
  sur le fichier tenu). Critères T1–T4 écrits d'avance dans le
  protocole ; aucun seuil choisi après coup.
- Inventaire préalable du livre blanc (32 149 lignes au jour de
  l'inventaire ; MTAP 386 lignes, PRMT5 158, union 443) : sections
  §8.22, §8.26, §8.28, §8.29, §8.33, §8.36, §8.38, §8.40, §8.43,
  §8.46, §8.50, §8.63, §8.73, §8.80, §8.84, §8.89, §8.90, §8.92,
  §8.107. Aucun test antérieur refait comme verdict.

## Données (toutes tenues, aucun téléchargement)

| Donnée | Fichier | Nature des lignes | SHA-256 (préfixe) |
|---|---|---|---|
| DepMap 24Q4 Chronos | `data/CRISPRGeneEffect.csv` | 1 178 modèles × 17 916 gènes, scores Chronos mesurés | voir MANIFEST dépôt |
| DepMap 24Q4 CN | `data/OmicsCNGene.csv` | CN relatif continu par modèle × gène | voir MANIFEST dépôt |
| DepMap modèles | `data/Model.csv` | métadonnées modèles, OncotreeLineage | `b7a0c1385e6cef30…` |
| TCGA GISTIC MTAP | `mtap_gistic_status.csv` | 177 tumeurs, GISTIC discret MTAP/CDKN2A | `b54cb94ff6aaba67…` |
| TCGA clinique | `data_clinical_patient.txt` | survie globale mois + statut, âge, stade | `0c2742688e59bb91…` |
| PRISM primaire 24Q2 | `data/Repurposing_Public_24Q2_Extended_Primary_Data_Matrix.csv` + liste composés | log-fold-change viabilité, dose unique 2,5 µM | liste `7e78f5901c1a97d2…` |
| GDSC2 | `data/GDSC2_fitted_dose_response_27Oct23.xlsx` | LN_IC50 / AUC par médicament × lignée | voir MANIFEST dépôt |

Source DepMap : figshare 27993248 (24Q4), comme §8.28. TCGA :
Firehose/GISTIC tenus depuis les lots antérieurs, provenances dans
les sections citées. Écrans : provenances §8.40b.

## Code et sorties

- `run_8114.py` SHA `fc5ff8ca959c335f…` — T1 scan (Mann-Whitney par
  gène, FDR BH), T2 survie, T3 écrans, T4 bins. Lancé via
  systemd-run (unité run-8114), log `run_8114.log`.
- `fix_8114_t2.py` SHA `8e975d4cae217f7c…` — correction T2 : dans
  `run_8114.py`, `os_months`/`age` étaient lus en chaînes,
  comparaisons lexicographiques → médianes KM (3,8/43,8 mois) et
  log-rank (p = 0,419) faux ; le Cox convertissait en float, HR
  quasi juste. Valeurs corrigées : médianes 15,9/22,5 mois,
  log-rank p = 0,025, Cox univarié HR 1,68 p = 0,027, ajusté
  HR 1,78 p = 0,015, n = 177 (une tumeur récupérée par conversion
  numérique). Anciennes valeurs conservées dans
  `extraction_8114.json` sous `t2_avant_correction_types`.
- `verify_8114_independent.py` SHA `4a776afcba8fd3d8…` — chemin de
  code distinct : rang/p PRMT5 T1a/T1b écart 0, T4 bin < 0,25
  écart 0, KM/log-rank recalculés (c'est lui qui a révélé l'erreur
  T2 ci-dessus).
- Sorties : `extraction_8114.json` SHA `658547bf91d83aa2…`,
  `scan_8114_t1a_pancreas.csv` SHA `7c5119105d4b6772…`,
  `scan_8114_t1b_pancancer.csv` SHA `d0f8efc0c65b9744…`
  (17 916 lignes chacun + en-tête).

## Veille web T5 (5 déc. 2026)

Recherche publique uniquement, URLs complètes dans la section
§8.114.7 avec dates de source. ClinicalTrials.gov bloqué en
lecture directe (reCAPTCHA, vérifié 5 déc. 2026) : absence de NCT
= absence dans les sources indexées, nommée comme limite.

## Ce qui manque, nommé

Expression DepMap des lignées (non tenue, téléchargeable) ;
réplication DepMap > 24Q4 ; consolidation 200 nuls série MTAP ;
matrice combinaison PRMT5i × RASi publique (aucune trouvée) ;
vopimetostat dans aucun écran tenu ; accès direct
ClinicalTrials.gov ; sous-type Bailey non inclus dans le Cox gelé
T2 ; traitement des patients TCGA inconnu.
