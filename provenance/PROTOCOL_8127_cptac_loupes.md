# §8.127 (GELÉ le 21 décembre 2026) — CPTAC-3 sous les loupes CLDN18 et REG4

Gel sur le mot de Zackary, 21 déc. 2026 19h02 EST : « Gèle et lance
§8.127 (CPTAC-3 sous CLDN18/REG4, 402 runs) ». Préparé le 21 déc.
après-midi en brouillon (`PROTOCOL_8127_cptac_loupes_BROUILLON.md`,
SHA-256 `bc429e9b37b7a3a0a284d54873005764c269629c4da27c69c1e1dabc629cf3f0`,
conservé intact) ; le présent fichier est la version gelée, écrite
avant tout run §8.127. Aucun run lancé au moment du gel ; le seul
artefact construit avant le gel est le nul de porte (graine 27001,
§2), construction déterministe du builder gelé, pas un run.

## En langage simple d'abord

CPTAC-3, la 21e paire, a donné NON quand on ordonne les 161 tumeurs
par KRAS (§8.126 : réel 0,1832, médiane des nuls 0,1769, 0/200 sous
le plancher). Mais §8.125 vient de montrer que 5 des 6 anciennes
paires NON deviennent SOLIDE quand on change de loupe (CLDN18 ou
REG4 au lieu de KRAS) : leur NON était une propriété de la loupe
KRAS, pas de la cohorte.

§8.127 pose la même question à CPTAC-3, la seule paire NON jamais
regardée sous une autre loupe : **son NON est-il une propriété de
la loupe KRAS ?** Si CLDN18 donne SOLIDE, le NON de §8.126 disait
« l'ordre KRAS ne porte pas de pas dans CPTAC-3 », pas « CPTAC-3
n'a pas de structure ». Si les deux loupes donnent NON, CPTAC-3
rejoint GDC_ORGANOID comme NON robuste aux trois loupes — la
frontière du signal devient plus nette, ce qui est aussi une
réponse utile. Dans les deux cas, on apprend quelque chose de
tranché. Le registre ordinaire (8/21) ne change pas : ce sont des
rotations sur une paire existante, comme §8.125.

## 0. Question gelée

Les verdicts NON sont-ils une propriété de la loupe KRAS, pour la
21e paire CPTAC-3 (161 cas, NON §8.126, jamais rotée) ? Bras
primaire CLDN18, bras couple apparié REG4, cible PGC sur les deux
rotations (même construction que §8.125).

## 1. Rotations — 2 rotations

| r | contrôle | n | réel KRAS (§8.126) | CSV de rotation (SHA-256) |
|---|----------|---|--------------------|----------------------------|
| 0 | CLDN18 | 161 | 0,1832 (rang 117/201, 0/200) | `pdac_8127_cptac_rot_CLDN18.csv` (`d85f4e7b8f3eb27c27d5a6837ad44c3c0144de1f2e8dbf5e74bcd5c0bded7366`) |
| 1 | REG4 | 161 | idem | `pdac_8127_cptac_rot_REG4.csv` (`e1a7e4e6ebd763e0390d09b4ccd2e5f29c70e9765d255917bd6cffc021c37fb5`) |

Source : `pdac_8126_cptac_fluxes.csv` (SHA-256
`6755ade8c72c1cb1fe7f82f549808fdc422b5be705f6d986e39d89c8b2ffef73`,
161 cas, 12 flux + step KRAS, 0 manquante — revérifié au gel).

Construction (mécanique §8.122/§8.123/§8.125 répliquée) : colonne 0
= le contrôle (valeurs réelles), lignes ordonnées par le contrôle
croissant (tri stable : à valeurs égales, l'ordre d'origine
KRAS-step est conservé), puis les 11 autres flux dans l'ordre v4
d'origine. Le contrôle n'apparaît qu'une fois, jamais analysé.
Aucune valeur recalculée, imputée ni mise à l'échelle. Builder
reproductible `build_rotations_8127.py` (SHA-256
`07e76749e906e94be0e056c84b767ccfa6d52d2a7b4d8fc1f339291a11d81f23`) :
régénération vérifiée au gel, octet à octet identique aux CSV
préparés (format %.4f + CRLF). Manifeste `rotations_8127_sha.json`
(SHA-256
`03e10f28f62c051e6274fb6522cb93fdf12a5b07554ca2c0d33e8efed5415bbb`).
Vérifications passées au gel : SHA source conforme, ordre
croissant, 161 lignes, 0 valeur manquante, multiset des lignes
analysées identique à la source, reconstruction par tri stable
exacte ligne à ligne, cible PGC première colonne analysée sur les
2 rotations, SHA des CSV conformes au manifeste de préparation.

**Égalités du contrôle (limite nommée)** : CLDN18 0 égalité sur
161 valeurs ; REG4 1 valeur égale (0,0 TPM) sur 3 lignes, soit
2 lignes en double au sens du manifeste de préparation — tri
stable, ordre KRAS conservé sur ces lignes, comme §8.125.

## 2. Runs, graines, lieux

- Pipeline v6.2 `universal_v6.2.0_cohen.py` SHA-256
  `f07567c48a5625060c6c4dd7dbed3dd2df915b5c24c91ed6e8a4b735e5ec3abf`
  (inchangé, aveugle à T/Tc) ; builder de nuls gelé
  `build_null_894.py` SHA-256
  `298a7791b3c91cd4f9f4d49a077d0ffc5ed686fa43124be3168b2195fa3ce683`.
  Les deux empreintes revérifiées au gel : conformes.
- **Réels** : 1 run v6.2 fast par rotation (2 réels), en local.
- **Nuls** : 200 par rotation. **Graines fraîches** : r0
  27001–27200, r1 27201–27400 (sans recouvrement avec §8.124
  22001–22603, §8.125 23001–25412, §8.126 26001–26210).
- **Lieux** : GitHub Actions 195 graines par rotation (r0
  27006–27200, r1 27206–27400) + ancre locale 5 graines par
  rotation (r0 27001–27005, r1 27201–27205 ; 10 runs) + 2 réels
  locaux. Volume total : **402 runs** (2 réels + 400 nuls ; 390
  GitHub + 12 locaux). Même partage que §8.125.
- **Blocs GitHub de 5 graines** (leçon r1 §8.125 : un bloc de 15
  dépassait le timeout de 3 h deux fois ; les blocs de 5 prenaient
  9–14 min mesurés). 39 blocs par rotation (b0–b38), une matrice
  de 78 jobs, sous la limite GitHub 256. Artefacts
  `nulls-8127-r{0,1}-b{0..38}`, rétention 7 jours.
  Workflow `pipeline-nulls-lot-8127-cptac-loupes.yml`,
  déclenchement manuel uniquement, `timeout-minutes: 180` par job.
- **Porte d'équivalence** avant la matrice (job `porte`) : SHA du
  pipeline, du builder et des 2 CSV vérifiés sur le runner ; nul
  r0 graine 27001 reconstruit sur le runner et comparé au SHA
  local gelé
  `d2f23e975afd99fd4675c521dd87056bcefbfc05a37a8721f03f34d65661b42f`
  (`pdac_8127_cptac_rot_CLDN18_nul_s27001.csv`, construit au gel
  par le builder gelé). Écart ≠ 0 → STOP, aucun nul lancé.
- **Ancre locale** : lanceur `run_lot_8127.sh` reprenable (saute
  tout run dont `master_results.json` existe ET est un JSON
  valide ; un master tronqué/invalide est renommé
  `_TRONQUE_<date>` et le run relancé — leçon quota §8.124–§8.126),
  jamais d'écrasement d'un dossier de run, chemins absolus
  `/home/hatch`, journal `lot_8127.log`, renice 10 (le pilote TLog
  tourne en parallèle à 2 travailleurs), 2 travailleurs. Exit 0
  exigé par run ; échecs journalisés, jamais masqués.

## 3. Lecture gelée (écrite avant les runs)

- **Verdict par rotation** : règle §8.93 §4 inchangée, plancher
  0,07 — SOLIDE si réel > p95 des 200 nuls ET ≥ 95 % sous le
  plancher ; FRAGILE si réel > médiane mais ≤ p95, ou 50–95 % ;
  NON si réel ≤ médiane ou < 50 %. Percentile linéaire numpy,
  rang /201. maxsep juge, MC secondaire seulement, jamais seul.
- **Lecture principale** : CPTAC-3 NON→SOLIDE sous CLDN18 (bras
  primaire) = son NON §8.126 était une propriété de la loupe KRAS
  (descriptif, registre inchangé) ; NON sous CLDN18 et REG4 = NON
  robuste aux trois loupes, deuxième paire de ce type après
  GDC_ORGANOID (§8.125) ; FRAGILE intermédiaire = la loupe déplace
  le verdict sans le renverser franchement. REG4 = comparaison de
  loupe appariée. Aucun consensus exigé ; seuils et F1/F2 lus en
  chaîne causale contre le seuil KRAS connu (§8.126 : réel 0,1832,
  écart réel−médiane +0,0063).
- **Limites nommées d'avance** : CPTAC-3 est whole-transcriptome
  bulk FF treatment-naive — contrairement aux paires NON de
  §8.125 (microarrays, organoïdes, capture exome), la plateforme
  n'y est pas un confondant candidat évident ; un NON robuste ici
  pèserait donc plus lourd qu'un NON microarray. Non-chevauchement
  patient non prouvable entre systèmes d'ID (limite §8.126
  inchangée) ; 161 cas GDC contre 140 tumeurs dans Cao 2021.
  Deux rotations, comparaisons multiples descriptives, aucun
  claim FWER.
- **Registre ordinaire inchangé (8/21) quel que soit le
  résultat.** Analyse uniquement, jamais prédiction ; le seuil ne
  prédit pas la réponse thérapeutique (§8.112, non retesté).
- Batterie complète par rotation (seuils sur tous les flux, F1/F2
  avant/après, Delta, L7a/L7b, falsification, Q1–Q6, 29
  estimateurs, 4 tests de bruit — extraits quand le JSON les
  porte, sinon nommés non extractibles).

## 4. Extraction et vérification

- maxsep = `run_pipeline.threshold_metadata.threshold_optimization.best_config.metrics.max_separation`.
  MC secondaire = 0,3·s_norm + 0,3·stability + 0,2·robustness +
  0,2·sharpness.
- `extract_8127.py` gelé avant les runs (phases `github` et
  `final`, mécanique §8.125) : inventaire SHA-256 des 78 zips
  d'artefacts, extraction en flux, identité de chaque run vérifiée
  (control, target=PGC, n_samples=161), refus de tout lot
  incomplet (2 réels + 2×200 nuls = 402 scores), verdicts règle
  §8.93 §4, lecture gelée §3, compagnons Spearman contre le
  contrôle, comparaison `step` §8.126 réutilisée (aucun re-run
  KRAS). Sorties : `extraction_8127.json`,
  `extraction_8127_github.json`, `artefacts_8127_sha.json`,
  `table_8127_rotations.csv`, `table_8127_400nuls.csv`.
  Écart nommé par rapport au précédent : les dossiers de
  téléchargement des artefacts n'existent pas encore au gel ;
  l'extraction les découvre par motif `nulls-8127-r*-b*.zip` sous
  `~/workspace/browser_downloads/sess-*/` et refuse tout doublon
  ou absent.
- `verify_8127_independent.py` gelé avant les runs : recomputation
  indépendante depuis les sources primaires (zips + dossiers
  locaux), percentile linéaire manuel, règle §8.93 §4
  réimplémentée depuis le texte, `step` contre transcription
  indépendante ; **écart 0 exigé** (tolérance 1e-12 nommée pour le
  percentile manuel contre numpy). Sortie `verification_8127.json`.
- Section `section_8.127_cptac_loupes.md` + `PROVENANCE_8127.md`
  après les runs ; fusion/PDF/poussées/Release seulement sur le
  mot de Zackary.

## 5. Coût estimé (mesuré, pas promis)

Base mesurée §8.125 : blocs GitHub de 5 graines en 9–14 min ;
lot local de 15 runs en 1 511 s (~100 s/run). Pour §8.127 :
390 runs GitHub en matrice parallèle (ordre de grandeur 1–2 h
de mural, comme les lots §8.124–§8.126) + ancre locale 12 runs
(~20 min). Aucun argent ; coût = calcul et vérification.
Contention nommée : le pilote TLog v2.2 tourne en local à
2 travailleurs — l'ancre locale §8.127 (12 runs courts, renice 10)
le ralentira brièvement ; le lot GitHub, lui, ne le touche pas.

## Provenance

- Données : NCI Genomic Data Commons, projet CPTAC-3, RNA-seq
  STAR-Counts TPM GENCODE v36, 161 cas primaires FF
  treatment-naive ; Cao L. et al., Cell 2021, PMID 34534465,
  DOI 10.1016/j.cell.2021.08.023. Détail complet :
  `PROVENANCE_8126.md` — nature des lignes : mesures
  instrumentales TPM telles que déposées, sans re-transformation ;
  `step` = rang KRAS calculé par le constructeur §8.126.
- CSV source SHA-256 `6755ade8…f73` ; rotations construites le
  21 déc. 2026 par tri stable sur le contrôle (préparation
  après-midi, régénération au gel identique octet à octet), SHA
  §1 ; manifeste `rotations_8127_sha.json`.
- Ce qui manque au gel : aucun run §8.127 n'existe encore ; les
  verdicts, l'extraction et la section sont à produire après les
  runs, sous ce protocole gelé.
