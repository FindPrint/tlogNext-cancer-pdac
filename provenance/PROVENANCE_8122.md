# PROVENANCE §8.122 — Rotation des contrôles sur les paires FRAGILES

Section : `section_8.122_rotation_fragiles.md` (SHA-256
`874ebf494b078e07…`, 934 lignes). Protocole gelé :
`PROTOCOL_8122_rotation_fragiles.md`, SHA-256
`89115c2dff971a21565277168a63f851440e61ee8e022540603dff58c7bf02a9`,
gelé 16 déc. 2026 ~18h20 EST avant toute construction et
tout run. Go de Zackary : 16 déc. 2026 18h11, « Rotation
des contrôles sur les FRAGILES ».

## Sources des données (paires réutilisées, aucune donnée nouvelle)

- **GSE181273** (§8.115) : 61 PDAC stade I/II FFPE, ARN
  total SMARTer, TPM, GEO (Wang P, Huang S, Fudan
  Shanghai, PMID 34631279). Flux CSV
  `pdac_8115_gse181273_fluxes.csv`, SHA-256
  `e44cd3907e0e410b9659654c53b129e89de802d3952a9a514badd3fc13ca0c13`
  (dépôt commit 34687b47). Protocole §8.115 SHA-256
  `1e51ff273a9a65ea2bbf502745001fa1c7ba718190c2ffe7f78a5a92f1917ba7`.
  Extraction réutilisée pour la ligne `step` :
  `extraction_8115.json` (réel maxsep 0,3932139123334022,
  200 nuls graines 11601–11800).
- **GSE184585** (§8.99/§8.101) : 82 tumeurs PDAC. Flux
  CSV `pdac_899_gse184585_fluxes.csv`, SHA-256
  `07540af57ef27974178036ea333f4ad51d9a19e49d7993f1d997b80fe6b99d13`.
  Protocoles §8.99 SHA-256 `00f04748fe1d5416ffa47df467b878ab0c630afc6c7ba5a41090c4cea943057c`,
  §8.101 SHA-256 `14e752c238fc4348222ac1f0c76b6a8b62c570927386846718dab5f998af22bf`.
  Extraction réutilisée : `extraction_8101.json` (réel
  maxsep 0,3711595754919634, 200 nuls graines 9301–9500).
- Nature des lignes : tumeurs mesurées (expression
  instrumentale), une ligne par tumeur. Aucune valeur
  recalculée, imputée ni mise à l'échelle dans les CSV de
  rotation : valeurs des CSV de paire réordonnées par tri
  stable sur le flux de contrôle (multiset des lignes
  vérifié identique, 0 NaN).

## Construction des rotations

- Constructeur `build_rotations_8122.py`, SHA-256
  `4ae657e41c31b1d5eb3bb1200783e4fa14af85115fdb35dc7abdc3fc252d674f`.
  24 CSV `pdac_8122_<paire>_rot_<contrôle>.csv`, SHA dans
  `rotations_8122_sha.json` (SHA-256 du fichier
  `670d5ade20a8e49a…`) ; poussés dans le dépôt
  `FindPrint/tlogNext-cancer-pdac` (`data_flux/`), commit
  `c36dca5c4b248b158837ae8cc642c6ddf1348b86`, vérification
  bit à bit distante 3/3. Mécanique §8.44 dédoublonnée
  répliquée ; tri stable explicite = adaptation nommée
  (à valeurs égales du contrôle, ordre KRAS d'origine
  conservé). Le contrôle n'apparaît qu'une fois et n'est
  jamais analysé.
- Invocation pipeline identique §8.44 : sans `--control`,
  première colonne numérique = contrôle, première colonne
  hors contrôle = cible (PGC ; cas diagonal PGC → REG4,
  signalé par le pipeline). Comportement nommé, non
  modifié.

## Pipeline, builder, graines

- Pipeline v6.2 `universal_v6.2.0_cohen.py`, SHA-256
  `f07567c48a5625060c6c4dd7dbed3dd2df915b5c24c91ed6e8a4b735e5ec3abf`,
  jamais modifié (re-vérifié après le lot : identique).
  `--mode fast`. Déterministe (gigue L5 = 0).
- Builder de nuls gelé `build_null_894.py`
  (`nulls_lot_next/scripts/`), SHA-256
  `298a7791b3c91cd4f9f4d49a077d0ffc5ed686fa43124be3168b2195fa3ce683`,
  `--control` obligatoire, permutation de lignes entières.
- Graines neuves : rotation r → 13001+r·200 à
  13200+r·200 (r=0 : 13001–13200 ; r=23 : 17601–17800).
  Aucun recouvrement avec 11601–11800, 9301–9500,
  11401–12600 (arithmétique exacte : blocs disjoints).
  Par rotation : 5 premières graines = ancres locales,
  195 dernières = GitHub Actions.

## Runs et venues

- GitHub Actions : workflow
  `.github/workflows/pipeline-nulls-lot-8122-rotations.yml`.
  Run 1 `49929779849` : porte d'équivalence réussie (nul
  r0 s13001 reconstruit sur le runner identique octet à
  octet au nul local, SHA-256
  `116af75477a1107604ee5a1607a623e57dafb38bcb3ca769c39fff271ec1cf48`),
  matrice unique 312 jobs refusée par GitHub (limite 256
  jobs/matrice), aucun run démarré dans la matrice
  refusée. **Déviation mécanique nommée** : matrice
  scindée `nulls-a` (rotations 0–11) / `nulls-b`
  (rotations 12–23), 156 jobs chacune, toutes deux
  `needs: porte` ; graines, entrées SHA-vérifiées,
  builder et porte inchangés. Fichier corrigé
  `pipeline-nulls-lot-8122-rotations-fix.yml`, SHA-256
  `074dcbe4a944c2c4dd7ee9a77e9f05d54cd92a00bc0df8718bd31fca5f4f54ce`,
  en place au commit
  `cb38151d497a20adbf2ea4938a96ad06441481e3` (téléversement
  puis renommage sans modification de contenu, confirmé
  par GitHub). Run 2 `49932351513` : Success 313/313
  (porte + 312 jobs), artefacts `master_results.json.gz`
  (15 runs par artefact, rétention 7 jours).
- Local : unité `pdac-8122-local`, lanceur reprenable
  `run_lot_8122.sh`, journal `lot_8122.log` : 144/144
  (24 réels + 120 ancres), vérifié par comptage exact
  des `master_results.json` attendus.
- **Workflow complément non exécuté** : pendant la
  contention CPU locale mesurée (~8 runs/h, 20/144 en
  ~2h08, redémarrages 23h36 et 01h43 UTC le 17 déc.), un
  workflow `pipeline-nulls-lot-8122-complement.yml` a été
  préparé (fichier local dans `runs/pdac-v6/`) pour
  exécuter les 144 runs du périmètre local sur GitHub.
  Il n'a pas été téléversé dans le dépôt (API contents
  GitHub : 404 sur
  `.github/workflows/pipeline-nulls-lot-8122-complement.yml`,
  vérifié 17 déc. ~14h35 UTC ; la liste des runs n'a pas
  pu être vérifiée ensuite, limite API 403 atteinte —
  limite nommée) et aucun artefact complément n'existe
  sur disque (0 dossier `results_fast_gha_8122_*` sans
  `_nul_s`). Le lot local a terminé 144/144 : venue
  réelle = 144 locaux + 4 680 GitHub run 49932351513.
  Le texte initial d'`extract_8122.py` décrivait le
  complément comme exécuté ; corrigé avant extraction
  (docstring + champ `deviation_venue`), aucun score
  affecté : la règle de venue « dossier local si présent »
  sélectionne les 144 dossiers locaux.
- Redémarrages machine pendant le lot : absorbés par les
  lanceurs reprenables (dossiers jamais écrasés, reprise
  par saut des runs terminés) ; 0 run perdu.

## Téléchargement et décompression des artefacts

- **Incident de téléchargement nommé** : premier
  téléchargement navigateur des artefacts du run
  49932351513 = 312 fichiers zip contenant 298 artefacts
  uniques + 14 doublons (r20-b0, r21-b2…b12, r22-b0,
  r22-b1 en double ; manquants r2-b0 et r3-b0…b12).
  Re-téléchargement des 14 manquants le 17 déc.
  14h24–14h27 UTC (session `sess-3459151543`, copies dans
  `sess-1874117562`). Total sur disque : 326 zips.
- Déduplication par nom d'artefact
  (`dedup_artefacts_8122.py`, SHA-256 `3fec8865…`) :
  **312 artefacts uniques** (24 rotations × 13 blocs),
  aucun manquant, aucun inattendu, **14 doublons tous
  SHA-identiques** ; SHA-256 et tailles des 312 artefacts
  consignés dans `artefacts_8122_sha.json` (SHA-256
  `7a569e559b664865…`).
- Décompression reprenable (`decompress_extract_8122.sh`,
  SHA-256 `952d830a55ebeb17…`, journal
  `decompress_8122.log`) : première passe 235 unzip +
  77 sautés, 4 470 gunzip, validation STOP attendue
  (4 470/4 680, les 14 re-téléchargés étant arrivés après
  le démarrage) ; relance : 14 unzip + 312 sautés, 210
  gunzip ; validation finale **4 680/4 680
  `master_results.json` présents, 0 JSON invalide**.

## Extraction et vérification

- `extract_8122.py` (SHA-256 `036f6e313d652c7e…` après
  correction du texte de venue) : refuse un lot incomplet
  (exit 2 + compte des manquants) ; 4 824 scores extraits
  (maxsep =
  `threshold_optimization.best_config.metrics.max_separation`,
  MC secondaire = 0,3·s_norm + 0,3·stability +
  0,2·robustness + 0,2·sharpness, seuils, cascades F1/F2,
  phases avant/après par flux, signes de dérivées,
  L7a/L7b, falsification, Delta, Q1–Q6, signatures,
  Spearman compagnons). Sorties : `extraction_8122.json`
  (9 791 776 octets, SHA-256 `5baab72860725d99…`),
  `table_8122_rotations.csv` (SHA-256 `837e675fa7cb364e…`,
  24 rotations + 2 lignes `step` de comparaison nommées
  comme réutilisées), `table_8122_4800nuls.csv`
  (448 531 octets, SHA-256 `604bf806ad702e79…`).
- `verify_8122_independent.py` (SHA-256
  `c589157e34f190f85854b5c7b94457c9212b6b430b0e1bcab87b48d402705dd9`) :
  ré-extraction indépendante des 4 824 scores (percentiles
  linéaires écrits à la main, Spearman scipy, verdicts
  re-dérivés de §8.93 §4) : **écart 0** (`verification_8122.json`,
  SHA-256 `35d4e97ed71523d0…`) ; 2 écarts de percentiles
  flottants nommés (r13 pct 56,0 vs 56,00000000000001 et
  r17 58,0 vs 57,99999999999999, diff 7,1×10⁻¹⁵ — aucun
  verdict affecté).
- Règle de verdict appliquée sans déplacement : §8.93 §4,
  plancher 0,07, percentile linéaire numpy, rang /201.

## Ce qui manque / limites de provenance

- Tests de bruit : étiquette « Scores proxy complets
  indisponibles » sur les 24 runs réels — les 4 tests de
  bruit ne sont pas extractibles en verdicts par rotation
  dans ce lot (nommé, pas inventé). F1/F2 avant/après et
  signes de dérivées par flux sont extraits (annexe A de
  la section).
- Delta_tension rapporté descriptivement (Delta NON
  ÉLUCIDÉ, §8.103) ; L7b FRAGILE partout (non informatif
  depuis le 13 nov.).
- Égalités du contrôle : tri stable, ordre KRAS hérité
  dans les égalités (nommé en section) ; seuils bruts à
  0,0 pour r3/r8/r10 (valeur nulle majoritaire du
  contrôle).
- Liste des runs du workflow complément non vérifiable
  (limite API GitHub 403 le 17 déc.) ; l'absence du
  fichier workflow dans le dépôt (404) et l'absence
  d'artefacts complément sur disque sont les faits
  vérifiés.
- Aucune donnée nouvelle collectée ; aucune affirmation
  clinique ; analyse uniquement. Registre ordinaire
  inchangé 8/20 (gel §2).
- Publication (fusion au livre blanc FR/EN, PDF,
  poussées, Release v6.2-8.122 avec checkpoints) : par le
  parent après ce rapport — non faite dans ce chantier.
