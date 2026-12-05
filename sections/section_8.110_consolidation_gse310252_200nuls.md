### 8.110 Consolidation GSE310252 à 200 nuls — SOLIDE : le SOLIDE à 10 nuls tient, un nul au-dessus du réel (4 décembre 2026)

Dix-huitième paire principale, consolidation de §8.109 ; protocole gelé
4 déc. 2026 18h30 EST (23h30 UTC) avant toute construction de nul et
tout run du lot (`PROTOCOL_8110_gse310252_200nulls.md`, SHA-256
`46bdc2b37e8de88d768e842f40ffde6a3b81edf99b6057dcc37de7c175dfd46a`) ;
provenance `PROVENANCE_8110.md`. Pipeline v6.2, SHA `f07567c4…`
vérifié avant et après le lot. 200 nuls pipeline (10 anciens
s9711–s9720 du §8.109 + 190 nouveaux s12001–s12190), 201 runs v6.2
fast, 0 manquant. Split gelé, surtout GitHub (go de Zackary « Lance
les deux lots, publie tout ensemble », 4 déc. 18h29 EST) : 180 runs
GitHub Actions (blocs 0–17, graines 12001–12180) + 10 runs locaux
(bloc 18, graines 12181–12190, ancre de recoupement).

## Verdict d'abord

**SOLIDE à 200 nuls — la dix-huitième paire, GSE310252 (n = 118
tumeurs PDAC primaires réséquées, Dutch Pancreas Parel / Amsterdam
UMC, 12 flux dont MUCL3 ex-DPCR1), donne `maxsep` réel 0,4090
(0,4090395028144837) contre une médiane des nuls de 0,2058 et un
p95 des nuls de 0,3050 : écart contre la médiane +0,2033, écart
contre le p95 +0,1040, rang 200/201, et 195/200 écarts réel−nul
au-dessus du plancher 0,07 (97,5 %).** La règle gelée §8.93 §4
exige les deux branches pour SOLIDE : réel > p95 des nuls ET
≥ 95 % des nuls sous le plancher. Les deux branches passent :
0,4090 > 0,3050, et 195/200 ≥ 190/200, marge de 5 nuls. **Le
verdict SOLIDE à 10 nuls du §8.109 tient à 200 nuls** — ni le
renversement du §8.101 (SOLIDE à 10 nuls devenu FRAGILE à 200),
ni celui du §8.105 (FRAGILE devenu SOLIDE) : une confirmation.
Le p95 monte de +0,0436 (0,2614 → 0,3050) et le % sous le
plancher baisse de 100,0 % à 97,5 %, verdict inchangé. Le réel
n'a pas bougé (0,4090, même run qu'au §8.109).

**Et, dans la même phrase, ce qui borne ce SOLIDE : un nul dépasse
le réel.** Le nul s12151 (GitHub) donne `maxsep` 0,5497
(0,5496801275942244), soit un écart réel−nul de −0,1406 : le
réel est rang 200/201, pas 201/201. Cinq nuls au total sont
au-dessus du plancher (écart ≤ 0,07), tous GitHub ; le 6e nul le
plus haut (s12159, 0,3361, écart +0,0729) est déjà sous le
plancher, à 0,0029 près. La marge sur la seconde branche est de
5 nuls (195/200 contre 190/200 exigés) — mesurée au §8.110.4,
elle fait partie du verdict.

| Porte (règle gelée §8.93 §4) | Exigé | Mesuré à 200 nuls | Sort |
|---|---|---|---|
| `maxsep` réel > p95 des 200 nuls | > 0,3050 | **0,4090** | **PASSE** |
| % des nuls sous le plancher 0,07 | ≥ 95 % | **97,5 % (195/200)** | **PASSE** |
| Écart réel − médiane des nuls | — | **+0,2033** | — |
| Écart réel − p95 des nuls | — | **+0,1040** | — |
| Plus petit écart réel − nul | > 0,07 | **−0,1406** (nul s12151, 0,5497) | **ÉCHOUE** |
| Rang du réel / 201 | — | **200/201** | — |
| Nuls au-dessus du réel | — | **1/200 (s12151)** | — |
| Runs v6.2 fast, exit 0 | 201/201 | **201/201** | **PASSE** |
| Exactitude de l'extraction | 201/201 à 0,0 exact | **201/201, écart max 0,0** | **PASSE** |
| Intégrité des artefacts GitHub | 18/18, 180/180 | **18/18 `unzip -t`, 180/180 `gzip -t`, 0 corrompu** | **PASSE** |

**Ce que ce verdict dit, et ce qu'il ne dit pas.** Il dit que le
signal `maxsep` est au-dessus du p95 des 200 nuls et que 97,5 %
des nuls sont à plus de 0,07 du réel : la paire passe les deux
branches de la règle gelée, et le SOLIDE à 10 nuls du §8.109 est
confirmé à 200 nuls. Il ne dit pas que le réel est au sommet de
sa distribution : un nul de permutation (s12151, 0,5497) le
dépasse nettement, et la queue haute compte 5 nuls au-dessus du
plancher. SOLIDE veut dire « les deux branches de la règle gelée
passent », pas « aucun nul ne dépasse le réel ». Il ne dit rien
de clinique : l'étude porte sur l'instrument, pas sur un remède
— aucune affirmation sur le cancer du pancréas n'est tirée de ce
lot. Il ne met pas à jour le registre A2/LOO : le registre
appartient au coordinateur/parent (§8.99.4) — les lectures
comptables, sous les deux conventions en usage, sont au
§8.110.7, le registre lui-même n'est pas touché ici.

## 8.110.1 — Question, méthode, règle gelée

### La question

Au §8.109, GSE310252 (118 tumeurs PDAC primaires réséquées,
Dutch Pancreas Parel / Amsterdam UMC, Lansbergen et coll.,
*Int J Cancer* 2026, PMID 42041032 ; valeurs log2 TPM corrigés
RIN telles que déposées) donnait, contre 10 nuls frais
s9711–s9720 : réel 0,4090 > p95 0,2614, et 10/10 écarts
au-dessus du plancher 0,07 (100,0 %) — **SOLIDE à 10 nuls**,
rang 11/11, plus petit écart +0,1308. La question gelée ici :
la distribution complète de 200 nuls confirme-t-elle SOLIDE ?
Les précédents nommés dans les deux sens interdisent de
présenter le verdict à 10 nuls comme consolidé : un SOLIDE à
10 nuls peut devenir FRAGILE à 200 nuls (§8.99 → §8.101,
94,0 % sous le plancher) et un FRAGILE à 10 nuls peut devenir
SOLIDE (§8.102 → §8.105, 96,5 %).

### Le lot — 190 nuls frais, graines 12001–12190

190 nuls frais, construits avec le builder gelé
`build_null_894.py` (SHA-256
`298a7791b3c91cd4f9f4d49a077d0ffc5ed686fa43124be3168b2195fa3ce683`,
`--control step`, méthode inchangée : permutation de lignes
entières, colonne `step` inchangée ; non-régression s9711
octet à octet réussie en phase A, avant le lot — le nul s9711
reconstruit avec 894 est identique au fichier §8.109). Graines
12001–12190, disjointes de toutes les graines antérieures
(9711–9720, 10001–11200 et réserve 11201–11400 du lot stratifié
§8.106, 9521–9710, 9511–9520, 9311–9500, 9301–9310, 9111–9300,
9101–9102, {42} — vérification arithmétique exacte avant le
gel, protocole §1). Split gelé, coupure par blocs entiers de
10, surtout GitHub : GitHub Actions, blocs 0–17 (graines
12001–12180, 180 runs) ; local, bloc 18 (graines 12181–12190,
10 runs, ancre de recoupement local : comparaison GHA contre
local, même rôle qu'en §8.101/§8.103 B2/§8.105). Formule des
graines, identique des deux côtés : `FIRST = 12001 + bloc*10`,
`LAST = FIRST + 9`.

### Règle de verdict gelée (§8.93 §4)

Plancher 0,07. `maxsep` = score principal, lu dans
`master_results.json` →
`run_pipeline/threshold_metadata/threshold_optimization/best_config/metrics/max_separation`.
Distribution des nuls = les 200 nuls (10 anciens s9711–s9720 +
190 nouveaux s12001–s12190) ; s42 exclu (nul de référence
§8.109 : maxsep 0,1630, écart +0,2461, déjà compté dans l'A2
classique au §8.109).

- **SOLIDE** si `maxsep` réel > p95 des 200 nuls ET ≥ 95 % des
  nuls sous le plancher (réel − nul > 0,07 pour ≥ 95 % des nuls).
- **FRAGILE** si réel > médiane des nuls mais ≤ p95, ou 50–95 %
  des nuls sous le plancher.
- **NON** si réel ≤ médiane des nuls ou < 50 % des nuls sous le
  plancher.
- Rapportés : d contre médiane, d contre p95, rang du réel sur
  201, % de nuls sous le plancher, p95 et médiane des nuls,
  plus petit écart et graines des nuls au-dessus du plancher.
- Scores compagnons extraits pour chaque run (analyse seulement,
  jamais condition du verdict) : MC pipeline
  (0,3·s_norm + 0,3·stabilité + 0,2·robustesse + 0,2·sharpness),
  Delta (tension holographique), L7a (cohérence), L7b
  (robustesse), falsification, F1/F2, cascade T_-2..T_+2.

### Application de la correction de Zackary du 21 novembre 2026

Formulation en analyse uniquement, jamais de prédiction : le
verdict dit ce que les données montrent pour cette paire contre
cette distribution de nuls, pas ce que la paire « prédirait ».
Aucun seuil n'est écarté pour non-monotonie ; aucun flux en axe
de contrôle n'est un flux analysé (le contrôle `step` est exclu
des flux par construction du pipeline). Ce qui est DANS le
pipeline : le CSV de flux (12 gènes v4, ordre KRAS ascendant,
colonne `step`), rien d'autre. Apporté après, sans retour dans
aucun paramètre : la traduction en axe KRAS, les nuls, les
tests directs, le verdict selon la règle gelée. Le pipeline ne
voit jamais la variable de contrôle physique (T) ni la vérité
terrain ; l'ordre KRAS est un axe d'analyse, pas un temps.

## 8.110.2 — Le lot : exécution

**Piste locale (10 runs, graines 12181–12190).** Commande par run
identique au §8.109 : `python3 universal_v6.2.0_cohen.py --input
<csv nul> --mode fast --output
results_fast_v62_8110_gse310252_nul_s<graine>`. Lanceur
`run_lot_parallel2.sh` (tel quel, non modifié), 2 workers en
parallèle, fichier de tâches `tasks_8110.txt`, logs `logs_8110/`,
lancement par `systemd-run` (unité `v62-lot-8110`), hook de
surveillance `watch_8110.sh` (unité `v62-lot-8110-watch`, tour de
15 min, relance tant que les 10 `master_results.json` locaux ne
sont pas présents). Construction des 10 CSV nuls :
`build_nulls_8110.sh` (SHA `cf84d202…`), SHAs dans
`nulls_8110_local_sha256.json` (SHA `966579b3…`, 10/10 construits,
SHAs distincts), après la non-régression s9711 octet à octet
(phase A).

Déroulement (journal `watch_8110.log`, heures UTC) : 4 déc.
23h31:05 V6 SHA vérifié avant le lot
(`f07567c48a5625060c6c4dd7dbed3dd2df915b5c24c91ed6e8a4b735e5ec3abf`) ;
23h31:13 0/10 (tour 1) ; 23h46:40 2/10 (tour 2) ; 5 déc.
00h02:09 6/10 (tour 3) ; **00h17:22 TERMINÉE : 10/10
`master_results.json` ; SHA v6.2 vérifié après le lot** (marqueur
`LOT_8110_DONE`, 2026-12-05T00:17:22Z, soit 4 déc. 19h17:22 EST).
10/10 runs exit 0, 0 échec (`logs_8110/summary_20261204T233105Z.log`),
~46 min d'horloge (n = 118, ~9 min/run en parallèle x2).

**Piste GitHub (180 runs, graines 12001–12180).** Workflow
`pipeline-nulls-lot-8110-consolidation.yml` (SHA-256
`32af1390bab73d6f72f0d4386684db837e06dd9cb37c9c84bd51956f2fcec16c`),
matrice `pair: [gse310252]` × `block: [0..17]` (18 jobs),
déclenchement manuel (`workflow_dispatch`) par le parent,
régénération des nuls sur le coureur avec le builder gelé
`scripts/build_null_894.py` (`--control step`), vérification SHA
de v6.2 + CSV réel + builder avant de tourner, artefacts
`nulls-8110-gse310252-s12001-s12010` … `s12171-s12180` (un par
job, `master_results.json.gz` seulement, rétention 7 jours).
Run ID **47453560189** : **18/18 jobs `success`** (4 déc. au soir
EST, environ 19h19–20h15 selon le parent ; les heures exactes du
run GitHub ne sont pas consignées dans les fichiers tenus ici,
formulation prudente). Artefacts téléchargés par le parent
(18/18), décompressés dans
`results_fast_gha_8110_gse310252_nul_s<graine>/` — **180/180
`master_results.json` présents** ; intégrité : `unzip -t` 18/18
OK, `gzip -t` 180/180 OK, 0 corrompu.

**Ancre de recoupement local (bloc 18 contre GitHub).** Les 10
nuls locaux (s12181–s12190) : min 0,1414, médiane 0,2180, max
0,2965, **10/10 sous le plancher**, tous dans la plage des 180
nuls GitHub (min 0,1293, médiane 0,2054, p95 0,3099, max 0,5497 ;
175/180 sous le plancher). Classé chacun parmi les 180 nuls
GitHub plus lui-même (181 valeurs), chaque nul local tombe entre
le rang 5 et le rang 168 : aucun local n'est hors plage, aucun
n'est extrême. Médiane locale 0,2180 contre médiane GitHub
0,2054 — écart de médiane sur 10 tirages seulement. Aucun effet
de plateforme visible (comparaison descriptive, 10 locaux
seulement, pas un test), comme au §8.105.

**Extraction et agrégation.** Garde-fou : `extract_8110.py`
(SHA-256
`67c56d270507d37fe00ca9989f79f8c49809f21eb1d49a174eb33820da4a910d`,
adapté de `extract_8105.py` et de `extract_8109.py` pour la
lecture KRAS) refuse d'agréger un lot incomplet (exit 2) — il
n'a été lancé qu'après les 201 `master_results.json` (1 réel +
10 anciens + 10 locaux + 180 GitHub), vérifiés présents et JSON
valides (0 invalide). Sortie : `extraction_8110.json` (SHA-256
`1a8e5865a2ada6348cbda32a19c8fad0f3ea4fd002c4c78940b480a3d9dd8cfa`)
+ table imprimée. **Contre-vérification indépendante**
(`verify_8110_independent.py`, SHA-256
`c2720df9cbcb51884896e25468f05c29867deb2fa3f4eb5f67b0242410636c6c`,
seconde route, chemin de lecture direct, sans le code de
`extract_8110.py`) : les 201 `maxsep` relus un par un —
**201/201, écart maximal 0,0** ; elle produit la table
`nulls_8110_gse310252_table.csv` (SHA-256
`bf22c84ec22eb11c43642b2ba5d2c2f984651c10857c5220405bb4fcbf69bc95`,
202 lignes : en-tête + réel + 200 nuls ; pistes : 10 `ancien`,
180 `github`, 10 `local`). p95 par interpolation linéaire
(méthode numpy par défaut), médiane standard. MC pipeline =
0,3·s_norm + 0,3·stabilité + 0,2·robustesse + 0,2·sharpness
(formule réplique §8.93).

## 8.110.3 — Table complète — réel vs 200 nuls pipeline

Rang ascendant /201, réel inclus : rang 201 = réel au-dessus des
200 nuls ; rang 200 = 1 nul au-dessus du réel. Plancher gelé
0,07 : % des nuls dont l'écart réel−nul dépasse 0,07, soit des
nuls sous 0,3390 (0,4090 − 0,07). d vs médiane = maxsep réel −
médiane des nuls. La table complète (200 lignes) est
`nulls_8110_gse310252_table.csv` ; la table ci-dessous donne le
résumé et les 5 nuls qui ne sont pas sous le plancher.

| Mesure | 10 nuls (§8.109) | 200 nuls (§8.110) |
|---|---|---|
| `maxsep` réel | 0,4090 | **0,4090 (inchangé)** |
| Médiane des nuls | 0,2147 | **0,2058** |
| p95 des nuls | 0,2614 | **0,3050** |
| min–max nuls | 0,1644–0,2783 | **0,1293–0,5497** |
| % sous le plancher 0,07 | 100,0 % (10/10) | **97,5 % (195/200)** |
| d vs médiane | +0,1943 | **+0,2033** |
| d vs p95 | +0,1477 | **+0,1040** |
| Rang du réel | 11/11 | **200/201** |
| Nuls au-dessus du réel | 0/10 | **1/200 (s12151)** |
| **Verdict** | **SOLIDE** | **SOLIDE** |

Les 5 nuls dont l'écart réel−nul est ≤ 0,07 (triés par maxsep
décroissant, valeurs pleines relues dans `extraction_8110.json`) :

| Nul | Piste | maxsep | écart réel−nul |
|---|---|---|---|
| s12151 | GitHub | 0,5496801275942244 | −0,14064062477974065 |
| s12025 | GitHub | 0,3575864011903666 | +0,05145310162411709 |
| s12150 | GitHub | 0,3548266857808206 | +0,0542128170336631 |
| s12156 | GitHub | 0,3512738512892131 | +0,05776565152527058 |
| s12043 | GitHub | 0,343920728416478 | +0,06511877439800567 |

Les 195 autres nuls sont tous à plus de 0,07 du réel ; le 6e
nul (s12159, GitHub, 0,33614147513879095) est à
+0,07289802767569276, soit 0,0029 au-dessus du plancher. Les
5 nuls ci-dessus se répartissent 0 ancien / 5 GitHub / 0 local :
la queue haute ne vient ni des anciens ni de l'ancre locale, et
l'ancre locale (10 nuls, 0 au-dessus du plancher) est cohérente
avec le taux global (5/200 = 2,5 % — 0,25 attendu sur 10
tirages). Le nul le plus haut des 10 anciens (s9716, 0,2783)
est loin sous le plancher à 200 nuls : les 10 anciens restent
100 % sous le plancher, médiane 0,2147, p95 0,2614, rang du
réel 11/11 contre eux seuls.

## 8.110.4 — Lecture — verdict SOLIDE, marge honnête

La règle gelée §8.93 §4 est appliquée telle quelle, sans
ajustement. Branche 1 — réel > p95 des nuls : 0,4090 > 0,3050,
**passe** (écart +0,1040). Branche 2 — ≥ 95 % des nuls sous le
plancher : 195/200 = 97,5 %, **passe** — il en fallait 190/200.
**Verdict : SOLIDE.** Les deux branches passent, sans ambiguïté
sur la règle elle-même, et le SOLIDE à 10 nuls du §8.109 tient.

Trois précisions de lecture, toutes mesurées :

1. **Un nul dépasse le réel, et de beaucoup.** s12151 donne
   0,5497, soit 0,1406 au-dessus du réel — ce n'est pas un nul
   « presque égal » au réel comme s9667 au §8.105 (+0,0110),
   c'est une permutation dont la séparation `maxsep` dépasse
   celle de l'ordre KRAS réel. Le rang 200/201 le dit tel quel.
   La règle gelée ne demande pas le rang 201/201 : elle demande
   réel > p95 et ≥ 95 % sous le plancher, et les deux passent.
   Mais la queue haute de cette distribution est réelle : 5
   nuls au-dessus du plancher, dont un très au-dessus du réel,
   et le 6e à 0,0029 du plancher. SOLIDE ne veut pas dire
   « le réel domine toutes les permutations ».
2. **La marge est de cinq nuls sur la seconde branche.**
   195/200 contre 190/200 exigés — marge plus large qu'au
   §8.105 (3 nuls), plus étroite qu'un 100 % à 10 nuls ne le
   laissait voir. La consolidation a déplacé la distribution
   dans le sens attendu quand on passe de 10 à 200 tirages :
   p95 +0,0436 (0,2614 → 0,3050), max des nuls 0,2783 →
   0,5497, % sous le plancher 100,0 % → 97,5 %, tandis que la
   médiane baissait légèrement (0,2147 → 0,2058, −0,0090) et
   que d contre médiane montait (+0,1943 → +0,2033). Le
   verdict n'a pas basculé, ni dans un sens (§8.101) ni dans
   l'autre (§8.105) : confirmation.
3. **Le réel n'a pas bougé.** 0,4090 au §8.109 comme ici, seuil
   13,3333, mêmes composantes (s_norm 0,2017, stabilité 0,9832,
   robustesse 1,45×10⁻³⁵, sharpness 0,0282). Ce qui a changé,
   c'est la distribution mesurée : à 10 nuls, aucun nul
   n'approchait le plancher (plus petit écart +0,1308) ; à 200
   nuls, la queue haute existe et est nommée. La consolidation
   n'a pas inventé la solidité, elle l'a mesurée sur 200
   tirages — avec sa queue.

## 8.110.5 — Tests directs en appui (ne décident pas)

Le réel est le même qu'au §8.109 (même CSV, SHA `32e87453…a19ed`) :
les Spearman de chaque flux vs KRAS sont donc inchangés, relus
dans `extraction_8110.json` et identiques bit à bit à
`extraction_8109.json` (KRAS relu de la matrice déposée
`GSE310252_matrix2log_20251117.txt.gz`, ENSG00000133703, trié
croissant = ordre du CSV réel ; même méthode qu'en §8.109) :

| Flux | ρ vs KRAS |
|---|---|
| PGC | +0,0339 |
| REG4 | **+0,3131** |
| CLDN18 | **+0,3285** |
| MUC17 | +0,1873 |
| MUCL3 (ex-DPCR1) | +0,0775 |
| CR2 | +0,0111 |
| KRT20 | +0,1868 |
| MUC2 | +0,0328 |
| GSTM1 | **−0,2854** |
| CEACAM5 | **+0,3485** |
| CLCA1 | +0,0154 |
| MUC16 | −0,0428 |

**Δρ médian +0,0557 (0,05571247997887821) ; flux positifs
10/12.** Les données montrent le même ordre direct qu'au
§8.109, faiblement convergent : CEACAM5 (+0,3485), CLDN18
(+0,3285) et REG4 (+0,3131) sont les plus ordonnés avec KRAS,
MUC17 (+0,1873) et KRT20 (+0,1868) suivent, les autres sont
proches de zéro ; GSTM1 monte contre KRAS (−0,2854) et MUC16
est légèrement négatif (−0,0428). Les tests directs ne
décident pas du verdict : ils décrivent l'ordre par flux, rien
de plus. La consolidation à 200 nuls ne change rien à ce
constat : il était déjà écrit au §8.109.5, il est confirmé tel
quel.

## 8.110.6 — Scores compagnons

Les scores compagnons sont rapportés pour analyse seulement,
jamais condition du verdict. MC jamais seul.

- **MC (secondaire, ne décide pas).** MC réel 0,3611
  (0,3611128100818186 ; 0,3·s_norm + 0,3·stabilité +
  0,2·robustesse + 0,2·sharpness). MC des 200 nuls : médiane
  0,3331, p95 0,4488, min 0,3198, max 0,5403. **25/200 nuls
  ont un MC supérieur ou égal au réel** : le MC ne sépare pas
  le réel du nul sur cette paire, cohérent avec le constat
  §8.35 (le MC ne sépare pas réel et nul sur les paires
  principales) — ici `maxsep` sépare selon la règle gelée
  pendant que le MC ne sépare pas, les deux scores divergent,
  et `maxsep` est le score principal, le MC secondaire.
- **Delta (tension holographique).** Delta réel 1,952884.
  Falsification Δ vs nul : 0,177498, **non significative**
  (`is_significant_nonlinearity: false`). Delta reste non
  élucidé (§8.103) ; ce lot n'y touche pas — la falsification
  est rapportée telle qu'extraite, sans interprétation en
  verdict.
- **L7a (cohérence).** Direction **up**, confiance globale
  0,3358 (0,3358394341523926). **L7b (robustesse).** Verdict
  **FRAGILE** (mode `light`) — le L7b du réel est FRAGILE
  pendant que `maxsep` est SOLIDE : les deux lectures ne
  portent pas sur le même objet (L7b juge la robustesse de la
  détection, `maxsep` la séparation contre le nul), et le
  verdict de cette section est celui de la règle gelée §8.93
  §4, pas celui de L7b.
- **F1/F2 et cascade.** F1 vitesse max 0,6561
  (0,6561346746431012) ; F2 courbure max 0,2443
  (0,24428482649061625). Cascade T_-2..T_+2 : [4,1459 ;
  29,0120 ; 60,7646 ; 64,3129 ; 100,0] (en % de l'axe). Le
  seuil `best_config` est 13,3333 (13,333333333333334 ;
  11,3 % de l'axe, 118 tumeurs).

## 8.110.7 — Ce que cela change et ne change pas

**Ce que cela change.** Le verdict de GSE310252 passe de SOLIDE
à 10 nuls (§8.109, hors registre à 200 nuls) à **SOLIDE à 200
nuls** : c'est la dix-huitième paire jugée à 200 nuls, la
septième paire PDAC SOLIDE à 200 nuls, la huitième en comptant
HP35. Avant ce lot : 17 paires jugées à 200 nuls, 7 SOLIDES
(6 PDAC + HP35). Après : 18 paires jugées, 8 SOLIDES (7 PDAC +
HP35).

**Registre — les deux conventions, nommées explicitement.**
Deux conventions de dénominateur coexistent dans le projet ; les
deux lectures sont consignées ici pour qu'aucune ne soit lue
seule, et le parent tranche à la fusion (le registre appartient
au coordinateur/parent, §8.99.4 — il n'est pas mis à jour dans
ce chantier).

- **Convention du protocole gelé §5** (dénominateur PDAC =
  nombre de paires PDAC jugées à 200 nuls ; lectures PDAC
  seules et avec HP35 ; LOO = retirer une paire SOLIDE) :
  A2-distrib **7/17 PDAC, 8/18 avec HP35** ; LOO **6/16 PDAC,
  7/17 avec HP35**. C'est la lecture publiée par
  `extraction_8110.json` (`a2_lecture`).
- **Convention §8.101.7 telle qu'appliquée au §8.105**
  (dénominateur = nombre total de paires jugées à 200 nuls ;
  au §8.105 : 6/17 PDAC, 7/17 avec HP35) : A2-distrib **7/18
  PDAC, 8/18 avec HP35** ; LOO **6/16 PDAC, 7/17 avec HP35**.

Les deux conventions ne diffèrent que par le dénominateur de la
lecture PDAC (17 paires PDAC jugées contre 18 paires jugées au
total) ; le numérateur (7 SOLIDES PDAC, 8 avec HP35), la lecture
avec HP35 (8/18) et le LOO (6/16 PDAC, 7/17 avec HP35) sont
identiques dans les deux. La tranche entre 7/17 et 7/18
appartient au parent à la fusion.

**Ce qui ne change pas.** A2 classique : ce lot ne le touche
pas — le nul graine 42 de GSE310252 a déjà été couru au §8.109
(maxsep 0,1630, écart réel−s42 +0,2461 > 0,07, déjà compté) ;
**A2 classique reste 13/18, inchangé**. C3 reste levée (§8.71)
— ce lot ne la re-teste pas, il ne la touche pas. Les trois
blocs de co-expression (estomac/mucus, immunitaire, réparation
ADN), l'effet PRMT5 qui suit MTAP et non CDKN2A, et les
résultats cliniques rapportés ailleurs (daraxonrasib,
vopimetostat + daraxonrasib) sont inchangés. Le §8.109 reste
publié tel quel : son verdict SOLIDE à 10 nuls était correct
contre 10 nuls, et il est confirmé — pas dépassé — par la
consolidation à 200 nuls.

## 8.110.8 — Limites et dettes

- **Un nul au-dessus du réel.** s12151 (0,5497) dépasse le réel
  de 0,1406 ; rang 200/201. La règle gelée passe, mais la queue
  haute de la distribution des permutations contient des
  séparations supérieures à celle de l'ordre réel — nommé tel
  quel, pas lissé.
- **SOLIDE de cinq nuls sur la seconde branche.** 195/200
  contre 190/200 exigés ; le 6e nul (s12159) est à 0,0029
  au-dessus du plancher. Le verdict décrit la position du réel
  dans cette distribution précise de 200 nuls, pas dans une
  distribution idéale. Un lot de 200 autres nuls donnerait un
  % voisin, pas identique — limite d'échantillonnage du p95 et
  du % à 200 tirages, nommée au §8.53 et au §8.98.7.
- **MC : 25/200 nuls au-dessus ou au niveau du réel.** MC réel
  0,3611, médiane des nuls 0,3331, p95 0,4488 : le MC ne
  sépare pas sur cette paire (§8.35). Il n'est pas le score de
  verdict, mais sa divergence avec `maxsep` fait partie du
  constat.
- **L7b FRAGILE et falsification non significative pendant que
  `maxsep` est SOLIDE.** L7b FRAGILE (mode `light`),
  falsification Δ vs nul 0,177498, significative `false`. Ces
  lectures ne portent pas sur le même objet que la règle gelée
  §8.93 §4 ; elles sont rapportées, pas résolues ici.
- **Consolidation stratifiée non faite pour cette paire.** Les
  200 nuls sont des permutations de lignes entières sans
  stratification ; le nul stratifié du §8.106 n'a pas été
  appliqué à GSE310252. Ce qui manque est nommé : la question
  « le signal survit-il au nul stratifié » reste ouverte pour
  cette paire comme pour les autres.
- **Limites de cohorte du §8.109, inchangées.** Valeurs log2 de
  TPM corrigés RIN (`removeBatchEffect`, limma), référence
  Ensembl GRCh37 v75, prises telles que déposées sans
  re-transformation : une partie du signal ou de son absence
  pourrait tenir à cette nature — non testé ici. Traitement
  néoadjuvant et chirurgie immédiate mélangés, sans
  caractéristique NAT par échantillon dans le dépôt : aucun
  sous-groupe n'a été construit. Indépendance au standard du
  projet (centre, biobanque, dates, absence de déclaration),
  non prouvée patient par patient ; recouvrement possible avec
  E-MTAB-6830 (Amsterdam, cohorte non tenue) nommé au §8.109.
  Un flux sur douze porte le nom MUCL3 (ex-DPCR1) via mapping
  HGNC symbole → ENSG, vérifié en direct — nommé partout,
  jamais caché.
- **Nuls GitHub : CSV non détenus localement.** Les 180 nuls
  des graines 12001–12180 ont été construits sur le coureur
  GitHub avec le builder gelé (même graine → même fichier, le
  builder est déterministe) et leurs `master_results.json`
  sont détenus localement (180/180, 0 corrompu) ; les CSV
  nuls eux-mêmes ne sont pas sur le disque local. Leur
  identité repose sur le builder gelé + la formule des graines
  + les vérifications SHA du workflow (v6.2, CSV réel,
  builder), pas sur une comparaison bit-à-bit locale — à la
  différence des 10 nuls locaux, dont les SHAs sont dans
  `nulls_8110_local_sha256.json`. Même limite qu'au §8.98,
  §8.101 et §8.105.
- **Heures du run GitHub.** Le run 47453560189 (18/18 jobs
  `success`) est daté du 4 déc. au soir EST, environ
  19h19–20h15 selon le parent ; les heures exactes ne sont pas
  consignées dans les fichiers tenus ici.
- **Dénominateur A2-distrib.** Voir §8.110.7 : 7/17 (protocole
  §5) contre 7/18 (convention §8.101.7 appliquée au §8.105).
  Tranche au parent à la fusion.
- **Le §8.109 reste publié tel quel.** Son verdict SOLIDE à 10
  nuls n'est pas réécrit : il était correct contre 10 nuls, et
  la consolidation à 200 nuls le confirme.

## 8.110.9 — Provenance

- Source des données (reprise du §8.109) : NCBI GEO **GSE310252**,
  « Transcriptome-based classification of resected pancreatic
  ductal adenocarcinoma enhances prognostic modelling accuracy
  of overall survival following adjuvant treatment »,
  Lansbergen MF, Lanting VR, Manoukian P et coll., *Int J
  Cancer* 2026, PMID 42041032
  (https://pubmed.ncbi.nlm.nih.gov/42041032/) ; cohorte Dutch
  Pancreas Parel / Amsterdam UMC, 118 tumeurs PDAC primaires
  réséquées fresh-frozen, cellularité > 30 %, 461 collectés →
  118 séquencés, plateforme GPL24676 (Illumina NovaSeq 6000).
  Série : https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE310252
  Matrice déposée `GSE310252_matrix2log_20251117.txt.gz`
  (19 711 328 o, SHA-256
  `d902a680aa7b6e2e26d0f477e6c457263e11797421cc5ac6c700afb75f80159c`,
  33 129 ENSG × 118 échantillons, 0 NaN) :
  https://ftp.ncbi.nlm.nih.gov/geo/series/GSE310nnn/GSE310252/suppl/GSE310252_matrix2log_20251117.txt.gz
  Nature des valeurs : TPM isofox (Hartwig), corrigés RIN par
  `removeBatchEffect` (limma), log2, Ensembl GRCh37 v75 —
  mesures instrumentales déposées, aucune transformation
  ajoutée par ce projet (voir `PROVENANCE_8109.md`, SHA-256
  `17bf209c541e894290606658a5d6489ad2402267423290e22fdbeb4cf7832b3a`,
  et `section_8.109_gse310252.md`, SHA-256
  `c97ee076347a4312b04a03fac3ec770a32a659968cde76aad1f0ccf2c4d8acec`).
- Protocole gelé : `PROTOCOL_8110_gse310252_200nulls.md`
  (16 052 o, SHA-256
  `46bdc2b37e8de88d768e842f40ffde6a3b81edf99b6057dcc37de7c175dfd46a`),
  gelé 4 déc. 2026 18h30 EST avant toute construction et tout
  run ; go de Zackary « Lance les deux lots, publie tout
  ensemble » (4 déc. 18h29 EST).
- Pipeline : `universal_v6.2.0_cohen.py`, SHA-256
  `f07567c48a5625060c6c4dd7dbed3dd2df915b5c24c91ed6e8a4b735e5ec3abf`,
  vérifié avant (23h31:05Z) et après le lot local, jamais
  modifié.
- CSV réel : `pdac_8109_gse310252_fluxes.csv`, SHA-256
  `32e874537fc6de7ff3120d5882e24bed1c1e30c47bf664014ebbdc8a0e2a19ed`,
  118 lignes × 13 colonnes (colonne `step` 0..117, rang humain
  d'ordre KRAS croissant, puis 12 flux v4 : PGC, REG4, CLDN18,
  MUC17, MUCL3, CR2, KRT20, MUC2, GSTM1, CEACAM5, CLCA1,
  MUC16). Le réel n'a pas été re-couru ici : le run
  `results_fast_v62_8109_gse310252` est le même qu'au §8.109.
- Builder : `nulls_lot_next/scripts/build_null_894.py`, SHA-256
  `298a7791b3c91cd4f9f4d49a077d0ffc5ed686fa43124be3168b2195fa3ce683`
  (`--control step`) ; non-régression s9711 octet à octet
  réussie en phase A. Construction locale :
  `build_nulls_8110.sh` (SHA
  `cf84d2029150133a5f5e14cf3fc55513134093f84a3757f8d833fc49183a379d`),
  SHAs des 10 CSV locaux dans `nulls_8110_local_sha256.json`
  (SHA `966579b3178e3ed4cb6f83097711daa9950930bc70d165c52e646618a8c62cf5`).
- Piste locale : `run_lot_parallel2.sh` (non modifié),
  `tasks_8110.txt` (SHA `4751b665…`), `logs_8110/` (10 logs +
  résumé `summary_20261204T233105Z.log`), unité systemd
  `v62-lot-8110`, hook `watch_8110.sh` / `watch_8110.log`
  (23h31:13Z 0/10 ; 23h46:40Z 2/10 ; 00h02:09Z 6/10 ;
  00h17:22Z 10/10 TERMINÉE), marqueur `LOT_8110_DONE` (10/10,
  2026-12-05T00:17:22Z, V6_SHA_OK).
- Piste GitHub : workflow
  `pipeline-nulls-lot-8110-consolidation.yml` (SHA-256
  `32af1390bab73d6f72f0d4386684db837e06dd9cb37c9c84bd51956f2fcec16c`),
  matrice `pair: [gse310252]` × `block: [0..17]` ; run ID
  **47453560189**, 4 déc. 2026 au soir EST (environ 19h19–20h15
  selon le parent, heures exactes non consignées ici),
  **18/18 jobs `success`** ; artefacts
  `nulls-8110-gse310252-s12001-s12010` … `s12171-s12180` (18,
  `master_results.json.gz` seulement, rétention 7 jours) ;
  18 artefacts téléchargés par le parent (`unzip -t` 18/18 OK,
  `gzip -t` 180/180 OK, 0 corrompu) ; décompressés dans
  `results_fast_gha_8110_gse310252_nul_s<graine>/` (180/180
  `master_results.json`).
- Anciens nuls §8.109 : dossiers
  `results_fast_v62_8109_gse310252_nul_s9711` … `s9720`
  (10/10) ; réel : `results_fast_v62_8109_gse310252` (même run
  qu'au §8.109, non re-couru).
- Agrégation : `extract_8110.py` (12 344 o, SHA-256
  `67c56d270507d37fe00ca9989f79f8c49809f21eb1d49a174eb33820da4a910d`) ;
  sortie `extraction_8110.json` (16 951 o, SHA-256
  `1a8e5865a2ada6348cbda32a19c8fad0f3ea4fd002c4c78940b480a3d9dd8cfa`) ;
  contre-vérification indépendante
  `verify_8110_independent.py` (5 180 o, SHA-256
  `c2720df9cbcb51884896e25468f05c29867deb2fa3f4eb5f67b0242410636c6c`) :
  201/201 `maxsep`, écart maximal 0,0 ; table
  `nulls_8110_gse310252_table.csv` (20 824 o, SHA-256
  `bf22c84ec22eb11c43642b2ba5d2c2f984651c10857c5220405bb4fcbf69bc95`,
  202 lignes).
- Tests directs : valeurs KRAS log2 relues depuis la matrice
  déposée `GSE310252_matrix2log_20251117.txt.gz`
  (ENSG00000133703), Spearman `pandas`, 118 valeurs, ordre
  croissant = ordre du CSV ; ρ identiques bit à bit à
  `extraction_8109.json` (SHA-256
  `d5dd6b72f577cc8f9263157778dcbf4c7e573aab18d1e03959a94b89576c36f1`).
- Nature des lignes : chaque ligne du CSV réel est une tumeur
  PDAC primaire réséquée (1 mesure RNA-seq par échantillon
  déposé) ; chaque colonne de flux est une mesure
  instrumentale d'expression (log2 TPM corrigés RIN, déposés) ;
  `step` est un rang humain (0..117, ordre KRAS croissant),
  pas une mesure ; les nuls sont des permutations de lignes
  entières du même CSV (mêmes valeurs en multiset, ordre
  détruit, `step` inchangé) — des nuls de permutation, pas des
  réplications indépendantes : le verdict mesure la position
  du réel dans cette distribution précise de 200 permutations.
  Aucune valeur inventée, imputée ou mise à l'échelle.
- Ce qui manque : consolidation stratifiée (§8.106) non faite
  pour cette paire ; CSV des 180 nuls GitHub non détenus
  localement ; caractéristique NAT par échantillon (absente du
  dépôt) ; fichiers bruts RNA-seq (non déposés par les
  auteurs) ; tranche du dénominateur A2-distrib au parent ;
  mise à jour du registre (parent/coordinateur).
- Cette section : `section_8.110_consolidation_gse310252_200nuls.md`
  (SHA à noter dans le rapport du chantier) ; provenance :
  `PROVENANCE_8110.md` (SHA à noter dans le rapport du
  chantier). Aucun push GitHub, aucun déclenchement de
  workflow, aucune fusion dans le livre blanc, aucun PDF,
  aucune Release dans ce chantier — fusion, PDF, poussée et
  Release par le parent après ce rapport. Dépôts
  `tlogNext-pdac-phase2`, `universal-log-research` et Kaggle
  jamais touchés.

— Fin de la §8.110. —
