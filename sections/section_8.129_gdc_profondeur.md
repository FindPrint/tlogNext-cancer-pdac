### 8.129 GDC_ORGANOID en profondeur, les 10 loupes restantes : 1 SOLIDE (MUC17), 2 FRAGILE, 7 NON — la structure existe sous une autre loupe (22 décembre 2026)

#### Verdict d'abord

En langage simple : GDC_ORGANOID, 44 organoïdes dérivés de patients,
était la seule paire qui ne montrait aucun pas, quelle que soit la façon de
ranger les échantillons essayée jusque-là — par KRAS, par CLDN18, par REG4,
trois fois NON. On l'a regardée sous les 10 loupes restantes, chaque flux en
colonne de contrôle à tour de rôle. Rangée par MUC17, elle montre un pas
net, plus net que tous ses 200 témoins mélangés. Rangée par MUCL3 et par
MUC16, le pas est presque là, sans franchir la barre. Rangée par les 7
autres flux, non. GDC_ORGANOID rejoint donc les paires basculées : son
« non » disait « ces ordres-là ne portent pas de pas », pas « il n'y a pas
de structure ». La question devient quelle loupe porte le pas — et ici,
c'est MUC17, avec MUCL3 juste derrière.

**Chiffres.** Sur les 10 rotations complètes (200 nuls chacune, 2 010 runs
au total) : **1 SOLIDE, 2 FRAGILE, 7 NON**. Sous MUC17 (r1) : réel 0,3474,
médiane des nuls 0,1997, p95 0,2705, **194/200 nuls sous le plancher
(97,0 %)**, rang 201/201 — **SOLIDE**. Sous MUCL3 (r2) : réel 0,3353,
médiane 0,2064, p95 0,2797, 181/200 sous le plancher (90,5 %), rang 200/201
— **FRAGILE**, à 9 nuls du seuil SOLIDE (190/200). Sous MUC16 (r9) : réel
0,3001, médiane 0,2034, p95 0,2998, 144/200 (72,0 %), rang 191/201 —
**FRAGILE**. Les 7 autres rotations sont NON : PGC (r0, rang 190/201 mais
99/200 sous le plancher), CR2 (r3, rang 17/201), KRT20 (r4, rang 62/201),
MUC2 (r5, rang 185/201, 97/200), GSTM1 (r6, rang 124/201), CEACAM5 (r7,
rang 171/201), CLCA1 (r8, rang 158/201). Avec les trois loupes réutilisées
(KRAS NON rang 171/201, CLDN18 NON rang 187/201, REG4 NON rang 179/201),
le bilan des 12 loupes est **1 SOLIDE / 2 FRAGILE / 9 NON**. Lecture gelée
appliquée mot pour mot : au moins une rotation SOLIDE → la structure existe
sous une autre loupe, GDC_ORGANOID rejoint les paires basculées et la
question devient quelle loupe porte le pas (descriptif, registre inchangé).
Le registre ordinaire reste **8/21** : ce sont des rotations sur une paire
existante, comme §8.125 et §8.127, elles ne créent pas de paire.

Ce que ça veut dire : il ne reste aucune paire NON sous toutes les loupes
testées. Les sept paires qui ne montraient rien sous KRAS montrent toutes
un pas sous au moins une autre loupe (§8.125, §8.127, ici). Le verdict NON
est bien un verdict sur le couple (cohorte, ordre), pas sur la cohorte
seule. Ce que ça ne veut pas dire : que MUC17 est « la bonne » loupe
biologiquement, ni que le pas MUC17 prédit une réponse au traitement
(§8.112 a répondu non à cette question sur PRINCE, et elle n'est pas
retestée ici), ni qu'un mécanisme est démontré, ni un remède. Le pipeline
mesure une structure d'ordre, pas un mécanisme. Analyse uniquement, jamais
prédiction. Et un SOLIDE choisi parmi 12 loupes n'a pas le même poids qu'un
SOLIDE annoncé d'avance sur une seule loupe : la multiplicité est nommée
en §8.129.7, elle fait partie du résultat.

#### Guide de lecture

Cette section répond à une seule question, gelée avant les runs :
GDC_ORGANOID montre-t-elle un pas sous l'une des 10 loupes restantes ? On
lit d'abord le tableau des verdicts des 12 loupes (§8.129.3), puis rotation
par rotation (§8.129.4) : pour chacune, ce qui a été fait, le chiffre, un
exemple nommé, ce que ça veut dire et ne veut pas dire. La batterie
complète de chaque rotation (seuils, cascades F1/F2, Delta, L7b,
falsification) est en §8.129.5, les compagnons directs (corrélations de
rang) et les diagnostics descriptifs gelés en §8.129.6, les limites en
§8.129.7, la provenance en §8.129.8.

#### Glossaire

- **Loupe / contrôle** : le flux dont les valeurs rangent les échantillons
  (ici, à tour de rôle, PGC, MUC17, MUCL3, CR2, KRT20, MUC2, GSTM1,
  CEACAM5, CLCA1, MUC16 ; KRAS, CLDN18 et REG4 déjà faits et réutilisés).
  Le contrôle n'est jamais analysé lui-même.
- **Flux analysé** : un gène mesuré dont on suit le comportement le long de
  l'ordre imposé par la loupe. Cible : PGC sur 9 rotations ; sur la
  rotation PGC (r0), le cas diagonal bascule la cible sur REG4 (précédent
  §8.122).
- **Réel** : le run du pipeline sur les données telles quelles.
- **Nul** : un run témoin où les lignes des flux analysés sont permutées
  (mélangées) pendant que la loupe reste en place. 200 nuls par rotation.
- **maxsep** : le score principal — la meilleure séparation avant/après un
  seuil le long de l'ordre. Plus il est grand, plus le pas est marqué.
- **Plancher 0,07** : un nul est « sous le plancher » si son maxsep est au
  moins 0,07 sous celui du réel.
- **SOLIDE / FRAGILE / NON** (règle §8.93 §4) : SOLIDE si le réel dépasse le
  95e percentile des nuls ET qu'au moins 95 % des nuls sont sous le
  plancher ; FRAGILE si le réel dépasse la médiane sans atteindre le p95, ou
  50–95 % sous le plancher ; NON si le réel est sous la médiane ou moins de
  50 % sous le plancher.
- **MC** : score secondaire (Monte Carlo), jamais utilisé seul.
- **Seuil** : la position le long de l'ordre où le pas est le plus marqué,
  en % des échantillons et en valeur brute du contrôle. **Cascade F1/F2** :
  cinq positions (T−2 à T+2) qui décrivent la forme du pas (vitesse F1,
  courbure F2). **Delta** : tension interne du pipeline (non élucidée,
  §8.103). **L7b** : diagnostic de robustesse interne (verdict fermé non
  informatif, 13 nov.). **Falsification** : test interne contre un nul
  propre au run — diagnostic, ne renverse pas le verdict de permutation
  (leçon §8.31) ; elle est indisponible sous n=75 dans sa forme §8.85, les
  valeurs extraites ici sont rapportées telles quelles.
- **Δρ** : corrélation de rang (Spearman) médiane des flux analysés contre
  la loupe — compagnon direct, ne décide pas.
- **Égalités** : lignes qui partagent exactement la même valeur du
  contrôle. Sur ces lignes, l'ordre d'origine (step KRAS) est conservé
  (tri stable) : la loupe n'y ordonne rien.

#### 8.129.1 Question et construction

Question gelée (protocole `PROTOCOL_8129_gdc_profondeur.md`, SHA-256
`e437d9b0…f71a`, gelé le 22 décembre 2026 sur le mot de Zackary, 06h09 EST :
« GDC_ORGANOID en profondeur : la seule paire NON robuste aux trois loupes
— comprendre pourquoi elle résiste dirait quelque chose de réel sur la
limite de l'instrument » ; aucun run lancé avant le gel ; le seul artefact
construit avant le gel est le nul de porte, graine 28001, construction
déterministe du builder gelé, pas un run) : GDC_ORGANOID (44 organoïdes,
NON sous KRAS au registre, NON sous CLDN18 §8.125 r3, NON sous REG4 §8.125
r9) montre-t-elle un pas sous l'une des 10 loupes restantes ? Écart nommé
au gel par rapport au brief de construction : 12 flux − CLDN18 − REG4 déjà
faits = **10 rotations restantes**, pas 9 (KRAS est l'axe du registre,
jamais un flux). Le design complète les 12 loupes.

Construction (mécanique §8.122/§8.125 répliquée) : pour chaque loupe, un
CSV de rotation place le contrôle en colonne 0, trie les 44 lignes par le
contrôle croissant (tri stable), garde les 11 autres flux dans l'ordre v4
d'origine. Aucune valeur recalculée, imputée ni mise à l'échelle. Cible
PGC, sauf r0 (contrôle PGC, cible REG4). Source unique sans ambiguïté :
`pdac_885_gdc_organoid_fluxes.csv` (SHA-256 `a83b9817…5eaf`, 44 lignes,
12 flux dont MUCL3 ex-DPCR1 + step KRAS, 0 manquante, revérifiée au gel ;
c'est la source §8.125 r3/r9). Rotations construites par
`build_rotations_8129.py` (SHA-256 `94e9ad28…98a1`), régénération vérifiée
octet à octet au gel ; manifeste `rotations_8129_sha.json` (SHA-256
`55b7ec9e…baf3`). Égalités de valeurs du contrôle (tri stable, limite
nommée, forte ici) : CLCA1 35/44 lignes à la même valeur (10 distinctes),
GSTM1 16/44 (29 distinctes), MUC17 5/44 (40 distinctes), MUC16 5/44
(41 distinctes) ; PGC, MUCL3, CR2, KRT20, MUC2, CEACAM5, CLDN18, REG4 :
0 égalité.

Runs : 10 réels locaux + 200 nuls par rotation (builder 894, graines
fraîches r0 28001–28200 … r9 29801–30000, sans recouvrement avec
§8.124–§8.127 ; 195 par rotation sur GitHub Actions en blocs de 5 graines
— leçon r1 §8.125 —, 5 ancres locales par rotation). Volume gelé :
**2 010 runs** (1 950 GitHub + 60 locaux). Deux matrices GitHub de 195 jobs
(nulls-a r0–r4, nulls-b r5–r9 ; une matrice unique de 390 jobs est
interdite par la limite GitHub de 256). Porte d'équivalence franchie avant
les matrices (SHA du pipeline, du builder et des 10 CSV vérifiés sur le
runner ; nul r0 graine 28001 reconstruit et identique au SHA local gelé
`f69eb278…555c`). Run GitHub 51043557171 terminé en succès le 22 décembre
2026 à 08h39 EST, 391/391 jobs vérifiés un par un (porte + 390 blocs),
390 artefacts, 0 échec ; ancre locale 60/60 terminée à 09h18:08 EST
(journal `lot_8129.log`, « LOT 8129 LOCAL TERMINE 2026-12-22T14:18:08Z »).

**Incidents nommés.** L'ancre locale a été tuée par des redémarrages de la
machine au moins 5 fois (à 2/60, 20/60, 28/60, 32/60, 36/60 runs) ; chaque
fois, le lanceur reprenable l'a relancée sans écraser aucun dossier de run,
et elle a terminé 60/60, 0 run valide perdu. Le téléchargement des
artefacts GitHub a d'abord échoué en un seul lot (2 fichiers sur 390), puis
réussi rotation par rotation en lots de 39 (r0–r9) ; deux tâches de
téléchargement sont mortes en cours de route (r1 après 2 fichiers, r8 après
3 fichiers : b0, b1, b35 sur disque) et ont été relancées pour les seuls
manquants ; au final 390/390 artefacts uniques sur disque, 0 manquant,
0 doublon. L'extraction a été interrompue une fois par un redémarrage,
puis reprise sur son checkpoint incrémental (artefacts déjà extraits
sautés à SHA identique) jusqu'à complétion. Aucun run perdu, aucun doublon
dans les 2 010 scores.

#### 8.129.2 Ce qui a été fait

1. Extraction GitHub en flux depuis les 390 zips d'artefacts
   `nulls-8129-r{0..9}-b{0..38}` (1 950 scores, 195 par rotation), identité
   de chaque run vérifiée (contrôle, cible selon rotation, n=44),
   inventaire SHA-256 des zips : `extraction_8129_github.json`,
   `artefacts_8129_sha.json`.
2. Extraction locale de l'ancre (60 scores : 10 réels batterie complète +
   50 nuls), identité vérifiée de même.
3. Fusion : phase `final` de `extract_8129.py` (gelé avant les runs,
   SHA-256 `2ecb5f5d…175f`) → `extraction_8129.json`, **2 010 scores** avec
   provenance par score (source, graine, rotation). Tables :
   `table_8129_rotations.csv`, `table_8129_2000nuls.csv` (2 000 nuls).
4. Verdicts des 10 rotations selon la règle gelée §8.93 §4 (plancher 0,07),
   lecture gelée §3 du protocole appliquée.
5. Vérification indépendante par le vérificateur gelé
   `verify_8129_independent.py` (SHA-256 `146309f5…7604`, ré-extraction
   complète depuis les sources brutes, percentile linéaire manuel, règle
   réimplémentée depuis le texte) : **écart 0** sur les 2 010 scores et les
   10 verdicts (voir §8.129.8).
6. Diagnostics descriptifs gelés (`diagnostics_8129.py`, SHA-256
   `ea9d5e7d…4a5d`, aucun run supplémentaire) : les 12 loupes, les égalités
   par contrôle, la taille n=44 contre les cohortes basculées.
7. Compagnons directs : Spearman de chaque flux analysé contre la loupe,
   Δρ médian, flux positifs — ne décident pas.

Les points de comparaison KRAS (registre), CLDN18 (§8.125 r3) et REG4
(§8.125 r9) sont réutilisés tels quels ; aucun re-run.

#### 8.129.3 Tableau des verdicts — les 12 loupes

| r | loupe | source | réel | médiane nuls | p95 | % sous plancher | rang | verdict | MC réel | MC ≥ réel |
|---|-------|--------|------|--------------|-----|-----------------|------|---------|---------|-----------|
| — | KRAS (axe registre) | registre §8.98/§8.125 | 0,2542 | — | — | 24,0 % (48/200) | 171/201 | NON | — | — |
| — | CLDN18 | §8.125 r3, réutilisé | 0,2628 | 0,2027 | 0,2798 | 38,0 % (76/200) | 187/201 | NON | — | 21/200 |
| — | REG4 | §8.125 r9, réutilisé | 0,2630 | 0,2038 | 0,2797 | 40,5 % (81/200) | 179/201 | NON | — | 15/200 |
| 0 | PGC | §8.129 | 0,2639 | 0,1956 | 0,2687 | 49,5 % (99/200) | 190/201 | NON | 0,3911 | 6/200 |
| 1 | MUC17 | §8.129 | 0,3474 | 0,1997 | 0,2705 | 97,0 % (194/200) | 201/201 | **SOLIDE** | 0,4041 | 1/200 |
| 2 | MUCL3 | §8.129 | 0,3353 | 0,2064 | 0,2797 | 90,5 % (181/200) | 200/201 | FRAGILE | 0,4012 | 2/200 |
| 3 | CR2 | §8.129 | 0,1500 | 0,2068 | 0,2773 | 0,0 % (0/200) | 17/201 | NON | 0,3744 | 180/200 |
| 4 | KRT20 | §8.129 | 0,1811 | 0,2056 | 0,2822 | 0,0 % (0/200) | 62/201 | NON | 0,3781 | 133/200 |
| 5 | MUC2 | §8.129 | 0,2693 | 0,2018 | 0,2866 | 48,5 % (97/200) | 185/201 | NON | 0,3912 | 15/200 |
| 6 | GSTM1 | §8.129 | 0,2228 | 0,2044 | 0,2824 | 8,0 % (16/200) | 124/201 | NON | 0,3821 | 92/200 |
| 7 | CEACAM5 | §8.129 | 0,2466 | 0,2043 | 0,2775 | 26,5 % (53/200) | 171/201 | NON | 0,3885 | 22/200 |
| 8 | CLCA1 | §8.129 | 0,2299 | 0,1994 | 0,2759 | 12,0 % (24/200) | 158/201 | NON | 0,3862 | 34/200 |
| 9 | MUC16 | §8.129 | 0,3001 | 0,2034 | 0,2998 | 72,0 % (144/200) | 191/201 | FRAGILE | 0,3963 | 7/200 |

(n=44 organoïdes sur toutes les lignes. Le MC des loupes réutilisées n'est
pas repris ici, sauf le compte MC ≥ réel déjà publié §8.125.)

Lecture gelée : une rotation SOLIDE (MUC17), donc la structure existe sous
une autre loupe et GDC_ORGANOID rejoint les paires basculées. Les écarts
réel−médiane racontent la gradation : +0,148 sous MUC17 et +0,129 sous
MUCL3, contre +0,060 sous CLDN18 et +0,059 sous REG4 (§8.125), +0,068 sous
PGC, +0,068 sous MUC2, +0,097 sous MUC16, et négatifs sous CR2 (−0,057) et
KRT20 (−0,025). Sur r1, 6 nuls restent au-dessus du plancher (graines
28203, 28208, 28222, 28303, 28344, 28395 ; le plus haut, s28203 à 0,3276,
est à 0,020 sous le réel — le rang reste 201/201, aucun nul ne dépasse le
réel). Sur r2, un seul nul dépasse le réel (rang 200/201) et 19 nuls sont
au-dessus du plancher : il en fallait au plus 10 pour SOLIDE. Le MC
secondaire suit ici le même ordre que maxsep sur les trois rotations de
tête (1/200, 2/200, 7/200 nuls MC ≥ réel) — concordance nommée, le MC ne
juge toujours pas.

#### 8.129.4 Rotation par rotation

**r1 — GDC_ORGANOID sous MUC17 (n=44) — SOLIDE, la loupe qui bascule.**
Question posée : rangés par MUC17 croissant, les 44 organoïdes montrent-ils
un pas que les nuls permutés ne montrent pas ? Ce qui a été fait : 1 réel
local + 200 nuls (graines 28201–28400), cible PGC, 11 flux analysés (PGC,
REG4, CLDN18, MUCL3, CR2, KRT20, MUC2, GSTM1, CEACAM5, CLCA1, MUC16).
Chiffre : réel 0,3474, médiane des nuls 0,1997, p95 0,2705, 194/200 sous le
plancher, rang 201/201 — **SOLIDE** selon la règle gelée (réel > p95 et
≥ 95 % sous le plancher). Exemple nommé : le nul le plus proche du réel,
graine 28203 (0,3276), reste 0,020 sous le réel ; sous KRAS, au contraire,
30 nuls sur 200 dépassaient le réel (rang 171/201). Seuil du pas : 40,91 %
des échantillons, valeur brute MUC17 0,8969 TPM — le pas est au milieu de
l'ordre, pas tardif comme les basculements CLDN18/REG4 de §8.125/§8.127
(75–90 %). Égalités MUC17 : 5/44 lignes à la même valeur, limite nommée,
elle ne borne pas cette rotation comme elle borne CLCA1. Ce que ça veut
dire, selon la lecture gelée : la structure existe sous la loupe MUC17,
GDC_ORGANOID rejoint les paires basculées. Ce que ça ne veut pas dire :
que MUC17 « cause » le pas, ni que MUC17 est la loupe biologiquement
juste, ni que le seuil à 40,91 % sépare des organoïdes en groupes
cliniques — aucune étiquette clinique n'entre dans le pipeline, et la
réponse thérapeutique n'est pas testée (§8.112).

**r2 — GDC_ORGANOID sous MUCL3 (n=44) — FRAGILE, à 9 nuls du SOLIDE.**
Question posée : la loupe MUCL3 (ex-DPCR1, remappage §8.85 nommé partout)
voit-elle le pas ? Ce qui a été fait : 1 réel local + 200 nuls (graines
28401–28600), cible PGC, 11 flux analysés (PGC, REG4, CLDN18, MUC17, CR2,
KRT20, MUC2, GSTM1, CEACAM5, CLCA1, MUC16). Chiffre : réel 0,3353, médiane
0,2064, p95 0,2797, 181/200 sous le plancher (90,5 %), rang 200/201 —
**FRAGILE** : le réel dépasse largement le p95 (+0,056) mais 19 nuls
restent au-dessus du plancher, là où SOLIDE en tolère au plus 10. Exemple
nommé : le nul graine 28428 (0,3261) est à 0,009 du réel, et un nul dépasse
le réel (max des nuls 0,3360). Seuil : 50,00 %, valeur brute MUCL3
143,6638 TPM. Ce que ça veut dire : MUCL3 déplace le verdict presque
jusqu'au renversement ; lu en chaîne avec MUC17 (les deux loupes sont
corrélées, Spearman +0,63, §8.129.6), c'est le même bloc de flux qui porte
le pas, vu par deux loupes voisines — pas deux preuves indépendantes. Ce
que ça ne veut pas dire : FRAGILE n'est pas « presque SOLIDE donc SOLIDE » ;
la règle gelée juge, et elle dit FRAGILE.

**r9 — GDC_ORGANOID sous MUC16 (n=44) — FRAGILE.** Question posée : la
loupe MUC16, négativement corrélée au bloc mucus sur presque toutes les
rotations antérieures, voit-elle un pas ? Ce qui a été fait : 1 réel local
+ 200 nuls (graines 29801–30000), cible PGC, 11 flux analysés (PGC, REG4,
CLDN18, MUC17, MUCL3, CR2, KRT20, MUC2, GSTM1, CEACAM5, CLCA1). Chiffre :
réel 0,3001, médiane 0,2034, p95 0,2998, 144/200 sous le plancher (72,0 %),
rang 191/201 — **FRAGILE** : le réel dépasse le p95 de justesse (+0,0003)
mais 56 nuls restent au-dessus du plancher. Seuil : 59,09 %, valeur brute
MUC16 0,0025 TPM — un seuil dans les très basses valeurs de MUC16, à lire
avec prudence (5/44 lignes en égalité). Le compagnon Δρ médian est négatif
(−0,258, 3 flux positifs sur 11) : l'ordre MUC16 est l'ordre inverse du
bloc mucus, et le pas FRAGILE y est cohérent avec un pas vu « à rebours ».
Ce que ça veut dire : une troisième loupe déplace le verdict sans le
renverser franchement. Ce que ça ne veut pas dire : un consensus — aucun
n'était exigé, chaque rotation est jugée sur sa propre preuve.

**r0 — GDC_ORGANOID sous PGC, cible REG4 (n=44) — NON, de justesse sur le
plancher.** Ce qui a été fait : 1 réel local + 200 nuls (graines
28001–28200), cas diagonal §8.122 (contrôle PGC, cible REG4). Chiffre :
réel 0,2639, médiane 0,1956, p95 0,2687, 99/200 sous le plancher (49,5 %),
rang 190/201 — **NON** : le réel est sous le p95 et juste sous la barre des
50 % sous le plancher (il manquait 1 nul pour 50,0 %, ce qui n'aurait
toujours pas suffi sans dépasser le p95). Seuil : 40,91 %, valeur brute PGC
4,7666 TPM. Exemple nommé : le rang 190/201 dit que presque tous les nuls
sont sous le réel, mais le plancher dit qu'ils n'en sont pas assez loin —
c'est exactement la distinction que la règle gelée encode. Ce que ça veut
dire : l'ordre PGC porte un signal faible, du même ordre que CLDN18/REG4
(écart réel−médiane +0,068). Ce que ça ne veut pas dire : « presque
FRAGILE donc structure » ; le verdict gelé est NON.

**r5 — GDC_ORGANOID sous MUC2 (n=44) — NON, même forme que r0.** 1 réel +
200 nuls (graines 29001–29200), cible PGC. Réel 0,2693, médiane 0,2018,
p95 0,2866, 97/200 sous le plancher (48,5 %), rang 185/201 — **NON**.
Seuil : 59,09 %, valeur brute MUC2 0,1139 TPM. Écart réel−médiane +0,068,
comme PGC, CLDN18 et REG4 : quatre loupes du bloc mucus voient le même
signal faible, sous la barre. Ce que ça veut dire : le signal faible est
réel au sens descriptif (rangs 179–190/201 sur ces quatre loupes), mais il
ne franchit la règle gelée que sous MUC17, et presque sous MUCL3. Ce que ça
ne veut pas dire : quatre NON faibles ne s'additionnent pas en un SOLIDE.

**r7 — GDC_ORGANOID sous CEACAM5 (n=44) — NON.** 1 réel + 200 nuls
(graines 29401–29600), cible PGC. Réel 0,2466, médiane 0,2043, p95 0,2775,
53/200 sous le plancher (26,5 %), rang 171/201 — **NON**, le même rang que
sous KRAS. Seuil : 40,91 %, valeur brute CEACAM5 306,2976 TPM. Ce que ça
veut dire : l'ordre CEACAM5 ne porte pas plus de pas que l'ordre KRAS sur
cette cohorte. Ce que ça ne veut pas dire : rien sur CEACAM5 dans d'autres
cohortes — le verdict est sur le couple (cohorte, ordre).

**r8 — GDC_ORGANOID sous CLCA1 (n=44) — NON, rotation bornée par les
égalités.** 1 réel + 200 nuls (graines 29601–29800), cible PGC. Réel
0,2299, médiane 0,1994, p95 0,2759, 24/200 sous le plancher (12,0 %), rang
158/201 — **NON**. Seuil : 50,00 %, valeur brute CLCA1 0,0 TPM. Limite
nommée d'avance et confirmée : 35/44 lignes partagent la même valeur CLCA1
(10 distinctes) ; sur ces 35 lignes, l'ordre conservé est l'ordre KRAS
d'origine, la loupe n'ordonne presque rien. Ce que ça veut dire : cette
rotation ne pouvait presque rien montrer, quel que soit son verdict — son
NON pèse moins que les autres. Ce que ça ne veut pas dire : que CLCA1 est
sans rapport avec la structure ; le test est borné, pas négatif au sens
fort.

**r6 — GDC_ORGANOID sous GSTM1 (n=44) — NON.** 1 réel + 200 nuls (graines
29201–29400), cible PGC. Réel 0,2228, médiane 0,2044, p95 0,2824, 16/200
sous le plancher (8,0 %), rang 124/201 — **NON**. Seuil : 59,09 %, valeur
brute GSTM1 0,0268 TPM. Égalités : 16/44 lignes à la même valeur (29
distinctes), limite nommée. Fait descriptif à noter : GSTM1 est pourtant
fortement corrélé à MUC17 (Spearman +0,64) et à MUCL3 (+0,58) sur cette
cohorte (§8.129.6), mais son ordre, troué par les égalités, ne porte pas le
pas. Ce que ça veut dire : corrélation de rang et pas seuillé ne sont pas
la même mesure. Ce que ça ne veut pas dire : que le SOLIDE MUC17 est un
artefact de corrélation — le verdict MUC17 est jugé contre ses propres
200 nuls permutés.

**r4 — GDC_ORGANOID sous KRT20 (n=44) — NON, réel sous la médiane.** 1 réel
+ 200 nuls (graines 28801–29000), cible PGC. Réel 0,1811, médiane 0,2056,
p95 0,2822, 0/200 sous le plancher, rang 62/201 — **NON** franc : 138 nuls
sur 200 dépassent le réel. Seuil : 40,91 %, valeur brute KRT20 3,3185 TPM.
Ce que ça veut dire : l'ordre KRT20 détruit le signal au lieu de le porter,
comme un ordre sans rapport avec le bloc. Ce que ça ne veut pas dire : une
preuve contre la structure — un ordre qui ne porte rien est une information
sur l'ordre, pas sur la cohorte.

**r3 — GDC_ORGANOID sous CR2 (n=44) — NON, le plus franc des 12.** 1 réel +
200 nuls (graines 28601–28800), cible PGC. Réel 0,1500, médiane 0,2068,
p95 0,2773, 0/200 sous le plancher, rang 17/201 — **NON** : 183 nuls sur
200 dépassent le réel, écart réel−médiane −0,057, le seul fortement négatif
avec KRT20. Seuil : 40,91 %, valeur brute CR2 0,1452 TPM. Le compagnon Δρ
médian est nul (+0,002, 6 flux positifs sur 11) : l'ordre CR2 est sans
rapport monotone avec les flux analysés, et le pas y est absent. Ce que ça
veut dire : CR2 est, sur cette cohorte, l'ordre le plus étranger au bloc —
le témoin négatif interne du lot. Ce que ça ne veut pas dire : rien sur CR2
ailleurs.

**Chaîne des seuils (lecture descriptive gelée).** Lus en chaîne causale
comme le demande la règle des rotations, les écarts réel−médiane ordonnent
les 12 loupes : CR2 −0,057 et KRT20 −0,025 (ordres étrangers au bloc),
GSTM1 +0,018 et CLCA1 +0,031 (ordres troués par les égalités), CEACAM5
+0,042, REG4 +0,059 et CLDN18 +0,060 (§8.125), PGC +0,068 et MUC2 +0,068
(signal faible du bloc mucus), MUC16 +0,097 (le bloc vu à rebours), MUCL3
+0,129, MUC17 +0,148 (le pas franchit la barre). Les seuils des rotations
de tête sont au milieu de l'ordre (MUC17 40,91 %, MUCL3 50,00 %), pas
tardifs comme les basculements CLDN18/REG4 des cohortes de patients
(§8.125, §8.127) : sur 44 organoïdes, le pas MUC17 sépare l'ordre en deux
moitiés plutôt qu'il n'isole une queue. Plusieurs seuils critiques se
succèdent en chaîne ; aucun consensus n'était exigé et aucun n'est lu.

#### 8.129.5 Batterie complète par rotation (diagnostics internes — ne renversent pas les verdicts)

Question : les diagnostics internes du pipeline racontent-ils la même
histoire que les verdicts de permutation ? Ce qui a été fait : extraction,
pour chaque réel, du seuil maxsep, de la cascade F1/F2 (cinq positions T−2
à T+2), de Delta, de la falsification interne, de L7a/L7b et des scores Q
— quand le JSON les porte. Exemple nommé : sur r2 (MUCL3, FRAGILE), la
cascade monte de 72,5 % (T−2) à 86,3 % (T−1), 93,1 % (T0), 96,1 % (T+1),
99,1 % (T+2) : transition localisée et saturée, cohérente avec un réel au
rang 200/201. Sur r1 (MUC17, SOLIDE), la cascade va de 56,3 % à 61,3 %,
67,9 %, 74,8 %, 74,8 % : transition réelle mais moins saturée, cohérente
avec un SOLIDE à 194/200 plutôt que 200/200. Sur r3 (CR2, NON franc), la
cascade part de 0,0 % et ne dépasse pas 36,1 % : pas de transition.

| r | loupe | seuil % (brut TPM) | cascade T−2/T−1/T0/T+1/T+2 (%) | F1 max | F2 max | Delta | falsification | L7a (dir./conf.) | L7b |
|---|-------|--------------------|--------------------------------|--------|--------|-------|---------------|------------------|-----|
| 0 | PGC | 40,91 (4,7666) | 6,8 / 31,7 / 36,1 / 61,3 / 61,3 | 16,21 | 2,54 | 0,8799 | 1,4731 signif. | up / 0,344 | FRAGILE |
| 1 | MUC17 | 40,91 (0,8969) | 56,3 / 61,3 / 67,9 / 74,8 / 74,8 | 183,49 | 40,06 | 0,7904 | 1,3784 signif. | down / 0,206 | FRAGILE |
| 2 | MUCL3 | 50,00 (143,6638) | 72,5 / 86,3 / 93,1 / 96,1 / 99,1 | 313,91 | 30,10 | 1,3164 | 1,4523 signif. | down / 0,191 | FRAGILE |
| 3 | CR2 | 40,91 (0,1452) | 0,0 / 13,5 / 20,3 / 24,8 / 36,1 | 181,32 | 41,37 | 0,8424 | 1,7962 signif. | up / 0,347 | FRAGILE |
| 4 | KRT20 | 40,91 (3,3185) | 31,7 / 51,1 / 61,3 / 65,6 / 74,8 | 175,73 | 33,16 | 0,8647 | 1,5068 signif. | up / 0,362 | FRAGILE |
| 5 | MUC2 | 59,09 (0,1139) | 0,8 / 3,8 / 6,8 / 13,5 / 48,8 | 180,09 | 33,52 | 1,2064 | 1,5126 signif. | up / 0,323 | FRAGILE |
| 6 | GSTM1 | 59,09 (0,0268) | 22,5 / 31,9 / 36,1 / 43,5 / 43,5 | 176,37 | 32,45 | 1,2611 | 1,5805 signif. | down / 0,218 | FRAGILE |
| 7 | CEACAM5 | 40,91 (306,2976) | 51,1 / 58,9 / 63,2 / 70,2 / 100,0 | 195,77 | 34,68 | 1,3191 | 1,6297 signif. | up / 0,336 | FRAGILE |
| 8 | CLCA1 | 50,00 (0,0) | 31,7 / 51,1 / 61,3 / 65,6 / 74,8 | 182,32 | 33,93 | 1,3629 | 1,6658 signif. | down / 0,220 | FRAGILE |
| 9 | MUC16 | 59,09 (0,0025) | 3,0 / 6,0 / 9,0 / 13,5 / 46,1 | 137,38 | 15,48 | 1,4689 | 1,5630 signif. | up / 0,323 | FRAGILE |

(Seuils et phases sur tous les flux, ordres d'estimateurs et scores Q1–Q6
par flux : dans `extraction_8129.json`, champs `reel` et `scores_Q`. Les
F1/F2 maxima bruts dépendent des unités du contrôle (TPM) et ne se
comparent pas entre rotations ni entre cohortes — le F1 max de r0, 16,21,
est dans les unités PGC, les autres dans les unités de leur contrôle.)

Ce que ça veut dire : les cascades ordonnent les rotations comme les
verdicts — saturées sur MUCL3, montantes sur MUC17, plates sur CR2 — et les
seuils maxsep des rotations de tête (40,91 %, 50,00 %) sont au milieu de
l'ordre. Ce que ça ne veut pas dire : les diagnostics internes restent des
diagnostics. Discordances nommées, comme l'exige la leçon §8.31 : la
falsification interne est significative sur les 10 rotations, y compris
les 7 NON et le NON franc CR2 (1,7962, la plus haute du lot) — elle ne
sépare pas les verdicts et ne renverse ni ne confirme aucun d'eux ; L7b dit
FRAGILE sur les 10 rotations (verdict L7b fermé non informatif, mode
« light » à n=44) ; Delta va de 0,7904 (r1) à 1,4689 (r9) sans lecture de
verdict (Delta non élucidé, §8.103). Observation de fidélité nommée,
reproduite telle quelle sans correction : le % du seuil maxsep diffère du
% T0 de la cascade pour la même position brute du contrôle (ex. r1 :
40,91 % contre 67,9 %, valeur brute 0,8969 TPM concordante) — même écart de
forme que ceux nommés à la publication §8.124–§8.127 ; les deux valeurs
sont rapportées, aucune n'est corrigée.

#### 8.129.6 Compagnons directs et diagnostics descriptifs gelés (ne décident pas)

Spearman de chaque flux analysé contre la loupe, sur le CSV de rotation :
Δρ médian +0,267 (r1 MUC17, 8 flux positifs sur 11), +0,319 (r2 MUCL3,
10 sur 11), −0,258 (r9 MUC16, 3 sur 11), +0,258 (r0 PGC, 8 sur 11), +0,073
(r5 MUC2, 7 sur 11), +0,111 (r7 CEACAM5, 7 sur 11), +0,149 (r8 CLCA1,
9 sur 11), +0,272 (r6 GSTM1, 8 sur 11), +0,149 (r4 KRT20, 9 sur 11), +0,002
(r3 CR2, 6 sur 11). Le bloc mucus suit les loupes de tête (r1 : GSTM1
+0,64, MUCL3 +0,63, REG4 +0,61, PGC +0,42, CLDN18 +0,30, MUC16 −0,45 ;
r2 : MUC17 +0,63, PGC +0,60, GSTM1 +0,58, REG4 +0,46, CLDN18 +0,39, MUC16
−0,31). Exemples nommés : MUC17 et MUCL3 sont corrélés entre eux à +0,63 —
le SOLIDE et le FRAGILE de tête ne sont pas deux preuves indépendantes, ce
que la lecture gelée n'exigeait pas ; GSTM1, corrélé à +0,64 avec MUC17,
donne pourtant NON comme loupe (égalités 16/44, §8.129.4 r6) ; MUC16 est
négatif contre tout le bloc et son Δρ médian est le seul négatif. Ce que ça
veut dire : le compagnon mesure une tendance monotone, le verdict mesure un
pas ; ici les deux racontent la même histoire en tête du classement et
divergent là où les égalités trouent l'ordre. Ce que ça ne veut pas dire :
Δρ ne « renforce » pas le SOLIDE — il décrit, et le verdict gelé juge seul.

Diagnostics descriptifs gelés (`diagnostics_8129.json`) : le tableau des
12 loupes est en §8.129.3 ; les égalités par contrôle sont en §8.129.1 ;
la taille n=44 de GDC_ORGANOID contre les cohortes basculées sous CLDN18
(GSE71729 n=145, GSE62452 n=69, GSE21501 n=132, GSE194249 n=84, GSE205154
n=218, CPTAC-3 n=161) : GDC_ORGANOID est la plus petite cohorte du groupe,
descriptif seulement, aucune inférence causale n→verdict sans test dédié.
Ce que ça veut dire : le basculement de GDC_ORGANOID a eu lieu malgré la
plus petite taille et malgré des organoïdes au lieu de tumeurs. Ce que ça
ne veut pas dire : que la taille explique les NON CLDN18/REG4 — ce test ne
le tranche pas, et le protocole l'avait dit d'avance.

#### 8.129.7 Limites nommées

1. **Multiplicité des loupes** : le SOLIDE MUC17 est la meilleure de
   12 loupes testées sur cette cohorte (10 ici, CLDN18/REG4 §8.125, KRAS au
   registre). Comparaisons multiples descriptives, aucun claim FWER ;
   chaque rotation jugée sur sa propre preuve, lecture descriptive gelée,
   registre ordinaire inchangé **8/21** quel que soit le résultat. Un
   SOLIDE parmi 12 n'a pas le poids d'un SOLIDE pré-annoncé sur une loupe
   unique — c'est le prix, nommé, de la rotation complète des contrôles.
2. **Loupes de tête corrélées** : MUC17 et MUCL3 à Spearman +0,63 sur cette
   cohorte ; le SOLIDE et le FRAGILE de tête ne sont pas indépendants.
   Aucun consensus n'était exigé ; la chaîne des écarts (§8.129.4) est la
   lecture, pas un vote.
3. **Organoïdes, pas patients** : organoïdes tumoraux dérivés de patients,
   pas des tumeurs primaires, pas de micro-environnement tumoral ; 44
   fichiers Tumor pour 38 cas (3 cas multi-fichiers, 9 lignes sur 44,
   dépendance partielle déclarée, unité gelée = fichier, §8.85) ; n=44,
   proche du minimum v6.2 fast (40), plus petite cohorte des basculées.
4. **Égalités fortes** : CLCA1 35/44 lignes à la même valeur (rotation
   bornée, son NON pèse moins), GSTM1 16/44, MUC17 5/44, MUC16 5/44 ; tri
   stable, ordre KRAS conservé sur les lignes en égalité.
5. **MUCL3 ex-DPCR1** : remappage §8.85 nommé partout ; DPCR1 absent comme
   ligne dans la quantification GENCODE v36, MUCL3 = locus remappé
   (`ENSG00000168631.13`).
6. **Incidents d'exécution nommés** : ancre locale tuée par au moins
   5 redémarrages et relancée en reprenable à chaque fois (60/60 au final,
   0 run valide perdu) ; téléchargement des 390 artefacts en lots de 39 par
   rotation après échec du lot unique, deux tâches mortes en cours de route
   (r1, r8) relancées pour les seuls manquants, 390/390 au final ;
   extraction interrompue une fois par un redémarrage, reprise sur
   checkpoint incrémental. Aucun run perdu, aucun doublon.
7. **Analyse, pas prédiction** : aucun de ces verdicts ne parle de réponse
   au traitement (§8.112, non retesté). Le seuil ne prédit pas la réponse
   thérapeutique. Un SOLIDE ne veut pas dire remède.

#### 8.129.8 Provenance et vérification

- Protocole gelé : `PROTOCOL_8129_gdc_profondeur.md`, SHA-256
  `e437d9b09f23dbcd80a41dbbcf6fcf5475e84bffd495a1a2bdcf9de12649f71a` (gel
  22 décembre 2026 sur le mot de Zackary, 06h09 EST). Pipeline v6.2
  `f07567c4…3abf`, builder 894 `298a7791…c683`, constructeur
  `build_rotations_8129.py` `94e9ad28…98a1`, manifeste
  `rotations_8129_sha.json` `55b7ec9e…baf3`, workflow
  `pipeline-nulls-lot-8129-gdc-profondeur.yml` `4f4bf56e…6160`, lanceur
  `run_lot_8129.sh` `acecde9e…7e12` — aucun modifié.
- Données : NCI Genomic Data Commons, projet `ORGANOID-PANCREATIC` (Human
  Cancer Models Initiative / Next Generation Cancer Models), RNA-seq STAR
  Counts GENCODE v36, valeurs `tpm_unstranded` telles que fournies, 44
  fichiers Tumor (38 cas), 11 fichiers Normal exclus — portail :
  https://portal.gdc.cancer.gov/ . Nature des lignes : organoïdes tumoraux
  dérivés de patients, mesures instrumentales TPM telles que déposées, sans
  renormalisation, sans transformation log, sans imputation ; `step` = rang
  KRAS calculé par le constructeur §8.85, pas une mesure. Détail complet :
  `PROVENANCE_8129.md` et §8.85 (`section_8.85_gdc_mucl3.md`,
  `PROVENANCE_8125.md`). MUCL3 ex-DPCR1 : https://rest.genenames.org/fetch/prev_symbol/DPCR1
  et https://rest.genenames.org/fetch/symbol/MUCL3 .
- Runs : GitHub Actions run 51043557171, succès 391/391 (porte
  d'équivalence franchie, 390 blocs de 5 graines en deux matrices de 195),
  terminé le 22 décembre 2026 à 08h39 EST —
  https://github.com/FindPrint/tlogNext-cancer-pdac/actions/runs/51043557171 ;
  artefacts `nulls-8129-r{0..9}-b{0..38}` téléchargés 390/390 en lots de 39
  par rotation (deux tâches mortes en cours de route, r1 et r8, relancées
  pour les seuls manquants), 0 manquant, 0 doublon ; ancre locale 60/60
  (10 réels + graines 28001–28005, 28201–28205, …, 29801–29805, journal
  `lot_8129.log`, fin 2026-12-22T14:18:08Z ; au moins 5 redémarrages
  absorbés en reprenable, 0 run valide perdu).
- Fichiers : `artefacts_8129_sha.json` (390 artefacts, SHA-256
  `8a7bbf4b…a76a`), `extraction_8129_github.json` (1 950 scores,
  `947df5f6…7ddbd`), `extraction_8129.json` (2 010 scores, `128c0241…bb5`),
  `table_8129_rotations.csv` (`f0322e07…ff63`), `table_8129_2000nuls.csv`
  (2 000 nuls, `0926d6a2…5796`), `diagnostics_8129.json` (`441d6cd7…dc68`),
  scripts `extract_8129.py` (`2ecb5f5d…175f`),
  `verify_8129_independent.py` (`146309f5…7604`) et `diagnostics_8129.py`
  (`ea9d5e7d…4a5d`) gelés avant les runs, intacts.
- Vérification indépendante : ré-extraction des 2 010 scores depuis les
  sources brutes par le vérificateur gelé, recomptage
  médiane/p95/rang/verdicts par percentile linéaire manuel — **écart 0**,
  problèmes [], écarts [] (`verification_8129.json`, SHA-256 `f37fa0d2…d069` :
  2 010 scores vérifiés, 10 verdicts recalculés).
- Ce qui manque : rien pour les scores §8.129 ; la synthèse §8.128 a été
  mise à jour avec ce verdict le 22 déc. 2026 avant publication (correction
  datée dans la section) ; la fusion dans le livre blanc, les PDF et la
  Release restent au parent, sur le mot de Zackary (go publication combinée
  §8.128+§8.129 donné le 22 déc. 2026 à 10 h 52 EST).
