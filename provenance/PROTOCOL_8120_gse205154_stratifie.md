# PROTOCOLE GELÉ §8.120 — Discrimination GSE205154 : nul stratifié sur le devenir métastatique

Date de gel : 14 décembre 2026, 19h03 EST (Montréal), APRÈS l'audit des
métadonnées (§0) et AVANT toute construction de nul stratifié et tout
run §8.120. Go de Zackary 14 déc. 2026 18h51 : « Fait tout cela »
(lot §8.119 + §8.120 + §8.121). Aucun paramètre ne change après les
résultats. Livre blanc non édité ici ; section autonome + provenance
dans `~/workspace/runs/pdac-v6/` ; YAML navigateur, fusion/PDF/Release
par le parent.
Pipeline v6.2 `~/workspace/runs/biophysique-hp35/universal_v6.2.0_cohen.py`
SHA-256 `f07567c48a5625060c6c4dd7dbed3dd2df915b5c24c91ed6e8a4b735e5ec3abf`
(re-vérifié avant ce gel, jamais modifié), `--mode fast`.
Builder stratifié gelé `build_null_895_stratifie.py` SHA-256
`d93eb2f69fe2bcdc492873ad20b8ae5864e66143c8c16e0f45b2155491e6aaf2`
(permutation de lignes entières à l'intérieur des strates, contrôle
`step` inchangé, minimum de strate 10, `--strata` obligatoire).
Builder ordinaire `build_null_894.py` SHA-256
`298a7791b3c91cd4f9f4d49a077d0ffc5ed686fa43124be3168b2195fa3ce683`
(porte d'équivalence seulement, §3).
`tlogNext-pdac-phase2`, `universal-log-research`, Kaggle : jamais touchés.
Registre avant lot : 8 SOLIDES / 20 paires jugées à 200 nuls
(lecture ordinaire, inchangée par ce lot — §4).

## 0. Audit préalable — la variable de devenir est tenue, strates ≥ 10

Question d'audit gelée avant lecture des résultats : quelle variable
de devenir métastatique existe pour les 218 primaires §8.117, et
quelles tailles de strates donne-t-elle ? Aucun maxsep, aucun ρ, aucun
nul stratifié lu avant ce gel.

- Dépôt GEO GSE205154 tenu (matrice SHA
  `686582f0c00467de844d9ee93356e192da2c03c047f804f2b9d5270c4b62f152`,
  série SHA `9df141a429da8a69984a71c72a4bbbeba910c8f0f7264df05ae596165daf172b`) :
  3 lignes de caractéristiques seulement (tumor type, tissue, cell
  type) — **aucune variable de devenir par primaire dans le dépôt
  GEO**. 218 Primary/Pancreas retenues, 71 Met exclues (foie 30,
  péritoine 15, poumon 7, épiploon 3, duodénum 3, autres ≤ 2).
- Article source : Link et al., Nature Cancer 2025, PMID 39789181,
  DOI 10.1038/s43018-024-00881-3. Cohorte clinique : cohorte foie =
  métastases hépatiques développées (130 patients), cohorte poumon =
  métastases pulmonaires sans foie (35 patients) ; primaires foie-ou-
  poumon n = 76 (Fig. 1i). Accession GEO de l'article : GSE281129
  (GSE205154 en est une sous-série). Données brutes dbGaP
  phs003597.v1.p1 = accès contrôlé, **non utilisables** (budget zéro,
  ressources libres seulement).
- Variable publique : `Supplemental_Dataset_1.xlsx` du dépôt des
  auteurs `engjen/Liver_Lung_PDAC` (cité dans la déclaration de
  disponibilité des données de l'article ; SHA-256 du fichier
  `62ad13428601b8a216284d4f5b75569035d96849b4d99866564b6f4d06ef6e98`,
  293 616 octets). Feuilles utilisées : `RNA_Specimen_Metadata`
  (289 spécimens : Liver_Met_Present, Lung_Met_Present) et
  `Patient_Metadata` (422 patients : Cohort Liver/Lung/vide).
  Lecture par visualisation simple du fichier converti et
  transcription manuelle des colonnes nécessaires dans des CSV
  propres au projet ; aucun code du dépôt exécuté, chargé ou importé.
- Transcriptions auditées (portes avant gel, `build_strates_8120.py`
  SHA `7febca65cf78aebfee2e74ada565dcd25b4493f9c8ef461ad70f29c3cf3076cd`,
  rapport `audit_8120_report.json`) :
  - `audit_8120_specimens_transcription.csv` SHA
    `78030b9fcfc399bea153d909881f947ce9c59d0b0a79fce8efaefc9627027e28` :
    289/289 identifiants de spécimens égaux aux titres GEO, 0 doublon,
    218 Primary/Pancreas, 71 Met ; 0 écart type/site sur les
    primaires ; 3 écarts de site sur des Met exclues entre GEO et
    supplément (ST-00020064-M, ST-00020092-M, ST-00020154-M), nommés,
    sans effet sur les 218.
  - `audit_8120_patients_cohort_transcription.csv` SHA
    `dbad02e9c55119c36532461bc1fec07eb4478cf81b61b9184ca0248dfbcab768` :
    Patient_Metadata trié par cohorte — lignes 0–129 Cohort=Liver
    (130 patients), 130–164 Cohort=Lung (35), 165–421 Cohort vide
    (257) ; total 422, conforme aux effectifs de l'article.
  - Porte croisée : classification par indicateurs de spécimen =
    Cohort patient pour **289/289 spécimens, 0 écart** (primaires et
    Met). Primaires foie-ou-poumon = **76/218**, exactement le n = 76
    de la Fig. 1i ; foie+poumon simultanés = 19/218.
  - Reconstruction : ordre KRAS recalculé depuis la matrice TPM
    déposée, CSV de flux §8.117 (`847b3e847a6f030c90191e2876331b433a4ff24e940b0d1b01ed87d949cfdf9f`)
    revérifié valeur par valeur, **écart absolu maximal 0,0**.
- Tailles de strates (spécimens, 218 primaires) : **foie 58/218**
  (58 patients), **poumon sans foie 18/218** (17 patients,
  ST-00019598 en double T/T2), **ni foie ni poumon documenté 142/218**
  (141 patients, ST-00017945 en double). Minimum 18 ≥ 10, 3 strates
  ≥ 2 : le test gelé est utilisable. Fichier de strates
  `strates_8120_gse205154.csv` SHA-256
  `fbb81a8189dbadd2923896a769563e6765ba0001703d7ee121f448b95e7fb385`
  (step,strate ; fichier séparé, jamais une colonne de flux).

## 1. Question et lecture gelées d'avance

§8.117 : GSE205154 NON à 200 nuls ordinaires (réel maxsep 0,2123,
rang 189/201, 39/200 sous le plancher 0,07 ; Δρ médian +0,1119,
11/12 flux positifs). Trois causes possibles non tranchées :
(a) capture d'exome xGEN, (b) sélection de la cohorte sur le devenir
métastatique, (c) la cohorte elle-même. Fait déjà mesuré, nommé :
le bras tempus de GSE313117, aussi en capture, est SOLIDE-stratifié
(§8.113 variante A, 197/200) — la capture seule ne tue pas le signal.

Test discriminant gelé : nul stratifié à l'intérieur des strates de
devenir métastatique (§2). Le nul préserve l'association entre
l'ordre KRAS (step), la strate et les marginales de flux par strate ;
il ne brise que le couplage fin entre flux au-delà de la structure de
sélection.

Lecture gelée, écrite avant tout run :
- Si le verdict stratifié **reste NON** : la sélection sur le devenir
  métastatique, telle que mesurée par ces 3 strates, n'explique pas à
  elle seule le NON ordinaire §8.117.
- S'il devient **FRAGILE-stratifié ou SOLIDE-stratifié** : la
  sélection parle ; le NON ordinaire se relit comme porté par la
  structure de sélection (les nuls ordinaires, qui mélangent les
  strates, ne sont pas le bon étalon pour cette cohorte enrichie).
- **Aucun des deux ne tranche capture vs cohorte**, et le texte le
  dira : ce test ne sépare que la part « sélection mesurée ».
- Registre ordinaire **inchangé 8/20 quel que soit le verdict**
  (lecture gelée, comme §8.116) : GSE205154 reste NON au registre ;
  le verdict stratifié est une lecture de discrimination, hors
  registre.
- Analyse uniquement, jamais prédiction ; aucune affirmation
  clinique. Contrôle `step` jamais flux analysé ; pipeline aveugle
  T/Tc ; les strates vivent dans le harnais de nul, jamais dans le
  pipeline.

## 2. Strates — définition gelée

Une strate par spécimen primaire (step 0..217, ordre KRAS croissant
§8.117 inchangé) :
- `foie` : Liver_Met_Present = 1 (cohorte foie de l'article, poumon
  simultané inclus — définition de l'article : cohorte poumon =
  poumon **sans** foie). 58/218.
- `poumon_sans_foie` : Lung_Met_Present = 1 et Liver_Met_Present ≠ 1.
  18/218.
- `ni_foie_ni_poumon_documente` : aucun des deux documenté. 142/218.
  Nom honnête : ce résidu mélange récidive d'autre site, absence de
  récidive documentée et patients non réséqués sans documentation
  foie/poumon ; il est gardé comme strate propre (précédent TCGA
  « non classé », §8.106), pas fusionné ni écarté. Limite nommée :
  l'hétérogénéité interne du résidu n'est pas préservée au-delà du
  contraste foie/poumon — une stratification plus fine
  (Recurrence_Sites_4) serait un autre test, non lancé ici.
- Deux patients contribuent 2 spécimens primaires chacun
  (ST-00019598 poumon, ST-00017945 résidu) : le spécimen reste
  l'unité step, comme en §8.117 ; les deux spécimens d'un patient
  partagent sa strate.
- NA du supplément = non documenté (README du dépôt : blanc = NA) ;
  la porte croisée 289/289 contre Cohort patient établit que
  « non documenté » coïncide avec Cohort vide sur ces données.

Repli gelé d'avance (écrit avant les runs, non déclenché par
l'audit) : si une porte de construction échoue (strate < 10,
identifiants non appariés, écart de reconstruction ≠ 0), verdict
**INUTILISABLE nommé, 0 run**, et **aucune strate de substitution** —
aucune autre variable tenue (PurIST, réséqué, sexe, stade) ne teste
la question « sélection sur le devenir métastatique » ; substituer
changerait la question. Précédent §8.111.

## 3. Runs — 200 nuls stratifiés, graines 12401–12600

- Réel : run §8.117 existant (`results_fast_v62_8117_gse205154`,
  même CSV SHA `847b3e84…`, pipeline déterministe v6.2) — non relancé,
  relu à l'extraction (maxsep 0,21231912079864898, seuil
  14,035087719298245). Précédent : réels réutilisés §8.106/§8.113.
- Porte d'équivalence builder, avant tout run : fichier de strates à
  strate unique (218 lignes « unique ») + graine 12401 →
  `build_null_895_stratifie.py` doit produire un CSV **identique
  octet à octet** à `build_null_894.py` même graine ; plus contrôle
  indépendant sur un nul stratifié (contrôle inchangé, multiset de
  lignes par strate conservé, 0 NaN, même forme). Échec = arrêt §5.
- 200 nuls stratifiés, graines **nouvelles 12401–12600** (dernières
  utilisées 12001–12200 §8.117 ; §8.119 utilise ses propres graines
  hors de cette plage) :
  - porte locale : 12401–12410 (10 runs) ;
  - GitHub Actions : 12411–12590 (180 runs, blocs 0–17 × 10,
    workflow `pipeline-nulls-lot-8120-stratifie.yml` préparé exact
    ici, poussé/déclenché par le parent en navigateur ; flux CSV
    déjà dans le dépôt — commit `776cc95a` à revérifier par le
    parent —, strates + builder 895 à pousser par connecteur,
    SHA vérifiés sur le runner) ;
  - ancre locale : 12591–12600 (10 runs).
  Distribution finale = 10 + 180 + 10 = 200, inconditionnelle (pas de
  verdict de porte qui arrête la consolidation ; la porte locale
  sert d'ancre et de contrôle de chaîne).
- Commandes :
  `python3 /home/hatch/workspace/runs/pdac-v6/nulls_lot_next/scripts/build_null_895_stratifie.py --real <csv réel> --seed <graine> --control step --strata strates_8120_gse205154.csv --out <csv nul>`
  puis
  `python3 /home/hatch/workspace/runs/biophysique-hp35/universal_v6.2.0_cohen.py --input <csv nul> --mode fast --output <dossier>`.
- Dossiers `results_fast_v62_8120_gse205154_strat_nul_s<graine>`
  (local) et `results_fast_gha_8120_gse205154_strat_nul_s<graine>`
  (artefacts GitHub), jamais écrasés, lanceur reprenable
  `run_lot_8120.sh`, systemd-run chemins absolus /home/hatch.
  Exit 0 exigé. Timeout workflow 180 min/job (n = 218).

## 4. Extraction et règle de verdict gelée (§8.93 §4)

- maxsep = `run_pipeline.threshold_metadata.threshold_optimization.best_config.metrics.max_separation`
  (principal). MC secondaire = 0,3·s_norm + 0,3·stability +
  0,2·robustness + 0,2·sharpness, rapporté, jamais seul ; batterie
  complète lue par run (29 estimateurs, Q1–Q6, 4 tests de bruit,
  F1/F2 avant/après seuil, L7a/L7b, falsification, Delta) via les
  mêmes champs que §8.117.
- Plancher 0,07 sur le pool stratifié. **SOLIDE-stratifié** si réel >
  p95 des nuls stratifiés ET ≥ 95 % des nuls stratifiés sous le
  plancher (réel − nul > 0,07) ; **FRAGILE-stratifié** si réel >
  médiane mais ≤ p95, ou 50–95 % sous le plancher ;
  **NON-stratifié** si réel ≤ médiane ou < 50 %. Percentile linéaire
  numpy. Rang /201 rapporté.
- Descriptif gelé (ne décide pas) : tailles de strates, médiane de
  rang KRAS par strate, répartition des strates le long de l'ordre
  KRAS (tiers), comparaison chiffrée pool stratifié vs pool
  ordinaire §8.117 (médiane, p95, rang du réel dans chaque pool).
  Aucun autre test lancé ; les Spearman flux-vs-KRAS §8.117 sont
  inchangés (même réel) et cités, pas recalculés comme verdict.
- Extraction `extract_8120.py` (refuse un lot incomplet) +
  vérification indépendante `verify_8120_independent.py` écart 0
  exigée avant verdict : relecture des 201 master_results.json par
  un second chemin de code, recomposition du verdict, comparaison
  champ par champ.
- Registre ordinaire inchangé 8/20 quel que soit le verdict (§1).

## 5. Livrables et arrêt

- `section_8.120_gse205154_stratifie.md` (### 8.120, ## 8.120.N,
  — Fin de la §8.120. —), langage simple d'abord, chaque nombre avec
  numérateur/dénominateur, ce que ça veut dire et ne veut pas dire,
  limites ; `PROVENANCE_8120.md` ; `extraction_8120.json` ;
  `table_8120_200nuls_stratifies.csv` ; YAML exact pour le parent.
- Arrêt : porte d'équivalence échouée, SHA ≠ gel, strate < 10 à la
  construction, exit ≠ 0 non résolu, écart de vérification ≠ 0 :
  arrêt, rapport honnête, verdict INUTILISABLE nommé si la variable
  devient inutilisable (§2).
- Aucune fusion/PDF/Release dans ce chantier (parent).
