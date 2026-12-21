### 8.125 Rotations CLDN18+REG4 sur les 6 paires NON : 10 SOLIDE / 2 NON sur 12 rotations jugées (20 décembre 2026)

#### Verdict d'abord

En langage simple : cinq des six cohortes qui ne montraient aucun pas quand on
les rangeait par KRAS montrent un pas net quand on les range par CLDN18 ou par
REG4. Leur « non » disait donc « l'ordre KRAS ne porte pas de pas ici », pas
« il n'y a pas de structure ici ». Une seule cohorte reste sans pas sous les
trois loupes : les organoïdes GDC (44 échantillons). La rotation GSE62452 sous
CLDN18, d'abord bloquée à 185/200 nuls par deux annulations GitHub, est
maintenant complète : elle est SOLIDE elle aussi.

**Chiffres.** Sur les 12 rotations complètes (200 nuls chacune) : **10 SOLIDE,
0 FRAGILE, 2 NON**. Sous CLDN18 (bras primaire) : GSE71729 SOLIDE (réel
0,6246, 200/200 nuls sous le plancher, rang 201/201), GSE62452 SOLIDE (0,5094,
200/200, 201/201), GSE21501 SOLIDE (0,6980, 200/200, 201/201), GSE194249
SOLIDE (0,3817, 198/200, 201/201), GSE205154 SOLIDE (0,2865, 199/200,
201/201), GDC_ORGANOID NON (0,2628, 76/200, rang 187/201). Sous REG4 (bras
couple apparié) : les mêmes cinq paires SOLIDE, GDC_ORGANOID NON (0,2630,
81/200, rang 179/201). Lecture gelée appliquée : les NON de GSE71729,
GSE62452, GSE21501, GSE194249 et GSE205154 étaient des propriétés de la loupe
KRAS ; le NON de GDC_ORGANOID est robuste aux loupes CLDN18 et REG4 testées.
Le registre ordinaire reste inchangé (8/21 après §8.126 ; 8/20 au gel de ce
protocole) : les rotations portent sur des paires existantes et ne créent pas
de paire.

Ce que ça veut dire : le verdict NON d'une paire n'est pas un verdict sur la
cohorte seule — c'est un verdict sur le couple (cohorte, ordre). Ce que ça ne
veut pas dire : que ces cohortes « répondent » à quoi que ce soit, ni que le
pas CLDN18 prédit une réponse au traitement (§8.112 a répondu non à cette
question sur PRINCE, et elle n'est pas retestée ici), ni qu'un mécanisme est
démontré. Le pipeline mesure une structure d'ordre, pas un mécanisme.

#### Guide de lecture

Cette section répond à une seule question, gelée avant les runs : les six
paires NON du registre le restent-elles quand on change la loupe (le flux qui
range les échantillons) ? On lit d'abord le tableau des verdicts (§8.125.3),
puis paire par paire (§8.125.4) : pour chaque paire, ce qui a été fait, le
chiffre, un exemple nommé, ce que ça veut dire et ne veut pas dire. La batterie
complète de chaque rotation (seuils sur tous les flux, F1/F2 avant/après,
Delta, L7b, falsification, bruit) est en §8.125.5, les compagnons directs
(corrélations de rang) en §8.125.6, les limites en §8.125.7, la provenance en
§8.125.8. La rotation r1 (GSE62452 sous CLDN18) a été complétée par
l'addendum gelé du 20 décembre 2026 : ses 15 nuls manquants ont été produits
en local et sur GitHub en blocs de 5, avec concordance bit à bit ; les scores
GitHub entrent dans la fusion.

#### Glossaire

- **Loupe / contrôle** : le flux dont les valeurs rangent les échantillons
  (ici CLDN18 ou REG4 ; KRAS dans les verdicts d'origine). Le contrôle n'est
  jamais analysé lui-même.
- **Flux analysé** : un gène mesuré dont on suit le comportement le long de
  l'ordre imposé par la loupe. Cible : PGC, sur les 12 rotations.
- **Réel** : le run du pipeline sur les données telles quelles.
- **Nul** : un run témoin où les lignes des flux analysés sont permutées
  (mélangées) pendant que la loupe reste en place. 200 nuls par rotation.
- **maxsep** : le score principal — la meilleure séparation avant/après un
  seuil le long de l'ordre. Plus il est grand, plus le pas est marqué.
- **Plancher 0,07** : un nul est « sous le plancher » si son maxsep est au
  moins 0,07 sous celui du réel.
- **SOLIDE / FRAGILE / NON** (règle §8.93 §4) : SOLIDE si le réel dépasse le
  95e percentile des nuls ET qu'au moins 95 % des nuls sont sous le plancher ;
  FRAGILE si le réel dépasse la médiane sans atteindre le p95, ou 50–95 %
  sous le plancher ; NON si le réel est sous la médiane ou moins de 50 % sous
  le plancher.
- **MC** : score secondaire (Monte Carlo), jamais utilisé seul.
- **Seuil** : la position le long de l'ordre où le pas est le plus marqué,
  en % des échantillons et en valeur brute du contrôle. **Cascade F1/F2** :
  cinq positions (T−2 à T+2) qui décrivent la forme du pas (vitesse F1,
  courbure F2). **Delta** : tension interne du pipeline (non élucidée,
  §8.103). **L7b** : diagnostic de robustesse interne (verdict fermé non
  informatif, 13 nov.). **Falsification** : test interne contre un nul
  propre au run — diagnostic, ne renverse pas le verdict de permutation
  (leçon §8.31).
- **Δρ** : corrélation de rang (Spearman) médiane des flux analysés contre
  la loupe — compagnon direct, ne décide pas.

#### 8.125.1 Question et construction

Question gelée (protocole `PROTOCOL_8125_rotations_non.md`, SHA-256
`8bc4816c…acca`, gelé le 19 décembre 2026 sur le mot de Zackary « Fait les 3 »,
aucun run lancé avant le gel) : les verdicts NON sont-ils une propriété de la
loupe KRAS ? §8.122 avait montré que la fragilité des 2 paires FRAGILES est
largement une propriété de la loupe KRAS ; §8.123, que les paires SOLIDES
tiennent sous CLDN18 et REG4. Les 6 paires NON n'avaient jamais été regardées
sous une autre loupe que KRAS.

Construction (mécanique §8.122/§8.123 répliquée) : pour chaque paire et chaque
loupe, un CSV de rotation place le contrôle en colonne 0, trie les lignes par
le contrôle croissant (tri stable), garde les autres flux dans l'ordre
d'origine. Aucune valeur recalculée, imputée ni mise à l'échelle. Cible PGC
sur les 12 rotations (PGC présent dans les 6 jeux, aucun repli). Sources :
les CSV de flux du registre 200 nuls (§8.98, §8.117 pour GSE205154), SHA
vérifiés par le constructeur. Égalités de valeurs du contrôle (tri stable,
limite nommée) : CLDN18 — GSE71729 3 valeurs (6 lignes), GSE21501 1 (2
lignes) ; REG4 — GSE71729 3 (6), GSE21501 4 (8), GSE194249 1 (4), GSE205154 1
(2). Jeux de flux d'époques différentes, nommés pas corrigés : 12 flux avec
DPCR1 (r0–r2, r6–r8), 12 avec MUCL3 (r3, r5, r9, r11), 11 sans DPCR1 ni
MUCL3 (r4, r10, GSE194249).

Runs : 12 réels locaux + 200 nuls par rotation (builder 894, graines gelées
23001+r·200 à 23200+r·200 ; 195 par rotation sur GitHub Actions, 5 ancres
locales). Volume gelé : 2 412 runs. Porte d'équivalence passée (SHA du nul
r0 graine 23001 identique au SHA local gelé `7cab9000…a34`).

**Incident nommé — un bloc de 15 nuls d'abord manquant, puis complété.** Le
run GitHub 50515535693 s'est terminé avec 156 jobs en succès sur 157 ; le job
`nulls-a (1, 7)` a été annulé par le `timeout-minutes: 180` du workflow après
exactement 3 h (essai 1 : 19 déc. 19:13:32Z → 22:13:47Z). Relancé sur le go de
Zackary du 20 déc. 07:49 EST, il a été annulé une deuxième fois au même
timeout (essai 2 : 20 déc. 12:50:09Z → 15:50Z, durée affichée 3 h 0 min 14 s).
Son artefact `nulls-8125-r1-b7` (graines 23311–23325, rotation r1) n'existait
donc pas ; 155 artefacts ont été téléchargés et inventoriés
(`artefacts_8125_sha.json`), et l'état intermédiaire comptait 2 397 scores.

Complétion par addendum gelé (`PROTOCOL_8125_addendum_r1_blocs.md`, SHA-256
`d39d581a…a883`, décision de Zackary du 20 déc. 11:53 EST : les deux voies).
Voie locale : les 15 nuls produits sur la machine locale, journal
`lot_8125_r1b7.log` 16:53:59Z → 17:19:10Z. Voie GitHub : run 50653492464 en
succès (porte 2 min 9 s ; blocs b7a 13 min 14 s, b7b 13 min 38 s, b7c 9 min
24 s), artefacts `nulls-8125-r1-b7a/b/c` inventoriés dans
`artefacts_8125_r1b7_sha.json`. Concordance : les 15 scores GitHub égalent les
15 scores locaux bit à bit, en maxsep et en MC (écart absolu maximal 0,0 ;
`concordance_8125_r1b7.json`). Selon la règle gelée de l'addendum, les scores
GitHub entrent dans la fusion et les scores locaux servent de preuve. Le lot
final compte 2 412 scores (12 réels + 2 400 nuls).

#### 8.125.2 Ce qui a été fait

1. Extraction GitHub en flux depuis les 155 zips initiaux (2 325 scores),
   identité de chaque run vérifiée (contrôle, cible PGC, n) :
   `extraction_8125_github.json` (état initial sauvegardé dans
   `extraction_8125_github_2385.json` : 2 325 scores GitHub, 2 385 nuls au
   total avec les ancres locales).
2. Complétion r1-b7 : extraction des 15 scores GitHub du run 50653492464 avec
   la même fonction (`extraction_8125_github_r1b7.json`), concordance locale
   bit à bit, puis fusion dans `extraction_8125_github.json` — 2 340 scores
   GitHub au final (195 × 12 ; + 60 ancres locales = 2 400 nuls).
3. Extraction locale de l'ancre (72 scores : 12 réels batterie complète + 60
   nuls), identité vérifiée de même ; les 15 dossiers locaux r1-b7 servent à
   la concordance, pas à la fusion.
4. Fusion : phase `final` de `extract_8125.py` → `extraction_8125.json`,
   2 412 scores avec provenance par score (source, graine, rotation).
5. Verdicts des 12 rotations selon la règle gelée. Tables :
   `table_8125_rotations.csv`, `table_8125_2400nuls.csv` (2 400 nuls) ;
   l'ancienne table à 2 385 nuls est conservée comme
   `table_8125_nuls_2385_avant_r1b7.csv`.
6. Vérification indépendante par le vérificateur gelé
   `verify_8125_independent.py` (ré-extraction complète depuis les sources
   brutes, percentile linéaire manuel) : **écart 0** sur les 2 412 scores et
   les 12 verdicts (voir §8.125.8).
7. Compagnons directs : Spearman de chaque flux analysé contre la loupe,
   Δρ médian, flux positifs — ne décident pas.

Le point de comparaison KRAS (`step`) est réutilisé tel quel (§8.98 pour cinq
paires, §8.117 pour GSE205154) ; aucun re-run KRAS.

#### 8.125.3 Tableau des verdicts

| r | paire | loupe | n | réel | médiane nuls | p95 | % sous plancher | rang | verdict | MC réel | MC ≥ réel | KRAS réutilisé (réel, rang, %) |
|---|-------|-------|---|------|--------------|-----|-----------------|------|---------|---------|-----------|----------------------------------|
| 0 | GSE71729 | CLDN18 | 145 | 0,6246 | 0,1893 | 0,2658 | 100,0 % (200/200) | 201/201 | **SOLIDE** | 0,3912 | 14/200 | 0,2593, 183/201, 45,5 % NON |
| 1 | GSE62452 | CLDN18 | 69 | 0,5094 | 0,2417 | 0,3228 | 100,0 % (200/200) | 201/201 | **SOLIDE** | 0,3745 | 3/200 | 0,3100, 176/201, 48,5 % NON |
| 2 | GSE21501 | CLDN18 | 132 | 0,6980 | 0,1919 | 0,2629 | 100,0 % (200/200) | 201/201 | **SOLIDE** | 0,4022 | 11/200 | 0,2121, 124/201, 3,0 % NON |
| 3 | GDC_ORGANOID | CLDN18 | 44 | 0,2628 | 0,2027 | 0,2798 | 38,0 % (76/200) | 187/201 | **NON** | 0,3895 | 21/200 | 0,2542, 171/201, 24,0 % NON |
| 4 | GSE194249 | CLDN18 | 84 | 0,3817 | 0,2240 | 0,2793 | 99,0 % (198/200) | 201/201 | **SOLIDE** | 0,3571 | 4/200 | 0,2306, 111/201, 0,5 % NON |
| 5 | GSE205154 | CLDN18 | 218 | 0,2865 | 0,1619 | 0,2064 | 99,5 % (199/200) | 201/201 | **SOLIDE** | 0,3449 | 21/200 | 0,2123, 189/201, 19,5 % NON |
| 6 | GSE71729 | REG4 | 145 | 0,5319 | 0,1937 | 0,2705 | 100,0 % (200/200) | 201/201 | **SOLIDE** | 0,3764 | 12/200 | idem r0 |
| 7 | GSE62452 | REG4 | 69 | 0,4254 | 0,2426 | 0,3457 | 97,5 % (195/200) | 201/201 | **SOLIDE** | 0,3594 | 9/200 | idem r1 |
| 8 | GSE21501 | REG4 | 132 | 0,6683 | 0,1979 | 0,2796 | 100,0 % (200/200) | 201/201 | **SOLIDE** | 0,3974 | 14/200 | idem r2 |
| 9 | GDC_ORGANOID | REG4 | 44 | 0,2630 | 0,2038 | 0,2797 | 40,5 % (81/200) | 179/201 | **NON** | 0,3912 | 15/200 | idem r3 |
| 10 | GSE194249 | REG4 | 84 | 0,3476 | 0,2230 | 0,2725 | 96,5 % (193/200) | 201/201 | **SOLIDE** | 0,3504 | 3/200 | idem r4 |
| 11 | GSE205154 | REG4 | 218 | 0,3307 | 0,1661 | 0,2207 | 99,5 % (199/200) | 201/201 | **SOLIDE** | 0,3500 | 19/200 | idem r5 |

Lecture gelée : cinq paires sur six basculent NON→SOLIDE sous les deux
loupes. GDC_ORGANOID reste NON sous CLDN18 et REG4. Aucun FRAGILE. Les écarts
réel−médiane des SOLIDE vont de +0,125 (r5, r10) à +0,506 (r2) ; r1 est à
+0,268. Les deux NON sont à +0,060 (r3) et +0,059 (r9), avec un réel sous le
p95 (−0,017 dans les deux cas) — le NON de GDC_ORGANOID n'est pas un échec de
rang (187/201 et 179/201 : le réel dépasse la plupart des nuls) mais un échec
de plancher : moins de 50 % des nuls sont à 0,07 sous le réel. Le MC
secondaire ne sépare pas mieux : les MC ≥ réel vont de 3/200 (r1, r10) à
21/200 (r3, r5) sans suivre les verdicts — discordances nommées en §8.125.5.

#### 8.125.4 Paire par paire

**GSE71729 (n=145, microarray Agilent, Moffitt 2015) — NON→SOLIDE sous les
deux loupes.** Sous KRAS : réel 0,2593, rang 183/201, 45,5 % — NON. Sous
CLDN18 (r0) : réel 0,6246 contre médiane des nuls 0,1893 et p95 0,2658 ;
200/200 nuls sous le plancher ; rang 201/201. Exemple nommé : le nul le plus
haut atteint 0,3449, encore 0,28 sous le réel. Sous REG4 (r6) : réel 0,5319,
200/200, 201/201. Ce que ça veut dire : l'ordre CLDN18 (et REG4) porte un pas
net sur cette cohorte ; l'ordre KRAS n'en portait pas. Ce que ça ne veut pas
dire : que le pas est un mécanisme — CLDN18 et REG4 appartiennent au bloc
mucus/estomac déjà mesuré (§8.51–§8.68), et ranger par un membre du bloc fait
apparaître le pas du bloc ; c'est exactement ce que la rotation teste, et la
lecture gelée le dit ainsi : propriété de la loupe. Seuil CLDN18 : 27,27 %
des échantillons (valeur brute 3,344), cascade T−2 7,2 % → T+2 89,7 %.

**GSE62452 (n=69, microarray Affymetrix) — NON→SOLIDE sous les deux
loupes.** Sous KRAS : 0,3100, 176/201, 48,5 % — NON, le plus proche du seuil
FRAGILE des six. Sous REG4 (r7) : réel 0,4254, médiane 0,2426, p95 0,3457,
195/200 sous le plancher, rang 201/201 — SOLIDE. Sous CLDN18 (r1, complétée
par l'addendum) : réel 0,5094, médiane des 200 nuls 0,2417, p95 0,3228,
200/200 sous le plancher, rang 201/201 — **SOLIDE**. Exemple nommé : le plus
haut des 15 nuls ajoutés (graine 23314) atteint 0,3659, encore 0,1435 sous le
réel ; l'ajout des 15 nuls n'a déplacé la médiane que de 0,2407 à 0,2417 et le
p95 de 0,3219 à 0,3228 — le verdict descriptif de l'état à 185 nuls devient un
verdict gelé sans changer de sens. Écarts : réel−médiane +0,2677,
réel−p95 +0,1866, réel−nul maximal +0,1435. MC secondaire : réel 0,3745,
médiane des nuls 0,3364, p95 MC 0,3513, 3/200 nuls MC ≥ réel — concordant
avec le verdict maxsep, sans le décider. Ce que ça veut dire : la paire
bascule sous REG4 et sous CLDN18 ; son NON KRAS était une propriété de la
loupe KRAS. Ce que ça ne veut pas dire : ni mécanisme, ni réponse au
traitement — le pas est mesuré sur l'ordre CLDN18, membre du bloc
mucus/estomac, et c'est exactement ce que la rotation teste. Batterie du réel
r1 : seuil 75,76 % (brut 4,3338), cascade T−2 0,0 % → T−1 19,9 % → T0 29,9 %
→ T+1 37,2 % → T+2 38,6 % (pas tardif, dans le quart haut), F1 max 0,1089,
F2 max 0,0265, Delta 1,3872, falsification interne non significative (0,2961)
— discordance nommée : SOLIDE au verdict de permutation, falsification
interne non significative, le diagnostic ne renverse pas le verdict (§8.31).
L7a up / 0,322, L7b FRAGILE, régime dominant « criticality », bruit « Scores
proxy complets indisponibles ». Compagnons : Δρ médian +0,107, le plus bas du
lot, 8 flux positifs sur 11 (MUC17 +0,674, DPCR1 +0,621, CEACAM5 +0,521,
REG4 +0,439, PGC +0,360 ; négatifs MUC16 −0,083, CR2 −0,070, MUC2 −0,036) —
le compagnon est faible mais positif, le pas seuillé est net. Seuil REG4 :
81,82 % (brut 3,04968) — les deux loupes placent le pas dans le quart haut de
la cohorte.

**GSE21501 (n=132, microarray Agilent GPL4133) — NON→SOLIDE, le basculement
le plus fort.** Sous KRAS : 0,2121, rang 124/201, 3,0 % — le NON le plus
franc des six (le réel KRAS était au milieu des nuls). Sous CLDN18 (r2) :
réel 0,6980, médiane 0,1919, écart réel−médiane +0,5061, le plus grand des
12 rotations ; 200/200, 201/201. Sous REG4 (r8) : 0,6683, +0,4704, 200/200.
Exemple nommé : sous KRAS, 194 nuls sur 200 étaient à moins de 0,07 du réel ;
sous CLDN18, aucun. Ce que ça veut dire : sur cette cohorte, l'ordre KRAS ne
portait pratiquement rien et l'ordre CLDN18 porte le pas le plus marqué du
lot. Ce que ça ne veut pas dire : que KRAS est « faux » — KRAS et CLDN18
rangent différemment (Δρ médian des flux contre CLDN18 : +0,314 ; REG4
+0,705, le plus haut compagnon du lot) ; deux loupes, deux questions.
Seuils : CLDN18 13,43 % (brut 2,819), REG4 16,42 % (brut 3,8375) — pas bas
dans la cohorte, cohérents entre loupes.

**GDC_ORGANOID (n=44, RNA-seq organoïdes GDC) — NON robuste aux loupes.**
Sous KRAS : 0,2542, 171/201, 24,0 %. Sous CLDN18 (r3) : réel 0,2628, médiane
0,2027, p95 0,2798 — le réel dépasse la médiane (+0,0601) mais reste sous le
p95 (−0,0170) et seuls 76/200 nuls (38,0 %) sont sous le plancher : NON par
la condition <50 %. Sous REG4 (r9) : 0,2630, 81/200 (40,5 %), rang 179/201 :
NON de même. Exemple nommé : les réels des trois loupes se tiennent en 0,01
(0,2542 / 0,2628 / 0,2630) — changer de loupe ne déplace presque pas le réel,
alors que sur GSE21501 il passe de 0,2121 à 0,6980. Ce que ça veut dire : sur
ces organoïdes, aucune des trois loupes testées ne porte de pas au sens du
plancher ; le NON est une propriété de la cohorte sous ces loupes, pas de la
loupe KRAS seule. Ce que ça ne veut pas dire : qu'il n'y a « rien » dans ces
données — le réel dépasse 186 nuls sur 200 sous CLDN18 ; c'est l'écart de
0,07 qui n'est pas atteint, et n=44 est le plus petit effectif du lot (les
nuls y sont plus dispersés : 0,111–0,344). Limite nommée au gel : les
organoïdes n'ont pas de micro-environnement tumoral ; un NON robuste y est
compatible avec une structure portée par le stroma, sans le prouver.
Compagnon : Δρ médian +0,272 (CLDN18) et +0,338 (REG4), 8–9 flux positifs
sur 11 — les corrélations de rang existent, le pas seuillé non. Les deux
mesures ne disent pas la même chose, et c'est le verdict de permutation qui
juge.

**GSE194249 (n=84, RNA-seq organoïdes FPKM, 11 flux) — NON→SOLIDE.** Sous
KRAS : 0,2306, rang 111/201, 0,5 % — le réel KRAS était sous la médiane des
nuls. Sous CLDN18 (r4) : réel 0,3817, médiane 0,2240, 198/200, 201/201.
Sous REG4 (r10) : 0,3476, 193/200, 201/201. Exemple nommé : c'est la paire
dont le verdict KRAS était le plus bas (rang 111/201) ; sous CLDN18 elle
passe à 201/201. Ce que ça veut dire : même en organoïdes (pas de stroma),
l'ordre CLDN18/REG4 porte un pas que l'ordre KRAS ne portait pas — le
contraste avec GDC_ORGANOID (NON robuste) montre que « organoïde » seul
n'explique pas le NON de GDC. Ce que ça ne veut pas dire : que les deux
cohortes d'organoïdes sont comparables en tout (11 flux contre 12, FPKM
contre comptages GDC, n=84 contre 44) — différences nommées, pas corrigées.
Seuils : CLDN18 26,83 % (brut 92,63), REG4 82,93 % (brut 9,06) — positions
très différentes : les deux loupes ne placent pas le pas au même endroit,
information de chaîne, aucun consensus exigé.

**GSE205154 (n=218, capture exome xGEN OHSU/Tempus) — NON→SOLIDE, question
capture-vs-cohorte toujours ouverte.** Sous KRAS : 0,2123, 189/201, 19,5 % —
NON, confirmé NON-stratifié sur le devenir métastatique en §8.120 (30/200).
Sous CLDN18 (r5) : réel 0,2865, médiane 0,1619, p95 0,2064, 199/200,
201/201. Sous REG4 (r11) : 0,3307, 199/200, 201/201. Exemple nommé : l'écart
réel−p95 est le plus petit des SOLIDE CLDN18 (+0,0801) mais le réel dépasse
le nul maximum (0,2192) — le verdict tient par le rang et le plancher, pas
par un écart énorme. Ce que ça veut dire : l'ordre CLDN18 porte un pas sur
cette cohorte malgré la capture exome ; le NON KRAS n'était pas un effet de
la sélection sur le devenir (§8.120 l'avait déjà écarté) ni, désormais, une
absence de structure sous toute loupe. Ce que ça ne veut pas dire : la
question gelée « capture contre cohorte » (§8.120) reste non tranchée —
§8.125 dit seulement que l'ordre CLDN18 y porte un pas, comme le protocole
l'avait écrit d'avance. Seuils : CLDN18 21,05 % (brut 110,48), REG4 90,35 %
(brut 566,16) ; cascades des deux loupes saturées en haut (T+1/T+2 à
100 %) — le pas REG4 est en tout début de distribution des valeurs brutes
hautes, lecture de chaîne nommée, pas un désaccord.

#### 8.125.5 Batterie complète par rotation (diagnostics internes — ne renversent pas les verdicts)

Question : les diagnostics internes du pipeline racontent-ils la même histoire
que le verdict de permutation ? Ce qui a été fait : extraction, pour chaque
réel, du seuil maxsep, de la cascade F1/F2 (cinq positions T−2 à T+2), des
phases F1/F2 avant/après seuil par flux, des signes de dérivées, de Delta, de
la falsification interne, de L7a/L7b et du diagnostic de bruit — quand le JSON
les porte. Exemple nommé : sur r5 (GSE205154, CLDN18), la cascade monte de
30,0 % (T−2) à 91,8 % (T−1) puis 98,8 % (T0) et 100 % (T+1/T+2) : le pas est
tardif et raide, cohérent avec un seuil à 21,05 % suivi d'un plateau haut.
Sur r3 (GDC_ORGANOID, CLDN18), la cascade est déjà à 72,5 % en T−2 et le
seuil à 59,09 % : pas de transition nette, cohérent avec le NON.

| r | seuil % (brut) | cascade T−2/T−1/T0/T+1/T+2 (%) | F1 max | F2 max | Delta | falsification signif. | L7a (dir./conf.) | L7b | régime dominant | bruit |
|---|----------------|--------------------------------|--------|--------|-------|------------------------|------------------|-----|-----------------|-------|
| 0 | 27,27 (3,344) | 7,2 / 43,9 / 60,8 / 89,7 / 89,7 | 0,6315 | 0,4722 | 2,1052 | oui (0,5363) | up / 0,421 | FRAGILE | criticality | Proxy de variance modéré |
| 1 | 75,76 (4,3338) | 0,0 / 19,9 / 29,9 / 37,2 / 38,6 | 0,1089 | 0,0265 | 1,3872 | non (0,2961) | up / 0,322 | FRAGILE | criticality | Scores proxy complets indisponibles |
| 2 | 13,43 (2,819) | 0,0 / 51,2 / 63,5 / 91,6 / 91,6 | 0,4714 | 0,2450 | 2,7885 | non (0,0998) | down / 0,179 | FRAGILE | criticality | Proxy de variance modéré |
| 3 | 59,09 (946,53) | 72,5 / 86,3 / 93,1 / 96,1 / 99,1 | 324,83 | 31,14 | 0,7929 | oui (1,8098) | down / 0,212 | FRAGILE | saturation | Scores proxy complets indisponibles |
| 4 | 26,83 (92,63) | 69,7 / 79,1 / 82,6 / 86,1 / 90,7 | 41,40 | 17,53 | 1,0033 | oui (1,0471) | down / 0,192 | FRAGILE | saturation | Scores proxy complets indisponibles |
| 5 | 21,05 (110,48) | 30,0 / 91,8 / 98,8 / 100 / 100 | 1136,92 | 625,92 | 3,3259 | oui (0,8111) | up / 0,165 | FRAGILE | divergence | Mixte |
| 6 | 86,36 (3,634) | 0,7 / 4,6 / 55,2 / 60,2 / 60,2 | 0,4856 | 0,2794 | 2,2526 | oui (0,5534) | down / 0,395 | FRAGILE | criticality | Mixte |
| 7 | 81,82 (3,04968) | 4,0 / 7,0 / 10,0 / 14,2 / 14,2 | 0,1476 | 0,0554 | 1,4381 | non (0,2826) | down / 0,151 | FRAGILE | criticality | Scores proxy complets indisponibles |
| 8 | 16,42 (3,8375) | 0,7 / 33,8 / 73,3 / 77,1 / 78,6 | 0,4216 | 0,2429 | 2,8083 | non (0,2640) | up / 0,329 | FRAGILE | criticality | Proxy de variance modéré |
| 9 | 54,55 (35,98) | 58,9 / 67,9 / 72,5 / 79,4 / 95,4 | 183,56 | 34,81 | 0,8477 | oui (1,2931) | up / 0,365 | FRAGILE | saturation | Scores proxy complets indisponibles |
| 10 | 82,93 (9,0606) | 43,1 / 49,2 / 54,3 / 58,1 / 58,1 | 33,99 | 13,39 | 1,0340 | oui (0,9039) | up / 0,352 | FRAGILE | saturation | Scores proxy complets indisponibles |
| 11 | 90,35 (566,16) | 18,3 / 88,8 / 98,4 / 100 / 100 | 640,54 | 399,74 | 3,2826 | oui (0,6776) | up / 0,391 | FRAGILE | divergence | Mixte |

Ce que ça veut dire : les cascades des SOLIDE montrent une transition
localisée (T−1 et T0 nettement séparés, T+1/T+2 saturés) ; celles des deux
NON (r3, r9) partent déjà hautes en T−2 (72,5 % et 58,9 %) sans transition
nette — la batterie interne et le verdict de permutation racontent la même
histoire sur ce lot. La cascade r1 fait exception en forme : tardive et
comprimée dans le quart haut (0,0 % → 19,9 % → 29,9 % → 37,2 % → 38,6 %,
F1 max 0,1089), mais le verdict de permutation est SOLIDE par le plancher et
le rang (200/200, 201/201). Ce que ça ne veut pas dire : les diagnostics
internes restent des diagnostics. Discordances nommées, comme l'exige la
leçon §8.31 : r3 et r9 sont NON au verdict de permutation alors que leur
falsification interne est significative (1,8098 et 1,2931) — le diagnostic
interne ne renverse pas le verdict ; r1, r2, r7, r8 sont SOLIDE avec
falsification non significative ; L7b dit FRAGILE sur les 12 rotations
(verdict L7b fermé non informatif) ; Delta va de 0,7929 (r3) à 3,3259 (r5)
sans suivre les verdicts (Delta non élucidé, §8.103) ; le régime dominant lit
« criticality » sur les microarrays SOLIDE, « saturation » sur les organoïdes
(r3, r4, r9, r10 — dont deux SOLIDE), « divergence » sur GSE205154 (r5, r11,
SOLIDE) : lecture descriptive, aucun de ces labels ne décide. Les F1/F2
maxima bruts dépendent des unités du contrôle (comptages GDC et capture :
centaines) et ne se comparent pas entre cohortes. Phases F1/F2 par flux et
signes de dérivées : extraits pour les 12 réels dans `extraction_8125.json`
(champ `par_flux`) ; sur r0 par exemple, chaque flux compte ~820 phases avant
seuil contre ~2 310 après (29 estimateurs × positions), cohérent avec un
seuil bas (27,27 %). Le MC secondaire discordant est nommé : r5 et r3 comptent
21/200 nuls MC ≥ réel, l'un SOLIDE l'autre NON — le MC ne sépare pas, comme
sur les lots antérieurs.

#### 8.125.6 Compagnons directs (ne décident pas)

Spearman de chaque flux analysé contre la loupe, sur le CSV de rotation :
Δρ médian positif sur les 12 rotations (+0,107 à +0,364), 8 à 11 flux
positifs sur 10–11. Le bloc mucus suit CLDN18 partout (REG4 +0,44 à +0,71,
MUC17 +0,30 à +0,67, DPCR1/MUCL3 +0,39 à +0,62, PGC +0,36 à +0,48) ; MUC16
est négatif sur 10 rotations sur 12 (−0,37 à +0,02) ; MUC2 et CR2 sont
proches de zéro. Exemple nommé : GDC_ORGANOID (NON) a des Δρ médians
+0,272/+0,338 et 8–9 flux positifs — des corrélations de rang réelles sans
pas seuillé au plancher. Ce que ça veut dire : le compagnon mesure une
tendance monotone, le verdict mesure un pas ; les deux peuvent diverger, et
c'est le verdict gelé qui juge. Ce que ça ne veut pas dire : Δρ ne « sauve »
pas GDC_ORGANOID et ne renforce pas les SOLIDE — il décrit.

#### 8.125.7 Limites nommées

1. **r1 complétée par addendum** : le bloc de 15 nuls a été annulé deux fois
   au timeout de 180 min (essais 1 et 2 du run 50515535693), puis produit par
   deux voies gelées le 20 déc. 2026 — locale (preuve de concordance) et
   GitHub en blocs de 5 (run 50653492464, scores entrés dans la fusion).
   Concordance bit à bit écart 0 en maxsep et en MC. Écart nommé : le
   vérificateur gelé reconnaît le nom historique `nulls-8125-r1-b7.zip` ; un
   reconditionnement de transport (`nulls-8125-r1-b7.zip`, mêmes octets .gz,
   mêmes chemins internes) a été préparé pour le lui présenter — les trois
   artefacts d'origine b7a/b/c restent les sources inventoriées.
2. **Nature des paires** : 3 microarrays + 2 cohortes d'organoïdes + 1
   capture exome. Un basculement sous CLDN18 sur microarray ne sépare pas
   « loupe » de « plateforme » sans autre test (§8.118 : nature non testée).
   Le contraste interne du lot aide sans trancher : GSE194249 (organoïdes)
   bascule, GDC_ORGANOID (organoïdes) non ; les 3 microarrays basculent.
3. **GSE205154** : capture contre cohorte toujours non tranché (§8.120) ;
   sélection sur le devenir métastatique nommée ; unicité des patients non
   démontrable.
4. **Organoïdes sans stroma** : le NON robuste de GDC_ORGANOID est compatible
   avec une structure portée par le micro-environnement, sans le prouver.
5. **Égalités microarray/FPKM** : tri stable, comptes en §8.125.1 ; à valeurs
   égales l'ordre KRAS d'origine est conservé — l'ordre de quelques lignes
   reste hérité de KRAS sur r0, r2, r6, r8, r10, r11.
6. **Comparaisons multiples descriptives** : 12 rotations, aucun claim
   FWER ; chaque rotation jugée sur sa propre preuve.
7. **Jeux de flux d'époques différentes** (DPCR1 contre MUCL3, GSE194249 à
   11 flux) : nommés, pas corrigés.
8. **Analyse, pas prédiction** : aucun de ces verdicts ne parle de réponse
   au traitement (§8.112). Le registre ordinaire est inchangé (8/21 ; 8/20 au
   gel).

#### 8.125.8 Provenance et vérification

- Protocole gelé : `PROTOCOL_8125_rotations_non.md`, SHA-256
  `8bc4816c9d3b0bf356432b71c2a3daaba3ecab821ab5458a14d7a3eb0436acca`.
  Pipeline v6.2 `f07567c4…3abf`, builder 894 `298a7791…683`, constructeur
  `build_rotations_8125.py` `521cd6cb…df4`, manifeste
  `rotations_8125_sha.json` `5660946d…736` — aucun modifié.
- Addendum gelé : `PROTOCOL_8125_addendum_r1_blocs.md`, SHA-256
  `d39d581a44ee5a3a020a664751b625b3a511ba833a746798b04c61867a35a883`
  (décision de Zackary du 20 déc. 2026, 11:53 EST).
- Runs : GitHub Actions run 50515535693 (156/157 jobs, `nulls-a (1, 7)`
  annulé au timeout 180 min aux essais 1 et 2) ; complétion GitHub run
  50653492464 (porte 2 min 9 s, b7a 13 min 14 s, b7b 13 min 38 s, b7c 9 min
  24 s) ; ancre locale 72/72 (journal `lot_8125.log`, « LOT 8125 LOCAL
  TERMINE 2026-12-20T07:01:01Z » ; 2 ECHEC quota historiques s23001/s23002
  résolus par relance reprenable, dossiers tronqués conservés en évidence) ;
  lot local r1-b7 15/15 (journal `lot_8125_r1b7.log`, 16:53:59Z →
  17:19:10Z).
- Fichiers : `artefacts_8125_sha.json` (155 artefacts initiaux),
  `artefacts_8125_r1b7_sha.json` (3 artefacts de complétion, SHA des zips et
  des 15 `master_results.json.gz`), `extraction_8125_github_r1b7.json`
  (15 scores), `concordance_8125_r1b7.json` (écart 0),
  `extraction_8125_github.json` (2 340 scores GitHub ; sauvegarde
  `extraction_8125_github_2385.json`), `extraction_8125.json` (2 412
  scores ; sauvegarde `extraction_8125_2397.json`), `resume_8125.json`
  (régénéré à 12 rotations), `table_8125_rotations.csv`,
  `table_8125_2400nuls.csv` (2 400 nuls ; ancienne table conservée comme
  `table_8125_nuls_2385_avant_r1b7.csv`), `nulls-8125-r1-b7.zip`
  (reconditionnement de transport pour le vérificateur gelé, membres .gz
  inchangés), scripts `extract_8125.py` (phases github et final, intact),
  `completer_8125_r1b7.py` (auxiliaire séparé : inventaire, extraction,
  concordance, fusion GitHub), `verify_8125_independent.py` (gelé, intact).
  Historique nommé : `finaliser_8125.py` et
  `verify_8125_independent_2397.py` ont servi l'état intermédiaire à 2 397
  scores (sauvegardes `extraction_8125_2397.json`,
  `verification_8125_2397.json`, `resume_8125_2397.json`).
- Vérification indépendante : ré-extraction des 2 412 scores depuis les
  sources brutes par le vérificateur gelé, recomptage
  médiane/p95/rang/verdicts par percentile linéaire manuel — **écart 0**,
  EXIT=0 (`verification_8125.json` : couverture GitHub 2 340, local 60,
  réels 12 ; problèmes [], écarts []).
- Sources par paire : voir `PROVENANCE_8125.md` (URL GEO/GDC, SHA des CSV
  sources, nature des lignes, égalités). Ce qui manque : rien pour les
  scores §8.125 ; la fusion dans le livre blanc, les PDF et la Release
  restent au parent.
