# PROVENANCE — §8.104 : améliorations du livre blanc (figures, matrice, traduction anglaise)

Lot « Améliorations du livre blanc », 28 novembre 2026. Go de Zackary :
« Fait tout cela » (28 nov. 08h53, pour les trois chantiers) puis
« Oui, publie les améliorations » (28 nov. 10h37, pour la publication
v6.2-8.104). Aucune modification du pipeline v6.2. Aucun nouveau run.
Aucun nombre inventé ni recalculé : figures = copies bit-à-bit des PNG
des runs ; matrice = relecture des sections ; traduction = vérification
nombre à nombre et SHA à SHA.

## 1. Chantier et décision

Question de Zackary (28 nov. 08h46–08h51) : pourquoi le PDF est-il
« aussi court » (~1 500 pages) avec tout le travail fait ensemble ?
Réponse vérifiée sur le disque : le PDF est une synthèse (28 865 lignes
à 10,5 pt A4 ≈ 18,5 lignes Markdown par page ; une run = ~8 Mo de
`master_results.json`, des milliers de runs = 81 Go sur le disque,
l'archive brute = 2,2 Go sur GitHub). Proposition classée : (1) figures,
(2) matrice des preuves complète, (3) traduction anglaise intégrale.
Les trois chantiers ont été exécutés par un lot coordonné (coordinateur
`3031a1e7`, 25 agents, rapport final 28 nov. 11h45, corroboré par
vérification indépendante sur le disque) ; la fusion, les PDF, la
poussée et la Release sont faits par le parent, comme exigé.

## 2. Figures (chantier A)

- Sources : les PNG produits par les runs v6.2 réels de chaque paire,
  dans `~/workspace/runs/pdac-v6/` (`results_fast_*/`). Identité
  run ↔ paire vérifiée dans chaque `master_results.json`.
- Méthode : copie bit-à-bit, aucune régénération, aucun recadrage.
  37 PNG retenus (33 Mo) : 2 par paire (cascade `threshold_scan` +
  carte `separation_heatmap`), + `csd_correlation` pour 3 paires
  seulement (ICGC, Immunitaire TCGA, PARP TCGA). 17/17 paires couvertes.
- Manifeste : `figures/MANIFESTE.md` (SHA-256
  `3c8752cae8e63b094f39636be32c83a986bba1b2780397ef85090c88795df8f4`) —
  figure → run source → SHA du PNG → SHA du `master_results.json`.
- Texte d'insertion : `insertion_figures.md` (SHA-256
  `54892b96f44a692b3cd48cee1776388fe96a4faff4da47ffe91d2efbd4f07b3a`) —
  légende complète + provenance + placement (fin de chaque section de
  paire, avant son marqueur de fin quand il existe).
- Rapport : `figures.md` (SHA-256
  `afc258dc72ee2209ebd834ca1a489a712fd7a8db32c63e14fb4fbdbcde1fc7cf`).
- Vérification visuelle partielle : 3/37 figures ouvertes (cascade
  TCGA v4 — seuil optimal 93,2 % lu sur l'image ; heatmap GSE184585 ;
  corrélation Immunitaire TCGA) ; les 34 autres garanties par même
  générateur + nom de fichier + métadonnées JSON + magie PNG + égalité
  des SHAs.
- **Ce qui manque, nommé : l'histogramme réel contre nuls.** Aucun PNG
  de ce type n'existe dans tout `~/workspace/runs/pdac-v6/`
  (recherches `*hist*`, `*distrib*`, `*nulls*`, `*vs_null*` = 0
  résultat ; les scripts d'agrégation ne produisent que JSON/CSV).
  Le créer serait créer une figure : interdit par le protocole du
  chantier. Il faut un chantier séparé avec protocole gelé.
- Hébergement : 33 Mo > limite snapshot GitHub (16 Mo) → les figures
  sont poussées au dépôt par un commit navigateur (dossier `figures/`
  à la racine), AVANT le commit MANIFEST, pour que le MANIFEST les
  référence sur l'arbre distant.

## 3. Matrice des preuves (chantier B)

- Livrable : `matrice_preuves.md` (199 lignes, 21 266 o, SHA-256
  `43d1a49e32036a501eb1dae390ada824a6a58347a4bf58c7d8708ba893299c21`) —
  une seule table, 17 lignes × 7 colonnes.
- Méthode : relecture seule, aucun run, aucun calcul. Chaque nombre
  est repris de sa section source citée et vérifié contre elle.
  Un nombre absent est écrit « non mesuré » avec la raison, jamais
  un tiret silencieux ni une valeur devinée. Règle de verdict gelée
  §8.93 §4 (plancher 0,07) ; verdicts formulés comme de l'analyse,
  jamais comme des prédictions (correction de Zackary, 21 nov. 12h03).
- Totaux : classique 12/17 passent ; à 10 nuls 6 SOLIDES / 6 FRAGILES /
  5 NON ; à 200 nuls 6 SOLIDES / 5 FRAGILES / 5 NON sur 16 paires
  jugées (5/16 SOLIDES PDAC seul, 6/16 avec HP35). Seuls changements
  10 → 200 nuls : ICGC FRAGILE → SOLIDE (95,5 %), GSE184585
  SOLIDE → FRAGILE (94,0 %, par deux nuls).
- Placement : nouvelle section §8.104 dans le corps du livre blanc ;
  la courte matrice du résumé exécutif (ligne 419) est gardée telle
  quelle, avec une seule ligne de renvoi ajoutée après le §6 (sans
  chiffre, donc rien à mettre à jour quand un verdict bouge).
- Manques nommés « non mesuré » : verdict 200 nuls de GSE313117
  (consolidation proposée §8.102.7, non faite, ~12 h) ; Δρ médian des
  4 paires pré-§8.70 ; MUC16 ρ réel de GSE79668/GSE60979 ; tests directs
  de DEPMAP/IMMUNE/PARP (flux ≠ 12 gènes v4) ; survie mesurée pour
  3 paires seulement.

## 4. Traduction anglaise (chantier C)

- Livrable : `livre-blanc-pdac-v6-en.md` (avant insertion des ajouts :
  27 789 lignes, SHA-256
  `70d24a6ae53a79ea2fc884d93654c7d19545402c2035345aa20f6fa9419e25b8`).
- Méthode : 12 vagues (V1, V2a, V2b, V3a, V3b, V4, V5a, V5b, V6a, V6b,
  V7, V8), chacune vérifiée par script (nombres, SHAs complets et
  tronqués, titres, marqueurs de fin). Vérification globale par le
  coordinateur : 0 différence — 91 007 nombres, 662 SHAs complets,
  1 551 SHAs tronqués ; 120 titres `### 8.x` identiques en ordre et
  numéros ; 71 marqueurs de fin des deux côtés ; §8.5 à sa place en
  fin de document.
- Vérification indépendante (parent) : ensembles de SHAs complets
  identiques FR vs EN (423 = 423) ; titres §8.x 564 = 564 ; écart de
  lignes −1 076 (−3,7 %) = ré-enveloppement des paragraphes seulement,
  aucun contenu manquant.
- Rapport : `traduction.md` (SHA-256
  `5db76abd5fc08f99934823fe38eb30e7215741bdfd649103d2d07554f227eb26`,
  avec addendum vague 5 originale) ; script de vérification
  `traduction/verify_wave.py` (SHA-256
  `01d11b7dfc614668d8af2dbc51322b82d1fd2cc31757ed1c4b2f4b65c6842fd8`).
- Incidents (tous résolus et tracés dans `traduction.md`) : plafond
  de jetons de sortie (vagues 1, 2, 6, 7, 8 ; vague 8 en 4 tentatives) ;
  correction de périmètre §8.76 (vague 4 = §8.65–§8.76, vague 5 =
  §8.77–§8.89) ; bloc §8.90 manqué par l'agent 6a (631 nombres, réparé
  sans duplication) ; 10 rendus corrompus par l'agent de réparation
  (« §7,209 », « (28.27, 6) » — restaurés, script assoupli à la
  place) ; 3 fausses corrections du coordinateur annulées (« E2,570 »,
  « S3,403 », « HP35,100.0 » — « identifiant + compte », espace
  légitime, restaurés et re-vérifiés). Vérification globale : 4 passages
  (180 → 6 → 12 → 0 écarts) avant le PASS final.
- Alternatives complètes vérifiées (non retenues pour l'assemblage,
  conservées) : `traduction/vague_3_en.md`, `traduction/vague_5_en.md`
  (2 123 lignes, SHA-256
  `57c061a49d0c1061d64b2d40af35978e65b6c9e9ec4df9a122de203334219c9c`,
  0 différence), `traduction/vague_2_en.md` (6 429 lignes, SHA-256
  `9797aa87eee83e4b534de895cc857fb8a932b6a35661f47703deb36e065b2d9f`,
  vérifiée par le script propre de l'agent seulement, non re-vérifiée
  avec le script final du coordinateur — réserve nommée).
- Traduction des ajouts (vagues 9a/9b, après la fusion FR) :
  - Vague 9a (§8.104) : `traduction/vague_9a_en.md`, 203 lignes,
    SHA-256 `b5105338edf4ee376cfe3afe1ab4c23721a31624b5eae6441faf74d32367dcbd`
    (version finale ; une version antérieure `9f87e3eb…` est remplacée).
    Vérification par le parent avec `verify_wave.py` contre le §8.104
    français fusionné (lignes 28876–29078) : 877 nombres = 877,
    2 SHAs complets = 2, 0 différence, PASS.
  - Vague 9b (37 légendes) : `traduction/vague_9b_en.md`, 374 lignes,
    SHA-256 `9eb90d91bce110f66e34403cc45d9bbda7acce916222545ba9afa7aafe407bfb`,
    par script déterministe `translate_captions_9b.py` (remplacements
    de phrases fixes ; 1 004 nombres FR = 1 004 EN, 0 différence ;
    images et SHAs tronqués identiques).

## 5. Fusions (FR + EN)

- Fusion FR : script `fuse_8104.py` (SHA-256 `c5666134…`, voir §7).
  Livre blanc avant fusion : 28 865 lignes, SHA-256
  `680e89a7…` (version poussée §8.103 + journaux). 37 blocs de figures
  insérés dans leurs 17 sections de paires — avant le marqueur de fin
  pour les 9 sections qui en ont un (§8.69, §8.70, §8.71, §8.74, §8.79,
  §8.85, §8.88, §8.101, §8.102), avant le prochain titre `### 8.` pour
  les 8 sections anciennes sans marqueur (§8.4, §8.10, §8.13, §8.16,
  §8.23, §8.24, §8.30, §8.31). §8.104 construite depuis
  `matrice_preuves.md` (titre normalisé `### 8.104`, six sous-titres
  renumérotés 8.104.1–8.104.6, note de fusion datée, marqueur de fin
  ajouté, texte source sinon intact) et insérée avant l'ancre
  `### 8.5`. Ligne 110 du §7 ajoutée après la ligne 109 ; ligne de
  renvoi sans chiffre ajoutée après le tableau du §6. Contrôles :
  0 titre doublé, 37 images, titre et marqueur §8.104 exactement 1,
  ligne 110 exactement 1, renvoi exactement 1, « ## Ligne §7 »
  inchangé (2 = 2). Résultat : 29 293 lignes, SHA-256
  `e12c7bf81593794e45ff253e9b7fbf104ad9667b356c16b0457c5040a848f745`
  (avant journal). Sauvegarde `livre-blanc-pdac-v6.md.bak-8104`.
- Fusion EN : script `fuse_8104_en.py` (SHA-256 `14f42e6b…`, voir §7).
  Livre blanc anglais avant insertion : 27 789 lignes, SHA-256
  `70d24a6a…`. 37 blocs de légendes anglaises insérés aux mêmes ancres
  que le français ; §8.104 anglais (203 lignes) inséré avant l'ancre
  `### 8.5 Synthesis of the 4 versions` ; ligne 110 du §7 traduite ;
  renvoi du §6 traduit (« Full evidence matrix for the 17 pairs
  (classic, 10- and 200-null verdicts, direct tests, survival):
  see §8.104. »). Contrôles : 0 titre doublé, 37 images, titre et
  marqueur §8.104 exactement 1, ligne 110 exactement 1, renvoi
  exactement 1. Résultat : 28 218 lignes, SHA-256
  `ee1cb6e986197b6750b296ea30833ffe03204d987e44da9311e6b61fd14a9a96`
  (avant journal). Sauvegarde `livre-blanc-pdac-v6-en.md.bak-8104`.
- Contrôle global FR ↔ EN après insertion : 424 SHAs complets de
  chaque côté, 0 différence ; 571 titres §8.x de chaque côté, ordre
  identique ; occurrences « 8.104 » 18 = 18 ; images 37 = 37.
- Les 37 PNG ont été copiés dans `.src/figures/` (temps de
  construction seulement ; les chemins relatifs `figures/…` se
  résolvent là pour le PDF et contre le dossier `figures/` à la
  racine du dépôt pour GitHub).

## 6. PDF (français + anglais)

- Chaîne FR : `.src/build_pdf.py` → `pdf_build_877.sh` → WeasyPrint
  70.0 (venv `/home/hatch/workspace/venv_weasyprint/`). Chaîne EN :
  `.src/build_pdf_en.py` → `pdf_build_en_8104.sh` → même WeasyPrint ;
  couverture anglaise, pied de page anglais, SANS annexe en v1
  (l'annexe — reproduction, provenances, tables, code, figures,
  registre des sources, éthique — reste en français dans le PDF
  français ; code et tables sont neutres en langue).
- **Correctif CSS (28 nov.) :** les images du corps sont des `<img>`
  nus (python-markdown ne les enveloppe pas en `<figure>`), donc la
  règle `figure img { max-width: 100%; }` ne s'appliquait pas.
  Construction nº 1 (1 660 pages, 47 226 476 o, SHA-256
  `56b3a1bd23a9adfc6382962434c8f219…`) : les figures débordaient la
  marge droite (vérifié visuellement p.598) — **non publiée**.
  Correctif appliqué aux deux chaînes : `img { max-width: 100%;
  height: auto; }`, puis `max-height: 260mm` (les 17 cartes de
  séparation font ~2 872 × 6 961 px : à pleine largeur elles font
  ~412 mm de haut et sont coupées en bas de page — vérifié visuellement
  p.53 de la construction nº 2, 4e panneau tronqué ; à 260 mm de haut
  maximum elles tiennent entières sur une page, ~107 mm de large).
- Construction FR nº 2 (avec `max-width` seul) : 1 634 pages,
  47 232 011 o, SHA-256
  `c7d7cf5d561ed600c4b9dec6f1e6de4161f818cc7ea643469de44a06d4af279f`
  — **non publiée** (cartes tronquées). Construction FR nº 3 (avec
  `max-width` + `max-height: 260mm`) : 1 618 pages, 47 227 495 o,
  SHA-256
  `d5e29cbade63a505ebc7b4db94b097a07f7a5f69273515bd5eee22e208453a1d`
  (FIN 12:09:11 heure de Montréal, unité `pdf-build-8104c`, EXIT 0)
  — **version publiée**.
- Construction EN nº 1 : 594 pages, 34 995 421 o, SHA-256
  `04146171eba86f687f31384a54005e145ccac45eaa43cbb1e09c3e3a7b70d2d4`
  (FIN 12:12:31 heure de Montréal, unité `pdf-build-en-8104b`, EXIT 0)
  — **version publiée**.
- Vérifications du PDF FR publié : cascade TCGA v4 (p.51) et carte
  de séparation TCGA v4 (p.52, entière, dans les marges) vues ;
  légende p.53 ; §8.104 présent (table §8.104.2 p.575) ; 52 `<img>`
  dans l'index (15 annexe + 37 corps). Vérifications du PDF EN publié :
  couverture anglaise + avertissement en tête (p.1) ; cascade TCGA v4
  (p.45) ; carte de séparation TCGA v4 COMPLÈTE (p.46, 4 panneaux, dans
  les marges) ; légende p.47 ; §8.104 présent (titre p.555).
- L'annexe est régénérée à chaque construction (`build_appendix.py`
  embarque le texte intégral des scripts du projet, section D.4) :
  +21 557 caractères entre les constructions nº 1 et nº 2 =
  l'ajout de `translate_captions_9b.py` (9 346 o) et `fuse_8104_en.py`
  (8 518 o), créés entre les deux constructions — mécanisme vérifié,
  contenu légitime.
- Les entrées de journal (fusion puis poussée) sont ajoutées APRÈS
  le rendu des PDF, comme aux lots précédents : elles sont dans le
  Markdown poussé, pas dans les PDF de ce lot.

## 7. Fichiers du chantier (avec SHA-256)

| Fichier | SHA-256 (début) | Notes |
|---|---|---|
| `ameliorations_20261128/figures/MANIFESTE.md` | `3c8752ca…` | 37 PNG + sources |
| `ameliorations_20261128/insertion_figures.md` | `54892b96…` | 35 903 o |
| `ameliorations_20261128/figures.md` | `afc258dc…` | rapport chantier A |
| `ameliorations_20261128/matrice_preuves.md` | `43d1a49e…` | 199 lignes |
| `ameliorations_20261128/livre-blanc-pdac-v6-en.md` (avant ajouts) | `70d24a6a…` | 27 789 lignes |
| `ameliorations_20261128/traduction.md` | `5db76abd…` | rapport chantier C |
| `ameliorations_20261128/traduction/verify_wave.py` | `01d11b7d…` | vérificateur |
| `ameliorations_20261128/traduction/vague_9a_en.md` | `b5105338…` | §8.104 EN, 203 lignes |
| `ameliorations_20261128/traduction/vague_9b_en.md` | `9eb90d91…` | 37 légendes EN |
| `runs/pdac-v6/fuse_8104.py` | `c5666134…` | fusion FR |
| `runs/pdac-v6/fuse_8104_en.py` | `14f42e6b…` | insertion EN |
| `runs/pdac-v6/translate_captions_9b.py` | `e2147acf…` | script vague 9b |
| `goals/…/files/livre-blanc-pdac-v6.md` (avant journal) | `e12c7bf8…` | 29 293 lignes |
| `goals/…/files/livre-blanc-pdac-v6-en.md` (avant journal) | `ee1cb6e9…` | 28 218 lignes |
| `goals/…/files/livre-blanc-pdac-v6/livre-blanc-pdac-v6.pdf` | `d5e29cba…` | PDF FR publié, 1 618 pages, 47 227 495 o |
| `goals/…/files/livre-blanc-pdac-v6/livre-blanc-pdac-v6-en.pdf` | `04146171…` | PDF EN publié, 594 pages, 34 995 421 o |

## 8. Nature des lignes et ce qui manque

- Lignes des figures : PNG mesurés par le pipeline v6.2 sur les runs
  réels (copies bit-à-bit) ; légendes = mots humains (relecture du
  livre blanc), scores re-lus, non recalculés.
- Lignes de la matrice : mots et nombres humains re-lus depuis les
  sections sources citées ; aucun calcul nouveau.
- Lignes de la traduction : mots humains traduits ; nombres, SHAs,
  noms de fichiers et blocs de code identiques par vérification
  scriptée.
- Ce qui manque : l'histogramme réel contre nuls (aucun PNG, voir
  §2) ; le verdict 200 nuls de GSE313117 (voir §3) ; la vérification
  du PDF anglais au-delà des contrôles de construction (pages,
  couverture, marges des figures — faite au §6) ; l'alignement de
  la chaîne PDF du dépôt (`pdf-build/build_pdf.py`, copie repro)
  avec la chaîne live (divergence nommée §8.100, piste future).
