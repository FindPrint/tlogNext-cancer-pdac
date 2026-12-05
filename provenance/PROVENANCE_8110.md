# PROVENANCE §8.110 — Consolidation GSE310252 à 200 nuls (4 décembre 2026)

Provenance complète du lot §8.110 (consolidation à 200 nuls de la
dix-huitième paire GSE310252, §8.109). Règle permanente :
provenance toujours nommée — source complète, nature des lignes,
comment chaque valeur a été produite, hachages des données, ce
qui manque. Aucune valeur inventée ; chaque nombre de la section
§8.110 est relu depuis `extraction_8110.json`, le protocole gelé
ou un fichier listé ici.

## 1. Source des données (données brutes) — reprise du §8.109

- **Ouvrage / série :** NCBI GEO **GSE310252**,
  « Transcriptome-based classification of resected pancreatic
  ductal adenocarcinoma enhances prognostic modelling accuracy
  of overall survival following adjuvant treatment ».
- **Auteurs :** Lansbergen MF, Lanting VR, Manoukian P,
  Besselink MG, Kazemier G, de Hingh IHJT, Liem MSL, van Eijck
  CHJ, van der Harst E, de Meijer VE, van Dam RM, Stommel MWJ,
  Koster J, et coll. (liste PubMed, PMID 42041032).
- **Publication :** *Int J Cancer* 2026 (epub 27 avr. 2026,
  numéro 1er sept. 2026 selon PubMed). PMID 42041032 :
  https://pubmed.ncbi.nlm.nih.gov/42041032/
- **Dépôt :** NCBI Gene Expression Omnibus. Série soumise
  18 nov. 2025, publique 14 avr. 2026, dernière mise à jour
  3 déc. 2026. Contact GEO : Richard Volckmann, Cancer Center
  Amsterdam, Amsterdam UMC, Pays-Bas. Cohorte : Dutch Pancreas
  Parel biobank, tumeurs PDAC primaires réséquées fresh-frozen,
  cellularité > 30 %, 461 collectés → 118 séquencés. Plateforme
  GPL24676 (Illumina NovaSeq 6000).
- **URL série :** https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE310252
- **URL matrice déposée :** https://ftp.ncbi.nlm.nih.gov/geo/series/GSE310nnn/GSE310252/suppl/GSE310252_matrix2log_20251117.txt.gz
- **Fichier local :** `~/workspace/runs/pdac-v6/GSE310252_matrix2log_20251117.txt.gz`,
  19 711 328 o, SHA-256
  `d902a680aa7b6e2e26d0f477e6c457263e11797421cc5ac6c700afb75f80159c`.
  33 129 lignes ENSG × 118 échantillons, 0 NaN, valeurs
  min −4,3743 / médiane 1,1844 / max 24,8513. Nature des
  valeurs : comptages normalisés TPM par isofox (Hartwig
  Medical Foundation), corrigés pour le RIN par
  `removeBatchEffect` (limma), transformés log2, référence
  Ensembl GRCh37 (ensh37) version 75, bibliothèques KAPA RNA
  HyperPrep RiboErase (ARN total, 50–100 ng). Aucune
  transformation, mise à l'échelle, correction ou imputation
  supplémentaire par ce projet.
- **Matrice série (métadonnées) :**
  `~/workspace/runs/pdac-v6/criblage_8109/GSE310252_series_matrix.txt.gz`,
  5 736 o, SHA-256
  `aef313ecfa3b823ab2efa94f33e079e6637f4682dd7702eabc4e081f004cac25`.
  118 GSM (GSM9292492–GSM9292609), 118 titres uniques.
  Patients avec et sans traitement néoadjuvant inclus par les
  auteurs ; aucune caractéristique NAT par échantillon dans le
  dépôt — limite nommée, aucun tri fait.
- **CSV réel des flux** : `pdac_8109_gse310252_fluxes.csv`,
  SHA-256
  `32e874537fc6de7ff3120d5882e24bed1c1e30c47bf664014ebbdc8a0e2a19ed`,
  118 lignes × 13 colonnes (colonne `step` 0..117, rang humain
  d'ordre KRAS croissant, tri stable, puis 12 flux v4 : PGC,
  REG4, CLDN18, MUC17, MUCL3, CR2, KRT20, MUC2, GSTM1,
  CEACAM5, CLCA1, MUC16). Construit au §8.109 par
  `build_fluxes_8109_gse310252.py` (SHA-256
  `a6dad29534066e387504e65eadb8b1f43fa5a27adee9167293f0268e48923cd1`) ;
  mapping HGNC REST symbole approuvé → ENSG vérifié en direct
  le 4 déc. 2026 (MUCL3 HGNC:21666 ENSG00000168631,
  prev_symbol DPCR1 ; KRAS HGNC:6407 ENSG00000133703, axe
  seulement, jamais une colonne). Cas complets 118/118, 0 NaN.
  Le réel n'a pas été re-couru ici : le run
  `results_fast_v62_8109_gse310252` est le même qu'au §8.109
  (`master_results.json` SHA-256
  `cc60d9511c8baf5d4d47588bb629ec4e61eb1a7163e897c5578a2b0c837ce88c`).
- **Valeurs KRAS** pour les tests directs : log2 KRAS relus
  depuis la matrice déposée (ENSG00000133703), triés par ordre
  croissant (= ordre des lignes du CSV réel), même méthode
  qu'en §8.109 ; ρ identiques bit à bit à
  `extraction_8109.json` (SHA-256
  `d5dd6b72f577cc8f9263157778dcbf4c7e573aab18d1e03959a94b89576c36f1`).
- Provenance complète du choix de cohorte (criblage, portes,
  indépendance au standard du projet, recouvrement possible
  E-MTAB-6830 non tenue) : `PROVENANCE_8109.md` (SHA-256
  `17bf209c541e894290606658a5d6489ad2402267423290e22fdbeb4cf7832b3a`)
  et `section_8.109_gse310252.md` (SHA-256
  `c97ee076347a4312b04a03fac3ec770a32a659968cde76aad1f0ccf2c4d8acec`).

## 2. Protocole gelé

- `PROTOCOL_8110_gse310252_200nulls.md` (16 052 o, 299 lignes),
  SHA-256
  `46bdc2b37e8de88d768e842f40ffde6a3b81edf99b6057dcc37de7c175dfd46a`,
  gelé 4 déc. 2026 18h30 EST (23h30 UTC), avant toute
  construction de nul et avant tout run du lot §8.110. Modèle :
  `PROTOCOL_8105_gse313117_200nulls.md` (SHA-256
  `958462c7bb5e70317566695fdfbb62fe92b59bf9603e1c6359a15439df7c2523`).
- Go de Zackary : « Lance les deux lots, publie tout ensemble »
  (4 déc. 2026 18h29 EST). Split gelé, surtout GitHub : 180
  runs GitHub (blocs 0–17, graines 12001–12180) + 10 runs
  locaux (bloc 18, graines 12181–12190, ancre de recoupement).
- Règle de verdict gelée : §8.93 §4, plancher 0,07 ; SOLIDE si
  réel > p95 des 200 nuls ET ≥ 95 % des nuls sous le plancher ;
  FRAGILE si réel > médiane mais ≤ p95, ou 50–95 % sous le
  plancher ; NON si réel ≤ médiane ou < 50 % sous le plancher.
  s42 exclu (nul de référence §8.109, maxsep 0,1630, écart
  +0,2461, déjà compté dans l'A2 classique).
- Formulation en analyse uniquement, jamais de prédiction ;
  aucun jugement clinique ; MC jamais seul, toujours compagnon.
- Interdits respectés : aucun push GitHub, aucun déclenchement
  de workflow, aucune fusion dans le livre blanc, aucun PDF,
  aucune Release, aucune modification du pipeline, dépôts
  `tlogNext-pdac-phase2`, `universal-log-research` et Kaggle
  jamais touchés (déclenchement et récupération GitHub par le
  parent).

## 3. Nuls (10 anciens + 190 frais, graines 12001–12190)

- Builder gelé : `nulls_lot_next/scripts/build_null_894.py`,
  SHA-256
  `298a7791b3c91cd4f9f4d49a077d0ffc5ed686fa43124be3168b2195fa3ce683`,
  appelé avec `--control step`. Méthode inchangée (successeur
  de `build_null_893.py`, SHA
  `572b55bc6d2b14e349e42850076e7ada331996da3a82947ca66bc08e2556f467`,
  seul changement : `--control` obligatoire et explicite,
  correctif de l'audit externe du 27 nov. 2026 ; tests 4/4 le
  27 nov. 2026) : permutation de lignes entières
  (`rng = np.random.default_rng(graine)`,
  `perm = rng.permutation(n)`), colonne de contrôle (`step`)
  inchangée ; assertions (contrôle inchangé, mêmes lignes en
  multiset, 0 valeur manquante).
- Non-régression exigée par le protocole (§0, bloquante) :
  reconstruire le nul s9711 avec 894 (`--control step`) à
  partir du CSV réel et comparer octet à octet au fichier
  §8.109 existant (`pdac_8109_gse310252_fluxes_nul_s9711.csv`,
  SHA-256
  `58459e21830b6a9a7cf283ea8023963665fc4799dafeef288b546bb0f944345b`)
  — **RÉUSSIE en phase A**, avant le lot (toute différence d'un
  octet aurait bloqué le lot).
- Disjonction des graines (arithmétique exacte, avant le gel) :
  12001–12190 ∩ 9711–9720 (§8.109) = VIDE ; ∩ 10001–11200
  (lot stratifié §8.106) = VIDE ; ∩ 11201–11400 (réserve
  §8.106) = VIDE ; ∩ 9521–9710 (§8.105) = VIDE ; ∩ 9511–9520
  (§8.102) = VIDE ; ∩ 9311–9500 (§8.101) = VIDE ; ∩ 9301–9310
  (§8.99) = VIDE ; ∩ 9111–9300 (§8.98) = VIDE ; ∩ 9101–9102
  (validation Kaggle, non lancée) = VIDE ; ∩ {42} = VIDE.
- Anciens nuls §8.109 (10) : dossiers
  `results_fast_v62_8109_gse310252_nul_s9711` … `s9720`,
  valeurs reprises dans `extraction_8110.json` (médiane
  0,21474901668874818, p95 0,2613774940200084, 100 % sous le
  plancher, rang du réel 11/11 contre eux seuls).
- Nuls locaux (10) : construits par `build_nulls_8110.sh`
  (SHA-256
  `cf84d2029150133a5f5e14cf3fc55513134093f84a3757f8d833fc49183a379d`),
  SHAs dans `nulls_8110_local_sha256.json` (SHA-256
  `966579b3178e3ed4cb6f83097711daa9950930bc70d165c52e646618a8c62cf5`,
  10/10 construits, SHAs distincts) :
  s12181 `7135a8b9…`, s12182 `a736f3f9…`, s12183 `94ec22c7…`,
  s12184 `4414cfc7…`, s12185 `651e3116…`, s12186 `532eec49…`,
  s12187 `2eba5f94…`, s12188 `058a30cb…`, s12189 `aa302037…`,
  s12190 `e3b75ca7…` (SHAs complets dans le fichier JSON).
- Nuls GitHub (180) : construits sur le coureur avec le même
  builder gelé (copie du dépôt `scripts/build_null_894.py`,
  SHA vérifié par lecture raw = `298a7791…` le 4 déc. 2026) ;
  les CSV nuls eux-mêmes ne sont pas sur le disque local (même
  limite qu'au §8.98/§8.101/§8.105) — leur identité repose sur
  le builder gelé + la formule des graines
  (`FIRST = 12001 + bloc*10`, `LAST = FIRST + 9`) + les
  vérifications SHA du workflow (v6.2, CSV réel, builder).

## 4. Pipeline et runs

- Pipeline : `universal_v6.2.0_cohen.py`
  (`~/workspace/runs/biophysique-hp35/`), SHA-256
  `f07567c48a5625060c6c4dd7dbed3dd2df915b5c24c91ed6e8a4b735e5ec3abf`,
  vérifié avant (4 déc. 23h31:05Z) et après le lot local,
  jamais modifié ; copie du dépôt vérifiée par lecture raw le
  4 déc. 2026, même SHA. Mode `fast`, commande identique au
  §8.109.
- **Piste locale (10 runs, s12181–s12190).** Lanceur
  `run_lot_parallel2.sh` (tel quel, non modifié, reprenable),
  2 workers, `tasks_8110.txt` (SHA-256
  `4751b6654277e322d4c79ce6775fe3b8945bf4e125ee64b5c499fec48dc95c7a`),
  logs `logs_8110/` (10 logs + résumé
  `summary_20261204T233105Z.log` : 10/10 exit 0, 0 échec),
  `systemd-run` (unité `v62-lot-8110`), hook `watch_8110.sh`
  (SHA-256 `0f780b70…`, unité `v62-lot-8110-watch`, tour de
  15 min). Journal `watch_8110.log` : 4 déc. 23h31:13Z 0/10 ;
  23h46:40Z 2/10 ; 5 déc. 00h02:09Z 6/10 ; 00h17:22Z 10/10
  TERMINÉE. ~46 min d'horloge (n = 118). Marqueur
  `LOT_8110_DONE` (10/10, 2026-12-05T00:17:22Z, V6_SHA_OK).
- **Piste GitHub (180 runs, s12001–s12180).** Workflow
  `pipeline-nulls-lot-8110-consolidation.yml` (5 300 o,
  SHA-256
  `32af1390bab73d6f72f0d4386684db837e06dd9cb37c9c84bd51956f2fcec16c`),
  calqué sur le workflow §8.105 ; matrice
  `pair: [gse310252]` × `block: [0..17]` (18 jobs, `pair`
  dimension de matrice, leçon du 22 nov. 2026) ; chemins
  `data_flux/` uniquement ; déclenchement manuel
  (`workflow_dispatch`) par le parent ; vérification SHA de
  v6.2 + CSV réel (`32e87453…`) + builder avant de tourner ;
  `timeout-minutes: 120` ; artefacts
  `nulls-8110-gse310252-s12001-s12010` … `s12171-s12180` (18,
  `master_results.json.gz` seulement, rétention 7 jours).
  Run ID **47453560189**, 4 déc. 2026 au soir EST (environ
  19h19–20h15 selon le parent ; heures exactes non consignées
  dans les fichiers tenus ici), **18/18 jobs `success`**.
- **Récupération (par le parent).** 18 artefacts téléchargés
  (18/18, `unzip -t` 18/18 OK) ; décompressés dans
  `results_fast_gha_8110_gse310252_nul_s<graine>/`
  (180/180 `master_results.json`, `gzip -t` 180/180 OK,
  0 corrompu).
- **Lot complet : 201/201 `master_results.json`** (1 réel +
  10 anciens + 10 locaux + 180 GitHub), tous JSON valides
  (0 invalide), vérifiés présents avant l'agrégation.
- **Ancre de recoupement local.** Nuls locaux s12181–s12190 :
  min 0,14143807651019155, médiane 0,2180001205656807, max
  0,29650725355142576, 10/10 sous le plancher ; nuls GitHub
  s12001–s12180 : min 0,12929195767730664, médiane
  0,20535961008907783, p95 0,3099206980108437, max
  0,5496801275942244, 175/180 sous le plancher. Tous les 10
  nuls locaux dans la plage GitHub, rangs 5 à 168 chacun parmi
  les 180 GitHub plus lui-même (181 valeurs). Aucun effet de
  plateforme visible (comparaison descriptive, 10 locaux
  seulement, pas un test).

## 5. Extraction et jugement

- Script : `extract_8110.py` (12 344 o), SHA-256
  `67c56d270507d37fe00ca9989f79f8c49809f21eb1d49a174eb33820da4a910d`,
  adapté de `extract_8105.py` (SHA `18a528b5…`) et de
  `extract_8109.py` (SHA `fb9b1918…`) pour la lecture KRAS.
  Garde-fou : refuse d'agréger un lot incomplet (exit 2 +
  liste des manquants) — lancé seulement après les 201
  `master_results.json`.
- Sortie : `extraction_8110.json` (16 951 o), SHA-256
  `1a8e5865a2ada6348cbda32a19c8fad0f3ea4fd002c4c78940b480a3d9dd8cfa`.
- **Contre-vérification indépendante** :
  `verify_8110_independent.py` (5 180 o), SHA-256
  `c2720df9cbcb51884896e25468f05c29867deb2fa3f4eb5f67b0242410636c6c`
  — seconde route, chemin de lecture direct, sans le code de
  `extract_8110.py` : les 201 `maxsep` relus un par un,
  **201/201, écart maximal 0,0**, statistiques re-dérivées.
  Elle produit la table `nulls_8110_gse310252_table.csv`
  (20 824 o), SHA-256
  `bf22c84ec22eb11c43642b2ba5d2c2f984651c10857c5220405bb4fcbf69bc95`,
  202 lignes (en-tête + réel + 200 nuls ; colonnes `label,
  graine, piste, maxsep, mc, seuil, ecart_reel_moins_nul,
  sous_plancher_0.07` ; pistes : 10 `ancien`, 180 `github`,
  10 `local`).
- Chemin de lecture : `master_results.json` →
  `run_pipeline/threshold_metadata/threshold_optimization/best_config/metrics/max_separation`.
  p95 par interpolation linéaire (méthode numpy par défaut),
  médiane standard. MC pipeline = 0,3·s_norm + 0,3·stabilité +
  0,2·robustesse + 0,2·sharpness (formule réplique §8.93).
- **Verdict (règle gelée §8.93 §4, plancher 0,07) : SOLIDE à
  200 nuls.** Réel maxsep 0,4090395028144837 (seuil
  13,333333333333334 ; s_norm 0,2017150945904846, stabilité
  0,9831649644518748, robustesse 1,4452120129541047e-35,
  sharpness 0,02824396184555417) ; nuls (200) : min
  0,12929195767730664, médiane 0,2057546573388797, p95
  0,30500807622190546, max 0,5496801275942244 ; % sous le
  plancher 97,5 % (195/200, il en fallait 190, marge 5 nuls) ;
  d contre médiane +0,203284845475604 ; d contre p95
  +0,10403142659257825 ; rang 200/201 ; 1 nul au-dessus du
  réel. Plus petit écart −0,14064062477974065 (s12151,
  0,5496801275942244). Les 5 nuls au-dessus du plancher, tous
  GitHub : s12151 (−0,14064062477974065), s12025
  (0,3575864011903666, +0,05145310162411709), s12150
  (0,3548266857808206, +0,0542128170336631), s12156
  (0,3512738512892131, +0,05776565152527058), s12043
  (0,343920728416478, +0,06511877439800567) ; 6e nul s12159
  (0,33614147513879095, +0,07289802767569276, déjà sous le
  plancher).
- Rappel 10 nuls (§8.109) : médiane 0,21474901668874818, p95
  0,2613774940200084, 100,0 % (10/10), rang 11/11, verdict
  SOLIDE — confirmé à 200 nuls (p95 +0,0436, % 100,0 → 97,5,
  verdict inchangé ; précédents §8.101 SOLIDE→FRAGILE et
  §8.105 FRAGILE→SOLIDE, ici ni l'un ni l'autre).
- Scores compagnons (analyse seulement, jamais condition du
  verdict) : MC réel 0,3611128100818186 (nuls : médiane
  0,33309735684624553, p95 0,44881433047443003, min
  0,3197684867817004, max 0,5402754545299008 ; 25/200 nuls
  MC ≥ réel — ne sépare pas, cohérent §8.35) ; Delta réel
  1,952884 ; falsification Δ vs nul 0,177498, non significative
  (`is_significant_nonlinearity: false`) ; L7a up (confiance
  0,3358394341523926) ; L7b FRAGILE (light) ; F1 vitesse max
  0,6561346746431012 ; F2 courbure max 0,24428482649061625 ;
  cascade T_-2..T_+2 [4,1459203190126015 ; 29,01200276499808 ;
  60,764622866081154 ; 64,31290943433055 ; 100,0].
- Tests directs : Spearman flux vs KRAS (même CSV, mêmes
  valeurs qu'au §8.109, identiques bit à bit à
  `extraction_8109.json`) : CEACAM5 +0,3484528100679646,
  CLDN18 +0,3285053265113086, REG4 +0,3130782841924175, MUC17
  +0,1873357716884926, KRT20 +0,18682297953921884, MUCL3
  +0,07753662090651124, PGC +0,03388833905124518, MUC2
  +0,03278449045632405, CLCA1 +0,015373152410313548, CR2
  +0,011051479228519581, MUC16 −0,04279104079702285, GSTM1
  −0,28538194938992545. Δρ médian +0,05571247997887821 ; flux
  positifs 10/12.

## 6. Registre A2-distrib (lectures, pas mise à jour)

- Le registre A2/LOO appartient au coordinateur/parent
  (§8.99.4) ; ce chantier ne met à jour AUCUN registre : il
  publie le verdict à 200 nuls de GSE310252 et les lectures
  comptables possibles sous les deux conventions en usage, à
  charge pour le parent de trancher à la fusion.
- État avant §8.110 : 17 paires jugées à 200 nuls (16 PDAC +
  HP35), 7 SOLIDES (6 PDAC + HP35). Après : 18 paires jugées
  (17 PDAC + HP35), 8 SOLIDES (7 PDAC + HP35) — GSE310252 est
  la 7e paire PDAC SOLIDE à 200 nuls, la 8e avec HP35.
- **Convention du protocole gelé §5** (dénominateur PDAC =
  paires PDAC jugées) : A2-distrib **7/17 PDAC, 8/18 avec
  HP35** ; LOO **6/16 PDAC, 7/17 avec HP35**. Lecture publiée
  par `extraction_8110.json` (`a2_lecture`, avec la note
  « Registre A2/LOO au coordinateur/parent (§8.99.4) ; ce
  script ne met à jour aucun registre »).
- **Convention §8.101.7 telle qu'appliquée au §8.105**
  (dénominateur = total des paires jugées ; au §8.105 : 6/17
  PDAC, 7/17 avec HP35) : A2-distrib **7/18 PDAC, 8/18 avec
  HP35** ; LOO **6/16 PDAC, 7/17 avec HP35**.
- Les deux conventions ne diffèrent que par le dénominateur de
  la lecture PDAC (17 vs 18) ; numérateur, lecture avec HP35
  et LOO identiques. Tranche au parent à la fusion.
- A2 classique **13/18, inchangé** (s42 de GSE310252 déjà
  compté au §8.109). C3 reste levée (§8.71) — ce lot ne la
  re-teste pas.

## 7. Fichiers du chantier (avec SHA-256)

| Fichier | Taille | SHA-256 (début) |
|---|---|---|
| `PROTOCOL_8110_gse310252_200nulls.md` | 16 052 o, 299 lignes | `46bdc2b3…fd46a` |
| `build_null_894.py` (dans `nulls_lot_next/scripts/`) | — | `298a7791…e683` |
| `build_nulls_8110.sh` | 1 544 o | `cf84d202…79d` |
| `nulls_8110_local_sha256.json` | 1 588 o | `966579b3…cf5` |
| `tasks_8110.txt` | 1 060 o | `4751b665…5c7a` |
| `watch_8110.sh` | — | `0f780b70…d975` |
| `pipeline-nulls-lot-8110-consolidation.yml` | 5 300 o | `32af1390…16c` |
| `extract_8110.py` | 12 344 o | `67c56d27…910d` |
| `extraction_8110.json` | 16 951 o | `1a8e5865…8cfa` |
| `verify_8110_independent.py` | 5 180 o | `c2720df9…36c6c` |
| `nulls_8110_gse310252_table.csv` | 20 824 o, 202 lignes | `bf22c84e…bc95` |
| `section_8.110_consolidation_gse310252_200nuls.md` | — | (SHA dans le rapport du chantier) |
| `PROVENANCE_8110.md` (ce fichier) | — | (SHA dans le rapport du chantier) |

Pipeline v6.2 (jamais modifié) : SHA-256
`f07567c48a5625060c6c4dd7dbed3dd2df915b5c24c91ed6e8a4b735e5ec3abf`.
CSV réel : SHA-256
`32e874537fc6de7ff3120d5882e24bed1c1e30c47bf664014ebbdc8a0e2a19ed`.
Matrice déposée : SHA-256
`d902a680aa7b6e2e26d0f477e6c457263e11797421cc5ac6c700afb75f80159c`.
Run GitHub 47453560189 : 18/18 jobs `success`, 18 artefacts
(`unzip -t` 18/18 OK, `gzip -t` 180/180 OK, 0 corrompu).
180 dossiers `results_fast_gha_8110_gse310252_nul_s<graine>/`
(180/180 `master_results.json`). 10 dossiers
`results_fast_v62_8110_gse310252_nul_s12181` … `s12190`
(10/10 exit 0). 10 dossiers
`results_fast_v62_8109_gse310252_nul_s9711` … `s9720` et réel
`results_fast_v62_8109_gse310252` (§8.109, non re-courus).
Journaux : `logs_8110/` (10 logs + résumé), `watch_8110.log`,
marqueur `LOT_8110_DONE`.

## 8. Nature des lignes et ce qui manque

- **Nature des lignes.** Le CSV réel : 118 tumeurs PDAC
  primaires réséquées, 12 flux d'expression tumorale (log2 TPM
  corrigés RIN, mesures instrumentales déposées, ordre KRAS
  ascendant — un axe d'analyse, pas un temps) ; `step` est un
  rang humain 0..117, pas une mesure ; MUCL3 est la mesure du
  gène historiquement nommé DPCR1 (mapping HGNC vérifié). Les
  nuls : permutations de lignes entières du même CSV (mêmes
  valeurs en multiset, ordre détruit, colonne `step`
  inchangée) — des nuls de permutation, pas des réplications
  indépendantes : le verdict mesure la position du réel dans
  cette distribution précise de 200 permutations. Les
  `master_results.json` : sorties mesurées du pipeline v6.2
  (mode fast), pas des valeurs humaines. Aucune valeur
  inventée, imputée ou mise à l'échelle par ce chantier.
- **Ce qui manque (nommé).** Consolidation stratifiée (§8.106)
  non faite pour cette paire : les 200 nuls sont des
  permutations sans stratification, la question du nul
  stratifié reste ouverte pour GSE310252. Les CSV des 180
  nuls GitHub ne sont pas détenus localement (identité par
  builder gelé + formule des graines + vérifications SHA du
  workflow). Caractéristique traitement néoadjuvant par
  échantillon absente du dépôt GEO (NAT et chirurgie immédiate
  mélangés, aucun sous-groupe construit). Indépendance au
  standard du projet, non prouvée patient par patient ;
  recouvrement possible avec E-MTAB-6830 (non tenue) nommé au
  §8.109. Fichiers bruts RNA-seq non déposés par les auteurs.
  Heures exactes du run GitHub 47453560189 non consignées dans
  les fichiers tenus ici (4 déc. au soir EST, environ
  19h19–20h15 selon le parent). Le dénominateur A2-distrib
  (7/17 selon le protocole §5, 7/18 selon la convention
  §8.101.7 appliquée au §8.105) attend la tranche du parent à
  la fusion ; mise à jour du registre au parent/coordinateur.
  Aucun jugement clinique : ce lot porte sur l'instrument, pas
  sur un remède.
