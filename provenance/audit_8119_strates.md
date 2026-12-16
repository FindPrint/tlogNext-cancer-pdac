# Audit de faisabilité §8.119 — strates GSE310252 (14 déc. 2026)

Verdict : **aucune strate utilisable n'existe dans les données
tenues ; GSE310252 est INUTILISABLE au nul stratifié en l'état
tenu**, nommée comme telle, jamais forcée. Aucun run lancé,
aucune graine consommée. Audit machine :
`audit_8119_strates.py` → `audit_8119_report.json` (exécuté
14 déc. 2026, ~18h53 EST / 23h53 UTC, avant tout gel §8.119).

Règle d'audit héritée du §8.106 (`audit_8106_strates.md`) : seules
les données TENUES sous `~/workspace/runs/` comptent pour décider ;
une strate retenue doit être (a) extérieure aux flux analysés et
au contrôle `step`, (b) joinable ligne par ligne à l'ordre exact
du CSV de flux tenu, jointure vérifiée par reconstruction, (c)
chaque strate ≥ 10 lignes, (d) au moins 2 strates. Les strates
vivent hors du CSV de flux ; le pipeline ne les voit jamais.
Précédent direct : au §8.106, GSE313117 a été déclarée inutilisable
en phase A plutôt que de calculer PurIST nous-mêmes à partir du TPM
tenu ; les étiquettes PurIST n'ont été utilisées qu'après
récupération du fichier clinique déposé officiel (§8.111). La même
règle s'applique ici : pas d'étiquettes calculées par nous.

## Données tenues (inventaire vérifié)

- Matrice d'expression déposée :
  `GSE310252_matrix2log_20251117.txt.gz`, SHA-256
  `d902a680aa7b6e2e26d0f477e6c457263e11797421cc5ac6c700afb75f80159c`
  (log2, TPM isofox corrigés RIN, Ensembl GRCh37 v75, lignes =
  ENSG, 118 colonnes = 118 tumeurs réséquées Dutch Pancreas Parel ;
  supplément officiel GEO, seul fichier supplémentaire de la série,
  vérifié dans la series matrix :
  `!Series_supplementary_file` = ce seul fichier).
- Series matrix tenue : `criblage_8109/GSE310252_series_matrix.txt.gz`,
  SHA-256 `aef313ecfa3b823ab2efa94f33e079e6637f4682dd7702eabc4e081f004cac25`.
- CSV de flux tenu : `pdac_8109_gse310252_fluxes.csv`, SHA-256
  `32e874537fc6de7ff3120d5882e24bed1c1e30c47bf664014ebbdc8a0e2a19ed`,
  118 lignes × 13 colonnes (`step` 0..117 + 12 flux v4, MUCL3
  ex-DPCR1), ordre KRAS ascendant, KRAS jamais un flux
  (PROTOCOL_8109_gse310252.md, gelé 4 déc. 2026).
- Reconstruction vérifiée par l'audit machine : colonnes de la
  matrice = titres de la series matrix (même ordre, 118/118) ;
  ordre KRAS reconstruit depuis la matrice tenue, valeurs des 12
  flux comparées au CSV tenu : **max|diff| = 0,0** (écart 0,
  bit à bit sur les valeurs relues) ; `step` = 0..117. La jointure
  ligne par ligne serait donc possible si des étiquettes par
  échantillon existaient — elles n'existent pas dans les données
  tenues.

## Caractéristiques déposées par échantillon : aucune strate

Audit machine de toutes les lignes `!Sample_*` de la series matrix
tenue (118 valeurs chacune) :

- `!Sample_characteristics_ch1` : **1 seule valeur distincte**,
  `tissue: Pancreatic ductal adenocarcinoma`, 118/118. Aucun
  sous-type, aucun stade, aucun traitement, aucune survie déposés.
- `!Sample_source_name_ch1` : 1 valeur distincte, 118/118.
- Toutes les autres lignes `!Sample_*` : constantes (plateforme
  GPL24676, Illumina NovaSeq 6000, protocole d'extraction, contact
  Amsterdam UMC…), sauf les identifiants (`!Sample_geo_accession`
  GSM9292492…, `!Sample_title` fr23588343…, `!Sample_description`
  « Library name: … ») : 118 valeurs distinctes, une par
  échantillon — strate de taille 1 partout, permutation identité,
  absurde comme strate.
- `!Sample_supplementary_file_1` : `NONE`, 118/118. Aucun fichier
  clinique déposé à GEO pour cette série (contrairement à
  GSE313117, §8.111).

## Ce que l'article rapporte — et pourquoi ça ne donne pas de strates

L'article source (Lansbergen et al., Int J Cancer 2026, 159(5):
1322–1336, doi:10.1002/ijc.70519 ; PMID 42041032) a classifié les
118 tumeurs séquencées par PurIST et rapporte des pourcentages
**agrégés** : 39,0 % basal-like / 61,0 % classical sur 118 (soit
environ 46/72, effectifs exacts non énoncés comme étiquettes par
échantillon). Aucune étiquette par échantillon n'est déposée :
ni à GEO (supplément unique = matrice d'expression), ni dans les
tables supplémentaires de l'article (Tables S1–S7 : signatures
liées au traitement néoadjuvant, régressions de Cox, statistiques
de qualité RNA-seq ; Figure S2 : scores ESTIMATE par sous-type
PurIST, agrégés). La déclaration de disponibilité des données de
l'article énonce : données normalisées à GEO (GSE310252) ;
données brutes **et variables cliniques** en accès restreint à la
Hartwig Medical Foundation, sur Data Access Request
(https://www.hartwigmedicalfoundation.nl/en/data/data-access-request/).
Les variables cliniques collectées (stade UICC 8e édition,
traitement néoadjuvant — 25,6 % des patients —, statut R, survie)
existent donc chez les auteurs mais ne sont pas des données libres
déposées ; une demande d'accès est hors du cadre budget zéro /
données libres de ce projet et hors du périmètre de cette piste.
Voie nommée pour une décision future de Zackary, pas empruntée ici.

## Non-substitutions nommées (écartées, avec raison)

1. **PurIST calculé par nous** depuis la matrice tenue (8 paires
   publiées, Rashid et al. 2020, doi:10.1158/1078-0432.CCR-19-1467) :
   écarté. Deux raisons indépendantes : (i) les paires
   GPR87/**REG4** et PTGES/**CLDN18** contiennent REG4 et CLDN18,
   deux des 12 flux analysés — la strate ne serait pas extérieure
   aux flux (règle §8.106(a) violée) ; (ii) étiquettes calculées
   par nous, non déposées — le précédent §8.106/§8.111 est de ne
   pas calculer PurIST nous-mêmes (GSE313117 déclarée inutilisable
   en phase A alors que le TPM tenu permettait le calcul).
2. **Moffitt calculé par nous** (signature 50 gènes, Moffitt et al.
   2015, doi:10.1038/ng.3398) : écarté, mêmes raisons. La signature
   classical publiée contient **REG4** et **KRT20**, deux flux
   analysés (liste vérifiée 14 déc. 2026 :
   https://raw.githubusercontent.com/lazzaralab/Brown-et-al_PDAC-hypoxia-EMT/main/Bulk%20omics%20analyses/TCGA%20analysis/Moffitt_PDAC_signature.txt).
   Au §8.106, les étiquettes Moffitt TCGA venaient du sampInfo
   publié (Raphael et al. 2017 via pdacR), « pas calculé ici ».
3. **Pourcentages agrégés de l'article** (39,0 % / 61,0 %) :
   écartés — ce ne sont pas des étiquettes par échantillon, rien à
   joindre aux 118 lignes ; assigner les étiquettes par rang ou
   par ordre serait inventer des données.
4. **Pureté / ESTIMATE calculée par nous** : écartée. Strate
   dérivée calculée par nous, seuil de classes à choisir ; le
   §8.106 a explicitement renvoyé la pureté à « un autre lot,
   autre protocole ». Les scores ESTIMATE des auteurs ne sont pas
   déposés par échantillon non plus (Figure S2 agrégée).
5. **Blocs arbitraires de l'ordre tenu** (déciles de `step`,
   ordre des identifiants fr23588343…) : écartés — aucune
   structure réelle documentée (contrairement aux blocs temporels
   HP35 du §8.106, justifiés par la fenêtre RMSF). Un nul
   « stratifié » sur des blocs arbitraires ne testerait rien.
6. **Variante minimum 7** (modèle §8.113) : sans objet — il n'y a
   aucune étiquette à compter, la porte échoue avant tout
   comptage de tailles. La variante min-7 ne s'applique qu'à des
   étiquettes déposées dont une strate compte 7–9 lignes ; ce
   n'est pas le cas ici.

## Verdict d'audit

**INUTILISABLE au nul stratifié en l'état tenu** : 0 strate
recevable dans les données tenues, donc 0 nul construit, 0 run,
graines 12201–12400 intactes. Le compte stratifié reste
**6 SOLIDE-stratifié sur 7 paires testées** (§8.106 + §8.113,
chaque variante) ; GSE310252, 8e paire SOLIDE ordinaire, reste
**SOLIDE ordinaire non testée en stratifié** — nommée inutilisable
à la porte, jamais forcée. Ni « 7/8 » ni « 6/8 » ne peut être
énoncé comme résultat de test : la 8e paire n'a pas été testée.
Le registre ordinaire reste **8 SOLIDES / 20 paires** (§8.118),
inchangé. Le SOLIDE ordinaire §8.110 (réel 0,4090, 195/200) n'est
ni confirmé ni renversé par cette piste : il n'a pas été mis à
l'épreuve du nul strict, faute d'étiquettes déposées.

Suite possible, hors cette piste : si les étiquettes par
échantillon deviennent publiques et libres (dépôt GEO d'un fichier
clinique par les auteurs, ou accès Hartwig accordé sur décision de
Zackary), un addendum gelé AVANT tout run pourra tester la paire
avec les graines réservées 12201–12400, jointure vérifiée par
reconstruction (déjà démontrée possible : écart 0,0 ci-dessus).
