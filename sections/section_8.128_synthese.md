### 8.128 Synthèse d'ensemble — ce qu'on sait, ce qu'on ne sait pas, ce qui trancherait (22 décembre 2026)

*Choix de Zackary, 22 décembre 2026, 06h09 : « Une synthèse d'ensemble
(§8.128) qui dit en quelques pages ce qu'on sait, ce qu'on ne sait pas,
et ce qui trancherait — pour que n'importe quel humain comprenne le
projet sans lire 2 168 pages. » Cette section ne contient aucun run
nouveau : c'est une relecture. Chaque nombre renvoie à sa section
source ; en cas de divergence entre cette synthèse et une section
source, la section source fait foi.*

*Mise à jour le 22 décembre 2026, après le verdict §8.129 et avant
publication (choix de Zackary : publier §8.128 et §8.129 ensemble).
La version initiale de cette synthèse, rédigée le matin même, disait
GDC_ORGANOID « en cours d'étude » ; le verdict §8.129 est tombé le
même jour (2 010 runs, extraction vérifiée à écart 0). Les passages
modifiés par cette mise à jour sont : le verdict d'ensemble, « Ce
qu'on sait », le paragraphe GDC de « Ce qu'on ne sait pas », la ligne
GDC_ORGANOID du tableau des 21 paires (colonne « Autres loupes »
ajoutée), le point 1 de « Ce qui trancherait », la provenance et les
limites. Aucun autre chiffre n'a été changé.*

## Guide de lecture

Si vous ne lisez que cinq minutes, lisez « La question » et « Le
verdict d'ensemble ». Si vous avez vingt minutes, ajoutez « Ce qu'on
sait » et « Ce qu'on ne sait pas ». La table des 21 paires est la
carte complète des verdicts ; chaque ligne renvoie aux sections qui
l'ont produite. Les mots techniques sont définis dans le glossaire,
juste après la question. Rien ici n'est un avis médical : ce projet
mesure des structures dans des données publiques, il ne recommande
aucun traitement à personne.

## La question

Le 15 novembre 2026, Zackary a donné le mandat : « Continue jusqu'à
ce que tu trouves un remède » contre le cancer du pancréas (PDAC).
Le cadre honnête, tenu depuis le premier jour : un « remède » veut
dire un médicament ou une combinaison appuyé par des preuves
mesurées, jamais une promesse de guérison ; chaque verdict, y compris
les « non », est publié (résumé exécutif). L'outil est un pipeline
d'analyse appelé UNIVERSAL_LOG, version de travail v6.2, construit
sans connaître la science du domaine : les connaissances médicales y
entrent comme des hypothèses à tester, jamais comme des vérités
imposées.

L'instrument, en langage simple : on prend une cohorte de patients,
on les range du plus faible au plus fort selon un gène (par exemple
KRAS), puis on regarde les autres gènes le long de ce rangement et on
cherche un « pas » — un endroit où plusieurs gènes changent de niveau
en même temps, comme une marche d'escalier. Ensuite, et c'est le cœur
de la méthode, on refait exactement le même calcul 200 fois en
mélangeant les patients au hasard. Si le pas réel dépasse presque
tous les pas des mélanges, la structure est réelle ; sinon, c'était
du bruit. Le gène qui sert au rangement s'appelle la « loupe » (ou
colonne de contrôle) ; changer de loupe, c'est poser une autre
question aux mêmes données. Le pipeline est aveugle : il ne voit ni
la réponse au traitement ni aucune vérité terrain pendant le calcul ;
les comparaisons se font après, sans retour dans les paramètres.

## Glossaire court

- **Flux** : une colonne de mesures, le plus souvent l'expression
  d'un gène chez chaque patient.
- **Loupe / contrôle** : le flux selon lequel on range les patients.
  Un flux en loupe n'est jamais parmi les flux analysés.
- **Nul** : le même calcul après mélange aléatoire des lignes. 200
  nuls par verdict, sauf mention contraire.
- **maxsep** : le score principal affiché, la séparation maximale
  entre avant et après le pas. C'est une convention d'affichage,
  pas un verdict à lui seul ; MC (Monte-Carlo) est calculé aussi et
  ne décide jamais seul.
- **Plancher 0,07** : l'écart minimal exigé entre le réel et un nul
  pour compter ce nul comme battu.
- **SOLIDE / FRAGILE / NON** : la règle de jugement gelée (§8.93 §4).
  SOLIDE si le réel dépasse le 95e percentile des nuls ET au moins
  95 % des nuls sont battus de plus de 0,07 ; FRAGILE si le réel
  dépasse la médiane sans atteindre ce niveau ; NON sinon.
- **Nul stratifié** : un mélange plus dur, qui ne mélange qu'à
  l'intérieur de chaque sous-type de tumeur. Il demande : la
  structure survit-elle quand on garde la composition en sous-types ?
- **Registre** : le compte officiel des paires jugées sous la loupe
  KRAS à 200 nuls. Les rotations sous d'autres loupes ne changent
  jamais le registre ; elles disent sous quelle loupe la structure
  se voit.
- **Multiplicité des loupes** : quand on essaie plusieurs loupes sur
  la même cohorte, la meilleure des loupes n'a pas le même poids
  qu'une loupe annoncée d'avance. Un SOLIDE trouvé parmi 12 loupes
  (§8.129) est un résultat descriptif, pas une confirmation au même
  niveau qu'un SOLIDE pré-annoncé sur une seule loupe.

## Le verdict d'ensemble

Après les sections §8.1 à §8.127 et la section §8.129 (cette
synthèse, §8.128, ne contient aucun run), **aucun remède n'a été
démontré par le pipeline**, et le seuil du pipeline **ne prédit pas
la réponse au traitement** (§8.112). Ce qui a été démontré, c'est
autre chose, et c'est solide : les tumeurs du pancréas portent une
structure d'ordre réelle, mesurable, qui se voit sous certaines
loupes et pas sous d'autres. Sous la loupe KRAS, **8 paires sur 21
sont SOLIDES** à 200 nuls — c'est le registre, et il n'a pas bougé.
Sous les loupes CLDN18 et REG4, presque toutes les paires montrent
la structure, y compris 6 des 7 paires NON sous KRAS (§8.125,
§8.127). La septième, GDC_ORGANOID (des organoïdes sans
micro-environnement tumoral), NON sous KRAS, CLDN18 et REG4, a
basculé elle aussi sous une autre loupe : rangée par MUC17, elle
est SOLIDE (réel 0,3474, rang 201/201, 194/200 nuls sous le
plancher), avec MUCL3 et MUC16 FRAGILES et 7 autres loupes NON —
bilan des 12 loupes : 1 SOLIDE / 2 FRAGILE / 9 NON (§8.129). Il ne
reste donc aucune paire NON sous toutes les loupes testées ; la
question devient quelle loupe porte le pas, cohorte par cohorte.
C'est une analyse de structure, jamais une prédiction de réponse
au traitement. Les avancées cliniques réelles de l'année —
daraxonrasib approuvé, combinaison
vopimetostat en essai — viennent de la littérature, pas de nous ;
notre contribution est de les avoir retrouvées, mesurées et mises en
contexte, jamais prédites.

## Ce qu'on sait (mesuré, répété)

**La structure existe et dépend de la loupe.** C'est le résultat
central des dernières semaines. Sur les 6 paires NON sous KRAS
testées en rotation, 5 deviennent SOLIDE sous CLDN18 et sous REG4
(10 SOLIDE / 2 NON sur 12 rotations, §8.125) ; la 21e paire,
CPTAC-3, NON sous KRAS (réel 0,1832, rang 117/201, §8.126), devient
SOLIDE sous les deux loupes (0,3225 et 0,3507, rangs 201/201,
§8.127). Et la dernière résistante, GDC_ORGANOID, NON sous les
trois premières loupes, devient SOLIDE sous MUC17 (réel 0,3474,
rang 201/201, 194/200), FRAGILE sous MUCL3 (rang 200/201, 181/200,
à 9 nuls du seuil SOLIDE) et sous MUC16 (rang 191/201, 144/200),
NON sous les 7 autres loupes restantes : 1 SOLIDE / 2 FRAGILE /
9 NON sur 12 loupes (§8.129). Les sept paires NON sous KRAS
montrent donc toutes un pas sous au moins une autre loupe. À
l'inverse, sur les paires déjà SOLIDES, CLDN18 est SOLIDE
sur les 5 cohortes indépendantes et REG4 aussi, 5/5 (§8.123) ; sur
les paires FRAGILES, CLDN18 est le seul contrôle SOLIDE sur les
deux (§8.122). Lecture gelée avant les runs : un NON sous KRAS était
souvent une propriété de la loupe KRAS, pas une absence de structure.

**La structure survit au test le plus dur.** Au nul stratifié par
sous-type, 6 des 7 paires SOLIDES testables restent
SOLIDE-stratifié sous chaque variante (§8.106, §8.113) ; seule ICGC
tombe FRAGILE-stratifié sous KRAS (177/200, §8.106) — et sous
CLDN18, ICGC redevient SOLIDE-stratifié (200/200), comme TCGA et
GSE313117 : 3 SOLIDE-stratifié / 3 (§8.124). La structure sous ordre
CLDN18 existe donc au-delà de la composition en sous-types.

**Trois blocs de gènes reviennent partout** : un bloc estomac/mucus
(PGC, REG4, CLDN18, MUC17, DPCR1, CEACAM5), un bloc immunitaire et un
bloc de réparation de l'ADN — présents dans le réel, jamais dans les
nuls, confirmés sur 3 cohortes et le cœur sur une 4e (§8.32, §8.58,
§8.66). C'est ce bloc mucus qui explique pourquoi les loupes CLDN18
et REG4 voient le pas : ranger par un membre du bloc fait apparaître
le pas du bloc. Le basculement GDC va dans le même sens : MUC17, la
loupe SOLIDE, et MUCL3 (ex-DPCR1), la loupe FRAGILE juste derrière,
sont deux membres de ce même bloc, corrélés entre eux à +0,63 sur
cette cohorte — le même pas vu par deux loupes voisines, pas deux
preuves indépendantes (§8.129).

**Deux marqueurs montent avec KRAS.** Les patients KRAS-les-plus-
élevés ont CA125 (MUC16) et CEA (CEACAM5) élevés, sur 3 cohortes
d'ARN sur 4, avec revue indépendante positive 4/4 (§8.6, §8.11,
§8.27, §8.79). CA125 prédit la survie dans 2 cohortes sur 3, fort
dans ICGC (quartiles 9,5 contre 23,8 mois, §8.12, §8.16). Cet axe
est spécifique au pancréas : pas de réplication dans le poumon ni le
côlon (§8.27, §8.96).

**L'axe MTAP/PRMT5 est réel.** La dépendance des lignées à PRMT5
suit la délétion de MTAP, pas celle de CDKN2A (4 confirmations
indépendantes, §8.28, §8.29, §8.36, §8.40, §8.50) ; PRMT5 est un hit
de tête pan-cancer au balayage CRISPR (rang 9 sur 17 916, §8.114) ;
le pas de niveau MTAP est consolidé SOLIDE à 200 nuls (191/200,
§8.116, hors registre). C'est le rationnel mesuré derrière la
combinaison vopimetostat + daraxonrasib chez les patients
MTAP-délétés — la combinaison elle-même reste à prouver en phase 3.

**La méthode tient.** Protocoles gelés avant les runs, provenance
nommée partout, vérifications indépendantes à écart 0, checkpoints
individuels publiés. La reproductibilité a été réparée et prouvée
(19/19 écarts comblés, §8.77). Le témoin positif biophysique HP35
est SOLIDE à 200 nuls (réel 1,7718, rang 201/201, §8.98) : quand un
vrai pas existe, l'instrument le voit.

## Ce qu'on ne sait pas (mesuré aussi)

**Pas de remède, pas de prédiction.** Aucun écran de drogues n'a
donné de candidat pour le groupe KRAS-fort (PRISM primaire 6 790
composés, 0 hit ; PRISM secondaire 1 427, 0 ; GDSC2 269, négatif,
§8.7, §8.40). Le balayage CRISPR pangénomique (17 787 gènes) n'a
donné que 2 hits faibles non ciblables (§8.21). Et quand on a testé
le seuil du pipeline contre la réponse mesurée au traitement
(PRINCE, 74 patients, protocole gelé avant les réponses), le critère
principal a échoué : répondants 11/23 sous le seuil contre 20/43
au-dessus, p de permutation 1,000 (§8.112). La structure est réelle ;
elle ne dit pas qui répondra. Ne jamais retester cette question
ailleurs en cherchant un oui.

**GDC_ORGANOID ne résiste plus à toutes les loupes — mais le
basculement a ses limites nommées.** NON sous KRAS (24,0 % sous le
plancher), NON sous CLDN18 (38,0 %), NON sous REG4 (40,5 %) — les
trois réels se tiennent en 0,01 (§8.125). Sous les 10 loupes
restantes (§8.129) : SOLIDE sous MUC17 (réel 0,3474, rang 201/201,
194/200), FRAGILE sous MUCL3 (rang 200/201, 181/200) et sous MUC16
(rang 191/201, 144/200), NON sous PGC, CR2, KRT20, MUC2, GSTM1,
CEACAM5 et CLCA1. Bilan des 12 loupes : 1 SOLIDE / 2 FRAGILE /
9 NON. Lecture gelée avant les runs : GDC rejoint les paires
basculées, et la question devient quelle loupe porte le pas. Ce
qu'on ne sait toujours pas : pourquoi MUC17 voit le pas là où
CLDN18 et REG4 ne le voyaient pas, ni si MUC17 est « la bonne »
loupe au sens biologique — le pipeline mesure une structure
d'ordre, pas un mécanisme. Et le SOLIDE MUC17 est la meilleure de
12 loupes testées sur cette cohorte : il n'a pas le poids d'un
SOLIDE annoncé d'avance sur une loupe unique (multiplicité nommée,
§8.129.7). C'est le plus petit effectif du lot (n = 44, nuls plus
dispersés) et des organoïdes sans stroma ; le contraste avec
GSE194249, organoïdes aussi (n = 84), qui bascule SOLIDE sous
CLDN18 et REG4, montre que « organoïde » seul n'expliquait pas les
NON. Le registre reste 8/21 : ce sont des rotations sur une paire
existante, pas une nouvelle paire.

**Delta reste non élucidé** après 6 tentatives (§8.39, §8.42, §8.57,
§8.62, §8.94, §8.103). MC, Delta, L7a et la falsification ne
séparent pas le réel du nul sur les lots principaux (MC 1/8 sur les
paires principales, §8.31, §8.32, §8.35) : les verdicts sont portés
par maxsep contre la distribution des nuls et par les tests directs,
pas par la batterie interne. S_sep détecte un ordre, pas une rupture
(§8.41, §8.44, §8.48). Les recompositions v6.3, v6.4 et le composite
v6.5 ont été rejetés (§8.49, §8.52, §8.95).

**Le pseudo-temps est invalidé.** L'ancien projet tlog28 ordonnait
les patients par un pseudo-temps ; le seuil à 7,3 % a été infirmé
(0/5 expériences) et l'axe ne prédit pas hors échantillon (accuracy
0,4612, p = 0,9581). Ce qui survit de cette époque : la stratification
pronostique, pas la prédiction (§2 du livre blanc).

**Limites nommées, pas cachées.** Effectifs parfois petits (GDC
n = 44 ; pancréas seul sous-puissant pour PRMT5, n = 47, §8.114).
Égalités de valeurs dans certaines loupes (REG4 sur CPTAC-3 : 1
valeur sur 3 lignes, §8.127 ; sur GDC, CLCA1 35/44 lignes à la même
valeur — sa rotation est bornée et son NON pèse moins —, GSTM1
16/44, MUC17 et MUC16 5/44, §8.129). Multiplicité : le SOLIDE
MUC17 de GDC est la meilleure de 12 loupes, sans claim FWER
(§8.129.7). Non-indépendances : IMMUNE_TCGA et
PARP_TCGA partagent la cohorte TCGA ; CLDN18 et REG4 sont corrélés
(+0,57 sur CPTAC-3, §8.127), donc leurs deux SOLIDE ne sont pas deux
preuves indépendantes ; de même MUC17 et MUCL3 sont corrélés à
+0,63 sur GDC (§8.129). GSE310252, SOLIDE, est inutilisable au nul
stratifié faute d'étiquettes libres par échantillon (§8.119).
GSE205154 reste NON-stratifié sur le devenir métastatique (30/200,
§8.120) même s'il bascule SOLIDE sous CLDN18/REG4 : capture d'exome
contre cohorte, non tranché. Aucun motif simple ne distingue SOLIDE,
FRAGILE et NON à l'avance (synthèse des 19 paires, H0 non rejeté,
§8.118). La corrélation immunitaire est largement un effet de
composition, sans être que cela (§8.54, §8.55, §8.67, §8.68).

## La table des 21 paires

Verdict de registre sous la loupe KRAS à 200 nuls, puis verdicts de
rotation sous CLDN18 et REG4 quand ils ont été testés, puis — colonne
ajoutée à la mise à jour du 22 décembre 2026 — les autres loupes de
GDC_ORGANOID (§8.129, les 10 loupes restantes), puis verdict
au nul stratifié quand il a été testé. « Non testé » veut dire
exactement cela : la cellule n'existe pas, elle n'est pas devinée.
« — » dans la colonne « Autres loupes » veut dire : pas rapporté
dans cette synthèse (la colonne ne sert qu'à GDC, seule paire dont
les 12 loupes ont été complétées), pas « non testé ».
Les rotations ne changent jamais le registre.

| Paire | KRAS (registre) | CLDN18 | REG4 | Autres loupes (§8.129) | Stratifié | Sources |
|---|---|---|---|---|---|---|
| TCGA_v4 | SOLIDE | SOLIDE | SOLIDE | — | SOLIDE-stratifié | §8.98, §8.106, §8.123, §8.124 |
| IMMUNE_TCGA | SOLIDE | SOLIDE | non testé | — | SOLIDE-stratifié | §8.98, §8.106, §8.123 |
| PARP_TCGA | SOLIDE | FRAGILE (156/200) | non testé | — | SOLIDE-stratifié à la limite (190/200) | §8.98, §8.106, §8.123 |
| ICGC | SOLIDE | SOLIDE | SOLIDE | — | FRAGILE-stratifié sous KRAS (177/200) ; SOLIDE-stratifié sous CLDN18 (200/200) | §8.98, §8.106, §8.123, §8.124 |
| GSE57495 | SOLIDE | SOLIDE | SOLIDE | — | SOLIDE-stratifié | §8.98, §8.106, §8.123 |
| GSE313117 | SOLIDE | SOLIDE | SOLIDE | — | SOLIDE-stratifié (2 variantes) ; sous CLDN18 aussi | §8.105, §8.113, §8.123, §8.124 |
| GSE310252 | SOLIDE | SOLIDE | SOLIDE | — | inutilisable, nommé (pas d'étiquettes libres) | §8.110, §8.119, §8.123 |
| HP35 (témoin biophysique, pas un cancer) | SOLIDE | non testé | non testé | — | SOLIDE-stratifié | §8.98, §8.106 |
| DEPMAP | FRAGILE | non testé | non testé | — | non testé | §8.98, §8.104 |
| GSE60979 | FRAGILE | non testé | non testé | — | non testé | §8.98, §8.104 |
| GSE79668 | FRAGILE | non testé | non testé | — | non testé | §8.98, §8.104 |
| GSE131050 | FRAGILE | non testé | non testé | — | non testé | §8.98, §8.104 |
| GSE184585 | FRAGILE | SOLIDE | FRAGILE | — | non testé | §8.101, §8.122 |
| GSE181273 | FRAGILE | SOLIDE | FRAGILE | — | non testé | §8.115, §8.122 |
| GSE71729 | NON | SOLIDE | SOLIDE | — | non testé | §8.98, §8.125 |
| GSE62452 | NON | SOLIDE | SOLIDE | — | non testé | §8.98, §8.125 |
| GSE21501 | NON | SOLIDE | SOLIDE | — | non testé | §8.98, §8.125 |
| GDC_ORGANOID | NON | NON | NON | MUC17 SOLIDE (194/200) ; MUCL3 FRAGILE (181/200) ; MUC16 FRAGILE (144/200) ; 7 autres NON — bilan 12 loupes : 1 SOLIDE / 2 FRAGILE / 9 NON | non testé | §8.98, §8.125, §8.129 |
| GSE194249 | NON | SOLIDE | SOLIDE | — | non testé | §8.98, §8.125 |
| GSE205154 | NON | SOLIDE | SOLIDE | — | NON-stratifié sur le devenir (30/200) | §8.117, §8.120, §8.125 |
| CPTAC-3 | NON | SOLIDE | SOLIDE | — | non testé | §8.126, §8.127 |

Compte du registre : **8 SOLIDES, 6 FRAGILES, 7 NON, sur 21 paires**
(7 SOLIDES PDAC + le témoin HP35) — inchangé par §8.129, qui est une
rotation sur une paire existante. Lecture de la table en une
phrase : la colonne KRAS est partagée, les colonnes CLDN18 et REG4
sont presque toutes SOLIDE, et la seule exception, GDC_ORGANOID,
bascule SOLIDE sous MUC17 (§8.129) — la structure est là, c'est la
loupe qui décidait si on la voyait, et il ne reste aucune paire NON
sous toutes les loupes testées.

## Les positifs cliniques (littérature, jamais prédits)

À répéter à chaque lecture : ces résultats viennent des essais
cliniques publiés. Le pipeline n'en a prédit aucun.

- **Daraxonrasib**, inhibiteur multi-RAS : approuvé par la FDA le
  26 août 2026 ; phase III RASolute 302, survie globale médiane
  13,2 contre 6,7 mois (HR 0,40) ; approbation européenne le
  16 novembre 2026 ; Canada non soumis à la veille du 14 décembre
  (§8.107, §8.121).
- **Vopimetostat + daraxonrasib** chez les patients MTAP-délétés :
  82 % de réponses (18/22), non randomisé, pas encore de survie
  globale ; phase 3 randomisée prévue au 1er semestre 2027, toujours
  sans numéro NCT à la veille du 14 décembre 2026 (§8.121). Prochain
  point de veille : fin janvier 2027.
- **IBI343**, anticorps anti-CLDN18.2 : phase III en cours
  (NCT07066098), achèvement primaire vers 2027–2028.

## Ce qui trancherait

1. **Confirmer la loupe MUC17 sur des données nouvelles.** Le
   basculement GDC (§8.129 : MUC17 SOLIDE, MUCL3 et MUC16 FRAGILES,
   1/2/9 sur 12 loupes) est descriptif : MUC17 a été trouvée en
   essayant les 12 loupes. Ce qui trancherait, c'est de pré-annoncer
   la loupe MUC17 — protocole gelé avant les runs — sur une cohorte
   d'organoïdes indépendante, et de voir si le pas y est encore
   SOLIDE. En attendant, la question « pourquoi MUC17 et pas CLDN18
   ou REG4 sur GDC » reste ouverte : effectif (n = 44), absence de
   stroma, ou limite de l'instrument.
2. **Le test ex vivo idéal** : un jeu d'organoïdes indépendant,
   n ≥ 40 lignées, avec expression et sensibilité mesurée à la
   gemcitabine (AUC) en dépôt libre. Il n'existe pas encore en accès
   libre (16 candidats vérifiés, §8.112) ; son apparition
   rouvrirait la question thérapeutique proprement, protocole gelé
   avant les réponses.
3. **GSE310252 stratifié via Hartwig** : les étiquettes par
   échantillon existent sous accès contrôlé ; la demande sort du
   budget zéro et exige un compte au nom de Zackary — sa décision,
   pas la nôtre (§8.119).
4. **La veille vopimetostat** : numéro NCT de phase 3, données de
   janvier 2027, soumission au Canada. Checkpoint fin janvier 2027
   (§8.121).
5. **Le pilote TLog** : la théorie commune derrière le pipeline
   (T_log, d_null, d = 4) reste non démontrée scientifiquement ;
   le pilote de validation doit finir avant tout branchement de
   T_log dans le pipeline PDAC. Brancher avant le verdict serait
   exactement le genre de retour en arrière que les règles gelées
   interdisent.

Ce qui ne trancherait rien : une 22e paire au hasard, un re-run
(v6.2 est déterministe, mêmes données = mêmes sorties), réessayer
d'autres loupes sur GDC_ORGANOID (les 12 sont complétées, §8.129),
ou retester la réponse thérapeutique sur un autre jeu en cherchant
un oui.

## Provenance

Projet et dépôt unique, public :
https://github.com/FindPrint/tlogNext-cancer-pdac — livre blanc FR
et EN, protocoles gelés, provenance par section, données, résultats
agrégés et checkpoints individuels, MANIFEST_SHA256. Dernière
publication au moment de la rédaction de cette synthèse : Release
v6.2-8.127,
https://github.com/FindPrint/tlogNext-cancer-pdac/releases/tag/v6.2-8.127
(livre blanc FR 2 168 pages, EN 801 pages, sections §8.1–§8.127) ;
cette synthèse (§8.128) et la section §8.129 sont publiées ensemble
après la mise à jour du 22 décembre 2026. Pipeline v6.2, SHA
`f07567c4…`, déterministe. Données : cohortes publiques nommées
dans chaque section (TCGA, ICGC, GEO, CPTAC, GDC, DepMap), nature
des lignes et production de chaque valeur dans les fichiers
`PROVENANCE_*.md` du dépôt. Pour §8.129 en particulier : protocole
gelé `PROTOCOL_8129_gdc_profondeur.md`, SHA-256 `e437d9b0…f71a`,
gelé le 22 décembre 2026 avant tout run ; 2 010 runs (1 950 sur
GitHub Actions, run 51043557171, succès 391/391, et 60 en ancre
locale) ; extraction des 2 010 scores vérifiée indépendamment à
écart 0 ; données NCI Genomic Data Commons, projet
`ORGANOID-PANCREATIC`, 44 fichiers Tumor (38 cas), valeurs TPM
telles que déposées, sans renormalisation ni imputation
(provenance complète en §8.129.8).

## Limites de cette synthèse

Cette synthèse est une relecture, pas une mesure : aucun run nouveau
(les runs §8.129 sont ceux de la section §8.129, pas de celle-ci),
aucun chiffre recalculé. Elle compresse les sections §8.1 à §8.127
et §8.129 en quelques pages, donc elle perd les cascades, les seuils
flux par flux, les discordances internes et les limites fines que
chaque section nomme. Les verdicts de rotation sont descriptifs et
ne changent pas le registre ; le SOLIDE MUC17 de GDC, meilleure de
12 loupes, n'a pas le poids d'un SOLIDE pré-annoncé (§8.129.7). Les
comptes stratifiés mélangent deux régimes (loupe KRAS
§8.106/§8.113/§8.120 et loupe CLDN18 §8.124) : la table le dit
cellule par cellule. En cas de divergence entre un nombre d'ici et
sa section source, la section source fait foi, et l'écart doit être
nommé et corrigé par addendum daté, jamais en silence.

*Fin de la section §8.128. —*
