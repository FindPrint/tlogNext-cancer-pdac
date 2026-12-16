### 8.120 Discrimination GSE205154 : nul stratifié sur le devenir métastatique — NON-stratifié à 200 nuls : réel maxsep 0,2123 au rang 190/201, 30/200 = 15,0 % sous le plancher 0,07 ; la sélection mesurée n'explique pas seule le NON ordinaire §8.117 (14 décembre 2026)

Go de Zackary le 14 déc. 2026 18h51 : « Fait tout cela »
(lot §8.119 + §8.120 + §8.121). Protocole gelé
`PROTOCOL_8120_gse205154_stratifie.md` (SHA-256
`a97fe3e3c71243562ff68fd62daa17baa59991735166477e8838e81050d62a65`,
gelé 14 déc. 2026 19h03 EST, après l'audit des métadonnées
et avant toute construction de nul stratifié et tout run
§8.120) ; provenance `PROVENANCE_8120.md`. Pipeline v6.2
(`universal_v6.2.0_cohen.py`, SHA-256
`f07567c48a5625060c6c4dd7dbed3dd2df915b5c24c91ed6e8a4b735e5ec3abf`,
jamais modifié), `--mode fast`. Builder stratifié gelé
`build_null_895_stratifie.py` (SHA-256
`d93eb2f69fe2bcdc492873ad20b8ae5864e66143c8c16e0f45b2155491e6aaf2`).
Formulation en analyse uniquement (« les données
montrent »), jamais en prédiction ; aucun jugement
clinique. Le contrôle `step` (ordre KRAS croissant, KRAS
jamais colonne) n'est jamais un flux analysé ; les strates
vivent dans le harnais de nul, jamais dans le pipeline ;
le pipeline est aveugle à T/Tc.

## Verdict d'abord

En langage simple : la cohorte GSE205154 avait été
sélectionnée selon le devenir métastatique des patients
(foie, poumon, ou ni l'un ni l'autre documenté). La
question gelée était : est-ce cette sélection qui explique
pourquoi le signal de structure mesuré en §8.117 ne
séparait pas les données réelles des données mélangées ?
Pour y répondre, les 200 mélanges de référence (les
« nuls ») ont été refaits en mélangeant seulement à
l'intérieur de chaque groupe de devenir, de sorte que la
sélection elle-même est conservée dans les mélanges et ne
peut plus servir d'excuse. Réponse mesurée : **non, la
sélection mesurée n'explique pas à elle seule le résultat
§8.117**. Même contre ces mélanges plus justes, les
données réelles restent à l'intérieur de la distribution
des mélanges.

**NON-stratifié à 200 nuls, rapporté tel quel.**

- Réel maxsep **0,2123** (run §8.117 relu, non relancé,
  même CSV SHA `847b3e84…`), seuil **14,04 %**, MC
  secondaire **0,3328** (jamais seul).
- 200 nuls stratifiés maxsep : min **0,0705** (s12460),
  p5 **0,1239**, médiane **0,1614**, p95 **0,2148**,
  max **0,2458** (s12563). Écart réel − p95 **−0,0025**,
  réel − médiane **+0,0509**. **11/200 nuls atteignent ou
  dépassent le réel** : rang **190/201**.
- **30/200 = 15,0 %** des nuls sont sous le plancher 0,07
  (écart réel − nul > 0,07, c'est-à-dire nul < 0,1423),
  sous les 50 % qui séparent FRAGILE-stratifié de
  NON-stratifié dans la règle gelée §8.93 §4, et très loin
  des ≥ 95 % exigés pour SOLIDE-stratifié. 170/200 nuls
  restent à ≤ 0,07 du réel. Verdict : **NON-stratifié**.
- Comparaison au pool ordinaire §8.117 (mêmes 218
  tumeurs, nuls qui mélangent les strates) : médiane
  0,1656 contre 0,1614 stratifié (−0,0041), p95 0,2187
  contre 0,2148 (−0,0039), sous le plancher 39/200 =
  19,5 % contre 30/200 = 15,0 %, rang du réel 189/201
  contre 190/201. Les deux étalons se ressemblent de très
  près : stratifier déplace à peine la distribution de
  référence, et dans le sens qui ne rapproche pas le réel
  du critère.
- MC secondaire, jamais seul : médiane des nuls
  stratifiés **0,3259**, p95 **0,4305**, **35/200 nuls
  ≥ réel MC (0,3328)**. Le MC ne sépare pas ici non plus ;
  il ne change pas le verdict, qui repose sur maxsep,
  score principal adopté le 20 nov. 2026.
- Vérification indépendante : **écart 0** (201 scores
  relus par un second chemin de code, verdict recomposé
  NON-stratifié, 20/20 CSV porte+ancre intègres par
  strate).

**Lecture gelée appliquée telle quelle : le verdict
reste NON, donc la sélection sur le devenir métastatique,
telle que mesurée par ces 3 strates, n'explique pas à
elle seule le NON ordinaire §8.117. Ce test ne tranche
pas capture d'exome contre cohorte elle-même, et le texte
le dit : il ne sépare que la part « sélection mesurée ».
Registre ordinaire inchangé 8/20 quel que soit le verdict
(gel §1) : GSE205154 reste NON au registre ; le verdict
stratifié est une lecture de discrimination, hors
registre. Aucun remède n'est démontré par ce lot.**

## Guide de lecture et termes

- Version courte : « Verdict d'abord » ci-dessus.
- Résultats principaux : §8.120.3 (tables de verdict et
  comparaison des deux pools).
- Compte complet : §8.120.1 à §8.120.8, table des 200
  nuls en §8.120.4, provenance en §8.120.8 et
  `PROVENANCE_8120.md`.

Termes, en mots ordinaires :

- **Flux** : une colonne de mesure suivie le long de
  l'ordre KRAS (12 flux d'expression génique, ordre v4).
  Exemple : le flux CEACAM5 est l'expression de CEACAM5
  dans les 218 tumeurs rangées par KRAS croissant.
- **Contrôle `step`** : la position 0..217 dans l'ordre
  KRAS croissant. C'est l'axe le long duquel on lit les
  flux ; ce n'est jamais un flux analysé.
- **Nul** : une version mélangée des données qui sert
  d'étalon « sans structure fine ». Si le réel ne dépasse
  pas les nuls, le signal mesuré peut venir du mélange
  lui-même.
- **Nul stratifié** : un nul qui mélange les lignes
  seulement à l'intérieur de chaque strate de devenir
  (foie / poumon sans foie / ni foie ni poumon
  documenté). L'association entre l'ordre KRAS, la strate
  et les marginales de flux par strate est conservée ;
  seul le couplage fin entre flux au-delà de la structure
  de sélection est brisé. Exemple : une tumeur « foie »
  ne peut recevoir que les lignes de flux d'une autre
  tumeur « foie ».
- **maxsep** : le score principal du pipeline v6.2
  (séparation maximale au meilleur seuil). Plus il est
  haut, plus la structure mesurée sépare les deux côtés
  du seuil. Le verdict repose sur maxsep.
- **MC** : score secondaire (0,3·s_norm + 0,3·stabilité +
  0,2·robustesse + 0,2·sharpness), rapporté, jamais seul.
- **Plancher 0,07** : écart minimal exigé entre le réel
  et un nul pour compter ce nul comme « sous le
  plancher ». Ici : nul < 0,2123 − 0,07 = 0,1423.
- **p95** : valeur sous laquelle tombent 95 % des nuls.
  SOLIDE exige réel > p95 et ≥ 95 % des nuls sous le
  plancher.
- **Venue** : l'endroit où un run a été exécuté (machine
  locale ou GitHub Actions). Une déviation de venue est
  documentée en §8.120.2 ; elle ne change ni les graines,
  ni les entrées, ni le builder.

## 8.120.1 — Question, strates, règle gelée

§8.117 : GSE205154 NON à 200 nuls ordinaires (réel
maxsep 0,2123, rang 189/201, 39/200 sous le plancher
0,07 ; Δρ médian +0,1119, 11/12 flux positifs). Trois
causes possibles non tranchées : (a) capture d'exome
xGEN, (b) sélection de la cohorte sur le devenir
métastatique, (c) la cohorte elle-même. Fait déjà mesuré,
nommé au gel : le bras tempus de GSE313117, aussi en
capture, est SOLIDE-stratifié (§8.113 variante A,
197/200) — la capture seule ne tue pas le signal en
général.

Test discriminant gelé : nul stratifié à l'intérieur des
strates de devenir métastatique. Lecture gelée, écrite
avant tout run (protocole §1) : si le verdict stratifié
reste NON, la sélection mesurée n'explique pas à elle
seule le NON ordinaire ; s'il devient FRAGILE-stratifié
ou SOLIDE-stratifié, la sélection parle ; aucun des deux
ne tranche capture contre cohorte ; registre ordinaire
inchangé 8/20 quel que soit le verdict.

Audit préalable (protocole §0, avant le gel) : le dépôt
GEO GSE205154 ne contient aucune variable de devenir par
primaire (3 lignes de caractéristiques seulement). La
variable publique vient du supplément des auteurs
`Supplemental_Dataset_1.xlsx` (dépôt `engjen/Liver_Lung_PDAC`,
SHA-256 `62ad1342…`, article Link et al., Nature Cancer
2025, PMID 39789181). Transcriptions auditées avant le
gel : 289/289 identifiants égaux aux titres GEO, porte
croisée classification par indicateurs de spécimen =
Cohort patient pour 289/289 spécimens, 0 écart ;
primaires foie-ou-poumon 76/218, exactement le n = 76 de
la Fig. 1i de l'article ; reconstruction du CSV de flux
§8.117 valeur par valeur, écart absolu maximal 0,0.

Strates gelées (218 primaires, ordre KRAS §8.117
inchangé, fichier `strates_8120_gse205154.csv` SHA-256
`fbb81a81…`, fichier séparé, jamais une colonne de flux) :

- `foie` : Liver_Met_Present = 1 (poumon simultané
  inclus, définition de l'article). **58/218** spécimens,
  58 patients.
- `poumon_sans_foie` : Lung_Met_Present = 1 et
  Liver_Met_Present ≠ 1. **18/218** spécimens, 17
  patients (ST-00019598 en double).
- `ni_foie_ni_poumon_documente` : aucun des deux
  documenté. **142/218** spécimens, 141 patients
  (ST-00017945 en double). Nom honnête : ce résidu
  mélange récidive d'autre site, absence de récidive
  documentée et patients non réséqués sans documentation
  foie/poumon ; gardé comme strate propre, pas fusionné
  ni écarté. Limite nommée au gel : l'hétérogénéité
  interne du résidu n'est pas préservée au-delà du
  contraste foie/poumon.

Minimum de strate 18 ≥ 10 : le test gelé est utilisable.
Repli gelé d'avance (non déclenché) : échec d'une porte
de construction = INUTILISABLE nommé, 0 run, aucune
strate de substitution.

Règle de verdict gelée §8.93 §4 (plancher 0,07,
percentile linéaire numpy) : SOLIDE-stratifié si réel >
p95 des nuls stratifiés ET ≥ 95 % des nuls stratifiés
sous le plancher ; FRAGILE-stratifié si réel > médiane
mais ≤ p95, ou 50–95 % sous le plancher ; NON-stratifié
si réel ≤ médiane ou < 50 %. Rang /201 rapporté.
Descriptif gelé (ne décide pas) : tailles de strates,
médiane de rang KRAS par strate, répartition des strates
le long de l'ordre KRAS (tiers), comparaison chiffrée
pool stratifié contre pool ordinaire §8.117.

## 8.120.2 — Exécution du lot

Porte d'équivalence builder, avant tout run (protocole
§3) : fichier de strates à strate unique + graine 12401 →
`build_null_895_stratifie.py` produit un CSV identique
octet à octet à `build_null_894.py` même graine.
Revérifié à l'extraction de ce lot :
`test_8120_nul_894_s12401.csv` et
`test_8120_nul_895_unique_s12401.csv` ont le même SHA-256
`0af3e2106771a49c9821c77ef41c60ac4ee07b9d8d16e76b0cd31e71f762b117`
(comparaison `cmp` : aucune différence). Porte passée.

200 nuls stratifiés, graines nouvelles 12401–12600,
distribution gelée : porte locale 12401–12410 (10),
GitHub Actions 12411–12590 (180), ancre locale
12591–12600 (10). Réel : run §8.117 existant relu, non
relancé (maxsep 0,21231912079864898, seuil
14,035087719298245, identiques aux valeurs gelées).

**Déviation de venue documentée (14 déc. 2026,
22h00–22h02 EST).** Le lot local a été tué 4 fois par
des redémarrages machine (19h31, 20h54, ~21h28, ~21h58)
puis arrêté volontairement à 22h00 avec 4/20 runs
terminés (s12401–s12404, `master_results.json` présents,
36 fichiers par dossier ; s12405/s12406 : 4 figures
partielles sans `master_results.json`, ignorées). Les 16
graines restantes (s12405–s12410 + s12591–s12600) ont été
exécutées sur GitHub Actions : mêmes graines, mêmes
entrées SHA-vérifiées sur le runner (CSV réel `847b3e84…`,
strates `fbb81a81…`, builder `d93eb2f6…`, pipeline
`f07567c4…`), même builder gelé déterministe
(`default_rng(graine)`, permutation de lignes entières
dans les strates) — les nuls régénérés sont identiques
octet à octet à la génération locale, comme pour les 180
du lot principal (porte d'équivalence ci-dessus). Aucun
paramètre du protocole gelé n'a changé ; seuls les
chemins de lecture de l'extraction ont été adaptés pour
ces 16 graines (dossiers GHA au lieu de v62), déviation
nommée dans `extract_8120.py`, `verify_8120_independent.py`,
ici et dans `PROVENANCE_8120.md`.

Venues finales du pool de 200 :

- **Local v62, 4/200** : s12401–s12404
  (`results_fast_v62_8120_gse205154_strat_nul_s<graine>/`).
- **GitHub principal, 180/200** : s12411–s12590
  (`results_fast_gha_8120_gse205154_strat_nul_s<graine>/`),
  18 artefacts `nulls-8120-gse205154-strat-s<début>-s<fin>`
  téléchargés le 14 déc. 2026 (~20h16–20h20 EST), SHA-256
  des 18 zip consignés dans `gha_8120_zips_sha256.txt`,
  180/180 dossiers présents.
- **GitHub complément, 16/200** : s12405–s12410 +
  s12591–s12600. Run vérifié en lecture seule le 14 déc.
  2026 à 22h28 EST : run **49451751482**,
  https://github.com/FindPrint/tlogNext-cancer-pdac/actions/runs/49451751482
  — workflow `pipeline-nulls-lot-8120-complement` #1,
  commit `b77227d` (branche main), déclenché manuellement
  par FindPrint à 22h02 EST, terminé **Success, 2/2
  jobs** : `nulls (0)` succeeded à 22h23 EST en 20m 27s,
  `nulls (1)` succeeded à 22h22 EST en 20m 19s (durée
  totale affichée 20m 31s ; 2 avertissements non
  bloquants Node.js 20 déprécié). Artefacts téléchargés
  depuis la page du run : `nulls-8120-complement-s12405-s12410`
  (digest GitHub `sha256:55064e1601561a56772ade3385e88b4db5bf8e3749cbbc33425bd536609bbf12`,
  6 684 023 octets) et `nulls-8120-complement-s12591-s12600`
  (digest `sha256:f2db07a6aa2acb10998e1859801b278253a16750c9d760c7aa12ce9e654fca96`,
  11 124 284 octets) ; les SHA-256 calculés localement sur
  les zip téléchargés sont égaux aux digests affichés par
  GitHub. Décompressés dans
  `results_fast_gha_8120_gse205154_strat_nul_s<graine>/`
  (`master_results.json.gz` + `master_results.json` après
  `gunzip -k`, comme les dossiers du lot principal),
  16/16 `master_results.json` relus et parsés. Correction
  de dépôt nommée : le run ne se trouve pas dans
  `FindPrint/tlogNext-pipeline-actions` (dépôt archivé le
  27 nov. 2026, dernier commit `111b1e6`, contenu fusionné
  dans le dépôt unique) mais dans
  `FindPrint/tlogNext-cancer-pdac` ; vérification en
  lecture seule, aucune relance, aucune modification.

Cohérence des venues, descriptive seulement (aucun test
de venue n'était gelé ; ces chiffres ne décident pas) :
médianes maxsep par venue — local 0,1590 (n = 4, min
0,1550, max 0,2170, 0/4 sous le plancher, 1/4 ≥ réel :
s12403), GitHub principal 0,1614 (n = 180, min 0,0705,
max 0,2458, 25/180 sous le plancher, 8/180 ≥ réel),
GitHub complément 0,1622 (n = 16, min 0,1204, max
0,2190, 5/16 sous le plancher, 2/16 ≥ réel : s12592,
s12596). Les trois médianes tiennent dans 0,0032 l'une
de l'autre ; c'est un constat de cohérence, pas une
preuve d'équivalence, et le n = 4 local est trop petit
pour conclure quoi que ce soit de plus.

Extraction : `extract_8120.py` (SHA-256 après adaptation
de venue `c03aa87c1dea0f7e2eb44da98d29be9b78591023499c9b45157211a817d19688` ;
avant adaptation `2f3bffee601e5c18f4154a76f9e8c23c53db77a5756ac1f25de29a98d863fffe`),
exécuté le 14 déc. 2026 à 22h29 EST, exit 0, sortie
`extraction_8120.json` (SHA-256
`dd36036434dacb988d84c7a2eac3622b0a027cca81de3f6ed19bddc602e9bf55`)
et `table_8120_200nuls_stratifies.csv` (SHA-256
`8f4493e7a88fb1dc44e0151fe8b0c9639c9738c868f0c3bbe05678c96bfc0f48`).
Avant l'arrivée des artefacts du complément, l'extracteur
adapté refusait le lot sur exactement les 16 graines
manquantes (exit 2) : le garde-fou « refuse un lot
incomplet » a fonctionné comme gelé.

Vérification indépendante : `verify_8120_independent.py`
(SHA-256 après adaptation
`6593679304eeabb2201f1eda1fce2b5cc5aaea84daf0510428a30fbcb413dbd9` ;
avant `b86b6745f0aa9ed7bcdd57a52fc162e87289ff2218b539ae6516adb952f92959`),
exit 0 : « ECART 0 : 201 scores relus (4 locaux v62 +
196 GHA dont 16 complément run 49451751482), verdict
recomposé NON-stratifié (reel 0,2123, sous plancher
30/200, rang 190/201), 20/20 CSV porte+ancre intègres
par strate ». Relecture des 201 `master_results.json` par
un second chemin de code, recomposition
p95/médiane/plancher/rang/verdict, comparaison champ par
champ à `extraction_8120.json`, et intégrité des 20 CSV
porte+ancre (contrôle `step` inchangé, multiset de lignes
par strate conservé, 0 NaN, même forme) : aucun écart.

Reproduction (commandes exactes, depuis
`/home/hatch/workspace/runs/pdac-v6/`) :

```
python3 extract_8120.py
python3 verify_8120_independent.py
```

## 8.120.3 — Tables de verdict : 200 nuls stratifiés, comparaison au pool ordinaire, descriptif des strates

Question à laquelle chaque nombre répond : le réel
(0,2123) dépasse-t-il l'étalon stratifié au critère gelé
(réel > p95 et ≥ 95 % des nuls sous 0,1423) ? Non :
0,2123 < p95 0,2148 et 30/200 = 15,0 % < 50 %.

| Grandeur | Pool stratifié §8.120 (200 nuls) | Pool ordinaire §8.117 (200 nuls) |
|---|---|---|
| Réel maxsep | 0,2123 | 0,2123 (même run) |
| Min des nuls | 0,0705 (s12460) | 0,0509 (s12010) |
| p5 | 0,1239 | 0,1189 |
| p25 | 0,1499 | 0,1473 |
| Médiane | 0,1614 | 0,1656 |
| p75 | 0,1805 | 0,1799 |
| p90 | 0,1983 | 0,2019 |
| p95 | 0,2148 | 0,2187 |
| p99 | 0,2343 | 0,2406 |
| Max des nuls | 0,2458 (s12563) | 0,2540 (s12195) |
| Réel − médiane | +0,0509 | +0,0468 |
| Réel − p95 | −0,0025 | −0,0063 |
| Nuls ≥ réel | 11/200 | 12/200 |
| Rang du réel | 190/201 | 189/201 |
| Sous le plancher 0,07 | 30/200 = 15,0 % | 39/200 = 19,5 % |
| Verdict (règle gelée) | **NON-stratifié** | **NON** |
| MC réel / médiane nuls / p95 nuls | 0,3328 / 0,3259 / 0,4305 | 0,3328 / 0,3265 / 0,4729 |
| Nuls MC ≥ réel | 35/200 | 34/200 |

Les 11 nuls stratifiés ≥ réel (0,2123) : s12403 (local),
s12458, s12480, s12481, s12563, s12572, s12578, s12584,
s12585, s12592 (complément), s12596 (complément).
Exemple nommé, de bout en bout : s12563, nul stratifié
GitHub principal, maxsep 0,2458 — le plus haut des 200 —
dépasse le réel de +0,0335 ; s12460, maxsep 0,0705 — le
plus bas — est sous le plancher (écart réel − nul =
+0,1419 > 0,07) et compte parmi les 30/200.

Ce que la comparaison des pools veut dire : stratifier
abaisse très légèrement la médiane et le p95 de l'étalon
(−0,0041 et −0,0039) mais abaisse aussi le compte sous
le plancher (30 contre 39), parce que le bas de la
distribution stratifiée est moins étalé vers le bas (p5
0,1239 contre 0,1189, min 0,0705 contre 0,0509). Les deux
effets se compensent presque exactement : rang 190/201
contre 189/201. Ce que cela ne veut pas dire : cela ne
prouve pas que la sélection n'a aucun effet sur les
données — seulement que, préservée dans l'étalon, elle
ne suffit pas à faire passer le réel au-dessus du
critère. La sélection mesurée n'est pas l'explication
unique du NON ordinaire ; une part de sélection non
mesurée par ces 3 strates (hétérogénéité du résidu
142/218) reste possible et n'est pas testée ici.

Descriptif gelé des strates le long de l'ordre KRAS (ne
décide pas ; c'est l'association que le nul stratifié
préserve) :

| Strate | n/218 | Patients | Rang KRAS médian (min–max) | KRAS médian |
|---|---|---|---|---|
| foie | 58 | 58 | 134 (0–212) | 28,6525 |
| poumon_sans_foie | 18 | 17 | 73,5 (3–181) | 22,1241 |
| ni_foie_ni_poumon_documente | 142 | 141 | 105 (2–217) | 25,1975 |

Répartition par tiers de l'ordre KRAS (tiers de 73, 73
et 72 tumeurs) : premier tiers — foie 14, poumon 9, ni/ni
50 ; deuxième tiers — foie 17, poumon 8, ni/ni 48 ;
dernier tiers — foie 27, poumon 1, ni/ni 44. Lecture
descriptive : la strate foie se concentre vers les KRAS
élevés (27/58 dans le dernier tiers), la strate poumon
vers les KRAS bas (1/18 dans le dernier tiers) —
l'association strate ↔ ordre KRAS est réelle, et c'est
exactement ce que les nuls ordinaires détruisaient et
que les nuls stratifiés conservent. Même conservée, elle
ne change pas le verdict.

## 8.120.4 — Table complète des 200 nuls stratifiés

Table générée par script depuis `extraction_8120.json`
(vérifiée écart 0) ; identique à
`table_8120_200nuls_stratifies.csv` plus la colonne
venue. « Sous plancher » = 1 si réel − nul > 0,07
(nul < 0,1423). Réel maxsep = 0,2123, MC réel = 0,3328.

| Graine | Venue | maxsep | MC | Écart réel − nul | Sous plancher |
|---|---|---|---|---|---|
| s12401 | local | 0.1563 | 0.3249 | +0.0560 | 0 |
| s12402 | local | 0.1616 | 0.3271 | +0.0507 | 0 |
| s12403 | local | 0.2170 | 0.3340 | -0.0047 | 0 |
| s12404 | local | 0.1550 | 0.3237 | +0.0574 | 0 |
| s12405 | GitHub complément | 0.1801 | 0.3281 | +0.0322 | 0 |
| s12406 | GitHub complément | 0.1806 | 0.4301 | +0.0317 | 0 |
| s12407 | GitHub complément | 0.1354 | 0.3248 | +0.0769 | 1 |
| s12408 | GitHub complément | 0.1502 | 0.3237 | +0.0621 | 0 |
| s12409 | GitHub complément | 0.1364 | 0.3213 | +0.0760 | 1 |
| s12410 | GitHub complément | 0.1658 | 0.3264 | +0.0465 | 0 |
| s12411 | GitHub principal | 0.1682 | 0.3271 | +0.0441 | 0 |
| s12412 | GitHub principal | 0.1497 | 0.3216 | +0.0626 | 0 |
| s12413 | GitHub principal | 0.1570 | 0.3245 | +0.0553 | 0 |
| s12414 | GitHub principal | 0.1650 | 0.3228 | +0.0473 | 0 |
| s12415 | GitHub principal | 0.1075 | 0.3178 | +0.1048 | 1 |
| s12416 | GitHub principal | 0.1994 | 0.3294 | +0.0129 | 0 |
| s12417 | GitHub principal | 0.1663 | 0.3260 | +0.0461 | 0 |
| s12418 | GitHub principal | 0.1726 | 0.3399 | +0.0397 | 0 |
| s12419 | GitHub principal | 0.1111 | 0.3174 | +0.1012 | 1 |
| s12420 | GitHub principal | 0.2070 | 0.3830 | +0.0053 | 0 |
| s12421 | GitHub principal | 0.1500 | 0.3240 | +0.0623 | 0 |
| s12422 | GitHub principal | 0.1758 | 0.3262 | +0.0365 | 0 |
| s12423 | GitHub principal | 0.1660 | 0.3254 | +0.0464 | 0 |
| s12424 | GitHub principal | 0.1982 | 0.3314 | +0.0142 | 0 |
| s12425 | GitHub principal | 0.1591 | 0.3228 | +0.0533 | 0 |
| s12426 | GitHub principal | 0.1298 | 0.3204 | +0.0826 | 1 |
| s12427 | GitHub principal | 0.1597 | 0.3241 | +0.0526 | 0 |
| s12428 | GitHub principal | 0.1536 | 0.3239 | +0.0587 | 0 |
| s12429 | GitHub principal | 0.1866 | 0.3287 | +0.0257 | 0 |
| s12430 | GitHub principal | 0.1765 | 0.3258 | +0.0358 | 0 |
| s12431 | GitHub principal | 0.1805 | 0.3283 | +0.0318 | 0 |
| s12432 | GitHub principal | 0.1677 | 0.3263 | +0.0446 | 0 |
| s12433 | GitHub principal | 0.1762 | 0.3402 | +0.0361 | 0 |
| s12434 | GitHub principal | 0.1569 | 0.3243 | +0.0554 | 0 |
| s12435 | GitHub principal | 0.1842 | 0.3273 | +0.0281 | 0 |
| s12436 | GitHub principal | 0.1898 | 0.3293 | +0.0225 | 0 |
| s12437 | GitHub principal | 0.1674 | 0.3357 | +0.0450 | 0 |
| s12438 | GitHub principal | 0.1690 | 0.3270 | +0.0434 | 0 |
| s12439 | GitHub principal | 0.1728 | 0.3265 | +0.0395 | 0 |
| s12440 | GitHub principal | 0.1650 | 0.3263 | +0.0473 | 0 |
| s12441 | GitHub principal | 0.1933 | 0.3298 | +0.0190 | 0 |
| s12442 | GitHub principal | 0.1851 | 0.3286 | +0.0273 | 0 |
| s12443 | GitHub principal | 0.1517 | 0.3226 | +0.0607 | 0 |
| s12444 | GitHub principal | 0.1498 | 0.3230 | +0.0626 | 0 |
| s12445 | GitHub principal | 0.1573 | 0.3230 | +0.0551 | 0 |
| s12446 | GitHub principal | 0.1669 | 0.3250 | +0.0455 | 0 |
| s12447 | GitHub principal | 0.1599 | 0.3244 | +0.0524 | 0 |
| s12448 | GitHub principal | 0.1433 | 0.3224 | +0.0690 | 0 |
| s12449 | GitHub principal | 0.1525 | 0.3238 | +0.0599 | 0 |
| s12450 | GitHub principal | 0.1731 | 0.3262 | +0.0393 | 0 |
| s12451 | GitHub principal | 0.1951 | 0.3305 | +0.0172 | 0 |
| s12452 | GitHub principal | 0.1544 | 0.5240 | +0.0579 | 0 |
| s12453 | GitHub principal | 0.1389 | 0.3220 | +0.0735 | 1 |
| s12454 | GitHub principal | 0.1450 | 0.3238 | +0.0673 | 0 |
| s12455 | GitHub principal | 0.1819 | 0.3287 | +0.0304 | 0 |
| s12456 | GitHub principal | 0.1603 | 0.3252 | +0.0520 | 0 |
| s12457 | GitHub principal | 0.1432 | 0.3220 | +0.0691 | 0 |
| s12458 | GitHub principal | 0.2177 | 0.3339 | -0.0054 | 0 |
| s12459 | GitHub principal | 0.1467 | 0.3234 | +0.0656 | 0 |
| s12460 | GitHub principal | 0.0705 | 0.5049 | +0.1419 | 1 |
| s12461 | GitHub principal | 0.1667 | 0.3260 | +0.0456 | 0 |
| s12462 | GitHub principal | 0.1535 | 0.3235 | +0.0588 | 0 |
| s12463 | GitHub principal | 0.1628 | 0.4903 | +0.0495 | 0 |
| s12464 | GitHub principal | 0.1504 | 0.3252 | +0.0620 | 0 |
| s12465 | GitHub principal | 0.1496 | 0.3244 | +0.0627 | 0 |
| s12466 | GitHub principal | 0.1756 | 0.3272 | +0.0367 | 0 |
| s12467 | GitHub principal | 0.1922 | 0.3292 | +0.0201 | 0 |
| s12468 | GitHub principal | 0.0811 | 0.5066 | +0.1312 | 1 |
| s12469 | GitHub principal | 0.1609 | 0.3266 | +0.0514 | 0 |
| s12470 | GitHub principal | 0.1884 | 0.3279 | +0.0239 | 0 |
| s12471 | GitHub principal | 0.1665 | 0.3243 | +0.0458 | 0 |
| s12472 | GitHub principal | 0.1405 | 0.3215 | +0.0718 | 1 |
| s12473 | GitHub principal | 0.1629 | 0.3261 | +0.0494 | 0 |
| s12474 | GitHub principal | 0.1622 | 0.3241 | +0.0501 | 0 |
| s12475 | GitHub principal | 0.1394 | 0.3276 | +0.0730 | 1 |
| s12476 | GitHub principal | 0.0997 | 0.3372 | +0.1126 | 1 |
| s12477 | GitHub principal | 0.1827 | 0.3290 | +0.0296 | 0 |
| s12478 | GitHub principal | 0.1474 | 0.3230 | +0.0649 | 0 |
| s12479 | GitHub principal | 0.1103 | 0.3846 | +0.1020 | 1 |
| s12480 | GitHub principal | 0.2314 | 0.3360 | -0.0191 | 0 |
| s12481 | GitHub principal | 0.2390 | 0.4388 | -0.0267 | 0 |
| s12482 | GitHub principal | 0.1746 | 0.3252 | +0.0377 | 0 |
| s12483 | GitHub principal | 0.1995 | 0.3320 | +0.0128 | 0 |
| s12484 | GitHub principal | 0.1909 | 0.3315 | +0.0214 | 0 |
| s12485 | GitHub principal | 0.1941 | 0.3569 | +0.0183 | 0 |
| s12486 | GitHub principal | 0.1557 | 0.3243 | +0.0566 | 0 |
| s12487 | GitHub principal | 0.1491 | 0.3227 | +0.0632 | 0 |
| s12488 | GitHub principal | 0.1506 | 0.3229 | +0.0618 | 0 |
| s12489 | GitHub principal | 0.1906 | 0.3285 | +0.0217 | 0 |
| s12490 | GitHub principal | 0.1416 | 0.3216 | +0.0707 | 1 |
| s12491 | GitHub principal | 0.2113 | 0.3320 | +0.0010 | 0 |
| s12492 | GitHub principal | 0.1500 | 0.5199 | +0.0623 | 0 |
| s12493 | GitHub principal | 0.1728 | 0.3280 | +0.0395 | 0 |
| s12494 | GitHub principal | 0.1859 | 0.3284 | +0.0264 | 0 |
| s12495 | GitHub principal | 0.1718 | 0.3259 | +0.0405 | 0 |
| s12496 | GitHub principal | 0.1611 | 0.3254 | +0.0512 | 0 |
| s12497 | GitHub principal | 0.1314 | 0.3211 | +0.0810 | 1 |
| s12498 | GitHub principal | 0.1226 | 0.3346 | +0.0897 | 1 |
| s12499 | GitHub principal | 0.1261 | 0.3204 | +0.0862 | 1 |
| s12500 | GitHub principal | 0.2051 | 0.3334 | +0.0072 | 0 |
| s12501 | GitHub principal | 0.1614 | 0.3247 | +0.0509 | 0 |
| s12502 | GitHub principal | 0.1695 | 0.3278 | +0.0428 | 0 |
| s12503 | GitHub principal | 0.1443 | 0.3220 | +0.0680 | 0 |
| s12504 | GitHub principal | 0.1576 | 0.4483 | +0.0548 | 0 |
| s12505 | GitHub principal | 0.1951 | 0.3305 | +0.0172 | 0 |
| s12506 | GitHub principal | 0.1240 | 0.3196 | +0.0884 | 1 |
| s12507 | GitHub principal | 0.1525 | 0.3247 | +0.0598 | 0 |
| s12508 | GitHub principal | 0.2097 | 0.5039 | +0.0026 | 0 |
| s12509 | GitHub principal | 0.1320 | 0.3199 | +0.0804 | 1 |
| s12510 | GitHub principal | 0.1870 | 0.3293 | +0.0253 | 0 |
| s12511 | GitHub principal | 0.1920 | 0.3298 | +0.0203 | 0 |
| s12512 | GitHub principal | 0.1610 | 0.3239 | +0.0514 | 0 |
| s12513 | GitHub principal | 0.1579 | 0.3248 | +0.0544 | 0 |
| s12514 | GitHub principal | 0.1692 | 0.3517 | +0.0431 | 0 |
| s12515 | GitHub principal | 0.1719 | 0.3275 | +0.0404 | 0 |
| s12516 | GitHub principal | 0.1158 | 0.3186 | +0.0965 | 1 |
| s12517 | GitHub principal | 0.1557 | 0.3241 | +0.0566 | 0 |
| s12518 | GitHub principal | 0.1601 | 0.3251 | +0.0522 | 0 |
| s12519 | GitHub principal | 0.1851 | 0.3296 | +0.0272 | 0 |
| s12520 | GitHub principal | 0.1555 | 0.3265 | +0.0568 | 0 |
| s12521 | GitHub principal | 0.1427 | 0.3227 | +0.0696 | 0 |
| s12522 | GitHub principal | 0.1665 | 0.3253 | +0.0458 | 0 |
| s12523 | GitHub principal | 0.1904 | 0.3298 | +0.0220 | 0 |
| s12524 | GitHub principal | 0.1560 | 0.3244 | +0.0563 | 0 |
| s12525 | GitHub principal | 0.2037 | 0.4917 | +0.0086 | 0 |
| s12526 | GitHub principal | 0.1729 | 0.3281 | +0.0394 | 0 |
| s12527 | GitHub principal | 0.1516 | 0.3232 | +0.0608 | 0 |
| s12528 | GitHub principal | 0.1720 | 0.3272 | +0.0403 | 0 |
| s12529 | GitHub principal | 0.1501 | 0.3237 | +0.0622 | 0 |
| s12530 | GitHub principal | 0.1370 | 0.3219 | +0.0753 | 1 |
| s12531 | GitHub principal | 0.1547 | 0.3214 | +0.0577 | 0 |
| s12532 | GitHub principal | 0.1713 | 0.3270 | +0.0411 | 0 |
| s12533 | GitHub principal | 0.1656 | 0.3257 | +0.0467 | 0 |
| s12534 | GitHub principal | 0.1671 | 0.3258 | +0.0452 | 0 |
| s12535 | GitHub principal | 0.1389 | 0.3212 | +0.0735 | 1 |
| s12536 | GitHub principal | 0.1583 | 0.3247 | +0.0540 | 0 |
| s12537 | GitHub principal | 0.1765 | 0.3280 | +0.0358 | 0 |
| s12538 | GitHub principal | 0.1562 | 0.3887 | +0.0561 | 0 |
| s12539 | GitHub principal | 0.1645 | 0.3254 | +0.0478 | 0 |
| s12540 | GitHub principal | 0.1594 | 0.3228 | +0.0530 | 0 |
| s12541 | GitHub principal | 0.1590 | 0.3262 | +0.0533 | 0 |
| s12542 | GitHub principal | 0.1614 | 0.3322 | +0.0510 | 0 |
| s12543 | GitHub principal | 0.1473 | 0.3229 | +0.0650 | 0 |
| s12544 | GitHub principal | 0.1678 | 0.3257 | +0.0445 | 0 |
| s12545 | GitHub principal | 0.1719 | 0.3271 | +0.0404 | 0 |
| s12546 | GitHub principal | 0.1851 | 0.3347 | +0.0272 | 0 |
| s12547 | GitHub principal | 0.1811 | 0.3722 | +0.0312 | 0 |
| s12548 | GitHub principal | 0.1520 | 0.3248 | +0.0603 | 0 |
| s12549 | GitHub principal | 0.1404 | 0.3216 | +0.0720 | 1 |
| s12550 | GitHub principal | 0.1478 | 0.3254 | +0.0646 | 0 |
| s12551 | GitHub principal | 0.1552 | 0.3250 | +0.0571 | 0 |
| s12552 | GitHub principal | 0.1676 | 0.3234 | +0.0447 | 0 |
| s12553 | GitHub principal | 0.1912 | 0.3319 | +0.0211 | 0 |
| s12554 | GitHub principal | 0.1720 | 0.3261 | +0.0404 | 0 |
| s12555 | GitHub principal | 0.1567 | 0.3244 | +0.0556 | 0 |
| s12556 | GitHub principal | 0.1516 | 0.3234 | +0.0608 | 0 |
| s12557 | GitHub principal | 0.1911 | 0.3308 | +0.0212 | 0 |
| s12558 | GitHub principal | 0.1352 | 0.3218 | +0.0771 | 1 |
| s12559 | GitHub principal | 0.1483 | 0.3232 | +0.0640 | 0 |
| s12560 | GitHub principal | 0.1615 | 0.3248 | +0.0508 | 0 |
| s12561 | GitHub principal | 0.1091 | 0.3964 | +0.1032 | 1 |
| s12562 | GitHub principal | 0.1740 | 0.3267 | +0.0383 | 0 |
| s12563 | GitHub principal | 0.2458 | 0.3380 | -0.0335 | 0 |
| s12564 | GitHub principal | 0.1451 | 0.3209 | +0.0672 | 0 |
| s12565 | GitHub principal | 0.1578 | 0.3249 | +0.0545 | 0 |
| s12566 | GitHub principal | 0.1247 | 0.3192 | +0.0876 | 1 |
| s12567 | GitHub principal | 0.1732 | 0.3524 | +0.0391 | 0 |
| s12568 | GitHub principal | 0.1808 | 0.3279 | +0.0315 | 0 |
| s12569 | GitHub principal | 0.1433 | 0.3239 | +0.0691 | 0 |
| s12570 | GitHub principal | 0.1501 | 0.3235 | +0.0622 | 0 |
| s12571 | GitHub principal | 0.1484 | 0.3228 | +0.0639 | 0 |
| s12572 | GitHub principal | 0.2343 | 0.5077 | -0.0220 | 0 |
| s12573 | GitHub principal | 0.1326 | 0.3606 | +0.0797 | 1 |
| s12574 | GitHub principal | 0.1704 | 0.3298 | +0.0419 | 0 |
| s12575 | GitHub principal | 0.1545 | 0.3239 | +0.0579 | 0 |
| s12576 | GitHub principal | 0.1546 | 0.3230 | +0.0578 | 0 |
| s12577 | GitHub principal | 0.1473 | 0.3225 | +0.0650 | 0 |
| s12578 | GitHub principal | 0.2210 | 0.3341 | -0.0086 | 0 |
| s12579 | GitHub principal | 0.1869 | 0.3304 | +0.0254 | 0 |
| s12580 | GitHub principal | 0.1385 | 0.3211 | +0.0738 | 1 |
| s12581 | GitHub principal | 0.1724 | 0.3267 | +0.0399 | 0 |
| s12582 | GitHub principal | 0.1432 | 0.3200 | +0.0691 | 0 |
| s12583 | GitHub principal | 0.1838 | 0.3289 | +0.0285 | 0 |
| s12584 | GitHub principal | 0.2161 | 0.3328 | -0.0038 | 0 |
| s12585 | GitHub principal | 0.2189 | 0.3330 | -0.0066 | 0 |
| s12586 | GitHub principal | 0.1970 | 0.3295 | +0.0153 | 0 |
| s12587 | GitHub principal | 0.1670 | 0.3238 | +0.0453 | 0 |
| s12588 | GitHub principal | 0.1547 | 0.3248 | +0.0577 | 0 |
| s12589 | GitHub principal | 0.1979 | 0.3300 | +0.0145 | 0 |
| s12590 | GitHub principal | 0.1436 | 0.3220 | +0.0687 | 0 |
| s12591 | GitHub complément | 0.1586 | 0.3243 | +0.0537 | 0 |
| s12592 | GitHub complément | 0.2190 | 0.3358 | -0.0067 | 0 |
| s12593 | GitHub complément | 0.2103 | 0.3312 | +0.0020 | 0 |
| s12594 | GitHub complément | 0.1517 | 0.3243 | +0.0606 | 0 |
| s12595 | GitHub complément | 0.1684 | 0.3263 | +0.0439 | 0 |
| s12596 | GitHub complément | 0.2147 | 0.3315 | -0.0024 | 0 |
| s12597 | GitHub complément | 0.1407 | 0.3194 | +0.0716 | 1 |
| s12598 | GitHub complément | 0.1204 | 0.3195 | +0.0919 | 1 |
| s12599 | GitHub complément | 0.1415 | 0.3236 | +0.0708 | 1 |
| s12600 | GitHub complément | 0.2054 | 0.3394 | +0.0069 | 0 |

## 8.120.5 — Compagnons du réel et des nuls (rapportés, ne décident pas)

Réel : même run §8.117 relu à l'extraction, non relancé
— les valeurs ci-dessous sont celles de §8.117.5,
revérifiées identiques dans `extraction_8120.json`. La
batterie Q1–Q6, les 29 estimateurs et les 4 tests de
bruit du réel vivent dans
`results_fast_v62_8117_gse205154/master_results.json` et
sont rapportés en §8.117.5 ; l'extracteur ne consigne pas
Q/estimateurs par nul (limite nommée, comme en §8.117),
donc aucune table Q par nul n'est produite ici.

- **Scores du réel** : maxsep 0,2123 ; s_norm 0,1058
  (nuls stratifiés : médiane 0,0805, p95 0,1070) ;
  stabilité 0,9982 (médiane 0,9953, p95 0,9986) ;
  robustesse 4,49e-43 (médiane 4,49e-43, p95 0,5125) ;
  sharpness 0,0082 (médiane 0,0124, p95 0,0304) ;
  MC = 0,3328 (médiane nuls 0,3259, p95 0,4305, 35/200
  ≥ réel). Seuil du réel 14,04 % ; seuils des nuls :
  médiane 27,19 %, min 9,38 %, max 90,63 %.
- **Delta** : réel 3,3856 (régime dominant
  « divergence ») ; nuls : médiane 3,3163, p95 3,4090,
  19/200 ≥ réel. Le Delta du réel est dans le haut de la
  distribution des nuls sans la dépasser au critère —
  rapporté, ne décide pas.
- **Falsification vs nul** : réel delta_vs_null 0,6238,
  significative = oui ; nuls : médiane 0,7764, **200/200
  significatives**. Le cadre spectral de falsification ne
  sépare pas le réel des nuls stratifiés (il ne séparait
  déjà pas au pool ordinaire) ; nommé tel quel, il ne
  renverse pas le verdict maxsep.
- **L7a** : réel direction « up », confiance globale
  0,4180 ; nuls : 197/200 « up », 3/200 « down ». **L7b**
  (mode light) : réel verdict **FRAGILE** ; nuls :
  200/200 FRAGILE. Ni L7a ni L7b ne séparent ici.
- **Cascade F1/F2 du réel** (5 seuils, % de progression) :
  T−2 F2 pré-onset 16,34 % ; T−1 F1 pré-inflexion
  73,66 % ; T0 Monte Carlo central 78,12 % ; T+1 F1
  post-décélération 85,39 % ; T+2 F2 post-attracteur
  85,39 %. F1 vitesse max 486,0675 (nuls : médiane
  560,1009) ; F2 courbure max 525,9426 (nuls : médiane
  577,8478). Le seuil du best_config (14,04 %) se situe
  avant T−2 de la cascade — les deux lectures sont
  rapportées, aucune ne remplace l'autre, aucune ne
  décide du verdict.
- **Tests directs Spearman flux vs KRAS** (§8.117,
  inchangés — même réel, cités, pas recalculés comme
  verdict) : Δρ médian +0,1119, 11/12 flux positifs
  (CEACAM5 +0,259 et MUC16 +0,209 les plus forts, PGC
  −0,089 seul négatif ; table complète en §8.117.5).
  Discordance nommée, comme en §8.117 : les ρ directs
  sont majoritairement positifs alors que le maxsep ne
  sépare le réel ni des nuls ordinaires ni des nuls
  stratifiés. Les deux lectures coexistent ; le test
  direct ne transforme pas le NON-stratifié en FRAGILE
  ou SOLIDE.

## 8.120.6 — Ce que cela change et ne change pas

Change : la cause (b) du §8.117 — sélection de la
cohorte sur le devenir métastatique — est maintenant
testée et écartée comme explication unique, dans la
mesure où ces 3 strates la mesurent. Le NON de GSE205154
survit à l'étalon qui conserve la structure de
sélection : rang 190/201 stratifié contre 189/201
ordinaire, 30/200 contre 39/200 sous le plancher. Le
débat §8.117 se resserre donc sur les causes (a) capture
d'exome et (c) cohorte elle-même, que ce lot ne sépare
pas — et le fait déjà mesuré du bras tempus GSE313117
(SOLIDE-stratifié en capture, §8.113) interdit de
conclure « la capture tue le signal » en général. Ce lot
ne dit pas laquelle des deux causes restantes porte le
NON de cette cohorte-ci.

Ne change pas : le registre ordinaire reste **8 SOLIDES /
20 paires jugées à 200 nuls**, GSE205154 reste NON au
registre (gel §1 : le verdict stratifié est une lecture
de discrimination, hors registre, comme §8.116). Les
verdicts §8.119 (INUTILISABLE nommé) et §8.121 (veille)
sont inchangés. Aucun remède n'est démontré ; aucune
prédiction n'est faite ; aucune affirmation clinique
n'est portée par ce lot. La publication conjointe
§8.119–§8.121 (fusion FR+EN, PDF, poussée, Release) est
faite par le parent après ce verdict.

## 8.120.7 — Limites et dettes

- **Strate résiduelle hétérogène** : 142/218 tumeurs
  « ni foie ni poumon documenté » mélangent récidive
  d'autre site, absence de récidive documentée et
  patients non réséqués sans documentation. Une
  stratification plus fine (p. ex. Recurrence_Sites_4 du
  supplément) serait un autre test, non lancé ici ; une
  part de sélection à l'intérieur du résidu n'est donc
  pas exclue par ce lot.
- **Unité d'analyse** : le spécimen (step), comme en
  §8.117 ; deux patients contribuent 2 spécimens chacun
  (ST-00019598 poumon, ST-00017945 résidu) et partagent
  leur strate. L'indépendance au standard du projet est
  celle de §8.117.
- **NA du supplément = non documenté** (blanc = NA selon
  le README du dépôt des auteurs) ; la porte croisée
  289/289 contre Cohort patient établit la coïncidence
  sur ces données, pas une vérité clinique au-delà.
- **Déviation de venue** : 16/200 runs exécutés sur
  GitHub Actions au lieu de la machine locale (lot local
  tué 4 fois par redémarrages, arrêté à 22h00). Mitigations
  mesurées : graines/entrées/builder identiques et
  SHA-vérifiés, porte d'équivalence octet à octet,
  digests d'artefacts égaux aux SHA locaux, médianes par
  venue cohérentes (descriptif). Reste nommé :
  l'environnement runner n'est pas la machine locale
  (versions épinglées dans le workflow : numpy 1.26.4,
  pandas 2.1.4, scipy 1.11.4, matplotlib 3.6.3,
  seaborn 0.13.2, Python 3.12) ; aucun test de venue
  n'était gelé et aucun n'est revendiqué.
- **Réel réutilisé** : run §8.117 relu, non relancé
  (pipeline déterministe v6.2, même CSV SHA `847b3e84…`) ;
  précédent §8.106/§8.113, nommé au gel.
- **Batterie par nul partielle** : l'extracteur consigne
  maxsep/MC/composantes/Delta/falsification/L7/F1/F2/
  cascade par nul, pas les Q1–Q6 ni les 29 estimateurs
  par nul (ils vivent dans chaque `master_results.json`,
  tenus). Aucune conclusion de ce lot ne repose sur eux.
- **Données brutes dbGaP** (phs003597.v1.p1) en accès
  contrôlé : non utilisées (budget zéro, ressources
  libres seulement), nommé au gel.
- **Dette de provenance** : l'identifiant du run GitHub
  principal (180 nuls) n'est pas consigné dans les
  fichiers locaux tenus ; les 18 artefacts et leurs
  SHA-256 le sont (`gha_8120_zips_sha256.txt`), et les
  180 dossiers sont présents et relus écart 0. Le run du
  complément est, lui, identifié (49451751482).

## 8.120.8 — Provenance (résumé, détail dans PROVENANCE_8120.md)

Protocole gelé `PROTOCOL_8120_gse205154_stratifie.md`
(SHA `a97fe3e3…`, 14 déc. 2026 19h03 EST). Données :
GEO GSE205154 (matrice SHA `686582f0…`, série SHA
`9df141a4…`, https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE205154),
article Link et al., Nature Cancer 2025, PMID 39789181,
DOI 10.1038/s43018-024-00881-3 ; variable de devenir du
supplément des auteurs `Supplemental_Dataset_1.xlsx`
(dépôt `engjen/Liver_Lung_PDAC`, SHA `62ad1342…`),
transcriptions auditées SHA `78030b9f…` et `dbad02e9…`,
strates SHA `fbb81a81…`. Nature des valeurs : expression
TPM estimée (kallisto/tximport), FFPE, capture d'exome
xGEN — mesures instrumentales déposées, prises telles
que déposées ; strates = étiquettes cliniques transcrites
du supplément des auteurs (indicateurs de devenir, pas
des mesures instrumentales). CSV de flux §8.117 SHA
`847b3e84…` (reconstruction écart maximal 0,0), builder
stratifié SHA `d93eb2f6…`, builder ordinaire (porte
d'équivalence) SHA `298a7791…`, pipeline v6.2 SHA
`f07567c4…`. Runs : 4 locaux v62 + 180 GitHub principal
+ 16 GitHub complément (run 49451751482, commit
`b77227d`, digests `55064e16…` et `f2db07a6…` vérifiés).
Extraction SHA `dd360364…`, table SHA `8f4493e7…`,
vérification indépendante écart 0. Détail complet :
`PROVENANCE_8120.md`. Fusion FR+EN, PDF, poussée et
Release par le parent après ce verdict. Dépôts
`tlogNext-pdac-phase2`, `universal-log-research` et
Kaggle jamais touchés ; budget zéro ; aucun fichier de
travail en /tmp.

— Fin de la §8.120. —
