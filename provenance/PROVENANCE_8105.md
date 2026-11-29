# PROVENANCE §8.105 — Consolidation GSE313117 à 200 nuls (28 novembre 2026)

Provenance complète du lot §8.105 (phase B : extraction, agrégation,
verdict, section). Règle permanente : provenance toujours nommée —
source complète, nature des lignes, comment chaque valeur a été
produite, hachages des données, ce qui manque. Aucune valeur
inventée ; chaque nombre de la section §8.105 est relu depuis
`extraction_8105.json` ou depuis un fichier listé ici.

## 1. Source des données (données brutes) — reprise du §8.102

- **GSE313117** (GEO, essai PANCREAS, NCT04683315) : 79 tumeurs
  PDAC, matrice TPM corps entier, 24 416 gènes × 79 patients,
  0 NaN. Fichier local :
  `data/GSE313117_tpm_whole_transcriptome.csv.gz` (voir
  PROVENANCE_8102.md, SHA `991dda3d…9d3b` pour la provenance
  complète : téléchargement GEO, choix de la série, exclusion
  des PDX/xénogreffes, vérification d'indépendance contre
  GSE131050, remapping DPCR1 → MUCL3 vérifié 5/5, HGNC:21666).
- **CSV réel des flux** : `pdac_8102_gse313117_fluxes.csv`,
  SHA-256
  `6b83243f7ddf26ec2b206373b4f0afaa3808572e336079b4f0ceb0ea999224b7`,
  79 lignes × 13 colonnes (colonne `step` 0..78, ordre KRAS
  ascendant, puis 12 flux v4 : PGC, REG4, CLDN18, MUC17, MUCL3,
  CR2, KRT20, MUC2, GSTM1, CEACAM5, CLCA1, MUC16). Construit
  au §8.102 par `build_fluxes_8102_gse313117.py` (SHA
  `1d94cf39…`). Le réel n'a pas été re-couru ici : le run
  `results_fast_v62_8102_gse313117` est le même qu'au §8.102.
- **Valeurs KRAS** pour les tests directs : TPM KRAS relues
  depuis le supplément TPM ci-dessus, triées par ordre
  croissant (= ordre des lignes du CSV réel), même mapping que
  `extract_8102.py` (SHA `bbba0e44…`).

## 2. Protocole gelé

- `PROTOCOL_8105_gse313117_200nulls.md` (13 173 o), SHA-256
  `958462c7bb5e70317566695fdfbb62fe92b59bf9603e1c6359a15439df7c2523`,
  gelé 28 nov. 2026 13h25 EST (18h25 UTC), avant toute
  construction de nul et avant tout run du lot §8.105.
- Go de Zackary : « Oui, lance-la surtout sur GitHub »
  (28 nov. 2026 13h21 EST). Split gelé : 180 runs GitHub
  (blocs 0–17, graines 9521–9700) + 10 runs locaux (bloc 18,
  graines 9701–9710).
- Règle de verdict gelée : §8.93 §4, plancher 0,07 ; SOLIDE si
  réel > p95 des 200 nuls ET ≥ 95 % des nuls sous le plancher ;
  FRAGILE si réel > médiane mais ≤ p95, ou 50–95 % sous le
  plancher ; NON si réel ≤ médiane ou < 50 % sous le plancher.
  s42 exclu (nul de référence, §8.102 §4).
- Interdits respectés : aucun push GitHub, aucun déclenchement
  de workflow, aucune fusion dans le livre blanc, aucun PDF,
  aucune Release, aucune modification du pipeline, dépôts
  `tlogNext-pdac-phase2`, `universal-log-research` et Kaggle
  jamais touchés.

## 3. Nuls frais (graines 9521–9710)

- Builder gelé : `nulls_lot_next/scripts/build_null_894.py`,
  SHA-256
  `298a7791b3c91cd4f9f4d49a077d0ffc5ed686fa43124be3168b2195fa3ce683`,
  appelé avec `--control step`. Méthode inchangée (successeur
  de `build_null_893.py`, SHA `572b55bc…`, seul changement :
  `--control` obligatoire) : permutation de lignes entières
  (`rng = np.random.default_rng(graine)`,
  `perm = rng.permutation(n)`), colonne de contrôle (`step`)
  inchangée ; assertions (contrôle inchangé, mêmes lignes en
  multiset, 0 valeur manquante).
- Non-régression exigée par le protocole : reconstruire le nul
  s9511 avec 894 (`--control step`) et comparer octet à octet
  au fichier §8.102 existant — **RÉUSSIE en phase A-bis**,
  avant le lot (toute différence d'un octet aurait bloqué le
  lot).
- Disjonction des graines (arithmétique exacte, avant le gel) :
  9521–9710 ∩ 9511–9520 = VIDE ; ∩ 9311–9500 = VIDE ;
  ∩ 9301–9310 = VIDE ; ∩ 9111–9300 = VIDE ; ∩ {42} = VIDE.
- Nuls locaux (10) : construits par `build_nulls_8105.sh`
  (SHA
  `44b705255eac98a4532d00ddca021de965be3c4e24afbf58d6bb870e8bb1df1a`),
  SHAs dans `nulls_8105_local_sha256.json` (SHA
  `48e2367a873027dee9d9427d3f8858144d30ba0f05dd70fb17e1edf1d1037309`,
  10/10 construits, SHAs distincts).
- Nuls GitHub (180) : construits sur le coureur avec le même
  builder gelé (copie du dépôt `scripts/build_null_894.py`,
  SHA vérifié par lecture raw = `298a7791…` avant d'écrire le
  YAML) ; les CSV nuls eux-mêmes ne sont pas sur le disque
  local (même limite qu'au §8.98/§8.101) — leur identité
  repose sur le builder gelé + la formule des graines
  (`FIRST = 9521 + bloc*10`) + les vérifications SHA du
  workflow.
- Anciens nuls §8.102 (10) : dossiers
  `results_fast_v62_8102_gse313117_nul_s9511` … `s9520`,
  valeurs reprises de `extraction_8102.json` à 0,0 exact
  (s9518 : 0,4056, écart +0,0205, identique au §8.102).

## 4. Pipeline et runs

- Pipeline : `universal_v6.2.0_cohen.py`
  (`~/workspace/runs/biophysique-hp35/`), SHA-256
  `f07567c48a5625060c6c4dd7dbed3dd2df915b5c24c91ed6e8a4b735e5ec3abf`,
  vérifié avant (18h25:47Z) et après le lot local, jamais
  modifié. Mode `fast`, commande identique au §8.102.
- **Piste locale (10 runs, s9701–s9710).** Lanceur
  `run_lot_parallel2.sh` (tel quel, non modifié), 2 workers,
  `tasks_8105.txt`, logs `logs_8105/`, `systemd-run` (unité
  `v62-lot-8105`), hook `watch_8105.sh` (unité
  `v62-lot-8105-watch`, tour de 15 min). Journal
  `watch_8105.log` : 18h25:59Z 0/10 ; 18h41:11Z 8/10 ;
  18h56:15Z 10/10 TERMINÉE. 10/10 exit 0, 0 échec, ~31 min,
  0 redémarrage. Marqueur `LOT_8105_DONE` (10/10,
  2026-11-28T18:56:15Z, V6_SHA_OK).
- **Piste GitHub (180 runs, s9521–s9700).** Workflow
  `pipeline-nulls-lot-8105-consolidation.yml`, SHA-256
  `66c42d25efe7f5c3773eedaa1363c21fdc141a5aaa8c9c8868a4a4194555f587`
  (local = distant bit à bit, vérifié par lecture raw),
  commit `f7cdddf1` ; matrice `pair: [gse313117]` ×
  `block: [0..17]` (18 jobs) ; déclenchement manuel
  (`workflow_dispatch`) par le parent ; vérification SHA de
  v6.2 + CSV réel + builder avant de tourner ;
  `timeout-minutes: 120` ; artefacts
  `nulls-8105-gse313117-s9521-s9530` … `s9691-s9700` (18,
  `master_results.json.gz` seulement, rétention 7 jours).
  Run ID **46178766261**, 28 nov. 2026 18h59:22Z →
  19h27:57Z, **18/18 jobs `completed success`** (jobs de 13 à
  29 min, ~29 min pour 180 runs).
- **Récupération.** 18 zips téléchargés ~20h36–20h38 UTC
  dans `browser_downloads/sess-2560048003/` (18/18,
  `unzip -t` 18/18 OK) ; décompressés dans
  `results_fast_gha_8105_gse313117_nul_s<graine>/`
  (180/180 `master_results.json`, `gzip -t` 180/180 OK,
  0 corrompu).
- **Lot complet : 201/201 `master_results.json`** (1 réel +
  10 anciens + 10 locaux + 180 GitHub), tous JSON valides
  (0 invalide), vérifiés présents avant l'agrégation.
- **Ancre de recoupement local.** Nuls locaux : min 0,2161,
  max 0,3512, médiane 0,2828 ; nuls GitHub : min 0,0888, max
  0,4151, médiane 0,2356. Tous les 10 nuls locaux dans
  l'intervalle GitHub ; 10/10 écarts locaux > 0,07. Aucun
  effet plateforme visible sur le verdict.

## 5. Extraction et jugement

- Script : `extract_8105.py` (12 007 o), SHA-256
  `18a528b540b60b57516eecffd2d67c2fb70fcb25a614b12866fc3d162543e6e2`,
  adapté de `extract_8101.py` (SHA `5d623974…`) pour la
  structure et de `extract_8102.py` (SHA `bbba0e44…`) pour le
  mapping KRAS. Garde-fou : refuse d'agréger un lot incomplet
  (exit 2) — lancé seulement après les 201
  `master_results.json`.
- Sortie : `extraction_8105.json` (15 991 o), SHA-256
  `5f543dc611606c8fcf64b8854a7b6d178742046fcf728cc2d98180caffc9e000`.
  Table : `nulls_8105_gse313117_table.csv` (8 252 o),
  SHA-256
  `f91b76f7687fd450fad705948e3a73b1cbd25f11844b6e5a0df225968e735baa`,
  202 lignes (en-tête + réel + 200 nuls), même forme que
  `nulls_8101_gse184585_table.csv` (pistes : `8102` pour les
  10 anciens, `github` pour les 180, `local` pour les 10).
- **Contre-vérification indépendante** (seconde route,
  sous-processus séparé, chemin de lecture direct, sans le
  code de `extract_8105.py`) : les 201 `maxsep` relus un par
  un — **201/201, écart max 0,0, 0 écart non nul** (comme en
  §8.102, 11/11 à 0,0 exact).
- Chemin de lecture : `master_results.json` →
  `run_pipeline/threshold_metadata/threshold_optimization/best_config/metrics/max_separation`.
  MC pipeline = 0,3·s_norm + 0,3·stabilité + 0,2·robustesse +
  0,2·sharpness (formule réplique §8.93 ; facteur 0,8 non
  appliqué : w_size fast 80 ≥ n//10 = 7).
- **Verdict (règle gelée §8.93 §4, plancher 0,07) :
  SOLIDE.** Réel maxsep 0,4260950356607953 (seuil 17,9487) ;
  nuls (200) : min 0,0888, médiane 0,2374, p95 0,3470, max
  0,4151 ; % sous le plancher 96,5 % (193/200, il en fallait
  190) ; d contre médiane +0,1887 ; d contre p95 +0,0791 ;
  rang 201/201 ; 0 nul au-dessus du réel. Plus petit écart
  +0,0110 (s9667, 0,4151). Les 7 nuls au-dessus du plancher :
  s9667 (+0,0110), s9686 (+0,0160), s9576 (+0,0196), s9518
  (+0,0205), s9593 (+0,0222), s9618 (+0,0323), s9633
  (+0,0611) ; 8e nul s9556 à +0,0712.
- Rappel 10 nuls (§8.102) : médiane 0,2536, p95 0,3614,
  90,0 % (9/10), plus petit écart +0,0205 (s9518), rang
  11/11, verdict FRAGILE — le réel n'a pas bougé, la
  distribution a parlé.
- Scores compagnons (analyse seulement) : MC réel 0,3637
  (nuls : médiane 0,3363, p95 0,3965, min 0,3218, max
  0,5259 ; 20/200 au-dessus du réel — ne sépare pas) ;
  Delta réel 1,3785 ; falsification Δ vs nul 1,0426,
  significative (`is_significant_nonlinearity: true`) ;
  L7a up (confiance 0,3479) ; L7b FRAGILE (light) ; F1
  vitesse max 50,1368 ; F2 courbure max 20,5942 ; cascade T
  [0,0 ; 9,9485 ; 27,3583 ; 31,0890 ; 31,0890].
- Tests directs : Spearman flux vs KRAS (même CSV, mêmes
  valeurs qu'au §8.102, re-vérifiées à 0,0 exact) : PGC
  −0,010 ; REG4 +0,034 ; CLDN18 +0,070 ; MUC17 +0,385 ;
  MUCL3 +0,070 ; CR2 +0,263 ; KRT20 +0,427 ; MUC2 +0,406 ;
  GSTM1 +0,105 ; CEACAM5 +0,410 ; CLCA1 +0,351 ; MUC16
  +0,416. Δρ médian +0,3070 ; flux positifs 11/12.

## 6. Registre A2-distrib (lectures, pas mise à jour)

- Le registre A2/LOO appartient au coordinateur (§8.99.4) ;
  ce chantier ne met à jour AUCUN registre : il publie le
  verdict à 200 nuls de GSE313117 et les lectures comptables
  possibles, à charge pour le coordinateur (parent) de
  trancher à la fusion.
- État avant (§8.102) : A2-distrib 5/16 paires PDAC (6/16
  avec HP35) ; A2 classique 12/17 ; LOO pire cas classique
  11/16.
- **Lecture après §8.105 (protocole §5) : A2-distrib 6/16
  PDAC (7/16 avec HP35).** A2 classique inchangé 12/17
  (s42 déjà compté au §8.102) ; LOO pire cas classique
  inchangé 11/16. LOO distrib (convention §8.98.5, retirer
  un SOLIDE) : 6/16 avec HP35 ((7−1)/(17−1)), 5/15 paires
  PDAC seules ((6−1)/(16−1)).
- **Note sur le dénominateur** (voir §8.105.7) : le protocole
  gelé §5 compte le dénominateur 16 (l'ensemble à 200 nuls
  avant ce lot) ; sous la convention du tableau §8.101.7
  (dénominateur = nombre total de paires à 200 nuls,
  désormais 17 avec GSE313117), les lectures seraient 6/17
  (PDAC seules) et 7/17 (en comptant HP35). Les deux lectures
  sont consignées ; tranche au parent à la fusion.
- C3 reste levée (§8.71) — ce lot ne la re-teste pas.

## 7. Fichiers du chantier (avec SHA-256)

| Fichier | Taille | SHA-256 (début) |
|---|---|---|
| `PROTOCOL_8105_gse313117_200nulls.md` | 13 173 o | `958462c7…c2523` |
| `build_null_894.py` (dans `nulls_lot_next/scripts/`) | — | `298a7791…e683` |
| `build_nulls_8105.sh` | — | `44b70525…` |
| `nulls_8105_local_sha256.json` | — | `48e2367a…` |
| `pipeline-nulls-lot-8105-consolidation.yml` | — | `66c42d25…` |
| `extract_8105.py` | 12 007 o | `18a528b5…` |
| `extraction_8105.json` | 15 991 o | `5f543dc6…` |
| `nulls_8105_gse313117_table.csv` | 8 252 o | `f91b76f7…` |
| `section_8.105_consolidation_gse313117_200nuls.md` | 555 lignes | `1e017e85…` |
| `PROVENANCE_8105.md` (ce fichier) | — | (SHA dans le rapport du chantier) |

Pipeline v6.2 (jamais modifié) : SHA-256
`f07567c48a5625060c6c4dd7dbed3dd2df915b5c24c91ed6e8a4b735e5ec3abf`.
CSV réel : SHA-256
`6b83243f7ddf26ec2b206373b4f0afaa3808572e336079b4f0ceb0ea999224b7`.
18 zips GitHub : `browser_downloads/sess-2560048003/`
(18/18, `unzip -t` 18/18 OK). 180 dossiers
`results_fast_gha_8105_gse313117_nul_s<graine>/` (180/180
`master_results.json`, `gzip -t` 180/180 OK). 10 dossiers
`results_fast_v62_8105_gse313117_nul_s9701` … `s9710`
(10/10 exit 0). 10 dossiers
`results_fast_v62_8102_gse313117_nul_s9511` … `s9520`.

## 8. Nature des lignes et ce qui manque

- **Nature des lignes.** Le CSV réel : 79 tumeurs PDAC,
  12 flux d'expression tumorale (log2 TPM, ordre KRAS
  ascendant — un axe d'analyse, pas un temps). Les nuls :
  permutations de lignes entières du même CSV (mêmes valeurs
  en multiset, ordre détruit, colonne `step` inchangée) —
  des nuls de permutation, pas des réplications
  indépendantes : le verdict mesure la position du réel dans
  cette distribution précise de 200 permutations.
  Les `master_results.json` : sorties mesurées du pipeline
  v6.2 (mode fast), pas des valeurs humaines.
- **Ce qui manque (nommé).** Les CSV des 180 nuls GitHub ne
  sont pas détenus localement (identité par builder gelé +
  formule des graines + vérifications SHA du workflow).
  L'histogramme réel contre nuls n'existe pas en PNG (manque
  nommé au §8.104, chantier séparé). Le dénominateur
  A2-distrib (16 selon le protocole §5, 17 selon la
  convention §8.101.7) attend la tranche du parent à la
  fusion. Aucun jugement clinique : ce lot porte sur
  l'instrument, pas sur un remède.
