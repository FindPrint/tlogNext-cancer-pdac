### 8.115 Dix-neuvième paire : GSE181273 (61 tumeurs FFPE stade I/II, Fudan) — FRAGILE à 200 nuls : réel maxsep 0,3932 au rang 201/201, mais 183/200 = 91,5 % sous le plancher 0,07, sous les 95 % exigés (5 décembre 2026)

Go de Zackary le 5 déc. 2026 16h46 : « Fait tout cela » (19e paire
+ consolidation MTAP §8.116). Protocole gelé
`PROTOCOL_8115_gse181273.md` (SHA-256
`1e51ff273a9a65ea2bbf502745001fa1c7ba718190c2ffe7f78a5a92f1917ba7`,
gelé 5 déc. 2026 ~16h55 EST, avant toute construction de CSV de
flux et tout run) ; provenance `PROVENANCE_8115.md`. Pipeline v6.2
(`universal_v6.2.0_cohen.py`, SHA-256
`f07567c48a5625060c6c4dd7dbed3dd2df915b5c24c91ed6e8a4b735e5ec3abf`,
re-vérifié par sha256sum à la rédaction, jamais modifié).
Formulation en analyse uniquement (« les données montrent »),
jamais en prédiction ; aucun jugement clinique. Le contrôle
`step` (ordre KRAS croissant, KRAS jamais colonne) n'est jamais
un flux analysé (correction de Zackary du 21 nov. 2026) ; le
pipeline est aveugle à T/Tc.

## Verdict d'abord

**FRAGILE à 200 nuls, rapporté tel quel.** Les données montrent
un réel au-dessus de tous les nuls, mais pas assez loin d'eux
pour la règle gelée :

- Réel maxsep **0,3932**, seuil **20,69 %**, MC secondaire
  **0,3549** (jamais seul).
- 200 nuls maxsep : min **0,1569**, médiane **0,2576**, p95
  **0,3434**, max **0,3873**. Écart réel − p95 **+0,0498**,
  réel − médiane **+0,1356**, plus petit écart **+0,0059**
  (s11749, nul 0,3873). Aucun nul n'atteint le réel : rang
  **201/201**, 0/200 ≥ réel.
- Mais **183/200 = 91,5 %** des nuls sont sous le plancher 0,07
  (écart réel − nul > 0,07), sous les **≥ 95 %** exigés pour
  SOLIDE par la règle gelée §8.93 §4. 17 nuls restent à ≤ 0,07
  du réel. Verdict : **FRAGILE** (réel > p95, mais 50–95 % sous
  le plancher).
- Porte 10 nuls, rapportée telle quelle avant consolidation :
  **FRAGILE** aussi (médiane 0,2743, p95 0,3205, max 0,3318,
  9/10 = 90,0 % sous le plancher, rang 11/11). La consolidation
  inconditionnelle gelée d'avance n'a pas renversé la porte ;
  elle l'a précisée (91,5 % à 200).
- Nul classique s42 (hors distribution, ne décide pas) :
  maxsep **0,2406**, écart **+0,1526**.
- MC secondaire, jamais seul : médiane des nuls **0,3373**, p95
  **0,3514**, **6/200 nuls ≥ réel MC (0,3549)**. Le MC sépare
  presque ici, contrairement à la plupart des paires ; il ne
  change pas le verdict, qui repose sur maxsep, score principal
  adopté le 20 nov. 2026.

**Conséquence registre : la 19e paire jugée à 200 nuls est
FRAGILE ; le registre devient 8 SOLIDES / 19 paires jugées à
200 nuls.** Aucun remède n'est démontré par ce lot.

## 8.115.1 — Question, criblage, cohorte, règle gelée

Question gelée : une 19e paire indépendante, choisie par portes
seules sans aucune association lue, donne-t-elle SOLIDE,
FRAGILE ou NON à 200 nuls sous la règle §8.93 §4 ? Criblage
complet : `criblage_8115/RAPPORT_criblage_8115.md` (SHA-256
`10a0f7418ed57af31b7d373be34617128d2466ea163360f6641069ae1f2a2774`).
Aucune corrélation, aucun ρ, aucun maxsep lu pour aucune
candidate avant le gel ; seuls titres, effectifs, plateformes,
présence/absence des gènes, manquantes et nature des valeurs.
Les quatre candidates bulk non examinées des listes §8.109 sont
tombées aux portes par fichiers réels (GSE224564 chevauchement
prouvé avec GSE62452 tenue, 62 IDs patients ; GSE310957
indépendance non établie, même tissuthèque UNC que des cohortes
tenues ; GSE36924 = ICGC PACA-AU tenue ; GSE102238 annotation
sonde→gène non déposée). Trois replis §8.109 passaient les
portes (a)–(e) : GSE181273 (61, whole-transcriptome),
GSE205154 (218, capture d'exome FFPE), GSE293744 (40, capture
SureSelectXT). La hiérarchie gelée (whole-transcriptome
d'abord, puis effectif) a choisi **GSE181273**, contre un
effectif 3,6× plus grand — arbitrage nommé au protocole,
GSE205154 reste repli documenté non testé dans ce lot.

Cohorte : NCBI GEO **GSE181273**, « The whole transcriptome RNA
sequencing of tumor tissue samples from 61 pancreatic ductal
adenocarcinoma patients », Wang P, Huang S, Fudan University,
Shanghai ; soumise 1er août 2021, publique 3 août 2021, PMID
34631279, plateforme GPL11154 (Illumina HiSeq 2000), BioProject
PRJNA751379, URL
https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE181273.
61 échantillons PDAC_FFPE_01..61, stade I/II, FFPE. Matrice
déposée `GSE181273_PDAC.TPM.rawdata.txt.gz` (SHA-256
`c0d9bd67f9a76620f05ef140a89833f88b29fd70e4508735c599c8bf8e330894`,
58 721 lignes × 61, identifiants Ensembl) : 12/12 gènes v4
(PGC, REG4, CLDN18, MUC17, MUCL3 ex-DPCR1 remappage HGNC:21666
vérifié §8.109, CR2, KRT20, MUC2, GSTM1, CEACAM5, CLCA1,
MUC16), 1 ligne chacun, 0 manquante, cas complets 61/61, KRAS
présent 0 manquante (axe, jamais colonne). Nature des valeurs :
TPM, ARN total FFPE (RNAstorm), SMARTer Stranded Total RNA-Seq
Pico, STAR hg38, featureCounts GencodeV29 — prises telles que
déposées, sans re-transformation, sans mise à l'échelle, sans
imputation. Limites nommées d'avance : « réséqué » inféré du
stade I/II, non écrit tel quel ; statut néoadjuvant absent des
métadonnées ; indépendance (d) au standard du projet (Fudan ≠
centres tenus, absence non prouvable patient par patient).

CSV construit par `build_fluxes_8115_gse181273.py` (SHA-256
`2d20cdf0439fd9425972899bc0805cdbbb10c6f4f82df3568cb8e590b9fa5cbc`) :
`pdac_8115_gse181273_fluxes.csv` (SHA-256
`e44cd3907e0e410b9659654c53b129e89de802d3952a9a514badd3fc13ca0c13`,
61 lignes + en-tête, `step` 0..60 + 12 flux ordre v4, tumeurs
ordonnées par KRAS croissant, tri stable) ; rapport de
construction `build_fluxes_8115_report.json` (SHA-256
`c1205efa2099ec308522df5e9a259c756e9dcbb63b43de7b42672f6831cba3de`).

Règle de verdict gelée §8.93 §4 (plancher 0,07, percentile
linéaire numpy) : SOLIDE si réel > p95 des nuls ET ≥ 95 % sous
le plancher ; FRAGILE si réel > médiane mais ≤ p95, ou 50–95 %
sous le plancher ; NON si réel ≤ médiane ou < 50 %. Appliquée à
10 nuls (porte, rang /11) puis à 200 (registre, rang /201).
Consolidation inconditionnelle gelée d'avance : les
renversements §8.101 (SOLIDE→FRAGILE) et §8.105
(FRAGILE→SOLIDE) montrent l'instabilité du verdict à 10 nuls
dans les deux sens ; aucun arrêt conditionnel, aucun biais de
sélection.

## 8.115.2 — Exécution du lot

202 runs fast v6.2 au total comptés : réel + porte 10 nuls
(graines 11601–11610) + nul s42 + consolidation 190 nuls
(11611–11800). Nuls construits par le builder gelé
`build_null_894.py` (SHA-256
`298a7791b3c91cd4f9f4d49a077d0ffc5ed686fa43124be3168b2195fa3ce683`,
`--control step`, permutation de lignes entières, contrôle
inchangé, même multiset de lignes, 0 NaN). Graines sans
recouvrement (dernières utilisées 11401–11600 en §8.113).

- **Porte locale** : lanceur reprenable, journal
  `lot_8115_porte.log`, « PORTE TERMINÉE » 5 déc. 2026
  22h30:45 UTC, réel + 10 nuls + s42 rc=0. **Incident nommé** :
  un premier lancement concurrent (journal
  `lot_8115_porte_collision.log`, 21h54:47 UTC) a écrit en
  double dans le dossier du réel ; le dossier contaminé est
  quarantiné tel quel sous
  `results_fast_v62_8115_gse181273_CONTAMINE_collision/`
  (son `master_results.json` est illisible, « Extra data » à la
  relecture — deux écritures concurrentes), jamais compté. Le
  réel compté est le run propre relancé (START 22h03:18 UTC,
  DONE rc=0 22h10:19 UTC, dossier
  `results_fast_v62_8115_gse181273/`), et s11601 propre
  (DONE rc=0 22h10:19 UTC). Aucun autre run touché.
- **GitHub Actions** : workflow
  `pipeline-nulls-lot-8115-consolidation.yml` (SHA-256
  `1af7eeaedb1550e4f7410bc0d41e8faf76f5c4c7bcf815cfab911877aa799da4`),
  run **47577715456**, **18/18 jobs succès**, 180 runs graines
  11611–11790. Artefacts `nulls-8115-gse181273-s<first>-s<last>`
  (18 zip) téléchargés par navigateur dans
  `~/workspace/browser_downloads/sess-1808975319/` et
  décompressés dans
  `results_fast_gha_8115_gse181273_nul_s<graine>/` : **180/180
  `master_results.json`** vérifiés à la rédaction.
- **Ancre locale** : graines 11791–11800, journal
  `lot_8115_anchor.log`, « ANCRE TERMINÉE » 22h48:28 UTC,
  **10/10 rc=0**, dossiers
  `results_fast_v62_8115_gse181273_nul_s<graine>/`.
- **Extraction** : `extract_8115.py` (SHA-256
  `1e692c5fcd983350be33a8126972336facdae183a043089e22f206f269b7d141`,
  rc=0) → `extraction_8115.json` (SHA-256
  `9298f4c9d601b323450aa50a2ea7d9fbd0ab25f11831cc0ea785a553d6466216`)
  et `extraction_8115_porte.json` (SHA-256
  `b8c597a75ef399ca9874c6983490f194e6b529bf428146569b4f5aea254710eb`).
  Table CSV des nuls §8.115 : **non produite** par
  l'extracteur (le protocole §4 la prévoyait) — la table
  complète §8.115.4 ci-dessous est générée depuis
  `extraction_8115.json` ; manque nommé, aucun nombre inventé.
- **Vérification indépendante** : `verify_8115_independent.py`
  (SHA-256
  `d0ee240fea1cb754f31ac688047b8e00e704ecfd4d12edc066e6fcbd338a36fd`) :
  **202 runs relus** (réel + 200 nuls + s42), **écart max des
  scores 0**, p95/médiane/% sous plancher concordants
  (`verify_8115_stdout.log` : « VERIFICATION INDEPENDANTE OK
  ecart 0 »).

## 8.115.3 — Tables de verdict : porte 10, puis 200 nuls

| | Porte 10 nuls | Consolidation 200 nuls (registre) |
|---|---|---|
| Réel maxsep | 0,3932 | 0,3932 |
| Seuil réel | 20,69 % | 20,69 % |
| MC réel (secondaire) | 0,3549 | 0,3549 |
| Nuls min | 0,2124 | 0,1569 |
| Nuls médiane | 0,2743 | 0,2576 |
| Nuls p95 | 0,3205 | 0,3434 |
| Nuls max | 0,3318 | 0,3873 |
| Sous plancher 0,07 | 9/10 (90,0 %) | 183/200 (91,5 %) |
| Rang du réel | 11/11 | 201/201 |
| Écart réel − p95 | +0,0727 | +0,0498 |
| Écart réel − médiane | +0,1189 | +0,1356 |
| Plus petit écart | +0,0614 (s11602) | +0,0059 (s11749) |
| Nuls ≥ réel | 0/10 | 0/200 |
| MC nuls médiane / p95 | 0,3394 / 0,3459 | 0,3373 / 0,3514 |
| MC nuls ≥ réel | 0/10 | 6/200 |
| Verdict (règle §8.93 §4) | **FRAGILE** | **FRAGILE** |

Nuls au-dessus du plancher à 200 (écart réel − nul ≤ 0,07),
17 nommés, du plus haut au plus bas : s11749 0,3873 (écart +0,0059) ; s11624 0,3844 (écart +0,0088) ; s11753 0,3737 (écart +0,0195) ; s11768 0,3691 (écart +0,0241) ; s11618 0,3612 (écart +0,0321) ; s11738 0,3596 (écart +0,0336) ; s11757 0,3596 (écart +0,0336) ; s11776 0,3514 (écart +0,0418) ; s11737 0,3497 (écart +0,0435) ; s11769 0,3459 (écart +0,0473) ; s11674 0,3433 (écart +0,0499) ; s11691 0,3416 (écart +0,0516) ; s11620 0,3387 (écart +0,0545) ; s11602 0,3318 (écart +0,0614) ; s11687 0,3252 (écart +0,0680) ; s11756 0,3252 (écart +0,0680) ; s11764 0,3242 (écart +0,0690).

Lecture honnête des marges : le réel dépasse le p95 de +0,0498
et aucun nul ne l'atteint, mais la queue haute de la
distribution nulle est épaisse — 17/200 nuls à ≤ 0,07 du réel,
le plus proche à +0,0059. C'est exactement le profil FRAGILE
de la règle gelée : séparation réelle contre la médiane
(+0,1356), insuffisante contre la queue au critère du
plancher. Ni SOLIDE, ni NON ; aucun renversement par rapport à
la porte. C'est un résultat d'analyse sur la structure
d'expression de cette cohorte FFPE stade I/II, pas une
prédiction et pas un jugement clinique.

Table de la porte (10 nuls, graines 11601–11610) :

| Graine | maxsep nul | MC nul | Écart réel − nul |
|---|---|---|---|
| s11601 | 0,288409 | 0,339540 | +0,104804 |
| s11602 | 0,331775 | 0,347512 | +0,061439 |
| s11603 | 0,265062 | 0,339324 | +0,128152 |
| s11604 | 0,283612 | 0,341594 | +0,109602 |
| s11605 | 0,290826 | 0,341848 | +0,102388 |
| s11606 | 0,236569 | 0,333992 | +0,156645 |
| s11607 | 0,228487 | 0,334343 | +0,164727 |
| s11608 | 0,261582 | 0,338821 | +0,131632 |
| s11609 | 0,306784 | 0,344022 | +0,086430 |
| s11610 | 0,212368 | 0,329868 | +0,180846 |

## 8.115.4 — Table complète des 200 nuls

| Graine | Source | maxsep nul | MC nul | Écart réel − nul |
|---|---|---|---|---|
| s11601 | porte locale | 0,288409 | 0,339540 | +0,104804 |
| s11602 | porte locale | 0,331775 | 0,347512 | +0,061439 |
| s11603 | porte locale | 0,265062 | 0,339324 | +0,128152 |
| s11604 | porte locale | 0,283612 | 0,341594 | +0,109602 |
| s11605 | porte locale | 0,290826 | 0,341848 | +0,102388 |
| s11606 | porte locale | 0,236569 | 0,333992 | +0,156645 |
| s11607 | porte locale | 0,228487 | 0,334343 | +0,164727 |
| s11608 | porte locale | 0,261582 | 0,338821 | +0,131632 |
| s11609 | porte locale | 0,306784 | 0,344022 | +0,086430 |
| s11610 | porte locale | 0,212368 | 0,329868 | +0,180846 |
| s11611 | GitHub | 0,287362 | 0,341800 | +0,105852 |
| s11612 | GitHub | 0,204772 | 0,329596 | +0,188442 |
| s11613 | GitHub | 0,193627 | 0,328469 | +0,199587 |
| s11614 | GitHub | 0,289518 | 0,343019 | +0,103696 |
| s11615 | GitHub | 0,241993 | 0,335760 | +0,151221 |
| s11616 | GitHub | 0,260327 | 0,337432 | +0,132887 |
| s11617 | GitHub | 0,263191 | 0,339318 | +0,130023 |
| s11618 | GitHub | 0,361160 | 0,352505 | +0,032053 |
| s11619 | GitHub | 0,209654 | 0,330767 | +0,183559 |
| s11620 | GitHub | 0,338682 | 0,349730 | +0,054531 |
| s11621 | GitHub | 0,322825 | 0,347381 | +0,070389 |
| s11622 | GitHub | 0,203488 | 0,329406 | +0,189726 |
| s11623 | GitHub | 0,270162 | 0,339675 | +0,123052 |
| s11624 | GitHub | 0,384370 | 0,356176 | +0,008843 |
| s11625 | GitHub | 0,249845 | 0,335753 | +0,143369 |
| s11626 | GitHub | 0,206517 | 0,331814 | +0,186697 |
| s11627 | GitHub | 0,218039 | 0,329542 | +0,175175 |
| s11628 | GitHub | 0,270824 | 0,397821 | +0,122389 |
| s11629 | GitHub | 0,276212 | 0,340179 | +0,117002 |
| s11630 | GitHub | 0,319181 | 0,346506 | +0,074033 |
| s11631 | GitHub | 0,321172 | 0,343282 | +0,072042 |
| s11632 | GitHub | 0,255909 | 0,335728 | +0,137305 |
| s11633 | GitHub | 0,203460 | 0,329039 | +0,189754 |
| s11634 | GitHub | 0,256967 | 0,334040 | +0,136247 |
| s11635 | GitHub | 0,220964 | 0,330644 | +0,172250 |
| s11636 | GitHub | 0,241253 | 0,335140 | +0,151961 |
| s11637 | GitHub | 0,248197 | 0,335389 | +0,145017 |
| s11638 | GitHub | 0,255559 | 0,337283 | +0,137655 |
| s11639 | GitHub | 0,232444 | 0,333299 | +0,160770 |
| s11640 | GitHub | 0,235472 | 0,334127 | +0,157742 |
| s11641 | GitHub | 0,269408 | 0,339529 | +0,123806 |
| s11642 | GitHub | 0,204867 | 0,330152 | +0,188347 |
| s11643 | GitHub | 0,229209 | 0,332449 | +0,164005 |
| s11644 | GitHub | 0,279443 | 0,339827 | +0,113771 |
| s11645 | GitHub | 0,178597 | 0,322945 | +0,214617 |
| s11646 | GitHub | 0,248175 | 0,334255 | +0,145039 |
| s11647 | GitHub | 0,238660 | 0,334571 | +0,154554 |
| s11648 | GitHub | 0,209647 | 0,331983 | +0,183567 |
| s11649 | GitHub | 0,254953 | 0,337036 | +0,138261 |
| s11650 | GitHub | 0,258588 | 0,338462 | +0,134626 |
| s11651 | GitHub | 0,310142 | 0,345468 | +0,083072 |
| s11652 | GitHub | 0,237337 | 0,335508 | +0,155877 |
| s11653 | GitHub | 0,267212 | 0,338855 | +0,126002 |
| s11654 | GitHub | 0,180001 | 0,326504 | +0,213213 |
| s11655 | GitHub | 0,276326 | 0,340802 | +0,116888 |
| s11656 | GitHub | 0,257289 | 0,337944 | +0,135925 |
| s11657 | GitHub | 0,221100 | 0,332025 | +0,172114 |
| s11658 | GitHub | 0,271480 | 0,336944 | +0,121734 |
| s11659 | GitHub | 0,248641 | 0,335896 | +0,144573 |
| s11660 | GitHub | 0,279625 | 0,340774 | +0,113589 |
| s11661 | GitHub | 0,209683 | 0,329550 | +0,183531 |
| s11662 | GitHub | 0,281690 | 0,342357 | +0,111524 |
| s11663 | GitHub | 0,272087 | 0,339508 | +0,121127 |
| s11664 | GitHub | 0,254937 | 0,337312 | +0,138277 |
| s11665 | GitHub | 0,273791 | 0,339329 | +0,119423 |
| s11666 | GitHub | 0,201228 | 0,329214 | +0,191985 |
| s11667 | GitHub | 0,270419 | 0,339393 | +0,122795 |
| s11668 | GitHub | 0,264732 | 0,338217 | +0,128482 |
| s11669 | GitHub | 0,300271 | 0,346300 | +0,092943 |
| s11670 | GitHub | 0,284765 | 0,341418 | +0,108449 |
| s11671 | GitHub | 0,207994 | 0,330531 | +0,185219 |
| s11672 | GitHub | 0,281208 | 0,340047 | +0,112006 |
| s11673 | GitHub | 0,304066 | 0,345067 | +0,089148 |
| s11674 | GitHub | 0,343282 | 0,348118 | +0,049932 |
| s11675 | GitHub | 0,286363 | 0,341571 | +0,106851 |
| s11676 | GitHub | 0,209415 | 0,330809 | +0,183799 |
| s11677 | GitHub | 0,234537 | 0,334734 | +0,158676 |
| s11678 | GitHub | 0,254107 | 0,338308 | +0,139107 |
| s11679 | GitHub | 0,246906 | 0,336716 | +0,146308 |
| s11680 | GitHub | 0,286790 | 0,341656 | +0,106424 |
| s11681 | GitHub | 0,195431 | 0,329561 | +0,197783 |
| s11682 | GitHub | 0,261175 | 0,336902 | +0,132039 |
| s11683 | GitHub | 0,238155 | 0,333849 | +0,155058 |
| s11684 | GitHub | 0,239718 | 0,333495 | +0,153496 |
| s11685 | GitHub | 0,308989 | 0,345825 | +0,084225 |
| s11686 | GitHub | 0,266719 | 0,336532 | +0,126495 |
| s11687 | GitHub | 0,325220 | 0,345302 | +0,067994 |
| s11688 | GitHub | 0,235875 | 0,334205 | +0,157339 |
| s11689 | GitHub | 0,217505 | 0,330833 | +0,175709 |
| s11690 | GitHub | 0,278257 | 0,337300 | +0,114957 |
| s11691 | GitHub | 0,341644 | 0,379417 | +0,051570 |
| s11692 | GitHub | 0,270235 | 0,333122 | +0,122979 |
| s11693 | GitHub | 0,250651 | 0,336730 | +0,142563 |
| s11694 | GitHub | 0,179630 | 0,325383 | +0,213584 |
| s11695 | GitHub | 0,243926 | 0,334593 | +0,149288 |
| s11696 | GitHub | 0,241579 | 0,336227 | +0,151635 |
| s11697 | GitHub | 0,281282 | 0,340122 | +0,111932 |
| s11698 | GitHub | 0,246884 | 0,336326 | +0,146330 |
| s11699 | GitHub | 0,257919 | 0,337598 | +0,135294 |
| s11700 | GitHub | 0,215775 | 0,330989 | +0,177438 |
| s11701 | GitHub | 0,276094 | 0,340856 | +0,117120 |
| s11702 | GitHub | 0,313429 | 0,342917 | +0,079785 |
| s11703 | GitHub | 0,266473 | 0,335984 | +0,126741 |
| s11704 | GitHub | 0,219178 | 0,331183 | +0,174035 |
| s11705 | GitHub | 0,293533 | 0,343551 | +0,099681 |
| s11706 | GitHub | 0,205395 | 0,333440 | +0,187819 |
| s11707 | GitHub | 0,156907 | 0,322661 | +0,236307 |
| s11708 | GitHub | 0,299530 | 0,342702 | +0,093684 |
| s11709 | GitHub | 0,223938 | 0,335891 | +0,169276 |
| s11710 | GitHub | 0,301509 | 0,344736 | +0,091705 |
| s11711 | GitHub | 0,301028 | 0,341522 | +0,092186 |
| s11712 | GitHub | 0,263242 | 0,340305 | +0,129972 |
| s11713 | GitHub | 0,187285 | 0,327075 | +0,205929 |
| s11714 | GitHub | 0,284599 | 0,338449 | +0,108615 |
| s11715 | GitHub | 0,270652 | 0,340197 | +0,122562 |
| s11716 | GitHub | 0,208234 | 0,329764 | +0,184980 |
| s11717 | GitHub | 0,268924 | 0,338868 | +0,124290 |
| s11718 | GitHub | 0,274998 | 0,340176 | +0,118216 |
| s11719 | GitHub | 0,227324 | 0,330449 | +0,165890 |
| s11720 | GitHub | 0,214200 | 0,329346 | +0,179014 |
| s11721 | GitHub | 0,219887 | 0,330519 | +0,173327 |
| s11722 | GitHub | 0,248547 | 0,332576 | +0,144667 |
| s11723 | GitHub | 0,216588 | 0,331825 | +0,176626 |
| s11724 | GitHub | 0,252680 | 0,338177 | +0,140534 |
| s11725 | GitHub | 0,243402 | 0,336810 | +0,149811 |
| s11726 | GitHub | 0,292055 | 0,341332 | +0,101159 |
| s11727 | GitHub | 0,291507 | 0,491353 | +0,101706 |
| s11728 | GitHub | 0,317884 | 0,348094 | +0,075329 |
| s11729 | GitHub | 0,270089 | 0,339581 | +0,123125 |
| s11730 | GitHub | 0,175497 | 0,325448 | +0,217717 |
| s11731 | GitHub | 0,268011 | 0,337093 | +0,125203 |
| s11732 | GitHub | 0,272052 | 0,486692 | +0,121162 |
| s11733 | GitHub | 0,281854 | 0,339436 | +0,111360 |
| s11734 | GitHub | 0,242565 | 0,335585 | +0,150649 |
| s11735 | GitHub | 0,223427 | 0,331728 | +0,169787 |
| s11736 | GitHub | 0,275445 | 0,340057 | +0,117769 |
| s11737 | GitHub | 0,349689 | 0,350861 | +0,043525 |
| s11738 | GitHub | 0,359637 | 0,347418 | +0,033577 |
| s11739 | GitHub | 0,180393 | 0,326282 | +0,212821 |
| s11740 | GitHub | 0,217344 | 0,331738 | +0,175870 |
| s11741 | GitHub | 0,196752 | 0,329299 | +0,196462 |
| s11742 | GitHub | 0,239252 | 0,334445 | +0,153962 |
| s11743 | GitHub | 0,269561 | 0,337675 | +0,123653 |
| s11744 | GitHub | 0,266434 | 0,341216 | +0,126780 |
| s11745 | GitHub | 0,232586 | 0,333913 | +0,160628 |
| s11746 | GitHub | 0,232331 | 0,332265 | +0,160883 |
| s11747 | GitHub | 0,276446 | 0,340242 | +0,116768 |
| s11748 | GitHub | 0,234907 | 0,333692 | +0,158307 |
| s11749 | GitHub | 0,387288 | 0,354649 | +0,005926 |
| s11750 | GitHub | 0,227618 | 0,333315 | +0,165596 |
| s11751 | GitHub | 0,226900 | 0,331290 | +0,166314 |
| s11752 | GitHub | 0,192212 | 0,328655 | +0,201002 |
| s11753 | GitHub | 0,373711 | 0,354644 | +0,019503 |
| s11754 | GitHub | 0,251152 | 0,336590 | +0,142062 |
| s11755 | GitHub | 0,217841 | 0,331060 | +0,175373 |
| s11756 | GitHub | 0,325190 | 0,348108 | +0,068023 |
| s11757 | GitHub | 0,359599 | 0,351431 | +0,033615 |
| s11758 | GitHub | 0,249430 | 0,337167 | +0,143784 |
| s11759 | GitHub | 0,256365 | 0,337287 | +0,136849 |
| s11760 | GitHub | 0,206897 | 0,330901 | +0,186317 |
| s11761 | GitHub | 0,221055 | 0,332000 | +0,172159 |
| s11762 | GitHub | 0,273985 | 0,339675 | +0,119229 |
| s11763 | GitHub | 0,288451 | 0,341043 | +0,104763 |
| s11764 | GitHub | 0,324184 | 0,344669 | +0,069030 |
| s11765 | GitHub | 0,267351 | 0,338121 | +0,125863 |
| s11766 | GitHub | 0,315568 | 0,347315 | +0,077646 |
| s11767 | GitHub | 0,293025 | 0,342567 | +0,100189 |
| s11768 | GitHub | 0,369087 | 0,351702 | +0,024126 |
| s11769 | GitHub | 0,345944 | 0,350040 | +0,047270 |
| s11770 | GitHub | 0,253281 | 0,332218 | +0,139932 |
| s11771 | GitHub | 0,321689 | 0,343404 | +0,071525 |
| s11772 | GitHub | 0,213850 | 0,331538 | +0,179364 |
| s11773 | GitHub | 0,224045 | 0,333082 | +0,169169 |
| s11774 | GitHub | 0,250282 | 0,337613 | +0,142932 |
| s11775 | GitHub | 0,213496 | 0,371652 | +0,179717 |
| s11776 | GitHub | 0,351365 | 0,349657 | +0,041849 |
| s11777 | GitHub | 0,255529 | 0,338277 | +0,137685 |
| s11778 | GitHub | 0,320314 | 0,345440 | +0,072900 |
| s11779 | GitHub | 0,294674 | 0,339201 | +0,098540 |
| s11780 | GitHub | 0,268205 | 0,332629 | +0,125009 |
| s11781 | GitHub | 0,228174 | 0,333100 | +0,165040 |
| s11782 | GitHub | 0,228887 | 0,334208 | +0,164327 |
| s11783 | GitHub | 0,276767 | 0,339624 | +0,116447 |
| s11784 | GitHub | 0,214324 | 0,332082 | +0,178890 |
| s11785 | GitHub | 0,245072 | 0,334846 | +0,148142 |
| s11786 | GitHub | 0,265662 | 0,339781 | +0,127552 |
| s11787 | GitHub | 0,318988 | 0,347072 | +0,074226 |
| s11788 | GitHub | 0,264139 | 0,339000 | +0,129075 |
| s11789 | GitHub | 0,265068 | 0,339379 | +0,128146 |
| s11790 | GitHub | 0,193784 | 0,326239 | +0,199430 |
| s11791 | ancre locale | 0,221339 | 0,331081 | +0,171875 |
| s11792 | ancre locale | 0,233038 | 0,334190 | +0,160176 |
| s11793 | ancre locale | 0,194957 | 0,327314 | +0,198257 |
| s11794 | ancre locale | 0,258498 | 0,336865 | +0,134716 |
| s11795 | ancre locale | 0,297345 | 0,341965 | +0,095869 |
| s11796 | ancre locale | 0,272731 | 0,342747 | +0,120483 |
| s11797 | ancre locale | 0,231305 | 0,332578 | +0,161909 |
| s11798 | ancre locale | 0,245024 | 0,335253 | +0,148190 |
| s11799 | ancre locale | 0,249119 | 0,336722 | +0,144095 |
| s11800 | ancre locale | 0,285845 | 0,340879 | +0,107369 |

## 8.115.5 — Compagnons du réel (rapportés, ne décident pas)

Relus depuis `extraction_8115.json` (réel et s42) et, pour la
batterie Q/estimateurs/bruit que l'extracteur §8.115 ne
consigne pas, depuis
`results_fast_v62_8115_gse181273/master_results.json` — source
nommée, valeurs lues telles quelles, non extractible = nommé.

- **Scores** : maxsep 0,3932 ; s_norm 0,1941 ; stabilité
  0,9667 ; robustesse 2,93×10⁻²¹ ; sharpness 0,0333 ;
  MC = 0,3·s_norm + 0,3·stabilité + 0,2·robustesse +
  0,2·sharpness = 0,3549 ; seuil 20,69 %.
- **Delta** : 1,0571 (régime dominant « saturation »).
  Falsification vs nul : delta_vs_null 1,1886, seuil 0,5,
  significative = oui (cadre de mesure spectral, nommé tel
  quel dans le master).
- **L7a** : direction « up », confiance globale 0,3504
  (probabilités up 0,7325 / down 0,0000 / flat 0,2675,
  pénalité de contradiction 0,0000). **L7b** (mode light) :
  verdict **FRAGILE** — stabilité d'horizon FAIL (min 0,667 ;
  L1 0,667, L3 1,000, L5 1,000), walk-forward FAIL
  (t0_std 31,394), cohérence interne PASS. Graine/fenêtre/
  mélange/échelle non testés en mode light, nommé.
- **Cascade F1/F2** (5 seuils, % de progression, valeur brute
  du contrôle `step` entre parenthèses) : T−2 F2 pré-onset
  9,70 % (step 6,0) ; T−1 F1 pré-inflexion 25,87 % (16,0) ;
  T0 Monte Carlo central 29,10 % (18,0) ; T+1 F1
  post-décélération 33,98 % (21,0) ; T+2 F2 post-attracteur
  51,85 % (31,0). F1 vitesse max 14,5547 ; F2 courbure max
  4,6806. Contrôle monotone (Spearman ordre/valeur 1,0000,
  n = 61). À titre de lecture : le seuil MC du best_config
  (20,69 %) se situe entre T−2 et T−1 de la cascade — les deux
  lectures sont rapportées, aucune ne remplace l'autre.
- **s42 compagnons** : seuil 20,69 % (même seuil que le réel),
  MC 0,3364, Delta 0,8543, falsification 1,2782 significative,
  L7a up confiance 0,3540, L7b FRAGILE (light), F1 7,6616,
  F2 2,2123, cascade 14,55 / 72,02 / 76,96 / 80,25 / 95,06 %.
- **Tests directs Spearman flux vs KRAS** (ne décident pas ;
  KRAS axe, jamais flux) : Δρ médian +0,0719, 9/12 flux
  positifs.

| Flux | ρ vs KRAS |
|---|---|
| PGC | −0,184 |
| REG4 | +0,231 |
| CLDN18 | +0,415 |
| MUC17 | +0,219 |
| MUCL3 | +0,056 |
| CR2 | −0,010 |
| KRT20 | +0,078 |
| MUC2 | +0,066 |
| GSTM1 | +0,001 |
| CEACAM5 | +0,438 |
| CLCA1 | −0,033 |
| MUC16 | +0,451 |

  Les trois ρ les plus forts sont positifs (MUC16 +0,451,
  CEACAM5 +0,438, CLDN18 +0,415) ; PGC est le plus négatif
  (−0,184). Lecture descriptive seulement : elle ne décide
  pas du verdict et ne transforme pas le FRAGILE en SOLIDE.
- **Q1–Q6, top signatures du réel** (348 colonnes par Q ;
  Q5/Q6 clés anglaises `Q5_Active_Reactive` /
  `Q6_Active_Reactive_Scaled` : top signatures absentes,
  nommées non extractibles) :
- Q1_Calme_vs_Chaos (348 colonnes) : KRT20_PersistentHomology (4,512), CLCA1_InformationD1 (3,993), MUC16_GrassbergerProcaccia (3,670).
- Q2_Tension_Seuil (348 colonnes) : PGC_GrassbergerProcaccia (13,862), PGC_CorrelationD2 (11,010), MUC2_InformationD1 (9,908).
- Q3_Agressivite (348 colonnes) : KRT20_PersistentHomology (4,512), CLCA1_InformationD1 (3,993), MUC16_GrassbergerProcaccia (3,670).
- Q4_Persistence (348 colonnes) : CLDN18_Higuchi (0,572), CLDN18_DFA (0,572), CLDN18_Katz (0,572).
- Q5_Actif_Receptif (348 colonnes) : CEACAM5_KolmogorovLZ (13,035), MUC17_KolmogorovLZ (11,938), GSTM1_PCAIntrinsic (11,851).
- Q6_Actif_Receptif_Echelle (348 colonnes) : PGC_Petrosian (7,574), PGC_TwoNN (NaN, non extractible), PGC_DANCo (NaN, non extractible).
- **29 estimateurs du réel** (médianes brutes ; 6 non
  disponibles — TwoNN, DANCo, LevinaBickel, Lyapunov,
  MultifractalDeltaAlpha, SingularityFmax — nommés, jamais
  remplacés) :

| Estimateur | Médiane brute | Classe | cross-z |
|---|---|---|---|
| Higuchi | 2,0024 | saturation | -0,0061 |
| DFA | 1,4341 | saturation | -0,2692 |
| Katz | 1,1308 | saturation | -0,4097 |
| Hurst | 0,5374 | null_reference | -0,6845 |
| SampleEn | 0,6520 | null_reference | -0,6314 |
| Petrosian | 1,0620 | saturation | -0,4416 |
| Sevcik | 1,5170 | saturation | -0,2309 |
| BoxCounting | 0,7528 | saturation | -0,5848 |
| PermutationEntropy | 0,9146 | saturation | -0,5098 |
| CorrelationD2 | 1,3571 | criticality | -0,3049 |
| GrassbergerProcaccia | 1,3892 | criticality | -0,2900 |
| InformationD1 | 0,8029 | criticality | -0,5616 |
| VisibilityGraph | 1,8644 | criticality | -0,0700 |
| TwoNN | non disponible | criticality | non disponible |
| DANCo | non disponible | criticality | non disponible |
| Fisher | 3,6149 | criticality | 0,7407 |
| LevinaBickel | non disponible | divergence | non disponible |
| PCAIntrinsic | 6,4452 | divergence | 2,0514 |
| LocalPCA | 2,4912 | divergence | 0,2203 |
| GraphDimension | 1,0141 | divergence | -0,4637 |
| PersistentHomology | 0,4895 | divergence | -0,7067 |
| MFA | 3,0000 | divergence | 0,4559 |
| KolmogorovLZ | 10,0000 | divergence | 3,6977 |
| SpectralBeta | -0,1556 | null_reference | -1,0054 |
| SpectralDimension | 2,5778 | null_reference | 0,2604 |
| Hurst2mH | 1,4626 | saturation | -0,2561 |
| Lyapunov | non disponible | null_reference | non disponible |
| MultifractalDeltaAlpha | non disponible | null_reference | non disponible |
| SingularityFmax | non disponible | null_reference | non disponible |

- **4 tests de bruit** (`estimator_four_tests`, statut
  completed) : 23/29 estimateurs calculés (les 6 ci-dessus non
  calculés, nommés) ; diagnostic bruit global : « Scores proxy
  complets indisponibles », 0 score complet, 12 diagnostics
  partiels, colonne de bruit non désignée — rapporté tel
  quel, non extractible au-delà. Le détail par flux ×
  estimateur vit dans le master_results.json du réel.

## 8.115.6 — Ce que cela change et ne change pas

Change : le registre passe de 8 SOLIDES / 18 paires jugées à
200 nuls à **8 SOLIDES / 19 paires jugées à 200 nuls** ; la
19e paire (GSE181273, FFPE stade I/II Fudan, whole-
transcriptome) est **FRAGILE**. Le compte stratifié (6/7 sous
chaque variante §8.113) n'est pas touché : cette paire n'a pas
été testée en stratifié, et aucune strate n'est déposée ici.

Ne change pas : les 8 SOLIDES restent SOLIDES, aucun verdict
antérieur n'est réécrit ; le MC ne sépare toujours pas en
général (ici 6/200 ≥ réel, rapporté à côté) ; le seuil du
pipeline n'a pas séparé la réponse thérapeutique mesurée
(§8.112) ; aucun remède n'est démontré. GSE205154 (218,
capture) et GSE293744 (40, capture) restent des replis
documentés non testés — les tester serait un nouveau
protocole gelé, pas une suite de celui-ci.

## 8.115.7 — Limites et dettes

- n = 61, FFPE stade I/II seulement : cohorte précoce,
  « réséqué » inféré, néoadjuvant inconnu ; la généralisation
  hors stade I/II FFPE n'est pas mesurée ici.
- Nul = permutation conjointe des lignes entières, contrôle
  `step` intact : il ne teste que l'ordre KRAS, pas la
  structure marginale, la composition, ni un sous-type (aucune
  strate déposée ; pas de test stratifié sur cette paire).
- Le plancher 0,07 et le seuil 95 % sont des critères hérités
  de la règle gelée §8.93 §4, pas des lois physiques ; le
  verdict FRAGILE tient à 91,5 % contre 95 % exigés, avec rang
  201/201 — les deux nombres sont rapportés ensemble.
- L7b en mode light seulement ; diagnostic bruit incomplet
  (0/12 scores complets) ; 6/29 estimateurs non disponibles.
- Incident de collision du premier lancement porte, quarantiné
  et nommé §8.115.2 ; table CSV des nuls non produite par
  l'extracteur, nommée §8.115.2.
- Artefacts GitHub en rétention limitée ; les 180
  master_results.json déballés vivent dans
  `results_fast_gha_8115_gse181273_nul_s<graine>/` et les 18
  zip dans `~/workspace/browser_downloads/sess-1808975319/` —
  archivage durable à la publication conjointe par le parent.
- ArrayExpress non ré-interrogé au criblage (hors mission,
  nommé au rapport de criblage).

## 8.115.8 — Provenance (résumé, détail dans PROVENANCE_8115.md)

Données : GEO GSE181273 (Wang P, Huang S, Fudan, PMID
34631279), matrice TPM SHA-256 `c0d9bd67…`, série matrice
SHA-256 `ded5eaa3…` ; CSV de flux SHA-256 `e44cd390…`
(61 × 13, ordre KRAS croissant) ; protocole gelé SHA-256
`1e51ff27…` ; builder de nuls SHA-256 `298a7791…` ; workflow
SHA-256 `1af7eeae…`, run GitHub 47577715456 (18/18) ;
extraction SHA-256 `9298f4c9…`, porte SHA-256 `b8c597a7…` ;
vérification indépendante écart 0 sur 202 runs. Nature des
lignes : 61 tumeurs FFPE mesurées instrumentalement par les
auteurs (TPM déposés), pas des échantillons hypothétiques ;
nuls = permutations des lignes réelles entières, graines
11601–11800 + s42. Ce qui manque : §8.115.7. Publication
conjointe §8.115 + §8.116 par le parent, selon le mandat du
jour ; aucune fusion livre blanc, aucun PDF, aucune poussée
dans ce chantier.

— Fin de la §8.115. —
