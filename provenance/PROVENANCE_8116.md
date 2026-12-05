# PROVENANCE §8.116 — Consolidation de la série MTAP à 200 nuls (5 décembre 2026)

Provenance complète du lot §8.116 (13 nuls existants
§8.46/§8.50 + 187 nuls frais graines 11801–11987, verdict
SOLIDE sur S_sep, hors registre). Règle permanente :
provenance toujours nommée — source complète
(ouvrage/auteur/date/dépôt/URL), nature des lignes, comment
chaque valeur a été produite, hachages des données, ce qui
manque. Aucune valeur inventée ; chaque nombre de la section
§8.116 est relu depuis `extraction_8116.json`,
`nulls_8116_table.csv`, le protocole gelé ou un journal nommé.
Tous les SHA-256 ci-dessous ont été recalculés par sha256sum
le 5 déc. 2026 à la rédaction. Formulation en analyse
uniquement, jamais en prédiction ; aucun jugement clinique.

## 1. Source des données — construction d'origine

- **Série :** TCGA-PAAD v4 ordonnée par CN MTAP croissant
  (perte profonde d'abord), 177 tumeurs appariées GISTIC,
  contrôle `MTAPCN` (CN MTAP continue GISTIC log2, 1re
  colonne, pas un flux), 12 flux d'expression PGC, REG4,
  CLDN18, MUC17, DPCR1, CR2, KRT20, MUC2, GSTM1, CEACAM5,
  CLCA1, MUC16.
- **CSV réel :** `pdac_tcga_fluxes_v4_mtap.csv`, SHA-256
  `578b8d3b9b26099d0784ed23754d1cc9717be7f9292eb47e201d186cdbc90df6`
  (recalculé, identique au SHA gelé au protocole et au
  MANIFEST §8.114 ; aussi dans le dépôt
  `data_flux/pdac_tcga_fluxes_v4_mtap.csv`), 177 lignes × 13
  colonnes.
- **Provenance d'origine :** `PROVENANCE_mtap_series.md`
  (18 nov. 2026, protocole `PROTOCOL_enrichissements_833.md`
  gelé avant les runs, go Zackary 18 nov. 2026 15h06) :
  expression Broad GDAC Firehose stddata 2016-01-28, PAAD,
  RSEM genes normalized (tarball
  `data/tcga_paad_rsem.tar.gz`, md5
  `b09569ce3f4721f514bc137bd109ac0a`) ; base v4
  `pdac_tcga_fluxes_v4.csv` SHA-256
  `e7a2adaba5a0ef6858b665251d56d40a26eb9edd116370bf2c686c752213a0b0`,
  reproduction des résidus v4 depuis le tarball écart max
  1,78×10⁻¹⁵ (178 tumeurs) ; CN Broad GDAC Firehose PAAD-TP
  CopyNumber GISTIC2 Level 4 2016-01-28 (tarball
  `data/tcga_paad_gistic.tar.gz`, md5
  `816034f742e8f89ca8734ca2cf4404d5`), appariement 177/178
  (patient, 15 premiers caractères), MTAPCN min −1,293,
  médiane −0,181, max 1,922. Script d'origine
  `build_fluxes_tcga_v4_mtap.py`.
- **Nature des lignes :** 177 tumeurs TCGA réelles, valeurs
  mesurées instrumentalement (expression RSEM transformée en
  résidus v4 selon la construction tenue, CN MTAP GISTIC
  log2), pas des échantillons hypothétiques. Le contrôle
  MTAPCN n'est jamais un flux analysé.
- **Réel tenu, pas de re-run :** S_sep 0,3378, max_separation
  0,3392, stabilité 0,9959, MC 0,3511, Delta 3,8051, relu dans
  `results_fast_v62_mtap_850/master_results.json`
  (reproduction §8.50 identique au chiffre près, écart 0).
- **13 nuls existants :** graines 42, 7, 123 (§8.46) + 1011,
  2022, 3033, 4044, 5055, 6066, 7077, 8088, 9099, 11111
  (§8.50). Méthode d'origine : `rng(seed).permutation`, lignes
  de flux permutées ensemble, MTAPCN intact
  (`build_fluxes_tcga_v4_mtap.py`, `build_mtap_nuls_846.py`,
  `build_mtap_nuls_850.py`). Dossiers relus tels quels, jamais
  relancés : `results_fast_v62_mtap_nul/` (s42),
  `results_fast_v62_mtap_nul_s<graine>/` (autres). Sources
  consignées par graine dans `nulls_8116_table.csv`
  (existant_846 / existant_850).

## 2. Protocole gelé et décision

- **Décision :** Zackary, 5 déc. 2026 16h46, « Fait tout cela »
  (piste 2, manque nommé en §8.114).
- **Protocole :** `PROTOCOL_8116_mtap_200nuls.md`, SHA-256
  `5c99cfff0834c221cded9ba469c1f3cf99ed346714d19d4daf597cab8ff49d07`,
  gelé 5 déc. 2026 avant toute construction de nul §8.116,
  tout run et tout calcul du lot. Question, graines, score
  principal S_sep, règle §8.93 §4, secondaires, lecture
  registre hors registre quel que soit le verdict, ce qui
  n'est pas fait (§4) et limites connues d'avance (§6) écrits
  avant tout résultat. Aucun paramètre changé après les
  résultats ; aucune graine remplacée ; aucun nul construit
  après lecture des résultats.
- `tlogNext-pdac-phase2`, `universal-log-research`, Kaggle :
  jamais touchés.

## 3. Constructeur, porte d'équivalence, nuls frais

- **Constructeur :** `build_null_894.py`, SHA-256
  `298a7791b3c91cd4f9f4d49a077d0ffc5ed686fa43124be3168b2195fa3ce683`
  (déjà dans le dépôt, `scripts/build_null_894.py`),
  `--control MTAPCN`. Même méthode exacte que la construction
  d'origine, contrôle nommé explicitement. Constructeur
  stratifié §8.95 non utilisé, nommé au protocole.
- **Porte d'équivalence gelée passée avant tout run :**
  `build_null_894.py --seed 1011 --control MTAPCN` sur le CSV
  réel reproduit octet à octet le nul §8.50 existant
  `pdac_tcga_fluxes_v4_mtap_nul_s1011.csv` : SHA-256
  `e074becc18c253f6139ef2239066b51cbe7a43ed446f7af0e6afbccf632975a4`
  pour le fichier de porte
  `lot_8116/gate/pdac_tcga_fluxes_v4_mtap_nul_s1011_gate.csv`
  et pour l'existant, `cmp` sans différence — recalculé par
  sha256sum + cmp à la rédaction.
- **187 nuls frais locaux :** `lot_8116/build_8116_nulls.py`,
  SHA-256
  `1a8f8abeafd7e459ddfb62243cef48d6a8044e145b7f7fb1e4d70d0e410ac202`
  (import de `build_nul` du builder gelé, même code ;
  assertions par nul : 177 lignes, colonnes identiques, MTAPCN
  intact octet à octet, 0 NaN ; 187 SHA distincts, 0 doublon)
  → `lot_8116/nulls/pdac_tcga_fluxes_v4_mtap_nul_s<graine>.csv`
  (187 fichiers vérifiés à la rédaction), SHA consignés dans
  `nulls_8116_sha256.json`, SHA-256
  `35fec98300ad2c346310b7cd0c14a43a4b06ae5caced76661a0b24ba268529d2`.
  Même constructeur, même graine, même réel = même nul que sur
  le runner GitHub. Nature des lignes des nuls : lignes
  réelles entières réassignées, aucune valeur synthétique.

## 4. Pipeline et runs

- **Pipeline :** v6.2,
  `~/workspace/runs/biophysique-hp35/universal_v6.2.0_cohen.py`,
  SHA-256
  `f07567c48a5625060c6c4dd7dbed3dd2df915b5c24c91ed6e8a4b735e5ec3abf`,
  re-vérifié par sha256sum à la rédaction, jamais modifié.
  CLI `python3 <pipeline> --input <nul.csv> --mode fast
  --output <dir>`, exit 0 exigé pour les 187 runs frais.
  Score principal S_sep = max_separation × stabilité
  (`best_config.metrics`), maxsep secondaire, MC jamais seul.
  Aveugle à T/Tc ; MTAPCN jamais flux analysé.
- **GitHub Actions (180 runs, graines 11801–11980) :**
  workflow `pipeline-nulls-lot-8116-mtap`, fichier
  `pipeline-nulls-lot-8116-mtap.yml`, SHA-256
  `b1ef18d645e82356f7a4f9edcc6383ff0b99cceb4b395e39f08de399602474f9`,
  run **47573928254**, **18/18 jobs succès** (matrice blocs
  0–17 × 10 runs séquentiels par job, déclenchement manuel
  uniquement). Nuls régénérés sur le runner par
  `build_null_894.py` depuis
  `data_flux/pdac_tcga_fluxes_v4_mtap.csv` ; SHA du pipeline,
  du CSV réel et du constructeur vérifiés sur le runner avant
  les runs. Artefacts `nulls-8116-s<first>-s<last>`
  (master_results.json gzippés, rétention 7 jours) : 18 zip
  téléchargés par navigateur dans
  `~/workspace/browser_downloads/sess-1808975319/`, décompressés
  dans `lot_8116/results_fast_gha_8116_mtap_nul_s<graine>/` :
  **180/180 master_results.json** vérifiés à la rédaction.
- **Ancre locale (7 runs, graines 11981–11987) :**
  `systemd-run` (jamais nohup), lanceur reprenable
  `lot_8116/anchor_8116.sh`, chemins absolus /home/hatch,
  journal `lot_8116/anchor_8116.log` : « ANCRE 8116 fin rc=0
  master_results=7/7 » 5 déc. 2026 22h57:24 UTC, dossiers
  `lot_8116/results_fast_8116_mtap_nul_s11981/` … `…_s11987/`
  (7/7 vérifiés). Une première ancre interrompue par un
  redémarrage machine vers 17h14 EST à 4/7, relancée en file
  après §8.115 (état du lot au 5 déc. 17h42 EST), est nommée ;
  le lanceur reprenable saute les runs terminés et n'écrase
  jamais un dossier de run.

## 5. Extraction, vérification, verdict

- **Extraction :** `extract_8116.py`, SHA-256
  `439049cd9bc458a980ba16dadd1e72479d4a60aadd2239df366091227f5b2db1`
  → `extraction_8116.json`, SHA-256
  `f92939a88bd813e31464c9ecc90fdbe2880fe3495e31c324d1e265aed9336615`
  (provenance consignée : SHA CSV réel, pipeline, constructeur,
  porte s1011, graines, lecture registre ; réel, batterie
  complète du réel, principal/secondaire/frais seuls, MC,
  Delta, nuls au-dessus du plancher, 200 nuls détaillés) ;
  `nulls_8116_table.csv`, SHA-256
  `9a28e4de742ee50aee8063fbcf94577aae41b851b79d64f4722a9749d9b1edb6`
  (200 lignes + en-tête : graine, source, S_sep, maxsep,
  stabilité, MC, Delta, seuil, écarts). Journal
  `extraction_8116_stdout.log`.
- **Vérification indépendante :**
  `verify_8116_independent.py`, SHA-256
  `c73ab07ac82d03d46b35b7c837e638481ebc61fbaff8f714f119757f6ebd0c67`
  (relecture des 201 master_results.json — réel + 200 nuls —
  par un second script) : **écart maximal 0,0 sur 824
  comparaisons**, verdicts principal/secondaire et comptages
  frais seuls concordants (`verify_8116_stdout.log`).
- **Verdicts (règle gelée §8.93 §4) :** S_sep principal
  **SOLIDE** (réel 0,3378, médiane nuls 0,1772, p95 0,2663,
  max 0,3242, 191/200 = 95,5 % sous le plancher, rang
  201/201) ; maxsep secondaire **SOLIDE** (réel 0,3392, p95
  0,2685, 190/200 = 95,0 % exactement, rang 201/201) ; frais
  seuls S_sep 178/187 = 95,2 %, maxsep 177/187 = 94,7 %
  nommé ; MC 55/200 nuls ≥ réel, Delta médiane nuls 3,821.
  **Registre inchangé par ce lot, hors registre** (8 SOLIDES /
  18 paires jugées au gel ; 8/19 après §8.115 du même jour).
- **Non extractibles nommés :** top signatures Q5/Q6 clés
  anglaises absentes de l'extraction ; Lyapunov non calculé
  dans les 4 tests de bruit (médiane brute présente dans la
  synthèse de lecture) ; L7b mode light seulement.
- **Section :** `section_8.116_mtap_200nuls.md` (SHA-256
  calculé à la publication conjointe par le parent). Aucune
  fusion livre blanc, aucun PDF, aucune poussée, aucune
  Release dans ce chantier ; publication conjointe §8.115 +
  §8.116 ensuite.

## 6. Fichiers du chantier (SHA-256 recalculés)

| Fichier | SHA-256 |
|---|---|
| `PROTOCOL_8116_mtap_200nuls.md` | `5c99cfff0834c221cded9ba469c1f3cf99ed346714d19d4daf597cab8ff49d07` |
| `pdac_tcga_fluxes_v4_mtap.csv` (réel) | `578b8d3b9b26099d0784ed23754d1cc9717be7f9292eb47e201d186cdbc90df6` |
| `pdac_tcga_fluxes_v4_mtap_nul_s1011.csv` (existant §8.50) | `e074becc18c253f6139ef2239066b51cbe7a43ed446f7af0e6afbccf632975a4` |
| `lot_8116/gate/pdac_tcga_fluxes_v4_mtap_nul_s1011_gate.csv` | `e074becc18c253f6139ef2239066b51cbe7a43ed446f7af0e6afbccf632975a4` |
| `lot_8116/build_8116_nulls.py` | `1a8f8abeafd7e459ddfb62243cef48d6a8044e145b7f7fb1e4d70d0e410ac202` |
| `nulls_8116_sha256.json` | `35fec98300ad2c346310b7cd0c14a43a4b06ae5caced76661a0b24ba268529d2` |
| `pipeline-nulls-lot-8116-mtap.yml` | `b1ef18d645e82356f7a4f9edcc6383ff0b99cceb4b395e39f08de399602474f9` |
| `extract_8116.py` | `439049cd9bc458a980ba16dadd1e72479d4a60aadd2239df366091227f5b2db1` |
| `verify_8116_independent.py` | `c73ab07ac82d03d46b35b7c837e638481ebc61fbaff8f714f119757f6ebd0c67` |
| `extraction_8116.json` | `f92939a88bd813e31464c9ecc90fdbe2880fe3495e31c324d1e265aed9336615` |
| `nulls_8116_table.csv` | `9a28e4de742ee50aee8063fbcf94577aae41b851b79d64f4722a9749d9b1edb6` |
| builder de nuls `build_null_894.py` | `298a7791b3c91cd4f9f4d49a077d0ffc5ed686fa43124be3168b2195fa3ce683` |
| pipeline v6.2 `universal_v6.2.0_cohen.py` | `f07567c48a5625060c6c4dd7dbed3dd2df915b5c24c91ed6e8a4b735e5ec3abf` |

Runs bruts : `results_fast_v62_mtap_850/` (réel tenu),
`results_fast_v62_mtap_nul/` + `results_fast_v62_mtap_nul_s<graine>/`
(13 existants), `lot_8116/results_fast_gha_8116_mtap_nul_s<graine>/`
(180 GitHub), `lot_8116/results_fast_8116_mtap_nul_s<graine>/`
(7 ancre), `lot_8116/nulls/` (187 CSV frais),
`lot_8116/anchor_8116.log`, 18 zip dans
`~/workspace/browser_downloads/sess-1808975319/`.

## 7. Nature des lignes et ce qui manque

- Réel : 177 tumeurs TCGA-PAAD mesurées (RSEM résidus v4 +
  CN MTAP GISTIC), ordre CN MTAP croissant
  (provenance d'origine nommée §1).
- Nuls : permutations conjointes des lignes réelles entières,
  MTAPCN intact, 13 existants + 187 frais graines
  11801–11987, aucune valeur inventée ni hypothétique.
- Ce qui manque / limites (protocole §6) : nul de permutation
  seulement (ordre MTAP, pas marginales ni composition) ;
  13/200 nuls déjà vus, convention nommée, frais seuls
  rapportés ; S_sep ≈ maxsep, sensible au best_config ;
  plancher 0,07 hérité ; secondaire au seuil exact et sous le
  critère en frais seuls ; L7b light ; archivage durable des
  18 zip et des 180 master_results.json GitHub à la
  publication conjointe par le parent (rétention 7 jours).
  Aucun remède démontré ; verdict en analyse, jamais en
  prédiction.
- Interdits respectés : `tlogNext-pdac-phase2`,
  `universal-log-research` et Kaggle non touchés ; pipeline
  jamais modifié ; aucun nouveau plancher, aucune sélection
  d'indicateur après coup, aucune graine remplacée ; marche de
  niveau §8.46.4 non re-testée, verdict §8.36 non touché.
