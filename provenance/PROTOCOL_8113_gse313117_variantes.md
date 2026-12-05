# PROTOCOLE GELÉ §8.113 — GSE313117, les deux variantes stratifiées (décision de Zackary, 5 déc. 2026 13h27 : « Les deux variantes »)

Date de gel : 5 décembre 2026, 13h28 EST (18h28 UTC), AVANT toute
construction de nul §8.113 et avant tout run §8.113. Les tailles de
strates (72/7 et 57/22) et l'accord inter-bras (81,0 %) sont connus
depuis §8.111 ; aucune association stratifiée n'existe ni n'a été
lue. Le réel ordinaire (0,4261, §8.105) est relu tel quel, sans run
réel nouveau. Aucun paramètre ne change après les résultats.
Formulation en analyse uniquement, jamais de prédiction ; aucun
jugement clinique. Pipeline aveugle : il ne voit ni T, ni Tc, ni les
strates ; le contrôle `step` n'est jamais un flux analysé.

Contexte : §8.111 a déclaré la paire INUTILISABLE au nul stratifié
gelé §8.106 (strate PurIST même bras Classical 72 / Basal-like 7 <
minimum 10, 0 run, graines 11201–11400 intactes). Deux variantes
étaient nommées, chacune exigeant un nouveau protocole avec go
explicite. Zackary a choisi LES DEUX le 5 déc. 2026 à 13h27. Les
deux verdicts seront rapportés tels quels, même s'ils divergent ;
aucun choix après coup entre variantes n'est permis, ni ici ni à la
fusion.

## 0. Question et provenance

Question, en deux lectures gelées d'avance : le SOLIDE ordinaire de
GSE313117 (réel maxsep 0,4261, p95 ordinaire 0,3470, 193/200 nuls
ordinaires sous le plancher, rang 201/201, §8.105) tient-il contre
un nul qui préserve la structure de sous-type PurIST, sous chacune
des deux variantes ci-dessous ?

Compte stratifié avant §8.113 (§8.106 + §8.111) : 5
SOLIDE-stratifié sur 6 paires testables au protocole gelé §8.106,
ICGC FRAGILE-stratifié ; GSE313117 7e paire SOLIDE ordinaire, non
testée en stratifié gelé (72/7). Lecture du compte après §8.113,
gelée ici : le compte §8.106 (5/6 testables, GSE313117 inutilisable
au gelé) reste la référence historique et n'est jamais réécrit ;
chaque variante produit sa propre lecture « 6/7 » ou « 5/7 » SOUS
SA VARIANTE NOMMÉE. Si les deux variantes divergent, le compte est
rapporté comme divergent (une lecture 6/7, une lecture 5/7), sans
moyenne ni choix. Aucune variante ne transforme §8.111 en test
réussi au protocole gelé.

Provenance (toutes valeurs re-vérifiées le 5 déc. 2026) :
- Pipeline v6.2 : `~/workspace/runs/biophysique-hp35/universal_v6.2.0_cohen.py`,
  SHA-256 `f07567c48a5625060c6c4dd7dbed3dd2df915b5c24c91ed6e8a4b735e5ec3abf`,
  jamais modifié ; SHA re-vérifié avant/après le lot. CLI
  `python3 <pipeline> --input <csv> --mode fast --output <dir>`.
  Score principal maxsep, MC secondaire, jamais seul : batterie
  complète rapportée (29 estimateurs, Q1–Q6, 4 tests de bruit,
  F1/F2 avant/après, L7a/L7b, falsification, Delta).
- CSV de flux tenu : `pdac_8102_gse313117_fluxes.csv`, SHA-256
  `6b83243f7ddf26ec2b206373b4f0afaa3808572e336079b4f0ceb0ea999224b7`,
  79 lignes × 13 colonnes (`step` 0..78 + 12 flux v4), ordre KRAS
  ascendant, contrôle `step`, KRAS jamais un flux (§8.102).
- Clinique GEO tenu : `data/GSE313117_deidentified_clinical_data_final.csv.gz`,
  SHA-256 `1c064fb4edff26b7e84643bdc77764b195d6fae08c6903442e445f1b721193f4`,
  URL exacte https://ftp.ncbi.nlm.nih.gov/geo/series/GSE313nnn/GSE313117/suppl/GSE313117_deidentified_clinical_data_final.csv.gz
  (série GSE313117, PMID 41422185, Lee et coll., NPJ Precision
  Oncology, 20 déc. 2025, DOI 10.1038/s41698-025-01228-6 ;
  provenance complète PROVENANCE_8111.md). Colonnes `PurIST_rnaseq`
  (Classical 72 / Basal-like 7) et `PurIST_tempus` (Classical 57 /
  Basal-like 22), 0 manquant, croisé 57/15/0/7, accord 64/79 =
  81,0 %.
- TPM tenu : `data/GSE313117_tpm_whole_transcriptome.csv.gz`,
  SHA-256 `28c946c4bfdf3fc23cd2fc787d3eb15d45e5bf093078e49cfd0171351d1a15b6`.
- Builder stratifié gelé : `nulls_lot_next/scripts/build_null_895_stratifie.py`,
  SHA-256 `d93eb2f69fe2bcdc492873ad20b8ae5864e66143c8c16e0f45b2155491e6aaf2`,
  `--control` + `--strata` obligatoires, minimum de strate 10 codé.
- Ordinaire §8.105 : réel maxsep 0,426095, médiane des 200 nuls
  ordinaires 0,237431, p95 0,347021, 193/200 sous le plancher, rang
  201/201 ; MC réel 0,363686, 20/200 nuls MC ≥ réel (ne sépare
  pas). Re-dérivé §8.111 depuis `nulls_8105_gse313117_table.csv`.

## 1. Les deux variantes (décision Zackary, gelées ici)

### Variante A — strate PurIST_tempus assumée comme étiquette externe
- Strate = colonne `PurIST_tempus` (appel PurIST sur le bras
  exome-capture Tempus des mêmes 79 tumeurs), tailles Classical 57 /
  Basal-like 22, minimum gelé 10 respecté, builder gelé inchangé.
- Limite nommée d'avance : le bras exome-capture avait été exclu
  dès §8.102 comme mesure (seconde mesure des mêmes tumeurs, pas
  des patients indépendants ; sur-appel Basal-like documenté par
  les auteurs). Ici il ne sert que d'ÉTIQUETTE externe de strate,
  jamais de flux ; l'accord avec l'appel du bras des flux est
  81,0 % (15 patients Classical en rnaseq appelés Basal-like en
  tempus, 0 dans l'autre sens). Le nul A préserve donc une
  structure de sous-type voisine mais non identique à celle des
  lignes analysées : lecture plus faible que le même-bras, nommée.
- Graines : réserve §8.106/§8.111 **11201–11400** (200 nuls),
  allouée à la variante A.

### Variante B — minimum abaissé à 7, strate PurIST_rnaseq même bras
- Strate = colonne `PurIST_rnaseq` (même bras que les flux),
  tailles Classical 72 / Basal-like 7.
- Builder : COPIE documentée du builder gelé, jamais l'original
  modifié. Diff minimal et nommé : `MIN_STRATUM = 10` → `7`, plus
  l'en-tête de la copie nommant §8.113 variante B et le SHA de
  l'original. Aucun autre changement d'algorithme ni de garde.
  SHA de la copie noté en provenance ; tests : (i) la copie rejette
  encore une strate de 6 ; (ii) sur la strate tempus 57/22, copie
  et original produisent un CSV octet à octet identique à graine
  égale (non-régression) ; (iii) assertions intra-strate du
  builder actives sur chaque nul.
- Limite nommée d'avance : 7 lignes Basal-like = 7! = 5 040
  permutations distinctes de ce bloc, fraction de lignes quasi
  fixes plus grande que sous le minimum 10 ; le nul B est moins
  strict que le gelé §8.106 pour ces 7 lignes, nommé. C'est le
  prix explicite de la variante, décidé par Zackary.
- Graines : nouvelle plage **11401–11600** (200 nuls), disjointe de
  toutes les plages antérieures (42, 9101–9720, 10001–11400).

## 2. Portes, schéma, exécution

Portes, toutes avant tout nul et tout run, pour chaque variante :
1. SHA pipeline, CSV de flux, clinique, TPM, builder (et copie B)
   conformes §0 — sinon arrêt nommé.
2. Appariement reconstruit comme §8.111 (ordre KRAS ascendant
   depuis le TPM, écart maximal 0,0 contre le CSV tenu, jointure
   `rnaseq_name` 79/79, 0 doublon, 0 non apparié, étiquette
   présente 79/79 pour la colonne de la variante) — sinon arrêt
   nommé, aucun regroupement ni imputation.
3. Tailles conformes au gel (A : 57/22 ; B : 72/7) — sinon arrêt
   nommé (le fichier aurait changé).

Schéma de permutation inchangé (builder gelé) : `rng =
default_rng(graine)` ; étiquettes en ordre trié ;
`perm[idx] = idx[rng.permutation(len(idx))]` ; lignes entières,
contrôle `step` inchangé, assertions du builder. Fichier de strates
séparé `step,strate`, jamais une colonne du CSV de flux : le
pipeline ne voit jamais les strates.

Exécution LOCALE : 400 runs fast (200 par variante), lanceur
reprenable qui saute le travail terminé et n'écrase jamais un
dossier de run, `systemd-run` unité nommée, chemins absolus
`/home/hatch`, 2 workers max, temps d'un run mesuré d'abord,
`systemctl is-active` vérifié. Extraction modèle `extract_8110.py`
adaptée + vérification indépendante (re-lecture des
`master_results.json` par un second script, écart 0 exigé sur
chaque score rapporté). Garde-fou : refus d'agréger un lot
incomplet, par variante.

## 3. Règle de verdict gelée et conditions de renversement

Règle §8.93 §4 (plancher 0,07), appliquée séparément à chaque
distribution de 200 nuls stratifiés, rapportée À CÔTÉ du verdict
ordinaire §8.105 et du verdict §8.111, jamais en remplacement :
- **SOLIDE-stratifié (variante X)** si réel > p95 des nuls X ET
  ≥ 95 % des nuls X sous le plancher (réel − nul > 0,07).
- **FRAGILE-stratifié (variante X)** si réel > médiane mais ≤ p95,
  ou 50–95 % sous le plancher.
- **NON-stratifié (variante X)** si réel ≤ médiane ou < 50 % sous
  le plancher.
Définitions §8.106 : p95 = `numpy.percentile(x, 95)` linéaire,
médiane `numpy.median`, % sous plancher = 100·mean(réel − nul >
0,07), rang = 1 + #{nuls < réel} /201. MC rapporté aussi,
secondaire, jamais seul ; batterie en analyse, pas en condition.

Critères de lecture écrits avant tout résultat, par variante :
- **Succès (X)** : SOLIDE-stratifié sous X = l'écart survit à la
  préservation de la structure PurIST telle que X la définit ;
  lecture du compte « 6/7 sous la variante X ».
- **Renversement (X)** : FRAGILE- ou NON-stratifié sous X =
  l'association ordre↔sous-type (telle que X la définit) suffit à
  produire l'essentiel de l'écart ordinaire ; le SOLIDE ordinaire
  de GSE313117 doit être relu, sous cette lecture, comme porté par
  la structure de strate ; lecture du compte « 5/7 sous la
  variante X » ; résumé exécutif corrigé par le parent à la fusion
  en nommant la variante.
- **Divergence A ≠ B** : rapportée comme telle, avec les deux
  lectures du compte ; aucune moyenne, aucun choix, aucune
  variante déclarée « la vraie » après coup. La divergence
  elle-même est un résultat d'analyse (sensibilité du verdict à la
  définition de la strate / au minimum).
- Dans tous les cas, §8.111 reste le verdict au protocole gelé
  §8.106 : inutilisable, nommé. §8.113 ne le réécrit pas.

## 4. Ce qui est DANS le pipeline et ce qui est apporté

DANS : le CSV de flux tenu (`step` + 12 flux) ou son nul stratifié,
rien d'autre. APPORTÉ après (harnais, sans retour dans aucun
paramètre) : strates PurIST (deux définitions), nuls stratifiés,
verdicts §3. Le contrôle n'est jamais analysé ; les strates ne sont
jamais des flux ; PurIST est un classifieur d'expression publié,
pas calculé ici, et peut partager de l'information avec les flux —
c'est la structure préservée, nommée. Pour la variante A,
l'étiquette vient d'une autre mesure des mêmes tumeurs : nommée.

## 5. Interdits et frontières

Aucune fusion livre blanc, aucun PDF, aucune poussée, aucune
Release dans cette piste (parent) ; ne pas toucher
`tlogNext-pdac-phase2`, `universal-log-research`, Kaggle ; budget
zéro ; travail sous `~/workspace/runs/pdac-v6/`, jamais /tmp pour
les fichiers de travail ; pipeline et builder original jamais
modifiés ; aucune troisième variante, aucun seuil de probabilité
PurIST, aucune strate survie/NAT.

## 6. Ce qui manque / limites honnêtes (avant résultats)

- Aucune des deux variantes n'est le test gelé §8.106 : A change
  d'étiquette (accord 81,0 %), B abaisse le minimum (7 lignes).
  Le test strict même-bras à minimum 10 reste impossible sur ces
  données déposées ; §8.113 mesure la sensibilité, il ne le
  remplace pas.
- Une seule structure préservée à la fois (sous-type) ; pas de
  croisement sous-type × pureté × lot ; ni pureté ni stade déposés.
- Fichiers bruts RNA-seq non déposés (données personnelles
  identifiables, déclaration des auteurs).
