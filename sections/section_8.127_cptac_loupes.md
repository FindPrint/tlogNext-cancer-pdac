### 8.127 CPTAC-3 sous les loupes CLDN18 et REG4 : 2 SOLIDE / 2 — le NON §8.126 était une propriété de la loupe KRAS (21 décembre 2026)

#### Verdict d'abord

En langage simple : CPTAC-3, la 21e paire, ne montrait aucun pas quand on
rangeait ses 161 tumeurs par KRAS (§8.126 : NON, 0/200 nuls sous le
plancher). Rangée par CLDN18, elle montre un pas net ; rangée par REG4,
aussi. Son « non » disait donc « l'ordre KRAS ne porte pas de pas dans
CPTAC-3 », pas « CPTAC-3 n'a pas de structure ». C'est exactement le
comportement des cinq paires NON de §8.125 qui ont basculé sous CLDN18/REG4.
Il ne reste qu'une paire NON robuste aux trois loupes : les organoïdes GDC
(44 échantillons, §8.125).

**Chiffres.** Sur les 2 rotations complètes (200 nuls chacune, 402 runs au
total) : **2 SOLIDE, 0 FRAGILE, 0 NON**. Sous CLDN18 (bras primaire, r0) :
réel 0,3225, médiane des nuls 0,1818, p95 0,2348, **194/200 nuls sous le
plancher (97,0 %)**, rang 201/201 — **SOLIDE**. Sous REG4 (bras couple
apparié, r1) : réel 0,3507, médiane 0,1760, p95 0,2244, **200/200 sous le
plancher (100,0 %)**, rang 201/201 — **SOLIDE**. Point de comparaison KRAS
réutilisé (§8.126, aucun re-run) : réel 0,1832, rang 117/201, 0/200 — NON.
Lecture gelée appliquée mot pour mot : NON→SOLIDE sous CLDN18 = le NON
§8.126 était une propriété de la loupe KRAS (descriptif, registre inchangé).
Le registre ordinaire reste **8/21** : ce sont des rotations sur une paire
existante, comme §8.125, elles ne créent pas de paire.

Ce que ça veut dire : le verdict NON d'une paire est un verdict sur le couple
(cohorte, ordre), pas sur la cohorte seule — et CPTAC-3, cohorte
whole-transcriptome bulk où la plateforme n'était pas un confondant candidat
évident (limite nommée d'avance au protocole), le confirme au lieu de le
contredire. Ce que ça ne veut pas dire : que CPTAC-3 « répond » à quoi que
ce soit, ni que le pas CLDN18 ou REG4 prédit une réponse au traitement
(§8.112 a répondu non à cette question sur PRINCE, et elle n'est pas retestée
ici), ni qu'un mécanisme est démontré. Le pipeline mesure une structure
d'ordre, pas un mécanisme. Analyse uniquement, jamais prédiction.

#### Guide de lecture

Cette section répond à une seule question, gelée avant les runs : le NON de
CPTAC-3 sous KRAS (§8.126) est-il une propriété de la loupe KRAS ? On lit
d'abord le tableau des verdicts (§8.127.3), puis rotation par rotation
(§8.127.4) : pour chacune, ce qui a été fait, le chiffre, un exemple nommé,
ce que ça veut dire et ne veut pas dire. La batterie complète de chaque
rotation (seuils sur tous les flux, F1/F2 avant/après, Delta, L7b,
falsification, bruit) est en §8.127.5, les compagnons directs (corrélations
de rang) en §8.127.6, les limites en §8.127.7, la provenance en §8.127.8.

#### Glossaire

- **Loupe / contrôle** : le flux dont les valeurs rangent les échantillons
  (ici CLDN18 ou REG4 ; KRAS dans le verdict d'origine §8.126). Le contrôle
  n'est jamais analysé lui-même.
- **Flux analysé** : un gène mesuré dont on suit le comportement le long de
  l'ordre imposé par la loupe. Cible : PGC, sur les 2 rotations.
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

#### 8.127.1 Question et construction

Question gelée (protocole `PROTOCOL_8127_cptac_loupes.md`, SHA-256
`763f7a83…1834`, gelé le 21 décembre 2026 sur le mot de Zackary « Gèle et
lance §8.127 (CPTAC-3 sous CLDN18/REG4, 402 runs) », aucun run lancé avant
le gel ; le seul artefact construit avant le gel est le nul de porte, graine
27001, construction déterministe du builder gelé, pas un run) : le verdict
NON de CPTAC-3 est-il une propriété de la loupe KRAS ? §8.125 avait montré
que 5 des 6 paires NON basculent NON→SOLIDE sous CLDN18 et REG4, seul
GDC_ORGANOID restant NON sous les trois loupes. CPTAC-3, 21e paire NON
§8.126, était la seule paire NON jamais regardée sous une autre loupe.

Construction (mécanique §8.122/§8.123/§8.125 répliquée) : pour chaque loupe,
un CSV de rotation place le contrôle en colonne 0, trie les 161 lignes par
le contrôle croissant (tri stable), garde les 11 autres flux dans l'ordre v4
d'origine. Aucune valeur recalculée, imputée ni mise à l'échelle. Cible PGC
sur les 2 rotations. Source : `pdac_8126_cptac_fluxes.csv` (SHA-256
`6755ade8…ef73`, 161 cas, 12 flux + step KRAS, 0 manquante, revérifié au
gel) ; rotations `pdac_8127_cptac_rot_CLDN18.csv` (`d85f4e7b…7366`) et
`pdac_8127_cptac_rot_REG4.csv` (`e1a7e4e6…7fb5`), régénération par
`build_rotations_8127.py` vérifiée octet à octet au gel. Égalités de valeurs
du contrôle (tri stable, limite nommée) : CLDN18 0 égalité sur 161 valeurs ;
REG4 1 valeur égale (0,0 TPM) sur 3 lignes — l'ordre KRAS d'origine est
conservé sur ces 3 lignes.

Runs : 2 réels locaux + 200 nuls par rotation (builder 894, graines fraîches
r0 27001–27200, r1 27201–27400, sans recouvrement avec §8.124–§8.126 ; 195
par rotation sur GitHub Actions en blocs de 5 graines — leçon r1 §8.125 —,
5 ancres locales par rotation). Volume gelé : **402 runs**. Porte
d'équivalence franchie avant la matrice (SHA du pipeline, du builder et des
2 CSV vérifiés sur le runner ; nul r0 graine 27001 reconstruit et identique
au SHA local gelé `d2f23e97…42f`). Run GitHub 50932044059 terminé en succès,
79/79 jobs (porte + 78 blocs) ; ancre locale 12/12.

**Incidents nommés.** L'ancre locale a été relancée à 20h04 EST après
disparition du premier lancement ; le lanceur reprenable a repris sans
écraser aucun dossier de run et terminé 12/12 (journal `lot_8127.log`,
« LOT 8127 LOCAL TERMINE 2026-12-22T01:15:11Z »). Le fichier
`run_lot_8127.log` est vide (0 octet) : le journal effectif est
`lot_8127.log` — écart de nommage nommé, aucun run perdu. Aucun autre
incident : 78/78 artefacts GitHub téléchargés, 0 manquant, 0 doublon.

#### 8.127.2 Ce qui a été fait

1. Extraction GitHub en flux depuis les 78 zips d'artefacts
   `nulls-8127-r{0,1}-b{0..38}` (390 scores, 195 par rotation), identité de
   chaque run vérifiée (contrôle, cible PGC, n=161), inventaire SHA-256 des
   zips : `extraction_8127_github.json`, `artefacts_8127_sha.json`.
2. Extraction locale de l'ancre (12 scores : 2 réels batterie complète + 10
   nuls), identité vérifiée de même.
3. Fusion : phase `final` de `extract_8127.py` (gelé avant les runs,
   SHA-256 `9ab59d87…6c39`) → `extraction_8127.json`, **402 scores** avec
   provenance par score (source, graine, rotation). Tables :
   `table_8127_rotations.csv`, `table_8127_400nuls.csv` (400 nuls).
4. Verdicts des 2 rotations selon la règle gelée §8.93 §4 (plancher 0,07),
   lecture gelée §3 du protocole appliquée.
5. Vérification indépendante par le vérificateur gelé
   `verify_8127_independent.py` (SHA-256 `602c73d3…14c7`, ré-extraction
   complète depuis les sources brutes, percentile linéaire manuel, règle
   réimplémentée depuis le texte) : **écart 0** sur les 402 scores et les
   2 verdicts (voir §8.127.8).
6. Compagnons directs : Spearman de chaque flux analysé contre la loupe,
   Δρ médian, flux positifs — ne décident pas.

Le point de comparaison KRAS (`step`) est réutilisé tel quel (§8.126) ;
aucun re-run KRAS.

#### 8.127.3 Tableau des verdicts

| r | paire | loupe | n | réel | médiane nuls | p95 | % sous plancher | rang | verdict | MC réel | MC ≥ réel | KRAS réutilisé (réel, rang, %) |
|---|-------|-------|---|------|--------------|-----|-----------------|------|---------|---------|-----------|----------------------------------|
| 0 | CPTAC-3 | CLDN18 | 161 | 0,3225 | 0,1818 | 0,2348 | 97,0 % (194/200) | 201/201 | **SOLIDE** | 0,3490 | 16/200 | 0,1832, 117/201, 0,0 % NON |
| 1 | CPTAC-3 | REG4 | 161 | 0,3507 | 0,1760 | 0,2244 | 100,0 % (200/200) | 201/201 | **SOLIDE** | 0,3526 | 9/200 | idem r0 |

Lecture gelée : CPTAC-3 bascule NON→SOLIDE sous les deux loupes, bras
primaire CLDN18 compris. Les écarts réel−médiane sont de +0,141 (r0) et
+0,175 (r1), contre +0,006 sous KRAS (§8.126) ; le réel dépasse le p95 de
+0,088 (r0) et +0,126 (r1). Sur r0, 6 nuls restent au-dessus du plancher
(graines 27010, 27012, 27053, 27110, 27111, 27162 ; le plus haut, s27111 à
0,3124, est à 0,010 sous le réel — le rang reste 201/201, aucun nul ne
dépasse le réel sur aucune des deux rotations). Sur r1, le nul le plus haut
(0,2593) est à 0,091 sous le réel. Le MC secondaire ne sépare pas mieux :
16/200 (r0) et 9/200 (r1) nuls MC ≥ réel, discordance nommée en §8.127.5 —
le MC ne juge pas, maxsep juge.

#### 8.127.4 Rotation par rotation

**r0 — CPTAC-3 sous CLDN18 (n=161, RNA-seq STAR-Counts TPM, GENCODE v36) —
NON→SOLIDE, bras primaire.** Question posée : rangées par CLDN18 croissant,
les 161 tumeurs montrent-elles un pas que les nuls permutés ne montrent pas ?
Ce qui a été fait : 1 réel local + 200 nuls (graines 27001–27200), cible PGC,
11 flux analysés (PGC, REG4, MUC17, MUCL3, CR2, KRT20, MUC2, GSTM1, CEACAM5,
CLCA1, MUC16). Chiffre : réel 0,3225, médiane des nuls 0,1818, p95 0,2348,
194/200 sous le plancher, rang 201/201 — **SOLIDE** selon la règle gelée
(réel > p95 et ≥ 95 % sous le plancher). Exemple nommé : le nul le plus
proche du réel, graine 27111 (0,3124), reste sous le réel ; sous KRAS, au
contraire, 84 nuls sur 200 dépassaient le réel (rang 117/201). Seuil du pas :
86,75 % des échantillons, valeur brute CLDN18 133,4442 TPM — le pas est
tardif, dans le haut de l'ordre CLDN18. Ce que ça veut dire, selon la lecture
gelée : le NON §8.126 était une propriété de la loupe KRAS. Ce que ça ne veut
pas dire : que CLDN18 « cause » le pas, ni que le seuil à 86,75 % sépare des
patients en groupes cliniques — aucune étiquette clinique n'entre dans le
pipeline, et la réponse thérapeutique n'est pas testée (§8.112).

**r1 — CPTAC-3 sous REG4 (n=161, même cohorte) — NON→SOLIDE, bras couple
apparié.** Question posée : la loupe REG4, qui a fait basculer les cinq
paires de §8.125, fait-elle aussi basculer CPTAC-3 ? Ce qui a été fait :
1 réel local + 200 nuls (graines 27201–27400), cible PGC, 11 flux analysés
(PGC, CLDN18, MUC17, MUCL3, CR2, KRT20, MUC2, GSTM1, CEACAM5, CLCA1, MUC16).
Chiffre : réel 0,3507, médiane 0,1760, p95 0,2244, 200/200 sous le plancher,
rang 201/201 — **SOLIDE**, plus net que r0 (écart réel−médiane +0,175 contre
+0,141 ; aucun nul au-dessus du plancher). Seuil : 87,95 %, valeur brute REG4
56,9963 TPM — pas tardif aussi, cohérent avec r0 : les deux loupes placent le
pas dans le haut de leur ordre respectif. Ce que ça veut dire : le
basculement n'est pas un accident d'une seule loupe ; les deux loupes du bloc
mucus voient la structure que l'ordre KRAS ne porte pas. Ce que ça ne veut
pas dire : un consensus exigé ou obtenu — aucun consensus n'était requis par
la lecture gelée, chaque rotation est jugée sur sa propre preuve, et les deux
loupes sont corrélées entre elles (Spearman CLDN18–REG4 +0,57, §8.127.6) :
ce ne sont pas deux preuves indépendantes.

**Chaîne des seuils (lecture descriptive gelée).** Sous KRAS, le réel
(0,1832) collait à la médiane des nuls (0,1769, écart +0,006) : pas de pas
séparé. Sous CLDN18 puis REG4, l'écart réel−médiane passe à +0,141 puis
+0,175, avec des seuils tardifs (86,75 % et 87,95 %). Lu en chaîne causale
comme le demande la règle des rotations : l'ordre KRAS ne porte pas le pas,
les ordres du bloc mucus le portent, tard dans l'ordre — le même motif que
les cinq basculements de §8.125, dont plusieurs seuils tardifs (r1 75,76 %,
r6 86,36 %, r7 81,82 %, r10 82,93 %, r11 90,35 %).

#### 8.127.5 Batterie complète par rotation (diagnostics internes — ne renversent pas les verdicts)

Question : les diagnostics internes du pipeline racontent-ils la même histoire
que le verdict de permutation ? Ce qui a été fait : extraction, pour chaque
réel, du seuil maxsep, de la cascade F1/F2 (cinq positions T−2 à T+2), des
phases F1/F2 avant/après seuil par flux, des signes de dérivées, de Delta, de
la falsification interne, de L7a/L7b et du diagnostic de bruit — quand le JSON
les porte. Exemple nommé : sur r1 (REG4), la cascade part bas (7,7 % en T−2),
monte à 55,2 % (T−1) et 60,0 % (T0), puis sature à 99,4 % (T+1/T+2) :
transition localisée, cohérente avec le SOLIDE. Sur r0 (CLDN18), la cascade
part plus haut (36,0 % en T−2, 56,4 % T−1, 61,1 % T0, 97,1 % T+1/T+2) :
transition réelle mais moins franche, cohérente avec un SOLIDE à 194/200
plutôt que 200/200.

| r | seuil % (brut) | cascade T−2/T−1/T0/T+1/T+2 (%) | F1 max | F2 max | Delta | falsification signif. | L7a (dir./conf.) | L7b | régime dominant | bruit |
|---|----------------|--------------------------------|--------|--------|-------|------------------------|------------------|-----|-----------------|-------|
| 0 | 86,75 (133,4442) | 36,0 / 56,4 / 61,1 / 97,1 / 97,1 | 630,32 | 471,51 | 1,5399 | non (0,3764) | up / 0,242 | FRAGILE | criticality | Proxy de variance modéré |
| 1 | 87,95 (56,9963) | 7,7 / 55,2 / 60,0 / 99,4 / 99,4 | 733,69 | 565,15 | 1,5715 | oui (0,6443) | up / 0,237 | FRAGILE | criticality | Mixte |

Seuils et phases sur tous les flux analysés (phases F1 avant/après seuil par
flux, 29 estimateurs ; signes de dérivées d1/d2, négatifs/positifs) :

| flux | r0 F1 avant/après | r0 d1 −/+ | r0 d2 −/+ | r1 F1 avant/après | r1 d1 −/+ | r1 d2 −/+ |
|------|-------------------|-----------|-----------|-------------------|-----------|-----------|
| PGC (cible) | 2804 / 375 | 14 / 15 | 15 / 14 | 2825 / 348 | 20 / 9 | 10 / 19 |
| REG4 / CLDN18 | 2802 / 373 | 13 / 16 | 11 / 18 | 2842 / 349 | 16 / 13 | 12 / 17 |
| MUC17 | 2814 / 369 | 15 / 14 | 11 / 18 | 2842 / 348 | 13 / 16 | 10 / 19 |
| MUCL3 | 2794 / 346 | 20 / 8 | 17 / 11 | 2841 / 347 | 15 / 14 | 9 / 20 |
| CR2 | 2794 / 376 | 15 / 14 | 11 / 18 | 2840 / 346 | 19 / 10 | 10 / 19 |
| KRT20 | 2774 / 376 | 20 / 9 | 16 / 13 | 2814 / 348 | 19 / 10 | 12 / 17 |
| MUC2 | 2749 / 373 | 16 / 13 | 15 / 14 | 2818 / 344 | 19 / 10 | 10 / 19 |
| GSTM1 | 2646 / 362 | 16 / 12 | 12 / 16 | 2740 / 335 | 15 / 12 | 11 / 17 |
| CEACAM5 | 2814 / 370 | 19 / 10 | 12 / 17 | 2854 / 342 | 19 / 10 | 10 / 19 |
| CLCA1 | 2763 / 374 | 17 / 12 | 13 / 16 | 2784 / 347 | 17 / 12 | 9 / 20 |
| MUC16 | 2811 / 376 | 17 / 12 | 13 / 16 | 2838 / 346 | 19 / 10 | 11 / 18 |

(Ligne « REG4 / CLDN18 » : REG4 analysé sous loupe CLDN18 en r0, CLDN18
analysé sous loupe REG4 en r1 ; le contrôle n'est jamais analysé. MUCL3 et
GSTM1 comptent 28 estimateurs en r0, GSTM1 28 en r1, les autres flux 29 —
extrait tel quel du JSON. Phases F2 avant/après et ordres d'estimateurs par
flux : dans `extraction_8127.json`, champ `par_flux`.)

Ce que ça veut dire : les deux cascades montrent une transition localisée
avec saturation T+1/T+2, et les phases F1 par flux comptent ~2 800 phases
avant seuil contre ~350 après sur les 11 flux des deux rotations — cohérent
avec des seuils tardifs (86,75 % et 87,95 %) : l'essentiel de l'ordre est
« avant », le pas est dans le haut. Le régime dominant lit « criticality »
sur les deux rotations, comme les microarrays SOLIDE de §8.125. Ce que ça ne
veut pas dire : les diagnostics internes restent des diagnostics.
Discordances nommées, comme l'exige la leçon §8.31 : r0 est SOLIDE au verdict
de permutation avec falsification interne non significative (0,3764), r1
SOLIDE avec falsification significative (0,6443) — le diagnostic interne ne
renverse ni ne confirme le verdict ; L7b dit FRAGILE sur les 2 rotations
(verdict L7b fermé non informatif) ; Delta 1,5399 (r0) et 1,5715 (r1) sans
lecture de verdict (Delta non élucidé, §8.103) ; le MC secondaire compte
16/200 et 9/200 nuls ≥ réel alors que maxsep donne rang 201/201 aux deux —
le MC ne sépare pas, comme sur les lots antérieurs, et sa composante
robustesse est au plancher numérique sur les deux réels (≈1,88×10⁻³⁸).
Observation de fidélité nommée, reproduite telle quelle sans correction : le
% du seuil maxsep (86,75 % r0 ; 87,95 % r1) diffère du % T0 de la cascade
(61,1 % r0 ; 60,0 % r1) pour la même position brute du contrôle (133,4442 et
56,9963 TPM concordent) — même écart de forme que ceux nommés à la
publication §8.124–§8.126 ; les deux valeurs sont rapportées, aucune n'est
corrigée. Les F1/F2 maxima bruts dépendent des unités du contrôle (TPM) et
ne se comparent pas entre cohortes.

#### 8.127.6 Compagnons directs (ne décident pas)

Spearman de chaque flux analysé contre la loupe, sur le CSV de rotation :
Δρ médian +0,228 (r0, 8 flux positifs sur 11) et +0,227 (r1, 10 sur 11). Le
bloc mucus suit les deux loupes (r0 : PGC +0,59, REG4 +0,57, MUC17 +0,52,
MUCL3 +0,37 ; r1 : CLDN18 +0,57, CEACAM5 +0,56, MUC17 +0,48, PGC +0,36) ;
MUC16 est négatif sur les deux rotations (−0,41 r0, −0,30 r1), comme sur
10 des 12 rotations de §8.125 ; KRT20 et MUC2 sont proches de zéro sous
CLDN18 (−0,00 et −0,13). Exemple nommé : CLDN18 et REG4 sont corrélés entre
eux à +0,57 — les deux basculements ne sont pas deux preuves indépendantes,
ce que la lecture gelée n'exigeait pas. Ce que ça veut dire : le compagnon
mesure une tendance monotone, le verdict mesure un pas ; ici les deux
racontent la même histoire (bloc mucus positif, MUC16 négatif, pas seuillé
SOLIDE). Ce que ça ne veut pas dire : Δρ ne « renforce » pas les SOLIDE — il
décrit, et le verdict gelé juge seul.

#### 8.127.7 Limites nommées

1. **Deux rotations, comparaisons multiples descriptives** : aucun claim
   FWER ; chaque rotation jugée sur sa propre preuve, lecture descriptive
   gelée, registre ordinaire inchangé **8/21** quel que soit le résultat.
2. **Loupes corrélées** : CLDN18 et REG4 à Spearman +0,57 sur cette cohorte ;
   les 2 SOLIDE ne sont pas indépendants. Le bras primaire gelé est CLDN18 ;
   REG4 est la comparaison appariée.
3. **Plateforme** : CPTAC-3 est whole-transcriptome bulk FF treatment-naive —
   contrairement aux paires NON de §8.125 (microarrays, organoïdes, capture
   exome), la plateforme n'y est pas un confondant candidat évident. Le
   basculement ici pèse donc pour la lecture « propriété de la loupe » sans
   la prouver au-delà de cette cohorte.
4. **Limites héritées de §8.126, inchangées** : non-chevauchement patient
   non prouvable entre systèmes d'identifiants ; 161 cas GDC contre 140
   tumeurs dans Cao 2021 (pas de filtre de cellularité) ; DPCR1 absent comme
   ligne GENCODE v36, MUCL3 = locus remappé.
5. **Égalités REG4** : 1 valeur égale (0,0 TPM) sur 3 lignes, tri stable,
   ordre KRAS conservé sur ces lignes ; CLDN18 0 égalité.
6. **Incidents d'exécution nommés** : ancre locale relancée à 20h04 EST après
   disparition du premier lancement (reprenable, 12/12 au final, aucun
   dossier écrasé) ; `run_lot_8127.log` vide, journal effectif
   `lot_8127.log`. Aucun run perdu, aucun doublon.
7. **Analyse, pas prédiction** : aucun de ces verdicts ne parle de réponse
   au traitement (§8.112, non retesté). Le seuil ne prédit pas la réponse
   thérapeutique.

#### 8.127.8 Provenance et vérification

- Protocole gelé : `PROTOCOL_8127_cptac_loupes.md`, SHA-256
  `763f7a831a9208748a57608b31446fcfb9548ce54ccc870d2e69f9bf05341834` (gel
  21 décembre 2026 sur le mot de Zackary, 19h02 EST ; brouillon de
  préparation `PROTOCOL_8127_cptac_loupes_BROUILLON.md` `bc429e9b…cf3f0`
  conservé intact). Pipeline v6.2 `f07567c4…3abf`, builder 894
  `298a7791…c683`, constructeur `build_rotations_8127.py` `07e76749…1f23`,
  manifeste `rotations_8127_sha.json` `03e10f28…5bbb` — aucun modifié.
- Données : Cao L. et al., « Proteogenomic characterization of pancreatic
  ductal adenocarcinoma », Cell 2021 — article :
  https://doi.org/10.1016/j.cell.2021.08.023 ; PubMed :
  https://pubmed.ncbi.nlm.nih.gov/34534465/ . Dépôt : NCI Genomic Data
  Commons, projet CPTAC-3, RNA-seq STAR-Counts TPM GENCODE v36, 161 cas
  primaires FF treatment-naive — portail : https://portal.gdc.cancer.gov/ .
  Nature des lignes : mesures instrumentales TPM telles que déposées, sans
  re-transformation, sans imputation, sans mise à l'échelle ; `step` = rang
  KRAS calculé par le constructeur §8.126, pas une mesure. Détail complet :
  `PROVENANCE_8126.md` et `PROVENANCE_8127.md`.
- Runs : GitHub Actions run 50932044059, succès 79/79 (porte d'équivalence
  franchie, 78 blocs de 5 graines) —
  https://github.com/FindPrint/tlogNext-cancer-pdac/actions/runs/50932044059 ;
  artefacts `nulls-8127-r{0,1}-b{0..38}` téléchargés 78/78 (sessions
  `sess-3008648614` : 32 zips, `sess-1850062264` : 46 zips), 0 manquant,
  0 doublon ; ancre locale 12/12 (2 réels + graines 27001–27005 et
  27201–27205, journal `lot_8127.log`, fin 2026-12-22T01:15:11Z ; relance
  20h04 EST après disparition, `run_lot_8127.log` vide nommé).
- Fichiers : `artefacts_8127_sha.json` (78 artefacts, SHA-256
  `c0058806…48d0c1`), `extraction_8127_github.json` (390 scores,
  `22fdefdc…55c2a`), `extraction_8127.json` (402 scores, `3920c97a…03a7`),
  `table_8127_rotations.csv` (`1412fa28…5ea`), `table_8127_400nuls.csv`
  (400 nuls, `fbcaeb4a…85ca3`), scripts `extract_8127.py` (`9ab59d87…6c39`)
  et `verify_8127_independent.py` (`602c73d3…14c7`) gelés avant les runs,
  intacts.
- Vérification indépendante : ré-extraction des 402 scores depuis les
  sources brutes par le vérificateur gelé, recomptage
  médiane/p95/rang/verdicts par percentile linéaire manuel — **écart 0**,
  EXIT=0 (`verification_8127.json`, SHA-256 `968663a9…ac75` : couverture
  GitHub 390, local 10, réels 2 ; problèmes [], écarts []).
- Ce qui manque : rien pour les scores §8.127 ; la fusion dans le livre
  blanc, les PDF et la Release restent au parent, sur le mot de Zackary.
