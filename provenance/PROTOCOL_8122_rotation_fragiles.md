# PROTOCOLE GELÉ §8.122 — Rotation des contrôles sur les paires FRAGILES (GSE181273, GSE184585)

Date de gel : 16 décembre 2026, ~18h20 EST (Montréal), AVANT toute
construction de CSV de rotation et avant tout run. Go de Zackary
16 déc. 2026 18h11 : « Rotation des contrôles sur les FRAGILES ».
Aucun paramètre ne change après les résultats. Le livre blanc N'EST
PAS édité dans ce chantier ; section autonome
`section_8.122_rotation_fragiles.md` + `PROVENANCE_8122.md` dans
`~/workspace/runs/pdac-v6/` ; fusion/PDF/poussées finales/Release
par le parent. YAML téléversé par le parent (navigateur).
Pipeline : `~/workspace/runs/biophysique-hp35/universal_v6.2.0_cohen.py`,
SHA-256 `f07567c48a5625060c6c4dd7dbed3dd2df915b5c24c91ed6e8a4b735e5ec3abf`
(jamais modifié ; re-vérifié avant/après le lot).
Builder de nuls gelé : `build_null_894.py`,
SHA-256 `298a7791b3c91cd4f9f4d49a077d0ffc5ed686fa43124be3168b2195fa3ce683`
(`--control` obligatoire, permutation de lignes entières).
`tlogNext-pdac-phase2`, `universal-log-research`, Kaggle : jamais touchés.

## 0. Les deux paires — verdicts FRAGILE à 200 nuls (règle §8.93 §4)

- **GSE181273 (§8.115)** : 61 PDAC stade I/II FFPE, ARN total
  SMARTer, TPM (GEO, Wang P, Huang S, Fudan Shanghai, PMID
  34631279). Réel maxsep 0,3932, rang 201/201, p95 0,3434,
  183/200 = 91,5 % sous le plancher 0,07 → FRAGILE. Flux CSV
  `pdac_8115_gse181273_fluxes.csv` SHA-256
  `e44cd3907e0e410b9659654c53b129e89de802d3952a9a514badd3fc13ca0c13`
  (dépôt commit 34687b47). Protocole §8.115 SHA-256
  `1e51ff273a9a65ea2bbf502745001fa1c7ba718190c2ffe7f78a5a92f1917ba7`.
  Graines §8.115 : 11601–11800 (+ s42).
- **GSE184585 (§8.99/§8.101)** : 82 tumeurs PDAC. Réel maxsep
  0,3712, p95 0,3014, 188/200 = 94,0 % sous le plancher, rang
  200/201 → FRAGILE. Flux CSV `pdac_899_gse184585_fluxes.csv`
  SHA-256 `07540af57ef27974178036ea333f4ad51d9a19e49d7993f1d997b80fe6b99d13`.
  Protocoles : §8.99 SHA-256
  `00f04748fe1d5416ffa47df467b878ab0c630afc6c7ba5a41090c4cea943057c` ;
  §8.101 (200 nuls) SHA-256
  `14e752c238fc4348222ac1f0c76b6a8b62c570927386846718dab5f998af22bf`.
  Graines §8.99/§8.101 : 9301–9500 (+ s42).
- Les 12 flux v4 (ordre gelé) : PGC, REG4, CLDN18, MUC17, MUCL3,
  CR2, KRT20, MUC2, GSTM1, CEACAM5, CLCA1, MUC16. L'axe KRAS
  (`step`) n'est jamais un flux.

## 1. Conception — 24 rotations

- **24 rotations** : chaque flux prend le rôle d'axe de contrôle à
  tour de rôle, sur chaque paire (12 flux × 2 paires).
  Numérotation gelée : rotations 0–11 = GSE181273, contrôles dans
  l'ordre v4 (0 PGC, 1 REG4, 2 CLDN18, 3 MUC17, 4 MUCL3, 5 CR2,
  6 KRT20, 7 MUC2, 8 GSTM1, 9 CEACAM5, 10 CLCA1, 11 MUC16) ;
  rotations 12–23 = GSE184585, même ordre de contrôles.
- **Construction (mécanique §8.44 dédoublonnée, répliquée)** :
  CSV de rotation = colonne 0 = le flux de contrôle (nom du flux,
  valeurs réelles), lignes ordonnées par le flux de contrôle
  croissant, puis les 11 autres flux dans l'ordre v4. Le flux de
  contrôle n'apparaît qu'une fois et n'est jamais parmi les flux
  analysés (règle du 21 nov. ; forme dédoublonnée §8.44, le doublon
  des 96 fichiers d'origine §8.32 n'est pas reproduit).
  Tri **stable** : à valeurs égales du contrôle, l'ordre d'origine
  du CSV de paire est conservé (ordre KRAS croissant) — adaptation
  nommée : §8.44 héritait de l'ordre des CSV de rotation v6.1
  (tri pandas `sort_values` stable par défaut) ; ici le tri stable
  est explicite et vérifié.
  Aucune valeur recalculée, imputée ni mise à l'échelle : les
  valeurs sont celles du CSV de paire, réordonnées.
  Constructeur : `build_rotations_8122.py` (nouveau fichier,
  SHA consigné au rapport ; vérifie SHA des CSV de paire,
  unicité du contrôle, ordre croissant, multiset des lignes
  identique au CSV de paire, 0 NaN).
- **Invocation pipeline** : identique à §8.44 —
  `python3 universal_v6.2.0_cohen.py --input <csv> --mode fast --output <dossier>`,
  sans `--control` : le pipeline retient la première colonne
  numérique comme contrôle (repli documenté dans le journal
  §8.44 : « controles retenus=['CLCA1'] ») et la première colonne
  hors contrôles comme cible (PGC, sauf rotation PGC où le cas
  diagonal bascule sur REG4, signalé par le pipeline). Ce
  comportement est celui de §8.44 ; il est nommé ici, pas modifié.
- **Rotation 0 au sens de la comparaison (contrôle = axe KRAS
  `step`)** : les runs existants §8.115 (GSE181273) et
  §8.99/§8.101 (GSE184585), 200 nuls chacun, sont réutilisés tels
  quels comme point de comparaison, nommés — aucun re-run.
- **Réels** : 1 run v6.2 fast par rotation neuve (24 réels),
  en local.
- **Nuls** : 200 par rotation neuve, `build_null_894.py
  --control <flux de contrôle>`. **Graines gelées** : rotation r
  (0..23) → graines `13001 + r*200` à `13200 + r*200`
  (r=0 : 13001–13200 ; r=23 : 17601–17800). Graines neuves, sans
  recouvrement avec les graines de découverte des paires
  (11601–11800, 9301–9500) ni avec les lots §8.113–§8.120
  (11401–12600) — vérifié par arithmétique exacte au rapport.
- **Lieux** : GitHub Actions 195 graines par rotation (les 195
  dernières du bloc) + **ancre locale 5 graines par rotation**
  (les 5 premières du bloc : `13001+r*200` à `13005+r*200`,
  120 runs locaux) pour contrôle d'équivalence de lieu.
  Workflow : `pipeline-nulls-lot-8122-rotations.yml`, matrice
  rotation (0–23) × bloc de graines (13 blocs de 15 = 195),
  artefacts `master_results.json.gz`, rétention 7 jours,
  déclenchement manuel uniquement. Flux CSV des 24 rotations
  poussés dans le dépôt (`data_flux/`) avant le workflow,
  vérification bit à bit, SHA vérifiés sur le runner.
- **Porte d'équivalence (avant le lot)** : le workflow commence
  par un job porte qui construit le nul rotation 0, graine 13001
  sur le runner et compare son SHA-256 au SHA local gelé dans le
  YAML (nul construit localement avant le gel du YAML). Écart ≠ 0
  → le job porte échoue et la matrice ne démarre pas (`needs`) ;
  STOP et rapport. Même porte pour les 24 CSV de rotation et le
  builder (SHA vérifiés sur le runner).
- Dossiers jamais écrasés, lanceur local reprenable (saute un run
  dont `master_results.json` existe), systemd-run chemins
  absolus `/home/hatch`, journal `lot_8122.log`. Exit 0 exigé ;
  échec rapporté tel quel.

## 2. Lecture gelée (écrite avant les runs)

- **Verdict par rotation** : règle §8.93 §4 inchangée, plancher
  0,07 — SOLIDE si réel > p95 des 200 nuls ET ≥ 95 % des nuls
  sous le plancher ; FRAGILE si réel > médiane mais ≤ p95, ou
  50–95 % sous le plancher ; NON si réel ≤ médiane ou < 50 %.
  Percentile linéaire numpy, rang /201.
- **Lecture en chaîne causale** (règle du 10 nov., correction
  16h37) : **aucun consensus exigé entre rotations** ; l'ordre
  des seuils et des verdicts entre rotations est de
  l'information. Une rotation qui renforce le verdict
  (FRAGILE → SOLIDE) désigne un flux de contrôle qui porte le
  pas ; une rotation qui l'affaiblit désigne une dépendance ;
  un flux non monotone en contrôle donnant un seuil différent
  est de l'information, pas une erreur (règle du 21 nov.).
  Plusieurs seuils critiques peuvent se succéder en chaîne
  causale : on lira l'ordre de réaction (seuils F1/F2 avant/après
  seuil de chaque rotation) plutôt qu'un vote.
- **Registre ordinaire inchangé (8/20) quel que soit le
  résultat** : les rotations analysent des paires existantes,
  elles ne créent pas de paires nouvelles. Aucune lecture « la
  paire devient SOLIDE » au registre — seulement « sous le
  contrôle X, le verdict de rotation est SOLIDE ».
- **MC en secondaire seulement, jamais seul** : maxsep
  principal ; batterie complète par rotation (MC, seuils sur
  tous les flux analysés, F1/F2 avant/après seuil, stabilité,
  Delta, L7a/L7b, falsification, Q1–Q6, 29 estimateurs,
  4 tests de bruit — extraits quand le JSON les porte, sinon
  nommés non extractibles).
- **Limite nommée d'avance** : 24 rotations × 200 nuls =
  comparaisons multiples **descriptives** ; aucun claim FWER
  confirmatoire sur l'ensemble des rotations ; chaque rotation
  est jugée sur sa propre preuve à 200 nuls. Un renforcement
  isolé parmi 24 rotations ne sera pas lu comme une preuve
  confirmatoire de la paire ; il désignera un flux à tester
  ensuite sous protocole neuf.
- Analyse uniquement (« les données montrent »), jamais
  prédiction, aucune affirmation clinique. Pipeline aveugle à
  T/Tc ; contrôle jamais flux analysé.

## 3. Extraction et vérification

- maxsep = `run_pipeline.threshold_metadata.threshold_optimization.best_config.metrics.max_separation`.
  MC secondaire = 0,3·s_norm + 0,3·stability + 0,2·robustness +
  0,2·sharpness.
- Extraction : `extract_8122.py` (refuse un lot incomplet :
  24 réels + 24×200 nuls). Table `table_8122_rotations.csv`
  (24 lignes + 2 lignes de comparaison `step` §8.115/§8.101
  nommées comme réutilisées).
- Vérification indépendante : `verify_8122_independent.py`,
  ré-extraction indépendante des 4 824 scores, écart 0 exigé
  avant verdict (les écarts flottants ≤ 1e-15 sur les percentiles
  sont nommés, pas masqués).
- Tests directs compagnons (ne décident pas) : Spearman de
  chaque flux analysé contre le contrôle de la rotation,
  Δρ médian, flux positifs.

## 4. Livrables

- `PROTOCOL_8122_rotation_fragiles.md` (ce fichier, gelé, SHA).
- `build_rotations_8122.py` + 24 CSV de rotation + SHA.
- `pipeline-nulls-lot-8122-rotations.yml` (prêt à téléverser).
- `extraction_8122.json`, `table_8122_rotations.csv`,
  table des 4 800 nuls.
- `section_8.122_rotation_fragiles.md` (langage simple d'abord,
  guide de lecture + glossaire, chaque nombre avec
  question/faire/exemple/sens/non-sens, seuils sur tous les
  flux, aucun détail retiré).
- `PROVENANCE_8122.md` : sources/URL, nature des lignes,
  production des valeurs, SHA recalculés, ce qui manque.
- Aucune fusion/PDF/Release dans ce chantier (parent).

## 5. Arrêt

Porte d'équivalence échouée, SHA de CSV de paire ≠ gel, exit ≠ 0
non résolu, écart de vérification ≠ 0 : arrêt, rapport honnête,
aucun verdict inventé.
