# PROVENANCE — §8.118 Synthèse des 19 paires

## 1. Protocole et nature du travail
- Protocole gelé : `PROTOCOL_8118_synthese_19paires.md`, SHA-256
  `2e897890a671a76c4027ab5ebeb40870cdfe5751b3d7ef019ffc09e7b9bc48e5`
  (vérifié par `sha256sum` avant lecture), gelé le 5 déc. 2026 avant
  reconstruction de table et tout calcul ; go de Zackary 5 déc. 2026
  18h57 EST (« Fait tout cela », piste 2).
- Nature des lignes : 19 paires du registre jugées à 200 nuls
  (8 SOLIDES dont HP35, 6 FRAGILES, 5 NON), résultats déjà mesurés
  uniquement. **Aucun run pipeline nouveau**, aucun re-jugement,
  aucun modèle multivarié. Chaque valeur est relue dans sa source
  primaire ; aucune valeur inventée ni recopiée d'un résumé sans
  source. Les absences sont NA nommées.
- Lectures gelées : A = 19 paires avec HP35 ; B = 18 PDAC sans HP35.

## 2. Sources par valeur (détail dans la table, colonne source par groupe)
Table : `table_8118_19paires.csv`, SHA-256
`d05b29af12de5a08a6dac1303ac1aa4df1eff6468bf2f94a4748bf95f843559d`,
colonnes `source_verdict_nuls`, `source_mc`, `source_delta_rho`,
`source_nature_cohorte`, `source_stratifie` avec SHA court du fichier
source quand il existe.
- Verdict, n, réel, médiane/p95 des nuls, % plancher, rang — 15 paires :
  livre blanc §8.98.3 (`section_8.98_suivi_nulls_200.md`, SHA court
  `bb6e747f`) ; GSE184585 : `extraction_8101.json` (`34f1b79f`, §8.101) ;
  GSE313117 : `extraction_8105.json` (`5f543dc6`, §8.105) ;
  GSE310252 : `extraction_8110.json` (`1a8e5865`, §8.110) ;
  GSE181273 : `extraction_8115.json` (`9298f4c9`, §8.115).
  Livre blanc lu : `~/workspace/goals/pdac-pseudo-time-validation-tlog28-cancer-project/files/livre-blanc-pdac-v6.md`,
  SHA court `728b5f1c` au moment de la lecture.
- `ecart` : calculé ici, réel − médiane des nuls (valeurs publiées
  arrondies à 4 décimales ; cohérence vérifiée < 2×10⁻⁴).
- `mc_reel` — 15 paires : `nulls_dist_893_fresh_summary.json`
  (`dfe619ff`, champ `reel.mc`, extraction §8.93 du run réel v6.2) ;
  4 paires : champ `reel.mc` de leur extraction primaire ci-dessus.
- `mc_nuls_ge` : compté ici depuis les listes `nuls_mc` (200 valeurs)
  des 4 extractions primaires (GSE184585 9, GSE313117 20,
  GSE310252 25, GSE181273 6 — concordant avec les nombres publiés
  §8.105/§8.110/§8.115). NA pour les 15 paires §8.98 : non publié.
- `delta_rho` : §8.104.2 reprenant §8.70 (GSE79668 +0,186), §8.71
  (GSE60979 +0,180), §8.74.6 (GSE131050 +0,386), §8.79.6 (GSE57495
  +0,337), §8.85.6 (GDC_ORGANOID +0,088), §8.88.6 (GSE194249 +0,191),
  §8.99.5 (GSE184585 −0,0098), §8.102.5 (GSE313117 +0,3070) ;
  §8.109.5 (GSE310252 +0,0557) ; `section_8.115_gse181273.md`
  (GSE181273 +0,0719). NA pour 9 paires (voir §4).
- `nature`/`cohorte` : sections d'origine du livre blanc (§7, §8.69–
  §8.71, §8.74, §8.79, §8.85, §8.88, §8.99, §8.102, §8.104, §8.109,
  §8.115), colonne `detail_mesure` de la table (plateforme, FFPE/FF/
  frais quand la source le dit). Catégories gelées : whole-transcriptome
  RNA-seq (11), microarray (6), autre (2 : HP35 biophysique, DEPMAP
  CRISPR), capture exome (0 — bras capture GSE313117 exclu §8.102).
- `stratifie` : `extraction_8106.json` (`b07b78b8`, §8.106 : TCGA_v4,
  IMMUNE_TCGA, GSE57495, HP35 SOLIDE-stratifié 200/200 ; PARP_TCGA
  190/200 ; ICGC FRAGILE-stratifié 177/200) et `extraction_8113.json`
  (`8befcef2`, §8.113 : GSE313117 A 197/200, B 194/200). Autres :
  « non testé » (GSE310252 SOLIDE après §8.106, jamais stratifié).

## 3. Comment chaque résultat a été produit
- Script : `run_8118.py`, SHA-256
  `f2a8b6b74b7739ee127ad7e5d8785bea14636fc67bf91905cc33d2fd144f9888`,
  chemins absolus `/home/hatch/...`, lit la table CSV, écrit
  `extraction_8118.json`, SHA-256
  `6733affa372021e2095fe92e9474dd054e862426ccb7643a410764ecfebeec71`.
- Descriptifs par verdict (médiane [min–max]), lectures A/B.
- Spearman (rangs moyens, ex æquo) variable vs verdict ordonné
  NON=0/FRAGILE=1/SOLIDE=2 ; Mann-Whitney SOLIDE vs reste (U via
  rangs) ; p bilatéraux par permutation des étiquettes, 10 000
  permutations, graine 8118 (`numpy.default_rng(8118)`), p =
  (compte+1)/(10000+1). 6 variables × 2 lectures × 2 tests = 24 tests,
  aucune correction de multiplicité revendiquée.
- Nature × verdict : contingence descriptive, aucun test (cases < 5).
- `pct_plancher`/`rang`/`p95_nuls` : descriptif seulement, circularité
  nommée (composantes de la règle de verdict §8.93 §4).
- Section : `section_8.118_synthese_19paires.md` (SHA dans le rapport
  de livraison).

## 4. Ce qui manque (nommé, non comblé)
- `mc_nuls_ge` : 15/19 NA (non publié à 200 nuls pour les paires §8.98).
- `delta_rho` : 9/19 NA — HP35, TCGA_v4, GSE71729, GSE62452, ICGC
  (antérieures à la méthode §8.70 ou sans gènes), IMMUNE_TCGA,
  PARP_TCGA, DEPMAP (flux hors cadre), GSE21501 (non publié §8.69) ;
  seulement 3 SOLIDES avec Δρ.
- Capture exome : aucune paire au registre, H2 non testable pour cette
  catégorie.
- Stratifié : 12/19 non testées (seules les SOLIDES §8.106/§8.113).
- Paires non indépendantes : TCGA_v4/IMMUNE_TCGA/PARP_TCGA même cohorte.
- Puissance : n = 18–19, seuls |ρ| ≳ 0,6 ressortent (gelé d'avance).

## 5. Vérification
Second passage programmatique indépendant : MC réel et n des 15 paires
contre `nulls_dist_893_fresh_summary.json`, réel/médiane/p95/% plancher
des 4 paires contre leurs extractions primaires — écart 0 ;
`ecart = reel − med_nuls` ligne par ligne ; comptes 8/6/5 et natures
11/6/2/0 recomptés. Aucune variable exploratoire ajoutée.
`tlogNext-pdac-phase2`, `universal-log-research` et Kaggle jamais touchés.
