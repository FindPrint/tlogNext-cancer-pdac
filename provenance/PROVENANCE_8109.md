# PROVENANCE §8.109 — Dix-huitième paire GSE310252 (SOLIDE à 10 nuls)

Chantier du 4 décembre 2026. Verdict : **SOLIDE à 10 nuls**
(réel `maxsep` 0,4090 ; médiane des nuls 0,2147 ; p95 0,2614 ;
100,0 % des nuls sous le plancher 0,07 ; rang 11/11 ; s42
écart +0,2461 ; Δρ médian +0,0557, 10/12 positifs).
Section : `section_8.109_gse310252.md`. Tous les SHA-256
ci-dessous ont été recalculés le 4 déc. 2026 après le lot.

## Source complète

- **Ouvrage / série :** NCBI GEO **GSE310252**,
  « Transcriptome-based classification of resected pancreatic
  ductal adenocarcinoma enhances prognostic modelling accuracy
  of overall survival following adjuvant treatment ».
- **Auteurs :** Lansbergen MF, Lanting VR, Manoukian P,
  Besselink MG, Kazemier G, de Hingh IHJT, Liem MSL, van Eijck
  CHJ, van der Harst E, de Meijer VE, van Dam RM, Stommel MWJ,
  Koster J, et coll. (liste PubMed, PMID 42041032).
- **Publication :** *Int J Cancer* 2026 (epub 27 avr. 2026,
  numéro 1er sept. 2026 selon PubMed). PMID 42041032 :
  https://pubmed.ncbi.nlm.nih.gov/42041032/
- **Dépôt :** NCBI Gene Expression Omnibus. Série soumise
  18 nov. 2025, publique 14 avr. 2026, dernière mise à jour
  3 déc. 2026. Contact GEO : Richard Volckmann, Cancer Center
  Amsterdam, Amsterdam UMC, Pays-Bas. Cohorte : Dutch Pancreas
  Parel biobank, tumeurs réséquées fresh-frozen, cellularité
  > 30 %, 461 collectés → 118 séquencés. Plateforme GPL24676
  (Illumina NovaSeq 6000).
- **URL série :** https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE310252
- **URL matrice déposée :** https://ftp.ncbi.nlm.nih.gov/geo/series/GSE310nnn/GSE310252/suppl/GSE310252_matrix2log_20251117.txt.gz
- **Fichier local :** `~/workspace/runs/pdac-v6/GSE310252_matrix2log_20251117.txt.gz`,
  19 711 328 o, SHA-256
  `d902a680aa7b6e2e26d0f477e6c457263e11797421cc5ac6c700afb75f80159c`.
  33 129 lignes ENSG × 118 échantillons, 0 NaN, valeurs
  min −4,3743 / médiane 1,1844 / max 24,8513.
- **Matrice série (métadonnées) :**
  `~/workspace/runs/pdac-v6/criblage_8109/GSE310252_series_matrix.txt.gz`,
  5 736 o, SHA-256
  `aef313ecfa3b823ab2efa94f33e079e6637f4682dd7702eabc4e081f004cac25`.
  118 GSM (GSM9292492–GSM9292609), 118 titres uniques
  (`fr23588…` ×83, `fr34227…` ×35), ordre des colonnes de la
  matrice = ordre des titres (vérifié à la construction).

## Nature des lignes et production de chaque valeur

- Chaque ligne du CSV réel = **une tumeur PDAC primaire
  réséquée** (1 échantillon RNA-seq déposé par ligne ; les
  auteurs décrivent 118 échantillons séquencés sur 461
  patients collectés ; aucun identifiant patient n'est déposé
  au-delà du titre d'échantillon).
- Chaque colonne de flux = **mesure instrumentale
  d'expression** telle que déposée : comptages normalisés TPM
  par isofox (Hartwig Medical Foundation), corrigés pour le
  RIN par `removeBatchEffect` (limma), transformés log2,
  référence Ensembl GRCh37 (ensh37) version 75, bibliothèques
  KAPA RNA HyperPrep RiboErase (ARN total, 50–100 ng).
  Ce chantier n'a appliqué **aucune** transformation, mise à
  l'échelle, correction ou imputation supplémentaire.
- `step` = **rang humain** 0..117, ordre d'expression KRAS
  croissante (tri stable ; KRAS log2 min 1,8992 / médiane
  4,3029 / max 6,0185). KRAS n'est jamais une colonne du CSV
  et n'entre jamais dans le pipeline comme flux. Le pipeline
  ne voit ni T ni Tc.
- Mapping gènes : HGNC REST (https://rest.genenames.org/,
  interrogé 4 déc. 2026, réponses conservées dans
  `criblage_8109/hgnc_*.json`) symbole approuvé → ENSG :
  PGC HGNC:8890 ENSG00000096088 ; REG4 HGNC:22977
  ENSG00000134193 ; CLDN18 HGNC:2039 ENSG00000066405 ; MUC17
  HGNC:16800 ENSG00000169876 ; **MUCL3 HGNC:21666
  ENSG00000168631, prev_symbol [DPCR1], date_symbol_changed
  2018-03-19** ; CR2 HGNC:2336 ENSG00000117322 ; KRT20
  HGNC:20412 ENSG00000171431 ; MUC2 HGNC:7512
  ENSG00000198788 ; GSTM1 HGNC:4632 ENSG00000134184 ; CEACAM5
  HGNC:1817 ENSG00000105388 ; CLCA1 HGNC:2015
  ENSG00000016490 ; MUC16 HGNC:15582 ENSG00000181143 ; KRAS
  HGNC:6407 ENSG00000133703. DPCR1 en symbole HGNC : 0
  résultat ; en prev_symbol : 1 seul, MUCL3. Chaque ENSG =
  exactement 1 ligne de matrice, 118/118 valeurs.
- Cas complets : **118/118**, 0 NaN sur KRAS + 12 flux.
  Aucun cas retiré, aucune imputation.
- Nuls : permutation de lignes entières du CSV réel (mêmes
  lignes, ordre permuté), colonne `step` inchangée, graines
  9711–9720 et 42, builder gelé ci-dessous. Intégrité
  vérifiée 11/11 (contrôle, multiset, forme, 0 NaN).
- `maxsep` lu dans `master_results.json` →
  `run_pipeline.threshold_metadata.threshold_optimization.best_config.metrics.max_separation`.
  MC = 0,3·s_norm + 0,3·stability + 0,2·robustness +
  0,2·sharpness depuis `best_config.metrics`. Spearman flux
  vs KRAS : KRAS relu de la matrice déposée, trié croissant
  (= ordre du CSV), corrélation de Spearman pandas.
- Criblage : E-utilities NCBI (base `gds`, requêtes et
  réponses conservées dans `criblage_8109/`) + BioStudies/
  ArrayExpress EMBL-EBI + recherche web. Aucune association
  (corrélation, ρ, `maxsep`) lue pour aucune candidate avant
  le gel du protocole ; seuls titres, résumés, effectifs,
  caractéristiques, listes de fichiers, présence de gènes et
  comptages de manquantes ont été lus.

## Protocole, scripts, données — SHA-256 recalculés

| Artefact | Chemin | SHA-256 |
|---|---|---|
| Protocole gelé (4 déc. 2026 22h46 UTC) | `PROTOCOL_8109_gse310252.md` | `56a7cec5e7e086fcefdb7df2b06ecfef13a390ff5524c10d9615acc6fda0dede` |
| Pipeline v6.2 (jamais modifié) | `~/workspace/runs/biophysique-hp35/universal_v6.2.0_cohen.py` | `f07567c48a5625060c6c4dd7dbed3dd2df915b5c24c91ed6e8a4b735e5ec3abf` |
| Builder de nuls gelé | `nulls_lot_next/scripts/build_null_894.py` | `298a7791b3c91cd4f9f4d49a077d0ffc5ed686fa43124be3168b2195fa3ce683` |
| Matrice log2 déposée | `GSE310252_matrix2log_20251117.txt.gz` | `d902a680aa7b6e2e26d0f477e6c457263e11797421cc5ac6c700afb75f80159c` |
| Matrice série GEO | `criblage_8109/GSE310252_series_matrix.txt.gz` | `aef313ecfa3b823ab2efa94f33e079e6637f4682dd7702eabc4e081f004cac25` |
| Constructeur de flux | `build_fluxes_8109_gse310252.py` | `a6dad29534066e387504e65eadb8b1f43fa5a27adee9167293f0268e48923cd1` |
| CSV réel (118 × 13, 17 445 o) | `pdac_8109_gse310252_fluxes.csv` | `32e874537fc6de7ff3120d5882e24bed1c1e30c47bf664014ebbdc8a0e2a19ed` |
| Lanceur reprenable | `run_8109.sh` | `89ed56d55420738c42b44007f4dfb5015ad0d1ac4e501c4c88e0b6d209b94d83` |
| Journal du lot | `runs_8109.log` | `9c4f914cf7f891c72178e7ecbb82e34fc353ea8bf169fe50e6e71ec11fb0d2f1` |
| Extracteur (écrit avant résultats) | `extract_8109.py` | `fb9b191876079a486fff7354164b138b96fdf83d8ff9c5991599d2b75dcd92af` |
| Extraction | `extraction_8109.json` | `d5dd6b72f577cc8f9263157778dcbf4c7e573aab18d1e03959a94b89576c36f1` |
| master_results réel | `results_fast_v62_8109_gse310252/master_results.json` | `cc60d9511c8baf5d4d47588bb629ec4e61eb1a7163e897c5578a2b0c837ce88c` |
| master_results s42 | `results_fast_v62_8109_gse310252_nul_s42/master_results.json` | `6003589be0a607b6883e8df1eab16772757e0df67a608386be5be856c346fdcd` |

CSV nuls (builder 894, `--control step`) :

| Graine | Fichier | SHA-256 |
|---|---|---|
| 9711 | `pdac_8109_gse310252_fluxes_nul_s9711.csv` | `58459e21830b6a9a7cf283ea8023963665fc4799dafeef288b546bb0f944345b` |
| 9712 | `pdac_8109_gse310252_fluxes_nul_s9712.csv` | `e0b5d46d21fe73659c71ecd9888a55101a198604e399937388ac76f49e73dd90` |
| 9713 | `pdac_8109_gse310252_fluxes_nul_s9713.csv` | `abcc3778b7797a5697a5b5b49028fddd03715ec17aa50debe8c3f10744a873e2` |
| 9714 | `pdac_8109_gse310252_fluxes_nul_s9714.csv` | `80c4417bc3d83083609ac0ea962f3c542653fff09836fda5b43b6caa70cb3be6` |
| 9715 | `pdac_8109_gse310252_fluxes_nul_s9715.csv` | `d41390a792be4e2bc3b46e8082a10723762d957501547b5585d79699848c8be4` |
| 9716 | `pdac_8109_gse310252_fluxes_nul_s9716.csv` | `4e4a76aa3359d65b3fec8096c41ae72ae704452f8e3bbbcb7bac07ac87e58d1f` |
| 9717 | `pdac_8109_gse310252_fluxes_nul_s9717.csv` | `2a6e88eb9b0317129e55d6aaab485b035b582a9ea251ad49162f4cd0aa48d6b3` |
| 9718 | `pdac_8109_gse310252_fluxes_nul_s9718.csv` | `156e40f36904aab9c96bdd6633814a4538a4ce800561a583ec4122bc7da0466d` |
| 9719 | `pdac_8109_gse310252_fluxes_nul_s9719.csv` | `c548085bd958acf192c757c20001cbdd3aa40ab39be9996eef4d249368dff306` |
| 9720 | `pdac_8109_gse310252_fluxes_nul_s9720.csv` | `e37eda8510e460dcc1db14f849d3fcf7f31dca096c6e103ac0ae32a660bb0676` |
| 42 | `pdac_8109_gse310252_fluxes_nul_s42.csv` | `a9876811bfa49c2371e3d3693b7ee1d35ae5e5a3b69aa6fedc21c144e6321323` |

Runs : unité systemd `v62-8109-gse310252`, 4 déc. 2026
22:47:00 → 23:24:44 UTC, 12/12 exit 0, dossiers
`results_fast_v62_8109_gse310252`, `…_nul_s9711` … `s9720`,
`…_nul_s42` (36 fichiers chacun) sous
`~/workspace/runs/pdac-v6/`. Extraction vérifiée par seconde
voie (`best_config` vs `raw_best_config`) : 12/12 à 0,0 exact.

## Résultats (rappel, détail dans la section)

Réel `maxsep` 0,4090 (seuil 13,3333, MC 0,3611, stabilité
0,9832, Delta 1,953, L7a UP confiance 0,336, L7b FRAGILE,
falsification 0,177) ; nuls s9711–s9720 : 0,2407 / 0,2038 /
0,1986 / 0,2322 / 0,2257 / 0,2783 / 0,1700 / 0,1644 / 0,1863 /
0,2322 ; médiane 0,2147, p95 0,2614, 10/10 écarts > 0,07,
rang 11/11 ; s42 0,1630, écart +0,2461. Spearman vs KRAS :
PGC +0,034, REG4 +0,313, CLDN18 +0,329, MUC17 +0,187, MUCL3
+0,078, CR2 +0,011, KRT20 +0,187, MUC2 +0,033, GSTM1 −0,285,
CEACAM5 +0,348, CLCA1 +0,015, MUC16 −0,043 ; Δρ médian
+0,0557, 10/12 positifs. Verdict règle §8.93 §4 : **SOLIDE
à 10 nuls**.

## Ce qui manque

- Consolidation à 200 nuls (non faite ; verdict à 10 nuls
  seulement, précédents §8.101/§8.105 dans les deux sens).
- Mise à jour du registre A2/LOO et des comptes de paires
  (parent/coordinateur, avec fusion de la section).
- Caractéristique traitement néoadjuvant par échantillon
  (absente du dépôt GEO ; NAT et chirurgie immédiate mélangés).
- Fichiers bruts RNA-seq (non déposés par les auteurs,
  données personnelles) ; survie/sous-types de l'article non
  utilisés, ni dans le pipeline ni dans le jugement.
- Rapports F1/F2 « Tous » sous l'ancienne forme (non produits
  par master_results v6.2 fast ; cascade F1/F2 rapportée).
- Preuve patient par patient d'absence de chevauchement avec
  les cohortes tenues (impossible sans identifiants communs ;
  standard du projet appliqué et nommé).
- Aucune fusion livre blanc, aucun PDF, aucun push GitHub,
  aucune Release dans ce chantier. `tlogNext-pdac-phase2`,
  `universal-log-research`, Kaggle non touchés. Pipeline
  jamais modifié.
