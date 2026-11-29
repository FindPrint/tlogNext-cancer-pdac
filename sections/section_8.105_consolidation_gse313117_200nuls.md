### 8.105 Consolidation GSE313117 à 200 nuls — SOLIDE : le FRAGILE à 10 nuls ne survit pas (28 novembre 2026)

Dix-septième paire principale, consolidation de §8.102 ; protocole gelé
28 nov. 2026 13h25 EST (18h25 UTC) avant toute construction et tout run
(`PROTOCOL_8105_gse313117_200nulls.md`, SHA `958462c7…c2523`) ;
provenance `PROVENANCE_8105.md`. Pipeline v6.2, SHA `f07567c4…`
vérifié avant et après le lot. 200 nuls frais pipeline (10 anciens
s9511–s9520 + 190 nouveaux s9521–s9710), 201 runs v6.2 fast, 0
manquant. Split gelé, surtout GitHub (go de Zackary « Oui, lance-la
surtout sur GitHub », 28 nov. 13h21 EST) : 180 runs GitHub Actions
(blocs 0–17, graines 9521–9700) + 10 runs locaux (bloc 18, graines
9701–9710, ancre de recoupement).

## Verdict d'abord

**SOLIDE — la dix-septième paire, GSE313117 (n = 79 tumeurs PDAC,
12 flux dont MUCL3 ex-DPCR1), donne `maxsep` réel 0,4261 contre une
médiane des nuls de 0,2374 et un p95 des nuls de 0,3470 : écart
contre la médiane +0,1887, écart contre le p95 +0,0791, rang
201/201, et 193/200 écarts réel−nul au-dessus du plancher 0,07
(96,5 %).** La règle gelée §8.93 §4 exige les deux branches pour
SOLIDE : réel > p95 des nuls ET ≥ 95 % des nuls sous le plancher.
Les deux branches passent : 0,4261 > 0,3470, et 193/200 ≥ 190/200.
**Le verdict FRAGILE à 10 nuls du §8.102 ne survit pas à la
consolidation — dans l'autre sens qu'au §8.101**, où un SOLIDE à
10 nuls était devenu FRAGILE à 200 nuls. Ici, c'est la distribution
des nuls qui a parlé dans l'autre sens : à 10 nuls, le p95 était
0,3614 et 9/10 écarts dépassaient le plancher (90,0 %) ; à 200
nuls, la médiane est tombée à 0,2374 et le p95 à 0,3470, et
193/200 écarts dépassent le plancher. Le réel n'a pas bougé
(0,4261, inchangé, même run qu'au §8.102).

| Porte (règle gelée §8.93 §4) | Exigé | Mesuré à 200 nuls | Sort |
|---|---|---|---|
| `maxsep` réel > p95 des 200 nuls | > 0,3470 | **0,4261** | **PASSE** |
| % des nuls sous le plancher 0,07 | ≥ 95 % | **96,5 % (193/200)** | **PASSE** |
| Écart réel − médiane des nuls | — | **+0,1887** | — |
| Écart réel − p95 des nuls | — | **+0,0791** | — |
| Plus petit écart réel − nul | > 0,07 | **+0,0110** (nul s9667, 0,4151) | **ÉCHOUE** |
| Rang du réel / 201 | — | **201/201** | — |
| Nuls au-dessus du réel | — | **0/200** | — |
| Runs v6.2 fast, exit 0 | 201/201 | **201/201** | **PASSE** |
| Exactitude de l'extraction | 201/201 à 0,0 exact | **201/201 (voir §8.105.2)** | **PASSE** |
| Intégrité des nuls | 200/200 | **200/200 (contrôle, multiset, 0 NaN)** | **PASSE** |

**Ce que ce verdict dit, et ce qu'il ne dit pas.** Il dit que le
signal `maxsep` est au-dessus des 200 nuls, au-dessus du p95, et
que 96,5 % des nuls sont à plus de 0,07 du réel : la paire passe
les deux branches de la règle gelée, sans ambiguïté sur la règle
elle-même. Il dit que le verdict à 10 nuls du §8.102 était un
verdict à 10 nuls — le §8.102.7 l'avait écrit : la consolidation
était décisive, un seul nul élevé séparait FRAGILE de SOLIDE.
Il ne dit pas que la marge est large : le nul le plus haut
(s9667, 0,4151) n'est qu'à 0,0110 du réel, et la seconde branche
ne passe que de 3 nuls (193/200 contre 190/200 exigés) — la
marge est mesurée au §8.105.4, elle fait partie du verdict.
Il ne dit rien de clinique : l'étude porte sur l'instrument, pas
sur un remède — aucune affirmation sur le cancer du pancréas
n'est tirée de ce lot. Il ne met pas à jour le registre A2/LOO :
le registre appartient au coordinateur (§8.99.4) — les lectures
comptables sont au §8.105.7, le registre lui-même n'est pas
touché ici.

## 8.105.1 — Question, méthode, règle gelée

### La question

Au §8.102, GSE313117 (79 tumeurs PDAC, essai PANCREAS,
NCT04683315, TPM corps entier) donnait, contre 10 nuls frais :
réel 0,4261 > p95 0,3614 (la première branche passait), mais
seulement 9/10 écarts au-dessus du plancher 0,07 (90,0 % < 95 %) —
**FRAGILE**. Le plus petit écart, +0,0205 contre s9518 (0,4056),
était le nul le plus haut des 10. La question gelée au §8.102.7 :
la distribution complète de 200 nuls confirme-t-elle FRAGILE, ou
le réel passe-t-il les deux branches ? La consolidation est
décisive par construction : un seul nul élevé sépare les deux
verdicts, et 10 tirages ne mesurent pas une queue.

### Le lot — 190 nuls frais, graines 9521–9710

190 nuls frais, construits avec le builder gelé `build_null_894.py`
(SHA `298a7791…e683`, `--control step`, méthode inchangée :
permutation de lignes entières, colonne `step` inchangée ;
non-régression s9511 octet à octet réussie en phase A-bis, avant
le lot). Graines 9521–9710, disjointes de toutes les graines
antérieures (9511–9520, 9311–9500, 9301–9310, 9111–9300, {42} —
vérification arithmétique exacte avant le gel). Split gelé,
coupure par blocs entiers de 10 : GitHub, blocs 0–17 (graines
9521–9700, 180 runs) ; local, bloc 18 (graines 9701–9710, 10
runs, ancre de recoupement local : comparaison GHA contre local,
même rôle qu'en §8.101/§8.103 B2). Formule des graines, identique
des deux côtés : `FIRST = 9521 + bloc*10`, `LAST = FIRST + 9`.

### Règle de verdict gelée (§8.93 §4)

Plancher 0,07. `maxsep` = score principal, lu dans
`master_results.json` →
`run_pipeline/threshold_metadata/threshold_optimization/best_config/metrics/max_separation`.
Distribution des nuls = les 200 nuls (10 anciens s9511–s9520 +
190 nouveaux s9521–s9710) ; s42 exclu (nul de référence, §8.102
§4 : maxsep 0,2983, écart +0,1278, déjà compté dans l'A2
classique au §8.102).

- **SOLIDE** si `maxsep` réel > p95 des 200 nuls ET ≥ 95 % des
  nuls sous le plancher (réel − nul > 0,07 pour ≥ 95 % des nuls).
- **FRAGILE** si réel > médiane des nuls mais ≤ p95, ou 50–95 %
  des nuls sous le plancher.
- **NON** si réel ≤ médiane des nuls ou < 50 % des nuls sous le
  plancher.
- Rapportés : d contre médiane, d contre p95, rang du réel sur
  201, % de nuls sous le plancher, p95 et médiane des nuls.
- Scores compagnons extraits pour chaque run (analyse seulement,
  jamais condition du verdict) : MC pipeline
  (0,3·s_norm + 0,3·stabilité + 0,2·robustesse + 0,2·sharpness),
  Delta (tension holographique), L7a (cohérence), L7b
  (robustesse), falsification, F1/F2 avant et après seuil.

### Application de la correction de Zackary du 21 novembre 2026

Formulation en analyse uniquement, jamais de prédiction : le
verdict dit ce que les données montrent pour cette paire contre
cette distribution de nuls, pas ce que la paire « prédirait ».
Aucun seuil n'est écarté pour non-monotonie ; aucun flux en axe
de contrôle n'est un flux analysé (le contrôle `step` est exclu
des flux par construction du pipeline, vérifié §8.97).

## 8.105.2 — Le lot : exécution

**Piste locale (10 runs, graines 9701–9710).** Commande par run
identique au §8.102 : `python3 universal_v6.2.0_cohen.py --input
<csv nul> --mode fast --output
results_fast_v62_8105_gse313117_nul_s<graine>`. Lanceur
`run_lot_parallel2.sh` (tel quel, non modifié), 2 workers en
parallèle, fichier de tâches `tasks_8105.txt`, logs `logs_8105/`,
lancement par `systemd-run` (unité `v62-lot-8105`), hook de
surveillance `watch_8105.sh` (unité `v62-lot-8105-watch`, tour de
15 min, relance tant que les 10 `master_results.json` locaux ne
sont pas présents). Construction des 10 CSV nuls :
`build_nulls_8105.sh` (SHA `44b70525…`), SHAs dans
`nulls_8105_local_sha256.json` (SHA `48e2367a…`, 10/10 construits,
SHAs distincts).

Déroulement (journal `watch_8105.log`, heures UTC) : 28 nov.
18h25:47 V6 SHA vérifié avant le lot
(`f07567c48a5625060c6c4dd7dbed3dd2df915b5c24c91ed6e8a4b735e5ec3abf`) ;
18h25:59 0/10 (tour 1) ; 18h41:11 8/10 (tour 2) ; **18h56:15
TERMINÉE : 10/10 `master_results.json` ; SHA v6.2 vérifié après
le lot** (marqueur `LOT_8105_DONE`, 28 nov. 2026 18h56:15Z, soit
13h56:15 EST). 10/10 runs exit 0, 0 échec, ~31 min d'horloge,
0 redémarrage machine pendant le lot local. Le lot local a duré
le temps attendu (~2,6 min/run, §8.99/§8.101, n≈80) — à
l'inverse du lot local §8.101 (~22 h, 8 redémarrages).

**Piste GitHub (180 runs, graines 9521–9700).** Workflow
`pipeline-nulls-lot-8105-consolidation.yml` (SHA
`66c42d25efe7f5c3773eedaa1363c21fdc141a5aaa8c9c8868a4a4194555f587`,
local = distant bit à bit, vérifié par lecture raw),
matrice `pair: [gse313117]` × `block: [0..17]` (18 jobs),
déclenchement manuel (`workflow_dispatch`) par le parent,
régénération des nuls sur le coureur avec le builder gelé
`scripts/build_null_894.py` (`--control step`), vérification SHA
de v6.2 + CSV réel + builder avant de tourner, artefacts
`nulls-8105-gse313117-s9521-s9530` … `s9691-s9700` (un par job,
`master_results.json.gz` seulement, rétention 7 jours).
Run nº 1, ID **46178766261**, déclenché 28 nov. 2026 18h59:22 UTC :
**18/18 jobs `completed success`**, vérifié via l'endpoint jobs
(jobs de 13 à 29 min, fin max 19h27:57 UTC — **~29 min pour
180 runs**, comme mesuré au §8.101 : 90 runs en 29 min).
Artefacts téléchargés ~20h36–20h38 UTC (18/18 zips),
décompressés dans
`results_fast_gha_8105_gse313117_nul_s<graine>/` — **180/180
`master_results.json` présents** ; intégrité : `unzip -t`
18/18 OK, `gzip -t` 180/180 OK, 0 corrompu ; contrôle ponctuel
s9521 : maxsep 0,2931 (nul plausible, sous le réel 0,4261).

**Ancre de recoupement local (bloc 18 contre GitHub).** Les 10
nuls locaux tombent tous dans l'intervalle des 180 nuls GitHub
(GHA : min 0,0888, max 0,4151 ; locaux : min 0,2161, max
0,3512) ; médiane locale 0,2828 contre médiane GHA 0,2356 —
écart de médiane sur 10 tirages seulement, sans conséquence sur
le verdict : 10/10 écarts locaux dépassent le plancher 0,07
(plus petit écart local +0,0749, s9707). Aucun effet plateforme
visible sur le verdict, comme au §8.103 B2 (les feuilles
MC/bruit diffèrent entre machines, aucun score de décision ne
bouge).

**Extraction et agrégation.** Garde-fou : `extract_8105.py`
(SHA `18a528b540b60b57516eecffd2d67c2fb70fcb25a614b12866fc3d162543e6e2`,
adapté de `extract_8101.py`, SHA `5d623974…`, et de
`extract_8102.py`, SHA `bbba0e44…`, pour le mapping KRAS)
refuse d'agréger un lot incomplet (exit 2) — il n'a été lancé
qu'après les 201 `master_results.json` (1 réel + 10 anciens +
10 locaux + 180 GitHub), vérifiés présents et JSON valides
(0 invalide). Sortie : `extraction_8105.json` (SHA
`5f543dc611606c8fcf64b8854a7b6d178742046fcf728cc2d98180caffc9e000`)
+ table imprimée + table CSV
`nulls_8105_gse313117_table.csv` (SHA
`f91b76f7687fd450fad705948e3a73b1cbd25f11844b6e5a0df225968e735baa`,
202 lignes : en-tête + réel + 200 nuls). Exactitude de
l'extraction : les valeurs du réel et des 10 anciens nuls sont
reprises de `extraction_8102.json` à 0,0 exact (s9518 : 0,4056,
écart +0,0205, identique au §8.102) ; les 190 nouveaux nuls
sont lus une fois, sans re-saisie. **Contre-vérification
indépendante** (seconde route, sous-processus séparé, chemin de
lecture direct, sans le code de `extract_8105.py`) : les 201
`maxsep` relus un par un — **201/201, écart max 0,0, 0 écart
non nul**, comme en §8.102 (11/11 à 0,0 exact). MC pipeline =
0,3·s_norm + 0,3·stabilité + 0,2·robustesse + 0,2·sharpness
(formule réplique §8.93 ; facteur 0,8 non appliqué : w_size fast
80 ≥ n//10 = 7).

## 8.105.3 — Table complète — réel vs 200 nuls frais pipeline

Rang ascendant /201, réel inclus : rang 201 = réel au-dessus des
200 nuls ; rang 200 = 1 nul au-dessus du réel. Plancher gelé
0,07 : % des nuls dont l'écart réel−nul dépasse 0,07. d vs
médiane = maxsep réel − médiane des nuls. La table complète
(200 lignes) est `nulls_8105_gse313117_table.csv` ; la table
ci-dessous donne le résumé et les 7 nuls qui ne sont pas sous
le plancher.

| Mesure | 10 nuls (§8.102) | 200 nuls (§8.105) |
|---|---|---|
| `maxsep` réel | 0,4261 | **0,4261 (inchangé)** |
| Médiane des nuls | 0,2536 | **0,2374** |
| p95 des nuls | 0,3614 | **0,3470** |
| min–max nuls | 0,1749–0,4056 | **0,0888–0,4151** |
| % sous le plancher 0,07 | 90,0 % (9/10) | **96,5 % (193/200)** |
| d vs médiane | +0,1725 | **+0,1887** |
| d vs p95 | +0,0647 | **+0,0791** |
| Rang du réel | 11/11 | **201/201** |
| Nuls au-dessus du réel | 0/10 | **0/200** |
| **Verdict** | **FRAGILE** | **SOLIDE** |

Les 7 nuls dont l'écart réel−nul est ≤ 0,07 (triés par maxsep
décroissant) :

| Nul | Piste | maxsep | écart réel−nul |
|---|---|---|---|
| s9667 | GitHub | 0,4151 | +0,0110 |
| s9686 | GitHub | 0,4101 | +0,0160 |
| s9576 | GitHub | 0,4064 | +0,0196 |
| s9518 | Ancien (§8.102) | 0,4056 | +0,0205 |
| s9593 | GitHub | 0,4039 | +0,0222 |
| s9618 | GitHub | 0,3938 | +0,0323 |
| s9633 | GitHub | 0,3650 | +0,0611 |

Les 193 autres nuls sont tous à plus de 0,07 du réel ; le 8e
nul (s9556, GitHub, 0,3549) est à +0,0712, soit 0,0012
au-dessus du plancher. Les 7 nuls ci-dessus se répartissent
1 ancien / 6 GitHub / 0 local : la queue haute ne vient pas
d'une seule piste, et l'ancre locale (10 nuls, 0 au-dessus du
plancher) est cohérente avec le taux global (7/200 = 3,5 % —
0,35 attendu sur 10 tirages). Le nul le plus haut des 10
anciens (s9518, 0,4056) n'est plus que le 4e de la distribution
à 200 : 3 nuls le dépassent (s9667, s9686, s9576).

## 8.105.4 — Lecture — verdict SOLIDE

La règle gelée §8.93 §4 est appliquée telle quelle, sans
ajustement. Branche 1 — réel > p95 des nuls : 0,4261 > 0,3470,
**passe** (écart +0,0791). Branche 2 — ≥ 95 % des nuls sous le
plancher : 193/200 = 96,5 %, **passe** — il en fallait 190/200.
**Verdict : SOLIDE.** Les deux branches passent, sans ambiguïté
sur la règle elle-même.

Trois précisions de lecture, toutes mesurées :

1. **La marge est de trois nuls sur la seconde branche.**
   193/200 contre 190/200 exigés. Un tirage différent de 200
   nuls aurait pu donner 190/200 comme 196/200 — le verdict
   SOLIDE est mesuré contre cette distribution précise, pas
   contre une distribution idéale. Le §8.102.7 avait anticipé
   le mécanisme : un seul nul élevé séparait FRAGILE de SOLIDE
   à 10 nuls, et la consolidation était décisive — elle l'a été
   dans le sens SOLIDE : la médiane des nuls est tombée de
   0,2536 à 0,2374 (−0,0162) et le p95 de 0,3614 à 0,3470
   (−0,0144), tandis que le max des nuls ne montait que de
   0,4056 à 0,4151 (+0,0095).
2. **La marge est mince au sommet.** Le nul le plus haut
   (s9667, 0,4151) n'est qu'à 0,0110 du réel, et 7 nuls sont à
   moins de 0,07. Le rang 201/201 dit que le réel est au
   sommet de sa distribution, mais le sommet est serré : le
   réel dépasse le p95 de +0,0791 seulement, et le 8e nul est
   à 0,0012 au-dessus du plancher. SOLIDE ne veut pas dire
   « loin au-dessus » — il veut dire « les deux branches de
   la règle gelée passent ».
3. **Le réel n'a pas bougé.** 0,4261 au §8.102 comme ici, seuil
   17,9487, mêmes composantes (s_norm 0,2099, stabilité
   0,9893, robustesse 3,8×10⁻²⁶, sharpness 0,0197). Ce qui a
   changé, c'est la distribution mesurée : à 10 nuls, le p95
   était interpolé entre les deux plus hauts nuls et le plus
   petit écart était +0,0205 — la consolidation n'a pas
   inventé la solidité, elle l'a mesurée sur 200 tirages.
   Parmi les sept paires SOLIDES à 200 nuls, le réel de
   GSE313117 (0,4261) se situe au milieu : au-dessus de PARP
   TCGA (0,3680) et d'ICGC (0,4080), en dessous de TCGA v4
   (0,4623), d'Immunitaire TCGA (0,5309), de GSE57495
   (0,6381) et d'HP35 (1,7718). Son écart contre la médiane
   (+0,1887) est supérieur à celui de GSE184585 à 200 nuls
   (+0,1455, §8.101).

## 8.105.5 — Tests directs en appui (ne décident pas)

Le réel est le même qu'au §8.102 (même CSV, SHA
`6b83243f…99224b7`) : les Spearman de chaque flux vs KRAS sont
donc inchangés, repris de `extraction_8102.json` à 0,0 exact et
re-vérifiés dans `extraction_8105.json` (même mapping, même
méthode `pandas` Spearman) :

| Flux | ρ vs KRAS |
|---|---|
| PGC | −0,010 |
| REG4 | +0,034 |
| CLDN18 | +0,070 |
| MUC17 | **+0,385** |
| MUCL3 (ex-DPCR1) | +0,070 |
| CR2 | +0,263 |
| KRT20 | **+0,427** |
| MUC2 | **+0,406** |
| GSTM1 | +0,105 |
| CEACAM5 | **+0,410** |
| CLCA1 | **+0,351** |
| MUC16 | **+0,416** |

**Δρ médian +0,3070 ; flux positifs 11/12.** Les données
montrent le même ordre direct qu'au §8.102 : 11 flux sur 12
montent avec KRAS, seuls PGC est plat (−0,010) ; KRT20
(+0,427), MUC16 (+0,416), CEACAM5 (+0,410), MUC2 (+0,406),
MUC17 (+0,385) et CLCA1 (+0,351) sont les plus ordonnés. Les
tests directs ne décident pas du verdict : ils décrivent
l'ordre par flux, rien de plus. La consolidation à 200 nuls ne
change rien à ce constat : il était déjà écrit au §8.102.5, il
est confirmé tel quel.

## 8.105.6 — Scores compagnons

Les scores compagnons sont rapportés pour analyse seulement,
jamais condition du verdict.

- **MC (secondaire, ne décide pas).** MC réel 0,3637
  (0,3·s_norm + 0,3·stabilité + 0,2·robustesse + 0,2·sharpness).
  MC des 200 nuls : médiane 0,3363, p95 0,3965, min 0,3218,
  max 0,5259. **20/200 nuls ont un MC au-dessus du réel** : le
  MC ne sépare pas le réel du nul sur cette paire — le réel est
  au ~90e percentile de la distribution MC des nuls. La
  distribution MC des nuls porte 10 valeurs au-dessus de 0,40
  (s9603 0,5259, s9565 0,5177, s9638 0,5116, s9703 0,5058,
  s9706 0,4740, s9645 0,4684, s9687 0,4673, s9693 0,4488,
  s9692 0,4204, s9658 0,4018) ; sans elles, le p95 MC
  tomberait sous 0,35. Le MC est rapporté, il ne décide pas :
  au §8.35, le MC ne sépare pas réel et nul sur les paires
  principales (1/8), et ici `maxsep` sépare pendant que le MC
  ne sépare pas — les deux scores divergent, ce qui est
  cohérent avec le constat établi : `maxsep` est le score
  principal, le MC est secondaire.
- **Delta (tension holographique).** Delta réel 1,3785.
  Falsification Δ vs nul : 1,0426, **significative**
  (`is_significant_nonlinearity: true`). Delta reste non
  élucidé (§8.103, 6e tentative) ; ce lot n'y touche pas — la
  falsification est rapportée telle qu'extraite, sans
  interprétation en verdict.
- **L7a (cohérence).** Direction **up**, confiance globale
  0,3479. **L7b (robustesse).** Verdict **FRAGILE** (mode
  `light`) — le L7b du réel est FRAGILE pendant que `maxsep`
  est SOLIDE : les deux lectures ne portent pas sur le même
  objet (L7b juge la robustesse de la détection, `maxsep` la
  séparation contre le nul), et le verdict de cette section
  est celui de la règle gelée §8.93 §4, pas celui de L7b.
- **F1/F2 avant et après seuil.** F1 vitesse max 50,1368 ;
  F2 courbure max 20,5942. Cascade T : [0,0 ; 9,9485 ;
  27,3583 ; 31,0890 ; 31,0890] (T_-2, T_-1, T_0, T_+1, T_+2,
  en % de l'axe). Le seuil `best_config` est 17,9487
  (23,0 % de l'axe, 79 tumeurs).

## 8.105.7 — Ce que cela change et ne change pas

**Ce que cela change.** Le verdict de GSE313117 passe de FRAGILE
(10 nuls, §8.102) à **SOLIDE** (200 nuls). Les lectures
comptables A2-distrib, à 200 nuls, selon le protocole gelé §5 :

| Lecture (à 200 nuls) | SOLIDES | Dénominateur |
|---|---|---|
| Verdicts à 200 nuls (§8.98 + §8.101 + §8.105), paires PDAC seules | **6** | **16** |
| Verdicts à 200 nuls (§8.98 + §8.101 + §8.105), en comptant HP35 | **7** | **16** |

**Paires PDAC seules : 6/16** — TCGA v4, Immunitaire TCGA, PARP
TCGA, GSE57495, ICGC, GSE313117 ; GSE184585 reste FRAGILE, elle
n'ajoute pas de SOLIDE. **En comptant HP35, le témoin positif
biophysique, SOLIDE à 200 nuls : 7/16.** Les six SOLIDES PDAC
sont désormais : TCGA v4 (0,4623), Immunitaire TCGA (0,5309),
PARP TCGA (0,3680), GSE57495 (0,6381), ICGC (0,4080),
GSE313117 (0,4261).

**Note sur le dénominateur (transparence, tranche au parent).**
Le protocole gelé §5 compte le dénominateur 16 — l'ensemble à
200 nuls avant ce lot (15 paires du §8.98 + GSE184585). Avec
GSE313117, l'ensemble à 200 nuls compte désormais 17 paires
(16 PDAC + HP35) ; sous la convention du tableau §8.101.7
(dénominateur = nombre total de paires à 200 nuls), les lectures
seraient **6/17** (PDAC seules) et **7/17** (en comptant HP35).
Les deux lectures sont consignées ici pour qu'aucune ne soit lue
seule ; le registre A2/LOO lui-même appartient au coordinateur
(§8.99.4) et n'est pas mis à jour dans ce chantier — la tranche
entre 6/16 et 6/17 (7/16 et 7/17) appartient au parent à la
fusion.

**LOO (convention §8.98.5 : retirer un SOLIDE).** Sur 17 paires
à 200 nuls, 7 SOLIDES : retirer un SOLIDE laisse **6/16**.
Paires PDAC seules (16 paires, 6 SOLIDES) : retirer un SOLIDE
laisse **5/15**. Convention rappelée : le LOO pire cas est
(solides − 1) / (total − 1) ; retirer un NON ou un FRAGILE
laisse 7/16.

**Ce qui ne change pas.** A2 classique : ce lot ne le touche
pas — le nul graine 42 de GSE313117 a déjà été couru au §8.102
(maxsep 0,2983, écart réel−s42 +0,1278 > 0,07, déjà compté dans
le 12/17) ; **A2 classique reste 12/17, LOO pire cas classique
11/16**. C3 reste levée (§8.71, GSE60979) — ce lot ne la
re-teste pas, il ne la touche pas. Les trois blocs de
co-expression (estomac/mucus, immunitaire, réparation ADN),
l'effet PRMT5 qui suit MTAP et non CDKN2A, et les résultats
cliniques (daraxonrasib, vopimetostat + daraxonrasib) sont
inchangés. Le §8.102 reste publié tel quel : son verdict
FRAGILE à 10 nuls était correct contre 10 nuls, et il est
dépassé par la consolidation à 200 nuls — comme le SOLIDE à
10 nuls du §8.99 l'avait été par le FRAGILE du §8.101, dans
l'autre sens.

## 8.105.8 — Limites et dettes

- **SOLIDE de trois nuls sur la seconde branche.** 193/200
  contre 190/200 exigés ; le 8e nul (s9556) est à 0,0012
  au-dessus du plancher. Le verdict décrit la position du
  réel dans cette distribution précise de 200 nuls, pas dans
  une distribution idéale. Un lot de 200 autres nuls donnerait
  un % voisin, pas identique — c'est la limite
  d'échantillonnage du p95 et du % à 200 tirages, nommée au
  §8.53 et au §8.98.7.
- **Sommet serré.** Le nul le plus haut (s9667, 0,4151) n'est
  qu'à 0,0110 du réel ; 7 nuls sont à moins de 0,07. Le rang
  201/201 dit que le réel est au sommet de sa distribution,
  pas loin au-dessus.
- **MC : 10 valeurs au-dessus de 0,40 chez les nuls.** s9603
  (0,5259), s9565 (0,5177), s9638 (0,5116), s9703 (0,5058),
  s9706 (0,4740), s9645 (0,4684), s9687 (0,4673), s9693
  (0,4488), s9692 (0,4204), s9658 (0,4018) tirent le p95 MC
  vers le haut (0,3965) ; le MC réel (0,3637) est sous ce
  p95, et 20/200 nuls ont un MC au-dessus du réel. Le MC
  n'est pas le score de verdict, mais sa distribution sur
  cette paire est plus dispersée que celle de `maxsep`.
- **L7b FRAGILE pendant que `maxsep` est SOLIDE.** Le L7b du
  réel est FRAGILE (mode `light`), la falsification est
  significative (Δ vs nul 1,0426). Ces lectures ne portent pas
  sur le même objet que la règle gelée §8.93 §4 ; elles sont
  rapportées, pas résolues ici.
- **Nuls GitHub : CSV non détenus localement.** Les 180 nuls
  des graines 9521–9700 ont été construits sur le coureur
  GitHub avec le builder gelé (même graine → même fichier, le
  builder est déterministe) et leurs `master_results.json.gz`
  sont détenus localement (180/180, décompressés, 0 corrompu) ;
  les CSV nuls eux-mêmes ne sont pas sur le disque local. Leur
  identité repose sur le builder gelé + la formule des graines
  + les vérifications SHA du workflow (v6.2, CSV réel,
  builder), pas sur une comparaison bit-à-bit locale — à la
  différence des 10 nuls locaux, dont les SHAs sont dans
  `nulls_8105_local_sha256.json`. Même limite qu'au §8.98 pour
  les 2 090 nuls GitHub et au §8.101 pour les 90 nuls GitHub.
- **Dénominateur A2-distrib.** Voir §8.105.7 : le protocole
  gelé §5 compte 16, la convention du tableau §8.101.7
  donnerait 17 avec GSE313117. Tranche au parent à la fusion.
- **Le §8.102 reste publié tel quel.** Son verdict FRAGILE à
  10 nuls n'est pas réécrit : il était correct contre 10 nuls,
  et il est dépassé par la consolidation à 200 nuls — la
  section §8.102.7 avait nommé la consolidation comme
  décisive, elle l'a été.

## 8.105.9 — Provenance

- Protocole gelé : `PROTOCOL_8105_gse313117_200nulls.md`
  (13 173 o, SHA-256
  `958462c7bb5e70317566695fdfbb62fe92b59bf9603e1c6359a15439df7c2523`),
  gelé 28 nov. 2026 13h25 EST avant toute construction et tout
  run ; go de Zackary « Oui, lance-la surtout sur GitHub »
  (28 nov. 13h21 EST).
- Pipeline : `universal_v6.2.0_cohen.py`, SHA-256
  `f07567c48a5625060c6c4dd7dbed3dd2df915b5c24c91ed6e8a4b735e5ec3abf`,
  vérifié avant (18h25:47Z) et après le lot local, jamais
  modifié.
- CSV réel : `pdac_8102_gse313117_fluxes.csv`, SHA-256
  `6b83243f7ddf26ec2b206373b4f0afaa3808572e336079b4f0ceb0ea999224b7`,
  79 tumeurs, 12 flux v4 (PGC, REG4, CLDN18, MUC17, MUCL3,
  CR2, KRT20, MUC2, GSTM1, CEACAM5, CLCA1, MUC16), colonne
  `step` (0..78), ordre KRAS ascendant (PROTOCOL_8102,
  SHA `1babc13b…9285`). Source : GEO GSE313117, essai PANCREAS
  (NCT04683315), TPM corps entier 24 416 gènes × 79 patients,
  0 NaN (voir PROVENANCE_8102.md, SHA `991dda3d…9d3b`).
- Builder : `nulls_lot_next/scripts/build_null_894.py`, SHA-256
  `298a7791b3c91cd4f9f4d49a077d0ffc5ed686fa43124be3168b2195fa3ce683`
  (`--control step`) ; non-régression s9511 octet à octet
  réussie en phase A-bis. Construction locale :
  `build_nulls_8105.sh` (SHA
  `44b705255eac98a4532d00ddca021de965be3c4e24afbf58d6bb870e8bb1df1a`),
  SHAs des 10 CSV locaux dans `nulls_8105_local_sha256.json`
  (SHA `48e2367a873027dee9d9427d3f8858144d30ba0f05dd70fb17e1edf1d1037309`).
- Piste locale : `run_lot_parallel2.sh` (non modifié),
  `tasks_8105.txt`, `logs_8105/` (10 logs + résumé
  `summary_20261128T182547Z.log`), unité systemd
  `v62-lot-8105`, hook `watch_8105.sh` / `watch_8105.log`
  (18h25:59Z 0/10 ; 18h41:11Z 8/10 ; 18h56:15Z 10/10
  TERMINÉE), marqueur `LOT_8105_DONE` (10/10,
  2026-11-28T18:56:15Z, V6_SHA_OK).
- Piste GitHub : workflow
  `pipeline-nulls-lot-8105-consolidation.yml` (SHA-256
  `66c42d25efe7f5c3773eedaa1363c21fdc141a5aaa8c9c8868a4a4194555f587`,
  local = distant bit à bit, vérifié par lecture raw),
  commit `f7cdddf1` ; run ID **46178766261**, 28 nov. 2026
  18h59:22Z → 19h27:57Z, **18/18 jobs success** ;
  artefacts `nulls-8105-gse313117-s9521-s9530` …
  `s9691-s9700` (18, `master_results.json.gz` seulement,
  rétention 7 jours) ; 18 zips téléchargés ~20h36–20h38 UTC
  dans `browser_downloads/sess-2560048003/` (18/18,
  `unzip -t` 18/18 OK) ; décompressés dans
  `results_fast_gha_8105_gse313117_nul_s<graine>/` (180/180
  `master_results.json`, `gzip -t` 180/180 OK).
- Anciens nuls §8.102 : dossiers
  `results_fast_v62_8102_gse313117_nul_s9511` … `s9520`
  (10/10, valeurs reprises à 0,0 exact) ; réel :
  `results_fast_v62_8102_gse313117` (même run qu'au §8.102,
  non re-couru).
- Agrégation : `extract_8105.py` (12 007 o, SHA-256
  `18a528b540b60b57516eecffd2d67c2fb70fcb25a614b12866fc3d162543e6e2`,
  adapté de `extract_8101.py` SHA `5d623974…` et de
  `extract_8102.py` SHA `bbba0e44…`) ; sortie
  `extraction_8105.json` (15 991 o, SHA-256
  `5f543dc611606c8fcf64b8854a7b6d178742046fcf728cc2d98180caffc9e000`) ;
  table `nulls_8105_gse313117_table.csv` (8 252 o, SHA-256
  `f91b76f7687fd450fad705948e3a73b1cbd25f11844b6e5a0df225968e735baa`,
  202 lignes) ; contre-vérification indépendante des 201
  `maxsep` par seconde route : 201/201, écart max 0,0.
- Tests directs : valeurs KRAS TPM relues depuis
  `data/GSE313117_tpm_whole_transcriptome.csv.gz` (même
  mapping que `extract_8102.py`), Spearman `pandas`, 79
  valeurs, ordre croissant = ordre du CSV.
- Cette section : `section_8.105_consolidation_gse313117_200nuls.md`
  (SHA à noter dans le rapport du chantier) ; provenance :
  `PROVENANCE_8105.md` (SHA à noter dans le rapport du
  chantier). Aucun push GitHub, aucun déclenchement de
  workflow, aucune fusion dans le livre blanc, aucun PDF,
  aucune Release dans ce chantier — fusion, PDF, poussée et
  Release par le parent après ce rapport. Dépôts
  `tlogNext-pdac-phase2`, `universal-log-research` et Kaggle
  jamais touchés.

— Fin de la §8.105. —
