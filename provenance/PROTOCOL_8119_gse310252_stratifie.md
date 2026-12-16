# PROTOCOLE GELÉ §8.119 — GSE310252 au nul stratifié : porte des strates (14 déc. 2026)

Date de gel : 14 décembre 2026, ~18h55 EST (23h55 UTC), go de
Zackary le 14 déc. 2026 18h51 (« Fait tout cela »). Gelé AVANT
toute construction de nul et avant tout run §8.119 ; l'audit des
strates (`audit_8119_strates.md` + `audit_8119_report.json`,
14 déc. 2026 ~18h53 EST) précède ce gel et fait partie de la
porte. Aucune association stratifiée n'existe ni n'a été lue. Le
réel ordinaire §8.110 (0,4090) et son verdict sont connus et relus
tels quels, sans run réel nouveau. Aucun paramètre ne change après
les résultats. Formulation en analyse uniquement, jamais en
prédiction ; aucun jugement clinique. Pipeline aveugle : il ne
voit ni T, ni Tc, ni les strates ; le contrôle `step` n'est jamais
un flux analysé.

Modèle : `PROTOCOL_8106_nulls_stratifies.md` (SHA-256
`04c5694b8acb4a439a9103f093c78842dea8965b76c8c4c6d9d50df99d076d89`),
dont ce protocole hérite la méthode, le minimum de strate, la
règle d'extériorité des strates et la règle de verdict, sans les
modifier. Précédents de porte échouée : §8.106 phase A (GSE313117
inutilisable en l'état tenu), §8.111 (porte de taille échouée,
inutilisable nommé, graines intactes).

## 0. Question et provenance

Question : le SOLIDE ordinaire de GSE310252 (réel maxsep 0,4090,
p95 des 200 nuls ordinaires 0,3050, 195/200 = 97,5 % sous le
plancher 0,07, rang 200/201, §8.110) tient-il contre le nul plus
strict qui préserve une structure déposée — permutation des
lignes entières À L'INTÉRIEUR des strates seulement, colonne
contrôle `step` inchangée ?

Compte stratifié avant cette piste : **6 SOLIDE-stratifié sur 7
paires testées** sous chaque variante §8.113 (§8.106 : 5/6, ICGC
FRAGILE-stratifié ; §8.113 : GSE313117 SOLIDE-stratifié sous les
deux variantes). GSE310252 est la 8e paire SOLIDE ordinaire, la
seule jamais testée en stratifié (§8.118 la nomme parmi les
stratifiés non testés). Lecture registre gelée d'avance :

- porte passée + verdict SOLIDE-stratifié → compte **7/8** ;
- porte passée + FRAGILE- ou NON-stratifié → compte **6/8** ;
- porte échouée → paire **INUTILISABLE nommée**, compte inchangé
  **6/7 testées**, la 8e nommée inutilisable, jamais forcée.
  Ni « 7/8 » ni « 6/8 » énoncé comme résultat de test.

Le registre ordinaire **8 SOLIDES / 20 paires** (§8.118) ne change
dans aucun cas : cette piste teste la robustesse au nul strict,
elle ne re-juge pas le verdict ordinaire.

- Pipeline v6.2 : `~/workspace/runs/biophysique-hp35/universal_v6.2.0_cohen.py`,
  SHA-256 `f07567c48a5625060c6c4dd7dbed3dd2df915b5c24c91ed6e8a4b735e5ec3abf`,
  re-vérifié 14 déc. 2026 ; jamais modifié. CLI
  `python3 <pipeline> --input <csv> --mode fast --output <dir>`.
  Score principal maxsep, MC secondaire jamais seul : batterie
  complète rapportée si lot il y a.
- CSV de flux tenu : `pdac_8109_gse310252_fluxes.csv`, SHA-256
  `32e874537fc6de7ff3120d5882e24bed1c1e30c47bf664014ebbdc8a0e2a19ed`,
  118 lignes × 13 colonnes (`step` 0..117 + 12 flux v4 : PGC,
  REG4, CLDN18, MUC17, MUCL3 (ex-DPCR1), CR2, KRT20, MUC2, GSTM1,
  CEACAM5, CLCA1, MUC16), ordre KRAS ascendant, contrôle `step`,
  KRAS jamais un flux (PROTOCOL_8109_gse310252.md). Reconstruction
  de l'ordre depuis la matrice tenue vérifiée à écart 0,0
  (audit §8.119).
- Matrice tenue : `GSE310252_matrix2log_20251117.txt.gz`, SHA-256
  `d902a680aa7b6e2e26d0f477e6c457263e11797421cc5ac6c700afb75f80159c`,
  supplément officiel GEO
  https://ftp.ncbi.nlm.nih.gov/geo/series/GSE310nnn/GSE310252/suppl/GSE310252_matrix2log_20251117.txt.gz
  (série : https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE310252).
  Series matrix tenue : `criblage_8109/GSE310252_series_matrix.txt.gz`,
  SHA-256 `aef313ecfa3b823ab2efa94f33e079e6637f4682dd7702eabc4e081f004cac25`.
- Builder stratifié : `nulls_lot_next/scripts/build_null_895_stratifie.py`,
  SHA-256 `d93eb2f69fe2bcdc492873ad20b8ae5864e66143c8c16e0f45b2155491e6aaf2`,
  `--control` et `--strata` obligatoires, fichier de strates séparé
  `step,strate`, gardes dont strate < 10 rejetée sans CSV écrit.
  Porte d'équivalence avant runs (même graine = même nul octet à
  octet) prévue si la porte des strates passe.

## 1. Porte des strates (gelée, appliquée avant tout nul)

Une strate est recevable si et seulement si, dans les données
tenues ou dans un fichier déposé officiel récupéré et haché avant
ce gel :

(a) **Extériorité** : étiquettes extérieures aux 12 flux analysés
    et au contrôle `step` — étiquettes déposées/publiées, pas
    calculées par nous à partir des flux ou d'un classifieur
    contenant des flux analysés (règle §8.106(a) ; précédent
    §8.106 phase A : PurIST non calculé par nous pour GSE313117).
(b) **Jointure** : étiquette par échantillon joinable aux 118
    lignes du CSV tenu, jointure vérifiée par reconstruction de
    l'ordre (écart 0 exigé sur les valeurs).
(c) **Minimum** : chaque strate ≥ 10 lignes, ≥ 2 strates. La
    variante minimum 7 (modèle §8.113) n'est recevable que pour
    des étiquettes déposées dont une strate compte 7–9 lignes ;
    elle serait nommée variante, jamais fusionnée au compte
    min-10. Sans étiquettes, la variante est sans objet.
(d) **Une seule strate par paire**, choisie avant tout run pour
    répondre à la question (sous-type d'abord, comme §8.106).

Si la porte échoue : **INUTILISABLE nommé**, 0 nul construit,
0 run, graines 12201–12400 intactes et réservées à une éventuelle
piste future si des étiquettes libres deviennent disponibles.
Non-substitutions interdites, nommées d'avance : étiquettes
calculées par nous (PurIST, Moffitt, ESTIMATE/pureté), pourcentages
agrégés convertis en étiquettes, blocs arbitraires d'ordre,
regroupement ou abaissement du minimum après lecture des tailles,
demande d'accès restreint (Hartwig) dans cette piste.

## 2. Lot prévu si la porte passe (non lancé si elle échoue)

200 nuls stratifiés, graines 12201–12400 ; builder 895, contrôle
`step`, fichier de strates séparé ; GitHub 180 (18 jobs × 10) +
ancre locale 20, ou tout local si plus simple — documenté avant
lancement ; YAML préparé exact le cas échéant, flux déjà tenu
vérifié bit à bit avant déclenchement. Extraction modèle
`extract_8106.py` + vérification indépendante à écart 0. Règle de
verdict §8.93 §4 inchangée, plancher 0,07 : SOLIDE-stratifié si
réel > p95 des nuls stratifiés ET ≥ 95 % des nuls stratifiés sous
le plancher (écart > 0,07) ; FRAGILE-stratifié si réel > médiane
sinon ; NON-stratifié sinon. MC rapporté, ne décide pas. Batterie
complète rapportée (29 estimateurs, Q1–Q6, 4 tests de bruit,
F1/F2 avant/après seuil, Δρ), verdicts en analyse.

## 3. Application de la porte (14 déc. 2026)

L'audit §8.119 (`audit_8119_strates.md`, `audit_8119_report.json`)
établit, avant tout nul et tout run :

- Aucune étiquette par échantillon dans les données tenues :
  `!Sample_characteristics_ch1` = 1 valeur distincte
  (`tissue: Pancreatic ductal adenocarcinoma`, 118/118) ; aucun
  fichier clinique déposé à GEO (supplément unique = matrice
  d'expression ; `!Sample_supplementary_file_1` = `NONE` 118/118).
- L'article source (Lansbergen et al., Int J Cancer 2026,
  doi:10.1002/ijc.70519) rapporte des pourcentages agrégés PurIST
  (39,0 % basal-like / 61,0 % classical sur 118), pas d'étiquettes
  par échantillon ; variables cliniques en accès restreint
  Hartwig sur demande — hors périmètre gelé.
- Les étiquettes calculées par nous sont des non-substitutions
  gelées : PurIST contient REG4 et CLDN18 (flux analysés),
  Moffitt contient REG4 et KRT20 (flux analysés).

**La porte échoue au critère (a)/(b) : aucune strate recevable.
Verdict de la piste : INUTILISABLE nommé.** Aucun nul construit,
aucun run lancé, graines 12201–12400 non consommées. Compte
stratifié inchangé : 6 SOLIDE-stratifié / 7 paires testées ;
GSE310252 reste SOLIDE ordinaire non testée en stratifié.
Registre ordinaire inchangé : 8 SOLIDES / 20 paires.

`tlogNext-pdac-phase2`, `universal-log-research` et Kaggle :
jamais touchés. Budget zéro. Aucun fichier de travail en /tmp.
Section autonome `section_8.119_gse310252_stratifie.md` +
`PROVENANCE_8119.md` dans `~/workspace/runs/pdac-v6/` ; fusion
FR+EN, PDF, poussée et Release par le parent.
