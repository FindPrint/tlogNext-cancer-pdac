### 8.109 Dix-huitième paire GSE310252 — SOLIDE à 10 nuls (4 décembre 2026)

Dix-huitième paire principale ; protocole gelé 4 déc. 2026
22h46 UTC avant toute construction de CSV et tout run
(`PROTOCOL_8109_gse310252.md`, SHA-256
`56a7cec5e7e086fcefdb7df2b06ecfef13a390ff5524c10d9615acc6fda0dede`) ;
provenance `PROVENANCE_8109.md`. Pipeline v6.2, SHA
`f07567c48a5625060c6c4dd7dbed3dd2df915b5c24c91ed6e8a4b735e5ec3abf`
vérifié avant et après le lot, jamais modifié. Aucune
association n'a été lue avant le choix de la cohorte
(§8.109.1). Aucune série GEO nouvelle de novembre–décembre
2026 ne passait les portes ; la cohorte retenue est une cohorte
bulk que le criblage de novembre n'avait pas retournée
(plafond de retour 100/181 au §8.102), absente du livre blanc
et de ses listes d'exclusion.

## Verdict d'abord

**SOLIDE — la dix-huitième paire principale, GSE310252
(118 tumeurs PDAC primaires réséquées, Dutch Pancreas Parel,
12 flux dont MUCL3 ex-DPCR1), donne `maxsep` réel 0,4090
contre une médiane des 10 nuls frais de 0,2147 et un p95 des
nuls de 0,2614 : écart contre la médiane +0,1943, écart contre
le p95 +0,1477, rang 11/11, et 10/10 écarts réel−nul au-dessus
du plancher 0,07 (100,0 %), le plus petit écart valant +0,1308
(nul s9716).** Les deux branches de la règle gelée §8.93 §4
sont satisfaites avec marge : réel > p95, et ≥ 95 % des nuls
sous le plancher.

**Et, dans la même phrase, ce qui borne ce SOLIDE :** c'est un
verdict à 10 nuls — la consolidation à 200 nuls n'a pas été
faite dans ce chantier et n'est pas supposée acquise (le
§8.101 a montré un SOLIDE à 10 nuls devenir FRAGILE à 200, et
le §8.105 l'inverse). Le MC réel (0,3611) dépasse la médiane
MC des nuls (0,3349) mais reste sous leur p95 MC (0,3723) :
le MC est rapporté, il ne décide pas, et il ne confirme pas
pleinement. L'ordre direct est faiblement convergent
(Δρ médian +0,0557, 10/12 flux positifs, §8.109.5) — moins
net qu'au §8.102 (+0,3070), plus net qu'au §8.99 (−0,0098).
Delta ne sépare pas (réel 1,953, nuls 1,844–2,039) et la
falsification est sous son seuil (0,177 < 0,5) : ces
compagnons sont consignés tels quels, ils ne sauvent ni ne
condamnent le verdict, dont le critère gelé est `maxsep`.

| Porte (protocole §8.109, gelé) | Exigé | Mesuré 4 déc. 2026 | Sort |
|---|---|---|---|
| `maxsep` réel > p95 des 10 nuls | > 0,2614 | **0,4090** | **PASSE** |
| % des nuls sous le plancher 0,07 | ≥ 95 % | **100,0 % (10/10)** | **PASSE** |
| Écart réel − médiane des nuls | — | **+0,1943** | — |
| Écart réel − p95 des nuls | — | **+0,1477** | — |
| Plus petit écart réel − nul | > 0,07 | **+0,1308** (nul s9716) | **PASSE** |
| Rang du réel / 11 | — | **11/11** | — |
| Nul s42 (A2 classique, hors verdict) | écart > 0,07 | **+0,2461** (s42 0,1630) | **PASSE** |
| 12 flux présents dont MUCL3, KRAS présent | 12/12 + KRAS | **12/12 + KRAS, 1 ligne ENSG chacun** | **PASSE** |
| Cas complets ≥ 40 | ≥ 40 | **118/118, 0 NaN** | **PASSE** |
| Runs v6.2 fast, exit 0 | 12/12 | **12/12** | **PASSE** |
| Exactitude de l'extraction | 12/12 à 0,0 exact | **12/12, écart max 0,0** | **PASSE** |
| Intégrité des nuls | 11/11 | **11/11 (contrôle, multiset, 0 NaN)** | **PASSE** |

**Ce que ce verdict dit, et ce qu'il ne dit pas.** Il dit que
les données montrent une séparation `maxsep` du réel contre
la distribution de 10 nuls frais sur une dix-huitième cohorte
PDAC primaire indépendante — la première paire sur GSE310252,
cohorte néerlandaise multicentrique de tumeurs réséquées
jamais utilisée dans ce projet — avec la plus grande marge
au-dessus du p95 des trois dernières paires (+0,1477, contre
+0,0647 au §8.102). Il ne dit pas que `maxsep` est validé en
général : c'est une dix-huitième paire, solide à 10 nuls, pas
une preuve. Il ne dit rien de clinique : aucune affirmation
sur le cancer du pancréas n'est tirée de ce lot, et aucun
remède n'est en jeu ici. Il ne met pas à jour à lui seul le
registre A2/LOO ni le compte à 200 nuls : le nul s42 est couru
et rapporté (écart +0,2461, au-dessus du plancher), la mise à
jour du registre appartient au parent/coordinateur avec la
fusion de la section.

## 8.109.1 — Question, criblage, portes, règle gelée

### La question

Les 17 paires jugées à 200 nuls comptent 7 SOLIDES, 5 FRAGILES,
5 NON (état au lancement du chantier). La question ici est
celle d'une dix-huitième paire : le signal `maxsep` se
sépare-t-il du nul sur une cohorte PDAC primaire indépendante,
jamais utilisée ni pour la sélection ni comme paire, aux
portes gelées du §8.102, avec 10 nuls frais et le nul s42 ?

### Le criblage — nouvelles séries, puis séries jamais retournées

Dépistage GEO par E-utilities (NCBI, base `gds`, 4 déc. 2026) :
(a) PDAC, *Homo sapiens*, séries, 1er nov.–4 déc. 2026 →
19 séries ; (b) variante « pancreatic cancer » → 23 séries.
**Aucune ne passe la porte (a)** (n ≥ 40 tumeurs PDAC
primaires bulk) : les plus grosses sont de la chromatine
plasmatique (GSE318228, 705), de l'IPMN prénéoplasique
(GSE312870, 271), du préclinique anti-KRAS (GSE349790, 186),
des modèles de résistance KRAS (GSE353716/GSE353717, 94/47),
du spatial/organoïdes (GSE283850, 44) et un cancer de la
prostate (GSE354543, 40) ; toutes les autres sont à n < 40,
en lignées ou en traitement cellulaire (table complète au
protocole gelé §0.2).

Le criblage s'est donc élargi à ArrayExpress/BioStudies et —
fait nouveau documenté — à la requête GEO complète : la
requête RNA-seq du §8.102 retournait 100 séries sur 181
(plafond de retour), donc des cohortes bulk ≥ 40 n'avaient
jamais été examinées ni écartées. Requête complète du 4 déc.
2026 (PDAC, *Homo sapiens*, expression array ou haut débit) :
**624 séries, toutes retournées (500 + 124), 106 avec
n ≥ 40 échantillons**. Candidates bulk plausibles examinées
une à une, avant toute association (détail au protocole §0.3) :

| Candidate | n | Sort |
|---|---|---|
| **GSE310252** | **118 réséquées** | **RETENUE — toutes portes OK** |
| GSE205154 | 289 (218 primaires) | Repli : FFPE, capture d'exome, sélection de primaires métastatiques foie/poumon (OHSU) |
| GSE181273 | 61 stade I/II | Repli : FFPE (Fudan, Shanghai) |
| GSE293744 | 40 PDAC + 8 normaux | Repli : n au seuil, FFPE |
| GSE196524 | 48 | Écartée (e) : supplément 21 Ko, matrice traitée non établie |
| GSE124230 / GSE124231 | 97 / 48 | Écartées (a) : cellules EpCAM+ triées |
| GSE143584 / GSE93326 | 401 / 204 | Écartées (a) : microdissection laser épithélium/stroma appariés |
| GSE242915 | 79 | Écartée (a) : tumeur + ganglions mélangés |
| GSE197613 | 91 | Écartée (a) : apparié pré/post traitement, cellules triées |
| GSE248014 | 45 | Écartée (a) : essai phase 2, maladie avancée |
| GSE208732 / GSE209952 | 102 / 200 | Écartées (a) : régions morphologiques, pas 1 tumeur bulk/patient |
| E-MTAB-6830 | 90 réséquées | Écartée (e) : ArrayExpress sans matrice traitée (brut ENA seul) |
| E-MTAB-13007 | 50 | Écartée (e) : idem, QuantSeq FFPE |
| E-MTAB-6134 | 309 | Déjà écartée (§8.66/§8.69) — non rouverte sans raison nouvelle |

Les exclusions du §8.102 (GSE55643 cas complets 24/45,
GSE50827 recouvrement ICGC, PDX/xénogreffes, spatial,
lignées…) sont reprises telles quelles, aucune n'est
re-proposée. Hiérarchie de choix fixée au protocole avant
association : réséquées bulk whole-transcriptome d'abord,
puis effectif ; FFPE/capture/QuantSeq/microdissection en
replis documentés.

### La cohorte retenue — GSE310252, portes une à une

**Source :** NCBI GEO GSE310252, « Transcriptome-based
classification of resected pancreatic ductal adenocarcinoma
enhances prognostic modelling accuracy of overall survival
following adjuvant treatment », Lansbergen, Lanting,
Manoukian et coll., *Int J Cancer* 2026 (PMID 42041032).
Contact GEO : Richard Volckmann, Cancer Center Amsterdam,
Amsterdam UMC, Pays-Bas. URL :
https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE310252
Soumise 18 nov. 2025, publique 14 avr. 2026, mise à jour GEO
3 déc. 2026. Plateforme GPL24676 (Illumina NovaSeq 6000).

- **(a) n ≥ 40 primaires bulk :** 118 échantillons, 118
  titres uniques, 118 GSM uniques (GSM9292492–GSM9292609),
  tous « tissue: Pancreatic ductal adenocarcinoma », matériel
  de résection fresh-frozen du Dutch Pancreas Parel biobank,
  cellularité > 30 % (461 patients collectés, 118 séquencés).
  Patients avec et sans traitement néoadjuvant inclus par les
  auteurs ; aucune caractéristique NAT par échantillon dans
  la matrice série, donc aucun tri n'est fait — limite nommée.
  **118 ≥ 40, PASSE.**
- **(b) 12/12 gènes, cas complets :** matrice déposée en
  identifiants Ensembl. Mapping HGNC symbole approuvé → ENSG
  vérifié en direct le 4 déc. 2026 (rest.genenames.org) :
  PGC HGNC:8890 ENSG00000096088, REG4 HGNC:22977
  ENSG00000134193, CLDN18 HGNC:2039 ENSG00000066405, MUC17
  HGNC:16800 ENSG00000169876, **MUCL3 HGNC:21666
  ENSG00000168631 (prev_symbol DPCR1, changé 2018-03-19)**,
  CR2 HGNC:2336 ENSG00000117322, KRT20 HGNC:20412
  ENSG00000171431, MUC2 HGNC:7512 ENSG00000198788, GSTM1
  HGNC:4632 ENSG00000134184, CEACAM5 HGNC:1817
  ENSG00000105388, CLCA1 HGNC:2015 ENSG00000016490, MUC16
  HGNC:15582 ENSG00000181143, KRAS HGNC:6407
  ENSG00000133703. DPCR1 : 0 résultat en symbole HGNC, 1 seul
  en prev_symbol — MUCL3. Chaque ENSG présent exactement une
  fois (33 129 lignes, 0 doublon), 118/118 valeurs, 0
  manquante sur les 13 gènes. **Cas complets 118/118, PASSE.**
  Le flux est nommé MUCL3 (ex-DPCR1) partout.
- **(c) KRAS présent :** 1 ligne, 118/118 valeurs ; axe
  d'ordre, jamais une colonne. **PASSE.**
- **(d) Indépendance :** absente du livre blanc (grep = 0) et
  des listes d'exclusion ; biobanque néerlandaise
  multicentrique distincte des centres des cohortes tenues ;
  aucun recouvrement déclaré ; 0 GSM de cette série dans les
  fichiers locaux du projet (grep, 4 déc. 2026). Limite
  honnête : sans identifiants patients communs entre dépôts,
  l'absence de chevauchement repose sur centre, biobanque,
  dates et absence de déclaration — même standard que §8.102.
  Un recouvrement possible avec E-MTAB-6830 (Amsterdam, non
  tenue) est nommé au protocole ; il ne concerne pas les
  cohortes tenues. **PASSE au standard du projet.**
- **(e) Données libres :** supplément officiel
  `GSE310252_matrix2log_20251117.txt.gz` (19 711 328 o,
  SHA-256 `d902a680…80159c`) depuis
  https://ftp.ncbi.nlm.nih.gov/geo/series/GSE310nnn/GSE310252/suppl/GSE310252_matrix2log_20251117.txt.gz
  Bruts non déposés (données personnelles, déclaration GEO).
  **PASSE.**
- **Nature des valeurs :** TPM isofox (Hartwig), corrigés RIN
  par `removeBatchEffect` (limma), log2, Ensembl GRCh37 v75,
  bibliothèques KAPA RiboErase (ARN total). Valeurs min
  −4,3743 / médiane 1,1844 / max 24,8513 sur la matrice
  entière, 0 NaN. Prises telles que déposées, sans
  re-transformation ni imputation. Différence de nature
  nommée : ce ne sont pas des TPM bruts comme au §8.102.

### Construction et règle gelée

CSV réel `pdac_8109_gse310252_fluxes.csv` (SHA-256
`32e87453…a19ed`, 118 lignes × 13 colonnes) : `step` 0..117
(rang KRAS croissant, tri stable) + 12 flux dans l'ordre v4,
MUCL3 à la place de DPCR1. KRAS (log2) : min 1,8992 /
médiane 4,3029 / max 6,0185 — axe seulement, jamais lu par
le pipeline comme flux. Constructeur
`build_fluxes_8109_gse310252.py` (SHA `a6dad295…3cd1`),
portes vérifiées à la construction : 17/17 OK.

Règle de verdict gelée (§8.93 §4, plancher 0,07) : SOLIDE si
réel > p95 des 10 nuls ET ≥ 95 % des nuls sous le plancher ;
FRAGILE si réel > médiane mais ≤ p95, ou 50–95 % sous le
plancher ; NON si réel ≤ médiane ou < 50 % sous le plancher.
Score principal `maxsep` ; MC secondaire, jamais seul.
Formulations d'analyse uniquement, aucune prédiction, aucune
affirmation clinique. Le contrôle (`step`) n'est jamais un
flux analysé ; le pipeline ne voit ni T ni Tc.

## 8.109.2 — Le lot : exécution

- 12 runs v6.2 mode fast, commande
  `python3 universal_v6.2.0_cohen.py --input <csv> --mode fast --output <dossier>`,
  lanceur séquentiel reprenable `run_8109.sh` (SHA
  `89ed56d5…d83`) via `systemd-run` (unité
  `v62-8109-gse310252`), jamais `nohup`, aucun dossier écrasé.
- Lot 4 déc. 2026 22:47:00 → 23:24:44 UTC (~38 min, ~3–4 min
  par run, aucun redémarrage) : réel, nuls s9711–s9720, nul
  s42 — **12/12 exit 0** (`runs_8109.log`, SHA
  `9c4f914c…2f1`), 12 dossiers × 36 fichiers.
- v6.2 SHA-256 vérifié avant et après le lot :
  `f07567c4…3abf` inchangé.
- Nuls frais graines 9711–9720 + s42, builder gelé
  `build_null_894.py` (SHA `298a7791…683`, `--control step`) :
  permutation de lignes entières, contrôle inchangé.
  Intégrité vérifiée : 11/11 (contrôle identique, même
  multiset de lignes, 0 NaN, forme 118 × 13, KRAS absent).
- Extraction `extract_8109.py` (SHA `fb9b1918…2af`, écrit
  avant les résultats) : `extraction_8109.json` (SHA
  `d5dd6b72…6f1`). Exactitude vérifiée par seconde voie
  (`best_config` vs `raw_best_config`) : **12/12 à 0,0 exact**.

## 8.109.3 — Table complète — réel vs 10 nuls frais (+ s42)

| Run | maxsep | MC | écart réel−nul |
|---|---|---|---|
| **Réel GSE310252** | **0,4090** | **0,3611** | — |
| Nul s9711 | 0,2407 | 0,3363 | +0,1683 |
| Nul s9712 | 0,2038 | 0,3312 | +0,2053 |
| Nul s9713 | 0,1986 | 0,3299 | +0,2105 |
| Nul s9714 | 0,2322 | 0,3352 | +0,1769 |
| Nul s9715 | 0,2257 | 0,3338 | +0,1833 |
| Nul s9716 | 0,2783 | 0,3452 | **+0,1308** |
| Nul s9717 | 0,1700 | 0,3262 | +0,2390 |
| Nul s9718 | 0,1644 | 0,3546 | +0,2447 |
| Nul s9719 | 0,1863 | 0,3868 | +0,2227 |
| Nul s9720 | 0,2322 | 0,3346 | +0,1768 |
| **Médiane des nuls** | **0,2147** | **0,3349** | **+0,1943** |
| **p95 des nuls** | **0,2614** | **0,3723** | **+0,1477** |
| Nul s42 (A2 classique) | 0,1630 | 0,3250 | +0,2461 |

Réel : `maxsep` 0,4090, seuil 13,3333 (sur `step` 0..117,
soit ~11 % de l'axe ordonné KRAS — aucune interprétation
temporelle), s_norm 0,2017, stabilité 0,9832, robustesse
1,4×10⁻³⁵, sharpness 0,0282. Nuls : min 0,1644, max 0,2783,
étendue 0,1139. **10/10 écarts au-dessus du plancher 0,07
(100,0 %)** ; plus petit écart +0,1308, soit 0,0608 au-dessus
du plancher. Rang du réel : 11/11.

## 8.109.4 — Lecture — verdict SOLIDE à 10 nuls

Les deux branches de la règle gelée sont satisfaites :
réel 0,4090 > p95 des nuls 0,2614 (écart +0,1477) et
100,0 % des nuls sous le plancher (≥ 95 % exigés).
**Verdict : SOLIDE à 10 nuls.** Le réel bat les 10 nuls, et
le nul le plus haut (s9716, 0,2783) est battu de 0,1308 —
presque deux fois le plancher. La queue des nuls est
relativement resserrée (étendue 0,1139, contre 0,2307 au
§8.102) : aucun nul isolé ne porte le verdict à lui seul.

Deux lectures de prudence, dans le verdict lui-même :
(1) verdict à 10 nuls — le p95 est interpolé entre les deux
plus hauts nuls (0,2407 et 0,2783) ; la consolidation à
200 nuls reste à faire et peut déplacer le verdict dans les
deux sens (§8.101, §8.105) ; (2) la marge au-dessus du p95
(+0,1477) est confortable mais le MC et Delta ne suivent pas
(§8.109.6) : la séparation est portée par `maxsep`, pas par
tous les scores.

Registre : le nul s42 donne un écart de +0,2461, au-dessus du
plancher 0,07 — la paire compte donc dans le registre A2
classique si le coordinateur l'y inscrit (état au lancement :
A2 classique 12/17, A2-distrib 6/17 PDAC, 7/17 avec HP35).
La mise à jour des comptes et du LOO appartient au
parent/coordinateur, avec la fusion de cette section ; aucun
compte n'est réécrit ici.

## 8.109.5 — Tests directs en appui (ne décident pas)

Spearman de chaque flux vs KRAS (valeurs KRAS relues de la
matrice déposée, dans l'ordre des lignes du CSV réel) :

| Flux | ρ vs KRAS |
|---|---|
| PGC | +0,034 |
| REG4 | +0,313 |
| CLDN18 | +0,329 |
| MUC17 | +0,187 |
| MUCL3 (ex-DPCR1) | +0,078 |
| CR2 | +0,011 |
| KRT20 | +0,187 |
| MUC2 | +0,033 |
| GSTM1 | **−0,285** |
| CEACAM5 | **+0,348** |
| CLCA1 | +0,015 |
| MUC16 | −0,043 |

**Δρ médian +0,0557 ; flux positifs 10/12.** Les données
montrent un ordre direct faiblement convergent : trois flux
dépassent +0,31 (CEACAM5 +0,348, CLDN18 +0,329, REG4
+0,313), deux sont négatifs (GSTM1 −0,285, MUC16 −0,043) et
le reste est proche de zéro. C'est entre le §8.99 (Δρ
−0,0098, séparation sans gradient médian) et le §8.102
(Δρ +0,3070, convergence nette). Consigné tel quel, sans
élucidation sans preuve. Les tests directs ne décident pas
du verdict.

## 8.109.6 — Scores compagnons : `maxsep` passe, les autres suivent en partie

- **MC (secondaire, ne décide pas).** MC réel 0,3611
  (0,3·s_norm + 0,3·stabilité + 0,2·robustesse +
  0,2·sharpness). MC des nuls : médiane 0,3349, p95 0,3723.
  Le MC réel dépasse la médiane (+0,0262) mais reste sous le
  p95 (−0,0112), tiré par le nul s9719 (MC 0,3868). Comme aux
  §8.93/§8.102, un `maxsep` SOLIDE avec MC sous le p95 MC
  n'est pas une contradiction — c'est consigné, pas escamoté.
- **Stabilité.** Réel 0,9832 — haute, comme les autres paires
  SOLIDES et FRAGILES.
- **Delta.** Réel 1,953 (régime `criticality`, D_sat 1,564 /
  D_crit 2,665 / D_div 3,517 / D_null 2,488) ; nuls
  1,844–2,039, s42 2,038, tous `criticality`. **Delta ne
  sépare pas le réel des nuls sur cette paire** — il est dans
  la distribution des nuls. Delta reste non élucidé (§8.103).
- **L7a / L7b.** L7a réel : UP, confiance globale 0,336
  (probabilités up 0,771 / flat 0,229 / down 0,000) ; nuls
  majoritairement UP aussi (8/10 UP, 2/10 DOWN), s42 UP.
  L7b réel : FRAGILE (mode light, check walk-forward FAIL,
  t0_std 17,679) — comme les 11 nuls/s42, tous FRAGILE.
  L7a/L7b ne distinguent pas le réel ici ; descriptifs.
- **Falsification.** Réel : écart 0,177 < seuil 0,5,
  `is_significant_nonlinearity` = faux ; nuls 0,043–0,223,
  tous sous 0,5. La falsification ne confirme pas.
- **Cascade F1/F2.** Réel, zones en % de l'axe : [4,15 /
  29,01 / 60,76 / 64,31 / 100,00] (T_-2 F2, T_-1 F1, T_0 MC,
  T_+1 F1, T_+2 F2), max F1 velocity 0,656, max F2 curvature
  0,244. Le seuil `maxsep` (13,33 sur `step`, ~11 %) ne
  coïncide pas avec le T_0 de cascade (60,76 %) : deux
  lectures du même run, rapportées sans les forcer à
  converger. Les rapports F1/F2 « Tous » des anciens lots ne
  sont pas produits sous cette forme par master_results v6.2
  fast : non extraits, pas inventés.
- **Q1–Q6, 29 estimateurs, 4 tests de bruit.** Présents et
  complets dans le run réel : Q1–Q6 (8 clés avec variantes
  Q5/Q6), 29 estimateurs de transition, tests de bruit
  `completed` sur 29 trajectoires (étiquette « Mixte —
  coexistence de bruit blanc et de proxies de variance
  résiduelle », score moyen de proxy de variance 0,581,
  12/12 flux complets), consensus CSD `completed`
  (325 estimateurs calculés, 134 signatures). Signatures de
  tête Q1/Q3 : CR2_PersistentHomology, CLDN18_PersistentHomology,
  MUCL3_PersistentHomology ; Q2 : CEACAM5_PermutationEntropy,
  MUC17_PCAIntrinsic, CLCA1_PermutationEntropy. MC n'est
  jamais rapporté seul : ce paragraphe est son cortège gelé.

## 8.109.7 — Ce que le verdict dit, et ce qu'il ne dit pas ; limites et dettes

**Ce que le verdict dit.** Les données montrent que le signal
`maxsep` se sépare du nul sur GSE310252, une dix-huitième
cohorte PDAC primaire indépendante (118 réséquées, Dutch
Pancreas Parel), avec 10/10 écarts au-dessus du plancher, un
réel au-dessus du p95 des nuls de +0,1477, un écart s42 de
+0,2461 et un ordre direct faiblement convergent (Δρ médian
+0,0557, 10/12 positifs). C'est la quatrième paire rendue
possible par le remappage DPCR1 → MUCL3 vérifié (§8.85,
§8.99, §8.102), ici via le mapping HGNC symbole → ENSG.

**Ce que le verdict ne dit pas.** Il ne dit pas que `maxsep`
est validé en général. Il ne dit rien de clinique et ne
propose aucun remède. Il ne dit pas que la séparation
survivrait à 200 nuls, ni qu'un flux « explique » la
séparation (aucun flux retiré testé ici), ni que Delta, le MC
ou la falsification confirment — ils ne confirment pas, et
c'est écrit.

**Limites.**

1. **Verdict à 10 nuls.** Consolidation à 200 nuls non faite
   (hors temps du chantier) : suite à geler par le
   coordinateur (graines sans collision avec 9711–9720),
   re-jugement selon la même règle. Les précédents §8.101
   (SOLIDE→FRAGILE) et §8.105 (FRAGILE→SOLIDE) interdisent de
   présenter ce SOLIDE comme consolidé.
2. **MC sous le p95 MC, Delta dans les nuls, falsification
   sous seuil, L7b FRAGILE partout.** La séparation est
   portée par `maxsep` seul parmi les scores rapportés.
3. **Nature des valeurs.** Log2 de TPM corrigés RIN
   (`removeBatchEffect`), référence GRCh37 v75 : la correction
   RIN est un traitement des auteurs, pris tel quel ; une
   partie du signal ou de son absence pourrait tenir à cette
   nature — non testé ici, nommé.
4. **Traitement néoadjuvant mélangé.** NAT et chirurgie
   immédiate inclus sans caractéristique par échantillon :
   aucun sous-groupe n'a été construit, aucune lecture NAT
   n'est possible dans ce lot.
5. **Indépendance au standard du projet, pas prouvée patient
   par patient** (voir §8.109.1(d)) ; recouvrement possible
   avec E-MTAB-6830 (non tenue) nommé.
6. **Remappage.** Un flux sur douze porte le nom MUCL3
   (ex-DPCR1, 2018) et tous les flux passent par un mapping
   HGNC symbole → ENSG : vérifié en direct, 1 ligne chacun,
   mais c'est un mapping — nommé partout, jamais caché.
7. **Registre A2/LOO et comptes à 200 nuls non mis à jour
   ici** : parent/coordinateur, avec la fusion.
8. **Criblage.** Aucune candidate de novembre–décembre 2026
   ne passait les portes ; la cohorte retenue vient du
   criblage complet des 624 séries. Les replis GSE205154
   (218 primaires FFPE capture) et GSE181273 (61 FFPE)
   restent des candidates documentées pour une paire future,
   avec leurs propres protocoles gelés — pas des résultats.

## 8.109.8 — Provenance

- **Protocole gelé :** `PROTOCOL_8109_gse310252.md`
  (SHA-256 `56a7cec5e7e086fcefdb7df2b06ecfef13a390ff5524c10d9615acc6fda0dede`,
  gelé 4 déc. 2026 22h46 UTC, avant construction et runs).
- **Pipeline :** `universal_v6.2.0_cohen.py`, SHA-256
  `f07567c48a5625060c6c4dd7dbed3dd2df915b5c24c91ed6e8a4b735e5ec3abf`
  (vérifié avant/après le lot, inchangé, jamais modifié).
- **Source des données :** NCBI GEO GSE310252, Lansbergen et
  coll., *Int J Cancer* 2026, PMID 42041032, Dutch Pancreas
  Parel / Amsterdam UMC, GPL24676.
  https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE310252
  Supplément `GSE310252_matrix2log_20251117.txt.gz`
  (SHA-256 `d902a680aa7b6e2e26d0f477e6c457263e11797421cc5ac6c700afb75f80159c`,
  19 711 328 o, 33 129 ENSG × 118 échantillons, 0 NaN) :
  https://ftp.ncbi.nlm.nih.gov/geo/series/GSE310nnn/GSE310252/suppl/GSE310252_matrix2log_20251117.txt.gz
  Matrice série (métadonnées, SHA-256 `aef313ec…ac25`,
  5 736 o).
- **Annotation :** HGNC REST (rest.genenames.org, 4 déc.
  2026) symbole approuvé → ENSG pour les 12 flux + KRAS ;
  MUCL3 HGNC:21666 prev_symbol DPCR1 (voir §8.109.1).
- **Construction :** `build_fluxes_8109_gse310252.py` (SHA
  `a6dad29534066e387504e65eadb8b1f43fa5a27adee9167293f0268e48923cd1`),
  valeurs log2 telles que déposées, ordre KRAS croissant,
  KRAS = axe jamais flux. CSV réel
  `pdac_8109_gse310252_fluxes.csv` (SHA-256
  `32e874537fc6de7ff3120d5882e24bed1c1e30c47bf664014ebbdc8a0e2a19ed`,
  118 × 13).
- **Nuls :** `build_null_894.py` (SHA
  `298a7791b3c91cd4f9f4d49a077d0ffc5ed686fa43124be3168b2195fa3ce683`),
  graines 9711–9720 + 42, `--control step`, permutation de
  lignes entières. SHA des CSV nuls dans `PROVENANCE_8109.md`.
- **Runs :** `run_8109.sh` (SHA `89ed56d5…d83`), journal
  `runs_8109.log` (SHA `9c4f914c…2f1`), unité systemd
  `v62-8109-gse310252`, 4 déc. 2026 22:47:00 → 23:24:44 UTC,
  12/12 exit 0. Dossiers `results_fast_v62_8109_gse310252`,
  `…_nul_s9711` … `s9720`, `…_nul_s42` (36 fichiers chacun ;
  `master_results.json` réel SHA-256 `cc60d951…e88c`,
  s42 `6003589b…dcd`).
- **Extraction :** `extract_8109.py` (SHA `fb9b1918…2af`),
  `extraction_8109.json` (SHA
  `d5dd6b72f577cc8f9263157778dcbf4c7e573aab18d1e03959a94b89576c36f1`),
  vérification croisée 12/12 à 0,0 exact.
- **Nature des lignes :** chaque ligne du CSV réel est une
  tumeur PDAC primaire réséquée (1 mesure RNA-seq par
  échantillon déposé) ; chaque colonne de flux est une mesure
  instrumentale d'expression (log2 TPM corrigés RIN, déposés) ;
  `step` est un rang humain (0..117, ordre KRAS croissant),
  pas une mesure ; MUCL3 est la mesure du gène historiquement
  nommé DPCR1. Aucune valeur inventée, imputée ou mise à
  l'échelle par ce chantier.
- **Ce qui manque :** consolidation à 200 nuls ; mise à jour
  registre A2/LOO et comptes (coordinateur) ; caractéristique
  NAT par échantillon (absente du dépôt) ; fichiers bruts
  RNA-seq (non déposés par les auteurs) ; rapports F1/F2
  « Tous » sous l'ancienne forme (non produits par
  master_results v6.2 fast).
- **Ce qui n'a pas été fait :** aucune fusion dans le livre
  blanc, aucun PDF, aucune Release, aucun push GitHub ;
  `tlogNext-pdac-phase2` et `universal-log-research` non
  touchés ; Kaggle non touché ; pipeline jamais modifié.

— Fin de la §8.109. —
