# PROVENANCE §8.125 — Rotations CLDN18+REG4 sur les 6 paires NON

État : provenance de préparation (19 déc. 2026, avant tout run) ;
complétée après extraction (parent).

## Sources

- Pipeline v6.2 `universal_v6.2.0_cohen.py`, SHA-256
  `f07567c48a5625060c6c4dd7dbed3dd2df915b5c24c91ed6e8a4b735e5ec3abf`,
  jamais modifié, aveugle à T/Tc.
- Builder de nuls `build_null_894.py`, SHA-256
  `298a7791b3c91cd4f9f4d49a077d0ffc5ed686fa43124be3168b2195fa3ce683`.
- Protocole gelé `PROTOCOL_8125_rotations_non.md`, SHA-256
  `8bc4816c9d3b0bf356432b71c2a3daaba3ecab821ab5458a14d7a3eb0436acca`.
- Constructeur `build_rotations_8125.py`, SHA-256
  `521cd6cba9941726dc425c8316378eb7f230d7e5f7aa7ff3af2953fab0661df4` ;
  manifeste `rotations_8125_sha.json`, SHA-256
  `5660946ddfbc17b448e6bd4890252ffd014e917c7027259fe34400def5414736`.

## Par paire (sources = CSV du registre 200 nuls)

- **GSE71729** (n=145, microarray Agilent GPL20769, Moffitt et al.
  2015, tumeurs primaires ; https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE71729) :
  `pdac_geo71729_fluxes.csv`, SHA-256
  `7d69fa888f15e9a1a128e149e35f9eeacac106198c33929dfc51e113ee8c0cf1`
  (ledger §8.93 ; la variante v4c `3ea678df…`, ordre résiduel
  KRAS, n'est pas la source du registre). Verdict KRAS : NON
  (réel 0,2593, rang 183/201, 45,5 %). Égalités : CLDN18 3
  valeurs (6 lignes), REG4 3 (6 lignes).
- **GSE62452** (n=69, microarray Affymetrix HuGene-1.0-st GPL6244 ;
  https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE62452) :
  `pdac_geo62452_fluxes.csv`, SHA-256
  `d7419c0ec3ed649d98ba920411ef5f41a056caa69b38c6b9a5e3ab702cc03abf`
  (ledger §8.93 ; v4b = autre jeu de flux, écartée). NON (0,3100,
  176/201, 48,5 %). Égalités : 0/0.
- **GSE21501** (n=132, microarray Agilent GPL4133, Nebraska/UNC ;
  https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE21501) :
  `pdac_869_geo21501_fluxes.csv`, SHA-256
  `3d7c1bfe1a4ce02cc7bc4087791e8175efc03338e0643c98463a836e9cd46ba9`
  (PROVENANCE_869.md). NON (0,2121, 124/201, 3,0 %). Égalités :
  CLDN18 1 (2 lignes), REG4 4 (8 lignes).
- **GDC_ORGANOID** (n=44, RNA-seq organoïdes pancréatiques GDC ;
  §8.85) : `pdac_885_gdc_organoid_fluxes.csv`, SHA-256
  `a83b98175bdbc33525ba8a175aa898504d2cc44125b891d0902c6c6c26345eaf`.
  NON (0,2542, 171/201, 24,0 %). Égalités : 0/0.
- **GSE194249** (n=84, RNA-seq organoïdes dérivés de patients,
  Shi et al. 2022, FPKM, 11 flux ;
  https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE194249) :
  `pdac_888_gse194249_fluxes.csv`, SHA-256
  `7799a62a6c1145b728e60a2d1126a93b86c28123744c0dc904e454c35ae9aeda`.
  NON (0,2306, 111/201, 0,5 %). Égalités : CLDN18 0, REG4 1
  (4 lignes).
- **GSE205154** (n=218, capture exome xGEN OHSU/Tempus, Link et
  al., Nature Cancer 2025, PMID 39789181 ;
  https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE205154) :
  `pdac_8117_gse205154_fluxes.csv`, SHA-256
  `847b3e847a6f030c90191e2876331b433a4ff24e940b0d1b01ed87d949cfdf9f`.
  NON (0,2123, 189/201, 19,5 %) ; NON-stratifié sur le devenir
  §8.120 (30/200). Égalités : CLDN18 0, REG4 1 (2 lignes).

Rotations : `pdac_8125_<paire>_rot_cldn18.csv` (r0–r5) et
`pdac_8125_<paire>_rot_reg4.csv` (r6–r11), SHA dans
`rotations_8125_sha.json`. Cible PGC sur les 12 rotations (PGC
présent dans les 6 jeux ; aucun repli). Porte de construction au
gel : nul r0 graine 23001, SHA-256
`7cab90006e3297d4312fd8a4f6cd623afbc8121ff205a53e3a9e150c7e606a34`.

## Nature des lignes et production des valeurs

Chaque ligne = un échantillon (tumeur primaire pour les 4 cohortes
tumorales ; organoïde dérivé de patient pour GDC_ORGANOID et
GSE194249). Valeurs = expressions des dépôts d'origine,
transcrites mécaniquement dans les CSV de flux des lots
antérieurs ; aucune valeur recalculée en §8.125 (tri stable par
le contrôle seulement). Nuls produits par le builder 894
(permutation des lignes de flux analysés, contrôle inchangé).

## Ce qui manque / limites

3 microarrays + 2 cohortes d'organoïdes + 1 capture exome : la
nature des paires NON est un facteur confondant candidat (§8.118)
— un basculement sous CLDN18 ne sépare pas « loupe » de
« plateforme » sans autre test. Égalités microarray/FPKM nommées
ci-dessus (tri stable). GSE194249 : 11 flux (ni DPCR1 ni MUCL3).
GSE205154 : capture contre cohorte non tranché (§8.120) ;
sélection sur le devenir métastatique nommée §8.117/§8.120 ;
unicité des patients non démontrable. Organoïdes : pas de
micro-environnement tumoral. Aucun run lancé à la rédaction de
cette provenance de préparation.
