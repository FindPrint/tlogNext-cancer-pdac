# PROTOCOLE GELÉ §8.125 — Rotations CLDN18+REG4 sur les 6 paires NON

Gel : 19 décembre 2026, sur le mot de Zackary (19 déc. 11h16 EST :
« Fait les 3 » — §8.124, §8.125, §8.126). Aucun run lancé avant ce
gel. Pipeline : v6.2 `universal_v6.2.0_cohen.py`, SHA-256
`f07567c48a5625060c6c4dd7dbed3dd2df915b5c24c91ed6e8a4b735e5ec3abf`,
jamais modifié, aveugle à T/Tc. Builder de nuls gelé
`build_null_894.py`, SHA-256
`298a7791b3c91cd4f9f4d49a077d0ffc5ed686fa43124be3168b2195fa3ce683`.
Constructeur des rotations : `build_rotations_8125.py`, SHA-256
`521cd6cba9941726dc425c8316378eb7f230d7e5f7aa7ff3af2953fab0661df4`.

## 0. Question

La carte des loupes est incomplète. §8.122 a mesuré que la
fragilité des 2 paires FRAGILES sous KRAS est largement une
propriété de la loupe KRAS (6 SOLIDE / 9 FRAGILE / 9 NON sur
24 rotations ; CLDN18 seul contrôle SOLIDE sur les deux paires).
§8.123 a mesuré que les paires SOLIDES sous KRAS tiennent sous
CLDN18 et REG4 (11 SOLIDE / 1 FRAGILE / 0 NON). Les 6 paires NON
au registre 200 nuls n'ont jamais été regardées sous une autre
loupe que KRAS.

Question gelée : **les verdicts NON sont-ils une propriété de la
loupe KRAS ?** Si une paire NON devient SOLIDE sous CLDN18, son
NON disait « l'ordre KRAS ne porte pas de pas sur cette cohorte »,
pas « cette cohorte n'a pas de structure ». Si tout reste NON, les
NON sont robustes aux loupes testées.

## 1. Paires et rotations — 12 rotations gelées

6 paires NON au registre 200 nuls (§8.98/§8.117, règle §8.93 §4),
2 contrôles (CLDN18 primaire, REG4 bras couple apparié), cible PGC
sur les 12 rotations (PGC présent dans les 6 jeux de flux —
aucun repli de cible nécessaire, vérifié à la construction).
Sources = CSV de flux du registre (§8.98 ; ledger §8.93 :
`pdac_geo71729_fluxes.csv` et `pdac_geo62452_fluxes.csv` — pas les
variantes v4b/v4c, jeux de flux différents ou ordre résiduel).

| r | paire | n | nature | réel KRAS (§8.98/§8.117) | rang | % sous plancher | CSV source (SHA-256) |
|---|-------|---|--------|--------------------------|------|-----------------|----------------------|
| 0/6 | GSE71729 | 145 | microarray Agilent GPL20769, Moffitt 2015 | 0,2593 | 183/201 | 45,5 % | `pdac_geo71729_fluxes.csv` (`7d69fa88…cf1`) |
| 1/7 | GSE62452 | 69 | microarray Affymetrix HuGene-1.0-st | 0,3100 | 176/201 | 48,5 % | `pdac_geo62452_fluxes.csv` (`d7419c0e…abf`) |
| 2/8 | GSE21501 | 132 | microarray Agilent GPL4133, Nebraska/UNC | 0,2121 | 124/201 | 3,0 % | `pdac_869_geo21501_fluxes.csv` (`3d7c1bfe…a9`) |
| 3/9 | GDC_ORGANOID | 44 | RNA-seq organoïdes GDC | 0,2542 | 171/201 | 24,0 % | `pdac_885_gdc_organoid_fluxes.csv` (`a83b9817…af`) |
| 4/10 | GSE194249 | 84 | RNA-seq organoïdes FPKM, 11 flux | 0,2306 | 111/201 | 0,5 % | `pdac_888_gse194249_fluxes.csv` (`7799a62a…da`) |
| 5/11 | GSE205154 | 218 | capture exome xGEN OHSU/Tempus | 0,2123 | 189/201 | 19,5 % | `pdac_8117_gse205154_fluxes.csv` (`847b3e84…f9`) |

Rotations 0–5 : CLDN18 ; rotations 6–11 : REG4, même ordre de
paires. Jeux de flux : 12 flux avec DPCR1 (r0–r2/r6–r8), 12 flux
avec MUCL3 (r3/r5/r9/r11), 11 flux sans DPCR1 ni MUCL3
(r4/r10, GSE194249) — différences d'époque nommées, pas corrigées.

**Égalités de valeurs du contrôle (tri stable, limite nommée)** :
CLDN18 — GSE71729 : 3 valeurs égales (6 lignes), GSE21501 : 1
(2 lignes), autres cohortes 0. REG4 — GSE71729 : 3 (6 lignes),
GSE21501 : 4 (8 lignes), GSE194249 : 1 (4 lignes), GSE205154 : 1
(2 lignes), autres 0. À valeurs égales, l'ordre d'origine (KRAS
`step` croissant) est conservé ; les égalités viennent de la
quantification microarray/FPKM et sont comptées dans
`rotations_8125_sha.json`.

## 2. Construction (mécanique §8.122/§8.123 répliquée)

- CSV de rotation = colonne 0 = le flux de contrôle (valeurs
  réelles), lignes ordonnées par le contrôle croissant (tri
  stable), puis les autres flux dans l'ordre d'origine. Le
  contrôle n'apparaît qu'une fois, jamais analysé (règle du
  21 nov.). Aucune valeur recalculée, imputée ni mise à l'échelle.
- Constructeur : `build_rotations_8125.py` (vérifie SHA des
  sources, unicité du contrôle, ordre croissant, multiset des
  lignes analysées identique à la source, appariement préservé,
  0 NaN, cible PGC présente, comptes d'égalités). Sorties :
  `pdac_8125_<paire>_rot_<controle>.csv` (12 fichiers) +
  `rotations_8125_sha.json` (SHA `5660946d…736`).
- Invocation pipeline identique à §8.122/§8.123 :
  `python3 universal_v6.2.0_cohen.py --input <csv> --mode fast --output <dossier>`,
  sans `--control` : première colonne numérique = contrôle,
  première colonne hors contrôle = cible **PGC** sur les
  12 rotations. Comportement nommé, pas modifié.
- Point de comparaison `step` : les verdicts KRAS à 200 nuls
  existants (§8.98 pour 5 paires, §8.117 pour GSE205154),
  réutilisés tels quels. Aucun re-run KRAS.
- **Réels** : 1 run v6.2 fast par rotation (12 réels), en local.

## 3. Runs, graines, lieux

- **Nuls** : 200 par rotation, `build_null_894.py --control
  <CLDN18|REG4>`. **Graines gelées** : rotation r (0..11) →
  `23001 + r*200` à `23200 + r*200` (r=11 : 25201–25400 ;
  graines 25401–25412 réservées non utilisées). Fraîches, sans
  recouvrement avec §8.124 (22001–22603) ni les lots antérieurs.
- **Lieux** : GitHub Actions 195 graines par rotation (les 195
  dernières du bloc : `23006+r*200` à `23200+r*200`) + **ancre
  locale 5 graines par rotation** (60 runs) + 12 réels locaux.
  Volume total : **2 412 runs** (12 réels + 2 400 nuls ;
  2 340 GitHub + 72 locaux).
- Workflow : `pipeline-nulls-lot-8125-rotations-non.yml`,
  déclenchement manuel uniquement, job `porte` puis matrices
  `nulls-a` (rotations 0–5) et `nulls-b` (rotations 6–11),
  13 blocs de 15 graines (78 jobs par matrice, limite GitHub
  256), artefacts `nulls-8125-r{rotation}-b{bloc}`, rétention
  7 jours. Les 12 CSV sont poussés dans le dépôt (`data_flux/`)
  avant le téléversement du workflow, vérification bit à bit
  (parent).
- **Porte d'équivalence** : le job `porte` vérifie les SHA-256
  du pipeline, du builder et des 12 CSV, construit le nul r0
  graine 23001 sur le runner et compare son SHA-256 au SHA local
  gelé `7cab90006e3297d4312fd8a4f6cd623afbc8121ff205a53e3a9e150c7e606a34`.
  Écart ≠ 0 → les matrices ne démarrent pas ; STOP et rapport.
- Dossiers jamais écrasés, lanceur local reprenable, systemd-run
  chemins absolus `/home/hatch`, journal `lot_8125.log`. Exit 0
  exigé ; échec rapporté tel quel.

## 4. Lecture gelée (écrite avant les runs)

- **Verdict par rotation** : règle §8.93 §4 inchangée, plancher
  0,07 — SOLIDE si réel > p95 des 200 nuls ET ≥ 95 % sous le
  plancher ; FRAGILE si réel > médiane mais ≤ p95, ou 50–95 % ;
  NON si réel ≤ médiane ou < 50 %. Percentile linéaire numpy,
  rang /201.
- **Lecture principale** : toute paire NON→SOLIDE sous CLDN18
  (bras primaire) = son NON était une propriété de la loupe KRAS
  (descriptif, registre inchangé) ; tout NON = les NON sont
  robustes aux loupes CLDN18/REG4. FRAGILE intermédiaire =
  lecture nommée : la loupe déplace le verdict sans le renverser
  franchement ; lecture paire par paire, aucun consensus exigé,
  seuils/F1-F2 lus en chaîne causale contre les seuils KRAS
  connus. REG4 = comparaison de loupe appariée, comme §8.123.
- **Limites nommées d'avance** : 3 microarrays + 2 cohortes
  d'organoïdes + 1 capture exome — la nature des paires NON est
  elle-même un facteur confondant candidat (§8.118 : nature non
  testée, microarray 1/6 SOLIDE) ; un basculement sous CLDN18
  sur microarray ne sépare pas « loupe » de « plateforme » sans
  autre test. GSE205154 : capture contre cohorte toujours non
  tranché (§8.120 — la sélection sur le devenir n'explique pas
  le NON) ; son verdict §8.125 ne tranchera pas non plus cette
  question, il dira seulement si l'ordre CLDN18 y porte un pas.
  Organoïdes : pas de micro-environnement tumoral — un NON
  robuste y est compatible avec une structure portée par le
  stroma, sans le prouver.
- **Registre ordinaire inchangé (8/20) quel que soit le
  résultat** : rotations sur des paires existantes.
- **Comparaisons multiples descriptives** : 12 rotations, aucun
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
- Extraction : `extract_8125.py` (refuse un lot incomplet :
  12 réels + 12×200 nuls = 2 412 scores). Tables
  `table_8125_rotations.csv` (+ lignes de comparaison `step`
  nommées comme réutilisées) et table des 2 400 nuls.
- Vérification indépendante : `verify_8125_independent.py`,
  ré-extraction indépendante des 2 412 scores, écart 0 exigé
  avant verdict (écarts flottants ≤ 1e-15 nommés).
- Tests directs compagnons (ne décident pas) : Spearman de
  chaque flux analysé contre le contrôle, Δρ médian, flux
  positifs.

## 6. Livrables

- `PROTOCOL_8125_rotations_non.md` (ce fichier, gelé, SHA).
- `build_rotations_8125.py` + 12 CSV de rotation +
  `rotations_8125_sha.json`.
- `pipeline-nulls-lot-8125-rotations-non.yml` (prêt à
  téléverser).
- `extraction_8125.json`, `table_8125_rotations.csv`, table des
  2 400 nuls.
- `section_8.125_rotations_non.md` (langage simple d'abord,
  guide de lecture + glossaire, détail complet).
- `PROVENANCE_8125.md` : sources/URL, nature des lignes,
  production des valeurs, SHA recalculés, ce qui manque (dont :
  égalités microarray, GSE194249 11 flux, DPCR1 contre MUCL3,
  capture GSE205154 non tranchée, organoïdes sans stroma).
- Aucune fusion/PDF/Release dans ce chantier (parent).

## 7. Arrêt

Porte d'équivalence échouée, SHA de CSV source ≠ gel, exit ≠ 0
non résolu, écart de vérification ≠ 0 : arrêt, rapport honnête,
aucun verdict inventé.
