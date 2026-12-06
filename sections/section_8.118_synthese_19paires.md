### 8.118 Synthèse des 19 paires : qu'est-ce qui distingue SOLIDE / FRAGILE / NON ? — l'écart réel−médiane sépare parfaitement (presque tautologique), l'effectif et le MC réel faiblement, Δρ pas du tout sur les 10 paires mesurées (5 décembre 2026)

## 8.118.1 — Question, protocole gelé, lectures

Protocole gelé avant toute reconstruction de table et tout calcul :
`PROTOCOL_8118_synthese_19paires.md`, SHA-256
`2e897890a671a76c4027ab5ebeb40870cdfe5751b3d7ef019ffc09e7b9bc48e5`
(go de Zackary le 5 déc. 2026, « Fait tout cela », piste 2).
Population : les 19 paires du registre jugées à 200 nuls (8 SOLIDES
dont HP35, 6 FRAGILES, 5 NON). Deux lectures rapportées toutes deux :
(A) 19 paires avec HP35 ; (B) 18 paires PDAC sans HP35. Aucun run
pipeline nouveau, aucun re-jugement, aucun modèle multivarié (n = 19,
surajustement certain). Verdicts en analyse, jamais en prédiction ;
corrélations ≠ causes.

Tests gelés : descriptifs par verdict (médianes [min–max]) ; pour
`n`, `reel`, `ecart`, `mc_reel`, `mc_nuls_ge`, `delta_rho` : Spearman
contre le verdict ordonné (NON = 0, FRAGILE = 1, SOLIDE = 2) et
Mann-Whitney SOLIDE contre reste, p par permutation (10 000,
graine 8118), lectures A et B — soit 24 tests, sans correction de
multiplicité revendiquée : les p sont descriptifs. `nature` × verdict :
contingence descriptive seulement (cases < 5 attendues).
`pct_plancher`, `rang` et `p95_nuls` font partie de la règle de verdict
(§8.93 §4, plancher 0,07) : toute association les concernant est
**circulaire**, rapportée en descriptif seulement, et ne compte pas
comme motif explicatif. Puissance nommée d'avance : à n = 18–19, seuls
des effets très grands (|ρ| ≳ 0,6) peuvent ressortir ; l'absence de
motif ne prouve pas l'absence d'effet.

## 8.118.2 — Table reconstruite des 19 paires

Valeurs reprises des sources primaires (provenance par groupe de
valeurs dans `table_8118_19paires.csv`, SHA-256
`d05b29af12de5a08a6dac1303ac1aa4df1eff6468bf2f94a4748bf95f843559d`) :
15 paires §8.98.3, GSE184585 §8.101 (`extraction_8101.json`),
GSE313117 §8.105 (`extraction_8105.json`), GSE310252 §8.110
(`extraction_8110.json`), GSE181273 §8.115 (`extraction_8115.json`) ;
MC réel des 15 premières depuis `nulls_dist_893_fresh_summary.json`
(`reel.mc`) ; Δρ médian §8.104.2 et sections d'origine ; stratifié
§8.106/§8.113. `ecart` = réel − médiane des nuls. NA = non publié /
non mesuré, nommé, jamais inventé.

| Paire | Verdict | n | Nature | Réel | Méd. nuls | p95 nuls | Écart | % plancher | Rang /201 | MC réel | Nuls MC ≥ réel | Δρ médian | Stratifié |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HP35 | SOLIDE | 1000 | autre | 1,7718 | 0,1056 | 0,1787 | 1,6662 | 100,0 | 201 | 0,6035 | NA | NA | SOLIDE-stratifié 200/200 |
| TCGA_v4 | SOLIDE | 178 | whole-transcriptome RNA-seq | 0,4623 | 0,1852 | 0,2716 | 0,2771 | 100,0 | 201 | 0,3720 | NA | NA | SOLIDE-stratifié 200/200 |
| GSE71729 | NON | 145 | microarray | 0,2593 | 0,1916 | 0,2722 | 0,0677 | 45,5 | 183 | 0,3393 | NA | NA | non testé |
| GSE62452 | NON | 69 | microarray | 0,3100 | 0,2415 | 0,3539 | 0,0685 | 48,5 | 176 | 0,3454 | NA | NA | non testé |
| ICGC | SOLIDE | 70 | whole-transcriptome RNA-seq | 0,4080 | 0,2372 | 0,3365 | 0,1708 | 95,5 | 201 | 0,3600 | NA | NA | FRAGILE-stratifié 177/200 |
| IMMUNE_TCGA | SOLIDE | 178 | whole-transcriptome RNA-seq | 0,5309 | 0,1802 | 0,3047 | 0,3507 | 100,0 | 201 | 0,3785 | NA | NA | SOLIDE-stratifié 200/200 |
| PARP_TCGA | SOLIDE | 178 | whole-transcriptome RNA-seq | 0,3680 | 0,1763 | 0,2804 | 0,1917 | 97,0 | 201 | 0,3555 | NA | NA | SOLIDE-stratifié 190/200 |
| DEPMAP | FRAGILE | 45 | autre | 0,4436 | 0,2777 | 0,4087 | 0,1659 | 87,0 | 200 | 0,3615 | NA | NA | non testé |
| GSE21501 | NON | 132 | microarray | 0,2121 | 0,2016 | 0,2820 | 0,0105 | 3,0 | 124 | 0,3337 | NA | NA | non testé |
| GSE79668 | FRAGILE | 51 | whole-transcriptome RNA-seq | 0,4104 | 0,2811 | 0,3666 | 0,1293 | 90,0 | 200 | 0,3566 | NA | +0,186 | non testé |
| GSE60979 | FRAGILE | 49 | microarray | 0,4418 | 0,2842 | 0,3879 | 0,1576 | 92,0 | 199 | 0,3606 | NA | +0,180 | non testé |
| GSE131050_YehFF | FRAGILE | 42 | whole-transcriptome RNA-seq | 0,3220 | 0,2110 | 0,2900 | 0,1110 | 78,0 | 198 | 0,3985 | NA | +0,386 | non testé |
| GSE57495 | SOLIDE | 63 | microarray | 0,6381 | 0,2712 | 0,4177 | 0,3669 | 100,0 | 201 | 0,3920 | NA | +0,337 | SOLIDE-stratifié 200/200 |
| GDC_ORGANOID | NON | 44 | whole-transcriptome RNA-seq | 0,2542 | 0,2079 | 0,2778 | 0,0463 | 24,0 | 171 | 0,3880 | NA | +0,088 | non testé |
| GSE194249 | NON | 84 | whole-transcriptome RNA-seq | 0,2306 | 0,2244 | 0,2825 | 0,0062 | 0,5 | 111 | 0,3350 | NA | +0,191 | non testé |
| GSE184585 | FRAGILE | 82 | microarray | 0,3712 | 0,2257 | 0,3014 | 0,1455 | 94,0 | 200 | 0,3552 | 9 | −0,0098 | non testé |
| GSE313117 | SOLIDE | 79 | whole-transcriptome RNA-seq | 0,4261 | 0,2374 | 0,3470 | 0,1887 | 96,5 | 201 | 0,3637 | 20 | +0,3070 | SOLIDE-stratifié A 197/200 et B 194/200 |
| GSE310252 | SOLIDE | 118 | whole-transcriptome RNA-seq | 0,4090 | 0,2058 | 0,3050 | 0,2033 | 97,5 | 200 | 0,3611 | 25 | +0,0557 | non testé |
| GSE181273 | FRAGILE | 61 | whole-transcriptome RNA-seq | 0,3932 | 0,2576 | 0,3434 | 0,1356 | 91,5 | 201 | 0,3549 | 6 | +0,0719 | non testé |

Manquants nommés : `mc_nuls_ge` NA pour les 15 paires §8.98 (nombre de
nuls MC ≥ réel à 200 nuls non publié ; les 4 valeurs présentes sont
comptées depuis les listes `nuls_mc` des extractions primaires) ;
`delta_rho` NA pour 9 paires (HP35, TCGA_v4, GSE71729, GSE62452, ICGC,
IMMUNE_TCGA, PARP_TCGA, DEPMAP, GSE21501 — non mesuré ou non publié,
§8.104.4) ; aucune paire « capture exome » au registre (le bras capture
de GSE313117 a été exclu au §8.102) ; stratifié testé pour les seules
SOLIDES du §8.106/§8.113, GSE310252 jamais stratifié.

## 8.118.3 — Descriptifs par verdict (médiane [min–max])

Lecture B (18 PDAC) ; lecture A entre parenthèses quand HP35 change la
médiane SOLIDE.

| Variable | SOLIDE (7 ; A : 8) | FRAGILE (6) | NON (5) |
|---|---|---|---|
| n | 118 [63–178] (A : 148 [63–1000]) | 50 [42–82] | 84 [44–145] |
| reel | 0,4261 [0,3680–0,6381] (A : 0,4442) | 0,4018 [0,3220–0,4436] | 0,2542 [0,2121–0,3100] |
| ecart | 0,2033 [0,1708–0,3669] (A : 0,2402) | 0,1406 [0,1110–0,1659] | 0,0463 [0,0062–0,0685] |
| mc_reel | 0,3637 [0,3555–0,3920] (A : 0,3679) | 0,3586 [0,3549–0,3985] | 0,3393 [0,3337–0,3880] |
| mc_nuls_ge | 22,5 [20–25] (n = 2) | 7,5 [6–9] (n = 2) | NA (n = 0) |
| delta_rho | +0,307 [0,0557–0,337] (n = 3) | +0,180 [−0,0098–0,386] (n = 5) | +0,1395 [0,088–0,191] (n = 2) |
| med_nuls (circulaire, descriptif) | 0,2058 [0,1763–0,2712] | 0,2676 [0,2110–0,2842] | 0,2079 [0,1916–0,2415] |
| p95_nuls (circulaire) | 0,3050 [0,2716–0,4177] | 0,3550 [0,2900–0,4087] | 0,2820 [0,2722–0,3539] |
| pct_plancher (circulaire) | 97,5 [95,5–100] | 90,75 [78–94] | 24,0 [0,5–48,5] |
| rang (circulaire) | 201 [200–201] | 200 [198–201] | 171 [111–183] |

## 8.118.4 — Tests gelés (permutation 10 000, graine 8118)

| Variable | Lecture | n paires | Spearman ρ vs verdict ordonné | p perm. | Mann-Whitney U SOLIDE / max | p perm. | Médiane SOLIDE / reste |
|---|---|---|---|---|---|---|---|
| n | A | 19 | +0,370 | 0,119 | 73/88 | 0,013 | 148 / 61 |
| n | B | 18 | +0,293 | 0,236 | 62/77 | 0,032 | 118 / 61 |
| reel | A | 19 | +0,767 | 0,0003 | 75/88 | 0,009 | 0,4442 / 0,3220 |
| reel | B | 18 | +0,756 | 0,0007 | 64/77 | 0,018 | 0,4261 / 0,3220 |
| ecart | A | 19 | +0,937 | 0,0001 | 88/88 | 0,0001 | 0,2402 / 0,1110 |
| ecart | B | 18 | +0,941 | 0,0001 | 77/77 | 0,0002 | 0,2033 / 0,1110 |
| mc_reel | A | 19 | +0,575 | 0,010 | 69/88 | 0,036 | 0,3679 / 0,3552 |
| mc_reel | B | 18 | +0,537 | 0,021 | 58/77 | 0,082 | 0,3637 / 0,3552 |
| mc_nuls_ge | A = B | 4 | +0,894 | 0,33 | 4/4 | 0,33 | 22,5 / 7,5 |
| delta_rho | A = B | 10 | +0,132 | 0,72 | 13/21 | 0,67 | +0,307 / +0,180 |

Contingence nature × verdict (descriptive, aucun test, cases < 5) :
lecture B — whole-transcriptome RNA-seq (11) : 6 SOLIDES, 3 FRAGILES,
2 NON ; microarray (6) : 1 SOLIDE (GSE57495), 2 FRAGILES, 3 NON ;
autre (1, DEPMAP CRISPR) : 1 FRAGILE. Lecture A ajoute HP35 (autre,
SOLIDE). Capture exome : 0 paire.

## 8.118.5 — Verdict par hypothèse (selon les tests gelés)

- **H1 (effectif) — partiellement soutenue, non monotone.** Les
  SOLIDES ont un n médian plus grand que le reste (B : 118 contre 61,
  Mann-Whitney p = 0,032 ; A : 148 contre 61, p = 0,013, gonflé par
  HP35 n = 1000), mais le Spearman ordonné ne ressort pas (B :
  ρ = +0,293, p = 0,236) parce que les NON (médiane 84) sont plus
  grands que les FRAGILES (médiane 50). Contre-exemples nommés d'avance
  et confirmés : GSE313117 (n = 79) et GSE310252 (n = 118) SOLIDES,
  GSE71729 (n = 145) et GSE21501 (n = 132) NON, GSE57495 (n = 63)
  SOLIDE. L'effectif seul ne distingue pas les verdicts.
- **H2 (nature) — non tranchée, déséquilibre descriptif nommé.**
  SOLIDES et non-SOLIDES existent en RNA-seq (6/11 SOLIDES) comme en
  microarray (1/6) et en « autre » (HP35 SOLIDE, DEPMAP FRAGILE), ce
  qui va dans le sens de H2 ; mais la proportion de SOLIDES est
  descriptivement plus faible en microarray, les cases sont < 5,
  aucun test n'était gelé, et la nature est confondue avec l'effectif
  et l'époque des cohortes. H2 n'est ni confirmée ni réfutée.
- **H3 (écart) — confirmée, et presque tautologique comme annoncé.**
  `ecart` sépare mieux que `reel` seul (B : ρ = +0,941 contre +0,756 ;
  Mann-Whitney U maximal 77/77, séparation parfaite SOLIDE contre
  reste, contre 64/77 pour `reel`). Mais `ecart` alimente directement
  `pct_plancher` (part des nuls à plus de 0,07 sous le réel), qui fait
  partie de la règle de verdict : c'est une relecture de la règle, pas
  un motif explicatif indépendant. Le niveau des nuls varie bien par
  cohorte (médiane des nuls FRAGILES 0,2676 contre SOLIDES 0,2058,
  descriptif circulaire) — c'est pour cela qu'un réel élevé
  (DEPMAP 0,4436, GSE60979 0,4418) peut rester FRAGILE.
- **H4 (MC) — contredite en descriptif pour `mc_reel`, non testable
  pour `mc_nuls_ge`.** Le MC réel est associé au verdict ordonné
  (B : ρ = +0,537, p = 0,021 ; A : ρ = +0,575, p = 0,010), mais le
  Mann-Whitney SOLIDE contre reste en lecture B ne ressort pas
  (p = 0,082) et les intervalles se recouvrent largement
  (SOLIDES [0,3555–0,3920], FRAGILES [0,3549–0,3985]). Cela ne
  contredit pas « MC ne sépare pas » mesuré paire par paire (réel
  contre ses propres nuls MC) : c'est une association entre cohortes,
  possiblement confondue (effectif, nature), sur 24 tests sans
  correction. `mc_nuls_ge` n'existe que pour 4 paires (2 SOLIDES :
  20, 25 ; 2 FRAGILES : 6, 9 — sens inverse, p = 0,33) : aucun verdict
  possible.
- **H5 (Δρ) — non soutenue sur les paires mesurées.** Sur les
  10 paires avec Δρ publié (dont seulement 3 SOLIDES), ρ = +0,132,
  p = 0,72 ; Mann-Whitney 13/21, p = 0,67. Médianes dans le sens
  attendu (+0,307 SOLIDES, +0,180 FRAGILES, +0,1395 NON) mais
  intervalles entièrement recouvrants (GSE131050 FRAGILE +0,386,
  GSE310252 SOLIDE +0,0557). Les 9 NA — dont 5 SOLIDES — interdisent
  toute conclusion générale.
- **H0 global — largement compatible, hors tautologie.** Une fois
  `ecart` reconnu comme relecture de la règle de verdict, aucun motif
  non circulaire fort ne ressort : effectif faible et non monotone,
  MC réel faible et confondu possible, nature non testable, Δρ absent
  ou nul. Les verdicts reflètent surtout la force du signal propre à
  chaque cohorte, non mesurée ici — H0 n'est pas rejeté.

## 8.118.6 — Limites

n = 18–19 paires : puissance faible, seuls |ρ| ≳ 0,6 ressortent ;
24 tests sans correction de multiplicité, p descriptifs ; variables
manquantes structurées (Δρ absent surtout chez les SOLIDES anciennes,
`mc_nuls_ge` absent pour 15/19) ; paires non indépendantes
(TCGA_v4, IMMUNE_TCGA, PARP_TCGA partagent la même cohorte TCGA-PAAD —
3 des 7 SOLIDES PDAC) ; circularité de `pct_plancher`/`rang`/`p95`
et quasi-circularité de `ecart` ; aucun modèle multivarié par
construction gelée, donc aucun ajustement des confusions
(effectif × nature × époque). Aucune lecture causale, aucune
prédiction du verdict d'une future paire. Aucune variable exploratoire
ajoutée : rien d'autre n'a été regardé en confirmatif.

## 8.118.7 — Provenance et vérification

Script `run_8118.py` (SHA-256
`f2a8b6b74b7739ee127ad7e5d8785bea14636fc67bf91905cc33d2fd144f9888`),
sortie `extraction_8118.json` (SHA-256
`6733affa372021e2095fe92e9474dd054e862426ccb7643a410764ecfebeec71`),
table `table_8118_19paires.csv` (SHA ci-dessus), provenance complète
`PROVENANCE_8118.md`. Vérification indépendante : second passage
programmatique contre `nulls_dist_893_fresh_summary.json` (MC réel et
n des 15 paires) et les 4 extractions primaires (réel, médiane, p95,
% plancher) — écart 0 ; cohérence `ecart = reel − med_nuls` vérifiée
ligne par ligne (< 2×10⁻⁴, arrondis publiés). Nature des lignes :
résultats déjà mesurés, aucun run nouveau, aucune valeur inventée ;
les NA sont nommés au §8.118.2. `tlogNext-pdac-phase2`,
`universal-log-research` et Kaggle jamais touchés.

— Fin de la §8.118. —
