# PROTOCOLE GELÉ — §8.116 : consolidation de la série MTAP à 200 nuls (5 décembre 2026)

Go : Zackary, 5 déc. 2026 16h46 EST, « Fait tout cela » (piste 2 :
consolidation de la série MTAP à 200 nuls, manque nommé en §8.114).
Ce protocole est gelé AVANT toute construction de nul §8.116, tout run
et tout calcul de ce lot. Aucun paramètre ne change après les résultats.
Pipeline v6.2 JAMAIS modifié (SHA attendu
`f07567c48a5625060c6c4dd7dbed3dd2df915b5c24c91ed6e8a4b735e5ec3abf`).
Verdicts en analyse, jamais en prédiction.

## 0. Construction d'origine retrouvée (nommée, pas devinée)

- Série : TCGA-PAAD v4 ordonnée par CN MTAP croissant (perte profonde
  d'abord), 177 tumeurs appariées GISTIC, contrôle `MTAPCN` (CN MTAP
  continue GISTIC log2, 1re colonne, pas un flux), 12 flux
  d'expression PGC, REG4, CLDN18, MUC17, DPCR1, CR2, KRT20, MUC2,
  GSTM1, CEACAM5, CLCA1, MUC16. Fichier
  `pdac_tcga_fluxes_v4_mtap.csv`, SHA-256
  `578b8d3b9b26099d0784ed23754d1cc9717be7f9292eb47e201d186cdbc90df6`,
  déjà dans le dépôt (`data_flux/pdac_tcga_fluxes_v4_mtap.csv`, même
  SHA au MANIFEST §8.114). Provenance d'origine :
  `PROVENANCE_mtap_series.md` (18 nov. 2026 ; RSEM + GISTIC Broad GDAC
  Firehose 2016-01-28).
- Score d'arbitrage d'origine (§8.46, §8.50) : **S_sep =
  max_separation × stability** (`best_config.metrics`), plancher
  d'écart 0,07 hérité du §8.46. Réel v6.2 : S_sep 0,3378,
  max_separation 0,3392, stabilité 0,9959, MC 0,3511, Delta 3,8051
  (reproduction §8.50 identique au chiffre près, écart 0).
- Nuls existants : **13** — graines 42, 7, 123 (§8.46) + 1011, 2022,
  3033, 4044, 5055, 6066, 7077, 8088, 9099, 11111 (§8.50, TIENT
  10/10 frais au-dessus du plancher, 13/13 regroupés). Méthode
  d'origine : `rng(seed).permutation`, lignes de flux permutées
  ensemble, colonne MTAPCN intacte (`build_fluxes_tcga_v4_mtap.py`,
  `build_mtap_nuls_846.py`, `build_mtap_nuls_850.py` SHA `23d7af20…`).
  Leurs `master_results.json` sont relus tels quels, jamais relancés.

## 1. Question et périmètre

La distribution nulle de S_sep sur cette série tient-elle à 200 nuls
jugés selon la règle gelée §8.93 §4, ou l'arbitrage §8.46/§8.50
(TIENT à 13 nuls) se fragilise-t-il à grande échelle ?

- **187 nuls frais**, graines **11801–11987** (aucun recouvrement :
  dernières graines du projet 11401–11600 en §8.113, §8.115 prend
  11601+ en parallèle). Pool jugé = 13 existants + 187 frais =
  **200 nuls**, convention des consolidations antérieures
  (§8.101/§8.105/§8.110 : le lot complète jusqu'à 200).
- Constructeur : **`build_null_894.py`** SHA
  `298a7791b3c91cd4f9f4d49a077d0ffc5ed686fa43124be3168b2195fa3ce683`
  (déjà dans le dépôt, `scripts/build_null_894.py`), `--control
  MTAPCN`. Justification : même méthode exacte que la construction
  d'origine (permutation conjointe des lignes de flux, contrôle
  intact, `default_rng(seed)`), contrôle nommé explicitement
  (durcissement audit 27 nov.). Porte d'équivalence gelée : avant tout
  run, `build_null_894.py --seed 1011 --control MTAPCN` sur le CSV
  réel doit reproduire octet à octet le nul §8.50 existant
  `pdac_tcga_fluxes_v4_mtap_nul_s1011.csv` (SHA `e074becc…` au
  MANIFEST). Si la porte échoue, le lot s'arrête et l'échec est nommé
  — aucun autre constructeur n'est substitué après coup. Le
  constructeur stratifié §8.95 n'est PAS utilisé : la construction
  d'origine n'a pas de strate, en ajouter une changerait la question.
- Réel : pas de re-run — valeur tenue §8.50 (reproduction écart 0),
  relue dans `results_fast_v62_mtap_850/master_results.json`.

## 2. Runs

- GitHub Actions : **180 runs**, graines 11801–11980, matrice
  block [0..17] × 10 runs séquentiels par job, max-parallel 20,
  timeout 180 min/job, workflow `pipeline-nulls-lot-8116-mtap`
  (déclenchement manuel uniquement ; YAML préparé par le
  coordinateur, poussé et déclenché par le parent — le connecteur ne
  peut pas pousser de YAML). Nuls régénérés sur le runner par
  `build_null_894.py` depuis `data_flux/pdac_tcga_fluxes_v4_mtap.csv`
  ; SHA du pipeline, du CSV réel et du constructeur vérifiés sur le
  runner avant les runs. Artefacts : `master_results.json` gzippés,
  rétention 7 jours, un par job.
- Ancre locale : **7 runs**, graines 11981–11987, `systemd-run`
  (jamais nohup), lanceur reprenable, chemins absolus /home/hatch,
  sorties `lot_8116/results_fast_8116_mtap_nul_s<graine>/`. Les 187
  CSV nuls sont aussi construits localement et leurs SHA consignés
  (`nulls_8116_sha256.json`) : même constructeur, même graine, même
  réel = même nul que sur le runner.
- Pipeline : `universal_v6.2.0_cohen.py --input <nul.csv> --mode fast
  --output <dir>`, exit 0 exigé pour les 187 runs. Un run échoué est
  relancé tel quel (même graine), jamais remplacé.

## 3. Lecture gelée — score, règle, registre

- **Score principal jugé : S_sep** (score d'arbitrage d'origine de
  cette série, §8.46/§8.50 ; le plancher 0,07 est le sien). Règle
  §8.93 §4 appliquée à S_sep sur le pool de 200 nuls :
  - **SOLIDE** si S_sep réel > p95 des 200 nuls ET ≥ 95 % des nuls
    sous le plancher (écart réel − nul > 0,07, dépassement strict) ;
  - **FRAGILE** si réel > médiane mais ≤ p95, ou 50–95 % sous le
    plancher ;
  - **NON** si réel ≤ médiane ou < 50 % sous le plancher.
  p95 = quantile 95 % des 200 S_sep nuls (interpolation linéaire,
  méthode par défaut numpy, nommée dans l'extraction).
- **Secondaires nommés d'avance, jamais substitués au principal** :
  même règle appliquée à max_separation (score principal affiché du
  registre des paires) ; MC (nombre de nuls ≥ réel, médiane) ;
  Delta ; batterie complète rapportée (29 estimateurs, Q1–Q6,
  4 tests de bruit, F1/F2 avant/après seuil, L7a/L7b, falsification)
  sur le réel tenu, et distributions MC/Delta sur les 200 nuls.
  MC jamais seul.
- **Lecture registre gelée d'avance** : la série MTAP partage cohorte
  et flux avec la paire TCGA v4 déjà au registre (contrôle KRAS) —
  ce n'est **pas une paire indépendante**. Quel que soit le verdict,
  le registre reste **8 SOLIDES / 18 paires jugées à 200 nuls** et le
  compte stratifié 6/7 ; le verdict §8.116 est rapporté comme
  consolidation de l'arbitrage MTAP, hors registre. Aucun changement
  de registre après coup.
- Extraction par script neuf + vérification indépendante (relecture
  des 201 `master_results.json` — réel + 200 nuls — par un second
  script, écart 0 exigé sur S_sep, max_separation, MC, Delta et les
  comptages de verdict).

## 4. Ce qui n'est PAS fait

- Aucune modification du pipeline, aucun nouveau plancher, aucune
  sélection d'indicateur après coup, aucun nul construit après
  lecture des résultats, aucune graine remplacée.
- Aucun test direct nouveau (PRMT5, survie, écrans : §8.114 les a
  faits) ; ce lot ne teste que la distribution nulle sur cette série.
- La marche de niveau multi-flux (§8.46.4) n'est pas re-testée ; le
  verdict §8.36 (pas de rupture sous l'ordre MTAP) n'est pas touché.
- Jamais toucher tlogNext-pdac-phase2, universal-log-research, Kaggle.

## 5. Sorties

- Ce protocole `PROTOCOL_8116_mtap_200nuls.md` (SHA noté dans la
  section) ; YAML `pipeline-nulls-lot-8116-mtap.yml` ;
  `nulls_8116_sha256.json` ; scripts d'extraction et de vérification
  indépendante ; `extraction_8116.json` ; `nulls_8116_table.csv` ;
  `section_8.116_*.md` ; `PROVENANCE_8116.md`. Travail sous
  `~/workspace/runs/pdac-v6/`, lot dans `lot_8116/`.

## 6. Limites connues d'avance

- n = 177 tumeurs, 12 flux ; nul = permutation conjointe, il ne teste
  que l'ordre MTAP, pas la structure marginale ni la composition.
- 13 des 200 nuls ont déjà été vus (§8.46/§8.50) : convention des
  consolidations du projet, nommée ; les 187 frais sont le gros du
  pool et leurs comptages propres seront aussi rapportés.
- S_sep ≈ max_separation (stabilité ~0,99) : distribution d'un
  maximum sur les seuils, sensible au `best_config` choisi par run.
- Le plancher 0,07 est un critère hérité, pas une loi physique.
