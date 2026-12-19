# PROVENANCE §8.123 — CLDN18 comme contrôle sur les paires SOLIDES, bras couple REG4

Date : 18 décembre 2026. Protocole gelé : `PROTOCOL_8123_cldn18_solides.md` (SHA-256 `5da635016403e5b1486275401cda585d64bf1d728e47e6a90304483346fd38c2`), gelé le 18 déc. 2026 à 06h22 EST, avant toute construction de CSV de rotation et avant tout run §8.123, sur le go de Zackary du 18 déc. 06h19.

## Sources des données

Chaque rotation dérive d'un CSV de flux source déjà gelé dans le registre (aucune valeur recalculée, imputée ni mise à l'échelle ; réordonnancement seulement, contrôle en colonne 0, tri stable) :

| Rotation | Paire | Contrôle | n | CSV de rotation (SHA-256) | CSV source (SHA-256) |
|---|---|---|---|---|---|
| 0 | tcga_v4 | CLDN18 | 178 | `pdac_8123_tcga_v4_rot_cldn18.csv` (`46c6c006265d7b61fa4ee17fc44c411cb068621875d2173a4f5444d688854a28`) | `pdac_tcga_fluxes_v4.csv` (`e7a2adaba5a0ef6858b665251d56d40a26eb9edd116370bf2c686c752213a0b0`) |
| 1 | icgc | CLDN18 | 70 | `pdac_8123_icgc_rot_cldn18.csv` (`e4ed54c2abb1295efaa7e2da25b462f90651ee315725770e26c9972e27bd31f4`) | `pdac_icgc_fluxes.csv` (`710d41e55d32360b95f81113579eac4b6de023130b77410bd9ac3df906b61941`) |
| 2 | gse57495 | CLDN18 | 63 | `pdac_8123_gse57495_rot_cldn18.csv` (`f3f4c93135882ab5c91566d1b51a03cad00522abd973c82e52ca72b03dc0d2b0`) | `pdac_879_geo57495_fluxes.csv` (`224f98eb9cc7092e05b490b1e053edd14793e3def147890be0bab567630bb51c`) |
| 3 | gse313117 | CLDN18 | 79 | `pdac_8123_gse313117_rot_cldn18.csv` (`f64db6cc2d562fe49493c0ac8c9ba87ec189352025804f0c334314a98fea5fb3`) | `pdac_8102_gse313117_fluxes.csv` (`6b83243f7ddf26ec2b206373b4f0afaa3808572e336079b4f0ceb0ea999224b7`) |
| 4 | gse310252 | CLDN18 | 118 | `pdac_8123_gse310252_rot_cldn18.csv` (`0063fea2a1fa225d2b6a6aac82e79ce70bf030ae89705e6d1dbd2fb5a846c557`) | `pdac_8109_gse310252_fluxes.csv` (`32e874537fc6de7ff3120d5882e24bed1c1e30c47bf664014ebbdc8a0e2a19ed`) |
| 5 | tcga_v4 | REG4 | 178 | `pdac_8123_tcga_v4_rot_reg4.csv` (`6740f2e99a60d991743cbb0d71ee9c4f903c76ae08c85662b5d7e07c6b74c903`) | `pdac_tcga_fluxes_v4.csv` (`e7a2adaba5a0ef6858b665251d56d40a26eb9edd116370bf2c686c752213a0b0`) |
| 6 | icgc | REG4 | 70 | `pdac_8123_icgc_rot_reg4.csv` (`efa83dfe339050642104ed82ed0cdb99032caf4c0ac6315676bea2ab9933a995`) | `pdac_icgc_fluxes.csv` (`710d41e55d32360b95f81113579eac4b6de023130b77410bd9ac3df906b61941`) |
| 7 | gse57495 | REG4 | 63 | `pdac_8123_gse57495_rot_reg4.csv` (`3c9018d484cec164705b057259cc58facec622671aca928c866663eed611096d`) | `pdac_879_geo57495_fluxes.csv` (`224f98eb9cc7092e05b490b1e053edd14793e3def147890be0bab567630bb51c`) |
| 8 | gse313117 | REG4 | 79 | `pdac_8123_gse313117_rot_reg4.csv` (`4f49e6018c1be90dada84da212daeabdf791e460c9602ae9ff3deeef627c852f`) | `pdac_8102_gse313117_fluxes.csv` (`6b83243f7ddf26ec2b206373b4f0afaa3808572e336079b4f0ceb0ea999224b7`) |
| 9 | gse310252 | REG4 | 118 | `pdac_8123_gse310252_rot_reg4.csv` (`404d808af18dae5f907f914b14f09f872f5aa7e02c151ffcf823e62ac42ce4d8`) | `pdac_8109_gse310252_fluxes.csv` (`32e874537fc6de7ff3120d5882e24bed1c1e30c47bf664014ebbdc8a0e2a19ed`) |
| 10 | immune_tcga | CLDN18 | 178 | `pdac_8123_immune_tcga_rot_cldn18.csv` (`d1099c96b7d300ac040b6bf9f93079d70fd231ccc6043ec4967b6b0d5ab2772c`) | `pdac_immune_tcga_fluxes.csv` (`66dbb672ea2a305ea67b51be3f9522a47e5003425f271c9cc4f42bc0427bbd2e`) |
| 11 | parp_tcga | CLDN18 | 178 | `pdac_8123_parp_tcga_rot_cldn18.csv` (`410bea5506d05874f2c7333c2c708cd7dee01b027273ad098dd36de83cb54321`) | `pdac_tcga_fluxes_parp.csv` (`c9549b68280b2f4ca3d9b62020efa21ab97249b10e176de87ec528a0258c4309`) |

Nature des lignes : chaque ligne est un échantillon tumoral de la cohorte nommée ; les valeurs sont les flux d'expression du CSV source de la paire (mesures instrumentales d'origine, telles que gelées dans le registre PDAC), réordonnées par le contrôle croissant. Pour les rotations 10–11, la colonne CLDN18 vient de la jointure par code-barres d'échantillon depuis le jeu v4 (valeurs résiduelles, correction de pureté), auditée par `audit_8123_alignement.py` (reconstruction exacte des trois CSV, écart maximal 1,8×10⁻¹⁵ ; l'ordre v4 diffère de l'ordre brut sur 145/178 positions — un import par position aurait désaligné la majorité des tumeurs). Les flux analysés immunitaires/PARP sont en log2(RSEM+1) brut ; le mélange d'échelles est celui du design, nommé.

Comparaisons `step` réutilisées (aucun re-run) : §8.98 `nulls_lot_next/nulls_lot_next_table.json` (TCGA_v4, ICGC, GSE57495, IMMUNE_TCGA, PARP_TCGA ; valeurs publiées arrondies à 4 décimales) ; §8.105 `extraction_8105.json` (GSE313117) ; §8.110 `extraction_8110.json` (GSE310252). Seuils `step` lus dans les runs réels d'origine (`results_fast_v62_tcga_v4`, `results_fast_v62_icgc`, `results_fast_v62_879_geo57495`, `results_fast_v62_8102_gse313117`, `results_fast_v62_8109_gse310252`, `results_fast_v62_immune_tcga`, `results_fast_v62_parp_tcga`), identité vérifiée par metadata.csv_path + contrôle `step` + maxsep égal au réel publié (7/7).

## Production des valeurs

- Pipeline : `universal_v6.2.0_cohen.py` v6.2, SHA-256 `f07567c48a5625060c6c4dd7dbed3dd2df915b5c24c91ed6e8a4b735e5ec3abf`, jamais modifié, invocation `--mode fast` sans `--control` (première colonne numérique = contrôle, première colonne hors contrôle = cible : PGC rotations 0–9, CD8A rotation 10, PARP1 rotation 11). Le contrôle n'est jamais parmi les flux analysés.
- Nuls : `build_null_894.py`, SHA-256 `298a7791b3c91cd4f9f4d49a077d0ffc5ed686fa43124be3168b2195fa3ce683`, permutation de lignes entières, colonne de contrôle inchangée. Graines gelées : rotation r → 18001 + r×200 à 18200 + r×200 (r=0 : 18001–18200 ; r=11 : 20201–20400), fraîches, sans recouvrement avec §8.122 (13001–17800) ni avec les graines de découverte des paires.
- Lieux : GitHub Actions run 50285632563 (dépôt FindPrint/tlogNext-cancer-pdac, workflow `pipeline-nulls-lot-8123-rotations`, commit f569be3, déclenché 18 déc. 2026 06:27 EST, terminé avec succès en 6h52m46s ; porte d'équivalence passée — SHA des entrées + nul r0 s18001 identique octet à octet au local, SHA gelé `7142a519…` ; 157/157 jobs réussis, 0 échoué, 156/156 artefacts, 157 warnings Node.js 20 deprecated seulement) pour les graines 18006+r×200 à 18200+r×200 (195 par rotation, 13 blocs de 15) ; ancre locale (12 réels + graines 18001+r×200 à 18005+r×200, 72 runs) terminée 72/72 le 18 déc. 2026 à 20:15:44 UTC, journal `lot_8123.log`.
- Téléchargement : 156 artefacts `nulls-8123-r{0..11}-b{0..12}` par navigateur en 8 lots (20+20+20+20+20+20+20+16), recompte des uniques à chaque lot (156/156, 0 doublon), intégrité zip vérifiée 156/156, extraction 2 340 `master_results.json.gz` décompressés en `master_results.json` (le .gz d'origine est conservé). Consolidation : `consolidation_8123.json`.
- Extraction : `extract_8123.py` (refuse un lot incomplet : 2 412 scores exigés), maxsep = `run_pipeline.threshold_metadata.threshold_optimization.best_config.metrics.max_separation`, MC = 0,3·s_norm + 0,3·stability + 0,2·robustness + 0,2·sharpness (secondaire). Verdicts : règle §8.93 §4, plancher 0,07, percentile linéaire numpy, rang /201. Vérification indépendante : `verify_8123_independent.py` (percentiles écrits à la main, Spearman scipy) — 2 412/2 412 scores, écart 0, 0 écart de percentile (`verification_8123.json`).

## Incidents nommés

- Quota disque du home atteint le 18 déc. en après-midi (« Disk quota exceeded » sur /home/hatch malgré 48 Go libres sur le filesystem) : blocage des téléchargements navigateur après 3 artefacts et échec rc=120 d'un run d'ancre (s20004). Levé par suppression de 5 sessions anciennes de téléchargements navigateur redondantes (~8 Go : sess-1874117562 zips §8.122 déjà extraits et publiés, sess-1729575752, sess-4076545776, sess-3442055782, sess-1042260626 — copies de transport de campagnes consolidées ; aucun checkpoint, aucun résultat extrait supprimé). Après levée : 156/156 artefacts téléchargés, ancre récupérée sans refaire aucun run terminé.
- Redémarrages machine répétés pendant le lot (dont 18:45 et 19:24 UTC le 18 déc.) : lanceur reprenable, aucun checkpoint perdu, aucun run terminé refait.
- Aucun job GitHub relancé ; aucun autre run touché ; `tlogNext-pdac-phase2` et Kaggle jamais touchés.

## Empreintes SHA-256 (recalculées à la production de ce fichier)

| Fichier | SHA-256 |
|---|---|
| `PROTOCOL_8123_cldn18_solides.md` | `5da635016403e5b1486275401cda585d64bf1d728e47e6a90304483346fd38c2` |
| `audit_8123_alignement.py` | `ec300882c31c30e9a5606ec709a598b5a03e03dfc1572b1c9bb25390b9bbac23` |
| `audit_8123_alignement.json` | `efb47a188947235ea547354578927cdf466c487c5d053757b1cf678fff67c072` |
| `alignement_8123_tcga.csv` | `6bd236375b3d9b5dd1276e3735f9816a22c2fc44bf4d7a026039d74e071e0bb0` |
| `build_rotations_8123.py` | `934e16d08808f00c69aaa457580508d3c2aea59090bd9cd87387e1602315afb5` |
| `rotations_8123_sha.json` | `741f7db6a22b45484eafd67892b04cb44bcf56fcae6979ac2b7263f2b508697f` |
| `pipeline-nulls-lot-8123-rotations.yml` | `6049605da1ac0a185e23079f7ab4da0e76632db62692a98241c2bd12ceb3f9df` |
| `consolidate_8123.py` | `75ffe935511c3a2c84fbe89f6df3e95e2f50cb51614077618ede0b84dd6e4600` |
| `consolidation_8123.json` | `55e96b6b75856b3099ce3afd3647d7248dff5efa3a47fd357649fb0666bc1dec` |
| `extract_8123.py` | `82723737a8b872da2756f9b1226f286740c75c642c3a1dccf9aba3ce01cbd268` |
| `extraction_8123.json` | `f92c1d74c85d85cb2c9280ea418e6c3cb8ae9c5b52d639fc5863ff538522a353` |
| `table_8123_rotations.csv` | `269af46014162e54e91b25521af1218012d710d11e5687919148ca2a27d58438` |
| `table_8123_2400nuls.csv` | `53c49dc0995c2454460b375035cb901f17c4eb3a61f8fffabc4aea155bb5864b` |
| `verify_8123_independent.py` | `c4283b09c565ee6fa0f8a6138d41ddaa27f9992c201a65c5993b297c06207e01` |
| `verification_8123.json` | `69c011c8d5f06899cc85c00f6d165cc554393bd0be2d5b5b60d291671884698a` |
| `section_8.123_cldn18_solides.md` | `7b7802b01d76c4d2337fd04d020b2884fa4a5b2c95733050022fc6f02c6e031f` |

Pipeline SHA-256 `f07567c48a5625060c6c4dd7dbed3dd2df915b5c24c91ed6e8a4b735e5ec3abf` ; builder `build_null_894.py` SHA-256 `298a7791b3c91cd4f9f4d49a077d0ffc5ed686fa43124be3168b2195fa3ce683` (vérifiés par la porte du run).

## Ce qui manque

- GSTM1 absent du jeu GSE57495 (11 flux, 10 analysés après retrait du contrôle) ; DPCR1 (TCGA_v4/ICGC/GSE57495) contre MUCL3 (GSE313117/GSE310252) selon l'époque du jeu — les jeux de flux diffèrent entre cohortes.
- Égalités REG4 : 4 sur GSE313117, 3 sur GSE310252 (tri stable, héritage de l'ordre d'origine aux égalités) ; CLDN18 sans égalité sur les 5 cohortes.
- Rotations 10–11 non indépendantes de la rotation 0 (même cohorte TCGA, même ordre CLDN18) ; échelles résiduel v4 (contrôle) contre log2(RSEM+1) brut (flux analysés) dans le bras secondaire.
- Statistiques `step` §8.98 arrondies à 4 décimales dans la table publiée (nommé ; les seuils `step` sont en pleine précision depuis les runs d'origine).
- Contenu des artefacts GitHub non comparé aux digests par API (limite API 403 nommée depuis §8.98) ; contrôles substitués : intégrité zip 156/156, compte des graines 2 340/2 340, porte d'équivalence du run, vérification indépendante écart 0.
- Aucune donnée de réponse thérapeutique dans ce lot ; aucun remède testé ni démontré. HP35 (SOLIDE hors PDAC) exclu des rotations, nommé au protocole.
- Fusion au livre blanc, PDF, poussées et Release : hors de ce chantier (parent), selon le protocole gelé §6.

