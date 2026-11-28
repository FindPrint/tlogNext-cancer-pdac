# Matrice des preuves — les 17 paires jugées contre le nul (chantier B, 28 novembre 2026)

## En-tête — provenance et méthode

- **Date de compilation :** 28 novembre 2026.
- **Source unique :** livre blanc PDAC `livre-blanc-pdac-v6.md`
  (`~/workspace/goals/pdac-pseudo-time-validation-tlog28-cancer-project/files/livre-blanc-pdac-v6.md`),
  **28 865 lignes**, SHA-256
  `680e89a70a0b3e4b395178a188664c0b91f3ebf2ffadb10f8366e96482c4e14b`
  (relevé le 28 nov. 2026 avant compilation ; le livre blanc couvre §8.1–§8.103).
- **Méthode : relecture seule.** Aucun run, aucun calcul, aucune re-saisie recalculée :
  chaque nombre ci-dessous est relu dans la section source citée, jamais
  recomputé autrement. Quand un nombre n'existe pas dans le livre blanc,
  la case dit « non mesuré » avec la raison — jamais un tiret muet, jamais
  une valeur devinée.
- **Règle de verdict gelée (§8.93 §4, plancher 0,07) :** SOLIDE si réel >
  p95 des nuls ET ≥ 95 % des nuls sous le plancher (écart réel − nul >
  0,07) ; FRAGILE si réel > médiane mais ≤ p95, ou 50–95 % sous le
  plancher ; NON si réel ≤ médiane ou < 50 % sous le plancher.
  Les verdicts décrivent la position du réel dans la distribution des
  nuls observée ; ils ne prédisent rien (correction de Zackary,
  21 nov. 2026, 12h03).
- **Lecture des colonnes.**
  - *Classique* = verdict contre UN seul nul, graine 42 : PASSE si
    l'écart réel − s42 dépasse le plancher 0,07, NON sinon
    (l'écart est donné dans tous les cas).
  - *À 10 nuls* = verdict selon la règle gelée §8.93 §4 appliquée à la
    distribution de 10 nuls frais (réplique 1000 permutations +
    10 nuls frais pour les 15 paires du §8.93 ; 10 nuls frais seuls
    pour GSE184585 et GSE313117).
  - *À 200 nuls* = verdict selon la même règle contre 200 nuls frais
    pipeline (§8.98, §8.101).
  - *Tests directs* = ρ de Spearman de chaque flux contre le pas
    (ordre KRAS), réel vs nul graine 42 ; Δρ = ρ réel − ρ nul ;
    Δρ médian = médiane des Δρ sur les flux. Pour les quatre paires
    antérieures à la méthode (§8.70), le livre blanc ne publie pas
    de ρ contre le pas : on y reporte le test direct publié à
    l'époque (top 12 KRAS contre le reste, en écart-type), étiqueté
    comme tel.
  - *Survie* = Cox continu (HR par +1 écart-type, sans seuil) quand
    il existe ; sinon « non mesuré ».
- **Périmètre :** 16 paires PDAC + HP35. HP35 est un témoin positif
  biophysique (série de repliement, n = 1000, 7 flux), pas une paire
  PDAC : il est compté à part dans tous les totaux. Le lot FNA de
  GSE131050 (§8.76, mêmes tumeurs que le lot FF, autre prélèvement)
  n'est pas une paire distincte : il est signalé en note de la ligne
  GSE131050_YehFF, sans ligne propre.
- **Ce fichier ne fusionne rien, ne publie rien.** Il est une compilation
  en lecture seule, en attente d'une décision de placement (voir
  « Placement recommandé » en fin de fichier).

## Matrice complète — une seule table

| Paire | Classique (nul graine 42 : écart réel − s42 vs plancher 0,07) | À 10 nuls (règle §8.93 §4) | À 200 nuls (réel ; médiane ; p95 ; % sous plancher ; rang) | Tests directs (MUC16 ρ réel ; CEACAM5 ρ réel ; Δρ médian) | Survie | Source |
|---|---|---|---|---|---|---|
| TCGA_v4 | PASSE : +0,2928 (réel 0,4623) | SOLIDE (réel 0,4623 > p95 réplique 0,2644 ; 100,0 % sous plancher) | SOLIDE — réel 0,4623 ; médiane 0,1852 ; p95 0,2716 ; 100,0 % ; rang 201/201 | MUC16 +0,64 sd, CEACAM5 +0,43 sd (top 12 KRAS contre reste, §8.10/§8.13) ; Δρ médian non mesuré — le test de Spearman contre le pas n'existait pas encore pour cette paire (méthode introduite au §8.70) | §8.12 : Cox univarié (n = 177, 92 décès) KRAS HR 1,4232 (p = 0,0003), MUC16 HR 1,4386 (p = 0,0011), CEACAM5 HR 1,3081 (p = 0,0106) ; multivarié KRAS 1,3265 (p = 0,0146), MUC16 1,3155 (p = 0,0191), CEACAM5 1,0708 (p = 0,5716, NS) ; médiane KM de cohorte 20,2 mois (correction 27 nov. 2026) ; top 12 KRAS : OS médiane 9,1 contre 20,6 mois (log-rank p = 0,017) | §8.93.2.2, §8.98.3, §8.10, §8.12, §8.13 |
| DEPMAP | PASSE : +0,1904 (réel 0,4436) | FRAGILE (réel 0,4436 > p95 réplique 0,3977 ; 90,5 % sous plancher) | FRAGILE — réel 0,4436 ; médiane 0,2777 ; p95 0,4087 ; 87,0 % ; rang 200/201 | Non mesuré — les 12 flux sont des scores de dépendance CRISPR (EFR3A, RAB10, CCND1, UROD, CFLAR, DOCK5, MYH9, SCAP, RAB6A, CRKL, MYC, ACO2), MUC16 et CEACAM5 n'y figurent pas ; aucun Δρ médian publié pour cette paire | Non mesuré — aucune analyse de survie publiée pour ces lignées cellulaires dans le livre blanc | §8.93.2.2, §8.98.3, §8.31 (liste des flux) |
| IMMUNE_TCGA | PASSE : +0,3675 (réel 0,5309) | SOLIDE (réel 0,5309 > p95 réplique 0,3444 ; 99,6 % sous plancher) | SOLIDE — réel 0,5309 ; médiane 0,1802 ; p95 0,3047 ; 100,0 % ; rang 201/201 | Non mesuré — les 12 flux sont des marqueurs immunitaires (famille IMMROT), MUC16 et CEACAM5 n'y figurent pas ; aucun Δρ médian publié pour cette paire | Non mesuré — aucune analyse de survie publiée pour cette paire dans le livre blanc (la survie des gènes de privilège, §8.83, porte sur TCGA/ICGC/GSE71729 avec d'autres gènes) | §8.93.2.2, §8.98.3, §8.23 |
| PARP_TCGA | PASSE : +0,1688 (réel 0,3680) | SOLIDE (réel 0,3680 > p95 réplique 0,2773 ; 97,5 % sous plancher) | SOLIDE — réel 0,3680 ; médiane 0,1763 ; p95 0,2804 ; 97,0 % ; rang 201/201 | Non mesuré — les 12 flux sont des gènes de réparation de l'ADN (famille PARPROT : PARP1, BRCA1, POLQ, ATM…), MUC16 et CEACAM5 n'y figurent pas ; aucun Δρ médian publié pour cette paire | Non mesuré — aucune analyse de survie publiée pour cette paire dans le livre blanc | §8.93.2.2, §8.98.3, §8.32/§8.41 (famille PARPROT) |
| ICGC | PASSE : +0,0970 (réel 0,4080) | FRAGILE (réel 0,4080 > p95 réplique 0,3489 ; 93,3 % sous plancher) | SOLIDE — réel 0,4080 ; médiane 0,2372 ; p95 0,3365 ; 95,5 % (191/200) ; rang 201/201 — seul changement de verdict entre §8.93 et §8.98 | MUC16 +0,13 sd (ρ +0,048, p = 0,69), CEACAM5 +0,28 sd (ρ +0,062, p = 0,61) (top 12, §8.16) ; Δρ médian non mesuré — le test de Spearman contre le pas n'existait pas encore pour cette paire (méthode introduite au §8.70) | §8.16 : Cox univarié (n = 70, 47 décès) MUC16 HR 1,57 (p = 0,008), CEACAM5 0,80 (p = 0,16), KRAS 1,25 (p = 0,12) ; multivarié MUC16 1,56 (p = 0,008) ; quartile sup. MUC16 : OS médiane 9,5 contre 23,8 mois (log-rank p = 0,002) ; médiane de cohorte 16,6 mois | §8.93.2.2, §8.98.3, §8.98.5, §8.16 |
| GSE71729 | NON : +0,0402, sous le plancher (réel 0,2593) | NON (réel 0,2593 < p95 réplique 0,2747 ; 46,1 % sous plancher) | NON — réel 0,2593 ; médiane 0,1916 ; p95 0,2722 ; 45,5 % ; rang 183/201 | MUC16 +0,67 sd, CEACAM5 +0,38 sd (top 12 KRAS contre reste, §8.10) ; Δρ médian non mesuré — le test de Spearman contre le pas n'existait pas encore pour cette paire (méthode introduite au §8.70) | §8.15 : Cox univarié (n = 125, 84 décès) MUC16 HR 1,06 (p = 0,58, NS), CEACAM5 1,00 (p = 0,97, NS), KRAS 1,24 (p = 0,075) ; quartile KRAS seul : OS médiane 10,0 contre 19,0 mois (log-rank p = 0,020) ; OS médiane de cohorte 17,0 mois | §8.93.2.2, §8.98.3, §8.10, §8.15 |
| GSE62452 | NON : −0,0036, négatif (réel 0,3100) | NON (réel 0,3100 < p95 réplique 0,3378 ; 45,4 % sous plancher) | NON — réel 0,3100 ; médiane 0,2415 ; p95 0,3539 ; 48,5 % ; rang 176/201 | MUC16 +0,48 sd (ρ non cité), CEACAM5 +0,63 sd, ρ +0,441 (p = 0,0001) (top 12, §8.13) ; Δρ médian non mesuré — le test de Spearman contre le pas n'existait pas encore pour cette paire (méthode introduite au §8.70) | Non mesuré — survie absente de la matrice (§8.13) | §8.93.2.2, §8.98.3, §8.13 |
| GSE57495 | PASSE : +0,4494 (réel 0,6381) | SOLIDE (réel 0,6381 > p95 réplique 0,4292 ; 99,5 % sous plancher) | SOLIDE — réel 0,6381 ; médiane 0,2712 ; p95 0,4177 ; 100,0 % ; rang 201/201 | MUC16 ρ réel +0,120 (Δρ +0,304) ; CEACAM5 ρ réel +0,438 (Δρ +0,562) ; Δρ médian +0,337, 11/11 positifs (§8.79.6 ; 11 flux) ; holdout indépendant KRAS–CEACAM5 ρ = 0,4377 (p permutation 0,00024) | Non mesuré — aucune analyse de survie publiée pour cette cohorte dans le livre blanc | §8.93.2.2, §8.98.3, §8.79.6 |
| GSE60979 | PASSE : +0,2045 (réel 0,4418) | FRAGILE (réel 0,4418 > p95 réplique 0,4143 ; 88,3 % sous plancher) | FRAGILE — réel 0,4418 ; médiane 0,2842 ; p95 0,3879 ; 92,0 % ; rang 199/201 | MUC16 : ρ réel non cité au §8.71 (non mesuré dans le texte publié — seuls les plus forts et les négatifs sont nommés) ; CEACAM5 ρ réel +0,547 (Δρ +0,713) ; Δρ médian +0,180, 8/12 positifs (§8.71) | Non mesuré — aucune analyse de survie publiée pour cette cohorte dans le livre blanc | §8.93.2.2, §8.98.3, §8.71 |
| GSE79668 | NON : +0,0567, sous le plancher (réel 0,4104) | FRAGILE (réel 0,4104 > p95 réplique 0,3535 ; 90,8 % sous plancher) | FRAGILE — réel 0,4104 ; médiane 0,2811 ; p95 0,3666 ; 90,0 % ; rang 200/201 | MUC16 : ρ réel non cité au §8.70 (non mesuré dans le texte publié — seuls les plus forts et les négatifs sont nommés) ; CEACAM5 ρ réel +0,443 (Δρ +0,513) ; Δρ médian +0,186, 9/12 positifs (§8.70) | Non mesuré — aucune analyse de survie publiée pour cette cohorte dans le livre blanc | §8.93.2.2, §8.98.3, §8.70 ; voir aussi §8.72 (13 nuls : 12/13 écarts > 0,07, réel > p95 0,3344 — lecture cohérente avec FRAGILE) |
| GSE21501 | NON : −0,0100, négatif (réel 0,2121) | NON (réel 0,2121 < p95 réplique 0,2789 ; 2,7 % sous plancher) | NON — réel 0,2121 ; médiane 0,2016 ; p95 0,2820 ; 3,0 % ; rang 124/201 | Non mesuré — le §8.69 ne publie pas de Spearman de chaque flux contre le pas (ni ρ MUC16/CEACAM5, ni Δρ médian) ; seuls Delta, L7a, falsification et F1/F2 y sont rapportés (§8.69.5) | Non mesuré — aucune analyse de survie publiée pour cette cohorte dans le livre blanc | §8.93.2.2, §8.98.3, §8.69.5 |
| GSE131050_YehFF | PASSE : +0,0739, de justesse (réel 0,3220) | FRAGILE (réel 0,3220 > p95 réplique 0,2891 ; 84,0 % sous plancher) | FRAGILE — réel 0,3220 ; médiane 0,2110 ; p95 0,2900 ; 78,0 % ; rang 198/201 | MUC16 ρ réel +0,468 (Δρ +0,821) ; CEACAM5 ρ réel +0,629 (Δρ +0,944) ; Δρ médian +0,386, 10/12 positifs (§8.74.6). Note : lot FNA, mêmes tumeurs, autre prélèvement (§8.76) — MUC16 +0,351, CEACAM5 +0,671, Δρ médian +0,524, 12/12, écart classique +0,1642 — ce lot n'est pas une paire distincte et n'est pas compté dans les totaux | Non mesuré — aucune analyse de survie publiée pour cette cohorte dans le livre blanc | §8.93.2.2, §8.98.3, §8.74.6, §8.76 |
| GDC_ORGANOID | PASSE : +0,0884 (réel 0,2542) | NON (réel 0,2542 < p95 réplique 0,2767 ; 32,4 % sous plancher) | NON — réel 0,2542 ; médiane 0,2079 ; p95 0,2778 ; 24,0 % ; rang 171/201 | MUC16 ρ réel +0,326 (Δρ +0,464) ; CEACAM5 ρ réel +0,106 (Δρ +0,256) ; Δρ médian +0,088, 8/12 positifs (§8.85.6) | Non mesuré — aucune analyse de survie publiée pour cette cohorte dans le livre blanc | §8.93.2.2, §8.98.3, §8.85.6 ; voir aussi §8.87 (règle antérieure différente, seuil de consolidation 0,09 : « FRAGILE CONFIRMÉ », d_médian +0,0314 — ne pas confondre avec le verdict §8.93 §4, qui est NON) |
| GSE194249 | NON : −0,0239, négatif (réel 0,2306) | NON (réel 0,2306 < p95 réplique 0,2793 ; 0,8 % sous plancher) | NON — réel 0,2306 ; médiane 0,2244 ; p95 0,2825 ; 0,5 % ; rang 111/201 | MUC16 ρ réel +0,003 (Δρ +0,072) ; CEACAM5 ρ réel +0,166 (Δρ +0,295) ; Δρ médian +0,191, 9/11 positifs (§8.88.6 ; 11 flux, DPCR1 absent de la matrice) | Non mesuré — aucune analyse de survie publiée pour cette cohorte dans le livre blanc | §8.93.2.2, §8.98.3, §8.88.6 |
| GSE184585 | PASSE : +0,1879 (réel 0,3712 ; nul s42 0,1833) | SOLIDE (réel 0,3712 > p95 0,2884 ; 10/10 écarts > 0,07, min +0,0777 ; rang 11/11) | FRAGILE — réel 0,3712 ; médiane 0,2257 ; p95 0,3014 ; 94,0 % (188/200, il en fallait 190/200) ; rang 200/201 ; 1 nul au-dessus du réel (s9337, 0,3969) ; 2 nuls à < 0,0001 du plancher (s9335 +0,0699, s9469 +0,0699942) | MUC16 ρ +0,057 ; CEACAM5 ρ +0,550 ; Δρ médian −0,0098, 6/12 positifs (§8.99.5) — `maxsep` sépare sans gradient médian par flux | Non mesuré — aucune analyse de survie publiée pour cette cohorte dans le livre blanc | §8.99.3–§8.99.5 (dont addendum A2 §8.99.4), §8.101.3–§8.101.5 |
| GSE313117 | PASSE : +0,1278 (réel 0,4261 ; nul s42 0,2983) | FRAGILE (réel 0,4261 > p95 0,3614 ; 9/10 écarts > 0,07, min +0,0205, nul s9518 0,4056 ; rang 11/11) | Non mesuré — consolidation à 200 nuls non faite : elle est proposée comme décisive au §8.102.7 (200 runs ≈ 12 h, hors du temps du chantier), pas supposée acquise | MUC16 ρ +0,416 ; CEACAM5 ρ +0,410 ; Δρ médian +0,3070, 11/12 positifs (§8.102.5) — `maxsep` et l'ordre direct convergent ici | Non mesuré — aucune analyse de survie publiée pour cette cohorte dans le livre blanc (les appels PurIST, sous-types et survie du fichier clinique n'entrent ni dans le pipeline ni dans le jugement, §8.102.1) | §8.102.3–§8.102.5 (dont addendum A2 daté 27 nov. 2026 13h00), §8.102.7 |
| HP35 (témoin positif biophysique, pas une paire PDAC) | PASSE : +1,6512 (réel 1,7718) | SOLIDE (réel 1,7718 > p95 réplique 0,2097 ; 100,0 % sous plancher) | SOLIDE — réel 1,7718 ; médiane 0,1056 ; p95 0,1787 ; 100,0 % ; rang 201/201 | Non mesuré — série biophysique (repliement, 7 flux), sans gènes MUC16/CEACAM5 et sans ordre KRAS ; aucun test direct de ce type n'existe pour HP35 dans le livre blanc | Non mesuré — pas de patients, pas de survie | §8.93.2.2, §8.98.3, §8.31 |

## Totaux (recomptés à partir de la table ci-dessus, sans recalcul des valeurs)

- **Classique (nul graine 42) : 12/17 passent** (écart > 0,07). Passantes :
  HP35, TCGA_v4, ICGC, IMMUNE_TCGA, PARP_TCGA, DEPMAP, GSE60979,
  GSE131050_YehFF, GSE57495, GDC_ORGANOID, GSE184585, GSE313117.
  Non passantes : GSE71729 (+0,0402), GSE62452 (−0,0036), GSE21501
  (−0,0100), GSE79668 (+0,0567), GSE194249 (−0,0239). LOO pire cas
  11/16 (source : résumé exécutif, §8.102 addendum).
- **À 10 nuls (règle §8.93 §4) : 6 SOLIDES, 6 FRAGILES, 5 NON** sur 17.
  SOLIDES : HP35, TCGA_v4, IMMUNE_TCGA, PARP_TCGA, GSE57495, GSE184585.
  FRAGILES : ICGC, DEPMAP, GSE60979, GSE79668, GSE131050_YehFF, GSE313117.
  NON : GSE71729, GSE62452, GSE21501, GDC_ORGANOID, GSE194249.
- **À 200 nuls (règle §8.93 §4) : 16 paires jugées** (GSE313117 non
  consolidée). **6 SOLIDES, 5 FRAGILES, 5 NON.** SOLIDES : HP35, TCGA_v4,
  IMMUNE_TCGA, PARP_TCGA, GSE57495, ICGC. FRAGILES : DEPMAP, GSE60979,
  GSE79668, GSE131050_YehFF, GSE184585. NON : GSE71729, GSE62452,
  GSE21501, GDC_ORGANOID, GSE194249.
  **Paires PDAC seules à 200 nuls : 5/16 SOLIDES** (TCGA_v4, IMMUNE_TCGA,
  PARP_TCGA, GSE57495, ICGC) ; **6/16 en comptant HP35** (§8.101.7).
  LOO pire cas à 200 nuls : 5/15 (6 SOLIDES sur 16), 4/14 paires PDAC
  seules (§8.101.7).
- **Stabilité des verdicts entre 10 et 200 nuls :** 14/15 inchangés
  (§8.98.5) ; seul ICGC passe de FRAGILE à SOLIDE (93,3 % → 95,5 %
  sous le plancher) ; GSE184585 passe de SOLIDE (10 nuls) à FRAGILE
  (200 nuls) de deux nuls (§8.101.4).

## Ce qui manque, et pourquoi (lacunes nommées, pas comblées)

1. **Verdict à 200 nuls de GSE313117 : non mesuré.** Consolidation
   proposée comme décisive au §8.102.7, non faite (200 runs ≈ 12 h).
   Sans elle, le total à 200 nuls reste sur 16 paires, pas 17.
2. **Δρ médian des quatre paires antérieures à §8.70 (TCGA_v4, GSE71729,
   GSE62452, ICGC) : non mesuré.** Le test de Spearman de chaque flux
   contre le pas n'a été introduit qu'au §8.70 (correction de méthode).
   On y substitue le test direct publié à l'époque (top 12 en sd),
   étiqueté comme tel — ce n'est pas la même mesure, et les deux ne
   doivent pas être comparés comme si elles l'étaient.
3. **MUC16 ρ réel de GSE79668 et de GSE60979 : non cité dans le texte
   publié.** Les §8.70 et §8.71 ne nomment que les flux les plus forts
   et les négatifs ; MUC16 n'y figure pas. La valeur existe peut-être
   dans les JSON d'extraction (`direct_tests_870.json`,
   `direct_tests_871.json`) cités au §8.74.6, mais elle n'est pas
   dans le livre blanc : elle n'est donc pas reprise ici.
4. **Tests directs de DEPMAP, IMMUNE_TCGA, PARP_TCGA : non mesurés
   dans ce cadre.** Leurs flux ne sont pas les 12 gènes v4 : MUC16 et
   CEACAM5 n'y existent pas. Leurs propres tests directs (blocs de
   co-expression, rotations) vivent aux §8.32–§8.48, hors du format
   de cette matrice.
5. **Tests directs de GSE21501 : non mesurés.** Le §8.69 ne publie pas
   de Spearman contre le pas ; seuls Delta, L7a, falsification et
   F1/F2 y sont rapportés.
6. **Survie : mesurée pour 3 paires seulement** (TCGA_v4 §8.12,
   GSE71729 §8.15, ICGC §8.16). GSE62452 : survie absente de la
   matrice (§8.13). Toutes les autres paires et HP35 : aucune analyse
   de survie publiée dans le livre blanc.
7. **GDC_ORGANOID, piège de lecture :** le §8.87 dit « FRAGILE
   CONFIRMÉ » selon une règle antérieure différente (seuil de
   consolidation 0,09 sur d_médian), pas selon la règle gelée
   §8.93 §4, qui donne NON. La matrice retient le verdict §8.93 §4
   et signale la divergence en ligne.
8. **GSE131050 FNA (§8.76) :** lot distinct sur les mêmes tumeurs
   (d classique +0,1642, Δρ médian +0,524, 12/12), signalé en note
   de la ligne FF, non compté comme 18e paire.

## Placement recommandé

**Recommandation : nouvelle section §8.104 dans le corps du livre blanc,
et garder la matrice courte du résumé exécutif (ligne 419) telle quelle,
avec une seule ligne de renvoi ajoutée.**

Justification, point par point :

1. **Les deux matrices n'ont pas la même fonction.** Celle du résumé
   exécutif (« ## 6. Matrice des preuves (lecture en une page) »,
   ligne 419) est une matrice d'**affirmations** : 8 lignes, chacune
   une thèse (« CA125/CEA élevés chez KRAS-forts », « PRMT5 suit
   MTAP », « 6/16 SOLIDES à 200 nuls »…), avec sa base et ce qui
   pourrait la renverser. Elle se lit en une page. La matrice
   compilée ici est une matrice de **paires** : 17 lignes × 7
   colonnes de valeurs numériques sourcées. La remplacer par
   celle-ci casserait le contrat du résumé (« lecture en une page »)
   ; la fondre dedans noierait les 8 affirmations sous 119 cases.
2. **Garder les deux évite la divergence.** Si la matrice complète
   remplaçait la courte, chaque future consolidation (GSE313117 à
   200 nuls, en premier) devrait être reportée à deux endroits
   avec le même détail — deux sources de vérité, c'est une
   divergence annoncée. Avec le placement recommandé, il n'y a
   qu'une seule source de vérité détaillée (§8.104) et une seule
   ligne de renvoi dans le résumé, qui ne porte aucun nombre
   (donc rien à mettre à jour quand un verdict bouge, sauf si le
   total « 6/16 SOLIDES » change — et ce total vit déjà dans la
   matrice courte, ligne 428, qu'il faudra alors mettre à jour
   comme aujourd'hui).
3. **Le corps est le bon endroit.** Les sections §8.93, §8.98, §8.99,
   §8.101, §8.102 sont les sources ; une §8.104 placée après §8.103
   les referme comme synthèse de série, avant la prochaine
   publication, et elle peut porter les notes de méthode (règle
   gelée, piège §8.87, statut FNA) que le résumé ne peut pas porter.
4. **Ce qu'il faut ajouter au résumé exécutif : une seule ligne**
   dans la table de la ligne 419, du type : « 17 paires jugées
   contre le nul (6 SOLIDES, 5 FRAGILES, 5 NON à 200 nuls, 16
   paires ; GSE313117 en attente) — détail complet au §8.104 ».
   Une ligne, pas une table : le résumé reste d'une page, et le
   lecteur sait où trouver le détail.
5. **Ce qu'il ne faut pas faire :** ne pas recopier la table
   complète dans le résumé ; ne pas réécrire la matrice courte
   en matrice de paires ; ne pas créer de §8.104 bis ou d'annexe
   séparée (le livre blanc numérote ses sections en série, §8.104
   est le numéro libre suivant).

## Provenance de cette compilation

- Compilateur : chantier B — Matrice de preuves, lot « Améliorations
  du livre blanc », 28 nov. 2026.
- Source unique : livre blanc SHA-256
  `680e89a70a0b3e4b395178a188664c0b91f3ebf2ffadb10f8366e96482c4e14b`,
  28 865 lignes, §8.1–§8.103.
- Nature des lignes : chaque ligne de la table est une paire
  (cohorte ou série) jugée contre ses nuls ; chaque nombre est une
  valeur relue dans la section source citée, jamais recalculée,
  jamais inventée. Les « non mesuré » sont des absences du livre
  blanc, nommées avec leur raison.
- Ce qui n'a pas été fait : aucune fusion dans le livre blanc, aucun
  PDF, aucune poussée GitHub, aucune Release, aucune modification
  du pipeline v6.2 ou d'un code gelé ; `tlogNext-pdac-phase2`,
  `universal-log-research` et Kaggle non touchés.
