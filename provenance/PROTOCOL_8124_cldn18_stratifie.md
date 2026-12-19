# PROTOCOLE GELÉ §8.124 — CLDN18 sous nul stratifié par sous-type (falsification de la lecture §8.123)

Gel : 19 décembre 2026, sur le mot de Zackary (19 déc. 11h16 EST :
« Fait les 3 » — §8.124, §8.125, §8.126). Aucun run lancé avant ce gel.
Pipeline : v6.2 `universal_v6.2.0_cohen.py`, SHA-256
`f07567c48a5625060c6c4dd7dbed3dd2df915b5c24c91ed6e8a4b735e5ec3abf`,
jamais modifié, aveugle à T/Tc. Builder de nuls stratifiés gelé
`build_null_895_stratifie.py`, SHA-256
`d93eb2f69fe2bcdc492873ad20b8ae5864e66143c8c16e0f45b2155491e6aaf2`
(`--control` et `--strata` obligatoires, minimum de strate 10 codé en
dur, fichier de strates séparé jamais lu comme flux).
Constructeur des rotations : `build_rotations_8124.py`, SHA-256
`5a843cfe2d4477e84788cd37070e1c02fd76a4d99c49716e59c2720557247728`.

## 0. Question

§8.123 a mesuré : sous l'ordre CLDN18, la structure tient sur les
5 cohortes indépendantes SOLIDES sous KRAS (11 SOLIDE / 1 FRAGILE /
0 NON sur 12 rotations), lecture gelée « CLDN18 porte la structure
en général ». Fait nommé qui menace cette lecture : CLDN18 est un
marqueur du sous-type classique du PDAC. Ranger les échantillons par
CLDN18 peut donc faire apparaître une structure qui n'est que la
composition en sous-types (classique contre basal-like) lue à
travers le contrôle.

Question gelée : **la structure sous ordre CLDN18 survit-elle à un
nul stratifié par sous-type, qui ne mélange les flux analysés qu'à
l'intérieur de chaque sous-type ?** Si oui, la structure existe
au-delà de la composition. Si non, la lecture §8.123 est révisée en
« CLDN18 porte la composition en sous-types ». Falsification avant
conclusion (Voie 2) : aucun paramètre ne change après les résultats.

## 1. Rotations — 3 rotations gelées

Contrôle : CLDN18 (colonne 0, valeurs réelles), cible : PGC
(première colonne hors contrôle), mécanique §8.122/§8.123 (tri
stable ascendant, contrôle jamais analysé). Cohortes retenues :
celles dont les étiquettes de sous-type sont **extérieures et
libres** — jamais calculées depuis les flux analysés (PurIST/Moffitt
auto-calculés interdits, règle §8.106).

| r | paire | n | CSV source (SHA-256) | strate retenue | effectifs |
|---|-------|---|----------------------|----------------|-----------|
| 0 | TCGA_v4 | 178 | `pdac_tcga_fluxes_v4.csv` (`e7a2adab…a0b0`) | sous-type Moffitt | Classical 85, Basal-like 65, non_classe 28 |
| 1 | ICGC PACA-AU | 70 | `pdac_icgc_fluxes.csv` (`710d41e5…1941`) | sous-type Bailey (NMF) | Pancreatic Progenitor 19, Immunogenic 19, Squamous 18, ADEX 14 |
| 2 | GSE313117 | 79 | `pdac_8102_gse313117_fluxes.csv` (`6b83243f…24b7`) | PurIST bras tempus | Classical 57, Basal-like 22 |

Provenance des étiquettes (audit §8.106 `audit_8106_strates.md`,
§8.113 `strates_8113_report.json`) :

- **TCGA_v4** : `purity_855_sampinfo.csv` (SHA `7a09dde3…b014`),
  transcription mécanique du sampInfo pdacR / Raphael et al.,
  Cancer Cell 2017, Table S1 (pdacR, Torre-Healy et al. 2023,
  https://raw.githubusercontent.com/rmoffitt/pdacR/master/data/TCGA_PAAD.rds).
  Les 28 échantillons non classés (non-whitelistés Raphael) forment
  la strate explicite `non_classe` (28 ≥ 10) — pas d'exclusion, pas
  d'imputation. Fichier : `strates_8106/strates_8106_tcga_v4.csv`,
  SHA `7e858e9b…c56a`. Jointure vérifiée en §8.106 : 178/178,
  ordre v4 reconstruit, max|diff| ≈ 1,8×10⁻¹⁵.
- **ICGC** : `data/icgc_pacaau_nmf.txt.gz` (SHA `f1e84b99…e2f`),
  colonne `expression subtype`, Bailey et al., Nature 2016,
  doi:10.1038/nature16965, PACA-AU via UCSC Xena. Jointure 70/70,
  0 manquant (§8.106). Fichier : `strates_8106/strates_8106_icgc.csv`,
  SHA `1c165f9b…c770`.
- **GSE313117** : `data/GSE313117_deidentified_clinical_data_final.csv.gz`
  (SHA `1c064fb4…93f4`), fichier clinique du dépôt GEO GSE313117
  (https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE313117),
  colonnes `PurIST_tempus` / `PurIST_rnaseq` fournies par le dépôt.
  Jointure 79/79, reconstruction des flux max_diff = 0,0 (§8.113).
  **Bras primaire gelé : tempus (57/22)**, minimum 10 respecté.
  Le bras rnaseq (72/7) est **nommé comme alternative non courue** :
  sa strate Basal-like de 7 est sous le minimum 10 de la règle
  gelée (le builder 895 la refuse) ; la variante min-7 de §8.113 B
  n'est pas reprise ici. Accord inter-bras 64/79 = 81,0 % (§8.113).

Limite nommée (héritée §8.106) : les sous-types Moffitt/Bailey/
PurIST sont des classifieurs d'expression publiés, pas calculés
ici ni dérivés des 12 flux analysés par nous ; ils peuvent partager
de l'information biologique avec les flux — c'est précisément la
structure que le nul stratifié préserve.

### 1.1 Alignement contrôle/strates (audit de construction, 19 déc.)

Les fichiers de strates §8.106/§8.113 sont alignés sur l'ordre
`step` des CSV de flux sources (ordre KRAS). La rotation §8.124
réordonne les lignes par CLDN18 : les strates sont permutées par
**la même permutation stable** (`build_rotations_8124.py`), donc
chaque échantillon garde sa strate ; l'identité d'une ligne est sa
position `step` source, dont la jointure aux étiquettes a été
vérifiée en §8.106/§8.113 (voir ci-dessus). Aucune jointure par
position nouvelle n'est introduite. Vérifications du constructeur :
SHA des sources et des strates conformes au gel, `step` des strates
= 0..n−1, effectifs de strates inchangés par la permutation et
tous ≥ 10, multiset des lignes analysées identique à la source,
contrôle croissant, 0 NaN, PGC présent.

**Égalités CLDN18 : 0 valeur égale sur les 3 cohortes** (178, 70 et
79 valeurs distinctes) — le tri est un ordre total, aucune
ambiguïté d'égalité (limite §8.123 rotations 8–9 absente ici).

**Réels identiques à §8.123, nommé** : mêmes sources, même tri
stable CLDN18 → les 3 CSV de rotation sont **identiques octet à
octet** aux rotations §8.123 r0/r1/r3 (SHA `46c6c006…a28`,
`e4ed54c2…bd31f4`, `f64db6cc…5fb3`). Seuls les nuls changent
(stratifiés contre ordinaires). Les 3 réels sont néanmoins
re-courus dans l'ancre locale : le pipeline déterministe doit
reproduire les scores §8.123 (0,8709 / 0,6334 / 0,4957) ; tout
écart = incident nommé, arrêt avant verdict.

## 2. Construction du nul stratifié

`build_null_895_stratifie.py --real <rotation> --seed <graine>
--control CLDN18 --strata strates_8124_<paire>.csv --out <nul>` :
la colonne CLDN18 est inchangée ; les lignes des flux analysés
voyagent ensemble, permutées **à l'intérieur de chaque strate**
seulement. Le fichier de strates permuté (`step,strate`, step =
position dans le CSV de rotation) n'est jamais lu par le pipeline.
Contrôle de construction effectué au gel (nul r0 graine 22001) :
colonne CLDN18 inchangée, multiset intra-strate préservé,
169/178 lignes déplacées sur PGC.

## 3. Runs, graines, lieux

- **Nuls** : 200 stratifiés par rotation. **Graines gelées** :
  r0 : 22001–22200 ; r1 : 22201–22400 ; r2 : 22401–22600
  (graines 22601–22603 réservées non utilisées). Fraîches, sans
  recouvrement avec §8.123 (18001–20400) ni les lots antérieurs.
- **Lieux** : ancre locale = les 12 premières graines de chaque
  bloc (36 nuls) + les 3 réels ; GitHub Actions = les 188 graines
  restantes par rotation (564 nuls). Volume total : **603 runs**
  (3 réels + 600 nuls ; 564 GitHub + 39 locaux).
- Workflow : `pipeline-nulls-lot-8124-stratifie.yml`,
  déclenchement manuel uniquement, job `porte` puis une matrice
  (3 rotations × 13 blocs de 15 graines, dernier bloc 8 graines ;
  39 jobs, sous la limite GitHub de 256), artefacts
  `nulls-8124-r{rotation}-b{bloc}`, rétention 7 jours. Les 3 CSV
  de rotation, les 3 fichiers de strates et le builder 895 sont
  poussés dans le dépôt avant le téléversement du workflow,
  vérification bit à bit (parent).
- **Porte d'équivalence** : le job `porte` vérifie les SHA-256 du
  pipeline, du builder 895, des 3 CSV et des 3 fichiers de
  strates, construit le nul stratifié r0 graine 22001 sur le
  runner et compare son SHA-256 au SHA local gelé
  `8115e6ad1176ca77ebd821cb37f7e68d111a91c7b8ee4a7c86718e5f9c860185`.
  Écart ≠ 0 → les matrices ne démarrent pas (`needs`) ; STOP.
- Dossiers jamais écrasés, lanceur local reprenable, systemd-run
  chemins absolus `/home/hatch`, journal `lot_8124.log`. Exit 0
  exigé ; échec rapporté tel quel.

## 4. Lecture gelée (écrite avant les runs)

- **Verdict par rotation** : règle §8.93 §4 inchangée appliquée au
  pool stratifié, plancher 0,07 — SOLIDE-stratifié si réel > p95
  des 200 nuls stratifiés ET ≥ 95 % sous le plancher ;
  FRAGILE-stratifié si réel > médiane mais ≤ p95, ou 50–95 % ;
  NON-stratifié si réel ≤ médiane ou < 50 %. Percentile linéaire
  numpy, rang /201.
- **Lecture principale** : SOLIDE-stratifié sous CLDN18 → la
  structure sous ordre CLDN18 existe au-delà de la composition en
  sous-types ; la lecture §8.123 tient. NON-stratifié → la
  structure §8.123 était portée par la composition ; lecture
  révisée en « CLDN18 porte la composition en sous-types », dite
  comme telle. FRAGILE-stratifié → lecture intermédiaire nommée
  d'avance : structure partiellement portée par la composition ;
  lecture cohorte par cohorte, aucun consensus exigé (règle du
  10 nov.), seuils et F1/F2 lus en chaîne contre §8.123.
- **Points de comparaison nommés** : §8.123 nuls ordinaires sous
  CLDN18 (3 cohortes SOLIDE, 200/200 sous plancher, rang 201/201) ;
  §8.106/§8.113 nuls stratifiés sous KRAS (TCGA SOLIDE-stratifié
  200/200 ; ICGC FRAGILE-stratifié 177/200 ; GSE313117
  SOLIDE-stratifié bras tempus 197/200). Aucun re-run KRAS.
- **Registre ordinaire inchangé (8/20) quel que soit le
  résultat** : rotations sur des paires existantes.
- **Comparaisons multiples descriptives** : 3 rotations, aucun
  claim FWER ; chaque rotation jugée sur sa propre preuve.
- MC en secondaire seulement, jamais seul ; batterie complète par
  rotation (seuils sur tous les flux, F1/F2 avant/après, Delta,
  L7a/L7b, falsification, Q1–Q6, 29 estimateurs, 4 tests de
  bruit — extraits quand le JSON les porte, sinon nommés non
  extractibles). Analyse uniquement, jamais prédiction.

## 5. Extraction et vérification

- maxsep = `run_pipeline.threshold_metadata.threshold_optimization.best_config.metrics.max_separation`.
  MC secondaire = 0,3·s_norm + 0,3·stability + 0,2·robustness +
  0,2·sharpness.
- Extraction : `extract_8124.py` (refuse un lot incomplet :
  3 réels + 3×200 nuls = 603 scores). Tables
  `table_8124_rotations.csv` et table des 600 nuls.
- Vérification indépendante : `verify_8124_independent.py`,
  ré-extraction indépendante des 603 scores, écart 0 exigé avant
  verdict (écarts flottants ≤ 1e-15 sur les percentiles nommés).
- Tests directs compagnons (ne décident pas) : Spearman de chaque
  flux contre CLDN18, Δρ médian, et — nouveau compagnon nommé —
  Spearman intra-strate médian (descriptif, hors verdict).

## 6. Livrables

- `PROTOCOL_8124_cldn18_stratifie.md` (ce fichier, gelé, SHA).
- `build_rotations_8124.py` + 3 CSV de rotation + 3 fichiers de
  strates + `rotations_8124_sha.json`.
- `pipeline-nulls-lot-8124-stratifie.yml` (prêt à téléverser).
- `extraction_8124.json`, `table_8124_rotations.csv`, table des
  600 nuls.
- `section_8.124_cldn18_stratifie.md` (langage simple d'abord,
  guide de lecture + glossaire, détail complet).
- `PROVENANCE_8124.md` : sources/URL des étiquettes, nature des
  lignes, production des valeurs, SHA recalculés, ce qui manque
  (dont : 3 cohortes seulement ; GSE313117 bras tempus seul ;
  strate `non_classe` TCGA ; classifieurs d'expression publiés
  comme strates, limite §8.106).
- Aucune fusion/PDF/Release dans ce chantier (parent).

## 7. Arrêt

Porte d'équivalence échouée, SHA ≠ gel, strate < 10 à la
construction, réel local ≠ score §8.123, exit ≠ 0 non résolu,
écart de vérification ≠ 0 : arrêt, rapport honnête, aucun verdict
inventé.
