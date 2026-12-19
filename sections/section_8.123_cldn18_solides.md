### 8.123 CLDN18 comme contrôle sur les paires SOLIDES, avec bras couple REG4 : CLDN18 tient sur les 5 cohortes indépendantes (5 SOLIDE), REG4 aussi (5 SOLIDE), le bras secondaire donne 1 SOLIDE (IMMUNE) et 1 FRAGILE (PARP) ; registre ordinaire inchangé 8/20 (18 décembre 2026)

## Verdict d'abord

**En une phrase simple : quand on range les tumeurs par CLDN18 croissant au lieu de les ranger par KRAS, la structure que le pipeline mesure survit sur les cinq cohortes indépendantes déjà solides — CLDN18 n'était donc pas seulement un sauvetage des deux paires fragiles de §8.122, c'est un ordre qui porte la structure en général.**

Le détail du verdict, rotation par rotation (règle gelée §8.93 §4, plancher 0,07, 200 nuls par rotation) :

| Rotation | Cohorte | Contrôle | Réel (maxsep) | Médiane des nuls | p95 des nuls | Nuls sous le plancher | Rang /201 | Verdict |
|---|---|---|---|---|---|---|---|---|
| 0 | tcga_v4 (n=178) | CLDN18 | 0,8709 | 0,1817 | 0,2605 | 200/200 (100,0 %) | 201 | **SOLIDE** |
| 1 | icgc (n=70) | CLDN18 | 0,6334 | 0,2526 | 0,3388 | 200/200 (100,0 %) | 201 | **SOLIDE** |
| 2 | gse57495 (n=63) | CLDN18 | 0,8955 | 0,2567 | 0,4101 | 200/200 (100,0 %) | 201 | **SOLIDE** |
| 3 | gse313117 (n=79) | CLDN18 | 0,4957 | 0,2420 | 0,3388 | 200/200 (100,0 %) | 201 | **SOLIDE** |
| 4 | gse310252 (n=118) | CLDN18 | 0,8566 | 0,2082 | 0,2983 | 200/200 (100,0 %) | 201 | **SOLIDE** |
| 5 | tcga_v4 (n=178) | REG4 | 0,6875 | 0,1855 | 0,2703 | 200/200 (100,0 %) | 201 | **SOLIDE** |
| 6 | icgc (n=70) | REG4 | 0,5885 | 0,2380 | 0,3333 | 200/200 (100,0 %) | 201 | **SOLIDE** |
| 7 | gse57495 (n=63) | REG4 | 0,8121 | 0,2559 | 0,3902 | 200/200 (100,0 %) | 201 | **SOLIDE** |
| 8 | gse313117 (n=79) | REG4 | 0,5125 | 0,2457 | 0,3450 | 200/200 (100,0 %) | 201 | **SOLIDE** |
| 9 | gse310252 (n=118) | REG4 | 0,8174 | 0,2077 | 0,2942 | 200/200 (100,0 %) | 201 | **SOLIDE** |
| 10 | immune_tcga (n=178) | CLDN18 | 0,5686 | 0,1907 | 0,3309 | 200/200 (100,0 %) | 201 | **SOLIDE** |
| 11 | parp_tcga (n=178) | CLDN18 | 0,2779 | 0,1823 | 0,2466 | 156/200 (78,0 %) | 196 | **FRAGILE** |

Ce que ces chiffres veulent dire, et ce qu'ils ne veulent pas dire :

- **Bras primaire CLDN18 (rotations 0–4) : 5 SOLIDE sur 5.** Sur chaque cohorte, le réel est au-dessus des 200 nuls (rang 201/201) et les 200 nuls sont sous le plancher (écart réel − nul > 0,07 contre 200/200). Selon la lecture gelée avant les runs, c'est la première des deux lectures possibles : CLDN18 porte la structure en général ; le couple (KRAS, CLDN18) devient une paire d'ordres de référence. La lecture inverse (effet CLDN18 propre aux deux paires fragiles de §8.122) est écartée par ces données.
- **Bras couple REG4 (rotations 5–9) : 5 SOLIDE sur 5.** REG4, qui était FRAGILE sur les deux paires de §8.122, tient ici sur les cinq cohortes solides, lui aussi à 200/200 sous le plancher et rang 201/201 partout. Les deux loupes appariées (CLDN18 et REG4) donnent donc le même verdict sur chaque cohorte primaire ; elles diffèrent par leurs seuils et leurs F1/F2, lus paire par paire plus bas — c'est de l'information de chaîne, pas un désaccord.
- **Bras secondaire (rotations 10–11, même cohorte TCGA que la rotation 0, descriptif et non indépendant) : IMMUNE SOLIDE, PARP FRAGILE.** L'ordre CLDN18 structure aussi les flux immunitaires de la même cohorte (réel 0,5686, 200/200). Sur les flux PARP, le réel (0,2779) est au-dessus du p95 des nuls (0,2466) et au rang 196/201, mais seuls 156/200 nuls (78,0 %) sont sous le plancher : la queue des nuls mord le plancher, verdict FRAGILE. Ces deux rotations ne comptent jamais comme des cohortes supplémentaires.
- **Registre ordinaire inchangé : 8 SOLIDES / 20 paires.** Les rotations analysent des paires existantes, elles ne re-jugent pas les paires. Aucun remède n'est démontré par ce lot ; le seuil ne prédit pas la réponse thérapeutique (§8.112, non retesté ici). Aucune affirmation clinique.
- **Vérification indépendante : écart 0.** Les 2 412 scores ont été ré-extraits par un chemin indépendant (percentiles écrits à la main, Spearman par scipy) : 0 écart sur maxsep, MC, verdicts, rangs et comptes ; 0 écart de percentile. Le lot est complet : 12 réels + 2 400 nuls, aucun manquant.

## Guide de lecture

Cette section répond à une question précise, écrite avant les runs : sur les paires déjà SOLIDES sous l'ordre KRAS (`step`), la structure survit-elle quand l'ordre de contrôle devient CLDN18 ? Chaque rotation range les échantillons d'une cohorte par le flux de contrôle croissant (CLDN18 ou REG4), retire ce flux des flux analysés, puis le pipeline v6.2 mesure s'il existe un pas (un seuil) le long de cet ordre. Le réel est jugé contre 200 nuls : les mêmes données avec les lignes permutées au hasard (le contrôle reste en place, la structure ordonnée est brisée). Si le réel dépasse presque tous les nuls d'au moins 0,07, la structure tient sous cet ordre ; sinon, elle dépend de l'ordre KRAS.

Glossaire (les mots utilisés dans cette section) :

- **Rotation** : une cohorte + un flux de contrôle. Ici 12 rotations : 5 cohortes × 2 contrôles (CLDN18, REG4) + 2 bras secondaires TCGA.
- **Contrôle** : le flux qui sert d'axe d'ordre (les échantillons sont triés par lui). Il n'est jamais parmi les flux analysés (règle du 21 nov. 2026).
- **maxsep** : le score principal du pipeline, la séparation maximale mesurée au meilleur seuil. Plus il est haut, plus le pas mesuré est marqué.
- **Nul** : une copie des données où les lignes entières sont permutées au hasard ; il garde les mêmes valeurs, il brise seulement l'ordre. 200 nuls par rotation, graines fraîches 18001–20400.
- **Plancher 0,07** : l'écart minimal exigé entre le réel et un nul pour compter ce nul comme « sous le plancher ». SOLIDE exige au moins 190/200 nuls sous le plancher ET un réel au-dessus du p95 des nuls.
- **p95 / médiane des nuls** : le 95e percentile et la médiane des 200 scores nuls — où se situe le réel dans la distribution des hasards.
- **Rang /201** : la place du réel parmi les 200 nuls + lui-même. Rang 201 = le réel est au-dessus des 200 nuls.
- **Seuil** : la position du pas le long de l'axe d'ordre, en % de progression (et en valeur brute du contrôle). Deux contrôles qui seuillent à des endroits différents racontent une chaîne causale possible, pas une erreur.
- **F1 / F2** : la vitesse (dérivée première) et la courbure (dérivée seconde) des trajectoires d'estimateurs ; comptées avant et après le seuil, elles disent si la réaction des estimateurs se concentre après le pas.
- **MC** : un score secondaire composite (0,3·stabilisation + 0,3·stabilité + 0,2·robustesse + 0,2·netteté). Il ne décide jamais seul ; quand il contredit maxsep, la discordance est nommée.
- **Δρ médian (delta_rho)** : la corrélation de Spearman médiane entre chaque flux analysé et le contrôle — un test direct compagnon, qui ne décide pas du verdict.
- **SOLIDE / FRAGILE / NON** : les trois verdicts de la règle gelée §8.93 §4. SOLIDE : réel > p95 et ≥ 95 % des nuls sous le plancher. FRAGILE : réel au-dessus de la médiane mais la queue des nuls mord le plancher (50–95 %), ou réel ≤ p95. NON : réel ≤ médiane ou < 50 % sous le plancher.
- **step** : l'ordre KRAS d'origine des paires (le point de comparaison, réutilisé tel quel, aucun re-run).

## Ce qui a été fait

**Protocole gelé avant les runs** : `PROTOCOL_8123_cldn18_solides.md`, SHA-256 `5da635016403e5b1486275401cda585d64bf1d728e47e6a90304483346fd38c2`, gelé le 18 décembre 2026 à 06h22 EST sur le mot de Zackary (06h19 : « Gèle §8.123 avec le bras couple REG4 (12 rotations, 2 412 runs) et lance la construction »). Aucun paramètre n'a changé après les résultats.

**Question et lectures gelées** (§0 du protocole) : CLDN18 SOLIDE sur la plupart des cohortes indépendantes → CLDN18 porte la structure en général, le couple (KRAS, CLDN18) devient une paire d'ordres de référence. CLDN18 NON/FRAGILE sur les SOLIDES → son effet §8.122 est spécifique aux deux FRAGILES, c'est l'ordre KRAS qui porte le pas. Dans tous les cas, registre ordinaire inchangé (8/20), lecture en chaîne causale sans consensus exigé.

**Rotations** : 0–4 = CLDN18 sur TCGA_v4 (n=178), ICGC (n=70), GSE57495 (n=63, 11 flux, GSTM1 absent — nommé), GSE313117 (n=79), GSE310252 (n=118) ; 5–9 = REG4 sur les mêmes cohortes dans le même ordre ; 10–11 = CLDN18 importé (joint par code-barres d'échantillon, correction d'alignement §1.3 du protocole) sur les flux immunitaires (IMMUNE_TCGA) et PARP (PARP_TCGA) de la même cohorte TCGA. CLDN18 n'a aucune valeur égale sur les 5 cohortes primaires ; REG4 a 4 égalités sur GSE313117 et 3 sur GSE310252 (tri stable, l'ordre d'origine est hérité aux égalités — limite nommée d'avance pour les rotations 8 et 9). Cibles du pipeline : PGC (rotations 0–9), CD8A (rotation 10), PARP1 (rotation 11).

**Runs** : 2 412 au total = 12 réels + 2 400 nuls (200 par rotation, graines 18001 + r×200 à 18200 + r×200, fraîches et sans recouvrement avec §8.122). Lieux : 2 340 nuls sur GitHub Actions (run 50285632563, workflow `pipeline-nulls-lot-8123-rotations`, déclenché le 18 déc. 2026 à 06h27 EST, commit f569be3 ; porte d'équivalence passée en 2m2s ; 157/157 jobs réussis, 0 échoué ; 156/156 artefacts) + 72 runs locaux (12 réels + ancre de 5 graines par rotation pour le contrôle d'équivalence de lieu). Pipeline v6.2 fast inchangé (SHA-256 `f07567c4…`), builder de nuls gelé `build_null_894.py` (SHA-256 `298a7791…`).

**Incidents nommés (aucun score affecté, aucun run refait)** : (1) le téléchargement des 156 artefacts a d'abord été bloqué après 3 fichiers par un quota disque du home atteint (« Disk quota exceeded » sur toutes les écritures de /home/hatch) ; levé en supprimant 5 sessions anciennes de téléchargements navigateur redondantes (~8 Go de copies de transport de campagnes déjà consolidées et publiées ; les contenus extraits restent dans pdac-v6), puis les 156 artefacts ont été téléchargés en 8 lots vérifiés un par un (156/156 uniques, intégrité zip vérifiée, 2 340/2 340 dossiers). (2) L'ancre locale a perdu un run sur le même quota (s20004, rc=120) puis l'a récupéré à la relance ; ancre terminée 72/72 le 18 déc. à 20:15:44 UTC, aucun run terminé refait (le lanceur saute tout run dont `master_results.json` existe). (3) Plusieurs redémarrages machine pendant le lot, repris sans perte par le lanceur reprenable.

**Extraction et vérification** : `extract_8123.py` refuse un lot incomplet (2 412 scores exigés) ; `verify_8123_independent.py` ré-extrait par un chemin indépendant : 2 412/2 412 scores vérifiés, écart 0 sur maxsep/MC/verdicts/rangs/comptes, 0 écart de percentile. Les lignes de comparaison `step` sont réutilisées telles quelles (§8.98 pour TCGA_v4/ICGC/GSE57495/IMMUNE/PARP, valeurs publiées arrondies à 4 décimales ; §8.105 pour GSE313117 ; §8.110 pour GSE310252), aucun re-run KRAS ; le seuil `step` de chaque paire est lu dans le run réel d'origine, accepté seulement après vérification d'identité (CSV source gelé, contrôle `step`, maxsep égal au réel publié) — identité vérifiée pour les 7 paires.

## Résultats — les 12 verdicts

| Rot. | Cohorte (n) | Contrôle | Réel | Médiane nuls | p95 nuls | min–max nuls | Sous plancher | Rang | Seuil % | Seuil (valeur brute du contrôle) | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | tcga_v4 (178) | CLDN18 | 0,8709 | 0,1817 | 0,2605 | 0,0864–0,3126 | 200/200 (100,0 %) | 201/201 | 10,87 | 3,5473 | **SOLIDE** |
| 1 | icgc (70) | CLDN18 | 0,6334 | 0,2526 | 0,3388 | 0,1519–0,4303 | 200/200 (100,0 %) | 201/201 | 17,65 | 8,8163 | **SOLIDE** |
| 2 | gse57495 (63) | CLDN18 | 0,8955 | 0,2567 | 0,4101 | 0,1241–0,5139 | 200/200 (100,0 %) | 201/201 | 30,00 | 9,9466 | **SOLIDE** |
| 3 | gse313117 (79) | CLDN18 | 0,4957 | 0,2420 | 0,3388 | 0,0696–0,4012 | 200/200 (100,0 %) | 201/201 | 17,95 | 15,3353 | **SOLIDE** |
| 4 | gse310252 (118) | CLDN18 | 0,8566 | 0,2082 | 0,2983 | 0,0734–0,3921 | 200/200 (100,0 %) | 201/201 | 35,00 | 9,1877 | **SOLIDE** |
| 5 | tcga_v4 (178) | REG4 | 0,6875 | 0,1855 | 0,2703 | 0,0891–0,3310 | 200/200 (100,0 %) | 201/201 | 11,96 | 8,6756 | **SOLIDE** |
| 6 | icgc (70) | REG4 | 0,5885 | 0,2380 | 0,3333 | 0,1343–0,4276 | 200/200 (100,0 %) | 201/201 | 58,82 | 1,7809 | **SOLIDE** |
| 7 | gse57495 (63) | REG4 | 0,8121 | 0,2559 | 0,3902 | 0,1449–0,5397 | 200/200 (100,0 %) | 201/201 | 48,39 | 3,9878 | **SOLIDE** |
| 8 | gse313117 (79) | REG4 | 0,5125 | 0,2457 | 0,3450 | 0,1325–0,3833 | 200/200 (100,0 %) | 201/201 | 74,36 | 41,1433 | **SOLIDE** |
| 9 | gse310252 (118) | REG4 | 0,8174 | 0,2077 | 0,2942 | 0,1056–0,4008 | 200/200 (100,0 %) | 201/201 | 31,67 | 7,5948 | **SOLIDE** |
| 10 | immune_tcga (178) | CLDN18 | 0,5686 | 0,1907 | 0,3309 | 0,0629–0,3906 | 200/200 (100,0 %) | 201/201 | 89,13 | -7,7711 | **SOLIDE** |
| 11 | parp_tcga (178) | CLDN18 | 0,2779 | 0,1823 | 0,2466 | 0,0600–0,3099 | 156/200 (78,0 %) | 196/201 | 10,87 | -1,9697 | **FRAGILE** |

Lecture des résultats, cohorte par cohorte :

- **TCGA_v4 (rotations 0 CLDN18, 5 REG4)** : CLDN18 réel 0,8709 (médiane des nuls 0,1817, p95 0,2605) et REG4 réel 0,6875 (médiane 0,1855, p95 0,2703), tous deux 200/200 et rang 201. Sous `step`, la paire était SOLIDE (réel 0,4623, §8.98). Les deux contrôles portent un pas plus marqué que l'ordre KRAS sur cette cohorte ; CLDN18 le porte le plus fort des trois ordres.
- **ICGC (rotations 1, 6)** : CLDN18 0,6334 et REG4 0,5885, 200/200 chacun. Sous `step`, ICGC était le SOLIDE le plus juste de §8.98 (0,4080, 191/200, un seul nul de marge) ; sous CLDN18 comme sous REG4, la marge devient pleine (200/200).
- **GSE57495 (rotations 2, 7)** : CLDN18 0,8955 et REG4 0,8121, 200/200 chacun — les réels les plus hauts du bras primaire après TCGA_v4. Sous `step` : 0,6381, 200/200. Jeu de 11 flux (GSTM1 absent), 10 flux analysés après retrait du contrôle.
- **GSE313117 (rotations 3, 8)** : CLDN18 0,4957 et REG4 0,5125, 200/200 chacun — les réels les plus bas du bras primaire, mais toujours au-dessus des 200 nuls avec pleine marge au plancher. Sous `step` : 0,4261 (§8.105). REG4 y a 4 valeurs égales (limite nommée) ; le verdict tient malgré l'héritage d'ordre aux égalités.
- **GSE310252 (rotations 4, 9)** : CLDN18 0,8566 et REG4 0,8174, 200/200 chacun. Sous `step` : 0,4090 (§8.110). REG4 y a 3 valeurs égales.
- **IMMUNE_TCGA (rotation 10, secondaire)** : 0,5686, 200/200, rang 201 — l'ordre CLDN18 structure aussi les 12 flux immunitaires de la même cohorte. Sous `step` : 0,5309, 200/200.
- **PARP_TCGA (rotation 11, secondaire)** : 0,2779, rang 196/201, mais 156/200 seulement sous le plancher → FRAGILE. Cinq nuls dépassent le réel (le plus haut : 0,2915, graine 20249) et 44 nuls sont à moins de 0,07 du réel (liste en annexe B). Sous `step`, PARP était SOLIDE (0,3680, 194/200) : sur les flux de réparation ADN, c'est l'ordre KRAS qui porte le pas le plus nettement, l'ordre CLDN18 le porte faiblement. Même cohorte que la rotation 0 : ce contraste dit quelque chose sur les flux PARP sous l'ordre CLDN18, pas sur une cohorte indépendante.

## Seuils et ordre de réaction (chaîne causale)

Le seuil dit où, le long de l'axe d'ordre, le pas se situe. Trois ordres sont comparés par cohorte : `step` (KRAS, réutilisé), CLDN18 et REG4. Les F1/F2 comptent les phases des trajectoires d'estimateurs avant et après le seuil (totaux sur les flux analysés) : une concentration après le seuil dit que la réaction des estimateurs suit le pas.

| Cohorte | Seuil step % | Seuil CLDN18 % | Seuil REG4 % | F1 avant/après (CLDN18) | F2 avant/après (CLDN18) | F1 avant/après (REG4) | F2 avant/après (REG4) |
|---|---|---|---|---|---|---|---|
| tcga_v4 | 10,87 | 10,87 | 11,96 | 3263/32031 | 3262/32016 | 3925/31425 | 3923/31407 |
| icgc | 70,59 | 17,65 | 58,82 | 3387/24614 | 3387/24612 | 16732/11258 | 16732/11250 |
| gse57495 | 29,03 | 30,00 | 48,39 | 6236/16768 | 6236/16766 | 10973/11727 | 10973/11727 |
| gse313117 | 17,95 | 17,95 | 74,36 | 3892/24421 | 3812/23795 | 21979/6355 | 21409/6153 |
| gse310252 | 13,33 | 35,00 | 31,67 | 10605/20847 | 10595/20829 | 9498/21946 | 9490/21926 |

Cascades des cinq seuils (T−2, T−1, T0, T+1, T+2 en % ; T0 = seuil central Monte Carlo) :

| Rotation | T−2 | T−1 | T0 | T+1 | T+2 | F1 vitesse max | F2 courbure max |
|---|---|---|---|---|---|---|---|
| r0 tcga_v4 CLDN18 | 4,26 | 46,59 | 84,42 | 91,14 | 91,14 | 1,4852 | 1,0937 |
| r1 icgc CLDN18 | 2,81 | 16,87 | 64,21 | 92,84 | 100,00 | 0,2763 | 0,0886 |
| r2 gse57495 CLDN18 | 0,00 | 31,25 | 60,42 | 64,98 | 100,00 | 0,2021 | 0,0568 |
| r3 gse313117 CLDN18 | 23,63 | 68,33 | 72,13 | 75,93 | 78,46 | 56,7062 | 18,8319 |
| r4 gse310252 CLDN18 | 19,06 | 82,66 | 88,97 | 92,12 | 99,21 | 0,3908 | 0,2394 |
| r5 tcga_v4 REG4 | 0,00 | 74,61 | 98,44 | 100,00 | 100,00 | 1,7386 | 0,8868 |
| r6 icgc REG4 | 0,00 | 9,84 | 14,06 | 45,73 | 45,73 | 0,3036 | 0,0900 |
| r7 gse57495 REG4 | 0,00 | 1,69 | 4,69 | 64,98 | 64,98 | 0,3103 | 0,0591 |
| r8 gse313117 REG4 | 24,87 | 78,46 | 82,26 | 86,07 | 86,07 | 74,3280 | 23,5702 |
| r9 gse310252 REG4 | 0,00 | 6,63 | 85,03 | 88,18 | 88,18 | 0,7040 | 0,3080 |
| r10 immune_tcga CLDN18 | 0,00 | 3,19 | 6,39 | 33,67 | 33,67 | 0,6173 | 0,2858 |
| r11 parp_tcga CLDN18 | 0,00 | 3,19 | 22,63 | 77,34 | 77,34 | 0,1083 | 0,0860 |

Lecture de la chaîne, cohorte par cohorte (aucun consensus exigé ; chaque loupe est jugée sur sa propre preuve) :

- **tcga_v4** : ordre des seuils du plus précoce au plus tardif : step 10,87 % = CLDN18 10,87 % (à égalité sur la grille des seuils) < REG4 11,96 %.
- **icgc** : ordre des seuils du plus précoce au plus tardif : CLDN18 17,65 % < REG4 58,82 % < step 70,59 %.
- **gse57495** : ordre des seuils du plus précoce au plus tardif : step 29,03 % < CLDN18 30,00 % < REG4 48,39 %.
- **gse313117** : ordre des seuils du plus précoce au plus tardif : step 17,95 % = CLDN18 17,95 % (à égalité sur la grille des seuils) < REG4 74,36 %.
- **gse310252** : ordre des seuils du plus précoce au plus tardif : step 13,33 % < REG4 31,67 % < CLDN18 35,00 %.

Sur les cinq cohortes, les trois ordres seuillent tous (chaque rotation est SOLIDE) mais pas au même endroit : la position du pas dépend de la loupe, ce qui est exactement la lecture en chaîne causale du protocole — plusieurs seuils critiques peuvent se succéder, un contrôle qui seuille avant un autre n'est pas faux. Deux égalités de grille sont nommées : sur TCGA_v4 et GSE313117, le seuil CLDN18 tombe exactement sur le seuil `step` (10,87 % et 17,95 %) — les deux ordres y placent le pas au même point de la grille, avec des réels différents (CLDN18 plus marqué). Sur ICGC, l'ordre s'inverse : CLDN18 seuille tôt (17,65 %), REG4 au milieu (58,82 %), `step` tard (70,59 %) — la cohorte où `step` était le SOLIDE le plus juste de §8.98 est celle où CLDN18 seuille le plus tôt et le plus nettement (200/200 contre 191/200). Les F1/F2 avant/après suivent la position du seuil : sous CLDN18, les phases se concentrent après le seuil sur les cinq cohortes (par exemple TCGA_v4 : 3 263 avant / 32 031 après en F1) ; sous REG4, quand le seuil est tardif, la majorité des phases est mécaniquement avant le seuil (ICGC : 16 732 avant / 11 258 après ; GSE313117 : 21 979 avant / 6 355 après) — c'est la signature d'un pas tardif le long de l'axe REG4, pas une absence de réaction : le verdict REG4 reste SOLIDE à 200/200 sur ces cohortes. Détail par flux en annexe A.

Bras secondaire : IMMUNE (r10) seuil CLDN18 89,13 % contre seuil step 79,35 % ; PARP (r11) seuil CLDN18 10,87 % contre seuil step 35,87 %. Le pas PARP sous CLDN18 est précoce et faible (réel 0,2779) ; sous KRAS il est plus tardif et plus marqué (0,3680).

## MC secondaire et discordances

MC ne décide jamais seul ; il est rapporté pour nommer les discordances avec maxsep.

| Rot. | MC réel | Médiane MC nuls | p95 MC nuls | Nuls MC ≥ réel | Verdict maxsep | Lecture MC |
|---|---|---|---|---|---|---|
| 0 | 0,4257 | 0,3303 | 0,4640 | 18/200 | SOLIDE | concordant en direction |
| 1 | 0,3913 | 0,3370 | 0,3582 | 5/200 | SOLIDE | concordant en direction |
| 2 | 0,4252 | 0,3390 | 0,4460 | 11/200 | SOLIDE | concordant en direction |
| 3 | 0,3809 | 0,3384 | 0,4946 | 32/200 | SOLIDE | discordance nommée : MC ne sépare pas, maxsep sépare (200/200) |
| 4 | 0,4226 | 0,3335 | 0,4195 | 10/200 | SOLIDE | concordant en direction |
| 5 | 0,4015 | 0,3311 | 0,4677 | 25/200 | SOLIDE | discordance nommée : MC ne sépare pas, maxsep sépare (200/200) |
| 6 | 0,3862 | 0,3358 | 0,3651 | 7/200 | SOLIDE | concordant en direction |
| 7 | 0,4154 | 0,3382 | 0,4389 | 11/200 | SOLIDE | concordant en direction |
| 8 | 0,3745 | 0,3371 | 0,5034 | 18/200 | SOLIDE | concordant en direction |
| 9 | 0,4160 | 0,3332 | 0,4306 | 15/200 | SOLIDE | concordant en direction |
| 10 | 0,3857 | 0,3412 | 0,5296 | 61/200 | SOLIDE | discordance nommée : MC ne sépare pas, maxsep sépare (200/200) |
| 11 | 0,5402 | 0,3302 | 0,4833 | 0/200 | FRAGILE | discordance inverse nommée : MC sépare (0 nul au-dessus), maxsep ne sépare pas au plancher |

Deux discordances méritent d'être lues : (1) la rotation 10 (IMMUNE, SOLIDE en maxsep à 200/200) a 61/200 nuls dont le MC dépasse le MC réel — le composite MC ne voit pas le pas que maxsep voit, sur les flux immunitaires ; (2) la rotation 11 (PARP, FRAGILE en maxsep) a 0/200 nul MC au-dessus du réel — le MC y sépare ce que maxsep ne sépare pas au plancher. Dans les deux cas, le verdict gelé repose sur maxsep ; les discordances sont des propriétés des deux scores sur ces flux, rapportées sans les moyenner.

## Batterie complète par rotation

| Rot. | Δρ médian | Flux positifs | Delta (tension) | Falsification significative | L7a direction (confiance) | L7b | Diagnostic bruit | Régime dominant |
|---|---|---|---|---|---|---|---|---|
| 0 | 0,2151 | 9/11 | 3,8619 | True (Δ=0,8125) | up (0,4121) | FRAGILE | Proxy de variance modéré - Plusieurs flux agissent comme proxies de variance résiduelle (proxy variance : True) | divergence |
| 1 | 0,1612 | 9/11 | 1,3877 | False (Δ=0,0921) | up (0,3075) | FRAGILE | Scores proxy complets indisponibles (proxy variance : False) | criticality |
| 2 | 0,4620 | 9/10 | 1,3497 | False (Δ=0,3873) | down (0,1870) | FRAGILE | Scores proxy complets indisponibles (proxy variance : False) | criticality |
| 3 | 0,2708 | 9/11 | 1,4689 | True (Δ=1,0439) | up (0,3345) | FRAGILE | Scores proxy complets indisponibles (proxy variance : False) | criticality |
| 4 | 0,2888 | 8/11 | 2,0435 | False (Δ=0,2611) | up (0,3022) | FRAGILE | Proxy de variance modéré - Plusieurs flux agissent comme proxies de variance résiduelle (proxy variance : True) | criticality |
| 5 | 0,3811 | 9/11 | 4,2643 | True (Δ=0,8053) | down (0,1797) | FRAGILE | Proxy de variance modéré - Plusieurs flux agissent comme proxies de variance résiduelle (proxy variance : True) | divergence |
| 6 | 0,3664 | 9/11 | 1,4051 | False (Δ=0,0500) | down (0,1928) | FRAGILE | Scores proxy complets indisponibles (proxy variance : False) | criticality |
| 7 | 0,4646 | 9/10 | 1,4228 | False (Δ=0,3029) | down (0,2060) | FRAGILE | Scores proxy complets indisponibles (proxy variance : False) | criticality |
| 8 | 0,3713 | 9/11 | 1,5312 | True (Δ=1,0455) | up (0,3349) | FRAGILE | Scores proxy complets indisponibles (proxy variance : False) | criticality |
| 9 | 0,4143 | 10/11 | 2,0432 | False (Δ=0,1644) | down (0,1914) | FRAGILE | Proxy de variance modéré - Plusieurs flux agissent comme proxies de variance résiduelle (proxy variance : True) | criticality |
| 10 | -0,1713 | 1/12 | 4,2618 | True (Δ=0,9117) | up (0,1779) | FRAGILE | Proxy de variance modéré - Plusieurs flux agissent comme proxies de variance résiduelle (proxy variance : True) | divergence |
| 11 | 0,0338 | 8/12 | 4,2246 | True (Δ=0,8327) | up (0,3570) | FRAGILE | Proxy de variance modéré - Plusieurs flux agissent comme proxies de variance résiduelle (proxy variance : True) | divergence |

Signatures dominantes Q1–Q6 (top 1 par question, réel de chaque rotation ; le détail complet des 29 estimateurs × flux est dans `extraction_8123.json`) :

| Rot. | Q1 Calme/Chaos | Q2 Tension/Seuil | Q3 Agressivité | Q4 Persistance | Q5 Actif/Réceptif | Q6 Échelle |
|---|---|---|---|---|---|---|
| 0 | MUC17_Lyapunov | CR2_Fisher | MUC17_Lyapunov | REG4_Higuchi | — | — |
| 1 | GSTM1_CorrelationD2 | PGC_InformationD1 | GSTM1_CorrelationD2 | MUC17_Higuchi | — | — |
| 2 | PGC_SampleEn | REG4_PCAIntrinsic | PGC_SampleEn | KRT20_Higuchi | — | — |
| 3 | MUCL3_MultifractalDeltaAlpha | KRT20_SampleEn | MUCL3_MultifractalDeltaAlpha | MUC16_Higuchi | — | — |
| 4 | KRT20_PersistentHomology | PGC_SampleEn | KRT20_PersistentHomology | MUCL3_Higuchi | — | — |
| 5 | MUC16_Lyapunov | PGC_LocalPCA | MUC16_Lyapunov | CEACAM5_Higuchi | — | — |
| 6 | PGC_GrassbergerProcaccia | CEACAM5_Petrosian | PGC_GrassbergerProcaccia | GSTM1_Higuchi | — | — |
| 7 | MUC17_CorrelationD2 | CEACAM5_SampleEn | MUC17_CorrelationD2 | PGC_Higuchi | — | — |
| 8 | MUC17_GrassbergerProcaccia | CLCA1_GrassbergerProcaccia | MUC17_GrassbergerProcaccia | MUC2_Higuchi | — | — |
| 9 | MUC16_PersistentHomology | MUC2_Sevcik | MUC16_PersistentHomology | CLCA1_Higuchi | — | — |
| 10 | GZMB_Lyapunov | CD8B_MFA | GZMB_Lyapunov | CD4_Higuchi | — | — |
| 11 | BRCA2_Lyapunov | BRCA2_Fisher | BRCA2_Lyapunov | ATR_Higuchi | — | — |

## Comparaison aux verdicts `step` et lecture d'ensemble

| Paire | step : réel | step : sous plancher | step : verdict | CLDN18 : réel | CLDN18 : verdict | REG4 : réel | REG4 : verdict |
|---|---|---|---|---|---|---|---|
| tcga_v4 | 0,4623 | 200/200 | SOLIDE | 0,8709 | SOLIDE | 0,6875 | SOLIDE |
| icgc | 0,4080 | 191/200 | SOLIDE | 0,6334 | SOLIDE | 0,5885 | SOLIDE |
| gse57495 | 0,6381 | 200/200 | SOLIDE | 0,8955 | SOLIDE | 0,8121 | SOLIDE |
| gse313117 | 0,4261 | 193/200 | SOLIDE | 0,4957 | SOLIDE | 0,5125 | SOLIDE |
| gse310252 | 0,4090 | 195/200 | SOLIDE | 0,8566 | SOLIDE | 0,8174 | SOLIDE |
| immune_tcga | 0,5309 | 200/200 | SOLIDE | 0,5686 | SOLIDE | — (pas de bras REG4 secondaire) | — |
| parp_tcga | 0,3680 | 194/200 | SOLIDE | 0,2779 | FRAGILE | — | — |

Lecture d'ensemble, selon les lectures gelées avant les runs :

1. **Question principale (§0) : tranchée en faveur de la première lecture.** CLDN18 est SOLIDE sur les 5 cohortes indépendantes (5/5, toutes à 200/200 sous le plancher). CLDN18 porte donc la structure en général sur ces cohortes, pas seulement sur les deux paires fragiles de §8.122 où il était le seul contrôle SOLIDE des deux. Le couple (KRAS, CLDN18) devient une paire d'ordres de référence : deux ordres distincts, chacun portant un pas mesuré sur les mêmes cohortes, à des seuils différents.
2. **Bras couple REG4 : les deux loupes concordent en verdict, diffèrent en seuil.** REG4 est SOLIDE sur les 5 cohortes (5/5, 200/200). Sur les paires fragiles de §8.122, REG4 n'était que FRAGILE ; sur les paires solides, il tient pleinement. La comparaison appariée dit que, sur ces cohortes, le pas est porté par au moins trois ordres (KRAS, CLDN18, REG4) — la structure n'est pas un artefact d'un seul ordre. Les seuils diffèrent par cohorte (table des seuils) : c'est la chaîne à lire, pas un consensus à exiger.
3. **Bras secondaire : l'ordre CLDN18 structure les flux immunitaires, faiblement les flux PARP.** Même cohorte TCGA, mêmes 178 tumeurs : IMMUNE SOLIDE (200/200), PARP FRAGILE (156/200). Sous KRAS, les deux étaient SOLIDES. La lecture descriptive : le pas des flux de réparation ADN est porté plus nettement par l'ordre KRAS que par l'ordre CLDN18 ; celui des flux immunitaires est porté par les deux.
4. **Ce que ce lot ne dit pas** : il ne crée aucune paire nouvelle (registre 8/20 inchangé), il ne prédit aucune réponse thérapeutique, il ne démontre aucun remède. Les verdicts décrivent la position du réel dans la distribution de ses 200 nuls, sous chaque ordre. Comparaisons multiples descriptives : 12 rotations, aucun claim FWER confirmatoire sur l'ensemble ; chaque rotation est jugée sur sa propre preuve à 200 nuls.

## Limites nommées

- **Rotations 10–11 non indépendantes** : même cohorte et même ordre CLDN18 que la rotation 0 ; lectures descriptives, jamais des cohortes supplémentaires. Le contrôle importé porte les valeurs résiduelles v4 de CLDN18 (correction de pureté) pendant que les flux immunitaires/PARP sont en log2(RSEM+1) brut : le contrôle est un axe d'ordre, le mélange d'échelles est celui du design, nommé.
- **Égalités REG4 (rotations 8 et 9)** : 4 valeurs égales sur GSE313117, 3 sur GSE310252 ; le tri stable fait hériter l'ordre d'origine (KRAS croissant) aux lignes à égalité. Les verdicts REG4 de ces rotations portent cette limite ; CLDN18 n'a aucune égalité sur les 5 cohortes.
- **GSE57495 : jeu de 11 flux** (GSTM1 absent, §8.79) ; DPCR1 contre MUCL3 selon l'époque du jeu (12 flux DPCR1 sur TCGA_v4/ICGC/GSE57495, MUCL3 sur GSE313117/GSE310252) — les jeux de flux diffèrent entre cohortes, comme dans tout le registre.
- **Cibles du pipeline** : PGC pour les rotations 0–9, CD8A (r10), PARP1 (r11) — comportement de §8.44/§8.122, nommé, pas modifié. Le contrôle n'est jamais parmi les flux analysés.
- **Comparaisons `step` §8.98 arrondies** : les statistiques `step` de TCGA_v4, ICGC, GSE57495, IMMUNE et PARP viennent de la table publiée §8.98 (arrondie à 4 décimales) ; GSE313117 et GSE310252 sont recalculées en pleine précision depuis §8.105/§8.110. Les seuils `step` sont lus dans les runs réels d'origine après vérification d'identité (7/7 vérifiées).
- **Nuls = permutations de lignes entières** : ils brisent la structure ordonnée, pas les marginales — le nul du projet depuis §8.31, pas un nul biologique. Le p95 à 200 tirages porte une incertitude d'échantillonnage ; ici les marges primaires sont pleines (200/200), sauf PARP (156/200, FRAGILE).
- **Discordances MC nommées** : r10 (61/200 nuls MC au-dessus du réel malgré SOLIDE maxsep) et r11 (0/200 malgré FRAGILE maxsep). Le verdict repose sur maxsep selon la règle gelée ; MC est rapporté sans décider.
- **Incidents d'exécution nommés** : quota disque du home atteint pendant le téléchargement des artefacts et l'ancre locale (levé par suppression de copies de transport redondantes déjà consolidées/publiées) ; redémarrages machine repris sans perte ; aucun run terminé refait, aucun job GitHub relancé, aucune graine recyclée. Le contenu des artefacts n'a pas été comparé aux digests GitHub par API (limite API nommée depuis §8.98) ; l'intégrité zip (156/156), le compte des graines (2 340/2 340) et la vérification indépendante écart 0 tiennent lieu de contrôle.
- **Pipeline aveugle** : le pipeline ne voit ni T ni Tc ; aucune traduction post-hoc n'entre dans les paramètres. Analyse uniquement, jamais prédiction.

## Fichiers

- `PROTOCOL_8123_cldn18_solides.md` — SHA-256 `5da635016403e5b1486275401cda585d64bf1d728e47e6a90304483346fd38c2`
- `build_rotations_8123.py` — SHA-256 `934e16d08808f00c69aaa457580508d3c2aea59090bd9cd87387e1602315afb5`
- `rotations_8123_sha.json` — SHA-256 `741f7db6a22b45484eafd67892b04cb44bcf56fcae6979ac2b7263f2b508697f`
- `pipeline-nulls-lot-8123-rotations.yml` — SHA-256 `6049605da1ac0a185e23079f7ab4da0e76632db62692a98241c2bd12ceb3f9df`
- `consolidate_8123.py` — SHA-256 `75ffe935511c3a2c84fbe89f6df3e95e2f50cb51614077618ede0b84dd6e4600`
- `consolidation_8123.json` — SHA-256 `55e96b6b75856b3099ce3afd3647d7248dff5efa3a47fd357649fb0666bc1dec`
- `extract_8123.py` — SHA-256 `82723737a8b872da2756f9b1226f286740c75c642c3a1dccf9aba3ce01cbd268`
- `extraction_8123.json` — SHA-256 `f92c1d74c85d85cb2c9280ea418e6c3cb8ae9c5b52d639fc5863ff538522a353`
- `table_8123_rotations.csv` — SHA-256 `269af46014162e54e91b25521af1218012d710d11e5687919148ca2a27d58438`
- `table_8123_2400nuls.csv` — SHA-256 `53c49dc0995c2454460b375035cb901f17c4eb3a61f8fffabc4aea155bb5864b`
- `verify_8123_independent.py` — SHA-256 `c4283b09c565ee6fa0f8a6138d41ddaa27f9992c201a65c5993b297c06207e01`
- `verification_8123.json` — SHA-256 `69c011c8d5f06899cc85c00f6d165cc554393bd0be2d5b5b60d291671884698a`
- `section_8.123_cldn18_solides.md`
- `PROVENANCE_8123.md`
- Runs : 72 dossiers locaux `results_fast_v62_8123_r*_…` + 2 340 dossiers GitHub `results_fast_gha_8123_r*_nul_s*` (master_results.json.gz d'origine conservé à côté du .json décompressé), journal `lot_8123.log`, surveillance `8123-run-watch.log` (dossier du goal).
- Aucune fusion au livre blanc, aucun PDF, aucune Release dans ce chantier (parent), selon le protocole gelé §6.

### Annexe A — Détail par flux analysé, rotation par rotation

Pour chaque flux analysé : ρ = corrélation de Spearman contre le contrôle de la rotation ; d1−/d1+ et d2−/d2+ = nombre d'estimateurs (sur 29) dont la dérivée première/seconde au seuil est négative/positive ; ordres = répartition des ordres de réaction des estimateurs ; F1/F2 avant/après = phases des trajectoires avant/après le seuil ; proxy = variance_proxy_score du diagnostic de bruit.

#### Rotation 0 — tcga_v4 , contrôle CLDN18 (n=178, cible PGC) — SOLIDE

| Flux | ρ vs contrôle | d1− | d1+ | d2− | d2+ | Ordres (1st/2nd/lin.) | F1 avant | F1 après | F2 avant | F2 après | Proxy variance | Δcorr |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PGC | 0,6121 | 19 | 10 | 17 | 12 | 18/10/1 | 297 | 2916 | 297 | 2916 | 0,9830 | 0,6200 |
| REG4 | 0,6251 | 20 | 9 | 21 | 8 | 20/8/1 | 302 | 2910 | 301 | 2907 | 0,7740 | 0,1020 |
| MUC17 | 0,6665 | 17 | 12 | 17 | 12 | 16/12/1 | 294 | 2905 | 294 | 2905 | 1,0000 | 0,8710 |
| DPCR1 | 0,5874 | 19 | 10 | 20 | 9 | 18/10/1 | 295 | 2925 | 295 | 2925 | 0,7500 | -0,2780 |
| CR2 | -0,1163 | 19 | 10 | 19 | 10 | 18/9/2 | 297 | 2909 | 297 | 2905 | 0,7070 | 0,2520 |
| KRT20 | 0,2086 | 18 | 11 | 22 | 7 | 18/10/1 | 297 | 2900 | 297 | 2898 | 0,5500 | -0,6950 |
| MUC2 | 0,0695 | 21 | 8 | 19 | 10 | 20/8/1 | 287 | 2905 | 287 | 2903 | 0,6500 | 0,1590 |
| GSTM1 | 0,0746 | 19 | 10 | 18 | 11 | 18/10/1 | 302 | 2910 | 302 | 2908 | 0,5970 | -0,3430 |
| CEACAM5 | 0,5515 | 20 | 9 | 20 | 9 | 20/8/1 | 300 | 2914 | 300 | 2912 | 0,5500 | -0,5680 |
| CLCA1 | 0,2151 | 19 | 10 | 18 | 11 | 18/10/1 | 290 | 2918 | 290 | 2918 | 0,7160 | 0,2650 |
| MUC16 | -0,1780 | 18 | 11 | 20 | 9 | 17/11/1 | 302 | 2919 | 302 | 2919 | 0,6450 | -0,7140 |

#### Rotation 1 — icgc , contrôle CLDN18 (n=70, cible PGC) — SOLIDE

| Flux | ρ vs contrôle | d1− | d1+ | d2− | d2+ | Ordres (1st/2nd/lin.) | F1 avant | F1 après | F2 avant | F2 après | Proxy variance | Δcorr |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PGC | 0,5849 | 14 | 13 | 17 | 10 | 14/13/0 | 305 | 2240 | 305 | 2240 | nan | 0,0800 |
| REG4 | 0,7123 | 14 | 13 | 15 | 12 | 14/12/1 | 305 | 2236 | 305 | 2236 | nan | -0,5860 |
| MUC17 | 0,5171 | 9 | 18 | 11 | 16 | 9/18/0 | 316 | 2246 | 316 | 2246 | nan | -0,6120 |
| DPCR1 | 0,5447 | 16 | 11 | 18 | 9 | 16/11/0 | 305 | 2230 | 305 | 2230 | nan | 0,0970 |
| CR2 | 0,1612 | 15 | 12 | 20 | 7 | 15/11/1 | 305 | 2242 | 305 | 2242 | nan | 0,0400 |
| KRT20 | 0,1198 | 13 | 14 | 14 | 13 | 13/13/1 | 304 | 2234 | 304 | 2234 | nan | -0,3830 |
| MUC2 | -0,0810 | 17 | 10 | 15 | 12 | 17/10/0 | 305 | 2242 | 305 | 2242 | nan | 0,1790 |
| GSTM1 | 0,0360 | 15 | 12 | 16 | 11 | 15/12/0 | 316 | 2224 | 316 | 2224 | nan | 0,0040 |
| CEACAM5 | 0,1394 | 15 | 12 | 10 | 17 | 14/12/1 | 305 | 2246 | 305 | 2246 | nan | -0,2000 |
| CLCA1 | 0,3849 | 12 | 15 | 12 | 15 | 11/15/1 | 316 | 2244 | 316 | 2244 | nan | -0,0200 |
| MUC16 | -0,5530 | 18 | 9 | 11 | 16 | 18/9/0 | 305 | 2230 | 305 | 2228 | nan | -0,5060 |

#### Rotation 2 — gse57495 , contrôle CLDN18 (n=63, cible PGC) — SOLIDE

| Flux | ρ vs contrôle | d1− | d1+ | d2− | d2+ | Ordres (1st/2nd/lin.) | F1 avant | F1 après | F2 avant | F2 après | Proxy variance | Δcorr |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PGC | 0,6180 | 8 | 15 | 8 | 15 | 8/15/0 | 622 | 1676 | 622 | 1676 | nan | -0,2870 |
| REG4 | 0,6730 | 15 | 8 | 12 | 11 | 15/8/0 | 622 | 1675 | 622 | 1675 | nan | 0,1380 |
| MUC17 | 0,6670 | 14 | 9 | 14 | 9 | 14/9/0 | 622 | 1670 | 622 | 1670 | nan | 0,5860 |
| DPCR1 | 0,5544 | 12 | 11 | 7 | 16 | 12/11/0 | 627 | 1687 | 627 | 1687 | nan | 0,2170 |
| CR2 | 0,2015 | 14 | 9 | 13 | 10 | 14/9/0 | 622 | 1676 | 622 | 1676 | nan | -0,5230 |
| KRT20 | 0,3691 | 11 | 12 | 12 | 11 | 11/12/0 | 622 | 1670 | 622 | 1670 | nan | -0,1200 |
| MUC2 | 0,2175 | 8 | 15 | 6 | 17 | 8/15/0 | 622 | 1687 | 622 | 1687 | nan | 0,6690 |
| CEACAM5 | 0,5660 | 11 | 12 | 12 | 11 | 11/12/0 | 622 | 1676 | 622 | 1676 | nan | 0,1210 |
| CLCA1 | 0,3695 | 12 | 11 | 9 | 14 | 12/11/0 | 633 | 1675 | 633 | 1673 | nan | -0,1770 |
| MUC16 | -0,2246 | 16 | 7 | 14 | 9 | 16/7/0 | 622 | 1676 | 622 | 1676 | nan | -0,1490 |

#### Rotation 3 — gse313117 , contrôle CLDN18 (n=79, cible PGC) — SOLIDE

| Flux | ρ vs contrôle | d1− | d1+ | d2− | d2+ | Ordres (1st/2nd/lin.) | F1 avant | F1 après | F2 avant | F2 après | Proxy variance | Δcorr |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PGC | 0,3724 | 10 | 16 | 13 | 13 | 10/16/0 | 355 | 2213 | 344 | 2162 | nan | 1,3700 |
| REG4 | 0,5128 | 11 | 15 | 11 | 15 | 11/15/0 | 355 | 2218 | 350 | 2159 | nan | 0,6050 |
| MUC17 | 0,5002 | 13 | 13 | 8 | 18 | 13/13/0 | 356 | 2229 | 350 | 2165 | nan | 1,4180 |
| MUCL3 | 0,6717 | 14 | 12 | 15 | 11 | 14/12/0 | 360 | 2232 | 350 | 2164 | nan | 0,8160 |
| CR2 | 0,0401 | 11 | 15 | 15 | 11 | 11/15/0 | 360 | 2227 | 350 | 2165 | nan | -0,0810 |
| KRT20 | 0,2545 | 12 | 14 | 7 | 19 | 12/14/0 | 337 | 2213 | 335 | 2159 | nan | -0,0570 |
| MUC2 | 0,1503 | 13 | 13 | 10 | 16 | 13/12/1 | 357 | 2221 | 347 | 2163 | nan | 0,0650 |
| GSTM1 | -0,0338 | 15 | 11 | 16 | 10 | 15/11/0 | 348 | 2229 | 340 | 2175 | nan | 0,4170 |
| CEACAM5 | 0,4285 | 18 | 8 | 16 | 10 | 18/8/0 | 355 | 2220 | 346 | 2153 | nan | 0,2300 |
| CLCA1 | 0,2708 | 15 | 11 | 9 | 17 | 15/11/0 | 351 | 2207 | 350 | 2158 | nan | 1,3200 |
| MUC16 | -0,0368 | 10 | 16 | 11 | 15 | 10/16/0 | 358 | 2212 | 350 | 2172 | nan | -0,7940 |

#### Rotation 4 — gse310252 , contrôle CLDN18 (n=118, cible PGC) — SOLIDE

| Flux | ρ vs contrôle | d1− | d1+ | d2− | d2+ | Ordres (1st/2nd/lin.) | F1 avant | F1 après | F2 avant | F2 après | Proxy variance | Δcorr |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PGC | 0,7271 | 12 | 16 | 20 | 8 | 12/15/1 | 972 | 1891 | 970 | 1891 | 0,5500 | -0,6680 |
| REG4 | 0,7134 | 17 | 11 | 17 | 11 | 17/10/1 | 972 | 1895 | 972 | 1889 | 0,8250 | 0,2100 |
| MUC17 | 0,7245 | 9 | 18 | 16 | 11 | 9/17/1 | 944 | 1886 | 942 | 1886 | 0,7500 | -0,0430 |
| MUCL3 | 0,5932 | 14 | 14 | 16 | 12 | 14/12/2 | 964 | 1915 | 964 | 1909 | 0,9240 | 0,2780 |
| CR2 | 0,1146 | 14 | 14 | 19 | 9 | 14/12/2 | 955 | 1897 | 955 | 1895 | 0,7950 | 0,5960 |
| KRT20 | 0,2888 | 14 | 14 | 18 | 10 | 14/12/2 | 971 | 1894 | 971 | 1892 | 0,6680 | 0,0720 |
| MUC2 | -0,0216 | 14 | 13 | 10 | 17 | 14/12/1 | 972 | 1886 | 970 | 1884 | 0,2790 | -0,0570 |
| GSTM1 | -0,0297 | 15 | 13 | 14 | 14 | 15/12/1 | 960 | 1890 | 960 | 1890 | 0,3070 | -0,0690 |
| CEACAM5 | 0,4337 | 14 | 13 | 16 | 11 | 14/12/1 | 960 | 1892 | 960 | 1892 | 0,5500 | -0,1380 |
| CLCA1 | 0,2580 | 14 | 13 | 17 | 10 | 14/12/1 | 970 | 1903 | 968 | 1903 | 0,5500 | -0,1490 |
| MUC16 | -0,5248 | 18 | 9 | 21 | 6 | 18/8/1 | 965 | 1898 | 963 | 1898 | 0,6780 | 0,2060 |

#### Rotation 5 — tcga_v4 , contrôle REG4 (n=178, cible PGC) — SOLIDE

| Flux | ρ vs contrôle | d1− | d1+ | d2− | d2+ | Ordres (1st/2nd/lin.) | F1 avant | F1 après | F2 avant | F2 après | Proxy variance | Δcorr |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PGC | 0,3432 | 16 | 13 | 20 | 9 | 15/13/1 | 355 | 2860 | 355 | 2858 | 0,4790 | -0,0460 |
| CLDN18 | 0,6251 | 13 | 16 | 17 | 12 | 12/16/1 | 356 | 2871 | 356 | 2867 | 0,7500 | -0,2010 |
| MUC17 | 0,6215 | 20 | 9 | 15 | 14 | 19/9/1 | 357 | 2849 | 355 | 2843 | 0,5500 | -0,0440 |
| DPCR1 | 0,3155 | 18 | 11 | 17 | 12 | 17/11/1 | 353 | 2847 | 353 | 2845 | 0,7690 | 0,3500 |
| CR2 | -0,0340 | 14 | 15 | 18 | 11 | 13/15/1 | 351 | 2865 | 351 | 2865 | 0,9610 | 0,8460 |
| KRT20 | 0,4259 | 19 | 10 | 17 | 12 | 17/10/2 | 360 | 2829 | 360 | 2829 | 0,5500 | -0,6450 |
| MUC2 | 0,3811 | 21 | 8 | 19 | 10 | 20/8/1 | 360 | 2851 | 360 | 2849 | 0,6180 | -0,5530 |
| GSTM1 | 0,0540 | 17 | 12 | 18 | 11 | 16/12/1 | 360 | 2856 | 360 | 2856 | 0,5500 | -0,0880 |
| CEACAM5 | 0,6413 | 19 | 10 | 19 | 10 | 18/10/1 | 360 | 2873 | 360 | 2873 | 0,6300 | -0,1320 |
| CLCA1 | 0,4312 | 18 | 11 | 18 | 11 | 17/11/1 | 353 | 2863 | 353 | 2861 | 0,5500 | -0,1220 |
| MUC16 | -0,0752 | 20 | 9 | 18 | 11 | 19/9/1 | 360 | 2861 | 360 | 2861 | 0,7180 | -0,1310 |

#### Rotation 6 — icgc , contrôle REG4 (n=70, cible PGC) — SOLIDE

| Flux | ρ vs contrôle | d1− | d1+ | d2− | d2+ | Ordres (1st/2nd/lin.) | F1 avant | F1 après | F2 avant | F2 après | Proxy variance | Δcorr |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PGC | 0,3300 | 13 | 14 | 19 | 8 | 13/13/1 | 1523 | 1025 | 1523 | 1025 | nan | 0,4570 |
| CLDN18 | 0,7123 | 17 | 10 | 16 | 11 | 17/10/0 | 1524 | 1023 | 1524 | 1023 | nan | -0,2670 |
| MUC17 | 0,6000 | 11 | 15 | 13 | 13 | 10/15/1 | 1510 | 1022 | 1510 | 1022 | nan | -0,9790 |
| DPCR1 | 0,3664 | 15 | 12 | 15 | 12 | 14/12/1 | 1524 | 1025 | 1524 | 1025 | nan | -0,5410 |
| CR2 | 0,1338 | 15 | 12 | 13 | 14 | 15/11/1 | 1535 | 1025 | 1535 | 1021 | nan | 0,1020 |
| KRT20 | 0,3774 | 16 | 11 | 17 | 10 | 15/11/1 | 1518 | 1027 | 1518 | 1027 | nan | -0,3610 |
| MUC2 | 0,0760 | 12 | 15 | 13 | 14 | 12/15/0 | 1518 | 1025 | 1518 | 1025 | nan | 0,0980 |
| GSTM1 | -0,1164 | 16 | 11 | 17 | 10 | 15/11/1 | 1524 | 1027 | 1524 | 1027 | nan | -0,3780 |
| CEACAM5 | 0,4068 | 13 | 14 | 14 | 13 | 13/12/2 | 1522 | 1015 | 1522 | 1011 | nan | -0,6220 |
| CLCA1 | 0,4336 | 13 | 14 | 10 | 17 | 13/14/0 | 1510 | 1027 | 1510 | 1027 | nan | -0,4300 |
| MUC16 | -0,4045 | 15 | 12 | 14 | 13 | 15/11/1 | 1524 | 1017 | 1524 | 1017 | nan | -0,0320 |

#### Rotation 7 — gse57495 , contrôle REG4 (n=63, cible PGC) — SOLIDE

| Flux | ρ vs contrôle | d1− | d1+ | d2− | d2+ | Ordres (1st/2nd/lin.) | F1 avant | F1 après | F2 avant | F2 après | Proxy variance | Δcorr |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PGC | 0,4589 | 11 | 12 | 14 | 9 | 11/12/0 | 1103 | 1172 | 1103 | 1172 | nan | -0,6460 |
| CLDN18 | 0,6730 | 13 | 10 | 12 | 11 | 13/10/0 | 1094 | 1172 | 1094 | 1172 | nan | -0,2770 |
| MUC17 | 0,6127 | 10 | 13 | 13 | 10 | 10/13/0 | 1106 | 1172 | 1106 | 1172 | nan | -0,1070 |
| DPCR1 | 0,4704 | 11 | 12 | 10 | 13 | 11/12/0 | 1094 | 1184 | 1094 | 1184 | nan | -0,4000 |
| CR2 | 0,2085 | 11 | 12 | 12 | 11 | 11/12/0 | 1094 | 1172 | 1094 | 1172 | nan | -0,2110 |
| KRT20 | 0,4553 | 13 | 10 | 9 | 14 | 13/10/0 | 1106 | 1169 | 1106 | 1169 | nan | 0,2980 |
| MUC2 | 0,3936 | 12 | 11 | 10 | 13 | 12/11/0 | 1094 | 1172 | 1094 | 1172 | nan | 0,2820 |
| CEACAM5 | 0,6400 | 10 | 13 | 12 | 11 | 10/13/0 | 1094 | 1172 | 1094 | 1172 | nan | 0,4580 |
| CLCA1 | 0,5764 | 13 | 10 | 14 | 9 | 13/10/0 | 1094 | 1171 | 1094 | 1171 | nan | 0,0090 |
| MUC16 | -0,2086 | 10 | 13 | 12 | 11 | 10/13/0 | 1094 | 1171 | 1094 | 1171 | nan | -0,3540 |

#### Rotation 8 — gse313117 , contrôle REG4 (n=79, cible PGC) — SOLIDE

| Flux | ρ vs contrôle | d1− | d1+ | d2− | d2+ | Ordres (1st/2nd/lin.) | F1 avant | F1 après | F2 avant | F2 après | Proxy variance | Δcorr |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PGC | 0,4707 | 15 | 11 | 13 | 13 | 14/11/1 | 2008 | 582 | 1952 | 564 | nan | 0,3570 |
| CLDN18 | 0,5128 | 18 | 8 | 16 | 10 | 18/8/0 | 2004 | 580 | 1954 | 564 | nan | -0,8500 |
| MUC17 | 0,6425 | 11 | 15 | 11 | 15 | 11/15/0 | 1990 | 584 | 1944 | 564 | nan | 0,1450 |
| MUCL3 | 0,5069 | 16 | 10 | 18 | 8 | 16/10/0 | 1993 | 580 | 1947 | 564 | nan | -0,6130 |
| CR2 | -0,0157 | 14 | 12 | 12 | 14 | 13/12/1 | 2020 | 580 | 1966 | 560 | nan | 0,1750 |
| KRT20 | 0,3075 | 11 | 15 | 9 | 17 | 10/15/1 | 1985 | 584 | 1919 | 564 | nan | 0,2430 |
| MUC2 | 0,2344 | 15 | 11 | 13 | 13 | 15/11/0 | 1993 | 576 | 1933 | 556 | nan | 0,3300 |
| GSTM1 | 0,1416 | 14 | 12 | 13 | 13 | 14/11/1 | 1997 | 578 | 1957 | 564 | nan | -0,4830 |
| CEACAM5 | 0,5160 | 12 | 14 | 13 | 13 | 12/13/1 | 1978 | 568 | 1926 | 546 | nan | 0,0330 |
| CLCA1 | 0,3713 | 12 | 14 | 12 | 14 | 12/14/0 | 2001 | 569 | 1949 | 553 | nan | 0,0710 |
| MUC16 | -0,0102 | 12 | 14 | 13 | 13 | 11/14/1 | 2010 | 574 | 1962 | 554 | nan | -0,4640 |

#### Rotation 9 — gse310252 , contrôle REG4 (n=118, cible PGC) — SOLIDE

| Flux | ρ vs contrôle | d1− | d1+ | d2− | d2+ | Ordres (1st/2nd/lin.) | F1 avant | F1 après | F2 avant | F2 après | Proxy variance | Δcorr |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PGC | 0,4646 | 12 | 16 | 14 | 14 | 12/15/1 | 863 | 2003 | 863 | 2001 | 0,5500 | -0,5680 |
| CLDN18 | 0,7134 | 15 | 13 | 20 | 8 | 15/12/1 | 862 | 2002 | 860 | 2000 | 0,9110 | 0,2570 |
| MUC17 | 0,7112 | 15 | 13 | 14 | 14 | 15/12/1 | 865 | 1998 | 863 | 1996 | 0,8780 | 0,2850 |
| MUCL3 | 0,4143 | 16 | 12 | 14 | 14 | 15/12/1 | 858 | 1998 | 858 | 1998 | 0,9320 | 0,3930 |
| CR2 | 0,1344 | 11 | 17 | 14 | 14 | 10/17/1 | 866 | 1990 | 866 | 1984 | 0,5210 | 0,5460 |
| KRT20 | 0,4069 | 13 | 15 | 19 | 9 | 13/14/1 | 866 | 1992 | 866 | 1992 | 0,5030 | -0,1110 |
| MUC2 | 0,1797 | 17 | 10 | 12 | 15 | 17/9/1 | 869 | 1989 | 869 | 1985 | 0,3130 | -0,0680 |
| GSTM1 | 0,0608 | 16 | 12 | 13 | 15 | 15/12/1 | 855 | 1998 | 855 | 1996 | 0,3920 | 0,1550 |
| CEACAM5 | 0,6976 | 16 | 12 | 11 | 17 | 15/12/1 | 854 | 1990 | 854 | 1990 | 0,7080 | -0,0030 |
| CLCA1 | 0,4391 | 11 | 17 | 15 | 13 | 11/15/2 | 870 | 1992 | 868 | 1990 | 0,5500 | -0,4430 |
| MUC16 | -0,3664 | 16 | 12 | 16 | 12 | 16/11/1 | 870 | 1994 | 868 | 1994 | 0,5140 | -0,2090 |

#### Rotation 10 — immune_tcga , contrôle CLDN18 (n=178, cible CD8A) — SOLIDE

| Flux | ρ vs contrôle | d1− | d1+ | d2− | d2+ | Ordres (1st/2nd/lin.) | F1 avant | F1 après | F2 avant | F2 après | Proxy variance | Δcorr |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CD8A | -0,2460 | 16 | 12 | 12 | 16 | 16/10/2 | 2896 | 289 | 2892 | 289 | 0,5500 | -0,0540 |
| CD8B | -0,2456 | 16 | 13 | 8 | 21 | 16/11/2 | 2915 | 298 | 2913 | 298 | 0,6710 | 0,0580 |
| CD4 | -0,1026 | 17 | 11 | 10 | 18 | 16/10/2 | 2919 | 289 | 2917 | 289 | 0,5740 | 0,0380 |
| FOXP3 | -0,0573 | 17 | 12 | 13 | 16 | 17/11/1 | 2910 | 292 | 2906 | 292 | 0,7500 | -0,5660 |
| CD68 | 0,1953 | 18 | 11 | 9 | 20 | 17/10/2 | 2910 | 299 | 2910 | 299 | 0,5500 | -0,3550 |
| CD163 | -0,2064 | 15 | 14 | 9 | 20 | 15/12/2 | 2923 | 298 | 2921 | 298 | 0,6260 | 0,0110 |
| CD274 | -0,1882 | 14 | 15 | 12 | 17 | 13/14/2 | 2917 | 292 | 2915 | 292 | 0,8000 | 0,4300 |
| PDCD1 | -0,1932 | 16 | 12 | 11 | 17 | 15/11/2 | 2929 | 289 | 2929 | 289 | 0,6650 | 0,1840 |
| CTLA4 | -0,1028 | 17 | 12 | 11 | 18 | 16/11/2 | 2911 | 303 | 2911 | 303 | 0,6320 | -0,1880 |
| GZMB | -0,1596 | 16 | 12 | 11 | 17 | 16/10/2 | 2906 | 289 | 2896 | 289 | 0,9200 | 0,2720 |
| IFNG | -0,1830 | 16 | 12 | 12 | 16 | 16/10/2 | 2921 | 289 | 2921 | 289 | 0,5500 | -0,2520 |
| CD19 | -0,1230 | 17 | 12 | 9 | 20 | 17/10/2 | 2909 | 306 | 2909 | 306 | 0,9640 | 0,3430 |

#### Rotation 11 — parp_tcga , contrôle CLDN18 (n=178, cible PARP1) — FRAGILE

| Flux | ρ vs contrôle | d1− | d1+ | d2− | d2+ | Ordres (1st/2nd/lin.) | F1 avant | F1 après | F2 avant | F2 après | Proxy variance | Δcorr |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PARP1 | 0,0107 | 17 | 12 | 17 | 12 | 15/12/2 | 302 | 2920 | 302 | 2916 | 0,8470 | 0,1540 |
| PARP2 | -0,1979 | 20 | 9 | 18 | 11 | 19/9/1 | 301 | 2922 | 301 | 2918 | 0,6920 | 0,2270 |
| BRCA1 | 0,0031 | 20 | 9 | 20 | 9 | 19/9/1 | 294 | 2909 | 294 | 2909 | 0,8280 | 0,1260 |
| BRCA2 | 0,0657 | 15 | 14 | 17 | 12 | 14/14/1 | 304 | 2924 | 304 | 2920 | 0,7500 | -0,7180 |
| ATM | -0,3069 | 17 | 12 | 16 | 13 | 16/11/2 | 290 | 2915 | 290 | 2913 | 0,8000 | 0,7100 |
| ATR | 0,0570 | 18 | 11 | 21 | 8 | 18/10/1 | 301 | 2927 | 301 | 2925 | 0,7500 | -0,7700 |
| CHEK1 | -0,0900 | 17 | 12 | 18 | 11 | 16/11/2 | 288 | 2919 | 288 | 2919 | 0,5760 | 0,0420 |
| CHEK2 | 0,1870 | 15 | 14 | 13 | 16 | 15/13/1 | 290 | 2902 | 290 | 2896 | 0,5500 | -0,6550 |
| RAD51 | 0,1867 | 18 | 11 | 18 | 11 | 16/11/2 | 297 | 2925 | 297 | 2925 | 0,6570 | -0,5540 |
| XRCC1 | -0,1482 | 16 | 13 | 18 | 11 | 16/12/1 | 304 | 2923 | 304 | 2917 | 0,8230 | 0,1170 |
| POLQ | 0,1223 | 16 | 13 | 15 | 14 | 16/12/1 | 288 | 2919 | 288 | 2919 | 0,6640 | -0,4780 |
| FANCD2 | 0,1681 | 17 | 12 | 15 | 14 | 15/12/2 | 304 | 2905 | 304 | 2903 | 0,6640 | -0,1840 |

### Annexe B — Nuls au-dessus du plancher, par rotation

Un nul est « au-dessus du plancher » quand réel − nul ≤ 0,07. Les rotations à 200/200 n'en ont aucun.

#### Rotation 0 — tcga_v4 CLDN18 : 0 nul(s) au-dessus du plancher

Aucun : les 200 nuls sont sous le plancher.

#### Rotation 1 — icgc CLDN18 : 0 nul(s) au-dessus du plancher

Aucun : les 200 nuls sont sous le plancher.

#### Rotation 2 — gse57495 CLDN18 : 0 nul(s) au-dessus du plancher

Aucun : les 200 nuls sont sous le plancher.

#### Rotation 3 — gse313117 CLDN18 : 0 nul(s) au-dessus du plancher

Aucun : les 200 nuls sont sous le plancher.

#### Rotation 4 — gse310252 CLDN18 : 0 nul(s) au-dessus du plancher

Aucun : les 200 nuls sont sous le plancher.

#### Rotation 5 — tcga_v4 REG4 : 0 nul(s) au-dessus du plancher

Aucun : les 200 nuls sont sous le plancher.

#### Rotation 6 — icgc REG4 : 0 nul(s) au-dessus du plancher

Aucun : les 200 nuls sont sous le plancher.

#### Rotation 7 — gse57495 REG4 : 0 nul(s) au-dessus du plancher

Aucun : les 200 nuls sont sous le plancher.

#### Rotation 8 — gse313117 REG4 : 0 nul(s) au-dessus du plancher

Aucun : les 200 nuls sont sous le plancher.

#### Rotation 9 — gse310252 REG4 : 0 nul(s) au-dessus du plancher

Aucun : les 200 nuls sont sous le plancher.

#### Rotation 10 — immune_tcga CLDN18 : 0 nul(s) au-dessus du plancher

Aucun : les 200 nuls sont sous le plancher.

#### Rotation 11 — parp_tcga CLDN18 : 44 nul(s) au-dessus du plancher

| Graine | maxsep du nul | Écart réel − nul |
|---|---|---|
| 20203 | 0,2838 | -0,0059 |
| 20207 | 0,2322 | 0,0457 |
| 20211 | 0,2136 | 0,0643 |
| 20217 | 0,2162 | 0,0618 |
| 20237 | 0,2307 | 0,0472 |
| 20239 | 0,2248 | 0,0531 |
| 20249 | 0,2915 | -0,0136 |
| 20271 | 0,2725 | 0,0055 |
| 20272 | 0,2132 | 0,0647 |
| 20274 | 0,2088 | 0,0691 |
| 20275 | 0,2267 | 0,0512 |
| 20276 | 0,3099 | -0,0320 |
| 20278 | 0,2493 | 0,0286 |
| 20279 | 0,2165 | 0,0614 |
| 20282 | 0,2099 | 0,0680 |
| 20287 | 0,2086 | 0,0694 |
| 20290 | 0,2153 | 0,0626 |
| 20296 | 0,2326 | 0,0453 |
| 20298 | 0,2147 | 0,0632 |
| 20299 | 0,2887 | -0,0108 |
| 20312 | 0,2192 | 0,0587 |
| 20314 | 0,2259 | 0,0521 |
| 20327 | 0,2171 | 0,0608 |
| 20331 | 0,2352 | 0,0427 |
| 20336 | 0,2287 | 0,0492 |
| 20338 | 0,2460 | 0,0319 |
| 20341 | 0,2586 | 0,0193 |
| 20342 | 0,2486 | 0,0293 |
| 20343 | 0,2376 | 0,0404 |
| 20347 | 0,2635 | 0,0144 |
| 20348 | 0,2296 | 0,0483 |
| 20353 | 0,2088 | 0,0691 |
| 20355 | 0,2427 | 0,0352 |
| 20361 | 0,2109 | 0,0670 |
| 20362 | 0,2961 | -0,0182 |
| 20365 | 0,2181 | 0,0598 |
| 20367 | 0,2439 | 0,0340 |
| 20375 | 0,2464 | 0,0315 |
| 20384 | 0,2339 | 0,0440 |
| 20387 | 0,2179 | 0,0600 |
| 20388 | 0,2106 | 0,0673 |
| 20392 | 0,2160 | 0,0619 |
| 20398 | 0,2443 | 0,0336 |
| 20399 | 0,2140 | 0,0639 |

