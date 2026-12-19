# PROTOCOLE GELÉ §8.123 — CLDN18 comme contrôle sur les paires SOLIDES, avec bras couple REG4

Date de gel : 18 décembre 2026, 06h22 EST (Montréal), AVANT toute
construction de CSV de rotation et avant tout run §8.123. Go de
Zackary 18 déc. 2026 06h19 : « Gèle §8.123 avec le bras couple REG4
(12 rotations, 2 412 runs) et lance la construction ». Aucun
paramètre ne change après les résultats. Le livre blanc N'EST PAS
édité dans ce chantier ; section autonome
`section_8.123_cldn18_solides.md` + `PROVENANCE_8123.md` dans
`~/workspace/runs/pdac-v6/` ; fusion/PDF/poussées finales/Release
par le parent. YAML téléversé par le parent (navigateur).
Pipeline : `~/workspace/runs/biophysique-hp35/universal_v6.2.0_cohen.py`,
SHA-256 `f07567c48a5625060c6c4dd7dbed3dd2df915b5c24c91ed6e8a4b735e5ec3abf`
(jamais modifié ; re-vérifié avant/après le lot).
Builder de nuls gelé : `build_null_894.py`,
SHA-256 `298a7791b3c91cd4f9f4d49a077d0ffc5ed686fa43124be3168b2195fa3ce683`
(`--control` obligatoire, permutation de lignes entières).
`tlogNext-pdac-phase2`, Kaggle : jamais touchés.

Origine : §8.122 (17 déc. 2026) — CLDN18 est le seul contrôle SOLIDE
sur les deux paires FRAGILES (GSE181273 : réel 0,4230, 197/200 ;
GSE184585 : réel 0,4725, 200/200). Piste désignée par §8.122 :
CLDN18 comme contrôle sur les paires SOLIDE du registre, et le
couple (CLDN18, REG4) comme ordres de référence alternatifs à KRAS.
Brouillon préparé le 17 déc. :
`~/workspace/proactivity/2026-12-17-apres-midi/cldn18-8123/PROTOCOL_8123_cldn18_solides_BROUILLON.md`.
Le présent fichier est la version gelée ; il intègre le bras couple
REG4 (choix de Zackary) et une correction d'alignement mesurée
(§1.3 ci-dessous).

## 0. Question

Sur les paires déjà SOLIDES sous l'ordre KRAS (`step`), la structure
survit-elle quand l'ordre de contrôle devient CLDN18 ? Deux lectures
possibles, écrites avant les runs :

- **CLDN18 SOLIDE sur la plupart des cohortes indépendantes** →
  CLDN18 est un ordre qui porte la structure en général, pas
  seulement un sauvetage des deux FRAGILES ; le couple
  (KRAS, CLDN18) devient une paire d'ordres de référence.
- **CLDN18 NON/FRAGILE sur les SOLIDES** → l'effet CLDN18 de §8.122
  est spécifique aux deux paires FRAGILES ; sur les SOLIDES, c'est
  l'ordre KRAS qui porte le pas. Lecture en chaîne : les contrôles
  qui seuillent tôt/tard se lisent paire par paire, aucun consensus
  exigé (règle du 10 nov.).

Le bras couple REG4 répond à la seconde moitié de la piste : sur
chaque cohorte primaire, CLDN18 et REG4 sont comparés comme deux
loupes appariées (même cohorte, même mécanique, deux contrôles).
Dans tous les cas : **registre ordinaire inchangé (8/20)** — les
rotations analysent, elles ne re-jugent pas les paires. Aucune
affirmation clinique ; le seuil ne prédit pas la réponse
thérapeutique (§8.112, non retesté).

## 1. Paires et rotations — 12 rotations gelées

Registre : 8 SOLIDES = 7 PDAC + HP35 (§8.118). HP35 est hors PDAC :
exclu, nommé. Numérotation gelée : rotations 0–4 = bras primaire
CLDN18, 5–9 = bras couple REG4 (même ordre de cohortes), 10–11 =
bras secondaire CLDN18 importé.

### 1.1 Bras primaire — 5 cohortes PDAC indépendantes

| Rot. | Paire | Contrôle | n | CSV de flux source (SHA-256) | Jeu de flux | Contrôle : distinctes / égalités |
|---|---|---|---|---|---|---|
| 0 | TCGA_v4 | CLDN18 | 178 | `pdac_tcga_fluxes_v4.csv` (`e7a2adaba5a0ef6858b665251d56d40a26eb9edd116370bf2c686c752213a0b0`) | 12 flux, DPCR1 | 178 / 0 |
| 1 | ICGC | CLDN18 | 70 | `pdac_icgc_fluxes.csv` (`710d41e55d32360b95f81113579eac4b6de023130b77410bd9ac3df906b61941`) | 12 flux, DPCR1 | 70 / 0 |
| 2 | GSE57495 | CLDN18 | 63 | `pdac_879_geo57495_fluxes.csv` (`224f98eb9cc7092e05b490b1e053edd14793e3def147890be0bab567630bb51c`) | 11 flux, **GSTM1 absent** (nommé, §8.79) | 63 / 0 |
| 3 | GSE313117 | CLDN18 | 79 | `pdac_8102_gse313117_fluxes.csv` (`6b83243f7ddf26ec2b206373b4f0afaa3808572e336079b4f0ceb0ea999224b7`) | 12 flux, MUCL3 | 79 / 0 |
| 4 | GSE310252 | CLDN18 | 118 | `pdac_8109_gse310252_fluxes.csv` (`32e874537fc6de7ff3120d5882e24bed1c1e30c47bf664014ebbdc8a0e2a19ed`) | 12 flux, MUCL3 | 118 / 0 |
| 5 | TCGA_v4 | REG4 | 178 | idem rot. 0 | 12 flux, DPCR1 | 178 / 0 |
| 6 | ICGC | REG4 | 70 | idem rot. 1 | 12 flux, DPCR1 | 70 / 0 |
| 7 | GSE57495 | REG4 | 63 | idem rot. 2 | 11 flux, GSTM1 absent | 63 / 0 |
| 8 | GSE313117 | REG4 | 79 | idem rot. 3 | 12 flux, MUCL3 | 75 / **4 égalités** |
| 9 | GSE310252 | REG4 | 118 | idem rot. 4 | 12 flux, MUCL3 | 115 / **3 égalités** |

Faits mesurés (audit 17–18 déc., aucun run) : **CLDN18 n'a aucune
valeur égale sur les 5 cohortes** — la limite des égalités héritant
de l'ordre KRAS, nommée en §8.122, ne s'applique pas aux rotations
CLDN18. **REG4 a des égalités sur GSE313117 (4) et GSE310252 (3)** :
le tri stable (§2) y fait hériter l'ordre d'origine (KRAS `step`
croissant) aux lignes à égalité — limite nommée d'avance pour les
rotations 8 et 9. GSE57495 : jeu de 11 flux, donc 10 flux analysés
après retrait du contrôle.

### 1.2 Bras secondaire — même cohorte TCGA, ordre CLDN18 importé

IMMUNE_TCGA et PARP_TCGA sont SOLIDES mais leurs jeux de flux ne
contiennent pas CLDN18 (12 flux immunitaires / 12 flux PARP). Même
cohorte de 178 tumeurs primaires TCGA-PAAD (Firehose, tarball MD5
`b09569ce3f4721f514bc137bd109ac0a`) que TCGA_v4.

| Rot. | Paire | n | CSV source (SHA-256) | Construction |
|---|---|---|---|---|
| 10 | IMMUNE_TCGA | 178 | `pdac_immune_tcga_fluxes.csv` (`66dbb672ea2a305ea67b51be3f9522a47e5003425f271c9cc4f42bc0427bbd2e`) | colonne 0 = CLDN18 résiduel v4 joint par échantillon (§1.3), lignes triées par CLDN18 croissant, 12 flux immunitaires analysés |
| 11 | PARP_TCGA | 178 | `pdac_tcga_fluxes_parp.csv` (`c9549b68280b2f4ca3d9b62020efa21ab97249b10e176de87ec528a0258c4309`) | idem, 12 flux PARP analysés |

Non-indépendance nommée d'avance : les rotations 10–11 partagent
cohorte et ordre avec la rotation 0 ; lectures descriptives de la
même cohorte sous d'autres flux, jamais des cohortes
supplémentaires. Échelle nommée : le contrôle importé porte les
valeurs **résiduelles v4** de CLDN18 (correction de pureté), les
flux analysés immunitaires/PARP sont en log2(RSEM+1) brut — le
contrôle est un axe d'ordre, le mélange d'échelles est celui du
design et il est nommé, pas masqué.

### 1.3 Correction d'alignement (audit du 18 déc., avant construction)

Le brouillon du 17 déc. affirmait l'alignement des bras secondaires
par « colonne `step` identique ligne à ligne ». `step` n'est qu'un
rang 0..177 : insuffisant. L'audit `audit_8123_alignement.py`
(SHA-256 `ec300882c31c30e9a5606ec709a598b5a03e03dfc1572b1c9bb25390b9bbac23`,
sorties `audit_8123_alignement.json`
`efb47a188947235ea547354578927cdf466c487c5d053757b1cf678fff67c072`
et `alignement_8123_tcga.csv`
`6bd236375b3d9b5dd1276e3735f9816a22c2fc44bf4d7a026039d74e071e0bb0`)
reconstruit les trois ordres depuis le tarball et compare valeur
par valeur aux CSV gelés :

- reconstruction exacte des trois CSV (écart maximal
  1,8×10⁻¹⁵) ; l'ordre KRAS brut reconstruit égale
  `immune_kras_order_tcga.csv` (`31d31ae6…`) ;
- **l'ordre v4 (résidu KRAS) diffère de l'ordre brut (KRAS brut)
  sur 145/178 positions** : un import de CLDN18 par position de
  ligne aurait désaligné la majorité des tumeurs.

Construction gelée corrigée : CLDN18 est joint **par code-barres
d'échantillon** (table `alignement_8123_tcga.csv` : échantillon,
rangs, KRAS brut/résiduel, CLDN18 résiduel), puis les lignes
secondaires sont triées par ce CLDN18. Le constructeur refait la
reconstruction et exige l'égalité des valeurs avant d'écrire
(§2) ; échec = arrêt (§6).

## 2. Construction (mécanique §8.122/§8.44 répliquée)

- CSV de rotation = colonne 0 = le flux de contrôle (nom du flux,
  valeurs réelles de la source), lignes ordonnées par le contrôle
  croissant, puis les autres flux du jeu de la paire dans leur
  ordre d'origine. Le contrôle n'apparaît qu'une fois et n'est
  jamais parmi les flux analysés (règle du 21 nov.).
- Tri **stable** explicite : à valeurs égales du contrôle (REG4
  rotations 8–9 uniquement), l'ordre d'origine du CSV source
  (KRAS `step` croissant) est conservé — limite nommée au §1.1.
- Aucune valeur recalculée, imputée ni mise à l'échelle. Pour les
  rotations 10–11, la colonne CLDN18 vient de la jointure par
  échantillon (§1.3), valeurs résiduelles v4 telles quelles.
- Constructeur : `build_rotations_8123.py` (nouveau fichier, SHA
  consigné au rapport ; vérifie SHA des CSV sources, unicité du
  contrôle, ordre croissant, multiset des lignes analysées
  identique à la source, appariement (échantillon, CLDN18)
  conforme à `alignement_8123_tcga.csv` pour les rotations
  10–11, 0 NaN, comptes de valeurs distinctes/égalités).
  Sorties : `pdac_8123_<paire>_rot_<controle>.csv` (12 fichiers)
  + `rotations_8123_sha.json`.
- Invocation pipeline : identique à §8.122 —
  `python3 universal_v6.2.0_cohen.py --input <csv> --mode fast --output <dossier>`,
  sans `--control` : le pipeline retient la première colonne
  numérique comme contrôle et la première colonne hors contrôle
  comme cible. Cibles résultantes, nommées : **PGC** pour les
  10 rotations primaires (contrôles CLDN18 et REG4 : PGC reste
  cible, le contrôle n'est jamais analysé), **CD8A** (rotation
  10), **PARP1** (rotation 11). Comportement de §8.44/§8.122,
  nommé, pas modifié.
- Point de comparaison `step` : les runs existants à 200 nuls de
  chaque paire (§8.98 pour TCGA_v4/ICGC/GSE57495/IMMUNE/PARP,
  §8.105 pour GSE313117, §8.110 pour GSE310252), réutilisés tels
  quels comme comparaison nommée. Aucun re-run KRAS.
- **Réels** : 1 run v6.2 fast par rotation (12 réels), en local.

## 3. Runs, graines, lieux

- **Nuls** : 200 par rotation, `build_null_894.py --control
  <CLDN18|REG4>`. **Graines gelées** : rotation r (0..11) →
  `18001 + r*200` à `18200 + r*200` (r=0 : 18001–18200 ; r=11 :
  20201–20400). Graines fraîches, sans recouvrement avec
  §8.122 (13001–17800) ni avec les graines de découverte des
  paires — vérification arithmétique au rapport.
- **Lieux** : GitHub Actions 195 graines par rotation (les 195
  dernières du bloc : `18006+r*200` à `18200+r*200`) + **ancre
  locale 5 graines par rotation** (les 5 premières :
  `18001+r*200` à `18005+r*200`, 60 runs locaux) pour contrôle
  d'équivalence de lieu. Volume total : 12 rotations × 201 =
  **2 412 runs** (12 réels + 2 400 nuls ; 2 340 GitHub + 72
  locaux).
- Workflow : `pipeline-nulls-lot-8123-rotations.yml`,
  déclenchement manuel uniquement (`workflow_dispatch`), job
  `porte` puis deux matrices `nulls-a` (rotations 0–5) et
  `nulls-b` (rotations 6–11), 13 blocs de 15 graines par
  rotation (78 jobs par matrice, sous la limite GitHub de 256),
  artefacts `nulls-8123-r{rotation}-b{bloc}` de
  `master_results.json.gz`, rétention 7 jours. Les 12 CSV de
  rotation sont poussés dans le dépôt (`data_flux/`) avant le
  téléversement du workflow, vérification bit à bit.
- **Porte d'équivalence (avant le lot)** : le job `porte`
  vérifie les SHA-256 du pipeline, du builder et des 12 CSV de
  rotation, construit le nul rotation 0 graine 18001 sur le
  runner et compare son SHA-256 au SHA local gelé dans le YAML
  (nul construit localement avant le gel du YAML). Écart ≠ 0 →
  la porte échoue, les matrices ne démarrent pas (`needs`) ;
  STOP et rapport.
- Dossiers jamais écrasés, lanceur local reprenable (saute un run
  dont `master_results.json` existe), systemd-run chemins
  absolus `/home/hatch`, journal `lot_8123.log`. Exit 0 exigé ;
  échec rapporté tel quel.

## 4. Lecture gelée (écrite avant les runs)

- **Verdict par rotation** : règle §8.93 §4 inchangée, plancher
  0,07 — SOLIDE si réel > p95 des 200 nuls ET ≥ 95 % des nuls
  sous le plancher ; FRAGILE si réel > médiane mais ≤ p95, ou
  50–95 % sous le plancher ; NON si réel ≤ médiane ou < 50 %.
  Percentile linéaire numpy, rang /201.
- **Lecture principale** : les 5 rotations CLDN18 primaires
  (0–4) portent la question du §0 — CLDN18 porte-t-il la
  structure en général, ou son effet §8.122 est-il propre aux
  FRAGILES ? Lecture en chaîne causale (règle du 10 nov.) :
  aucun consensus exigé ; on lit l'ordre des seuils CLDN18
  contre les seuils KRAS connus (`step` réutilisé), les F1/F2
  avant/après seuil, le Δρ médian par rotation. Une paire
  SOLIDE sous KRAS et NON sous CLDN18 dit que son pas est porté
  par l'ordre KRAS ; l'inverse dit que CLDN18 porte un pas que
  KRAS ne porte pas sur cette cohorte.
- **Bras couple REG4** : comparaison de loupe appariée — pour
  chaque cohorte primaire, verdict/seuil/F1-F2 sous CLDN18
  contre sous REG4, lus paire par paire. REG4 était FRAGILE sur
  les deux paires §8.122 ; aucune prédiction gelée sur ses
  verdicts ici.
- **Bras secondaire** (rotations 10–11) : descriptif, non
  indépendant de la rotation 0 ; il dit si l'ordre CLDN18
  structure aussi les flux immunitaires/PARP de la même cohorte,
  jamais compté comme cohorte supplémentaire.
- **Registre ordinaire inchangé (8/20) quel que soit le
  résultat** : les rotations analysent des paires existantes,
  elles ne créent pas de paires nouvelles.
- **Comparaisons multiples descriptives** : 12 rotations,
  aucun claim FWER confirmatoire sur l'ensemble ; chaque
  rotation jugée sur sa propre preuve à 200 nuls.
- MC en secondaire seulement, jamais seul ; batterie complète
  par rotation (seuils sur tous les flux analysés, F1/F2
  avant/après seuil, stabilité, Delta, L7a/L7b, falsification,
  Q1–Q6, 29 estimateurs, 4 tests de bruit — extraits quand le
  JSON les porte, sinon nommés non extractibles).
- Analyse uniquement (« les données montrent »), jamais
  prédiction, aucune affirmation clinique. Pipeline aveugle à
  T/Tc ; contrôle jamais flux analysé.

## 5. Extraction et vérification

- maxsep = `run_pipeline.threshold_metadata.threshold_optimization.best_config.metrics.max_separation`.
  MC secondaire = 0,3·s_norm + 0,3·stability + 0,2·robustness +
  0,2·sharpness.
- Extraction : `extract_8123.py` (refuse un lot incomplet :
  12 réels + 12×200 nuls = 2 412 scores). Tables
  `table_8123_rotations.csv` (12 lignes + lignes de comparaison
  `step` nommées comme réutilisées) et table des 2 400 nuls.
- Vérification indépendante : `verify_8123_independent.py`,
  ré-extraction indépendante des 2 412 scores, écart 0 exigé
  avant verdict (les écarts flottants ≤ 1e-15 sur les
  percentiles sont nommés, pas masqués).
- Tests directs compagnons (ne décident pas) : Spearman de
  chaque flux analysé contre le contrôle de la rotation, Δρ
  médian, flux positifs.

## 6. Livrables

- `PROTOCOL_8123_cldn18_solides.md` (ce fichier, gelé, SHA).
- `audit_8123_alignement.py` + `audit_8123_alignement.json` +
  `alignement_8123_tcga.csv`.
- `build_rotations_8123.py` + 12 CSV de rotation + SHA.
- `pipeline-nulls-lot-8123-rotations.yml` (prêt à téléverser).
- `extraction_8123.json`, `table_8123_rotations.csv`, table des
  2 400 nuls.
- `section_8.123_cldn18_solides.md` (langage simple d'abord,
  guide de lecture + glossaire, chaque nombre avec
  question/faire/exemple/sens/non-sens, seuils sur tous les
  flux, aucun détail retiré).
- `PROVENANCE_8123.md` : sources/URL, nature des lignes,
  production des valeurs, SHA recalculés, ce qui manque (dont :
  GSTM1 absent sur GSE57495, DPCR1 contre MUCL3 selon l'époque
  du jeu, égalités REG4 rotations 8–9, rotations 10–11 non
  indépendantes, échelles résiduel/brut du bras secondaire).
- Aucune fusion/PDF/Release dans ce chantier (parent).

## 7. Arrêt

Porte d'équivalence échouée, SHA de CSV source ≠ gel, échec de
l'assertion d'alignement, exit ≠ 0 non résolu, écart de
vérification ≠ 0 : arrêt, rapport honnête, aucun verdict inventé.
