# PROVENANCE §8.124 — CLDN18 sous nul stratifié par sous-type

État : provenance de préparation (19 déc. 2026, avant tout run) ;
complétée après extraction (parent).

## Sources

- Pipeline v6.2 `universal_v6.2.0_cohen.py`, SHA-256
  `f07567c48a5625060c6c4dd7dbed3dd2df915b5c24c91ed6e8a4b735e5ec3abf`,
  jamais modifié, aveugle à T/Tc.
- Builder stratifié `build_null_895_stratifie.py`, SHA-256
  `d93eb2f69fe2bcdc492873ad20b8ae5864e66143c8c16e0f45b2155491e6aaf2`
  (déjà dans le dépôt `scripts/`, revérifié à distance le 19 déc.).
- Protocole gelé `PROTOCOL_8124_cldn18_stratifie.md`, SHA-256
  `742432b03da74cd5803a0198bfbec893cd6d887c9cada3e1e5c93a01ce2fcdfd`.
- Constructeur `build_rotations_8124.py`, SHA-256
  `5a843cfe2d4477e84788cd37070e1c02fd76a4d99c49716e59c2720557247728` ;
  manifeste `rotations_8124_sha.json`, SHA-256
  `b8762f18df9221019f2a81f0fbef7e3443eab7a030eaf8a762f50fde44824a9e`.

## Par rotation

### r0 — TCGA_v4 (n=178)
- Flux : `pdac_tcga_fluxes_v4.csv`, SHA-256
  `e7a2adaba5a0ef6858b665251d56d40a26eb9edd116370bf2c686c752213a0b0`
  (TCGA-PAAD Firehose, `data/tcga_paad_rsem.tar.gz` SHA
  `c3dd138b…c9` ; ordre = résidu KRAS croissant, PROVENANCE_tcga_v4.md).
- Strate : sous-type Moffitt (Classical 85, Basal-like 65,
  non_classe 28) depuis `purity_855_sampinfo.csv` (SHA
  `7a09dde3…b014`), transcription du sampInfo pdacR / Raphael et
  al., Cancer Cell 2017, Table S1 (pdacR, Torre-Healy et al. 2023,
  https://raw.githubusercontent.com/rmoffitt/pdacR/master/data/TCGA_PAAD.rds).
  Jointure 178/178 vérifiée §8.106 (audit_8106_strates.md).
- Rotation : `pdac_8124_tcga_v4_rot_cldn18.csv`, SHA-256
  `46c6c006265d7b61fa4ee17fc44c411cb068621875d2173a4f5444d688854a28`
  (identique octet à octet à la rotation §8.123 r0 — même source,
  même tri stable ; 0 égalité CLDN18).
- Strates permutées : `strates_8124_tcga_v4.csv`, SHA-256
  `e922cde212d4cb5fe5daa8d8b8b454b0b4ffd3b7e33f1138f12ab636f9371018`
  (source `strates_8106/strates_8106_tcga_v4.csv`, SHA `7e858e9b…c56a`).

### r1 — ICGC PACA-AU (n=70)
- Flux : `pdac_icgc_fluxes.csv`, SHA-256
  `710d41e55d32360b95f81113579eac4b6de023130b77410bd9ac3df906b61941`
  (Bailey et al., Nature 2016, doi:10.1038/nature16965, PACA-AU via
  UCSC Xena ; PROVENANCE_icgc.md).
- Strate : sous-type Bailey NMF (Pancreatic Progenitor 19,
  Immunogenic 19, Squamous 18, ADEX 14) depuis
  `data/icgc_pacaau_nmf.txt.gz` (SHA `f1e84b99…e2f`), jointure
  70/70 (§8.106).
- Rotation : `pdac_8124_icgc_rot_cldn18.csv`, SHA-256
  `e4ed54c2abb1295efaa7e2da25b462f90651ee315725770e26c9972e27bd31f4`
  (identique à §8.123 r1 ; 0 égalité CLDN18).
- Strates permutées : `strates_8124_icgc.csv`, SHA-256
  `acece5cbc279f632c2654458d5c36b5db82a2d3baf38149f2dfdbdc19eed69dd`
  (source `strates_8106/strates_8106_icgc.csv`, SHA `1c165f9b…c770`).

### r2 — GSE313117 (n=79)
- Flux : `pdac_8102_gse313117_fluxes.csv`, SHA-256
  `6b83243f7ddf26ec2b206373b4f0afaa3808572e336079b4f0ceb0ea999224b7`
  (GEO GSE313117, https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE313117 ;
  bras whole-transcriptome, bras capture exome exclu §8.102).
- Strate : PurIST bras tempus (Classical 57, Basal-like 22) depuis
  `data/GSE313117_deidentified_clinical_data_final.csv.gz` (SHA
  `1c064fb4…93f4`), jointure 79/79, reconstruction max_diff = 0,0
  (§8.113, `strates_8113_report.json`). Bras rnaseq 72/7 nommé
  non couru (strate < 10, minimum gelé).
- Rotation : `pdac_8124_gse313117_rot_cldn18.csv`, SHA-256
  `f64db6cc2d562fe49493c0ac8c9ba87ec189352025804f0c334314a98fea5fb3`
  (identique à §8.123 r3 ; 0 égalité CLDN18).
- Strates permutées : `strates_8124_gse313117.csv`, SHA-256
  `24b593a2ceec3bfe748fd6545ea85f52185512553286f91224f0feb69e1afce0`
  (source `strates_8113_gse313117_purist_tempus.csv`, SHA
  `9354a00a…ef66`).

## Nature des lignes et production des valeurs

Chaque ligne = un échantillon tumoral PDAC primaire ; les valeurs
sont les expressions des flux tenues (mesures instrumentales des
dépôts d'origine, transcrites mécaniquement dans les CSV de flux
des lots antérieurs — aucune valeur recalculée en §8.124). Les
étiquettes de sous-type sont des classifieurs d'expression publiés
(Moffitt/Bailey/PurIST), fournis par les dépôts ou publications,
jamais calculés ici depuis les flux analysés. Les nuls stratifiés
sont produits par le builder 895 : permutation des lignes de flux
analysés à l'intérieur de chaque strate, colonne CLDN18 inchangée.
Porte de construction au gel : nul r0 graine 22001, SHA-256
`8115e6ad1176ca77ebd821cb37f7e68d111a91c7b8ee4a7c86718e5f9c860185`
(contrôle inchangé, permutation intra-strate vérifiée, 169/178
lignes déplacées sur PGC).

## Ce qui manque / limites

3 cohortes seulement (celles à étiquettes extérieures libres) ;
GSE313117 bras tempus seul (accord inter-bras 81,0 %) ; strate
`non_classe` TCGA (28 échantillons non classés par Raphael) ;
strates = classifieurs d'expression publiés pouvant partager de
l'information biologique avec les flux (limite §8.106) ; GSE57495
et GSE310252 absentes (pas d'étiquette de sous-type libre tenue ;
GSE57495 n'a que le stade, GSE310252 aucune étiquette par
échantillon — §8.119). Aucun run lancé à la rédaction de cette
provenance de préparation.
