# PROVENANCE §8.106 — Nuls stratifiés des paires SOLIDES (phase A + phase B)

Date : 4–5 décembre 2026. Projet PDAC, pipeline v6.2. Provenance
nommée partout : source complète, nature des lignes, comment chaque
valeur a été produite, hachages, ce qui manque. Verdicts en analyse,
jamais en prédiction ; aucun jugement clinique.

## 1. Question et protocole gelé

Question (piste de l'audit externe, condition de renversement du
résumé exécutif) : les 7 paires SOLIDES à 200 nuls ordinaires
tiennent-elles contre un nul plus strict qui préserve la structure —
permutation des lignes entières à l'intérieur des strates seulement,
colonne contrôle `step` inchangée ?

- Protocole gelé : `PROTOCOL_8106_nulls_stratifies.md`, gelé le
  4 déc. 2026 17h46 EST (22h46 UTC), AVANT toute construction de nul
  du lot et avant tout run du lot. SHA-256
  `04c5694b8acb4a439a9103f093c78842dea8965b76c8c4c6d9d50df99d076d89`.
  Aucun paramètre changé après les résultats.
- Audit de faisabilité : `audit_8106_strates.md`, SHA-256
  `44dd504761095f0936d1dee17aedc02d88ff3f23b7d506877095e3410a7a79e3`.
  Script de construction des strates
  `strates_8106/build_strates_8106.py`, SHA
  `eb5190133394c8743c85cc88e50faf495b268a5cb228d333e6a1f5ccb888ec3f` ;
  chaque ordre d'échantillons reconstruit depuis la source tenue et
  vérifié contre les valeurs du CSV de flux tenu (max|diff|
  ≈ 1,8×10⁻¹⁵) avant écriture des étiquettes.
- Go de Zackary : 4 déc. 2026 17h41 EST « Fait tout cela » (4 pistes),
  puis 18h29 EST « Lance les deux lots, publie tout ensemble ».

## 2. Pipeline et builder (jamais modifiés)

- Pipeline de travail :
  `~/workspace/runs/biophysique-hp35/universal_v6.2.0_cohen.py`,
  SHA-256 `f07567c48a5625060c6c4dd7dbed3dd2df915b5c24c91ed6e8a4b735e5ec3abf`,
  vérifié le 4 déc. 2026 ; jamais modifié ; SHA re-vérifié avant/après
  chaque run (workflow et lanceur local). Pipeline aveugle : il ne
  voit ni T, ni Tc, ni les strates ; le contrôle `step` n'est jamais
  un flux analysé.
- Builder stratifié : `nulls_lot_next/scripts/build_null_895_stratifie.py`,
  SHA-256 `d93eb2f69fe2bcdc492873ad20b8ae5864e66143c8c16e0f45b2155491e6aaf2`,
  successeur de `build_null_894.py` (SHA
  `298a7791b3c91cd4f9f4d49a077d0ffc5ed686fa43124be3168b2195fa3ce683`).
  Seul changement : permutation intra-strate, `--strata` obligatoire
  (fichier séparé `step,strate` — jamais une colonne du CSV de flux).
  Tests 3/3 le 4 déc. 2026 (`nulls_lot_next/scripts/BUILD_NULL_895_TEST.md`,
  SHA `4be3272407a4d82d5920218914e67cd9efd02140cf8913dc845ec323fbe73949`) :
  (a) une seule strate = sortie byte-identique à 894 ; (b) contrôle et
  appartenance aux strates préservés ligne par ligne ; (c) marginales
  par strate conservées (4/4 strates ICGC). Gardes : strate < 10
  rejetée, `--strata` absent rejeté.
- Schéma de permutation : `rng = default_rng(graine)` ; pour chaque
  étiquette dans l'ordre trié,
  `perm[idx] = idx[rng.permutation(len(idx))]` ; lignes entières,
  contrôle inchangé, assertions du builder (contrôle, multiset global
  et par strate, appartenance, 0 manquant).

## 3. Paires, strates, sources exactes

Minimum de strate gelé : ≥ 10 lignes par strate, ≥ 2 strates. Une
paire qui ne satisfait pas ce minimum avec une variable tenue est
inutilisable, jamais forcée ni regroupée après coup (seul
regroupement pré-enregistré : stade GSE57495).

| Paire | n | Réel | CSV de flux (SHA-256) | Strate (tailles) | Fichier de strates (SHA-256) |
|---|---|---|---|---|---|
| tcga_v4 | 178 | 0,4623 | pdac_tcga_fluxes_v4.csv `e7a2adab…a0b0` | Moffitt Classical 85 / Basal-like 65 / non_classe 28 | strates_8106_tcga_v4.csv `7e858e9b…fc56a` |
| immune_tcga | 178 | 0,5309 | pdac_immune_tcga_fluxes.csv `66dbb672…bbd2e` | Moffitt 85/65/28 | strates_8106_immune_tcga.csv `3283091f…25c6` |
| parp_tcga | 178 | 0,3680 | pdac_tcga_fluxes_parp.csv `c9549b68…4309` | Moffitt 85/65/28 | strates_8106_parp_tcga.csv `3283091f…25c6` |
| geo57495 | 63 | 0,6381 | pdac_879_geo57495_fluxes.csv `224f98eb…b51c` | stade I 13 / II 50 | strates_8106_geo57495.csv `9daafe6e…d402` |
| icgc | 70 | 0,4080 | pdac_icgc_fluxes.csv `710d41e5…1941` | Bailey Progenitor 19 / Immunogenic 19 / Squamous 18 / ADEX 14 | strates_8106_icgc.csv `1c165f9b…c770` |
| hp35 | 1000 | 1,7718 | test_biophysique_input.csv `6b656540…35e` | 10 blocs temporels × 100 frames (50 ns) | strates_8106_hp35.csv `5bd98af3…6828` |
| gse313117 | 79 | 0,4261 | pdac_8102_gse313117_fluxes.csv `6b83243f…24b7` | **INUTILISABLE (tenu)** | — |

Sources exactes des strates :
- TCGA (3 paires) : colonne `Moffitt.Clusters` de
  `purity_855_sampinfo.csv` (SHA `7a09dde3…b014`), transcription du
  sampInfo pdacR (Torre-Healy et coll. 2023) / Raphael et coll.,
  Cancer Cell 2017, Table S1 ; jointure barcode 15 car., 178/178 ;
  les 28 non-whitelistés = strate explicite `non_classe`. Ordres :
  v4 = résidu KRAS, immunitaire/PARP = KRAS brut (fichiers distincts ;
  l'ordre v4 diffère de l'ordre KRAS brut, 33/178 positions communes).
- GSE57495 : `Stage` des characteristics de
  `data/GSE57495_series_matrix.txt.gz` (SHA `995dbeff…efc`, GEO
  GSE57495, Moffitt Cancer Center, GPL15048), regroupé I (1, 1B) vs
  II (2A, 2B) avant tout run ; aucun sous-type tenu. Strate faible,
  nommée.
- ICGC : colonne `expression subtype` de `data/icgc_pacaau_nmf.txt.gz`
  (SHA `f1e84b99…2f`, Bailey et coll., Nature 2016, PACA-AU via UCSC
  Xena), jointe à `icgc_clinical_70.csv` (SHA `cd24e482…e21`), 70/70.
- HP35 : blocs contigus de 100 frames sur `step` (trajectoire Wang,
  Bian et Ma, Zenodo 23895045, DOI 10.5281/zenodo.23895045 ; pas
  0,5 ns) ; bloc = 5× la fenêtre RMSF de 20 frames documentée.
- GSE313117 : aucune métadonnée joinable tenue ; le fichier clinique
  PurIST déposé n'est pas tenu (PROVENANCE_8102.md). Exclue du lot,
  jamais forcée ; graines 11201–11400 réservées, inutilisables sans
  addendum gelé avant run après récupération et hachage du fichier
  officiel GEO par le parent.

Nature des lignes : flux = mesures tenues inchangées ; étiquettes =
classifications publiées (sous-type, stade) ou découpage temporel
humain ; nuls stratifiés = lignes entières permutées intra-strate
(échantillons hypothétiques, pas des mesures). Le sous-type est un
classifieur d'expression publié, pas calculé ici ; il peut partager
de l'information avec les flux — c'est la structure préservée, nommée.

## 4. Lot : graines, répartition, exécution

- 200 nuls stratifiés par paire, 6 paires = 1 200 runs. GitHub blocs
  0–18 (190 par paire, 1 140 runs, 114 jobs de 10, max-parallel 20,
  timeout 120 min/job) + local bloc 19 (10 par paire, 60 runs, ancre
  de recoupement). Formule `FIRST = pair_start + bloc*10`.
- Graines fraîches disjointes par paire et de toutes les précédentes
  (42, 9101–9102, 9111–9300, 9301–9310, 9311–9500, 9511–9520,
  9521–9710, 9711–9720, 12001–12190 §8.110) : tcga_v4 10001–10200,
  immune_tcga 10201–10400, parp_tcga 10401–10600, geo57495
  10601–10800, icgc 10801–11000, hp35 11001–11200. Réserve non
  allouée : 11201–11400.
- Prérequis poussés par le parent le 4 déc. 2026 : builder 895 + 6
  fichiers de strates (commit `02d9a4de28f229337d5e0e00434618880cd04fa6`),
  puis workflow (commit `a4a51be7b37365545f0faa7a2796e89514b1d895`).
  Les 6 CSV de flux et le pipeline étaient déjà dans le dépôt public
  FindPrint/tlogNext-cancer-pdac avec SHA conformes (vérifié par raw).
- **Note d'implémentation — coquille SHA du YAML corrigée avant
  poussée** : le `strata_sha` de parp_tcga dans le YAML d'origine
  comptait 62 caractères hexadécimaux (il manquait « f4 » :
  `...fb0a9ec713...` au lieu de `...fb0a9f4ec713...`) — la
  vérification SHA aurait échoué sur les 19 jobs PARP. Le parent a
  vérifié les 12 chaînes SHA des includes + builder + pipeline contre
  les fichiers réels (seul défaut), corrigé la coquille avant poussée
  et déclenchement : YAML original SHA `bcce95ca…` (protocole §3) →
  YAML corrigé SHA-256
  `ad88e8d3b1bea6336d6505dc538c7f981c8640081dc918e52d31593f6fd8b5c2`.
  Protocole inchangé (artefact d'implémentation corrigé avant tout
  run). SHA du YAML distant vérifié bit à bit après poussée.
- GitHub : run 47447394432
  (https://github.com/FindPrint/tlogNext-cancer-pdac/actions/runs/47447394432),
  créé 2026-12-04T23:31:17Z, 114 jobs, terminé en succès 114/114 le
  4 déc. 2026 22h43 EST. Étapes observées : 105/114 succès à 21h52
  EST (9 jobs HP35 en cours), 108/114 à 22h20 EST (6 jobs HP35,
  1 h 30–1 h 43 écoulées) ; aucune annulation au timeout 120 min,
  aucun échec. Artefacts `nulls-8106-<paire>-s<first>-s<last>`
  (master_results.json.gz, rétention 7 jours), téléchargés par le
  parent : 114 zips dans `~/workspace/browser_downloads/sess-4076545776/`,
  chacun exactement 10 `master_results.json.gz` (1 140 au total,
  vérifié par le parent avant phase B).
- Local : 60 runs bloc 19 (tcga_v4 10191–10200, immune 10391–10400,
  parp 10591–10600, geo57495 10791–10800, icgc 10991–11000, hp35
  11191–11200), marqueur `LOT_8106_LOCAL_DONE 60/60
  2026-12-05T02:39:29Z V6_SHA_OK`. Incident : 1 redémarrage machine
  pendant le lot (16/60 valides au redémarrage, 0 JSON invalide) ;
  surveillance relancée, lanceur reprenable, 0 run perdu, 0 dossier
  écrasé. Extraction locale `extraction_8106_local.json` (SHA
  `407d18e36cfb77060ffe692d0e5d37722a86faee8849d07143e55a93f06381aa`),
  table `nulls_8106_local_table.csv`.

## 5. Extraction et agrégation (phase B, 5 déc. 2026)

- `unzip -t` : 114/114 OK ; structure interne vérifiée avant
  extraction (1 140 entrées uniques, toutes
  `results_fast_gha_8106_<paire>_nulstrat_s<graine>/master_results.json.gz`,
  190 par paire, aucun dossier cible préexistant — aucun écrasement) ;
  extraction `unzip -n` dans `~/workspace/runs/pdac-v6/` ; `gzip -t` :
  1 140/1 140 OK ; décompression en `master_results.json` dans le même
  dossier, `.gz` conservé (création exclusive, 0 écrasement). État
  final : 1 140 dossiers, 1 140 `.json`, 1 140 `.gz`.
- Lot complet : 200 nuls stratifiés par paire (190 GitHub blocs 0–18 +
  10 locaux bloc 19), 0 JSON invalide, 0 manquant, 0 doublon de
  graine, graines exactement dans les plages gelées.
- Chemin maxsep :
  `run_pipeline.threshold_metadata.threshold_optimization.best_config.metrics.max_separation`.
  MC n'est pas une clé stockée : MC = 0,3·s_norm + 0,3·stability +
  0,2·robustness + 0,2·sharpness depuis `best_config.metrics`.
  Définitions : p95 = `numpy.percentile(x, 95)`, interpolation
  linéaire (même définition que `extract_8110.py` `verdict_200`) ;
  médiane `numpy.median` ; % sous plancher =
  100·mean(réel − nul > 0,07) ; rang = 1 + #{nuls < réel} /201.
- Réels tenus, aucun run nouveau, pipeline ni modifié ni relancé ;
  sources exactes (dossier + SHA-256 du master_results.json) :
  tcga_v4 `results_fast_v62_tcga_v4`
  (`1506f23dcfe44ab604cec21ff977b025b8f90cdd8c6acb202e7974e08164df76`),
  immune_tcga `results_fast_v62_immune_tcga`
  (`c6cccebfa4bafd8069a0615d72bd44397a74f4b03425d6be62033c45829d830d`),
  parp_tcga `results_fast_v62_parp_tcga`
  (`bd4f1427158b2c820015384bfc23caec462900487d44aecce949ad1ab4836b4b`),
  geo57495 `results_fast_v62_879_geo57495`
  (`4b97f49377e45c2ecdb92a7ea111cab4e7af419ad6e04a2ba161f0b01774dc30`),
  icgc `results_fast_v62_icgc`
  (`81c7e2a94359ff404cf46efb8613f44a730e062941b7e6707fb7f80ad72adfec`),
  hp35 `results_fast_v62_hp35`
  (`07a1b5e03ed2ad1d2f6439978b00e1c754a0e3e49719e4b4d6432c8ce1a41d1c`).
  Réels exacts conformes au protocole à l'arrondi près (0,4623 /
  0,5309 / 0,3680 / 0,6381 / 0,4080 / 1,7718) et aux `reel` arrondis
  de `histogrammes_8108/extraction_8108.json`.
- Ordinaire tenu : distributions §8.98 dans
  `histogrammes_8108/extraction_8108.json` (SHA
  `e716973d1925d7a41d21e8d4e66321299ee26b4fa18a47c226cfd9481dc01c28`,
  200 nuls ordinaires par paire, graines s9101–s9300) ; agrégats
  recalculés avec le réel exact et la même définition p95, identiques
  aux résumés publiés de `histogrammes_8108/valeurs_tracees_8108.json`
  (SHA `1f166c71c88b47a9b1e1b3e205d35971af1236208a621ed83c937ced45462d48`)
  à l'arrondi près, verdicts SOLIDE confirmés pour les 6.
- Fichiers produits (SHA-256 recalculés après écriture) :
  - `extract_8106.py` —
    `7247b3e6348362e613526bffde4b79410800483f7bda14ba452d6050571a337c`
    (script d'agrégation, garde-fou lot complet, provenance en en-tête)
  - `extraction_8106.json` —
    `b07b78b8d085ca557a23c00acbcbcf888249ff1748c16990c398cec4757bec09`
    (par paire : réel + compagnons + source/SHA, 200 nuls avec
    graine/piste/dossier/maxsep/MC/seuil, agrégats, verdicts stratifié
    et ordinaire, ancre locale)
  - `nulls_8106_table.csv` —
    `3530af6f0bcc4b386a5aa960af8f289693f2e4db2569dd7245bf42719bf1507f`
    (1 206 lignes de données : 1 140 github + 60 local + 6 réel ;
    colonnes paire,graine,piste,maxsep,mc,ecart_au_reel,sous_plancher)
  - `section_8.106_nulls_stratifies.md` et ce fichier
    `PROVENANCE_8106.md` (SHA dans le rapport au parent).

## 6. Contre-vérification indépendante

`verify_8106_independent.py` (SHA-256
`1bdfdc6214d04abc9d82c1b17c6b565e91e5d444daa6d197052483d010c38b0c`,
code écrit de zéro, `extract_8106.py` ni lu ni réutilisé), exit 0 :
relecture directe des 1 206 `master_results.json` (1 200 nuls + 6
réels). **Écart maximal 0,0 exact partout** : 1 206 comparaisons
maxsep, 1 206 MC, 1 206 seuils, composantes des réels, SHA des 6
master_results réels ; agrégats re-dérivés identiques (médiane, p95,
% sous plancher, rang, min/max, plus petit écart, liste des nuls
au-dessus du plancher par graine, agrégats MC compagnons) ; CSV
conforme ligne par ligne (1 206 lignes, `sous_plancher` cohérent) ;
comptes conformes (1 140 GitHub + 60 locaux, 0 JSON invalide, graines
exactement dans les plages, aucun doublon/manquant/hors plage). Les 6
verdicts annoncés sont confirmés par la seconde route. Aucun fichier
existant modifié par la vérification.

## 7. Verdicts (règle gelée §8.93 §4 / protocole §4)

SOLIDE-stratifié si réel > p95 des nuls stratifiés ET ≥ 95 % des nuls
stratifiés sous le plancher (réel − nul > 0,07) ; FRAGILE-stratifié
si réel > médiane mais ≤ p95, ou 50–95 % sous le plancher ;
NON-stratifié si réel ≤ médiane ou < 50 % sous le plancher. Rapporté
à côté du verdict ordinaire, jamais en remplacement ; l'ancien compte
A2-distrib n'est pas réécrit.

| Paire | Réel | Méd. strat. | p95 strat. | % sous plancher | Rang | Verdict stratifié | Ordinaire §8.98 |
|---|---|---|---|---|---|---|---|
| tcga_v4 | 0,4623423210 | 0,1921 | 0,2678 | 100,0 % (200/200) | 201/201 | SOLIDE-stratifié | SOLIDE (100,0 %) |
| immune_tcga | 0,5308805471 | 0,1930 | 0,3417 | 100,0 % (200/200) | 201/201 | SOLIDE-stratifié | SOLIDE (100,0 %) |
| parp_tcga | 0,3680484450 | 0,1973 | 0,2907 | 95,0 % (190/200) | 200/201 | SOLIDE-stratifié (limite exacte) | SOLIDE (97,0 %) |
| geo57495 | 0,6381160120 | 0,2518 | 0,4161 | 100,0 % (200/200) | 201/201 | SOLIDE-stratifié | SOLIDE (100,0 %) |
| icgc | 0,4079739797 | 0,2519 | 0,3756 | 88,5 % (177/200) | 197/201 | FRAGILE-stratifié | SOLIDE (95,5 %) |
| hp35 | 1,7717831624 | 1,1734 | 1,5154 | 100,0 % (200/200) | 201/201 | SOLIDE-stratifié | SOLIDE (100,0 %) |

GSE313117 : SOLIDE ordinaire (§8.105) non testé en stratifié ; aucun
« 7/7 stratifié » énonçable. Lecture selon les critères écrits avant
résultats : 5 écarts survivent à la préservation de la strate ; pour
ICGC, l'association ordre↔sous-type Bailey suffit à produire une
part substantielle de l'écart ordinaire, et son SOLIDE ordinaire doit
être relu comme porté par la structure de strate (correction du
résumé exécutif au parent à la fusion, non faite ici). Compagnons
sans décider (MC, Delta, falsification, L7a/L7b) et ancre locale
descriptive : section §8.106.5 et §8.106.3, valeurs exactes dans
`extraction_8106.json`.

## 8. Ce qui manque / limites honnêtes

- GSE313117 non testable en l'état tenu (fichier clinique PurIST
  déposé non tenu) ; le compte stratifié porte sur 6 paires, pas 7.
- Strate stade faible pour GSE57495 (I 13 / II 50, pas le sous-type,
  aucun sous-type tenu) : test plus faible que les paires à sous-type.
- Sous-types Moffitt/Bailey = classifieurs d'expression publiés
  (information partagée possible avec les flux — structure préservée,
  nommée) ; 28 TCGA non classés en strate hétérogène ; une seule
  strate par paire (pas de croisement sous-type × pureté × lot) ;
  taille de bloc HP35 unique (100 frames, pas de sensibilité). Toute
  variante = nouveau protocole.
- PARP TCGA exactement au seuil 95,0 % (190/200, marge zéro nul, un
  nul au-dessus du réel) : verdict dépendant d'un nul, nommé.
- Les CSV des 1 140 nuls stratifiés GitHub ne sont pas détenus
  localement (artefacts = master_results seuls, rétention 7 jours) ;
  reconstructibles par le builder gelé, les graines et les fichiers
  de strates poussés au dépôt.
- Aucune fusion, aucun PDF, aucune poussée, aucun navigateur dans
  cette phase ; fusion FR+EN, PDF, poussée et Release au parent.
  Dépôts `tlogNext-pdac-phase2`, `universal-log-research` et Kaggle
  jamais touchés.
