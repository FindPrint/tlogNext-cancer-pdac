### 8.126 21e paire — CPTAC-3 PDAC (161 tumeurs primaires) : NON à 200 nuls, registre 8/21 (19 décembre 2026)

#### Verdict, en langage simple

**La 21e paire ne passe pas.** Sur 161 tumeurs du pancréas mesurées par une
autre équipe, avec une autre machine, le pipeline ne voit pas de structure
qui dépasse ce que le hasard produit : le score réel (0,1832) se place au
**117e rang sur 201** scores — au milieu du peloton des 200 mélanges
aléatoires. **Verdict gelé : NON.** Le registre passe donc de 8/20 à
**8/21 paires solides** : la nouvelle paire s'ajoute au dénominateur, pas
au numérateur.

En une image : on a rangé 161 tumeurs par leur niveau de KRAS, puis demandé
au pipeline si les 12 flux d'expression changent de régime le long de ce
rangement. Réponse mesurée : non, pas plus que si on mélangeait les
étiquettes au hasard. La porte locale (10 mélanges) disait déjà NON
(rang 6/11) ; les 200 mélanges du jugement confirment.

Ce résultat ne dit pas que la cohorte est mauvaise, ni que le pipeline est
cassé. Il dit que, sur cette cohorte-ci, avec ce contrôle-ci (KRAS), la
structure ordonnée que le pipeline a mesurée ailleurs n'est pas là. Les
8 paires solides restent solides ; les 13 autres restent non solides.
Aucun remède n'est démontré par cette section, et le seuil du pipeline ne
prédit toujours pas la réponse au traitement (§8.112, non retesté ici).

#### Guide de lecture

Cette section suit toujours le même ordre :

1. **La question posée** — avant tout résultat.
2. **La cohorte et sa provenance** — d'où viennent les 161 tumeurs, qui les
   a mesurées, ce qui manque.
3. **Ce qui a été fait** — les 211 runs (1 réel + 210 mélanges), où ils ont
   tourné, comment les scores ont été extraits et vérifiés.
4. **Les résultats chiffrés** — chaque nombre avec : la question, les
   faits, un exemple nommé, ce que ça veut dire, ce que ça ne veut pas
   dire.
5. **La batterie complète du run réel** — seuils sur tous les flux,
   dérivées F1/F2, cascade, diagnostics internes, et les discordances
   nommées entre diagnostics internes et verdict de permutation.
6. **Comparaison au registre** — descriptive seulement, aucune cause
   affirmée.
7. **Limites** — ce que cette section ne peut pas trancher.
8. **Fichiers et empreintes** — tout est rejouable.

#### Glossaire

- **Paire** : un couple (cohorte, contrôle) jugé ensemble. Ici : les
  161 tumeurs CPTAC-3 rangées par KRAS croissant.
- **Flux** : une série de mesures le long du rangement. Ici, 12 gènes
  mesurés dans chaque tumeur (PGC, REG4, CLDN18, MUC17, MUCL3, CR2, KRT20,
  MUC2, GSTM1, CEACAM5, CLCA1, MUC16).
- **Contrôle** : la colonne qui sert à ranger les tumeurs (ici le rang de
  KRAS, colonne `step`). Le contrôle n'est jamais un flux analysé.
- **Nul (mélange)** : les mêmes flux, mais avec les étiquettes de tumeurs
  mélangées au hasard. Si le réel ne dépasse pas les mélanges, il n'y a
  pas de structure ordonnée mesurable.
- **maxsep** : le score principal. Plus il est grand, plus le pipeline
  sépare nettement un « avant » et un « après » le long du rangement.
- **Plancher 0,07** : la marge minimale exigée entre le réel et un nul
  pour compter ce nul comme « sous le plancher ». Règle gelée §8.93 §4.
- **SOLIDE / FRAGILE / NON** : les trois verdicts gelés. SOLIDE = réel
  au-dessus du 95e percentile des nuls ET au moins 95 % des nuls sous le
  plancher. FRAGILE = réel au-dessus de la médiane mais pas au-dessus du
  95e percentile, ou 50–95 % sous le plancher. NON = réel sous la médiane,
  ou moins de 50 % sous le plancher.
- **Porte** : un premier jugement local à 10 nuls. Elle ne décide pas du
  registre ; elle est rapportée telle quelle.
- **Registre** : le compte des paires solides sur le total des paires
  jugées à 200 nuls (ici 8/21 après cette section).
- **MC** : le score secondaire Monte Carlo du pipeline. Il ne décide
  jamais seul.
- **Batterie** : l'ensemble des diagnostics que le pipeline calcule dans
  chaque run (29 estimateurs, seuils, dérivées, tests de bruit…).

#### 1. La question posée

La question a été gelée avant tout run (protocole
`PROTOCOL_8126_21e_paire.md`, SHA
`7aefe09551ccbf7e48483f0c6c8ded952816a1374bec8e9f3b741bc1b5687ec1`) :

> Sur une 21e paire indépendante, choisie avant tout run selon la
> hiérarchie gelée §8.109 (transcriptome entier d'abord, effectif
> ensuite), le pipeline mesure-t-il une structure ordonnée le long du
> rangement KRAS qui dépasse 200 mélanges aléatoires, selon la règle
> §8.93 §4 ?

Lecture gelée : SOLIDE → registre 9/21 ; FRAGILE ou NON → registre 8/21.
La paire est jugée sur sa propre preuve ; aucune comparaison au registre
ne change son verdict.

#### 2. La cohorte et sa provenance

**Qui a mesuré quoi.** La cohorte CPTAC-3 PDAC : 161 tumeurs primaires du
pancréas, congelées (FF), sans traitement avant prélèvement, mesurées en
RNA-seq transcriptome entier (STAR, TPM, GENCODE v36) et déposées au GDC.
Publication de référence : Cao et al., *Cell* 2021
(PMID [34534465](https://pubmed.ncbi.nlm.nih.gov/34534465/),
DOI [10.1016/j.cell.2021.08.023](https://doi.org/10.1016/j.cell.2021.08.023)).
Projet GDC : [CPTAC-3](https://portal.gdc.cancer.gov/projects/CPTAC-3).

**Comment les 161 lignes ont été produites.** 161 fichiers STAR du GDC
(empreintes par fichier dans `build_fluxes_8126_report.json`, manifeste
GDC `8423dd26…`), réduits aux 12 flux du projet + KRAS par
`build_fluxes_8126_cptac.py` (`58579f1b…`). CSV final
`pdac_8126_cptac_fluxes.csv`, SHA
`6755ade8c72c1cb1fe7f82f549808fdc422b5be705f6d986e39d89c8b2ffef73` :
161 lignes, colonne 0 = rang KRAS croissant (`step`), 0 valeur manquante,
0 égalité de KRAS. Les 12 flux et KRAS sont complets 161/161. Les
barcodes sont C3L/C3N : aucun barcode TCGA.

**Ce qui manque, nommé d'avance au protocole.** (a) Le non-chevauchement
patient par patient avec les 20 paires tenues n'est pas prouvable entre
systèmes d'identifiants ; il est établi au standard du projet (collecte
prospective CPTAC distincte, 0 barcode commun). (b) L'état GDC compte
161 cas contre 140 tumeurs dans Cao 2021 : §8.126 juge l'état GDC filtré
par diagnostic au 19 décembre 2026, sans filtre de cellularité
néoplasique (Cao retient 105/140 pour ses analyses). (c) DPCR1 n'existe
pas comme ligne GENCODE v36 et MUCL3 est un locus remappé : les 12 flux
sont présents, mais deux d'entre eux passent par cette correspondance
d'annotation. (d) L'échelle TPM STAR diffère des échelles des autres
paires du registre.

**Pourquoi cette cohorte et pas une autre.** Le criblage complet
(`criblage_8126/RAPPORT_criblage_8126.md`, `4a6b9688…`) a appliqué la
hiérarchie §8.109 à toutes les candidates libres : CPTAC-3 gagne sur
transcriptome entier + effectif. Réserves nommées : GSE343673 COMPaC
(132, micro-disséqué, sans PMID), GSE85916 (80, puce), GSE293744 (40,
capture). Rejets motivés : GSE242915 (21 cas naïfs < 40), cellules triées,
PDX, séries longitudinales, super-séries de cohortes déjà tenues.

#### 3. Ce qui a été fait

- **211 runs du pipeline v6.2** (`f07567c4…`, inchangé) sur le CSV gelé :
  1 réel, 10 nuls de porte locale (graines 26001–26010), 200 nuls de
  jugement (graines 26011–26210).
- **190 nuls de jugement ont tourné sur GitHub Actions** (run
  [50515581690](https://github.com/FindPrint/tlogNext-cancer-pdac/actions/runs/50515581690),
  20/20 jobs, durée 1 h 45 min 32 s, 19 artefacts `nulls-8126-b0` à
  `b18`). Inventaire : 19/19 artefacts, couverture 26011–26200 = 190/190,
  0 manquant, 0 doublon (`artefacts_8126_sha.json`, SHA
  `1591f7a778193931e7cfbf55410057f0f74da9b569f31d80c847c8b633ca0571`).
- **21 runs ont tourné localement** (unité `pdac-8126-local`, lanceur
  reprenable `run_lot_8126.sh` SHA `81c50606…`) : le réel, les 10 nuls de
  porte, et 10 ancres de jugement (26201–26210). Journal :
  « LOT 8126 LOCAL TERMINE 2026-12-20T00:15:12Z », 21/21 OK, 0 échec.
- **Extraction en flux** depuis les 19 zips et les 21 dossiers locaux
  (`extract_8126.py`, SHA `1362d909…`) : `extraction_8126.json` (SHA
  `d9d3f3df…`) porte 201 scores de jugement (réel + 200 nuls) et
  11 scores de porte (réel + 10 nuls), plus la batterie complète du réel.
- **Vérification indépendante** (`verify_8126_independent.py`, SHA
  `283606ac…`, chemin séparé : relecture des sources, percentile linéaire
  manuel, règle de verdict réimplémentée depuis le texte du protocole) :
  **écart 0** (`verification_8126.json`, SHA `dd648079…`). Aucun verdict
  n'a été lu avant cette vérification.
- **Incidents nommés** (aucun corrigé en silence) : redémarrage plateforme
  vers 20 h 07 UTC le 19 décembre (ancre et veille tuées, relance du
  lanceur reprenable, 0 checkpoint perdu) ; quota disque transitoire vers
  23 h 12 UTC (écritures refusées, ancre tuée à 17/21 ; ~2,3 Go de copies
  de transport §8.123 déjà publiées supprimées, écritures restaurées,
  relance reprenable) ; redémarrage pendant la première tentative de
  vérification indépendante (~00 h 21 UTC le 20 décembre), vérification
  relancée et terminée écart 0. Détail dans `PROVENANCE_8126.md` §5.

#### 4. Les résultats chiffrés

##### 4.1 Porte locale (10 nuls) — NON, rang 6/11

- **Question** : sur 10 mélanges locaux, le réel se détache-t-il ?
- **Faits** : réel 0,1832 ; médiane des 10 nuls 0,1789 ; p95 0,2237 ;
  nuls de 0,1298 à 0,2430 ; **0/10 nul sous le plancher** (aucun nul n'est
  à plus de 0,07 sous le réel) ; rang **6/11** ; 5/10 nuls ont un score MC
  supérieur ou égal au réel.
- **Exemple nommé** : le nul s26001 atteint 0,2430 — un simple mélange
  d'étiquettes sépare mieux que les vraies étiquettes.
- **Ce que ça veut dire** : dès la porte, rien ne se détache. La porte ne
  décide pas du registre ; elle est rapportée telle quelle, comme gelé.
- **Ce que ça ne veut pas dire** : 10 nuls ne prouvent rien seuls ; c'est
  le jugement à 200 nuls qui tranche.

##### 4.2 Jugement (200 nuls) — NON, rang 117/201, registre 8/21

- **Question** : sur 200 mélanges, la structure le long de KRAS dépasse-t-elle
  le hasard, selon la règle gelée ?
- **Faits** : réel **0,1832** ; médiane des 200 nuls **0,1769** ; p95
  **0,2211** ; nuls de 0,1144 à 0,2492 (q25 0,1606, q75 0,1942, p90
  0,2111) ; écart réel − médiane **+0,0063** ; écart réel − p95
  **−0,0388** ; **0/200 nul sous le plancher** (0,0 %) ; rang **117/201**
  (84 nuls au-dessus du réel, 116 en dessous) ; verdict **NON** par les
  deux conditions de la règle (réel ≤ p95, et 0 % < 50 % sous le
  plancher).
- **Exemple nommé** : le nul s26080 atteint 0,2492, soit 0,0660 au-dessus
  du réel. Les cinq nuls les plus hauts : s26080 (0,2492), s26025
  (0,2402), s26065 (0,2398), s26189 (0,2388), s26162 (0,2333). À l'autre
  bout, le nul le plus bas (0,1144) reste à moins de 0,07 du réel : aucun
  des 200 mélanges n'est « loin » sous le réel.
- **Cohérence des deux venues** : médiane des 190 nuls GitHub 0,1769,
  médiane des 10 ancres locales 0,1761 — les deux lots de nuls racontent
  la même distribution.
- **Ce que ça veut dire** : le score réel est un score typique de
  mélange. Le long du rangement KRAS de ces 161 tumeurs, le pipeline ne
  mesure pas de changement de régime qui dépasse le hasard d'étiquetage.
  Registre : **8/21**.
- **Ce que ça ne veut pas dire** : cela ne dit pas que ces tumeurs n'ont
  aucune biologie ordonnée — seulement que cet ordre-là (KRAS), lu par
  cet instrument-ci, sur ces 12 flux-ci, ne produit pas de séparation.
  D'autres contrôles sur cette cohorte restent des questions ouvertes
  (rotations non gelées ici).

##### 4.3 Le score secondaire MC — ne sépare pas non plus

- **Faits** : MC réel 0,3284 ; médiane des nuls 0,3278 ; p95 des nuls
  0,3681 ; **87/200 nuls ont un MC supérieur ou égal au réel**.
- **Lecture** : cohérent avec tout le projet — le MC ne sépare pas le
  réel des nuls sur les paires PDAC. Il est rapporté, jamais utilisé
  seul, et il ne contredit pas le verdict maxsep : les deux scores
  racontent la même absence de séparation.

#### 5. La batterie complète du run réel

Le run réel produit une batterie riche. Elle est rapportée en entier ;
elle ne change pas le verdict, qui vient des 200 nuls. Deux discordances
internes sont nommées explicitement (§5.4) : c'est exactement pour cela
que le projet juge sur nuls de permutation et non sur diagnostics
internes.

##### 5.1 Seuils et cascade

- **Seuil maxsep optimal** : 78,31 % du rangement (rang KRAS 94 sur 161).
  C'est le point de coupure qui maximise la séparation du run réel —
  mais cette séparation (0,1832) est celle d'un mélange typique.
- **Cascade T** (seuils successifs du pipeline, en % du rangement et en
  rang KRAS) : T−1 = 55,81 % (rang 89), T0 = 58,83 % (rang 94),
  T+1 = 64,47 % (rang 103), T+2 = 67,38 % (rang 107). Quatre seuils
  échelonnés existent dans le run réel ; sur les nuls, des cascades du
  même ordre produisent des séparations égales ou supérieures. Une
  cascade dans un run unique n'est pas une preuve : seuls les nuls
  disent si elle dépasse le hasard. Ici, non.
- **Dérivées F1/F2 avant/après seuil, par flux** (nombre de points de
  fenêtre de chaque côté du seuil ; le partage ~2 500 avant / ~650 après
  reflète mécaniquement la position du seuil à 78 % — il décrit la
  géométrie du découpage, pas une structure) :

| Flux | F1 avant | F1 après | F2 avant | F2 après | Signes F1 (−/+) | Signes F2 (−/+) |
|---|---|---|---|---|---|---|
| PGC | 2513 | 653 | 2505 | 651 | 19/10 | 16/13 |
| REG4 | 2490 | 654 | 2483 | 653 | 19/10 | 17/12 |
| CLDN18 | 2537 | 654 | 2535 | 652 | 16/13 | 14/15 |
| MUC17 | 2531 | 653 | 2529 | 653 | 14/15 | 16/13 |
| MUCL3 | 2532 | 650 | 2524 | 650 | 15/14 | 16/13 |
| CR2 | 2537 | 653 | 2528 | 652 | 15/14 | 19/10 |
| KRT20 | 2504 | 649 | 2496 | 647 | 18/11 | 17/12 |
| MUC2 | 2496 | 643 | 2484 | 639 | 18/11 | 17/12 |
| GSTM1 | 2406 | 622 | 2400 | 616 | 15/13 | 17/11 |
| CEACAM5 | 2534 | 653 | 2528 | 651 | 18/11 | 18/11 |
| CLCA1 | 2504 | 644 | 2498 | 642 | 17/12 | 20/9 |
| MUC16 | 2528 | 654 | 2518 | 652 | 14/15 | 16/13 |

  (29 estimateurs par flux, 28 pour GSTM1. F1 max 712,27 ; F2 max
  724,76.) Les signes des dérivées sont partagés sur tous les flux —
  aucune direction dominante franche, cohérent avec un réel au milieu
  des nuls.

##### 5.2 Tests compagnons directs (ne décident pas)

Corrélations de Spearman entre chaque flux et le rang KRAS :

| Flux | ρ | Flux | ρ |
|---|---|---|---|
| PGC | −0,1049 | KRT20 | −0,0502 |
| REG4 | −0,0453 | MUC2 | +0,0610 |
| CLDN18 | +0,0107 | GSTM1 | +0,0721 |
| MUC17 | +0,0052 | CEACAM5 | +0,0620 |
| MUCL3 | +0,0302 | CLCA1 | +0,0683 |
| CR2 | +0,0274 | MUC16 | +0,2361 |

Δρ médian **+0,0288**, 9/12 flux positifs mais faibles ; le plus fort,
MUC16 (+0,2361), reste modeste ; la cible PGC est à −0,1049. Lecture :
pas de tendance monotone franche le long de KRAS — cohérent avec le
verdict NON, sans le remplacer.

##### 5.3 Signatures Q et bruit

- Signatures dominantes du run réel (descriptives) : Q2 (tension/seuil) —
  MUCL3_PCAIntrinsic (5,885), CLCA1_SampleEn (4,244),
  GSTM1_KolmogorovLZ (4,023) ; Q4 (persistence) — CLCA1 (Higuchi/DFA/Katz
  à 0,398) ; Q5 — KolmogorovLZ de CLCA1 (13,881), MUC2 (13,860), PGC
  (13,810). Les scores Q1/Q3/Q6 sont dominés par des estimateurs de
  Lyapunov à valeurs extrêmes (jusqu'à ~10¹⁵), un artefact d'échelle
  connu de ces estimateurs sur séries courtes : rapportés tels quels,
  non interprétés.
- Diagnostic de bruit : « Mixte — coexistence de bruit blanc et de
  proxies de variance résiduelle » (is_variance_proxy = vrai). Scores de
  proxy de variance par flux : CLCA1 0,789, CLDN18 0,748, MUC2 0,699,
  GSTM1 0,600, MUCL3 0,577, MUC16 0,550, MUC17 0,543, REG4 0,531,
  PGC 0,502, CR2 0,366, KRT20 0,361, CEACAM5 0,291.
- CSD (signaux d'alerte précoce) : **0/12 flux en majorité**, tous
  classés `indeterminate_low_synthetic_power` — aucune lecture CSD
  n'est possible sur ce run, et aucune n'est affirmée.
- Régime dominant (couche TLog, descriptif) : `criticality`. L7a :
  direction « up », confiance 0,438. L7b : FRAGILE (mode light).

##### 5.4 Discordances nommées : diagnostics internes vs verdict de permutation

Le run réel contient deux signaux internes qui, seuls, pourraient faire
croire à une structure : **Delta = 1,3167** avec falsification interne
« significative » (delta_vs_null = 0,8442 > 0,5), et **L7b = FRAGILE**.
Ces diagnostics comparent le réel à un cadre de référence interne au
pipeline, pas aux 200 mélanges d'étiquettes. Le verdict gelé, lui, pose
la question des mélanges — et y répond NON : 84 mélanges séparent mieux
que le réel. Les deux faits coexistent sans contradiction : un run peut
être intérieurement « non linéaire » tout en étant indiscernable de ses
propres mélanges. C'est la leçon méthodologique du projet depuis
§8.31 : **sans nuls de permutation, les diagnostics internes surestiment
la structure**. Ils sont rapportés ici en entier, et ils ne renversent
pas le verdict.

#### 6. Comparaison au registre (descriptive seulement)

- **Registre : 8 SOLIDES / 21 paires.** CPTAC-3 rejoint les 13 paires
  non solides (6 FRAGILES, 7 NON après cette section).
- CPTAC-3 est un RNA-seq transcriptome entier, tumeurs congelées,
  n = 161 — le deuxième plus grand effectif du registre. Il est NON.
  Cela s'ajoute au contre-exemple déjà nommé en §8.118 (GSE71729,
  n = 145, NON) contre toute lecture « grand effectif → SOLIDE ». La
  synthèse §8.118 (aucun motif non circulaire fort distinguant
  SOLIDES/FRAGILES/NON) reste debout ; CPTAC-3 ne la renverse pas, il
  l'illustre.
- Par nature de mesure : les paires RNA-seq transcriptome entier
  comptent maintenant 6 SOLIDES sur 12 jugées (contre 6/11 avant
  §8.126). Aucune cause (plateforme, cohorte, composition) n'est
  affirmée : §8.118 a montré que ces lectures ne tiennent pas en tests
  de permutation, et §8.126 n'a gelé aucune comparaison de ce type.
- Le contrôle KRAS sur CPTAC-3 donne NON, comme sur 12 autres paires.
  Savoir si un autre contrôle (CLDN18, REG4…) porterait une structure
  sur cette cohorte est une question de rotations — non gelée, non
  testée ici, nommée comme piste possible et rien de plus.

#### 7. Limites

1. **Non-chevauchement patient non prouvable** entre systèmes
   d'identifiants (C3L/C3N contre TCGA/GSM/ICGC) : établi au standard
   du projet, pas démontré patient par patient.
2. **161 cas GDC ≠ 140 tumeurs Cao 2021**, aucun filtre de cellularité :
   la paire jugée est l'état GDC au 19 décembre 2026.
3. **DPCR1 absent comme ligne GENCODE v36, MUCL3 locus remappé** : deux
   flux passent par une correspondance d'annotation.
4. **Un seul contrôle (KRAS), une seule cible (PGC)** : le verdict vaut
   pour cette loupe ; les rotations de contrôle sur CPTAC-3 n'ont pas
   été gelées ni testées.
5. **Échelle TPM STAR** différente des autres paires : la comparaison
   inter-paires reste descriptive.
6. **Aucune lecture thérapeutique** : le seuil ne prédit pas la réponse
   au traitement (§8.112) ; cette section ne teste aucun traitement et
   ne démontre aucun remède.

#### 8. Fichiers et empreintes

| Fichier | Rôle | SHA-256 |
|---|---|---|
| `PROTOCOL_8126_21e_paire.md` | protocole gelé | `7aefe09551ccbf7e48483f0c6c8ded952816a1374bec8e9f3b741bc1b5687ec1` |
| `PROVENANCE_8126.md` | provenance (complétée §5) | voir §5 du fichier |
| `pdac_8126_cptac_fluxes.csv` | données (161 × 13) | `6755ade8c72c1cb1fe7f82f549808fdc422b5be705f6d986e39d89c8b2ffef73` |
| `artefacts_8126_sha.json` | inventaire 19 artefacts | `1591f7a778193931e7cfbf55410057f0f74da9b569f31d80c847c8b633ca0571` |
| `extraction_8126_github.json` | extraction 190 nuls GitHub | `0d36d8ac7fdee57cd67c558b5aff76c5c1db3fb1bd36af32f2720d2f75427f91` |
| `extraction_8126.json` | extraction fusionnée (201 + 11) | `d9d3f3df50406b689d0553dd925247ddc75bf8d91b7d65dd15912ae4a73a214d` |
| `verification_8126.json` | vérification indépendante, écart 0 | `dd64807988bd3ee1fc51ccccb8b5c41389e5bdb97b8cb9c27e0314d62c8b5ea5` |
| `table_8126_porte.csv` | porte (réel + 10 nuls) | `a3f2a418b7a057f187946f0caed7b90fcc3c0ba9b48e7f6a82c3f94ac5501652` |
| `table_8126_jugement.csv` | jugement (réel + 200 nuls) | `b433e844f45e60ed4a4cc6b3f3e6959a41770ba44e78f4ef4f85fb9c9cc7ead2` |
| `extract_8126.py` | extraction | `1362d90983d675cff5fe3a97b771582a984b16a642f2935edb63e13e186eaffe` |
| `verify_8126_independent.py` | vérification | `283606acd05a9c84a5b2dd1ecb18df4f238062f2ea134a251b79b54f4d7a529e` |
| `inventory_8126.py` | inventaire | `08843691c0b7284981e537c821c568fabee1160b7db95f2e87415c156291ae44` |
| `run_lot_8126.sh` | lanceur local | `81c5060694ac2a80e935c4e14a81625c0691f7d1bcf70d49644c17b1464452c0` |
| `lot_8126.log` | journal ancre locale | `1bf217c1aee0db70dd1f5be1ae682cfa0b4865a805a5e7c8360513f1f1962419` |

Run GitHub : [50515581690](https://github.com/FindPrint/tlogNext-cancer-pdac/actions/runs/50515581690).
Dépôt : [FindPrint/tlogNext-cancer-pdac](https://github.com/FindPrint/tlogNext-cancer-pdac).
Source des données : [GDC CPTAC-3](https://portal.gdc.cancer.gov/projects/CPTAC-3) ;
Cao et al. 2021, [PubMed 34534465](https://pubmed.ncbi.nlm.nih.gov/34534465/),
[DOI 10.1016/j.cell.2021.08.023](https://doi.org/10.1016/j.cell.2021.08.023).

#### Annexe A — Les 200 nuls de jugement, en résumé

Distribution des maxsep des 200 nuls : min 0,1144 ; q25 0,1606 ;
médiane 0,1769 ; q75 0,1942 ; p90 0,2111 ; p95 0,2211 ; max 0,2492.
Réel : 0,1832 (rang 117/201). Nuls au-dessus du réel : 84. Nuls sous le
plancher (écart > 0,07) : 0. MC : médiane des nuls 0,3278, 87/200 ≥
réel (0,3284). La table complète, graine par graine, est dans
`table_8126_jugement.csv` (201 lignes de scores + en-tête) et les scores
bruts dans `extraction_8126.json`.

#### Annexe B — Ce que cette section change, et ne change pas

- **Change** : le registre (8/20 → 8/21) ; le compte des paires RNA-seq
  transcriptome entier (6/12 SOLIDES) ; un contre-exemple de plus à la
  lecture « grand effectif → SOLIDE ».
- **Ne change pas** : les 8 paires solides et leurs verdicts ; la
  lecture §8.123 (CLDN18/REG4 portent la structure sur les cohortes
  solides) ; la synthèse §8.118 ; le verdict thérapeutique §8.112 ; la
  veille §8.121. Aucun remède n'est démontré.
