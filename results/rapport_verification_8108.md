# Rapport de vérification §8.108 — histogrammes réel contre nuls

**Verdict de vérification : CONFORME, écart 0.** 17 figures, 98 nombres comparés (réel, médiane, p95, % sous le plancher pour 17 paires, + min/max pour les 15 paires §8.98), 17 verdicts — écart 0.

Méthode : relecture des sources publiées (`nulls_lot_next/nulls_lot_next_table.json` §8.98 ; `extraction_8101.json` + `nulls_8101_gse184585_table.csv` §8.101 ; `extraction_8105.json` + `nulls_8105_gse313117_table.csv` §8.105), comparées aux nombres tracés (`valeurs_tracees_8108.json`) et recomputées depuis l'extraction écrite (`extraction_8108.json`, quantiles par interpolation linéaire p·(n−1), comme `analyse_lot_next.py`). Verdict re-dérivé des nombres publiés par la règle gelée §8.93 §4 (plancher 0,07) — contrôle de cohérence, pas un nouveau jugement. Arrondi publié : 4 décimales, % à 1 décimale.

| Paire | Réel | Médiane nuls | p95 nuls | Sous plancher | Verdict | Contrôle |
|---|---|---|---|---|---|---|
| TCGA v4 | 0,4623 | 0,1852 | 0,2716 | 100,0 % | SOLIDE | écart 0 |
| GSE71729 | 0,2593 | 0,1916 | 0,2722 | 45,5 % | NON | écart 0 |
| GSE62452 | 0,3100 | 0,2415 | 0,3539 | 48,5 % | NON | écart 0 |
| ICGC | 0,4080 | 0,2372 | 0,3365 | 95,5 % | SOLIDE | écart 0 |
| Immunitaire TCGA | 0,5309 | 0,1802 | 0,3047 | 100,0 % | SOLIDE | écart 0 |
| PARP TCGA | 0,3680 | 0,1763 | 0,2804 | 97,0 % | SOLIDE | écart 0 |
| DepMap | 0,4436 | 0,2777 | 0,4087 | 87,0 % | FRAGILE | écart 0 |
| HP35 (biophysique) | 1,7718 | 0,1056 | 0,1787 | 100,0 % | SOLIDE | écart 0 |
| GSE21501 | 0,2121 | 0,2016 | 0,2820 | 3,0 % | NON | écart 0 |
| GSE79668 | 0,4104 | 0,2811 | 0,3666 | 90,0 % | FRAGILE | écart 0 |
| GSE60979 | 0,4418 | 0,2842 | 0,3879 | 92,0 % | FRAGILE | écart 0 |
| GSE131050 Yeh FF | 0,3220 | 0,2110 | 0,2900 | 78,0 % | FRAGILE | écart 0 |
| GSE57495 | 0,6381 | 0,2712 | 0,4177 | 100,0 % | SOLIDE | écart 0 |
| GDC ORGANOID (organoïde) | 0,2542 | 0,2079 | 0,2778 | 24,0 % | NON | écart 0 |
| GSE194249 | 0,2306 | 0,2244 | 0,2825 | 0,5 % | NON | écart 0 |
| GSE184585 | 0,3712 | 0,2257 | 0,3014 | 94,0 % | FRAGILE | écart 0 |
| GSE313117 | 0,4261 | 0,2374 | 0,3470 | 96,5 % | SOLIDE | écart 0 |

## Fichiers PNG (17, poids total 2921961 octets = 2.92 Mo)

- `fig_depmap_histogramme-reel-nuls.png` — 176119 octets — SHA-256 `7e11d4e20f2759de1fb5505fd2a5fc14bc2c4b8a8a2362f57d78c8f59798e69e`
- `fig_gdc_organoid_histogramme-reel-nuls.png` — 177206 octets — SHA-256 `e8d3f5c9528f0bbef07a75512824d6ddd8e5a75ca4e196e5926a63630b821c2c`
- `fig_geo21501_histogramme-reel-nuls.png` — 167477 octets — SHA-256 `90bdf66a4221adee3919d7e2f22d77f0d401f2aa2ed4c5c861fa1cd9fee5f648`
- `fig_geo57495_histogramme-reel-nuls.png` — 169169 octets — SHA-256 `6c84889a053375f0ed22dfd0def6ceeab6eb388dbcbd104e8aba48178b824c99`
- `fig_geo60979_histogramme-reel-nuls.png` — 171811 octets — SHA-256 `6d0e3285d6b4e5b7c115f3efe02302b54bb782d2c3140e7ee516bcd37af230bd`
- `fig_geo62452_histogramme-reel-nuls.png` — 169525 octets — SHA-256 `1f3a7d2fcb048c0f7a1eb7b2c36d913922ff635c15e9c8aaf6d4128aacad9e3b`
- `fig_geo71729_histogramme-reel-nuls.png` — 170831 octets — SHA-256 `a37d1c7484af3d740c2b502a9ee68f4300d9f80412de793937258bf38930609e`
- `fig_geo79668_histogramme-reel-nuls.png` — 170986 octets — SHA-256 `6f35d1b939f8bd5f167b5253b92c064b313a7ce0bf7de557faf92032fbd1cd44`
- `fig_gse184585_histogramme-reel-nuls.png` — 162984 octets — SHA-256 `67328f3d1f6d43917e10924c5115e3be0f0cde08ba38977dbb462acb20e39bd8`
- `fig_gse194249_histogramme-reel-nuls.png` — 177423 octets — SHA-256 `6da30c356f76dfc4142071fc8815b3c4afb8686a5037e59b7a37774b10072fe3`
- `fig_gse313117_histogramme-reel-nuls.png` — 163592 octets — SHA-256 `23782ee5f40e3e576fc9caddb15430597d5a555cc80082e1deb0ec6376f31571`
- `fig_hp35_histogramme-reel-nuls.png` — 170278 octets — SHA-256 `1b43cff9d87486d3adc0633bcf1e88aa3b92049da412e83220e701deb7ca4586`
- `fig_icgc_histogramme-reel-nuls.png` — 171884 octets — SHA-256 `f2c30c67c8750397abc0ac99ea77ccf310f49177cde8aca96b20118ed97b3a97`
- `fig_immune_tcga_histogramme-reel-nuls.png` — 170760 octets — SHA-256 `258cc3f5093eabef7a4dbfcf1133778116e6d66678ccfda0bbc7f01b2c2fbc9d`
- `fig_parp_tcga_histogramme-reel-nuls.png` — 175838 octets — SHA-256 `b8c26463639d51a2dfd09518237caafeb51128e60a83234f3aaaba8c4f064edf`
- `fig_tcga_v4_histogramme-reel-nuls.png` — 178186 octets — SHA-256 `494cefc4b1ac73b573d95e3c2efafc70a048e064d747149a45f7d3442d349f77`
- `fig_yeh_ff_histogramme-reel-nuls.png` — 177892 octets — SHA-256 `2b64d64df6f1adf38a0f6377ee4e2bd8e167b9075f079b7184e664616304c084`

Limite honnête : la vérification prouve que les nombres tracés sont ceux publiés (écart 0 à l'arrondi publié) et que l'extraction écrite les reproduit ; elle ne re-parse pas les 3000 `master_results.json` une seconde fois — la fidélité de la lecture initiale est établie par l'accord simultané réel/médiane/p95/min/max/%/verdict sur les 15 paires §8.98, impossible à obtenir d'une lecture fautive.
