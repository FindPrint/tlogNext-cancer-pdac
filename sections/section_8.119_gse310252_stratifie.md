### 8.119 GSE310252 au nul stratifié — inutilisable, nommé : aucune étiquette par échantillon n'existe dans les données tenues ni dans le dépôt GEO (14 décembre 2026)

Piste 1 du lot §8.119–§8.121, go de Zackary le 14 déc. 2026
18h51 (« Fait tout cela ») ; protocole gelé
`PROTOCOL_8119_gse310252_stratifie.md` (SHA-256
`fb2223d6610bdbb8211a589a71d4107450478196fdf56bf298b5408d36db609e`,
14 déc. 2026 ~18h55 EST, avant tout nul et tout run), audit
`audit_8119_strates.md` (SHA `3973f726…`) et rapport machine
`audit_8119_report.json` (SHA `070a1b2b…`) ; provenance
`PROVENANCE_8119.md`. Pipeline v6.2, SHA
`f07567c48a5625060c6c4dd7dbed3dd2df915b5c24c91ed6e8a4b735e5ec3abf`,
jamais modifié, aucun run lancé dans cette piste : la porte des
strates a échoué avant le lot. Formulation en analyse uniquement,
jamais en prédiction ; aucun jugement clinique.

## Verdict d'abord

**GSE310252 est inutilisable au nul stratifié en l'état tenu, et
c'est nommé tel quel : aucun nul construit, aucun run lancé,
graines 12201–12400 non consommées.** En langage simple : pour
tester si le signal de cette cohorte survit quand on mélange les
tumeurs seulement à l'intérieur de groupes connus (par exemple
sous-type classical contre basal-like), il faut une étiquette de
groupe pour chacune des 118 tumeurs. Cette étiquette n'existe
nulle part dans les données libres : le dépôt GEO ne contient que
la matrice d'expression, la seule caractéristique déposée par
échantillon est « tissu : adénocarcinome ductal pancréatique »,
identique pour 118 tumeurs sur 118. Sans étiquettes, il n'y a
rien à préserver dans le mélange — le test ne peut pas être fait,
et nous ne l'avons pas forcé.

Conséquence comptable, honnête : le compte stratifié reste
**6 SOLIDE-stratifié sur 7 paires testées** (§8.106 + §8.113,
chaque variante) ; GSE310252, 8e paire SOLIDE ordinaire, reste
**SOLIDE ordinaire non testée en stratifié**. Ni « 7/8 » ni
« 6/8 » ne peut être énoncé comme résultat de test : la 8e paire
n'a pas été testée, elle a été déclarée inutilisable à la porte,
chiffres à l'appui. Le registre ordinaire reste **8 SOLIDES / 20
paires** (§8.118), inchangé. Le SOLIDE ordinaire §8.110 n'est ni
confirmé ni renversé par cette piste — il n'a pas été mis à
l'épreuve du nul strict, faute d'étiquettes déposées.

## Guide de lecture et termes

- **Nul stratifié** : un mélange de contrôle plus strict que le
  nul ordinaire. Au lieu de permuter les 118 lignes de tumeurs
  librement, on permute seulement à l'intérieur de chaque groupe
  (strate) connu — par exemple à l'intérieur des tumeurs
  classical et à l'intérieur des basal-like séparément. La
  structure de groupe est ainsi préservée ; si le signal réel
  dépasse encore ces mélanges, il ne s'explique pas par la seule
  composition en groupes.
- **Strate** : un groupe d'échantillons défini par une étiquette
  extérieure aux mesures analysées (sous-type publié, stade…).
  Règle gelée depuis §8.106 : chaque strate compte au moins 10
  lignes, au moins 2 strates, étiquettes déposées ou publiées —
  jamais calculées par nous à partir des flux analysés.
- **Porte** : le contrôle fait avant tout calcul. Si les
  étiquettes recevables n'existent pas, la piste s'arrête là,
  verdict INUTILISABLE nommé, graines intactes. C'est ce qui
  s'est produit ici, comme au §8.111 pour GSE313117 (là, une
  strate comptait 7 lignes ; ici, il n'y a aucune étiquette).
- **SOLIDE / FRAGILE / NON** : verdicts du registre ordinaire
  (§8.93 §4, plancher 0,07). Cette piste ne re-juge pas le
  verdict ordinaire ; elle teste seulement la survie au nul
  strict, quand le test est possible.

## 8.119.1 — Question, méthode héritée, règle gelée

La question était celle du §8.106 pour la dernière paire SOLIDE :
le SOLIDE ordinaire de GSE310252 (réel maxsep 0,4090, p95 des 200
nuls ordinaires 0,3050, 195/200 = 97,5 % sous le plancher 0,07,
rang 200/201, §8.110) tient-il contre le nul qui permute les
lignes entières à l'intérieur de strates déposées seulement,
contrôle `step` inchangé ? Le contrôle de la paire est `step`
(0..117, ordre KRAS ascendant, KRAS jamais un flux —
PROTOCOL_8109_gse310252.md), 12 flux v4 dont MUCL3 (ex-DPCR1),
n = 118 tumeurs réséquées (Dutch Pancreas Parel, Amsterdam UMC).

Méthode héritée sans modification : builder
`build_null_895_stratifie.py` (SHA `d93eb2f6…`, `--control` et
`--strata` obligatoires, fichier de strates séparé), 200 nuls
stratifiés prévus, graines 12201–12400, règle de verdict §8.93 §4
inchangée (SOLIDE-stratifié si réel > p95 stratifié ET ≥ 95 %
des nuls stratifiés sous le plancher ; FRAGILE- / NON-stratifié
sinon selon médiane et %). Lecture registre gelée d'avance :
porte passée → compte 7/8 ou 6/8 selon le verdict ; porte
échouée → INUTILISABLE nommé, compte inchangé 6/7 testées.

Porte des strates, gelée avant tout nul (protocole §1) : (a)
étiquettes extérieures aux 12 flux analysés et au contrôle,
déposées ou publiées, pas calculées par nous ; (b) jointure aux
118 lignes vérifiée par reconstruction ; (c) chaque strate
≥ 10 lignes, ≥ 2 strates (variante min-7 recevable seulement
pour des étiquettes déposées avec une strate de 7–9 lignes) ;
(d) une seule strate par paire, choisie avant tout run.

## 8.119.2 — Ce que l'audit a mesuré

Audit machine `audit_8119_strates.py` (SHA `aafb9f31…`), exécuté
14 déc. 2026 ~18h53 EST, avant le gel ; rapport
`audit_8119_report.json` (SHA `070a1b2b…`) ; audit écrit
`audit_8119_strates.md` (SHA `3973f726…`).

**Données tenues, vérifiées.** Matrice d'expression déposée
`GSE310252_matrix2log_20251117.txt.gz` (SHA `d902a680…`, log2, TPM
isofox corrigés RIN, Ensembl GRCh37 v75) : 118 colonnes, égales
aux 118 titres de la series matrix tenue (SHA `aef313ec…`), même
ordre. Reconstruction de l'ordre KRAS ascendant depuis la
matrice tenue, valeurs des 12 flux comparées au CSV tenu
`pdac_8109_gse310252_fluxes.csv` (SHA `32e87453…`, 118 × 13) :
**écart maximal 0,0** — la jointure ligne par ligne serait
exacte si des étiquettes existaient. Ce que ça veut dire : le
blocage n'est pas technique, il est dans les données déposées.
Ce que ça ne veut pas dire : que des étiquettes existent quelque
part dans nos fichiers — l'audit a lu toutes les lignes
d'échantillons.

**Caractéristiques déposées : aucune strate.** Sur les 118
échantillons : `!Sample_characteristics_ch1` compte **1 valeur
distincte sur 118** (`tissue: Pancreatic ductal
adenocarcinoma`) ; `!Sample_source_name_ch1` de même ; toutes
les autres lignes d'échantillon sont constantes (plateforme
GPL24676, Illumina NovaSeq 6000, protocole…), sauf les
identifiants (GSM, titres fr23588343…, noms de librairie) :
118 valeurs distinctes, une par échantillon — une « strate » de
taille 1 partout permuterait chaque ligne avec elle-même, ce qui
ne teste rien. `!Series_supplementary_file` ne liste qu'un seul
fichier, la matrice d'expression ; `!Sample_supplementary_file_1`
= `NONE` pour 118/118. **Aucun fichier clinique déposé à GEO**
pour cette série — contrairement à GSE313117 (§8.111), où le
fichier clinique PurIST déposé existait.

**Ce que l'article rapporte.** L'article source (Lansbergen et
al., Int J Cancer 2026, 159(5):1322–1336,
doi:10.1002/ijc.70519 ; PMID 42041032) a classifié les 118
tumeurs séquencées avec PurIST et rapporte des pourcentages
agrégés : **39,0 % basal-like / 61,0 % classical** sur 118.
Aucune étiquette par échantillon n'est publiée : les tables
supplémentaires (S1–S7) sont des signatures, des régressions de
Cox et des statistiques de qualité ; la Figure S2 donne des
scores ESTIMATE agrégés par sous-type. La déclaration de
disponibilité des données énonce que les données brutes **et les
variables cliniques** sont en accès restreint à la Hartwig
Medical Foundation, sur demande d'accès (Data Access Request) —
les variables collectées existent (stade UICC 8e édition,
traitement néoadjuvant chez 25,6 % des patients, statut R,
survie) mais ne sont pas des données libres déposées. Ce que ça
veut dire : les groupes existent chez les auteurs, pas dans le
domaine libre. Ce que ça ne veut pas dire : que nous pouvons
deviner l'étiquette de chaque tumeur — assigner 46 basal-like et
72 classical par ordre ou par rang serait inventer des données,
interdit.

## 8.119.3 — Non-substitutions nommées

Chaque voie de remplacement a été examinée et écartée, avec sa
raison, avant le gel :

1. **PurIST calculé par nous** depuis la matrice tenue (8 paires
   publiées, Rashid et al. 2020, doi:10.1158/1078-0432.CCR-19-1467).
   Écarté pour deux raisons indépendantes : les paires
   GPR87/**REG4** et PTGES/**CLDN18** contiennent REG4 et CLDN18,
   deux des 12 flux analysés — la strate ne serait pas
   extérieure aux flux (règle §8.106(a)) ; et ce seraient des
   étiquettes calculées par nous, alors que le précédent du
   projet est de ne pas calculer PurIST nous-mêmes : au §8.106,
   GSE313117 a été déclarée inutilisable en phase A plutôt que de
   calculer PurIST à partir du TPM tenu, et les étiquettes n'ont
   été utilisées qu'après récupération du fichier déposé
   (§8.111).
2. **Moffitt calculé par nous** (signature 50 gènes, Moffitt et
   al. 2015, doi:10.1038/ng.3398). Écarté, mêmes raisons : la
   signature classical publiée contient **REG4** et **KRT20**,
   deux flux analysés (liste vérifiée le 14 déc. 2026,
   https://raw.githubusercontent.com/lazzaralab/Brown-et-al_PDAC-hypoxia-EMT/main/Bulk%20omics%20analyses/TCGA%20analysis/Moffitt_PDAC_signature.txt).
   Au §8.106, les étiquettes Moffitt TCGA venaient du sampInfo
   publié (Raphael et al. 2017 via pdacR), « pas calculé ici ».
3. **Pourcentages agrégés de l'article** (39,0 % / 61,0 %) :
   écartés — ce ne sont pas des étiquettes par échantillon, rien
   à joindre aux 118 lignes.
4. **Pureté / ESTIMATE calculée par nous** : écartée — strate
   dérivée calculée par nous, seuil de classes à choisir ; le
   §8.106 a explicitement renvoyé la pureté à un autre lot, autre
   protocole. Les scores ESTIMATE des auteurs ne sont pas
   déposés par échantillon non plus.
5. **Blocs arbitraires de l'ordre tenu** (déciles de `step`,
   ordre des identifiants) : écartés — aucune structure réelle
   documentée, contrairement aux blocs temporels HP35 du §8.106
   justifiés par la fenêtre RMSF. Un nul « stratifié » sur des
   blocs arbitraires ne testerait rien.
6. **Variante minimum 7** (modèle §8.113) : sans objet — il n'y a
   aucune étiquette à compter ; la porte échoue avant tout
   comptage de tailles.
7. **Demande d'accès Hartwig** : hors périmètre gelé (budget
   zéro, données libres). Voie nommée pour une décision future
   de Zackary ; si des étiquettes libres deviennent disponibles,
   un addendum gelé avant tout run pourra tester la paire avec
   les graines réservées 12201–12400.

## 8.119.4 — Verdict et lecture du registre

**INUTILISABLE au nul stratifié en l'état tenu.** 0 strate
recevable sur les critères gelés (a) et (b) ; 0 nul construit ;
0 run ; graines 12201–12400 intactes. Le builder n'a pas été
lancé : il n'y a aucun fichier de strates à lui donner, et en
fabriquer un violerait la porte.

Lecture du registre, telle que gelée : compte stratifié
inchangé, **6 SOLIDE-stratifié / 7 paires testées** ; GSE310252
reste **SOLIDE ordinaire non testée en stratifié**, nommée
inutilisable à la porte. Registre ordinaire inchangé :
**8 SOLIDES / 20 paires**. Ce que ce verdict veut dire : le test
strict n'a pas pu être fait sur cette cohorte avec les données
libres déposées. Ce qu'il ne veut pas dire : ni que le signal de
GSE310252 s'explique par la composition en sous-types, ni qu'il
y survit — la question reste ouverte pour cette paire, et le
compte « 6/7 » doit toujours être lu avec sa 8e paire manquante
nommée. Aucun remède démontré ; les résultats cliniques positifs
du livre blanc viennent de la littérature, pas du pipeline.

## 8.119.5 — Limites

- Le verdict dépend de l'état des dépôts au 14 déc. 2026 : si les
  auteurs déposent un fichier clinique à GEO, la piste devient
  faisable sans changer la méthode (jointure déjà démontrée
  exacte, écart 0,0).
- L'accès Hartwig sur demande pourrait fournir les étiquettes,
  mais c'est une démarche d'accès restreint, hors du cadre
  données libres du projet ; décision de Zackary, pas prise ici.
- Les pourcentages agrégés de l'article (39,0 % / 61,0 %)
  suggèrent des strates d'environ 46 et 72 lignes, au-dessus du
  minimum de 10 : le blocage est l'absence d'étiquettes par
  échantillon, pas la taille des groupes. Ces effectifs sont
  cités comme contexte de l'article, jamais comme étiquettes.
- La variante min-7 du §8.113 ne change rien ici : sans
  étiquettes, il n'y a pas de taille de strate à comparer à un
  minimum, quel qu'il soit.

## 8.119.6 — Provenance

Protocole gelé `PROTOCOL_8119_gse310252_stratifie.md` (SHA
`fb2223d6…`, 14 déc. 2026 ~18h55 EST, avant tout nul et tout
run). Audit `audit_8119_strates.md` (SHA `3973f726…`), script
`audit_8119_strates.py` (SHA `aafb9f31…`), rapport machine
`audit_8119_report.json` (SHA `070a1b2b…`). Matrice tenue
`GSE310252_matrix2log_20251117.txt.gz` (SHA `d902a680…`,
https://ftp.ncbi.nlm.nih.gov/geo/series/GSE310nnn/GSE310252/suppl/GSE310252_matrix2log_20251117.txt.gz),
series matrix tenue (SHA `aef313ec…`), CSV de flux tenu (SHA
`32e87453…`), builder stratifié (SHA `d93eb2f6…`, non lancé),
pipeline v6.2 (SHA `f07567c4…`, jamais modifié, aucun run).
Ordinaire tenu §8.110 (réel 0,4090, 195/200). Article source :
Lansbergen et al., Int J Cancer 2026, doi:10.1002/ijc.70519
(PMID 42041032), texte lu via le portail EUR
https://pure.eur.nl/ws/files/252901889/Transcriptome-Based_Classification_of_Resected_Pancreatic_Ductal_Adenocarcinoma_Enhances_Prognostic_Modelling_Accuracy_of_Overall_Survival_Following_Adjuvant_Treatment.pdf
— pourcentages agrégés et déclaration de disponibilité des
données cités, aucune étiquette par échantillon reprise (il n'y
en a pas). Détail complet : `PROVENANCE_8119.md`. Fusion FR+EN,
PDF, poussée et Release par le parent après ce rapport. Dépôts
`tlogNext-pdac-phase2`, `universal-log-research` et Kaggle jamais
touchés ; budget zéro ; aucun fichier de travail en /tmp.

— Fin de la §8.119. —
