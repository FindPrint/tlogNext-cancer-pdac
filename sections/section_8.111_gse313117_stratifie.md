### 8.111 GSE313117 au nul stratifié PurIST — inutilisable, nommé : la strate Basal-like du même bras compte 7 lignes, sous le minimum gelé de 10 (5 décembre 2026)

Piste 1, go de Zackary le 5 déc. 2026 ; addendum gelé
`PROTOCOL_8111_gse313117_stratifie.md` (SHA-256
`f06856c520c286e9f9a6c3104c48eea916f27d0303b29ca9715eb59bf227cda2`,
5 déc. 2026 11h30 EST, après récupération du fichier clinique et
avant tout nul et tout run §8.111), modèle
`PROTOCOL_8106_nulls_stratifies.md` ; provenance
`PROVENANCE_8111.md`. Pipeline v6.2, SHA
`f07567c48a5625060c6c4dd7dbed3dd2df915b5c24c91ed6e8a4b735e5ec3abf`,
jamais modifié, aucun run lancé dans cette piste : la porte de
strate a échoué avant le lot. Formulation en analyse uniquement,
jamais en prédiction ; aucun jugement clinique.

## Verdict d'abord

**GSE313117 est inutilisable au nul stratifié PurIST du même bras,
et c'est nommé tel quel : aucun nul construit, aucun run lancé,
graines 11201–11400 non consommées.** Le fichier clinique déposé
officiel GEO a été récupéré et haché ; l'appariement aux 79 lignes
du CSV de flux est parfait (79/79, 0 doublon, 0 non apparié,
reconstruction de l'ordre exacte à écart 0,0) ; mais l'appel
PurIST du bras whole-transcriptome — le bras des flux — donne
**Classical 72 / Basal-like 7**, et 7 est sous le minimum gelé de
10 lignes par strate hérité du §8.106, que le builder applique
mécaniquement (rejet vérifié, aucun CSV écrit). Le minimum n'a pas
été abaissé après lecture des tailles, la colonne du bras exclu
n'a pas été substituée, aucune strate n'a été inventée ni
regroupée : ce serait forcer la paire, interdit par le protocole
§8.106 §1 (« jamais forcée ni regroupée après coup »).

Conséquence comptable, honnête : le compte stratifié reste
**5 SOLIDE-stratifié sur 6 paires testables** (§8.106, ICGC
FRAGILE-stratifié) ; GSE313117, 7e paire SOLIDE ordinaire, reste
**SOLIDE ordinaire non testé en stratifié**. Ni « 6/7 » ni « 5/7 »
ne peut être énoncé : la 7e paire n'a pas été testée, elle a été
déclarée inutilisable à la porte, chiffres à l'appui. Le SOLIDE
ordinaire §8.105 n'est ni confirmé ni renversé par cette piste —
il n'a pas été mis à l'épreuve du nul strict, faute d'une strate
recevable dans le fichier déposé.

## 8.111.1 — Question, méthode héritée, règle gelée

La question était celle du §8.106 pour la dernière paire : le
SOLIDE ordinaire de GSE313117 (réel maxsep 0,4261, médiane des 200
nuls ordinaires 0,2374, p95 0,3470, 193/200 = 96,5 % sous le
plancher 0,07, rang 201/201, §8.105) tient-il contre le nul qui
permute les lignes entières à l'intérieur des strates PurIST
seulement, contrôle `step` inchangé ? Le contrôle de la paire est
`step` (0..78, ordre KRAS ascendant, KRAS jamais un flux —
PROTOCOL_8102_gse313117.md §1-6, build_fluxes_8102_gse313117.py),
12 flux v4 dont MUCL3 (ex-DPCR1), n = 79.

Méthode héritée sans modification : builder
`build_null_895_stratifie.py` (SHA `d93eb2f6…`, `--control` et
`--strata` obligatoires, fichier de strates séparé), 200 nuls,
graines réservées 11201–11400, exécution locale prévue (pas de
navigateur dans cette piste), extraction modèle `extract_8106.py`
+ vérification indépendante à écart 0. Règle de verdict §8.93 §4
inchangée (SOLIDE-stratifié si réel > p95 stratifié ET ≥ 95 % des
nuls stratifiés sous le plancher ; FRAGILE- / NON-stratifié sinon
selon médiane et %), conditions de renversement et de porte
échouée écrites dans l'addendum avant tout résultat. Minimum de
strate hérité : **≥ 10 lignes par strate, ≥ 2 strates** — en
dessous, trop peu de permutations distinctes et trop de lignes
quasi fixes pour que le nul teste quoi que ce soit (§8.106 §1).

Strate retenue, gelée avant tout run : `PurIST_rnaseq`, l'appel
PurIST du même bras que les flux (whole-transcriptome). Les flux
sont ce bras depuis §8.102, le bras exome-capture Tempus étant
exclu dès l'origine (seconde mesure des mêmes tumeurs). Préserver
la structure des lignes analysées, c'est stratifier sur l'appel de
la même mesure. La correction de Zackary du 21 nov. 2026 est
appliquée : le contrôle `step` n'est jamais un flux analysé, les
strates ne sont jamais des flux et le pipeline ne les voit pas ;
verdicts en analyse, jamais en prédiction.

## 8.111.2 — Le fichier clinique récupéré et l'appariement

Fichier déposé officiel GEO récupéré le 5 déc. 2026 :
`data/GSE313117_deidentified_clinical_data_final.csv.gz`, 1 801
octets, SHA-256
`1c064fb4edff26b7e84643bdc77764b195d6fae08c6903442e445f1b721193f4`,
URL
`https://ftp.ncbi.nlm.nih.gov/geo/series/GSE313nnn/GSE313117/suppl/GSE313117_deidentified_clinical_data_final.csv.gz`
(série GSE313117, « Cross-platform comparison of gene
expression-based cancer molecular subtyping reveals discrepancies
with exome capture methods », soumise 10 déc. 2025, publique
15 déc. 2025 ; contributeurs Jen Jen Yeh et Jaewon Lee, contact
University of North Carolina at Chapel Hill ; PMID 41422185, Lee
et coll., NPJ Precision Oncology, 20 déc. 2025, DOI
10.1038/s41698-025-01228-6 ; plateformes GPL18573 / GPL24676 ;
essai PANCREAS NCT04683315). Le listing FTP du dossier suppl/
montre exactement 3 fichiers déposés : le clinique, le TPM
exome-capture et le TPM whole-transcriptome — aucun autre fichier
clinique n'existe au dépôt.

Contenu exact : 79 lignes × 15 colonnes — `subject`,
`rnaseq_name`, `tempus_name`, `PurIST_rnaseq`,
`PurIST.prob_rnaseq`, `PurIST_tempus`, `PurIST.prob_tempus`,
`Time.to.os`, `Time.to.pfs`, `OS.code`, `PFS.code`, `NAT.FFX`,
`NAT.5FU`, `NAT.GnP`, `NAT.Gem`. Nature des lignes : un patient
PDAC par ligne, identifiants dépersonnalisés ; les appels PurIST
sont des classifications publiées par les auteurs (mots produits
par leur classifieur d'expression), pas des mesures
instrumentales nouvelles ; OS/PFS sont des issues (jamais des
strates) ; les 4 colonnes NAT.* sont constantes (`Yes` 79/79).

Appariement (`build_strates_8111.py`, SHA
`6828f9b3641de62c496f853ffd05b952aebf89dbb35797824ad9047efdafde65`) :
l'ordre des 79 lignes du CSV de flux tenu
(`pdac_8102_gse313117_fluxes.csv`, SHA `6b83243f…`) est reconstruit
depuis le TPM tenu (SHA `28c946c4…`, cas complets KRAS + 12 flux,
KRAS ascendant) et vérifié valeur par valeur : **écart maximal
0,0 exact**. Chaque `rnaseq_<patient>` joint exactement une ligne
clinique : **79/79 appariés, 0 doublon, 0 non apparié** dans les
deux sens. Le fichier de strates candidat
`strates_8111_gse313117_purist_rnaseq.csv` (SHA
`3bfe476d353b71ec9d92f8f8593d91a03c9a9a43e50ccc7bf2cb331d772bdbe8`)
et le rapport `strates_8111_report.json` (SHA
`cda7a337192bb7f510bb2b2787238cd672e3c0f3e650f44a010b8b456bd07941`)
consignent l'appariement ligne par ligne. Aucun cas non apparié,
donc aucune décision de regroupement n'a eu à s'appliquer ; la
décision gelée (arrêt nommé, ni regroupement ni imputation) reste
écrite dans l'addendum §1-3.

## 8.111.3 — La porte : 72 / 7, échec prouvé

Tailles `PurIST_rnaseq` dans l'ordre du CSV de flux :
**Classical 72, Basal-like 7** (steps Basal-like : 10, 32, 43, 49,
59, 66, 76). La strate Basal-like compte 7 lignes, sous le minimum
gelé de 10. Preuve mécanique, pas seulement arithmétique : le
builder gelé, appelé avec `--control step`, le fichier de strates
candidat et la graine 11201, rejette avec
`ValueError: strates sous le minimum 10 du protocole §8.106 :
{'Basal-like': 7} (tailles : {'Classical': 72, 'Basal-like': 7})`,
code de sortie 1, **aucun CSV de nul écrit**. Le script de strates
sort en code 2 avec le même verdict de porte. Aucune graine n'est
consommée par un run : le rejet a lieu avant toute permutation.

Pourquoi ne pas contourner, point par point, comme écrit avant
résultats dans l'addendum §1 et §3 :

- **Colonne `PurIST_tempus` (Classical 57 / Basal-like 22)** :
  elle passerait le minimum, mais c'est l'appel du bras
  exome-capture exclu dès §8.102, et l'article même de la série
  montre que ce bras sur-appelle Basal-like (accord 81 % entre
  bras ; ici 15 patients Classical en whole-transcriptome appelés
  Basal-like en Tempus, 0 dans l'autre sens — tableau croisé
  57/15/0/7, accord 64/79 = 81,0 %, conforme au résumé GEO).
  Stratifier les flux whole-transcriptome sur l'étiquette de
  l'autre plateforme, choisie après avoir vu que 72/7 échoue et
  57/22 passe, serait un choix de strate après coup pour passer
  une porte — exactement ce que le §8.106 interdit.
- **Minimum abaissé à 7** : changer la porte après lecture des
  tailles, pour cette seule paire, détruirait la comparabilité du
  lot stratifié (6 paires jugées au minimum 10) et serait une
  substitution après coup.
- **Probabilités PurIST seuillées** (`PurIST.prob_rnaseq`) :
  tout découpage en classes serait inventé ici ; les appels
  déposés sont binaires, sans classe intermédiaire.
- **Survie ou NAT comme strate** : OS/PFS sont des issues, pas
  une structure à préserver ; NAT.* sont constantes. Aucune autre
  colonne déposée n'est une strate recevable, et aucun autre
  fichier clinique n'est déposé (3 suppléments, listés §8.111.2).

Donc : **inutilisable, nommé** — la strate PurIST du même bras
existe et s'apparie parfaitement, mais elle est trop déséquilibrée
pour le nul stratifié tel que gelé. C'est un fait sur la cohorte
déposée (7 tumeurs Basal-like sur 79 en whole-transcriptome), pas
un échec d'appariement ni un verdict sur le signal.

## 8.111.4 — Ce qui reste debout : le SOLIDE ordinaire, non testé en stratifié

Aucun chiffre stratifié n'existe pour GSE313117 ; rien n'est
rapporté à la place. À côté, inchangé, le verdict ordinaire
§8.105 (200 nuls ordinaires, table `nulls_8105_gse313117_table.csv`,
SHA `f91b76f7687fd450fad705948e3a73b1cbd25f11844b6e5a0df225968e735baa`,
re-dérivé ici à l'identique) : réel maxsep 0,4261, médiane des
nuls 0,2374, p95 0,3470, min 0,0888, max 0,4151, écart contre
médiane +0,1887, contre p95 +0,0791, **193/200 = 96,5 % sous le
plancher**, rang 201/201 — SOLIDE ordinaire. MC secondaire,
jamais seul : réel 0,3637, médiane des nuls ordinaires 0,3363,
p95 0,3965, 20/200 nuls au-dessus du réel — le MC ne sépare pas,
comme sur les autres paires PDAC ; aucun MC stratifié n'existe.

Lecture : cette piste ne confirme ni ne renverse ce SOLIDE. La
question « l'association ordre↔sous-type suffit-elle à produire
l'écart ? » reste ouverte pour GSE313117, et le résumé exécutif
doit continuer de la porter comme **non testée en stratifié**,
avec la raison chiffrée (72/7) plutôt que « fichier non tenu » :
le fichier est maintenant tenu, haché et apparié ; c'est la
strate qui est trop petite. Le compte stratifié du projet reste
5/6 testées (ICGC FRAGILE-stratifié, PARP à la limite exacte).

## 8.111.5 — Suites possibles, décisions du parent (aucune prise ici)

Trois variantes pourraient rendre la paire testable, chacune =
nouveau protocole gelé avec go explicite de Zackary, aucune
substituée dans cette piste : (a) strate `PurIST_tempus` assumée
comme étiquette externe au bras analysé, en nommant qu'elle vient
de la plateforme exclue et sur-appelle Basal-like ; (b) minimum de
strate abaissé (p. ex. 7) pour tout le lot ou cette paire, en
assumant la perte de comparabilité et le nul plus proche du réel
pour les 7 lignes ; (c) autre structure préservée déposée ou
tenue (pureté, lot, plateforme par échantillon — rien de tel
n'est dans le fichier clinique déposé). Les graines 11201–11400
restent réservées et intactes pour une telle suite.

## 8.111.6 — Limites et dettes

- La paire la plus déséquilibrée en sous-type du lot SOLIDE ne
  peut pas être testée au nul strict gelé : le compte stratifié
  portera sur 6 paires tant qu'aucune variante n'est gelée.
- PurIST est un classifieur d'expression publié appliqué par les
  auteurs à la même mesure que les flux : même faisable, la
  strate partagerait de l'information avec les flux — structure
  préservée nommée, comme au §8.106.
- Aucune pureté, aucun stade, aucun lot par échantillon dans le
  fichier clinique déposé ; fichiers bruts RNA-seq non déposés
  (données personnelles identifiables, déclaration des auteurs).
- Aucun run, donc aucun temps de lot à rapporter ; l'estimation
  §8.105 (bloc de 10 runs fast ≈ 26 min en séquentiel local)
  reste la référence si une variante est gelée.

## 8.111.7 — Provenance

Addendum gelé `PROTOCOL_8111_gse313117_stratifie.md` (SHA
`f06856c5…`, 5 déc. 2026 11h30 EST, avant tout nul et tout run).
Fichier clinique `data/GSE313117_deidentified_clinical_data_final.csv.gz`
(SHA `1c064fb4…`, 1 801 octets, URL FTP GEO ci-dessus, récupéré
5 déc. 2026). TPM tenu (SHA `28c946c4…`), CSV de flux tenu (SHA
`6b83243f…`), builder stratifié (SHA `d93eb2f6…`, rejet mécanique
vérifié), pipeline v6.2 (SHA `f07567c4…`, jamais modifié, aucun
run). Script `build_strates_8111.py` (SHA `6828f9b3…`, sortie
code 2 à la porte), strates candidates (SHA `3bfe476d…`), rapport
(SHA `cda7a337…`). Ordinaire tenu §8.105 (table SHA `f91b76f7…`).
Détail complet : `PROVENANCE_8111.md`. Fusion FR+EN, PDF, poussée
et Release par le parent après ce rapport. Dépôts
`tlogNext-pdac-phase2`, `universal-log-research` et Kaggle jamais
touchés ; budget zéro ; aucun fichier de travail en /tmp.

— Fin de la §8.111. —
