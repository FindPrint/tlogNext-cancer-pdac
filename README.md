# Cancer du pancréas (PDAC) — pipeline universel v6.2

Version anglaise : [README_EN.md](README_EN.md) — English version

Dépôt public de travail du projet PDAC : recherche d'un remède pour le
cancer du pancréas avec le pipeline universel de détection de ruptures
(v6.2), données ouvertes, protocoles gelés, résultats vérifiés.

## État au 22 décembre 2026

- Livre blanc : `livre-blanc-pdac-v6.md`, 2211 pages (PDF partagé séparément),
  SHA-256 `b3a5c4e6b2d51db2d46e21e8a49e9934af78cb756a52d3f7a96de18371018ade`
  (52893720 octets), sections §8.1–§8.129. Le fichier Markdown ici a pour SHA-256
  `24968496d7c38c20833b1440f4270453d7d15aabf0bfc117182a0da1c5336074`
  (39874 lignes).
- Livre blanc (anglais) : `livre-blanc-pdac-v6-en.md`, 816 pages (PDF anglais
  partagé séparément), SHA-256 `c1f94d9e8375c6d630e9c439af7dd268134348ef1815dbeb73fee986ad7632b0`
  (39081546 octets), traduction complète du livre blanc (nombres, SHAs,
  noms de fichiers et code identiques). Le fichier Markdown anglais ici a pour
  SHA-256 `c789e04beb288502b474b60840a581245c1768e1a958a60fce49461ece1fb2d1` (38807 lignes).
- Pipeline : `universal_v6.2.0_cohen.py`, version de travail, SHA-256
  `f07567c48a5625060c6c4dd7dbed3dd2df915b5c24c91ed6e8a4b735e5ec3abf`.
  v6.1 = référence, v6 = historique. `universal_v6.3.0_cohen.py`
  (recomposition du score MC) est joint pour vérification : proposition
  REJETÉE (§8.49), v6.2 reste la version de travail.
  `universal_v6.4.0_cohen.py` (recomposition du MC par la
  récurrence-concentration) est joint pour vérification : proposition
  REJETÉE (§8.52), v6.2 reste la version de travail.
  `universal_v6.5.0_cohen.py` (score composite) est joint pour vérification :
  proposition REJETÉE (§8.95), v6.2 reste la version de travail.
  `universal_v6.2.1_cohen.py` (masque inf dans `compute_harmonic_mc_progress_axis`,
  audit externe 27 nov. 2026) est joint pour vérification : candidate NON ADOPTÉE,
  v6.2 reste la version de travail (non-régression 28 nov. 2026 : TCGA v4 réel + nul graine 42, scores de décision identiques à v6.2 à 0,0 exact (maxsep 0,46234232 / 0,16958013, MC 0,372047 / 0,326773, seuils 10,8696 / 81,5217) ; entrée inf synthétique (1 cellule MUC16 = inf) : scores identiques entre v6.2 et v6.2.1 (maxsep 0,46167456, MC 0,371953, Delta 4,19, exit 0), 5 feuilles NaN/inf identiques (diagnostics Q6) — le masque ne change rien d'observable sur ce test (défense en profondeur)).
- Le verdict §8.90 (audit complet, 21 nov. 2026, lecture seule, 4 volets, aucun run) :
  le podcast a dit juste sur un point précis (`maxsep` 6/8 contre MC 1/8, chiffres exacts
  re-vérifiés ; GSE79668 renverse +0,1447 contre 13 nuls ; MTAP 10/10) mais a exagéré en
  généralisant (6/8 tient à une paire, ICGC charnière ; rotations sans doublon 37/48, pas
  48/48 ; paires récentes contraires : GDC fragile confirmé +0,0314, GSE194249 NON −0,0239) ;
  0 écart numérique sur 9 chiffres clés re-vérifiés, 1 coquille de SHA corrigée par addendum
  daté (PROVENANCE_889 §7) et 7 autres incohérences corrigées (dont le titre §8.51, révisé
  par le §8.54) ; aucun avertissement médical visible (0 occurrence de « conseil médical »
  ou « oncologue »), aucune recommandation clinique directe, faits cliniques tous conformes
  — texte d'avertissement renforcé au §8.90.3.4, sa mise en tête du document était une dette
  de gabarit, réglée le 22 nov. 2026 (§8.93–§8.97) ; le mot « universel » est exagéré tel quel (l'Ising n'a jamais tourné en
  v6/v6.1/v6.2 ici). Corrections de Zackary (21 nov. 2026) : MC n'est jamais seul — la
  batterie entière fait le verdict ; `maxsep` est le score principal AFFICHÉ, pas le verdict.
- Les verdicts §8.128–§8.129 (22 déc. 2026) : §8.128 est une synthèse
  d'ensemble (aucun run nouveau) — ce qu'on sait, ce qu'on ne sait pas,
  ce qui trancherait — mise à jour après le verdict §8.129. §8.129,
  GDC_ORGANOID (44 organoïdes) sous les 10 loupes restantes (2 010 runs,
  extraction vérifiée écart 0) — **1 SOLIDE / 2 FRAGILE / 7 NON** : MUC17
  réel 0,3474, 194/200 nuls sous le plancher, rang 201/201 (SOLIDE) ;
  MUCL3 réel 0,3353, 181/200, rang 200/201 et MUC16 réel 0,3001,
  144/200, rang 191/201 (FRAGILE). Bilan des 12 loupes : **1 SOLIDE /
  2 FRAGILE / 9 NON** — GDC_ORGANOID rejoint les paires basculées ;
  aucune paire ne reste NON sous toutes les loupes testées. Registre
  inchangé : **8 SOLIDES / 21 paires jugées à 200 nuls**. Aucun remède,
  aucune prédiction de réponse au traitement.
- Le verdict §8.127 (21 déc. 2026) : CPTAC-3, 21e paire NON sous KRAS
  (§8.126), sous les loupes CLDN18 et REG4 (2 rotations, 402 runs,
  extraction vérifiée écart 0) — **2 SOLIDE / 2** (CLDN18 réel 0,3225,
  194/200 nuls sous le plancher, rang 201/201 ; REG4 réel 0,3507,
  200/200, rang 201/201) : le NON §8.126 était une propriété de la
  loupe KRAS (lecture descriptive gelée) ; GDC_ORGANOID reste la seule
  paire NON robuste aux trois loupes. Registre inchangé : **8 SOLIDES /
  21 paires jugées à 200 nuls**. Aucun remède.
- Les verdicts §8.124–§8.126 (19–20 déc. 2026) : CLDN18 sous nul
  stratifié par sous-type (§8.124, 603 runs, extraction vérifiée
  écart 0) — **3 SOLIDE-stratifié / 3**, la structure sous ordre
  CLDN18 existe au-delà de la composition en sous-types ; rotations
  CLDN18+REG4 sur les 6 paires NON (§8.125, 2 412 runs, concordance
  locale/GitHub bit à bit 15/15 sur le bloc complété) — **10 SOLIDE /
  2 NON**, 5 des 6 NON sous KRAS deviennent SOLIDE sous CLDN18/REG4,
  GDC_ORGANOID NON robuste ; 21e paire CPTAC-3 (§8.126, 211 runs) —
  **NON** à 200 nuls. Registre : **8 SOLIDES / 21 paires jugées à
  200 nuls**. Aucun remède.
- Les verdicts §8.123 (18 déc. 2026) : CLDN18 comme contrôle sur les
  paires SOLIDES, bras couple REG4 (12 rotations, 2 412 runs,
  extraction vérifiée écart 0) — **11 SOLIDE / 1 FRAGILE / 0 NON** ;
  CLDN18 SOLIDE sur les 5 cohortes indépendantes (200/200 nuls sous le
  plancher, rang 201/201 partout), REG4 apparié SOLIDE 5/5, bras
  secondaire IMMUNE SOLIDE et PARP FRAGILE (156/200) ; CLDN18 porte la
  structure en général, le couple (KRAS, CLDN18) est une paire d'ordres
  de référence. Registre inchangé : **8 SOLIDES / 20 paires jugées à
  200 nuls**. Aucun remède.
- Les verdicts §8.122 (17 déc. 2026) : rotation des contrôles sur les
  deux paires FRAGILES (24 rotations = 12 flux × 2 paires, 4 824 runs,
  extraction vérifiée écart 0) — **6 SOLIDE / 9 FRAGILE / 9 NON** ;
  GSE184585 tient sous presque tous les contrôles (5 SOLIDE, 6 FRAGILE,
  MUC16 seul NON), GSE181273 dépend du contrôle (1 SOLIDE CLDN18,
  3 FRAGILE, 8 NON) ; CLDN18 seul contrôle SOLIDE sur les deux paires.
  Registre inchangé : **8 SOLIDES / 20 paires jugées à 200 nuls**. Aucun remède.
- Les verdicts §8.119–§8.121 (14 déc. 2026) : GSE310252, la 8e paire
  SOLIDE, est **INUTILISABLE au nul stratifié, nommé** (aucune étiquette
  par échantillon dans les données libres ; 0 run, compte stratifié
  **6 SOLIDE-stratifié / 7 paires testées**) ; discrimination GSE205154 :
  nul stratifié sur le devenir métastatique **NON-stratifié à 200 nuls**
  (réel 0,2123, rang 190/201, 30/200 = 15,0 % sous le plancher 0,07 — la
  sélection mesurée n'explique pas seule le NON ordinaire §8.117, capture
  vs cohorte non tranché) ; veille vopimetostat/daraxonrasib : rien de
  clinique n'a bougé en 9 jours (aucun NCT de phase 3, Canada non soumis).
  Registre inchangé : **8 SOLIDES / 20 paires jugées à 200 nuls**. Aucun remède.
- Les verdicts §8.117–§8.118 (5 déc. 2026) : 20e paire GSE205154
  **NON à 200 nuls** (218 tumeurs primaires FFPE, capture d'exome xGEN,
  OHSU/Tempus ; repli nommé §8.115, protocole gelé avant tout run ; réel
  maxsep 0,2123, rang 189/201, p95 des nuls 0,2187, 39/200 = 19,5 % sous
  le plancher 0,07) — registre **8 SOLIDES / 20 paires jugées à 200 nuls**
  (7 PDAC + HP35) ; synthèse des 19 paires : hors l'écart réel−médiane,
  presque tautologique, **aucun motif non circulaire fort** ne distingue
  SOLIDE / FRAGILE / NON, H0 non rejeté. Aucun remède.
- Les verdicts §8.115–§8.116 (5 déc. 2026) : 19e paire GSE181273
  **FRAGILE à 200 nuls** (61 tumeurs FFPE stade I/II, Fudan ; choix et
  protocole gelés avant tout run ; réel maxsep 0,3932, rang 201/201, p95
  des nuls 0,3434, mais 183/200 = 91,5 % sous le plancher 0,07, sous les
  95 % exigés) — registre **8 SOLIDES / 19 paires jugées à 200 nuls**
  (7 PDAC + HP35) ; consolidation de la série MTAP à 200 nuls **SOLIDE
  sur S_sep** (réel 0,3378, p95 0,2663, 191/200 = 95,5 % sous le
  plancher, rang 201/201 ; maxsep secondaire au seuil exact 190/200 ;
  MC 55/200 ne sépare pas) — hors registre, lecture gelée avant runs.
  Aucun remède.
- Les verdicts §8.113–§8.114 (5 déc. 2026) : GSE313117 **SOLIDE-stratifié
  sous les deux variantes** décidées par Zackary (protocole gelé avant
  runs ; variante A strate tempus 57/22 : 197/200 nuls sous le plancher,
  rang 201/201 ; variante B strate rnaseq 72/7 minimum abaissé à 7 :
  194/200, rang 201/201) — compte stratifié **6/7 sous chaque variante**,
  historique §8.106 (5/6) et §8.111 (inutilisable en l'état tenu)
  inchangés ; axe MTAP/PRMT5 en profondeur : PRMT5 **hit de tête
  pan-cancer** au scan CRISPR génome entier (rang 9/17 916, FDR
  3,2×10⁻¹¹), WDR77 rang 4, pancréas seul rien à FDR < 0,05 (n = 47) ;
  délétion MTAP associée à une survie TCGA plus courte (HR ajusté 1,78,
  pronostique seulement) ; inhibiteurs PRMT5 des écrans toujours
  négatifs ; veille vopimetostat inchangée, toujours sans NCT de phase 3.
  Aucun remède.
- Les verdicts §8.111–§8.112 (5 déc. 2026) : GSE313117 au nul stratifié
  PurIST **INUTILISABLE, nommé** (fichier clinique GEO récupéré, haché,
  apparié 79/79 ; strate du bras des flux Classical 72 / Basal-like 7,
  sous le minimum gelé de 10 ; 0 nul construit, 0 run, graines
  11201–11400 non consommées ; compte stratifié inchangé 5/6 testables,
  GSE313117 SOLIDE ordinaire non testé en stratifié) ; validation
  thérapeutique mesurée sur PRINCE (74 patients, protocole gelé avant
  réponses) : **critère principal ÉCHOUÉ** — le seuil du pipeline ne
  sépare pas la réponse mesurée (répondeurs 11/23 = 0,478 sous le seuil
  contre 20/43 = 0,465 au-dessus, Δp = −0,0131, p_perm = 1,000),
  structure compagnon SOLIDE (maxsep 0,7134, 10/10 nuls sous le
  plancher) ; aucun jeu organoïde/lignée public gratuit indépendant
  n ≥ 40 avec expression libre + AUC/IC50 gemcitabine parmi les
  candidats vérifiés ; registre inchangé 8 SOLIDES/18 paires jugées.
  Aucun remède.
- Les verdicts §8.106–§8.110 (4–5 déc. 2026) : nuls stratifiés des paires
  SOLIDES — **5/6 SOLIDE-stratifié** (TCGA v4, IMMUNE_TCGA, GSE57495, HP35 à
  200/200 sous le plancher ; PARP_TCGA à la limite exacte 190/200), **ICGC
  FRAGILE-stratifié** (177/200 sous le plancher, 4 nuls au-dessus du réel —
  son SOLIDE ordinaire est relu comme porté par la structure Bailey) ;
  vopimetostat + daraxonrasib **NON CHANGÉ** pour la combinaison (phase 3
  toujours sans NCT) ; histogrammes réel contre nuls des 17 paires (§8.108) ;
  18e paire GSE310252 **SOLIDE à 200 nuls** (réel 0,4090 > p95 0,3050,
  195/200 sous le plancher, rang 200/201, MC ne sépare pas) ; registre
  8 SOLIDES/18 paires jugées à 200 nuls (7 PDAC + HP35), A2 classique 13/18.
  Aucun remède.
- Le verdict §8.105 (28 nov. 2026) : consolidation GSE313117 à 200 nuls —
  **SOLIDE** (go de Zackary « Oui, lance-la surtout sur GitHub », 28 nov. 13h21) :
  réel maxsep 0,4261 > p95 des nuls 0,3470 (+0,0791) et 193/200 nuls sous le
  plancher 0,07 (96,5 %, il en fallait 190/200) ; rang 201/201, 0 nul au-dessus ;
  180/180 runs GitHub (run 46178766261, ~29 min) + 10/10 locaux ; le FRAGILE à
  10 nuls du §8.102 ne survit pas — dans l'autre sens qu'au §8.101 ; MC réel
  0,3637 (20/200 nuls au-dessus — ne sépare pas) ; A2-distrib 6/17 paires PDAC
  (7/17 avec HP35), LOO 6/16 (5/15 paires PDAC) ; A2 classique inchangé 12/17.
  Septième paire SOLIDE à 200 nuls (sixième PDAC). Aucun remède.
- Le verdict §8.104 (28 nov. 2026) : améliorations du livre blanc (go de Zackary
  « Fait tout cela », 28 nov. 08h53) — 37 figures insérées dans les sections de
  leurs paires (cascade et carte de séparation par paire, corrélation CSD pour
  3 paires ; copies bit-à-bit des PNG des runs réels v6.2, SHAs dans
  `figures/MANIFESTE.md`) ; matrice des preuves complète (§8.104, 17 paires ×
  7 colonnes : classique 12/17, à 10 nuls 6 SOLIDES / 6 FRAGILES / 5 NON, à
  200 nuls 6 SOLIDES / 5 FRAGILES / 5 NON sur 16 paires jugées) ; traduction
  anglaise complète du livre blanc (`livre-blanc-pdac-v6-en.md`, PDF anglais
  séparé). Manque nommé : l'histogramme réel contre nuls (aucun PNG de ce type
  dans les runs). Aucun remède.
- Le verdict §8.101/§8.102/§8.103 (28 nov. 2026) : (§8.101) consolidation
  GSE184585 à 200 nuls — **FRAGILE** : réel 0,3712 > p95 des nuls 0,3014 mais
  188/200 nuls sous le plancher 0,07 (94,0 %, il en fallait 95 %) ; le SOLIDE à
  10 nuls du §8.99 ne survit pas à la consolidation ; A2-distrib 5/16 paires
  PDAC (6/16 avec HP35), LOO 5/15. (§8.102) nouvelle paire GSE313117 —
  **FRAGILE à 10 nuls** : réel 0,4261, p95 0,3614, 9/10 écarts > 0,07 ;
  Δρ médian +0,3070 ; A2 classique 12/17 (nul graine 42 : +0,1278).
  (§8.103) Delta, 6e tentative — **NON ÉLUCIDÉ** : Delta(w) est une courbe
  irrégulière non monotone, pas un escalier ; à w fixe, réel et nuls
  coïncident presque partout sauf à w = 30 (+0,34 à +0,40) ; extension B4b
  (~19 h) validée non lancée. Corrections de l'audit externe du 27 nov. :
  smoke-test YAML (poussé 27 nov.), `build_null_894.py`, `VERSION_STATUS.md`,
  résumé exécutif en tête du livre blanc, copie v6.2.1 (masque inf, candidate
  non adoptée). Aucun remède.
- Le verdict §8.100 (27 nov. 2026) : fusion des cinq dépôts en un dépôt unique
  `FindPrint/tlogNext-cancer-pdac` (PUBLIC), 7 commits, tête finale `0aaf7116` —
  v6.0+v6.1 à la racine, 4 workflows via le navigateur (API GitHub refuse les
  workflows à l'App, 403), protocoles à la racine, `README_EN.md` ; MANIFEST
  régénéré 1 718 entrées, distant = local bit à bit ; 3 anciens dépôts archivés,
  jamais supprimés ; smoke-test run GitHub nº 1 (ID 46014415035, 8 min 11 s,
  Success) — scores de décision EXACTEMENT identiques au local, seule nouveauté
  Delta +0,14 % (gigue de plateforme) ; dette Cox réglée ; kicker PDF au
  27 novembre 2026. Aucun run pipeline, aucun verdict sur le cancer.
- Le verdict §8.99 (27 nov. 2026) : nouvelle paire GSE184585 (82 tumeurs PDAC
  primaires MSKCC, GPL17586, choisie avant toute lecture d'association ;
  remappage DPCR1 → MUCL3 vérifié 5/5), protocole gelé avant tout run,
  11/11 runs v6.2 exit 0, nuls frais graines 9301–9310 : **réel 0,3712,
  médiane des nuls 0,2231, p95 0,2884, 10/10 écarts > 0,07 (min +0,0777)**
  — **SOLIDE** selon la règle gelée §8.93 §4 ; MC réel 0,3552 sous le p95 MC
  des nuls (rapporté, ne décide pas) ; tests directs partagés (Δρ médian
  −0,0098) ; **A2 classique 10/15 → 11/16** (nul graine 42 : 0,1833, écart
  +0,1879), LOO pire cas 9/14 → 10/15 ; consolidation 200 nuls non faite,
  nommée comme suite ; **correction Cox §8.12 (addendum 27 nov.) : HR
  univariés et multivariés reproduits par 3 implémentations, médiane KM
  20,0 → 20,2 mois**. Dette SHA du §8.98 soldée le 27 nov. (209/209
  vérifiés bit à bit).
- Le verdict §8.98 (22–23 nov. 2026) : suivi du §8.93, chaque paire jugée
  contre **200 nuls frais pipeline** (190 nuls neufs par paire, graines
  9111–9300, total **2 850 runs** — GitHub E1 1 520 + local 760 + GitHub E2
  570 après scission du 23 nov. ; agrégateur `analyse_lot_next.py`) :
  **6 SOLIDES / 4 FRAGILES / 5 NON — A2-distrib 6/15** (contre 5/15 au
  §8.93) ; 14/15 verdicts inchangés, seul ICGC passe FRAGILE → SOLIDE
  (réel 0,4080, p95 0,3365, 95,5 % sous plancher) ; positifs 12/15
  inchangés, LOO pire cas 5/14 ; A2 classique 10/15 inchangé ; C3 reste
  levée ; aucun remède. Les 2 850 CSV de nuls ne sont pas dans ce dépôt
  (limite de 2 000 fichiers du snapshot) : ils sont reconstructibles bit à
  bit depuis les flux réels + `scripts/build_null_893.py` + les graines ;
  les `master_results.json` des 2 850 runs sont dans les artefacts GitHub
  Actions (rétention 7 jours, jusqu'à ~29 nov.) et l'agrégation est ici
  (`results/nulls_lot_next_table.json/.csv`, registre `results/nulls_lot_next_ledger.csv`
  + `results/nulls_lot_next_LEDGER.md`). Dette SHA du §8.98 soldée le 27 nov. (209/209 vérifiés bit à bit).
- Les 5 verdicts §8.93–§8.97 (21–22 nov. 2026) : (§8.93) distribution des
  nuls — **5 SOLIDES / 5 FRAGILES / 5 NON** : A2-distrib 5/15 (12/15 positifs,
  LOO 4/14), contre A2 classique 10/15 inchangé ; 150/150 nuls frais pipeline,
  exit 0 (graines 9101–9110) ; C3 reste levée. (§8.94) Delta, nouvelle tentative
  — **NON ÉLUCIDÉ** (4e tentative, 4e échec au critère gelé du §8.39) : d_div à
  ±0,10 sur 13,5 % des runs en LOCO (30/222) ; paire médiane 40,1 % (89/222) ;
  résidu hors ±0,10 sur 50,0 % des paires (53/106) ; à w égal, Delta réel−nul
  dans ±0,10 sur 71,2 % (52/73) ; aucun run pipeline neuf. (§8.95) score
  composite v6.5 — **REJETÉ** : échoue à la porte C2 (principales 5/8, barres
  6/8 et 7/8) et reste strictement inférieur à maxsep seul (V1 5/8 contre 6/8,
  V2 31/48 contre 37/48) ; copie v6.5 construite et vérifiée, non adoptée —
  maxsep reste le score principal affiché, MC secondaire. (§8.96) universalité,
  autre cancer — **LUAD NON, BRCA CONFIRME (partiel)** : LUAD écart maxsep
  +0,0140, sous le plancher 0,07 ; BRCA écart +0,2182, 3× le plancher, nuls
  frais +0,2056 / +0,1990, mais MC ne sépare pas et L7b FRAGILE ; confirmation
  totale non testée. (§8.97) audit de la règle — **AUDIT** : 752 dossiers
  balayés — 650 propres, 102 avec la signature du doublon, tous des rotations,
  0 autre cas ; 38 occurrences « monotone »/« monotonie » lues — aucun seuil
  écarté au motif de non-monotonie ; 257 lignes avec un terme de prédiction —
  9 formulations reformulées par addendum daté ; preuves re-vérifiées (test à
  froid §8.77 à 0,0 ; `download_data_877.sh` SHA `55811136…`, EXIT:0,
  52 fichiers, 2,4 Go ; DATA_SOURCES.md 1 484 lignes, SHA `dec70e17…` ;
  v6.2/v6.1/v6 inchangés).
- Les 2 verdicts §8.91–§8.92 (21 nov. 2026, aucun run) : (§8.91) GSE194249,
  re-dérivation depuis les lectures brutes (SRA) — **PISTE FERMÉE**, lectures non
  accessibles en libre accès (SRA 0 expérience pour PRJNA799993 et PRJNA801501,
  ENA 0 run ; données brutes chez NODE, accès contrôlé OEP001744, aucune demande
  faite ; 0 téléchargement, 0 CSV, 0 run ; A2 inchangé 10/15) ; (§8.92)
  vérification vopimetostat + daraxonrasib, phase 3 — **NON CHANGÉ** pour la
  combinaison (toujours pas de numéro NCT, toujours pas de nouvelle coupe
  TNG462-C102, ORR 82 %, n=22) ; deux faits nouveaux : nouvel essai NCT07938463
  (TAP-ALK : vopimetostat + lorlatinib, CBNPC ALK+ MTAP-délété, Dana-Farber,
  première publication 16 nov. 2026) et 10-Q de Tango du 9 nov. 2026 (« aucune
  assurance » d'obtenir l'approvisionnement clinique en daraxonrasib — démarrage
  1er semestre 2027 explicitement conditionné à l'approvisionnement) ; aucune
  recommandation clinique.
- Les 3 verdicts §8.87–§8.89 : (§8.87) consolidation de la quatorzième paire
  GDC avec 10 nuls frais (graines 8871–8880, + 3 anciens = 13 nuls) —
  **FRAGILE CONFIRMÉ** : d_médian +0,0314 (réel 0,2542 contre nul médian
  0,2229), sous le seuil de consolidation 0,09 et sous le plancher 0,07 ;
  réel battu par 1 nul sur 13 (s8880, 0,2689 — rang 13/14), sous le p95 des
  nuls (d contre p95 = −0,0042) ; **2/13 écarts au-dessus du plancher** ;
  **A2 inchangé 10/14** ; 10/10 runs exit 0, vérification 14/14 à 0,0 exact ;
  C3 reste levée. (§8.88) GSE194249 à 11 flux, quinzième paire — **NON** :
  d_maxsep −0,0239 (réel 0,2306 contre nul 0,2545), le nul graine 42 sépare
  plus que le réel ; **A2 devient 10/15** (12/15 positifs), LOO 9/14 ; nuls
  frais +0,0517 / +0,0354 ; 4/4 runs exit 0, vérification 4/4 à 0,0 exact ;
  C3 reste levée ; caveat « 11 flux, DPCR1 absent » écrit. (§8.89) trois
  derniers suppléments Chen (MOESM1, MOESM2, MOESM16) et dépôts consultables
  — **PISTE FERMÉE** : aucune table par-PDO KRAS / MTAP dans les 17
  suppléments ni dans les dépôts consultables (HRA005195 et HRA010277 :
  accès contrôlé, lectures brutes ; ST003734 : lipidomique PANC-1 ;
  Code Ocean 1432248 : code seulement) ; **drogue × KRAS et drogue × MTAP
  IMPOSSIBLES** ; la question des hits du §8.84 reste sans réponse, pas
  tranchée négativement ; seule variable par-organoïde nouvelle, le statut
  CFTR MT/WT de la Fig. 14c (MOESM1), non recevable (38/46 couverts,
  MT n = 4, en conflit avec la Fig. 6e).
- Les 3 verdicts §8.84–§8.86 : (§8.84) lot drogue Chen 2025 (46 PDO × 63 AUC,
  ordonnés par sensibilité à la gemcitabine) — **CONFIRME (exploratoire, consolidée)** :
  d_maxsep +0,0982 (réel 0,3478 contre nul 0,2496), 3/3 nuls au-dessus du plancher
  (+0,1528 / +0,1607) ; **2 hits FDR < 0,05** (paclitaxel rho +0,5085, FDR 0,0191 ;
  mitomycine C rho +0,4759, FDR 0,0257) ; **Olaparib/BRCA2 répliqué** (p = 0,00015) ;
  **5/5 correcteurs CFTR répliqués** ; **drogue × KRAS et drogue × MTAP IMPOSSIBLES**
  (aucune table par-PDO) ; **hors compte A2** (n = 46 < 50). (§8.85) quatorzième paire
  GDC ORGANOID-PANCREATIC, remappage DPCR1 → MUCL3 vérifié 5/5 portes (HGNC MUCL3
  HGNC:21666, prev_symbol DPCR1, 2018-03-19) — **CONFIRME, FRAGILE ET NON CONSOLIDÉ** :
  d_maxsep +0,0884 (réel 0,2542 contre nul 0,1658), marge 0,0184 ; nul frais s8851
  +0,0376 sous le plancher ; **A2 10/14** (12/14 positifs), LOO 9/13 ; C3 reste levée.
  (§8.86) GSE194249, ré-audit — **INUTILISABLE** comme 14e paire : DPCR1 absent de la
  matrice FPKM déposée (0 occurrence, 0/15 609 lignes), la porte gelée dit ARRÊT ;
  **0 run** ; **A2 reste 10/14** ; piste fermée comme paire à 12 flux.
- Les 6 verdicts §8.78–§8.83 : (§8.78) inventaire des dépôts GitHub Ising / cancer
  (piste A, lecture seule) — **4 dépôts utiles** (universal-log-research le plus riche :
  benchmarks Ising, calibration des 29 estimateurs, analyses PDAC 16–20 nov. ;
  pdac-systems-evidence-preclinical, T_log-, apamea-artificial-spin-ice-multiflux) et
  **6 candidates pour la piste B, dont 2 fortes** (C1 Chen et al. 2025, 46 PDO × 63 AUC,
  MOESM13 SHA `0e009cd5…` ; C2 GDC ORGANOID-PANCREATIC, 55 RNA-seq) ; tlogNext-pdac-phase2
  nommé seulement, contenu non lu ; 0 run, 0 téléchargement — rien ici n'est un verdict
  importé. (§8.79) treizième paire principale GSE57495 — **CONFIRME** : d_maxsep +0,4494
  (réel 0,6381 contre nul 0,1887), plus grand écart maxsep jamais mesuré sur une paire GEO ;
  A2 9/13 (11/13 positifs), LOO 8/12 ; **C3 RESTE LEVÉE** ; candidate C2 ARRÊTÉE (DPCR1
  absent de 55/55 fichiers GDC, devenu MUCL3) ; **caveat** : GSE57495 est la cohorte #2,
  déjà tenue comme holdout direct — jamais une confirmation indépendante de KRAS–CEACAM5 ;
  C1 (lot drogue) piste suivante. (§8.80) veille vopimetostat + daraxonrasib — **aucune
  nouvelle donnée sur la combinaison depuis ESMO 2026**, phase 3 sans NCT (design précisé,
  démarrage 1er semestre 2027) ; **approbation européenne de daraxonrasib seul le 16 nov.
  2026** ; 1re ligne daraxonrasib + GnP plus mature (ENA 2026, PFS médiane 12,8 mois) ;
  **rationnel MTAP/PRMT5 mesuré ici intact**. (§8.81) piste Œil — **MIXTE** : la tumeur ne
  copie pas le privilège oculaire comme un programme cohérent (3/7 gènes montent avec KRAS :
  CD47, TGFB1, CD274 ; score PRIV rho médian +0,122, sous le seuil +0,15 ; bras pipeline
  TCGA ordre PRIV d_maxsep +0,1649 mais chaîne absente ; UVM n = 80 : gènes de privilège
  MOINS exprimés, d −0,35 à −3,00, image miroir) ; piste CLOSE comme question de copie.
  (§8.82) cerveau GBM — les gènes de privilège **DESCENDENT** avec la prolifération
  (médiane rho −0,287, 0/7 positifs, 7/7 p < 0,05 ; score PRIV −0,477) ; GBM **FROID**
  mais pas par les mêmes gènes (CD4, FOXP3) ; pipeline **PARTIEL fragile** (+0,0283, sous
  le plancher) ; chaîne PDAC absente ; A2 inchangé. (§8.83) survie — **3 items sur 8
  PRÉDISENT COMME CA125** (TGFB2, HLA-G, score combiné), **mais aucun ne monte avec KRAS
  dans ≥ 2/3 cohortes** — le signal de survie ne passe pas par KRAS ; CD47 MIXTE ;
  hors pipeline.
- Les 2 verdicts §8.76–§8.77 : (§8.76) lot Yeh_seq FNA de GSE131050
  (n = 42, 41/42 mêmes tumeurs que le lot FF du §8.74) — **CONFIRME** :
  le signal `maxsep` survit au changement de type d'échantillon et il
  est même plus fort en FNA : d_maxsep +0,1642 (réel 0,4083 contre nul
  0,2441), marge de 0,0942 au-dessus du plancher 0,07, plus de deux fois
  l'écart FF (+0,0739) ; A2 INCHANGÉ 8/12 (10/12 positifs), LOO 7/11 —
  le lot FNA n'est pas une treizième paire indépendante ; extraction
  2/2 à 0,0 exact ; **C3 RESTE LEVÉE** (consolidation supplémentaire,
  ne rouvre rien). (§8.77) réparation de la reproductibilité —
  **REPRODUCTIBILITÉ RÉPARÉE** : 19/19 gaps fermés (URL retrouvée +
  fichier re-téléchargé + SHA vérifié, dont le SOFT GPL20769, le
  fichier clinique du test C et les 4 fichiers CPTAC) ; script de
  re-téléchargement corrigé (`download_data_877.sh`, SHA `55811136…`,
  12 corrections, `bash -n` OK), exécuté en entier jusqu'à EXIT:0
  (52 fichiers, 2,4 Go, tous vérifiés) ; test à froid TCGA v4 :
  flux reconstruits SHA-IDENTIQUES et runs v6.2 identiques aux
  chiffres tenus à 0,0 exact des deux côtés ; DATA_SOURCES.md révisé
  (900 lignes, SHA `17b8428b…`, nouvelles §28 sources §8.76 et §29
  chantier §8.77, §17 révisé 19/19 fermés) ; deux fautes de frappe de
  SHA latentes corrigées (Birnbaum MOESM3 §13, LUAD §2.3) ; **0
  section modifiée, 0 verdict rouvert** — le test C reste NON (§8.45).
- Les 2 verdicts §8.74–§8.75 : (§8.74) douzième paire principale
  GSE131050 lot Yeh_seq FF (n = 42, Rashid et coll. 2020, PMID 31754050,
  GPL18573, UNC) — **CONFIRME**, de justesse : d_maxsep +0,0739 (réel
  0,3220 contre nul 0,2481), marge de 0,0039 au-dessus du plancher 0,07,
  la plus petite marge passante du dossier ; A2 étendu 8/12 (10/12
  positifs), LOO 7/11 ; passage consolidé par deux nuls frais (3/3 écarts
  au-dessus du plancher, +0,0976 et +0,1113) ; extraction 4/4 à 0,0
  exact ; **C3 RESTE LEVÉE** (confirmation supplémentaire, ne rouvre
  rien) ; piste suivante nommée : lot Yeh_seq FNA (n = 42 codes), non
  vérifiée. (§8.75) clôture du résidu M2 du §8.63 — **TRANCHÉ–CONFIRMÉ** :
  la réplication hors échantillon tient (24/30 nuls ICGC frais, 80,0 %,
  et 9/10 nuls GSE62452 frais choisissent la config réelle) ; le taux
  stabilisé est **80 %**, pas 85 % (poolé ICGC 64/80, GSE 26/30) ; M2
  passe de PARTIELLEMENT EXPLIQUÉ à **EXPLIQUÉ** ; 40/40 runs exit 0 ;
  le déclencheur du pic étroit reste NON ÉLUCIDÉ (§8.73).
- Les 3 verdicts §8.71–§8.73 : (§8.71) confirmation indépendante maxsep (C3) —
  CONFIRME : la paire GSE60979 (n = 49, Sandhu et coll. 2015, PMID 25579086,
  GPL14550, Oslo) donne d_maxsep +0,2045 (réel 0,4418 contre nul 0,2373),
  nettement au-dessus du plancher 0,07 ; A2 étendu 7/11 (9/11 positifs), LOO
  6/10 — **C3 LEVÉE** (7 paires passantes au total, LOO pire cas 6/10) ;
  extraction 2/2 à 0,0 exact ; aucun nul frais (règle gelée §7) ; la
  confirmation indépendante est désormais close sur ce critère.
  (§8.72) consolidation de §8.70 — **RENVERSE** : contre 13 nuls (10 frais,
  graines 8721–8730, + 3 anciens), GSE79668 passe — d_médian +0,1447 (réel
  0,4104 contre nul médian 0,2657), rang 14/14, 12/13 écarts au-dessus du
  plancher ; le nul graine 42 (0,3538), qui faisait le verdict PARTIEL, est
  le PLUS HAUT des 13 nuls ; extraction 14/14 à 0,0 exact ; C3 au sens gelé
  (paires graine 42) n'est pas levée par ce chantier seul (A2 gelé 6/10) —
  §8.71 la lève par la onzième paire ; addendum daté ajouté au §8.70, texte
  original intact. (§8.73) déclencheur du pic étroit — **NON ÉLUCIDÉ** :
  aucun déclencheur identifiable (bloc extrême 1/11, transplantation 0/3 et
  0/6, ligne unique 4/11, queues globales AUC 0,31–0,47) ; l'étroitesse est
  une propriété fragile de l'arrangement exact des lignes ; la winsorisation
  qui semblait tuer le pic est un artefact de déflation de variance (le
  maxsep monte) ; calibration 22/22 à 0,00e+00, lot frais 20/20 exit 0.
- Le verdict §8.70 : confirmation indépendante maxsep (C3) —
  PARTIEL : la paire GSE79668 (n = 51, Kirby et coll. 2016, PMID 27282075,
  GPL11154) donne d_maxsep +0,0567 (réel 0,4104 contre nul 0,3538), positif
  mais sous le plancher 0,07 ; A2 étendu 6/10 (8/10 positifs), LOO 5/9 —
  C3 NON levée (elle exige 7 paires passantes au total, soit 7/10 avec la
  dixième paire, LOO pire cas 6/9) ; 2 nuls frais passent le plancher
  (+0,0890 et +0,1538), verdict fragile, non consolidé ; MC inversé
  (−0,0053), Delta plat (+0,0467), L7a UP des deux côtés, falsification
  indisponible (n = 51 < 75) ; extraction 4/4 à 0,0 exact. La table de la
  matrice est vide (0 ligne de données) : les valeurs viennent du fichier
  supplémentaire de la série (comptages bruts GENCODE v.9). Le test de
  Cohen marginal est vacueux par construction (d = 0,0000, 12 gènes) ;
  le test de Spearman contre le pas porte l'information (Δρ médian
  +0,186, 9/12 positifs). L'adoption pleine de maxsep, décidée par
  Zackary le 20 nov. 2026 à 13h04, reste sa décision — la confirmation
  reste ouverte. Addendum 20 nov. 2026 (§8.72) : lecture RENVERSE — contre 13 nuls, GSE79668 passe (d_médian +0,1447, rang 14/14) ; le verdict de la paire graine 42 reste PARTIEL (+0,0567), l'A2 gelé reste 6/10.
- Les 3 verdicts §8.67–§8.69 : (§8.67) fraction leucocytaire —
  PARTIEL : elle retire un tiers de la cohésion (0,5035 → 0,3372,
  −33,0 %) et ordonne les flux bruts (+0,7129), mais une fois les flux
  résidualisés elle ne les ordonne plus du tout (−0,0099) et la
  séparation survit (+0,5662, 57,6 % du brut CD8A conservés) ; la
  quantité de leucocytes ne porte pas la séparation. (§8.68) xCell
  64 types — H1-xcell PARTIELLE SOUTENUE : les cellules dendritiques
  activées (aDC) retirent à elles seules 41,2 % de la cohésion
  (0,5563 → 0,3270) ; les DC ordonnent les flux à +1,1804 ; mais les
  flux résidualisés séparent encore +0,6040 (61,4 % du brut) — aucun
  type ne porte tout. (§8.69) confirmation indépendante maxsep (C3) —
  NON : la paire GSE21501 ne sépare pas (d_maxsep −0,0100), A2 étendu
  6/9, C3 non levée ; l'adoption pleine de maxsep, décidée par Zackary
  le 20 nov. 2026 à 13h04 (note §8.64.12), reste sa décision — la
  confirmation reste ouverte (piste GSE79668) ; correction : la
  plateforme GSE57495 est GPL15048, pas GPL6244 comme l'affirmait le
  §8.66 §1.2.
- Les 3 verdicts §8.64–§8.66 : (§8.64) adoption de maxsep —
  ADOPTER SOUS CONDITION CONFIRMÉ par une troisième lecture indépendante
  (0 écart contre le §8.59 : 37/48, 6/8, HP35 +1,6512, 120/120 à 0,0
  exact) ; maxsep devient le score principal affiché, MC reste
  secondaire, aucune v6.5 créée, v6.2 reste la version de travail.
  (§8.65) scores ESTIMATE publiés — H1-pub TOTALE SOUTENUE : la table
  publiée MD Anderson confirme le §8.54 à la décimale près (scores
  publiés ↔ recalculés r = 0,9999998, cohésion 0,5563 → 0,2001,
  −64,0 %, jointure 178/178) ; la question ouverte du §8.54 est fermée.
  (§8.66) bloc estomac/mucus, quatrième cohorte GSE62165 (118 tumeurs)
  — le cœur du §8.58 est confirmé et deux bords cassent : G5/KRAS
  CONFIRME 4/4 (KRT19 +0,577, p = 7,7e-12) et G1/KRAS CONFIRME, mais
  G1/stade NON CONFIRMÉ (sens inverse de TCGA) et G3 NON CONFIRMÉ
  (OR2B6 MONTE +0,293, premier OR montant en confirmation) ; le
  pipeline ne sépare pas du nul (MC 4/10, S_sep 5/10).
- Les 5 verdicts §8.59–§8.63 : (§8.59) maxsep seul — ADOPTER SOUS
  CONDITION (provisoire, pas pleine) : re-confirmé 37/48, 6/8, HP35
  +1,6512 ; le verdict tient à une paire (retirer l'une des 6 paires
  passantes → 5/7) et à la convention du plancher 0,07 (au plancher
  équivalent-sep, 5/8) ; 30 changements de classe ancien → maxsep, tous
  en gain, 0 en perte ; aucune v6.5 créée, v6.2 reste la version de
  travail. (§8.60) déconvolution — ZONE GRISE : aucun type cellulaire
  seul ne porte la corrélation immunitaire (retirer le meilleur type ne
  retire que 4,7 % de la cohésion) ; c'est la quantité totale
  d'infiltrat qui la porte ; la fraction leucocytaire par méthylation
  en explique un tiers (PARTIELLE, −33,0 %). (§8.61) pureté par
  méthylation — ZONE GRISE : elle ordonne les flux presque comme
  ABSOLUTE (+0,6739, 97,5 % d'E-ABS) mais ne retire que 15,9 % de la
  corrélation en linéaire, contre 25,5 % pour ABSOLUTE. (§8.62) loi
  d'échelle en n pour Delta — NON TROUVÉE (LOCO R² = −0,005) et elle NE
  SUFFIT PAS (réel/nul |Δ| ≤ 0,10 sur 53/106 paires) ; une loi est en
  revanche TROUVÉE pour quatre estimateurs (Katz, Petrosian, Sevcik,
  GraphDimension), qui ne portent pas Delta. (§8.63) mécanismes §8.50 /
  §8.53 — M1 EXPLIQUÉ (MC haut = permutation, Delta bas = w = 27, qui
  porte 96,8 % de l'effet) ; M2 PARTIELLEMENT EXPLIQUÉ (l'optimiseur
  maximise le MC sur 12 configs fixes, réplication hors échantillon
  indécise 6/10) ; Delta doit se comparer à w égal. Clos au §8.75 : réplication confirmée (24/30 nuls ICGC frais et 9/10 nuls GSE62452 frais), taux stabilisé 80 %, M2 EXPLIQUÉ.
- Les 5 verdicts §8.54–§8.58 : (§8.54) infiltration — H1 SOUTENUE : la
  corrélation immunitaire est largement un effet de composition — après
  déconvolution ESTIMATE, la cohésion intra-famille tombe de 0,5563 à
  0,2002 (−64,0 %) ; ordonner par ImmuneScore sépare de +1,1942 ; le
  verdict « propriété propre aux tumeurs » du §8.51 est révisé.
  (§8.55) pureté externe — H1-ext PARTIELLE : ABSOLUTE (pdacR, 149/178)
  explique une partie de la corrélation immunitaire (0,5040 → 0,3757,
  −25,5 %) ; 66,1 % de la séparation conservés après régression ; le
  verdict « H0 soutenue » du §8.51 est qualifié, pas renversé.
  (§8.56) maxsep seul SUFFIT (rotations 37/48, paires principales 6/8,
  HP35 +1,6512) ; sep seul est REJETÉ (35/48, 5/8) — décision d'adoption
  à prendre, v6.2 reste la version de travail. (§8.57) Delta reste NON
  ÉLUCIDÉ depuis les séries complètes (meilleur modèle 89,2 % paires /
  90,5 % valeurs en LOCO). (§8.58) flux inattendus du bloc estomac/mucus
  confirmés sur 3 cohortes : le programme neuroendocrine s'efface avec
  KRAS (SYP −0,503), le métabolisme volatil confirme plus fort qu'en TCGA
  (AOX1 −0,611), les récepteurs d'odeurs chutent, aucun ne monte.
- Les 4 verdicts §8.50–§8.53 : (§8.50) arbitrage MTAP TIENT — sur 10 nuls
  frais (graines 1011 à 11111), l'écart S_sep réel − nul vaut au minimum
  +0,1110 (médiane +0,1595, maximum +0,1981), 10/10 au-dessus du plancher
  0,07, 13/13 avec les 3 nuls anciens ; la marge fragile du §8.46 était la
  queue basse de la distribution nulle. (§8.51) la pureté n'explique PAS
  la corrélation immunitaire — après régression de chaque gène immunitaire
  sur les deux scores de pureté, la corrélation intra-famille demeure
  (0,5563 → 0,5480, chute de 1,5 %) ; ordonner les flux immunitaires
  résidualisés par CD8A résidualisé sépare presque autant que le brut
  (+0,9174 contre +0,9838, 93,3 % conservés), comme prédit par la
  régression §8.48 (+0,9185, à 0,0011 près). (§8.52) recomposition du MC (v6.4) REJETÉE — MC2 suit
  maxsep sans ressusciter Test A ni renverser les verdicts NON (§8.34,
  §8.43), sous les critères gelés. (§8.53) plancher honnête des S_sep
  nuls à n≈70 : 0,38 en ICGC, 0,36 en GSE62452 (p95, réplique 1000
  tirages) — le réel ICGC (0,2289) est sous ce plancher, le réel GSE62452
  (0,4656) est au-dessus ; ≈200 nuls au total, la médiane converge dès
  ~50–100, le p95 exige davantage.

## Structure

Arbre après la fusion des dépôts du 27 nov. 2026 (voir « Fusion des dépôts » ci-dessous) ; les branches ajoutées par la fusion sont marquées « fusion ».

- `livre-blanc-pdac-v6.md` — livre blanc complet (§8.1–§8.127).
- `livre-blanc-pdac-v6-en.md` — traduction anglaise complète du livre blanc (§8.1–§8.127), PDF anglais séparé.
- `universal_v6.0.0_cohen.py` — pipeline v6.0 (historique, SHA-256 `bb8bbdba…`), rapatrié de `Code` — fusion.
- `universal_v6.1.0_cohen.py` — pipeline v6.1, version de référence (SHA-256 `2af5e5ce…`), rapatrié de la suite et de `Code` — fusion.
- `universal_v6.2.0_cohen.py` — pipeline v6.2 (Cohen-d partout).
- `universal_v6.3.0_cohen.py` — proposition v6.3 REJETÉE (§8.49).
- `universal_v6.4.0_cohen.py` — proposition v6.4 REJETÉE (§8.52).
- `universal_v6.5.0_cohen.py` — proposition v6.5 REJETÉE (§8.95).
- `universal_v6.2.1_cohen.py` — candidate v6.2.1 (masque inf, audit 27 nov.), NON ADOPTÉE, v6.2 reste la version de travail.
- `PROTOCOL_v6.1.md`, `PROTOCOL_v6.2.md` — protocoles gelés v6.1 et v6.2, à la racine, rapatriés de la suite — fusion.
- `.github/workflows/` — 5 workflows GitHub Actions (4 rapatriés de `tlogNext-pipeline-actions` + `pipeline-nulls-lot-899-consolidation.yml` pour la consolidation §8.101) : `pipeline-nulls-lot.yml`, `pipeline-nulls-lot-e2.yml`, `pipeline-nulls-lot-rerun.yml`, `pipeline-smoke-test.yml`, `pipeline-nulls-lot-899-consolidation.yml` (déclenchement manuel uniquement) — fusion.
- `README.md`, `README_EN.md`, `DATA_SOURCES.md`, `MANIFEST_SHA256.txt` — ce fichier, sa version anglaise,
  les sources des données, les SHA-256 de chaque fichier du dépôt.
- `download_data_877.sh` — script de re-téléchargement des matrices brutes,
  version corrigée §8.77 (SHA `55811136…`, 52 fichiers, EXIT:0, test à froid
  à 0,0 exact ; original `~/workspace/staging-pdac/download_data.sh`,
  SHA `4e151d59…`).
- `provenance/` — 183 fichiers (dont `SOURCES_CANDIDATES.tsv` — fusion) : protocoles gelés (`PROTOCOL_*.md`) et
  provenances (`PROVENANCE_*.md`) de chaque lot, plus
  `PUBLICATION_tlogNext.md`.
- `results/` — 331 tables vérifiées v6.1/v6.2/v6.3/v6.4 (validation, phase 2,
  Delta, MC recomposé, infiltration, pureté externe, sep/maxsep, Delta séries, estomac/mucus, adoption maxsep, déconvolution, pureté méthylation, loi d'échelle Delta, mécanismes, décision maxsep, ESTIMATE publiés, quatrième cohorte GSE62165, fraction leucocytaire, xCell, confirmation indépendante GSE21501, confirmation indépendante GSE79668, confirmation indépendante GSE60979, consolidation GSE79668, déclencheur du pic étroit, douzième paire GSE131050, clôture du résidu M2, lot FNA GSE131050, réparation de la reproductibilité, treizième paire GSE57495, piste Œil (UVM), cerveau GBM, survie privilège, lot drogue Chen 2025, quatorzième paire GDC MUCL3, ré-audit GSE194249, consolidation GDC 10 nuls frais, GSE194249 à 11 flux, suppléments Chen MOESM1/2/16, distribution des nuls §8.93 (150 nuls frais), Delta §8.94, composite v6.5 §8.95, universalité LUAD/BRCA §8.96, audit §8.97, suivi §8.93 à 200 nuls §8.98 (2 850 runs, 3 000 nuls lus), seizième paire GSE184585 §8.99 (82 tumeurs, SOLIDE à 10 nuls), correction Cox §8.12, fusion des dépôts §8.100 (dépôt unique, tête 0aaf7116, smoke-test réussi), consolidation GSE184585 §8.101 (FRAGILE à 200 nuls), nouvelle paire GSE313117 §8.102 (FRAGILE à 10 nuls), Delta §8.103 (NON ÉLUCIDÉ), corrections de l'audit externe, matrice des preuves §8.104 (17 paires), 37 figures (PNG, dossier `figures/`), traduction anglaise complète du livre blanc, consolidation GSE313117 §8.105 (SOLIDE à 200 nuls), nuls stratifiés §8.106 (5/6 SOLIDE-stratifié, ICGC FRAGILE-stratifié), histogrammes §8.108 (17 paires), GSE310252 §8.109–§8.110 (SOLIDE à 200 nuls, 18e paire), GSE313117 stratifié §8.111 (inutilisable nommé, strate 72/7), validation thérapeutique PRINCE §8.112 (critère principal échoué, p_perm = 1,000), GSE313117 deux variantes stratifiées §8.113 (SOLIDE-stratifié sous les deux, compte 6/7 sous chaque variante), axe MTAP/PRMT5 §8.114 (PRMT5 rang 9/17 916 pan-cancer), CLDN18 sur les paires SOLIDES §8.123 (11 SOLIDE / 1 FRAGILE / 0 NON, 2 412 scores), CLDN18 stratifié §8.124 (3 SOLIDE-stratifié / 3, 603 scores), rotations des paires NON §8.125 (10 SOLIDE / 2 NON, 2 412 scores), 21e paire CPTAC-3 §8.126 (NON, 212 scores), CPTAC-3 sous loupes CLDN18/REG4 §8.127 (2 SOLIDE / 2, 402 scores), synthèse d'ensemble §8.128 (aucun run), GDC_ORGANOID en profondeur §8.129 (1 SOLIDE / 2 FRAGILE / 7 NON, 2 010 scores).
- `sections/` — sections §8.38–§8.129 du livre blanc, fichiers sources.
- `figures/` — 37 PNG des runs réels v6.2 (cascade et carte de séparation par paire, corrélation CSD pour 3 paires) + `MANIFESTE.md` (PNG → run → SHA) ; `figures/histogrammes/` — 17 PNG réel contre nuls (§8.108) + `MANIFESTE.md`.
- `scripts/` — 413 scripts de construction des flux, d'extraction et
  d'analyse.
- `data_flux/` — 1131 CSV/JSON : flux d'entrée des runs, tests directs,
  extraits ssep / v62_delta / §8.46–§8.129.
- `rapports/` — rapports rapatriés de `pancreatic-cancer-open-data-reproducibility` (14 fichiers, dont PRMT5/MTAP, KRAS, MUC16/CLDN18.2) — fusion.
- `docs/` — documentation rapatriée du même dépôt : gouvernance des données, méthodologie, protocole pilote — fusion.
- `pdf-build/` — scripts de construction du PDF rapatriés du même dépôt, à la racine — fusion.

## Fusion des dépôts (27 nov. 2026)

- Les 5 dépôts du projet sont réunis dans celui-ci : `tlogNext-cancer-pdac` (principal), `tlogNext-cancer-pdac-suite`, `tlogNext-pipeline-actions`, `pancreatic-cancer-open-data-reproducibility` et `Code` (ce dernier seulement pour la lignée v6.0/v6.1 ; ses 20 dossiers hors PDAC ne sont pas fusionnés et il reste un dépôt vivant, séparé, non archivé).
- Après la fusion, les dépôts `tlogNext-cancer-pdac-suite`, `tlogNext-pipeline-actions` et `pancreatic-cancer-open-data-reproducibility` sont archivés : leur historique reste lisible, ils ne sont jamais supprimés.
- https://github.com/FindPrint/tlogNext-cancer-pdac-suite
- https://github.com/FindPrint/tlogNext-pipeline-actions
- https://github.com/FindPrint/pancreatic-cancer-open-data-reproducibility
- Historique des runs GitHub Actions : coupure acceptée — les runs #1–#3 (lots de nuls §8.93) et le rerun vivent dans le dépôt `tlogNext-pipeline-actions` archivé (onglet Actions) et ne migrent pas avec les workflows ; les lots suivants partent de ce dépôt-ci, après le smoke-test de bascule.
- Contenu rapatrié : v6.0 et v6.1 à la racine, `PROTOCOL_v6.1.md` et `PROTOCOL_v6.2.md` à la racine, `.github/workflows/` (4 workflows), `rapports/`, `docs/`, `pdf-build/`, et les fichiers uniques de `pancreatic-cancer-open-data-reproducibility` (`scripts/`, `results/`, et `provenance/SOURCES_CANDIDATES.tsv`) après déduplication par SHA-256. Le livre blanc et les verdicts ne changent pas ; le MANIFEST sera régénéré sur l'arbre fusionné.

## Données brutes

Les matrices brutes (~2 Go) ne sont pas dans ce dépôt (limite snapshot
GitHub : 2 000 fichiers, 16 Mio). Voir `DATA_SOURCES.md` : chaque source
(URL, accès, hachage) et le script pour les re-télécharger et reconstruire
les flux de `data_flux/`.

## PDF

Le PDF du livre blanc (2211 pages, binaire) est partagé séparément : les
snapshots GitHub n'acceptent que des fichiers UTF-8 de moins de 16 Mio
au total. Son SHA-256 est rappelé ci-dessus. Le PDF anglais (816 pages) est partagé séparément aussi (Release v6.2-8.129).

## Suite

La suite du travail (phase 2) se poursuit dans le dépôt
`tlogNext-pdac-phase2`, travail d'un autre agent — ce dépôt-ci reste
l'état vérifié du travail v6.2 au 28 novembre 2026.

Projet : FindPrint / TagPrint. Données ouvertes, code reproductible,
résultats négatifs rapportés comme les positifs.
