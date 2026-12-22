# PROVENANCE §8.127 — CPTAC-3 sous les loupes CLDN18 et REG4

Écrit au gel, 21 décembre 2026. Protocole gelé :
`PROTOCOL_8127_cptac_loupes.md` (SHA-256
`763f7a831a9208748a57608b31446fcfb9548ce54ccc870d2e69f9bf05341834`),
sur le mot de Zackary du 21 déc. 2026 19h02 EST.

## 1. Source des données (inchangée depuis §8.126)

- Ouvrage : Cao L. et al., « Proteogenomic characterization of
  pancreatic ductal adenocarcinoma », Cell 2021, PMID 34534465,
  DOI 10.1016/j.cell.2021.08.023.
- Dépôt : NCI Genomic Data Commons (GDC), projet CPTAC-3, RNA-seq
  STAR-Counts TPM, annotation GENCODE v36.
- Échantillon : 161 cas primaires, tissu frais congelé (FF),
  treatment-naive, sélectionnés par diagnostic (détail complet et
  filtres : `PROVENANCE_8126.md` et le rapport de criblage
  `criblage_8126/`).
- Nature des lignes : mesures instrumentales TPM telles que
  déposées, sans re-transformation, sans imputation, sans mise à
  l'échelle. 12 flux : PGC, REG4, CLDN18, MUC17, MUCL3 (locus
  DPCR1 remappé en GENCODE v36, limite §8.126), CR2, KRT20, MUC2,
  GSTM1, CEACAM5, CLCA1, MUC16. Colonne `step` = rang KRAS
  croissant, calculé par le constructeur §8.126 — ce n'est pas une
  mesure, c'est l'ordre de la loupe KRAS.
- Fichier source : `pdac_8126_cptac_fluxes.csv`, SHA-256
  `6755ade8c72c1cb1fe7f82f549808fdc422b5be705f6d986e39d89c8b2ffef73`
  (161 lignes, 0 valeur manquante, revérifié au gel §8.127).
- Verdict §8.126 sous KRAS (réutilisé, aucun re-run) : réel maxsep
  0,1832, rang 117/201, 0/200 nuls sous le plancher, NON.

## 2. CSV de rotation §8.127 (produits, pas mesurés)

- Production : tri stable croissant sur le contrôle, colonne 0 =
  contrôle (valeurs réelles de la source), 11 autres flux dans
  l'ordre v4 d'origine, contrôle jamais analysé. Aucune valeur
  recalculée : chaque ligne de rotation est une ligne de la source
  réordonnée (multiset vérifié, reconstruction exacte ligne à
  ligne vérifiée au gel).
- `pdac_8127_cptac_rot_CLDN18.csv` — SHA-256
  `d85f4e7b8f3eb27c27d5a6837ad44c3c0144de1f2e8dbf5e74bcd5c0bded7366`,
  161 lignes, CLDN18 0 égalité.
- `pdac_8127_cptac_rot_REG4.csv` — SHA-256
  `e1a7e4e6ebd763e0390d09b4ccd2e5f29c70e9765d255917bd6cffc021c37fb5`,
  161 lignes, REG4 1 valeur égale (0,0 TPM) sur 3 lignes
  (2 lignes en double), ordre KRAS conservé par le tri stable.
- Préparés le 21 déc. 2026 après-midi
  (`~/workspace/proactivity/2026-12-21-apres-midi/pdac-8127/`,
  brouillon de protocole SHA-256
  `bc429e9b37b7a3a0a284d54873005764c269629c4da27c69c1e1dabc629cf3f0`
  conservé intact) ; régénérés au gel par
  `build_rotations_8127.py` (SHA-256
  `07e76749e906e94be0e056c84b767ccfa6d52d2a7b4d8fc1f339291a11d81f23`),
  octet à octet identiques (format %.4f + CRLF). Manifeste
  `rotations_8127_sha.json` (SHA-256
  `03e10f28f62c051e6274fb6522cb93fdf12a5b07554ca2c0d33e8efed5415bbb`).

## 3. Instrument (inchangé, aveugle)

- Pipeline v6.2 `universal_v6.2.0_cohen.py`, SHA-256
  `f07567c48a5625060c6c4dd7dbed3dd2df915b5c24c91ed6e8a4b735e5ec3abf`
  (revérifié au gel). Il ne voit ni température ni vérité terrain :
  le contrôle est un ordre de lignes, rien d'autre.
- Builder de nuls `build_null_894.py`, SHA-256
  `298a7791b3c91cd4f9f4d49a077d0ffc5ed686fa43124be3168b2195fa3ce683`
  (revérifié au gel). Les nuls permutent les flux analysés en
  gardant le contrôle fixe ; chaque valeur de nul est une valeur
  réelle de la cohorte réassignée par graine — aucun échantillon
  hypothétique, aucune valeur synthétique.
- Nul de porte (construction, pas un run) :
  `pdac_8127_cptac_rot_CLDN18_nul_s27001.csv`, SHA-256
  `d2f23e975afd99fd4675c521dd87056bcefbfc05a37a8721f03f34d65661b42f`,
  construit au gel par le builder gelé ; le workflow le
  reconstruira sur le runner et exigera l'identité octet à octet
  avant tout nul GitHub.

## 4. Design gelé (résumé, le protocole fait foi)

2 rotations (r0 CLDN18 primaire, r1 REG4 couple), cible PGC,
200 nuls par rotation, graines fraîches r0 27001–27200,
r1 27201–27400 ; GitHub Actions 195 graines par rotation en blocs
de 5 (39 blocs, artefacts `nulls-8127-r{0,1}-b{0..38}`), ancre
locale 5 graines par rotation + 2 réels ; total 402 runs.
Verdict règle §8.93 §4 (plancher 0,07), maxsep principal, MC
secondaire jamais seul. Lecture descriptive gelée : NON→SOLIDE
sous CLDN18 = NON propriété de la loupe KRAS ; NON sous les deux
loupes = NON robuste aux trois loupes (deuxième après
GDC_ORGANOID §8.125) ; registre ordinaire inchangé 8/21 dans tous
les cas. Analyse uniquement, jamais prédiction ; le seuil ne
prédit pas la réponse thérapeutique (§8.112, non retesté).

## 5. Ce qui manquait au gel (état au gel, conservé)

- Aucun run §8.127 n'existait au gel : ni réels, ni nuls, ni
  verdicts. L'extraction (`extract_8127.py`), le vérificateur
  indépendant (`verify_8127_independent.py`, écart 0 exigé) et le
  lanceur local (`run_lot_8127.sh`) étaient gelés avant les runs.
- Limites héritées de §8.126, inchangées : non-chevauchement
  patient non prouvable entre systèmes d'identifiants ; 161 cas
  GDC contre 140 tumeurs dans Cao 2021 (pas de filtre de
  cellularité) ; DPCR1 absent comme ligne GENCODE v36, MUCL3 =
  locus remappé.
- Le workflow `pipeline-nulls-lot-8127-cptac-loupes.yml` était
  construit et gelé avec le protocole ; téléversement et lancement
  par le parent, sur le go déjà donné.

## 6. Exécution et verdicts (ajouté après les runs, 21 décembre 2026)

- **Run GitHub** : 50932044059, succès 79/79 (porte d'équivalence
  franchie avant la matrice, 78 blocs de 5 graines) —
  https://github.com/FindPrint/tlogNext-cancer-pdac/actions/runs/50932044059 .
- **Artefacts** : 78/78 zips `nulls-8127-r{0,1}-b{0..38}`
  téléchargés (sessions `~/workspace/browser_downloads/sess-3008648614/`
  : 32 zips ; `sess-1850062264/` : 46 zips ; noms préfixés
  `browser-download-…-nulls-8127-…`), recensés par nom unique,
  0 manquant, 0 doublon. Inventaire SHA-256 :
  `artefacts_8127_sha.json`
  (`c0058806211b4135772449bbdfc2ee3da7f67fd398f9f8a80a9b45b97c48d0c1`).
- **Ancre locale** : 12/12 (2 réels + graines 27001–27005,
  27201–27205). Incident nommé : premier lancement disparu,
  relance à 20h04 EST le 21 déc. 2026 ; lanceur reprenable,
  aucun dossier de run écrasé, aucun run perdu. Journal effectif
  `lot_8127.log` (« LOT 8127 LOCAL TERMINE 2026-12-22T01:15:11Z ») ;
  `run_lot_8127.log` vide (0 octet) — écart de nommage nommé.
- **Extraction** : `extract_8127.py` gelé (`9ab59d87…6c39`), phases
  `github` puis `final` ; `extraction_8127_github.json` 390 scores
  (`22fdefdc…55c2a`), `extraction_8127.json` **402 scores**
  (`3920c97a3a639c3b96ff7f025bcaab89ca04469417fe21b1444b3f85366103a7`),
  tables `table_8127_rotations.csv` (`1412fa28…5ea`) et
  `table_8127_400nuls.csv` (`fbcaeb4a…85ca3`).
- **Vérification indépendante** : `verify_8127_independent.py` gelé
  (`602c73d3…14c7`), ré-extraction depuis les sources brutes,
  **écart 0**, EXIT=0 ; `verification_8127.json`
  (`968663a9974eb7d24adb26ef955b705248d7790f8072dee0f2232da1c65375ac`,
  couverture GitHub 390, local 10, réels 2, problèmes [], écarts []).
- **Verdicts** (règle §8.93 §4, plancher 0,07) : r0 CLDN18 réel
  0,3225, médiane 0,1818, p95 0,2348, 194/200 sous le plancher,
  rang 201/201, MC ≥ réel 16/200 — **SOLIDE** ; r1 REG4 réel
  0,3507, médiane 0,1760, p95 0,2244, 200/200, rang 201/201,
  MC ≥ réel 9/200 — **SOLIDE**. Lecture gelée appliquée :
  NON→SOLIDE sous CLDN18 = le NON §8.126 était une propriété de la
  loupe KRAS (descriptif) ; registre ordinaire inchangé **8/21**.
  Section : `section_8.127_cptac_loupes.md`.
- **Ce qui manque** : rien pour les scores §8.127. Fusion dans le
  livre blanc, PDF, poussées et Release : au parent, sur le mot de
  Zackary. Analyse uniquement, jamais prédiction ; le seuil ne
  prédit pas la réponse thérapeutique (§8.112, non retesté).
