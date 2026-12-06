# PROTOCOL_8118 — Synthèse des 19 paires : qu'est-ce qui distingue SOLIDE / FRAGILE / NON ?

**Protocole gelé le 5 décembre 2026, avant toute reconstruction de table et avant
tout calcul d'association §8.118.** Go de Zackary le 5 déc. 2026 18h57 EST
(« Fait tout cela », piste 2). Toute modification ultérieure sera nommée
exploratoire dans la section.

## 1. Question

Registre au 5 déc. 2026 : 19 paires jugées à 200 nuls, 8 SOLIDES (7 PDAC +
HP35). Qu'est-ce qui distingue les verdicts SOLIDE / FRAGILE / NON ? Analyse
sur résultats déjà mesurés uniquement — **aucun run pipeline nouveau**.

## 2. Population et lectures gelées

- Population principale : les 19 paires du registre (dénominateur §8.101.7).
- Deux lectures, toutes deux rapportées : (A) 19 paires avec HP35 ;
  (B) 18 paires PDAC sans HP35 (biophysique, nature différente).
- Le verdict de chaque paire est celui déjà publié (règle §8.93 §4,
  plancher 0,07) ; aucun re-jugement.

## 3. Variables candidates (gelées, exhaustives pour le confirmatif)

Par paire, reconstruites depuis les sources primaires (extractions JSON,
tables de nuls, sections du livre blanc — provenance par valeur) :

1. `n` — effectif (lignes du CSV de flux).
2. `nature` — nature de mesure, catégories gelées : whole-transcriptome
   RNA-seq / capture exome / microarray / autre (nommée). FFPE/FNA/frais
   noté en descriptif si la source le dit.
3. `reel` — maxsep réel.
4. `med_nuls`, `p95_nuls` — médiane et p95 des 200 nuls.
5. `ecart` — réel − médiane des nuls.
6. `pct_plancher` — % des 200 nuls sous le plancher (écart > 0,07).
7. `rang` — rang du réel sur 201.
8. `mc_reel`, `mc_nuls_ge` — MC réel et nombre de nuls MC ≥ réel (si publiés).
9. `delta_rho` — Δρ médian si publié.
10. `stratifie` — verdict au nul stratifié si testé (§8.106/§8.113), sinon
    « non testé ».
11. `cohorte` — identifiant, pays/centre si publiés (descriptif).

Toute autre variable regardée ensuite = exploratoire, nommée comme telle.

## 4. Hypothèses écrites d'avance

- **H1 (effectif)** : les SOLIDES ont un n plus grand que FRAGILE/NON.
  Raison : plus de lignes, seuil mieux résolu. Contre-hypothèse nommée :
  GSE313117 (n=79) et GSE310252 (n=118) SOLIDES, de grosses cohortes
  anciennes non SOLIDES — l'effectif seul ne suffira probablement pas.
- **H2 (nature)** : la nature de mesure ne distingue pas les verdicts
  (SOLIDES et non-SOLIDES dans plusieurs natures).
- **H3 (écart)** : `ecart` sépare mieux que `reel` seul, parce que le niveau
  des nuls varie par cohorte. Attendu presque tautologique : `pct_plancher`
  fait partie de la règle de verdict — toute « découverte » sur
  `pct_plancher`/`rang`/`p95` sera nommée **circulaire** et ne comptera pas
  comme motif explicatif.
- **H4 (MC)** : MC ne distingue pas les verdicts (cohérent avec
  « MC ne sépare pas » mesuré paire par paire).
- **H5 (Δρ)** : Δρ médian plus grand chez les SOLIDES (structure de
  corrélation plus marquée).
- **H0 global** : aucun motif — les verdicts reflètent surtout la force du
  signal propre à chaque cohorte, non mesurée ici. Résultat acceptable,
  rapporté tel quel.

## 5. Tests gelés

- Descriptif par verdict : médianes [min–max] de chaque variable, lectures
  A et B.
- Pour chaque variable numérique non circulaire (`n`, `reel`, `ecart`,
  `mc_reel`, `mc_nuls_ge`, `delta_rho`) : Spearman entre la variable et le
  verdict ordonné (NON=0, FRAGILE=1, SOLIDE=2), lectures A et B ; et
  Mann-Whitney SOLIDE vs reste. p par permutation (10 000, graine 8118)
  vu le petit n. Pas de correction de multiplicité revendiquée : le nombre
  de tests est nommé, les p sont descriptifs.
- `nature` × verdict : table de contingence descriptive, aucun test si
  cases < 5 (attendu).
- Aucun modèle multivarié (n=19, surajustement certain) — nommé comme limite.
- Puissance nommée : à n=18–19, seuls des effets très grands
  (|ρ| ≳ 0,6) peuvent ressortir ; l'absence de motif ne prouve pas
  l'absence d'effet.

## 6. Vérification

- Table reconstruite avec source par valeur ; SHA du CSV produit.
- Vérification indépendante : un second passage relit les sources et
  compare chaque valeur reprise — écart 0 exigé, écarts nommés sinon.
- Scripts et sorties sous `~/workspace/runs/pdac-v6/`, SHA notés.

## 7. Ce qui ne sera pas fait

Aucun run nouveau, aucun re-jugement, aucune variable ajoutée en
confirmatif, aucune lecture causale (corrélations ≠ causes), aucune
prédiction du verdict d'une future paire.

— Fin du protocole gelé §8.118. —
