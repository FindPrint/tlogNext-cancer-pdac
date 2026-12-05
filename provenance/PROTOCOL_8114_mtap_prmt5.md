# PROTOCOL_8114 — Axe MTAP/PRMT5 en profondeur (gelé avant exécution)

Date de gel : 5 décembre 2026, ~13 h 35 (heure de Montréal).
Go : Zackary, 5 déc. 2026 13 h 26, « Fait tout cela ».
Règle : aucun résultat ci-dessous n'a été vu avant ce gel. Les tests
déjà faits (§8.26–§8.50, inventaire §8.114.1) ne sont pas refaits ;
chaque test ci-dessous apporte une mesure nouvelle.

## Données tenues (provenance dans PROVENANCE_8114.md)

- DepMap 24Q4 : `data/CRISPRGeneEffect.csv` (Chronos),
  `data/OmicsCNGene.csv` (CN continu), `data/Model.csv`.
- TCGA PAAD : `mtap_gistic_status.csv` (177 tumeurs, GISTIC MTAP),
  `data_clinical_patient.txt` (survie).
- Écrans : PRISM primaire 24Q2, GDSC2 (fichiers tenus, §8.40b).

## Définitions gelées

- MTAP-délété (lignées) : CN continu MTAP < 0,5 (comme §8.28).
  MTAP-intact : CN ≥ 0,5.
- Pancréas : modèles DepMap dont le tissu primaire est pancréas
  (même définition qu'au §8.28, via Model.csv).
- MTAP-délété (TCGA) : GISTIC = −2. Reste : GISTIC > −2.
- FDR : Benjamini-Hochberg par famille de tests déclarée.
- Aucun seuil choisi après coup ; les effectifs réels seront nommés.

## T1 — Scan CRISPR génome entier par statut MTAP (nouveau)

Question : PRMT5 est-il le hit n°1 de la dépendance différentielle
MTAP-délété vs intact, et quoi d'autre ?
- T1a pancréas : pour chaque gène Chronos, Mann-Whitney bilatéral
  délétées vs intactes, diff de moyennes, FDR BH sur tous les gènes
  testés (≥ 10 lignées par groupe avec valeur non NaN).
- T1b pan-cancer : même test sur tous les modèles, FDR BH ; puis
  lecture ajustée tissu pour les 20 premiers hits (diff moyenne
  intra-tissu pondérée, tissus avec ≥ 3 délétées et ≥ 3 intactes).
Critère écrit : PRMT5 « hit de tête » si rang ≤ 10 en T1a ou T1b
par p croissant ET FDR < 0,05. Sinon verdict « pas le hit de tête »,
rang exact nommé. Les voisins 9p21 (CDKN2A, CDKN2B, MTAP lui-même)
sont rapportés nommément quel que soit leur rang.

## T2 — Survie × délétion MTAP, TCGA (nouveau, jamais croisé)

Question pronostique (analyse, pas prédiction) : la délétion MTAP
−2 est-elle associée à la survie globale ?
- Kaplan-Meier descriptif (médianes), log-rank.
- Cox univarié MTAP −2 vs reste ; Cox ajusté âge + stade (groupé
  I/II vs III/IV, cas complets nommés).
Critère : association retenue si p < 0,05 au log-rank ET au Cox
ajusté, même sens. Sinon « pas d'association démontrée ».

## T3 — Inhibiteurs PRMT5 dans les écrans, pan-cancer (nouveau :
§8.40 ne testait que le pancréas)

Question : à puissance ×~15, les inhibiteurs PRMT5 présents dans
PRISM primaire / GDSC2 séparent-ils MTAP-délétées vs intactes ?
- Composés PRMT5 nommés d'avance : EPZ015666, GSK3326595,
  JNJ-64619178, HLCL-61 (PRISM), GSK591 (GDSC2). Vopimetostat absent
  des écrans (nommé). Aucun autre composé testé dans T3.
- Mann-Whitney bilatéral par composé, diff de moyennes, FDR BH sur
  les 5 tests. Lecture ajustée tissu comme T1b.
Critère : séparation retenue si FDR < 0,05 et diff dans le sens
« délétées plus sensibles » (valeur plus basse). Sinon négatif nommé.

## T4 — Dose-réponse CN → dépendance PRMT5 (nouveau en bins)

Question : le seuil fonctionnel est-il la délétion profonde seule ?
- Bins CN MTAP gelés : < 0,25 ; [0,25 ; 0,5) ; [0,5 ; 1,0) ;
  [1,0 ; 1,5) ; ≥ 1,5. Pan-cancer et pancréas séparément.
- Moyenne/médiane Chronos PRMT5 par bin, effectifs ; Spearman
  CN~PRMT5 déjà connu (§8.28) non refait comme verdict.
Critère descriptif gelé : « marche au seuil profond » si le bin
< 0,25 est ≥ 0,1 Chronos sous chacun des bins ≥ 0,5 et si les bins
[0,5 ; 1,0) et [1,0 ; 1,5) diffèrent de < 0,1. Sinon « gradient »
ou « autre forme », chiffres à l'appui.

## T5 — Veille vopimetostat (faite le 5 déc. 2026, §8.114)

Sources web datées, URLs complètes ; limite ClinicalTrials.gov
reCAPTCHA nommée. Aucun critère statistique.

## Ce qui n'est pas fait, nommé

- Pas de re-test de la réponse thérapeutique (§8.112 a répondu).
- Pas de consolidation 200 nuls de la série MTAP dans ce lot
  (piste séparée, nommée).
- Pas d'expression DepMap téléchargée dans ce lot (nommé).
- MAT2A, Chen drogue × MTAP, série par allèle : fermés, non rouverts.

## Extraction et vérification

Script unique `run_8114.py` → `extraction_8114.json` ; vérification
indépendante `verify_8114_independent.py` relisant les données brutes
par un chemin de code distinct, écart 0 exigé sur les nombres clés.
