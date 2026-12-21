# PROVENANCE §8.125 — Rotations CLDN18+REG4 sur les 6 paires NON

État : provenance de préparation (19 déc. 2026, avant tout run) ;
complétée après extraction et verdicts (20 déc. 2026, §8.125.8 de
la section), puis après la complétion r1 par addendum gelé
(20 déc. 2026 : 12 rotations jugées, 2 412 scores, vérification
gelée écart 0).

## Sources

- Pipeline v6.2 `universal_v6.2.0_cohen.py`, SHA-256
  `f07567c48a5625060c6c4dd7dbed3dd2df915b5c24c91ed6e8a4b735e5ec3abf`,
  jamais modifié, aveugle à T/Tc.
- Builder de nuls `build_null_894.py`, SHA-256
  `298a7791b3c91cd4f9f4d49a077d0ffc5ed686fa43124be3168b2195fa3ce683`.
- Protocole gelé `PROTOCOL_8125_rotations_non.md`, SHA-256
  `8bc4816c9d3b0bf356432b71c2a3daaba3ecab821ab5458a14d7a3eb0436acca`.
- Addendum gelé `PROTOCOL_8125_addendum_r1_blocs.md`, SHA-256
  `d39d581a44ee5a3a020a664751b625b3a511ba833a746798b04c61867a35a883`
  (décision de Zackary Drasse-Ménard, 20 déc. 2026, 11:53 EST :
  production locale ET GitHub en blocs plus petits ; règle
  d'entrée : scores GitHub dans la fusion, scores locaux en
  preuve de concordance).
- Constructeur `build_rotations_8125.py`, SHA-256
  `521cd6cba9941726dc425c8316378eb7f230d7e5f7aa7ff3af2953fab0661df4` ;
  manifeste `rotations_8125_sha.json`, SHA-256
  `5660946ddfbc17b448e6bd4890252ffd014e917c7027259fe34400def5414736`.

## Par paire (sources = CSV du registre 200 nuls)

- **GSE71729** (n=145, microarray Agilent GPL20769, Moffitt et al.
  2015, tumeurs primaires ; https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE71729) :
  `pdac_geo71729_fluxes.csv`, SHA-256
  `7d69fa888f15e9a1a128e149e35f9eeacac106198c33929dfc51e113ee8c0cf1`
  (ledger §8.93 ; la variante v4c `3ea678df…`, ordre résiduel
  KRAS, n'est pas la source du registre). Verdict KRAS : NON
  (réel 0,2593, rang 183/201, 45,5 %). Égalités : CLDN18 3
  valeurs (6 lignes), REG4 3 (6 lignes).
- **GSE62452** (n=69, microarray Affymetrix HuGene-1.0-st GPL6244 ;
  https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE62452) :
  `pdac_geo62452_fluxes.csv`, SHA-256
  `d7419c0ec3ed649d98ba920411ef5f41a056caa69b38c6b9a5e3ab702cc03abf`
  (ledger §8.93 ; v4b = autre jeu de flux, écartée). NON (0,3100,
  176/201, 48,5 %). Égalités : 0/0.
- **GSE21501** (n=132, microarray Agilent GPL4133, Nebraska/UNC ;
  https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE21501) :
  `pdac_869_geo21501_fluxes.csv`, SHA-256
  `3d7c1bfe1a4ce02cc7bc4087791e8175efc03338e0643c98463a836e9cd46ba9`
  (PROVENANCE_869.md). NON (0,2121, 124/201, 3,0 %). Égalités :
  CLDN18 1 (2 lignes), REG4 4 (8 lignes).
- **GDC_ORGANOID** (n=44, RNA-seq organoïdes pancréatiques GDC ;
  §8.85) : `pdac_885_gdc_organoid_fluxes.csv`, SHA-256
  `a83b98175bdbc33525ba8a175aa898504d2cc44125b891d0902c6c6c26345eaf`.
  NON (0,2542, 171/201, 24,0 %). Égalités : 0/0.
- **GSE194249** (n=84, RNA-seq organoïdes dérivés de patients,
  Shi et al. 2022, FPKM, 11 flux ;
  https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE194249) :
  `pdac_888_gse194249_fluxes.csv`, SHA-256
  `7799a62a6c1145b728e60a2d1126a93b86c28123744c0dc904e454c35ae9aeda`.
  NON (0,2306, 111/201, 0,5 %). Égalités : CLDN18 0, REG4 1
  (4 lignes).
- **GSE205154** (n=218, capture exome xGEN OHSU/Tempus, Link et
  al., Nature Cancer 2025, PMID 39789181 ;
  https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE205154) :
  `pdac_8117_gse205154_fluxes.csv`, SHA-256
  `847b3e847a6f030c90191e2876331b433a4ff24e940b0d1b01ed87d949cfdf9f`.
  NON (0,2123, 189/201, 19,5 %) ; NON-stratifié sur le devenir
  §8.120 (30/200). Égalités : CLDN18 0, REG4 1 (2 lignes).

Rotations : `pdac_8125_<paire>_rot_cldn18.csv` (r0–r5) et
`pdac_8125_<paire>_rot_reg4.csv` (r6–r11), SHA dans
`rotations_8125_sha.json`. Cible PGC sur les 12 rotations (PGC
présent dans les 6 jeux ; aucun repli). Porte de construction au
gel : nul r0 graine 23001, SHA-256
`7cab90006e3297d4312fd8a4f6cd623afbc8121ff205a53e3a9e150c7e606a34`.

## Nature des lignes et production des valeurs

Chaque ligne = un échantillon (tumeur primaire pour les 4 cohortes
tumorales ; organoïde dérivé de patient pour GDC_ORGANOID et
GSE194249). Valeurs = expressions des dépôts d'origine,
transcrites mécaniquement dans les CSV de flux des lots
antérieurs ; aucune valeur recalculée en §8.125 (tri stable par
le contrôle seulement). Nuls produits par le builder 894
(permutation des lignes de flux analysés, contrôle inchangé).

## Exécution (19–20 déc. 2026)

- GitHub Actions : run 50515535693
  (https://github.com/FindPrint/tlogNext-cancer-pdac/actions/runs/50515535693),
  156/157 jobs en succès ; job `nulls-a (1, 7)` annulé par le
  `timeout-minutes: 180` du workflow — essai 1 : démarré
  2026-12-19T19:13:32Z, annulé 2026-12-19T22:13:47Z ; essai 2
  (relance sur le go de Zackary du 20 déc. 07:49 EST) : démarré
  2026-12-20T12:50:09Z, annulé 2026-12-20T15:50Z, durée affichée
  3 h 0 min 14 s, annotation « The job has exceeded the maximum
  execution time of 3h0m0s ». Artefact `nulls-8125-r1-b7`
  absent. 155 artefacts téléchargés
  (`~/workspace/browser_downloads/sess-3863105574/` et
  `sess-1985252736/`), inventaire et SHA dans
  `artefacts_8125_sha.json` ; extraction en flux initiale
  2 325 scores GitHub (2 385 nuls au total avec les ancres).
- Ancre locale : 72/72 OK (12 réels + 60 nuls), journal
  `lot_8125.log` « LOT 8125 LOCAL TERMINE 2026-12-20T07:01:01Z ».
  Incidents nommés : quota disque transitoire (Errno 122) le
  19 déc. ~18:13 EST (ECHEC s23001/s23002, dossiers tronqués
  renommés `_TRONQUE_quota_20261219`, conservés en évidence,
  graines relancées OK) et le 20 déc. 05:34Z (unité FAILED,
  relancée, s24402 sans master — reparti proprement) ;
  redémarrages de plateforme absorbés par le lanceur reprenable,
  0 run terminé perdu.
- État intermédiaire (20 déc. 2026, avant complétion) :
  `finaliser_8125.py` (script séparé ; déviation nommée : la
  phase `final` de `extract_8125.py` refuse sous 2 412 scores)
  → 2 397 scores, 11 verdicts + r1 descriptif à 185/200 ;
  vérification `verify_8125_independent_2397.py` écart 0.
  Sauvegardes conservées : `extraction_8125_2397.json`
  (`7b8f7089…e9`), `extraction_8125_github_2385.json`
  (`8a763e4d…c9`), `verification_8125_2397.json`
  (`414a1c80…ee`), `resume_8125_2397.json` (`200f9759…6e`),
  `table_8125_nuls_2385_avant_r1b7.csv` (`02564684…3e`).
- Complétion r1-b7 (20 déc. 2026, addendum gelé) :
  - Voie locale : 15/15 dossiers
    `results_fast_v62_8125_r1_gse62452_rot_cldn18_nul_s<graine>`,
    journal `lot_8125_r1b7.log` (SHA-256 `9a87becd…a4`)
    16:53:59Z → 17:19:10Z ; scores maxsep fournis dans
    `scores_8125_r1b7_local.json` (SHA-256 `ec13af2a…c8` ; MC
    relu à la source pour la concordance).
  - Voie GitHub : run 50653492464
    (https://github.com/FindPrint/tlogNext-cancer-pdac/actions/runs/50653492464)
    SUCCESS — porte 2 min 9 s, b7a 13 min 14 s, b7b 13 min 38 s,
    b7c 9 min 24 s. Artefacts téléchargés dans
    `~/workspace/browser_downloads/sess-354626607/` :
    `nulls-8125-r1-b7a` zip SHA-256 `16f6bca0…97`
    (4 067 983 o, graines 23311–23315), `nulls-8125-r1-b7b`
    `db4a9ae4…f7` (4 266 729 o, 23316–23320),
    `nulls-8125-r1-b7c` `c526d17b…78` (3 820 435 o,
    23321–23325). Inventaire complet (SHA des zips et des 15
    `master_results.json.gz`) : `artefacts_8125_r1b7_sha.json`
    (SHA-256 `00a7a29e…d3`).
  - Extraction des 15 scores GitHub par `extrait_depuis_json()`
    de `extract_8125.py` (identité vérifiée) :
    `extraction_8125_github_r1b7.json` (SHA-256 `5ca30676…8f`).
  - Concordance : `concordance_8125_r1b7.json` (SHA-256
    `6e19338a…c7`) — maxsep 15/15 bit à bit, MC 15/15 bit à
    bit, écarts absolus maximaux 0,0, problèmes d'identité [].
  - Fusion GitHub : `extraction_8125_github.json` (SHA-256
    `9135c5c7…f1`) — 2 340 scores GitHub (195×12) ; avec les
    60 ancres locales, 2 400 nuls. Note de comptage : l'état
    antérieur comptait 2 325 scores GitHub et 2 385 nuls au
    total ; « 2 400 » désigne les nuls totaux, pas les scores
    GitHub seuls.
  - Reconditionnement de transport : `nulls-8125-r1-b7.zip`
    (SHA-256 `692c9362…90`) regroupe les 15 membres .gz
    inchangés sous leurs chemins d'origine, parce que le
    vérificateur gelé reconnaît le nom historique b7 et scanne
    `pdac-v6` comme complément éventuel. Les trois zips
    b7a/b/c restent les sources inventoriées.
  - Script auxiliaire : `completer_8125_r1b7.py` (SHA-256
    `868d0b2c…5a`) — inventaire, extraction, concordance,
    fusion GitHub ; `extract_8125.py` et
    `verify_8125_independent.py` intacts.
- Fusion finale et verdicts : phase `final` de
  `extract_8125.py` → `extraction_8125.json` (2 412 scores,
  SHA-256 `18a27ca7…b9`), `table_8125_rotations.csv`
  (SHA-256 `f4c4d108…b3`), `table_8125_2400nuls.csv`
  (2 400 lignes de données, SHA-256 `bc13502c…c1`),
  `resume_8125.json` régénéré à 12 rotations (SHA-256
  `73b52408…0a`). Les 11 verdicts antérieurs sont inchangés
  (réels, médianes, p95, pourcentages, rangs, MC≥ identiques à
  `resume_8125_2397.json`).
- Vérification indépendante gelée :
  `verify_8125_independent.py` → `verification_8125.json`
  (SHA-256 `819a0cac…00`), écart 0, EXIT=0 ; couverture
  GitHub 2 340, local 60, réels 12 ; problèmes [], écarts [].
- Verdicts (20 déc. 2026) : 12 rotations jugées — **10 SOLIDE,
  0 FRAGILE, 2 NON** (GDC_ORGANOID r3/r9). r1 (GSE62452,
  CLDN18) : **SOLIDE** — réel 0,5093746044322403, médiane
  0,24165577039472463, p95 0,3227969271035986, 200/200 sous le
  plancher (100,0 %), rang 201/201, MC réel
  0,3745445035721855, MC ≥ réel 3/200, nuls 0,1274–0,3659.
  Lecture gelée : 5 paires sur 6 basculent NON→SOLIDE sous
  CLDN18 et REG4 ; GDC_ORGANOID NON robuste. Registre
  ordinaire inchangé (8/21 après §8.126 ; 8/20 au gel).
- Section mise à jour : `section_8.125_rotations_non.md`
  (SHA-256 `f590b136…8d` avant la présente mise à jour de
  provenance).

## Ce qui manque / limites

- **Scores §8.125** : rien ne manque — 2 412 scores, 12
  verdicts, vérification gelée écart 0. La production locale
  r1-b7 a partagé la machine avec le pilote TLog v2.2
  (contention nommée dans l'addendum ; scores déterministes,
  concordance écart 0).
- 3 microarrays + 2 cohortes d'organoïdes + 1 capture exome : la
  nature des paires NON est un facteur confondant candidat (§8.118)
  — un basculement sous CLDN18 ne sépare pas « loupe » de
  « plateforme » sans autre test. Égalités microarray/FPKM nommées
  ci-dessus (tri stable). GSE194249 : 11 flux (ni DPCR1 ni MUCL3).
  GSE205154 : capture contre cohorte non tranché (§8.120) ;
  sélection sur le devenir métastatique nommée §8.117/§8.120 ;
  unicité des patients non démontrable. Organoïdes : pas de
  micro-environnement tumoral.
- Fusion/PDF/Release : parent, hors de ce chantier.
