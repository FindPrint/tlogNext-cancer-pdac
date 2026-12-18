### 8.122 Rotation des contrôles sur les paires FRAGILES GSE181273 et GSE184585 : la structure tient sous presque tous les contrôles sur GSE184585 (5 SOLIDE, 6 FRAGILE, 1 NON sur 12 rotations), elle dépend du contrôle sur GSE181273 (1 SOLIDE, 3 FRAGILE, 8 NON) ; CLDN18 est le seul contrôle SOLIDE sur les deux paires ; registre ordinaire inchangé 8/20 (17 décembre 2026)

Go de Zackary le 16 déc. 2026 18h11 : « Rotation des
contrôles sur les FRAGILES ». Protocole gelé
`PROTOCOL_8122_rotation_fragiles.md` (SHA-256
`89115c2dff971a21565277168a63f851440e61ee8e022540603dff58c7bf02a9`,
gelé 16 déc. 2026 ~18h20 EST, avant toute construction de
CSV de rotation et tout run) ; provenance
`PROVENANCE_8122.md`. Pipeline v6.2
(`universal_v6.2.0_cohen.py`, SHA-256
`f07567c48a5625060c6c4dd7dbed3dd2df915b5c24c91ed6e8a4b735e5ec3abf`,
jamais modifié, re-vérifié après le lot), `--mode fast`.
Builder de nuls gelé `build_null_894.py` (SHA-256
`298a7791b3c91cd4f9f4d49a077d0ffc5ed686fa43124be3168b2195fa3ce683`,
`--control` obligatoire). Formulation en analyse
uniquement (« les données montrent »), jamais en
prédiction ; aucun jugement clinique. Le flux de contrôle
n'est jamais un flux analysé (règle du 21 nov., forme
dédoublonnée §8.44) ; le pipeline est aveugle à T/Tc.
Registre ordinaire **inchangé 8/20** quel que soit le
résultat (gel §2) : les rotations analysent deux paires
existantes, elles ne créent pas de paires nouvelles.

## Verdict d'abord

En langage simple : deux cohortes de tumeurs du pancréas
avaient donné un verdict « FRAGILE » quand on ordonnait les
tumeurs par l'expression de KRAS (le contrôle `step`) —
le signal de structure dépassait les données mélangées,
mais pas assez nettement pour être appelé SOLIDE. La
question gelée était : ce « FRAGILE » tient-il à la paire
de données elle-même, ou au choix du contrôle KRAS comme
règle d'ordre ? Pour y répondre, chaque flux mesuré a pris
à tour de rôle la place de règle d'ordre (12 flux ×
2 paires = 24 rotations), et chaque rotation a été jugée
contre ses propres 200 mélanges de référence.

Réponse mesurée, en deux moitiés qui ne se ressemblent
pas :

- **GSE184585 (82 tumeurs) : la structure tient sous
  presque tous les contrôles.** 5 rotations SOLIDE
  (contrôles PGC, CLDN18, MUC17, MUCL3, MUC2), 6 FRAGILE
  (REG4, CR2, KRT20, GSTM1, CEACAM5, CLCA1), 1 seule NON
  (MUC16). Sous le contrôle CLDN18, les 200 mélanges sont
  tous sous le plancher (200/200, réel 0,4725, le plus
  haut des 24 rotations). Le verdict FRAGILE sous
  contrôle KRAS (188/200) sous-estime donc la robustesse
  mesurée de cette paire : elle survit au changement de
  loupe.
- **GSE181273 (61 tumeurs) : la structure dépend du
  contrôle.** 1 seule rotation SOLIDE (CLDN18, 197/200,
  réel 0,4230 — plus haut que le réel sous contrôle KRAS,
  0,3932), 3 FRAGILE (REG4, MUC17, CLCA1), 8 NON. Sous le
  contrôle PGC, le réel (0,2142) tombe sous la médiane
  des mélanges (rang 38/201) : ordonner ces 61 tumeurs
  par PGC efface le pas que l'ordre KRAS montrait. Le
  verdict FRAGILE sous KRAS (183/200) est ici porté par
  un sous-ensemble de contrôles, pas par la paire entière.

**CLDN18 est le seul contrôle SOLIDE sur les deux
paires.** C'est le flux qui porte le pas dans les deux
cohortes. MUC16 est le contrôle le plus faible sur les
deux (NON et NON), avec une discordance nommée sur
GSE184585 : son MC secondaire sépare fortement (3/200
mélanges au-dessus du réel) alors que son maxsep ne
sépare pas (50/200) — le MC n'est jamais lu seul, et
cette discordance coïncide avec une signature Lyapunov
extrême (score 3,69×10¹⁵), nommée plus bas.

Ce que ces verdicts ne changent pas : le registre
ordinaire reste **8 SOLIDES / 20 paires**. Une rotation
SOLIDE ne rend pas une paire SOLIDE au registre ; elle dit
« sous le contrôle X, le verdict de rotation est
SOLIDE ». Les 24 rotations sont des comparaisons
multiples **descriptives** : aucun claim FWER
confirmatoire sur l'ensemble, chaque rotation jugée sur
sa propre preuve à 200 nuls. CLDN18 désigne un flux à
tester ensuite sous protocole neuf, pas une preuve
confirmatoire de paire.

## Guide de lecture

- « Rotation » : une paire de données réordonnée par un
  flux choisi comme contrôle (colonne 0, lignes triées
  par ce flux croissant), les 11 autres flux analysés.
  Le contrôle n'est jamais analysé.
- « Nul » : le même tableau avec les lignes mélangées
  (permutation de lignes entières par le builder 894) —
  la référence « pas de structure d'ordre ».
- « maxsep » : le score principal, la séparation maximale
  mesurée par le pipeline entre les deux côtés du seuil
  trouvé. Plus il est haut, plus le pas est net.
- « Plancher 0,07 » : un mélange compte comme « sous le
  plancher » si réel − nul > 0,07. SOLIDE exige réel >
  p95 des nuls ET ≥ 95 % des nuls sous le plancher ;
  FRAGILE : réel > médiane ou 50–95 % ; NON sinon (règle
  gelée §8.93 §4).
- « Seuil (%) » : la position du pas le long de l'ordre
  du contrôle, en pourcentage des lignes. « Cascade
  T−2…T+2 » : les cinq repères du pipeline autour du pas
  (pré-onset F2, pré-inflexion F1, centre MC, post-F1,
  post-F2). « F1/F2 avant/après » : combien de phases de
  trajectoires d'estimateurs tombent avant/après le
  seuil — l'ordre de réaction, lu en chaîne causale,
  jamais en vote de consensus.
- Chaque nombre ci-dessous est donné avec la question
  posée, ce qui a été fait, un exemple nommé, ce que ça
  veut dire et ce que ça ne veut pas dire.

## Ce qui a été fait

Question gelée (§2 du protocole) : sous chaque contrôle
possible, le verdict de rotation est-il SOLIDE, FRAGILE
ou NON, et que dit l'ordre des seuils entre rotations ?
Construction (§1) : 24 CSV de rotation construits par
`build_rotations_8122.py` (SHA-256
`4ae657e41c31b1d5eb3bb1200783e4fa14af85115fdb35dc7abdc3fc252d674f`)
depuis les CSV de paire gelés (`pdac_8115_gse181273_fluxes.csv`
SHA `e44cd390…`, `pdac_899_gse184585_fluxes.csv` SHA
`07540af5…`) : colonne 0 = flux de contrôle, tri stable
croissant, 11 autres flux dans l'ordre v4, multiset des
lignes identique au CSV de paire, 0 NaN — vérifié par le
constructeur. Rotations 0–11 = GSE181273, 12–23 =
GSE184585, contrôles dans l'ordre v4 (PGC, REG4, CLDN18,
MUC17, MUCL3, CR2, KRT20, MUC2, GSTM1, CEACAM5, CLCA1,
MUC16). Invocation identique à §8.44 : sans `--control`,
le pipeline retient la première colonne numérique comme
contrôle et la première colonne hors contrôle comme cible
(PGC, sauf rotation PGC où le cas diagonal bascule sur
REG4, signalé par le pipeline — nommé, pas modifié).

Runs : 24 réels + 200 nuls par rotation (graines neuves
13001+r·200 à 13200+r·200, sans recouvrement avec les
graines de découverte 11601–11800 / 9301–9500 ni avec
les lots §8.113–§8.120 11401–12600 — arithmétique
exacte). Venues : 144 runs locaux (24 réels + 5 ancres
par rotation) et 4 680 runs GitHub Actions (195 par
rotation), run 49932351513, porte d'équivalence réussie
(nul r0 s13001 reconstruit sur le runner identique octet
à octet au nul local, SHA `116af754…`). Déviations
nommées : matrice GitHub scindée nulls-a/nulls-b après
refus de la matrice unique 312 jobs (limite 256 ; run 1
49929779849, porte réussie, aucun run démarré dans la
matrice refusée) ; incident de téléchargement des
artefacts (premier téléchargement : 298 artefacts uniques
+ 14 doublons ; 14 artefacts re-téléchargés r2-b0 et
r3-b0…b12 ; déduplication par nom d'artefact : 312
uniques, 14 doublons SHA-identiques, manifeste
`artefacts_8122_sha.json`) ; workflow complément GitHub
préparé pendant la contention CPU locale mais jamais
téléversé ni exécuté (le lot local a terminé 144/144 ;
détail en provenance). Décompression : 4 680/4 680
`master_results.json` valides, 0 JSON invalide.

Extraction : 4 824 scores (4 680 GitHub + 120 ancres +
24 réels), script refusant un lot incomplet
(`extract_8122.py`). Vérification indépendante
(`verify_8122_independent.py`, percentiles écrits à la
main, Spearman scipy) : **écart 0** sur les 4 824 scores,
les verdicts, rangs et comptes ; 2 écarts de percentiles
flottants nommés (r13 et r17, pct à 7,1×10⁻¹⁵ près).
Les lignes de comparaison `step` (contrôle KRAS) sont
réutilisées de §8.115/§8.101 et recalculées depuis leurs
extractions, aucun re-run.

## Résultats — les 24 verdicts

| Rotation | Paire | Contrôle | Réel maxsep | Médiane nuls | p95 nuls | Sous plancher | Rang /201 | Verdict | MC réel | Nuls MC ≥ réel |
|---|---|---|---|---|---|---|---|---|---|---|
| r0 | gse181273 | PGC | 0.2142 | 0.2520 | 0.3429 | 1/200 (0.5 %) | 38 | **NON** | 0.3314 | 160/200 |
| r1 | gse181273 | REG4 | 0.3656 | 0.2525 | 0.3331 | 167/200 (83.5 %) | 200 | **FRAGILE** | 0.3506 | 6/200 |
| r2 | gse181273 | CLDN18 | 0.4230 | 0.2594 | 0.3294 | 197/200 (98.5 %) | 201 | **SOLIDE** | 0.3611 | 6/200 |
| r3 | gse181273 | MUC17 | 0.3587 | 0.2553 | 0.3301 | 158/200 (79.0 %) | 199 | **FRAGILE** | 0.3496 | 9/200 |
| r4 | gse181273 | MUCL3 | 0.2736 | 0.2574 | 0.3440 | 10/200 (5.0 %) | 135 | **NON** | 0.3406 | 64/200 |
| r5 | gse181273 | CR2 | 0.2813 | 0.2503 | 0.3294 | 26/200 (13.0 %) | 143 | **NON** | 0.3379 | 90/200 |
| r6 | gse181273 | KRT20 | 0.2638 | 0.2575 | 0.3335 | 8/200 (4.0 %) | 113 | **NON** | 0.3362 | 125/200 |
| r7 | gse181273 | MUC2 | 0.3032 | 0.2549 | 0.3281 | 54/200 (27.0 %) | 173 | **NON** | 0.3450 | 22/200 |
| r8 | gse181273 | GSTM1 | 0.2556 | 0.2544 | 0.3288 | 4/200 (2.0 %) | 103 | **NON** | 0.3366 | 100/200 |
| r9 | gse181273 | CEACAM5 | 0.3103 | 0.2501 | 0.3196 | 84/200 (42.0 %) | 181 | **NON** | 0.3452 | 23/200 |
| r10 | gse181273 | CLCA1 | 0.3595 | 0.2503 | 0.3459 | 158/200 (79.0 %) | 198 | **FRAGILE** | 0.3519 | 6/200 |
| r11 | gse181273 | MUC16 | 0.3006 | 0.2535 | 0.3345 | 64/200 (32.0 %) | 172 | **NON** | 0.3452 | 29/200 |
| r12 | gse184585 | PGC | 0.4154 | 0.2275 | 0.3061 | 199/200 (99.5 %) | 201 | **SOLIDE** | 0.3608 | 3/200 |
| r13 | gse184585 | REG4 | 0.3096 | 0.2321 | 0.3277 | 112/200 (56.0 %) | 187 | **FRAGILE** | 0.3447 | 25/200 |
| r14 | gse184585 | CLDN18 | 0.4725 | 0.2279 | 0.3115 | 200/200 (100.0 %) | 201 | **SOLIDE** | 0.3700 | 7/200 |
| r15 | gse184585 | MUC17 | 0.4120 | 0.2216 | 0.3000 | 196/200 (98.0 %) | 201 | **SOLIDE** | 0.3608 | 4/200 |
| r16 | gse184585 | MUCL3 | 0.4053 | 0.2299 | 0.3011 | 198/200 (99.0 %) | 201 | **SOLIDE** | 0.3593 | 5/200 |
| r17 | gse184585 | CR2 | 0.3105 | 0.2297 | 0.3156 | 116/200 (58.0 %) | 189 | **FRAGILE** | 0.3463 | 21/200 |
| r18 | gse184585 | KRT20 | 0.3071 | 0.2218 | 0.3037 | 124/200 (62.0 %) | 191 | **FRAGILE** | 0.3460 | 20/200 |
| r19 | gse184585 | MUC2 | 0.4299 | 0.2406 | 0.3289 | 195/200 (97.5 %) | 200 | **SOLIDE** | 0.3634 | 10/200 |
| r20 | gse184585 | GSTM1 | 0.3275 | 0.2344 | 0.3215 | 136/200 (68.0 %) | 196 | **FRAGILE** | 0.3468 | 23/200 |
| r21 | gse184585 | CEACAM5 | 0.3874 | 0.2214 | 0.3231 | 188/200 (94.0 %) | 201 | **FRAGILE** | 0.3571 | 8/200 |
| r22 | gse184585 | CLCA1 | 0.3132 | 0.2215 | 0.3090 | 136/200 (68.0 %) | 192 | **FRAGILE** | 0.3461 | 18/200 |
| r23 | gse184585 | MUC16 | 0.2696 | 0.2288 | 0.3126 | 50/200 (25.0 %) | 163 | **NON** | 0.4308 | 3/200 |
| step (comparaison) | gse181273 | step (KRAS) | 0.3932 | 0.2576 | 0.3434 | 183/200 (91.5 %) | 201 | **FRAGILE** | — | — |
| step (comparaison) | gse184585 | step (KRAS) | 0.3712 | 0.2257 | 0.3014 | 188/200 (94.0 %) | 200 | **FRAGILE** | — | — |

Comptage : **6 SOLIDE, 9 FRAGILE, 9 NON** sur 24
rotations. Par paire : GSE181273 = 1 SOLIDE / 3 FRAGILE /
8 NON ; GSE184585 = 5 SOLIDE / 6 FRAGILE / 1 NON. Les
deux lignes `step` de comparaison restent FRAGILE
(GSE181273 : réel 0,3932, 183/200 = 91,5 %, rang 201/201 ;
GSE184585 : réel 0,3712, 188/200 = 94,0 %, rang 200/201)
— recalculées depuis §8.115/§8.101, identiques aux
verdicts publiés.

Exemple nommé, lu en entier : rotation r14, GSE184585
sous contrôle CLDN18. Question : ordonnées par CLDN18
croissant, les 82 tumeurs montrent-elles un pas que les
mélanges ne montrent pas ? Fait : réel maxsep 0,4725
(seuil 17,50 %, CLDN18 brut 6,88542), 200 nuls de
médiane 0,2279 et p95 0,3115, **200/200 sous le
plancher**, rang 201/201, aucun nul au-dessus du
plancher. Verdict SOLIDE. Ce que ça veut dire : sous
cette loupe, la séparation est la plus nette des
24 rotations. Ce que ça ne veut pas dire : que
GSE184585 devient SOLIDE au registre (gel §2 : registre
inchangé), ni que CLDN18 cause quoi que ce soit — le
pipeline mesure une structure d'ordre, pas un mécanisme.

Contre-exemple nommé : rotation r0, GSE181273 sous
contrôle PGC. Réel 0,2142, médiane des nuls 0,2520, rang
38/201, 1/200 sous le plancher — le réel est *dans* les
mélanges, sous leur médiane. Verdict NON. C'est le cas
diagonal (PGC était la cible des runs `step` ; la cible
bascule sur REG4) : ordonner par PGC, le flux que le pas
KRAS séparait, efface le pas. Information, pas erreur :
sur cette paire, la structure mesurée sous KRAS dépend
de l'ordre, et l'ordre PGC ne la porte pas.

## Seuils et ordre de réaction (chaîne causale)

| Rotation | Contrôle | Seuil MC (%) | Seuil (unités contrôle) | Cascade T−2 / T−1 / T0 / T+1 / T+2 (%) | F1 avant/après | F2 avant/après | F1 max | F2 max | Δρ médian | Flux positifs /11 |
|---|---|---|---|---|---|---|---|---|---|---|
| r0 (gse181273) | PGC | 24.14 | 7.94 | 0.0 / 14.6 / 63.8 / 68.7 / 77.0 | 4882/19796 | 4882/19796 | 2.921 | 0.693 | +0.098 | 7 |
| r1 (gse181273) | REG4 | 79.31 | 73.32 | 8.1 / 88.5 / 93.4 / 96.4 / 99.4 | 20822/3811 | 20822/3807 | 14.951 | 3.955 | +0.212 | 9 |
| r2 (gse181273) | CLDN18 | 75.86 | 406.5 | 1.6 / 60.9 / 95.1 / 98.1 / 100.0 | 19781/4800 | 19773/4800 | 14.813 | 2.422 | +0.179 | 9 |
| r3 (gse181273) | MUC17 | 80.00 | 0 | 0.0 / 1.9 / 4.9 / 9.7 / 14.6 | 21144/3747 | 21136/3747 | 15.200 | 2.230 | +0.310 | 8 |
| r4 (gse181273) | MUCL3 | 55.17 | 216.9 | 1.6 / 85.2 / 90.1 / 93.1 / 96.1 | 13856/10850 | 13856/10846 | 18.182 | 2.655 | +0.073 | 7 |
| r5 (gse181273) | CR2 | 79.31 | 0.3545 | 4.9 / 32.5 / 51.8 / 55.2 / 83.5 | 20809/3817 | 20803/3817 | 9.191 | 2.277 | +0.027 | 6 |
| r6 (gse181273) | KRT20 | 20.69 | 0.2976 | 1.6 / 19.4 / 62.4 / 67.1 / 72.0 | 3966/20680 | 3966/20674 | 8.291 | 2.455 | +0.169 | 8 |
| r7 (gse181273) | MUC2 | 72.41 | 6.92 | 25.9 / 39.0 / 83.5 / 90.1 / 90.1 | 18827/5761 | 18827/5759 | 10.931 | 2.608 | +0.099 | 8 |
| r8 (gse181273) | GSTM1 | 20.69 | 0 | 8.1 / 24.3 / 62.4 / 67.1 / 67.1 | 3933/20731 | 3927/20731 | 9.762 | 2.541 | -0.026 | 4 |
| r9 (gse181273) | CEACAM5 | 76.19 | 9.101 | 12.9 / 24.3 / 29.1 / 68.7 / 68.7 | 20045/4926 | 20045/4922 | 13.302 | 3.892 | +0.176 | 8 |
| r10 (gse181273) | CLCA1 | 65.52 | 0 | 3.2 / 9.7 / 12.9 / 17.8 / 17.8 | 16728/7962 | 16726/7962 | 9.661 | 3.015 | +0.222 | 7 |
| r11 (gse181273) | MUC16 | 20.69 | 0.7872 | 0.0 / 9.7 / 14.6 / 19.4 / 19.4 | 3939/20623 | 3939/20615 | 15.027 | 4.575 | -0.074 | 5 |
| r12 (gse184585) | PGC | 47.50 | 6.668 | 1.2 / 59.6 / 65.0 / 97.6 / 97.6 | 14106/15869 | 13628/15407 | 0.147 | 0.043 | -0.078 | 5 |
| r13 (gse184585) | REG4 | 82.50 | 5.15 | 0.0 / 14.4 / 18.0 / 73.7 / 73.7 | 26117/3879 | 25263/3841 | 0.277 | 0.096 | +0.162 | 9 |
| r14 (gse184585) | CLDN18 | 17.50 | 6.885 | 7.2 / 65.0 / 71.4 / 75.0 / 77.4 | 3760/26267 | 3758/25357 | 0.599 | 0.132 | +0.144 | 6 |
| r15 (gse184585) | MUC17 | 17.50 | 10.53 | 1.2 / 14.4 / 82.1 / 85.7 / 97.6 | 3794/26229 | 3794/25287 | 0.426 | 0.173 | +0.151 | 8 |
| r16 (gse184585) | MUCL3 | 17.50 | 13.22 | 4.8 / 94.0 / 97.6 / 100.0 / 100.0 | 3805/26191 | 3801/25267 | 0.496 | 0.125 | +0.162 | 6 |
| r17 (gse184585) | CR2 | 28.57 | 4.337 | 7.2 / 14.4 / 18.0 / 95.2 / 95.2 | 7249/21150 | 7221/21014 | 0.311 | 0.107 | +0.011 | 6 |
| r18 (gse184585) | KRT20 | 17.50 | 3.907 | 0.0 / 0.6 / 3.6 / 7.2 / 15.6 | 3760/26266 | 3758/25338 | 0.717 | 0.148 | +0.066 | 7 |
| r19 (gse184585) | MUC2 | 22.50 | 5.601 | 4.8 / 46.5 / 96.4 / 99.4 / 100.0 | 5556/24469 | 5556/23567 | 0.675 | 0.150 | +0.047 | 6 |
| r20 (gse184585) | GSTM1 | 17.50 | 6.02 | 1.2 / 89.3 / 94.0 / 97.0 / 100.0 | 3801/26209 | 3801/25297 | 0.537 | 0.110 | +0.037 | 7 |
| r21 (gse184585) | CEACAM5 | 40.00 | 6.936 | 2.4 / 14.4 / 18.0 / 89.3 / 89.3 | 11561/18428 | 11265/17876 | 0.453 | 0.171 | +0.011 | 6 |
| r22 (gse184585) | CLCA1 | 77.50 | 5.134 | 6.0 / 14.4 / 70.2 / 73.7 / 75.0 | 24350/5656 | 23496/5614 | 0.455 | 0.145 | +0.041 | 7 |
| r23 (gse184585) | MUC16 | 20.93 | 4.778 | 1.2 / 13.2 / 16.8 / 21.6 / 22.8 | 5653/24813 | 5653/24571 | 0.455 | 0.111 | -0.027 | 5 |

Lecture gelée : aucun consensus exigé entre rotations ;
l'ordre des seuils et des phases F1/F2 est de
l'information. Plusieurs seuils critiques peuvent se
succéder en chaîne causale — on lit l'ordre de réaction,
pas un vote.

**GSE184585 — le pas arrive tôt et les estimateurs
réagissent après.** Cinq contrôles partagent le même
seuil MC à 17,50 % (CLDN18, MUC17, MUCL3 SOLIDE ; GSTM1,
KRT20 FRAGILE), MUC2 à 22,50 % (SOLIDE), CR2 à 28,57 %,
CEACAM5 à 40,00 %, PGC à 47,50 % (SOLIDE), puis CLCA1
77,50 % et REG4 82,50 % (FRAGILE, les deux plus faibles
des FRAGILE : 136/200 et 112/200). Pour les rotations à
seuil précoce, les phases F1/F2 tombent massivement
*après* le seuil (r14 : F1 3 760 avant / 26 267 après ;
r15 : 3 794/26 229 ; r16 : 3 805/26 191) : le pas est
franchi tôt dans l'ordre du contrôle, puis les
trajectoires des estimateurs vivent de l'autre côté.
Les cascades T0 (centre MC) sont plus tardives (65,0 %
r14, 82,1 % r15, 97,6 % r16) : le seuil MC optimisé et
le centre de la cascade ne coïncident pas — deux repères
distincts du même run, rapportés tels quels. La chaîne
se lit : seuil précoce partagé par cinq contrôles →
verdicts SOLIDE/FRAGILE → réaction des estimateurs
après le pas. REG4, seuil tardif (82,50 %) et phases
surtout avant (F1 26 117/3 879), est la rotation où la
réaction précède le pas — et c'est la FRAGILE la plus
faible de la paire (112/200, réel 0,3096 sous le p95
0,3277). MUC16 (NON, 50/200) a un seuil précoce
(20,93 %) mais un réel faible (0,2696) : le pas précoce
ne suffit pas, il faut la séparation.

**GSE181273 — le pas, quand il tient, arrive tard et
les estimateurs réagissent avant.** Les quatre rotations
qui tiennent (CLDN18 SOLIDE 75,86 % ; REG4 79,31 %,
MUC17 80,00 %, CLCA1 65,52 % FRAGILE) ont des seuils
tardifs et des phases F1/F2 surtout *avant* le seuil
(r2 : F1 19 781/4 800 ; r1 : 20 822/3 811 ; r3 :
21 144/3 747 ; r10 : 16 728/7 962) : les trajectoires
montent le long de l'ordre du contrôle et le pas se
ferme en fin d'ordre. Les rotations à seuil précoce
(20,69 % : KRT20, GSTM1, MUC16 ; 24,14 % : PGC) sont
toutes NON, avec des phases surtout après (r6 : F1
3 966/20 680) : un pas précoce sans séparation. MUCL3
(55,17 %, NON, 10/200) et MUC2 (72,41 %, NON, 54/200)
montrent que le seuil tardif ne suffit pas non plus :
CEACAM5 (76,19 %) et CR2 (79,31 %) sont NON malgré des
seuils tardifs et des phases avant dominantes. Sur cette
paire, seul CLDN18 combine seuil tardif, phases avant et
séparation (197/200 ; 3 nuls au-dessus du plancher,
nommés : s13410 0,3922, s13495 0,3595, s13541 0,4125 —
ce dernier dépasse le p95 sans atteindre le réel
0,4230).

**Vitesses F1/F2.** Les F1 max de GSE181273 (2,92 à
18,18) sont un ordre de grandeur au-dessus de celles de
GSE184585 (0,147 à 0,717) : les unités et échelles des
deux cohortes diffèrent (TPM SMARTer contre la
quantification de GSE184585, n = 61 contre 82) ; les
vitesses se comparent à l'intérieur d'une paire, pas
entre paires. À l'intérieur de GSE181273, la F1 max la
plus haute est MUCL3 (18,182, NON) : une réaction rapide
ne fait pas une séparation. À l'intérieur de GSE184585,
les F1 max des SOLIDE (0,147 PGC à 0,675 MUC2) ne se
distinguent pas de celles des FRAGILE.

**Corrélations compagnons (descriptives, ne décident
pas).** Δρ médian (Spearman des flux analysés contre le
contrôle) : sur GSE181273, les rotations qui tiennent
ont Δρ +0,179 à +0,310 (MUC17 +0,310, CLCA1 +0,222,
REG4 +0,212, CLDN18 +0,179) ; les NON vont de −0,074
(MUC16) à +0,176 (CEACAM5). Sur GSE184585, Δρ ne suit
pas le verdict : PGC SOLIDE avec Δρ −0,078 (médiane des
ρ négative, 5 flux positifs sur 11) — une relation non
monotone au contrôle qui sépare quand même : information
nommée, pas une erreur (règle du 21 nov.). CLDN18 r14 :
Δρ +0,144, ρ les plus forts MUCL3 +0,608, MUC17 +0,591,
PGC +0,507, et MUC16 −0,357 — le flux MUC16, contrôle
le plus faible des deux paires, est aussi négativement
associé à l'ordre CLDN18 sur GSE184585 et à l'ordre PGC
sur GSE181273 (ρ −0,311, r0). Détail par flux en annexe
A.

## MC secondaire et discordances

Le MC est rapporté en secondaire, jamais seul (règle du
21 nov.). Sur 21 rotations sur 24, MC et maxsep vont
dans le même sens (rotations SOLIDE/FRAGILE : 3 à 25
nuls MC ≥ réel ; rotations NON de GSE181273 : 22 à 160).
Trois discordances nommées :

- **r23 (GSE184585, contrôle MUC16)** : maxsep NON
  (50/200, réel 0,2696) mais MC réel 0,4308, le plus
  haut des 24 rotations, avec 3/200 nuls MC ≥ réel. La
  signature Q1 dominante de ce run est
  `MUC17_Lyapunov` avec un score de 3,69×10¹⁵ — une
  valeur extrême, hors échelle de toutes les autres
  signatures du lot. La séparation MC de r23 coïncide
  avec cette signature extrême ; elle est rapportée
  comme discordance nommée, pas comme un verdict : le
  verdict gelé est maxsep, et le MC ne renverse pas un
  NON.
- **r0 (GSE181273, contrôle PGC)** : maxsep NON au rang
  38/201 et MC 160/200 nuls ≥ réel — les deux scores
  disent NON, concordance dans le bas.
- **r7/r9/r11 (GSE181273, MUC2/CEACAM5/MUC16)** : maxsep
  NON (54, 84, 64/200) avec MC à 22, 23, 29/200 nuls ≥
  réel — le MC y sépare plus que le maxsep sans
  atteindre un niveau qui changerait la lecture gelée.

## Batterie complète par rotation

| Rotation | Contrôle | Verdict | L7a direction (confiance) | L7b | Falsification significative | Δ vs nul | Delta tension | Régime dominant | Largeur spectrale Δ |
|---|---|---|---|---|---|---|---|---|---|
| r0 (gse181273) | PGC | NON | down (0.190) | FRAGILE | True | 1.265 | 0.957 | saturation | 0.957 |
| r1 (gse181273) | REG4 | FRAGILE | up (0.324) | FRAGILE | True | 1.426 | 0.891 | saturation | 0.891 |
| r2 (gse181273) | CLDN18 | SOLIDE | down (0.199) | FRAGILE | True | 1.253 | 0.873 | saturation | 0.873 |
| r3 (gse181273) | MUC17 | FRAGILE | up (0.346) | FRAGILE | True | 1.135 | 0.524 | saturation | 0.524 |
| r4 (gse181273) | MUCL3 | NON | down (0.175) | FRAGILE | True | 1.289 | 0.578 | saturation | 0.578 |
| r5 (gse181273) | CR2 | NON | up (0.340) | FRAGILE | True | 1.097 | 0.518 | saturation | 0.518 |
| r6 (gse181273) | KRT20 | NON | up (0.357) | FRAGILE | True | 1.179 | 0.983 | saturation | 0.983 |
| r7 (gse181273) | MUC2 | NON | down (0.164) | FRAGILE | True | 1.143 | 0.537 | saturation | 0.537 |
| r8 (gse181273) | GSTM1 | NON | up (0.355) | FRAGILE | True | 1.398 | 0.866 | saturation | 0.866 |
| r9 (gse181273) | CEACAM5 | NON | up (0.359) | FRAGILE | True | 1.181 | 0.570 | saturation | 0.570 |
| r10 (gse181273) | CLCA1 | FRAGILE | up (0.353) | FRAGILE | True | 1.107 | 0.975 | saturation | 0.975 |
| r11 (gse181273) | MUC16 | NON | up (0.344) | FRAGILE | True | 1.247 | 0.913 | saturation | 0.913 |
| r12 (gse184585) | PGC | SOLIDE | up (0.163) | FRAGILE | False | 0.412 | 1.225 | criticality | 1.225 |
| r13 (gse184585) | REG4 | FRAGILE | down (0.290) | FRAGILE | False | 0.394 | 1.231 | criticality | 1.231 |
| r14 (gse184585) | CLDN18 | SOLIDE | down (0.186) | FRAGILE | False | 0.126 | 1.258 | criticality | 1.258 |
| r15 (gse184585) | MUC17 | SOLIDE | up (0.313) | FRAGILE | False | 0.216 | 1.266 | criticality | 1.266 |
| r16 (gse184585) | MUCL3 | SOLIDE | down (0.198) | FRAGILE | False | 0.274 | 1.256 | criticality | 1.256 |
| r17 (gse184585) | CR2 | FRAGILE | up (0.161) | FRAGILE | False | 0.173 | 1.509 | criticality | 1.509 |
| r18 (gse184585) | KRT20 | FRAGILE | down (0.143) | FRAGILE | False | 0.494 | 1.188 | saturation | 1.188 |
| r19 (gse184585) | MUC2 | SOLIDE | down (0.201) | FRAGILE | False | 0.485 | 1.219 | criticality | 1.219 |
| r20 (gse184585) | GSTM1 | FRAGILE | down (0.199) | FRAGILE | False | 0.413 | 1.280 | criticality | 1.280 |
| r21 (gse184585) | CEACAM5 | FRAGILE | down (0.349) | FRAGILE | False | 0.424 | 1.207 | criticality | 1.207 |
| r22 (gse184585) | CLCA1 | FRAGILE | up (0.157) | FRAGILE | True | 0.508 | 1.304 | criticality | 1.304 |
| r23 (gse184585) | MUC16 | NON | down (0.153) | FRAGILE | False | 0.220 | 0.985 | saturation | 0.985 |

- **L7b** : FRAGILE sur les 24 rotations (verdict L7b
  fermé non informatif depuis le 13 nov. — rapporté, ne
  décide pas). L7a : directions partagées (13 up, 11
  down), confiances 0,143–0,359, sans alignement avec
  les verdicts maxsep (r14 SOLIDE : down 0,186 ; r2
  SOLIDE : down 0,199 ; r12 SOLIDE : up 0,163).
- **Falsification** : significative sur les 12 rotations
  GSE181273 (Δ vs nul 1,097–1,426) et sur 1 rotation
  GSE184585 (r22 CLCA1, 0,508) ; non significative sur
  les 11 autres rotations GSE184585 (0,126–0,494),
  y compris les 5 SOLIDE. La falsification interne du
  pipeline et le verdict réel-contre-nuls ne mesurent
  pas la même chose ; les deux sont rapportés, aucun ne
  remplace l'autre.
- **Delta (tension)** : GSE181273 0,518–0,983 ;
  GSE184585 0,985–1,509. Delta reste NON ÉLUCIDÉ
  (§8.103, sixième tentative) : valeurs rapportées
  descriptivement, aucune lecture de verdict n'en est
  tirée.
- **Tests de bruit** : le diagnostic de bruit des 24
  runs réels porte l'étiquette « Scores proxy complets
  indisponibles » — les 4 tests de bruit ne sont pas
  extractibles sous forme de verdicts par rotation dans
  ce lot ; nommé non extractible, pas inventé. Les
  comptes F1/F2 avant/après par flux (annexe A) et les
  signes de dérivées par estimateur sont extraits.
- **Q1–Q6 / signatures** : régime dominant
  « saturation » sur 23 rotations, « criticality » sur
  r14 (CLDN18 GSE184585, la rotation la plus nette).
  Signatures Q1 dominantes : r2 `CR2_SpectralDimension`
  et `CR2_SpectralBeta` (4,229), `MUC2_InformationD1`
  (4,012) ; r14 `MUC17_PermutationEntropy` (4,658),
  `MUC2_PermutationEntropy` (3,481) ; r23
  `MUC17_Lyapunov` 3,69×10¹⁵ (extrême nommé ci-dessus).
  Le détail complet des scores Q et des 29 estimateurs
  par rotation est dans `extraction_8122.json`.

## Comparaison aux verdicts `step` et lecture d'ensemble

Question : le FRAGILE sous contrôle KRAS était-il un
artefact du contrôle ? Réponse mesurée : **non pour
GSE184585, en partie pour GSE181273** — et dans les deux
cas, le contrôle KRAS n'est pas le contrôle qui sépare
le mieux.

- GSE184585 : `step` FRAGILE 188/200 (réel 0,3712).
  11 contrôles sur 12 donnent FRAGILE ou mieux ; 5
  donnent SOLIDE, dont CLDN18 à 200/200 (réel 0,4725,
  +0,1013 au-dessus du réel `step`). La fragilité sous
  KRAS y est une propriété de la loupe KRAS, pas de la
  paire : la structure survit au changement de contrôle
  presque partout. Seul MUC16 casse la structure
  (NON, 50/200).
- GSE181273 : `step` FRAGILE 183/200 (réel 0,3932).
  4 contrôles sur 12 donnent FRAGILE ou mieux ; CLDN18
  dépasse `step` (197/200, réel 0,4230, +0,0298), REG4
  s'en approche (167/200), MUC17 et CLCA1 sont à
  158/200. Les 8 autres contrôles donnent NON, dont PGC
  au rang 38/201. Ici la fragilité sous KRAS est
  partagée par la paire : la structure dépend du
  contrôle, et KRAS est parmi les contrôles qui la
  portent le mieux — sans être le meilleur (CLDN18 le
  dépasse).
- Point commun : **CLDN18 porte le pas sur les deux
  cohortes** (SOLIDE/SOLIDE, réels 0,4230 et 0,4725, les
  deux plus hauts de leurs paires). REG4 est FRAGILE
  sur les deux. MUC17 : SOLIDE (184585) / FRAGILE
  (181273). MUCL3 et PGC divergent le plus entre paires
  (SOLIDE sur 184585, NON sur 181273 — PGC de 199/200 à
  1/200). MUC16 est le contrôle le plus faible des deux
  paires.

Ce que ça veut dire : les deux FRAGILE du registre
n'ont pas la même nature. Celui de GSE184585 ressemble
à une structure réelle mesurée avec une loupe moyenne ;
celui de GSE181273 ressemble à une structure portée par
quelques ordres seulement, dont KRAS et CLDN18. Ce que
ça ne veut pas dire : aucun des deux verdicts de
registre ne change (gel §2) ; aucune rotation SOLIDE ne
prouve la paire au sens confirmatoire (24 comparaisons
descriptives, aucun FWER) ; aucun seuil mesuré ici ne
dit quoi que ce soit sur une réponse à un traitement
(§8.112 a répondu : le seuil ne sépare pas la réponse
thérapeutique mesurée, et on ne reteste pas cette
question en cherchant un oui).

Piste désignée par les données, à tester sous protocole
neuf si Zackary le choisit : CLDN18 comme contrôle sur
les paires SOLIDE du registre (la structure y survit-elle
aussi ?), et le couple (CLDN18, REG4) comme ordres de
référence alternatifs à KRAS. Aucun de ces tests n'est
lancé ici.

## Limites nommées

- Comparaisons multiples descriptives : 24 rotations ×
  200 nuls, aucun claim FWER confirmatoire sur
  l'ensemble ; un renforcement isolé parmi 24 rotations
  n'est pas lu comme une preuve confirmatoire de paire
  (gel §2). CLDN18 SOLIDE sur deux paires indépendantes
  est un fait descriptif fort, pas un test confirmatoire
  — les deux paires partagent la construction v4 et le
  pipeline.
- Effectifs : 61 et 82 tumeurs. Les rotations ne
  changent pas l'effectif ; un contrôle qui sépare sur
  61 tumeurs reste une mesure sur 61 tumeurs.
- Construction : tri stable explicite (adaptation nommée
  de §8.44) ; à valeurs égales du contrôle, l'ordre
  KRAS d'origine est conservé — les rotations héritent
  donc d'une trace de l'ordre `step` dans les égalités
  (fréquentes pour les flux à nombreuses valeurs nulles,
  ex. MUC17/CLCA1/GSTM1 dont le seuil brut tombe à 0,0).
  Le contrôle n'est jamais analysé, mais l'ordre de
  départ des égalités n'est pas neutre : nommé.
- Cas diagonal PGC : la cible bascule sur REG4 (r0 et
  r12) ; ces deux rotations ne sont pas strictement
  comparables aux 22 autres quant à la cible — nommé,
  comportement §8.44 conservé.
- Les seuils bruts à 0,0 (r3 MUC17, r8 GSTM1, r10 CLCA1
  sur GSE181273) marquent des contrôles dont la valeur
  au seuil est la valeur nulle majoritaire : le seuil en
  % reste lisible, le seuil brut ne discrimine pas —
  nommé.
- Tests de bruit non extractibles en verdicts (voir
  batterie) ; Delta non élucidé ; L7b non informatif.
  Aucun de ces éléments ne décide des verdicts, tous
  sont rapportés.
- Venues : 144 runs locaux + 4 680 GitHub, porte
  d'équivalence réussie avant le lot ; aucune égalité
  inter-venues à vérifier (le complément GitHub préparé
  n'a pas été exécuté — voir provenance). Le pipeline
  est déterministe (gigue L5 = 0, v6.2) ; la porte
  couvre l'équivalence du builder, pas chaque run.

## Fichiers

`PROTOCOL_8122_rotation_fragiles.md` (gelé, SHA
`89115c2d…`), `build_rotations_8122.py` + 24 CSV de
rotation + `rotations_8122_sha.json`,
`pipeline-nulls-lot-8122-rotations-fix.yml` (SHA
`074dcbe4…`, matrice scindée), `dedup_artefacts_8122.py`
+ `artefacts_8122_sha.json`, `extract_8122.py` +
`extraction_8122.json`, `table_8122_rotations.csv`
(24 rotations + 2 lignes `step` de comparaison),
`table_8122_4800nuls.csv`, `verify_8122_independent.py`
+ `verification_8122.json` (écart 0), `PROVENANCE_8122.md`.
Fusion au livre blanc, PDF, poussées et Release
v6.2-8.122 : par le parent après ce rapport.

### Annexe A — Détail par flux analysé, rotation par rotation

Pour chaque rotation : les 11 flux analysés (le contrôle n'est jamais analysé), leur corrélation de Spearman ρ avec le contrôle (test compagnon descriptif, calculé sur le CSV de rotation), les comptes de phases F1/F2 avant/après seuil (sommés sur les estimateurs, `estimator_four_tests`), et les signes des dérivées 1re/2e par estimateur (`transition_analysis`, 23 estimateurs en succès par flux dans ces runs).

**Rotation r0 — gse181273, contrôle PGC (verdict NON, seuil 24.14 %)**

| Flux analysé | ρ Spearman vs contrôle | F1 avant | F1 après | F2 avant | F2 après | D1 −/+ | D2 −/+ |
|---|---|---|---|---|---|---|---|
| REG4 | +0.212 | 447 | 1797 | 447 | 1797 | 10/13 | 10/13 |
| CLDN18 | +0.172 | 451 | 1811 | 451 | 1811 | 13/10 | 13/10 |
| MUC17 | +0.098 | 451 | 1811 | 451 | 1811 | 14/9 | 12/11 |
| MUCL3 | +0.249 | 439 | 1811 | 439 | 1811 | 11/12 | 8/15 |
| CR2 | -0.158 | 439 | 1760 | 439 | 1760 | 10/13 | 10/13 |
| KRT20 | -0.050 | 442 | 1797 | 442 | 1797 | 14/8 | 12/10 |
| MUC2 | +0.099 | 451 | 1797 | 451 | 1797 | 13/10 | 12/11 |
| GSTM1 | +0.092 | 446 | 1790 | 446 | 1790 | 11/11 | 12/10 |
| CEACAM5 | -0.093 | 451 | 1810 | 451 | 1810 | 11/12 | 8/15 |
| CLCA1 | +0.244 | 416 | 1801 | 416 | 1801 | 9/14 | 11/12 |
| MUC16 | -0.311 | 449 | 1811 | 449 | 1811 | 9/14 | 8/15 |

**Rotation r1 — gse181273, contrôle REG4 (verdict FRAGILE, seuil 79.31 %)**

| Flux analysé | ρ Spearman vs contrôle | F1 avant | F1 après | F2 avant | F2 après | D1 −/+ | D2 −/+ |
|---|---|---|---|---|---|---|---|
| PGC | +0.212 | 1903 | 353 | 1903 | 353 | 8/15 | 8/15 |
| CLDN18 | +0.676 | 1909 | 340 | 1909 | 340 | 13/10 | 13/10 |
| MUC17 | +0.360 | 1905 | 340 | 1905 | 340 | 12/11 | 7/16 |
| MUCL3 | +0.073 | 1906 | 353 | 1906 | 353 | 13/10 | 13/10 |
| CR2 | -0.029 | 1904 | 345 | 1904 | 345 | 7/15 | 13/9 |
| KRT20 | +0.169 | 1900 | 347 | 1900 | 345 | 12/10 | 16/6 |
| MUC2 | +0.031 | 1881 | 344 | 1881 | 344 | 13/10 | 15/8 |
| GSTM1 | +0.212 | 1881 | 345 | 1881 | 345 | 10/12 | 12/10 |
| CEACAM5 | +0.239 | 1889 | 353 | 1889 | 353 | 15/8 | 13/10 |
| CLCA1 | +0.422 | 1835 | 338 | 1835 | 336 | 9/13 | 10/12 |
| MUC16 | -0.257 | 1909 | 353 | 1909 | 353 | 10/13 | 16/7 |

**Rotation r2 — gse181273, contrôle CLDN18 (verdict SOLIDE, seuil 75.86 %)**

| Flux analysé | ρ Spearman vs contrôle | F1 avant | F1 après | F2 avant | F2 après | D1 −/+ | D2 −/+ |
|---|---|---|---|---|---|---|---|
| PGC | +0.172 | 1800 | 445 | 1800 | 445 | 10/13 | 9/14 |
| REG4 | +0.676 | 1805 | 432 | 1805 | 432 | 13/10 | 18/5 |
| MUC17 | +0.426 | 1817 | 432 | 1817 | 432 | 11/12 | 13/10 |
| MUCL3 | +0.366 | 1813 | 445 | 1813 | 445 | 12/11 | 14/9 |
| CR2 | +0.071 | 1813 | 436 | 1811 | 436 | 11/12 | 10/13 |
| KRT20 | +0.088 | 1804 | 433 | 1804 | 433 | 12/10 | 14/8 |
| MUC2 | -0.140 | 1782 | 434 | 1782 | 434 | 13/9 | 14/8 |
| GSTM1 | +0.179 | 1727 | 436 | 1721 | 436 | 11/12 | 17/6 |
| CEACAM5 | +0.342 | 1805 | 445 | 1805 | 445 | 13/10 | 18/5 |
| CLCA1 | +0.222 | 1810 | 417 | 1810 | 417 | 10/11 | 9/12 |
| MUC16 | -0.124 | 1805 | 445 | 1805 | 445 | 8/15 | 10/13 |

**Rotation r3 — gse181273, contrôle MUC17 (verdict FRAGILE, seuil 80.00 %)**

| Flux analysé | ρ Spearman vs contrôle | F1 avant | F1 après | F2 avant | F2 après | D1 −/+ | D2 −/+ |
|---|---|---|---|---|---|---|---|
| PGC | +0.098 | 1938 | 346 | 1938 | 346 | 6/17 | 8/15 |
| REG4 | +0.360 | 1908 | 335 | 1906 | 335 | 12/11 | 11/12 |
| CLDN18 | +0.426 | 1925 | 334 | 1925 | 334 | 14/9 | 12/11 |
| MUCL3 | +0.209 | 1948 | 346 | 1948 | 346 | 10/13 | 12/11 |
| CR2 | -0.167 | 1938 | 339 | 1938 | 339 | 12/11 | 11/12 |
| KRT20 | +0.358 | 1910 | 343 | 1908 | 343 | 13/10 | 15/8 |
| MUC2 | +0.310 | 1926 | 346 | 1924 | 346 | 13/10 | 15/8 |
| GSTM1 | -0.036 | 1838 | 335 | 1836 | 335 | 9/13 | 4/18 |
| CEACAM5 | +0.508 | 1937 | 346 | 1937 | 346 | 12/11 | 11/12 |
| CLCA1 | +0.375 | 1934 | 343 | 1934 | 343 | 15/8 | 13/10 |
| MUC16 | -0.074 | 1942 | 334 | 1942 | 334 | 12/11 | 15/8 |

**Rotation r4 — gse181273, contrôle MUCL3 (verdict NON, seuil 55.17 %)**

| Flux analysé | ρ Spearman vs contrôle | F1 avant | F1 après | F2 avant | F2 après | D1 −/+ | D2 −/+ |
|---|---|---|---|---|---|---|---|
| PGC | +0.249 | 1265 | 995 | 1265 | 995 | 12/11 | 12/11 |
| REG4 | +0.073 | 1251 | 997 | 1251 | 997 | 9/14 | 8/15 |
| CLDN18 | +0.366 | 1265 | 985 | 1265 | 983 | 15/8 | 13/10 |
| MUC17 | +0.209 | 1264 | 997 | 1264 | 997 | 8/15 | 8/15 |
| CR2 | +0.065 | 1262 | 997 | 1262 | 997 | 10/13 | 15/8 |
| KRT20 | -0.040 | 1262 | 987 | 1262 | 987 | 15/8 | 13/10 |
| MUC2 | -0.044 | 1264 | 988 | 1264 | 988 | 11/12 | 8/15 |
| GSTM1 | -0.209 | 1258 | 948 | 1258 | 946 | 11/11 | 6/16 |
| CEACAM5 | +0.110 | 1265 | 983 | 1265 | 983 | 13/10 | 13/10 |
| CLCA1 | -0.062 | 1235 | 976 | 1235 | 976 | 12/10 | 12/10 |
| MUC16 | +0.265 | 1265 | 997 | 1265 | 997 | 11/12 | 11/12 |

**Rotation r5 — gse181273, contrôle CR2 (verdict NON, seuil 79.31 %)**

| Flux analysé | ρ Spearman vs contrôle | F1 avant | F1 après | F2 avant | F2 après | D1 −/+ | D2 −/+ |
|---|---|---|---|---|---|---|---|
| PGC | -0.158 | 1869 | 353 | 1869 | 353 | 15/8 | 12/11 |
| REG4 | -0.029 | 1909 | 349 | 1909 | 349 | 9/14 | 8/15 |
| CLDN18 | +0.071 | 1909 | 340 | 1909 | 340 | 7/16 | 8/15 |
| MUC17 | -0.167 | 1909 | 353 | 1909 | 353 | 12/11 | 13/10 |
| MUCL3 | +0.065 | 1909 | 340 | 1909 | 340 | 8/15 | 8/15 |
| KRT20 | +0.176 | 1888 | 348 | 1886 | 348 | 8/15 | 13/10 |
| MUC2 | +0.027 | 1906 | 353 | 1906 | 353 | 12/11 | 11/12 |
| GSTM1 | +0.113 | 1863 | 345 | 1861 | 345 | 10/12 | 7/15 |
| CEACAM5 | -0.126 | 1887 | 352 | 1887 | 352 | 14/9 | 12/11 |
| CLCA1 | -0.047 | 1868 | 344 | 1868 | 344 | 7/15 | 13/9 |
| MUC16 | +0.157 | 1892 | 340 | 1890 | 340 | 13/10 | 9/14 |

**Rotation r6 — gse181273, contrôle KRT20 (verdict NON, seuil 20.69 %)**

| Flux analysé | ρ Spearman vs contrôle | F1 avant | F1 après | F2 avant | F2 après | D1 −/+ | D2 −/+ |
|---|---|---|---|---|---|---|---|
| PGC | -0.050 | 363 | 1863 | 363 | 1863 | 7/16 | 14/9 |
| REG4 | +0.169 | 360 | 1885 | 360 | 1885 | 14/9 | 11/12 |
| CLDN18 | +0.088 | 363 | 1899 | 363 | 1899 | 11/12 | 11/12 |
| MUC17 | +0.358 | 363 | 1886 | 363 | 1886 | 12/11 | 11/12 |
| MUCL3 | -0.040 | 363 | 1886 | 363 | 1886 | 11/12 | 8/15 |
| CR2 | +0.176 | 363 | 1894 | 363 | 1894 | 9/14 | 8/15 |
| MUC2 | +0.401 | 357 | 1879 | 357 | 1879 | 9/14 | 11/12 |
| GSTM1 | -0.019 | 360 | 1869 | 360 | 1865 | 18/5 | 13/10 |
| CEACAM5 | +0.201 | 363 | 1899 | 363 | 1899 | 10/13 | 15/8 |
| CLCA1 | +0.523 | 360 | 1841 | 360 | 1839 | 7/16 | 7/16 |
| MUC16 | +0.087 | 351 | 1879 | 351 | 1879 | 16/7 | 13/10 |

**Rotation r7 — gse181273, contrôle MUC2 (verdict NON, seuil 72.41 %)**

| Flux analysé | ρ Spearman vs contrôle | F1 avant | F1 après | F2 avant | F2 après | D1 −/+ | D2 −/+ |
|---|---|---|---|---|---|---|---|
| PGC | +0.099 | 1696 | 529 | 1696 | 529 | 9/14 | 10/13 |
| REG4 | +0.031 | 1727 | 533 | 1727 | 533 | 11/12 | 10/13 |
| CLDN18 | -0.140 | 1724 | 535 | 1724 | 535 | 15/8 | 13/10 |
| MUC17 | +0.310 | 1727 | 522 | 1727 | 522 | 9/14 | 12/11 |
| MUCL3 | -0.044 | 1715 | 535 | 1715 | 535 | 8/15 | 11/12 |
| CR2 | +0.027 | 1724 | 515 | 1724 | 515 | 10/13 | 9/14 |
| KRT20 | +0.401 | 1668 | 511 | 1668 | 511 | 14/9 | 13/10 |
| GSTM1 | -0.100 | 1699 | 502 | 1699 | 502 | 9/13 | 11/11 |
| CEACAM5 | +0.165 | 1715 | 535 | 1715 | 535 | 11/12 | 10/13 |
| CLCA1 | +0.294 | 1705 | 522 | 1705 | 520 | 12/11 | 9/14 |
| MUC16 | +0.174 | 1727 | 522 | 1727 | 522 | 13/10 | 10/13 |

**Rotation r8 — gse181273, contrôle GSTM1 (verdict NON, seuil 20.69 %)**

| Flux analysé | ρ Spearman vs contrôle | F1 avant | F1 après | F2 avant | F2 après | D1 −/+ | D2 −/+ |
|---|---|---|---|---|---|---|---|
| PGC | +0.092 | 340 | 1869 | 338 | 1869 | 9/14 | 13/10 |
| REG4 | +0.212 | 360 | 1899 | 360 | 1899 | 11/12 | 13/10 |
| CLDN18 | +0.179 | 351 | 1886 | 351 | 1886 | 8/15 | 15/8 |
| MUC17 | -0.036 | 363 | 1899 | 363 | 1899 | 9/14 | 12/11 |
| MUCL3 | -0.209 | 351 | 1882 | 351 | 1882 | 12/11 | 11/12 |
| CR2 | +0.113 | 363 | 1888 | 363 | 1888 | 6/17 | 7/16 |
| KRT20 | -0.019 | 360 | 1861 | 360 | 1861 | 9/14 | 8/15 |
| MUC2 | -0.100 | 363 | 1882 | 363 | 1882 | 12/11 | 11/12 |
| CEACAM5 | -0.106 | 363 | 1899 | 363 | 1899 | 12/11 | 12/11 |
| CLCA1 | -0.026 | 360 | 1874 | 360 | 1874 | 13/9 | 11/11 |
| MUC16 | -0.273 | 359 | 1892 | 355 | 1892 | 16/7 | 12/11 |

**Rotation r9 — gse181273, contrôle CEACAM5 (verdict NON, seuil 76.19 %)**

| Flux analysé | ρ Spearman vs contrôle | F1 avant | F1 après | F2 avant | F2 après | D1 −/+ | D2 −/+ |
|---|---|---|---|---|---|---|---|
| PGC | -0.093 | 1821 | 449 | 1821 | 449 | 13/10 | 16/7 |
| REG4 | +0.239 | 1826 | 459 | 1826 | 459 | 12/11 | 10/13 |
| CLDN18 | +0.342 | 1833 | 449 | 1833 | 449 | 10/13 | 13/10 |
| MUC17 | +0.508 | 1833 | 449 | 1833 | 449 | 15/8 | 12/11 |
| MUCL3 | +0.110 | 1835 | 461 | 1835 | 461 | 13/10 | 13/10 |
| CR2 | -0.126 | 1824 | 433 | 1824 | 433 | 10/11 | 8/13 |
| KRT20 | +0.201 | 1815 | 448 | 1815 | 448 | 10/12 | 13/9 |
| MUC2 | +0.165 | 1806 | 451 | 1806 | 449 | 13/10 | 13/10 |
| GSTM1 | -0.106 | 1807 | 415 | 1807 | 413 | 11/10 | 8/13 |
| CLCA1 | +0.196 | 1821 | 451 | 1821 | 451 | 11/12 | 12/11 |
| MUC16 | +0.176 | 1824 | 461 | 1824 | 461 | 14/9 | 16/7 |

**Rotation r10 — gse181273, contrôle CLCA1 (verdict FRAGILE, seuil 65.52 %)**

| Flux analysé | ρ Spearman vs contrôle | F1 avant | F1 après | F2 avant | F2 après | D1 −/+ | D2 −/+ |
|---|---|---|---|---|---|---|---|
| PGC | +0.244 | 1508 | 707 | 1508 | 707 | 9/14 | 10/13 |
| REG4 | +0.422 | 1529 | 733 | 1529 | 733 | 7/16 | 7/16 |
| CLDN18 | +0.222 | 1522 | 731 | 1520 | 731 | 9/14 | 8/15 |
| MUC17 | +0.375 | 1529 | 720 | 1529 | 720 | 11/12 | 14/9 |
| MUCL3 | -0.062 | 1529 | 733 | 1529 | 733 | 11/12 | 10/13 |
| CR2 | -0.047 | 1529 | 720 | 1529 | 720 | 8/15 | 14/9 |
| KRT20 | +0.523 | 1524 | 715 | 1524 | 715 | 8/15 | 14/9 |
| MUC2 | +0.294 | 1491 | 733 | 1491 | 733 | 10/13 | 12/11 |
| GSTM1 | -0.026 | 1517 | 704 | 1517 | 704 | 11/11 | 12/10 |
| CEACAM5 | +0.196 | 1521 | 733 | 1521 | 733 | 12/11 | 16/7 |
| MUC16 | -0.112 | 1529 | 733 | 1529 | 733 | 14/9 | 12/11 |

**Rotation r11 — gse181273, contrôle MUC16 (verdict NON, seuil 20.69 %)**

| Flux analysé | ρ Spearman vs contrôle | F1 avant | F1 après | F2 avant | F2 après | D1 −/+ | D2 −/+ |
|---|---|---|---|---|---|---|---|
| PGC | -0.311 | 360 | 1895 | 360 | 1893 | 15/8 | 16/7 |
| REG4 | -0.257 | 351 | 1897 | 351 | 1897 | 11/12 | 10/13 |
| CLDN18 | -0.124 | 363 | 1886 | 363 | 1886 | 11/12 | 9/14 |
| MUC17 | -0.074 | 363 | 1899 | 363 | 1899 | 13/10 | 9/14 |
| MUCL3 | +0.265 | 363 | 1875 | 363 | 1875 | 8/15 | 13/10 |
| CR2 | +0.157 | 348 | 1832 | 348 | 1832 | 8/15 | 10/13 |
| KRT20 | +0.087 | 360 | 1879 | 360 | 1879 | 11/12 | 12/11 |
| MUC2 | +0.174 | 357 | 1899 | 357 | 1899 | 9/14 | 12/11 |
| GSTM1 | -0.273 | 360 | 1824 | 360 | 1824 | 14/8 | 8/14 |
| CEACAM5 | +0.176 | 351 | 1886 | 351 | 1886 | 11/12 | 10/13 |
| CLCA1 | -0.112 | 363 | 1851 | 363 | 1845 | 12/11 | 11/12 |

**Rotation r12 — gse184585, contrôle PGC (verdict SOLIDE, seuil 47.50 %)**

| Flux analysé | ρ Spearman vs contrôle | F1 avant | F1 après | F2 avant | F2 après | D1 −/+ | D2 −/+ |
|---|---|---|---|---|---|---|---|
| REG4 | -0.093 | 1269 | 1441 | 1225 | 1395 | 14/13 | 11/16 |
| CLDN18 | +0.507 | 1289 | 1447 | 1241 | 1401 | 11/16 | 14/13 |
| MUC17 | +0.151 | 1293 | 1436 | 1249 | 1398 | 16/11 | 17/10 |
| MUCL3 | +0.386 | 1271 | 1434 | 1233 | 1398 | 11/16 | 12/15 |
| CR2 | -0.120 | 1289 | 1445 | 1247 | 1399 | 14/13 | 8/19 |
| KRT20 | -0.171 | 1287 | 1441 | 1245 | 1395 | 17/10 | 16/11 |
| MUC2 | +0.074 | 1273 | 1454 | 1235 | 1414 | 18/9 | 18/9 |
| GSTM1 | +0.292 | 1281 | 1441 | 1237 | 1399 | 18/9 | 15/12 |
| CEACAM5 | -0.165 | 1277 | 1450 | 1235 | 1408 | 13/14 | 11/16 |
| CLCA1 | -0.078 | 1284 | 1438 | 1236 | 1394 | 15/12 | 14/13 |
| MUC16 | -0.214 | 1293 | 1442 | 1245 | 1406 | 12/15 | 8/19 |

**Rotation r13 — gse184585, contrôle REG4 (verdict FRAGILE, seuil 82.50 %)**

| Flux analysé | ρ Spearman vs contrôle | F1 avant | F1 après | F2 avant | F2 après | D1 −/+ | D2 −/+ |
|---|---|---|---|---|---|---|---|
| PGC | -0.093 | 2360 | 349 | 2280 | 345 | 15/12 | 17/10 |
| CLDN18 | +0.345 | 2372 | 356 | 2316 | 356 | 15/12 | 10/17 |
| MUC17 | +0.429 | 2377 | 351 | 2291 | 345 | 17/10 | 17/10 |
| MUCL3 | +0.162 | 2387 | 349 | 2301 | 345 | 15/12 | 13/14 |
| CR2 | +0.154 | 2389 | 351 | 2305 | 345 | 12/15 | 16/11 |
| KRT20 | +0.317 | 2376 | 362 | 2290 | 358 | 16/11 | 18/9 |
| MUC2 | +0.064 | 2379 | 360 | 2301 | 358 | 12/15 | 14/13 |
| GSTM1 | +0.057 | 2361 | 351 | 2299 | 347 | 14/13 | 12/15 |
| CEACAM5 | +0.321 | 2384 | 350 | 2302 | 346 | 10/17 | 10/17 |
| CLCA1 | +0.336 | 2347 | 350 | 2269 | 348 | 12/15 | 15/12 |
| MUC16 | -0.027 | 2385 | 350 | 2309 | 348 | 11/16 | 11/16 |

**Rotation r14 — gse184585, contrôle CLDN18 (verdict SOLIDE, seuil 17.50 %)**

| Flux analysé | ρ Spearman vs contrôle | F1 avant | F1 après | F2 avant | F2 après | D1 −/+ | D2 −/+ |
|---|---|---|---|---|---|---|---|
| PGC | +0.507 | 338 | 2403 | 338 | 2317 | 13/14 | 12/15 |
| REG4 | +0.345 | 341 | 2386 | 341 | 2308 | 18/9 | 14/13 |
| MUC17 | +0.591 | 352 | 2392 | 352 | 2310 | 12/15 | 14/13 |
| MUCL3 | +0.608 | 346 | 2380 | 346 | 2290 | 12/15 | 11/16 |
| CR2 | -0.029 | 352 | 2396 | 352 | 2308 | 14/13 | 10/17 |
| KRT20 | -0.036 | 337 | 2394 | 335 | 2310 | 14/13 | 15/12 |
| MUC2 | -0.146 | 335 | 2391 | 335 | 2303 | 17/10 | 14/13 |
| GSTM1 | +0.144 | 340 | 2372 | 340 | 2308 | 11/16 | 10/17 |
| CEACAM5 | +0.319 | 340 | 2386 | 340 | 2308 | 17/10 | 17/10 |
| CLCA1 | -0.105 | 338 | 2369 | 338 | 2289 | 14/13 | 17/10 |
| MUC16 | -0.357 | 341 | 2398 | 341 | 2306 | 21/6 | 20/7 |

**Rotation r15 — gse184585, contrôle MUC17 (verdict SOLIDE, seuil 17.50 %)**

| Flux analysé | ρ Spearman vs contrôle | F1 avant | F1 après | F2 avant | F2 après | D1 −/+ | D2 −/+ |
|---|---|---|---|---|---|---|---|
| PGC | +0.151 | 352 | 2366 | 352 | 2280 | 12/15 | 15/12 |
| REG4 | +0.429 | 339 | 2399 | 339 | 2311 | 11/16 | 14/13 |
| CLDN18 | +0.591 | 352 | 2380 | 352 | 2296 | 12/15 | 13/14 |
| MUCL3 | +0.499 | 337 | 2380 | 337 | 2292 | 12/15 | 14/13 |
| CR2 | -0.073 | 341 | 2394 | 341 | 2304 | 15/12 | 17/10 |
| KRT20 | +0.208 | 339 | 2398 | 339 | 2312 | 12/15 | 16/11 |
| MUC2 | -0.035 | 352 | 2371 | 352 | 2293 | 14/13 | 9/18 |
| GSTM1 | +0.122 | 338 | 2385 | 338 | 2299 | 14/13 | 16/11 |
| CEACAM5 | +0.426 | 351 | 2380 | 351 | 2296 | 13/14 | 15/12 |
| CLCA1 | +0.099 | 352 | 2396 | 352 | 2310 | 14/13 | 17/10 |
| MUC16 | -0.163 | 341 | 2380 | 341 | 2294 | 14/13 | 17/10 |

**Rotation r16 — gse184585, contrôle MUCL3 (verdict SOLIDE, seuil 17.50 %)**

| Flux analysé | ρ Spearman vs contrôle | F1 avant | F1 après | F2 avant | F2 après | D1 −/+ | D2 −/+ |
|---|---|---|---|---|---|---|---|
| PGC | +0.386 | 350 | 2393 | 350 | 2305 | 11/16 | 18/9 |
| REG4 | +0.162 | 349 | 2373 | 349 | 2285 | 13/14 | 9/18 |
| CLDN18 | +0.608 | 352 | 2390 | 352 | 2302 | 11/16 | 14/13 |
| MUC17 | +0.499 | 352 | 2388 | 352 | 2298 | 10/17 | 15/12 |
| CR2 | -0.049 | 352 | 2393 | 352 | 2305 | 21/6 | 15/12 |
| KRT20 | -0.029 | 338 | 2385 | 338 | 2299 | 13/14 | 9/18 |
| MUC2 | -0.234 | 350 | 2365 | 350 | 2285 | 18/9 | 16/11 |
| GSTM1 | +0.288 | 341 | 2391 | 341 | 2305 | 16/11 | 11/16 |
| CEACAM5 | +0.281 | 334 | 2370 | 330 | 2294 | 14/13 | 13/14 |
| CLCA1 | -0.110 | 335 | 2362 | 335 | 2300 | 11/16 | 15/12 |
| MUC16 | -0.270 | 352 | 2381 | 352 | 2289 | 12/15 | 13/14 |

**Rotation r17 — gse184585, contrôle CR2 (verdict FRAGILE, seuil 28.57 %)**

| Flux analysé | ρ Spearman vs contrôle | F1 avant | F1 après | F2 avant | F2 après | D1 −/+ | D2 −/+ |
|---|---|---|---|---|---|---|---|
| PGC | -0.120 | 663 | 1930 | 659 | 1912 | 11/14 | 11/14 |
| REG4 | +0.154 | 655 | 1946 | 653 | 1930 | 9/16 | 13/12 |
| CLDN18 | -0.029 | 657 | 1929 | 653 | 1917 | 10/15 | 11/14 |
| MUC17 | -0.073 | 653 | 1915 | 651 | 1897 | 14/11 | 15/10 |
| MUCL3 | -0.049 | 656 | 1937 | 654 | 1927 | 9/16 | 10/15 |
| KRT20 | +0.220 | 668 | 1908 | 668 | 1890 | 11/14 | 10/15 |
| MUC2 | +0.047 | 670 | 1918 | 668 | 1908 | 15/10 | 13/12 |
| GSTM1 | -0.264 | 652 | 1925 | 646 | 1915 | 11/14 | 9/16 |
| CEACAM5 | +0.011 | 652 | 1915 | 652 | 1913 | 15/10 | 10/15 |
| CLCA1 | +0.170 | 655 | 1908 | 651 | 1902 | 9/16 | 11/14 |
| MUC16 | +0.173 | 668 | 1919 | 666 | 1903 | 14/11 | 11/14 |

**Rotation r18 — gse184585, contrôle KRT20 (verdict FRAGILE, seuil 17.50 %)**

| Flux analysé | ρ Spearman vs contrôle | F1 avant | F1 après | F2 avant | F2 après | D1 −/+ | D2 −/+ |
|---|---|---|---|---|---|---|---|
| PGC | -0.171 | 340 | 2400 | 340 | 2310 | 16/11 | 15/12 |
| REG4 | +0.317 | 341 | 2381 | 341 | 2289 | 13/14 | 8/19 |
| CLDN18 | -0.036 | 339 | 2397 | 339 | 2307 | 12/15 | 15/12 |
| MUC17 | +0.208 | 339 | 2382 | 339 | 2298 | 16/11 | 16/11 |
| MUCL3 | -0.029 | 346 | 2391 | 346 | 2307 | 13/14 | 17/10 |
| CR2 | +0.220 | 352 | 2388 | 352 | 2298 | 10/17 | 17/10 |
| MUC2 | +0.309 | 352 | 2390 | 352 | 2310 | 20/7 | 13/14 |
| GSTM1 | +0.037 | 338 | 2385 | 338 | 2303 | 15/12 | 13/14 |
| CEACAM5 | -0.101 | 335 | 2402 | 335 | 2314 | 12/15 | 15/12 |
| CLCA1 | +0.743 | 337 | 2369 | 335 | 2303 | 11/16 | 8/19 |
| MUC16 | +0.066 | 341 | 2381 | 341 | 2299 | 10/17 | 14/13 |

**Rotation r19 — gse184585, contrôle MUC2 (verdict SOLIDE, seuil 22.50 %)**

| Flux analysé | ρ Spearman vs contrôle | F1 avant | F1 après | F2 avant | F2 après | D1 −/+ | D2 −/+ |
|---|---|---|---|---|---|---|---|
| PGC | +0.074 | 508 | 2229 | 508 | 2149 | 12/15 | 14/13 |
| REG4 | +0.064 | 513 | 2242 | 513 | 2152 | 11/16 | 11/16 |
| CLDN18 | -0.146 | 511 | 2214 | 511 | 2138 | 15/12 | 16/11 |
| MUC17 | -0.035 | 511 | 2228 | 511 | 2144 | 10/17 | 13/14 |
| MUCL3 | -0.234 | 507 | 2236 | 507 | 2144 | 18/9 | 14/13 |
| CR2 | +0.047 | 514 | 2230 | 514 | 2146 | 14/13 | 13/14 |
| KRT20 | +0.309 | 501 | 2226 | 501 | 2154 | 15/12 | 15/12 |
| GSTM1 | -0.158 | 488 | 2215 | 488 | 2139 | 16/11 | 13/14 |
| CEACAM5 | -0.090 | 503 | 2226 | 503 | 2144 | 18/9 | 12/15 |
| CLCA1 | +0.529 | 501 | 2196 | 501 | 2118 | 15/12 | 16/11 |
| MUC16 | +0.122 | 499 | 2227 | 499 | 2139 | 10/17 | 11/16 |

**Rotation r20 — gse184585, contrôle GSTM1 (verdict FRAGILE, seuil 17.50 %)**

| Flux analysé | ρ Spearman vs contrôle | F1 avant | F1 après | F2 avant | F2 après | D1 −/+ | D2 −/+ |
|---|---|---|---|---|---|---|---|
| PGC | +0.292 | 352 | 2406 | 352 | 2316 | 10/17 | 8/19 |
| REG4 | +0.057 | 341 | 2387 | 341 | 2299 | 10/17 | 10/17 |
| CLDN18 | +0.144 | 352 | 2390 | 352 | 2304 | 16/11 | 9/18 |
| MUC17 | +0.122 | 340 | 2389 | 340 | 2305 | 13/14 | 19/8 |
| MUCL3 | +0.288 | 352 | 2367 | 352 | 2281 | 14/13 | 13/14 |
| CR2 | -0.264 | 348 | 2371 | 348 | 2285 | 6/21 | 9/18 |
| KRT20 | +0.037 | 337 | 2378 | 337 | 2298 | 12/15 | 11/16 |
| MUC2 | -0.158 | 350 | 2384 | 350 | 2300 | 11/16 | 16/11 |
| CEACAM5 | -0.202 | 350 | 2390 | 350 | 2310 | 11/16 | 16/11 |
| CLCA1 | +0.035 | 338 | 2365 | 338 | 2299 | 14/13 | 14/13 |
| MUC16 | -0.213 | 341 | 2382 | 341 | 2300 | 12/15 | 13/14 |

**Rotation r21 — gse184585, contrôle CEACAM5 (verdict FRAGILE, seuil 40.00 %)**

| Flux analysé | ρ Spearman vs contrôle | F1 avant | F1 après | F2 avant | F2 après | D1 −/+ | D2 −/+ |
|---|---|---|---|---|---|---|---|
| PGC | -0.165 | 1058 | 1668 | 1030 | 1614 | 14/13 | 12/15 |
| REG4 | +0.321 | 1038 | 1684 | 1006 | 1642 | 11/16 | 14/13 |
| CLDN18 | +0.319 | 1058 | 1673 | 1036 | 1627 | 14/13 | 12/15 |
| MUC17 | +0.426 | 1039 | 1670 | 1015 | 1632 | 12/15 | 11/16 |
| MUCL3 | +0.281 | 1064 | 1673 | 1036 | 1621 | 14/13 | 17/10 |
| CR2 | +0.011 | 1049 | 1671 | 1023 | 1637 | 14/13 | 10/17 |
| KRT20 | -0.101 | 1054 | 1674 | 1026 | 1622 | 13/14 | 11/16 |
| MUC2 | -0.090 | 1047 | 1680 | 1019 | 1622 | 18/9 | 14/13 |
| GSTM1 | -0.202 | 1058 | 1685 | 1032 | 1629 | 14/13 | 12/15 |
| CLCA1 | -0.228 | 1049 | 1671 | 1021 | 1613 | 15/12 | 11/16 |
| MUC16 | +0.204 | 1047 | 1679 | 1021 | 1617 | 8/19 | 9/18 |

**Rotation r22 — gse184585, contrôle CLCA1 (verdict FRAGILE, seuil 77.50 %)**

| Flux analysé | ρ Spearman vs contrôle | F1 avant | F1 après | F2 avant | F2 après | D1 −/+ | D2 −/+ |
|---|---|---|---|---|---|---|---|
| PGC | -0.078 | 2231 | 521 | 2147 | 515 | 12/15 | 9/18 |
| REG4 | +0.336 | 2202 | 513 | 2130 | 509 | 11/16 | 11/16 |
| CLDN18 | -0.105 | 2199 | 522 | 2115 | 520 | 14/13 | 14/13 |
| MUC17 | +0.099 | 2207 | 508 | 2143 | 506 | 14/13 | 16/11 |
| MUCL3 | -0.110 | 2205 | 512 | 2131 | 508 | 16/11 | 19/8 |
| CR2 | +0.170 | 2224 | 521 | 2140 | 515 | 14/13 | 17/10 |
| KRT20 | +0.743 | 2218 | 517 | 2136 | 511 | 14/13 | 15/12 |
| MUC2 | +0.529 | 2215 | 508 | 2135 | 506 | 12/15 | 9/18 |
| GSTM1 | +0.035 | 2213 | 507 | 2135 | 505 | 14/13 | 12/15 |
| CEACAM5 | -0.228 | 2202 | 513 | 2132 | 509 | 11/16 | 16/11 |
| MUC16 | +0.041 | 2234 | 514 | 2152 | 510 | 16/11 | 17/10 |

**Rotation r23 — gse184585, contrôle MUC16 (verdict NON, seuil 20.93 %)**

| Flux analysé | ρ Spearman vs contrôle | F1 avant | F1 après | F2 avant | F2 après | D1 −/+ | D2 −/+ |
|---|---|---|---|---|---|---|---|
| PGC | -0.214 | 534 | 2267 | 534 | 2245 | 12/15 | 11/16 |
| REG4 | -0.027 | 534 | 2185 | 534 | 2163 | 15/11 | 14/12 |
| CLDN18 | -0.357 | 534 | 2262 | 534 | 2240 | 10/17 | 17/10 |
| MUC17 | -0.163 | 534 | 2250 | 534 | 2228 | 10/17 | 12/15 |
| MUCL3 | -0.270 | 517 | 2269 | 517 | 2247 | 14/13 | 12/15 |
| CR2 | +0.173 | 534 | 2270 | 534 | 2248 | 13/14 | 14/13 |
| KRT20 | +0.066 | 517 | 2253 | 517 | 2231 | 11/16 | 17/10 |
| MUC2 | +0.122 | 517 | 2268 | 517 | 2246 | 13/14 | 12/15 |
| GSTM1 | -0.213 | 517 | 2251 | 517 | 2229 | 13/14 | 18/9 |
| CEACAM5 | +0.204 | 534 | 2270 | 534 | 2248 | 13/14 | 17/10 |
| CLCA1 | +0.041 | 381 | 2268 | 381 | 2246 | 14/13 | 14/13 |
