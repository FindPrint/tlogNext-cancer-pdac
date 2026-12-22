# §8.129 (GELÉ le 22 décembre 2026) — GDC_ORGANOID en profondeur : les 10 rotations restantes

Gel sur le mot de Zackary, 22 déc. 2026 06h09 EST : « GDC_ORGANOID
en profondeur : la seule paire NON robuste aux trois loupes —
comprendre pourquoi elle résiste dirait quelque chose de réel sur la
limite de l'instrument. » Écrit avant tout run §8.129 ; aucun run
lancé au moment du gel. Le seul artefact construit avant le gel est
le nul de porte (graine 28001, §2), construction déterministe du
builder gelé, pas un run.

## En langage simple d'abord

Six des sept paires qui ne montraient rien sous la loupe KRAS
montrent un pas net sous CLDN18 ou REG4 (§8.125, §8.127). Une seule
résiste aux trois loupes : GDC_ORGANOID, 44 organoïdes. Ses réels
sous CLDN18 (0,2628) et REG4 (0,2630) sont au-dessus des médianes
des nuls (~0,203) mais sous les p95 (~0,280) : un signal faible ou
absent, pas un NON au plancher.

§8.129 regarde GDC_ORGANOID sous les 10 loupes restantes — chaque
flux en colonne de contrôle à tour de rôle, comme §8.122. Si au
moins une loupe donne SOLIDE, la structure existe et la question
devient quelle loupe la porte. Si les 10 donnent NON, c'est un NON
robuste aux 12 loupes : la limite est alors soit l'instrument, soit
la cohorte (44 organoïdes, pas des patients, égalités fortes sur
certains flux) — ce test seul ne tranche pas entre les deux, et le
dire fait partie du protocole. Le registre ordinaire (8/21) ne
change pas : rotations sur une paire existante, lecture descriptive.

Écart nommé vs le brief de construction : 12 flux − CLDN18 − REG4
(déjà faits §8.125) = **10 rotations restantes**, pas 9 (KRAS est
l'axe du registre, jamais un flux). Le design complète les 12 loupes.

## 0. Question gelée

GDC_ORGANOID (44 organoïdes, NON sous KRAS au registre, NON sous
CLDN18 §8.125 r3, NON sous REG4 §8.125 r9) montre-t-elle un pas
sous l'une des 10 loupes restantes ? Cible PGC, sauf rotation PGC
où le cas diagonal bascule sur REG4 (précédent §8.122, signalé par
le pipeline).

## 1. Rotations — 10 rotations

Source unique, sans ambiguïté : `pdac_885_gdc_organoid_fluxes.csv`
(SHA-256 `a83b98175bdbc33525ba8a175aa898504d2cc44125b891d0902c6c6c26345eaf`,
44 lignes, 12 flux dont MUCL3 ex-DPCR1 + step KRAS, 0 manquante —
revérifié au gel ; c'est la source §8.125 r3/r9, manifeste
`rotations_8125_sha.json`).

| r | contrôle | cible | distinctes/44 | valeurs égales (lignes) | CSV (SHA-256) |
|---|----------|-------|---------------|--------------------------|---------------|
| 0 | PGC | REG4 | 44 | 0 (0) | `pdac_8129_gdc_organoid_rot_pgc.csv` (`7111070b19a22949ace789643875bed4aa6440d49dc0f3601fef5f7cabbf0223`) |
| 1 | MUC17 | PGC | 40 | 1 (5) | `pdac_8129_gdc_organoid_rot_muc17.csv` (`6c58349666f2ed2121da60eebf478cd08b48e30cd1ac85e577bf6155748fcced`) |
| 2 | MUCL3 | PGC | 44 | 0 (0) | `pdac_8129_gdc_organoid_rot_mucl3.csv` (`dad09737fedf44eab372e57f0e5cecdd9ea710422a3f3a18965026e30a3d4abf`) |
| 3 | CR2 | PGC | 44 | 0 (0) | `pdac_8129_gdc_organoid_rot_cr2.csv` (`dc3d9c615d80c8c2d59168eb4a72be3e359b103bc8e799343963c34d4ac2601b`) |
| 4 | KRT20 | PGC | 44 | 0 (0) | `pdac_8129_gdc_organoid_rot_krt20.csv` (`ece3d1488b0c23633212aadde2bd03780bf9fe58c9d4e5bef2fcc5270b833d24`) |
| 5 | MUC2 | PGC | 44 | 0 (0) | `pdac_8129_gdc_organoid_rot_muc2.csv` (`8babf29b1c27e54e5de9c8c405b585781e17a22e62651880bfffeeb8fd768b08`) |
| 6 | GSTM1 | PGC | 29 | 1 (16) | `pdac_8129_gdc_organoid_rot_gstm1.csv` (`333fbbf74fc4ee33e7ead902b15b0a0a87d0c2b3357c1b5a0be777d975973be5`) |
| 7 | CEACAM5 | PGC | 44 | 0 (0) | `pdac_8129_gdc_organoid_rot_ceacam5.csv` (`7c0c3aa2f8d25526fb2719c18af598fb39d4554b983b26d5abcf691f3dd5c1f7`) |
| 8 | CLCA1 | PGC | 10 | 1 (35) | `pdac_8129_gdc_organoid_rot_clca1.csv` (`5393f1af6120f5b6fdec34a7fb45c704ff990d9144e3c360eb1334f579f40234`) |
| 9 | MUC16 | PGC | 41 | 2 (5) | `pdac_8129_gdc_organoid_rot_muc16.csv` (`757a910f84ea9ed0f0b3528109e6ad00051e14ce6c9e9d6fafd95eaa8c896eb0`) |

Construction (mécanique §8.122/§8.125 répliquée) : colonne 0 = le
contrôle (valeurs réelles), lignes ordonnées par le contrôle
croissant (tri stable), puis les 11 autres flux dans l'ordre v4
d'origine. Le contrôle n'apparaît qu'une fois, jamais analysé.
Aucune valeur recalculée, imputée ni mise à l'échelle. Builder
reproductible `build_rotations_8129.py` (SHA-256
`94e9ad28cfd2d32bb4790a337344d4f625d0b566b2bd6ac3e9fb1a7efe7d98a1`) :
régénération vérifiée au gel, octet à octet identique (10 CSV +
manifeste). Manifeste `rotations_8129_sha.json` (SHA-256
`55b7ec9e29b554d835123e8780216025e054da0a1e5cd6b359ce039ba2e4baf3`).
Vérifications passées au gel : SHA source conforme, ordre
croissant, 44 lignes, 0 valeur manquante, multiset identique à la
source, reconstruction par tri stable exacte ligne à ligne, cible
première colonne analysée sur les 10 rotations.

**Égalités du contrôle (limite nommée, forte ici)** : CLCA1 35/44
lignes à la même valeur (10 distinctes), GSTM1 16/44 (29
distinctes), MUC17 5/44, MUC16 5/44 ; PGC, MUCL3, CR2, KRT20, MUC2,
CEACAM5, CLDN18, REG4 : 0 égalité. Tri stable : sur les lignes en
égalité, l'ordre d'origine (step KRAS) est conservé — pour CLCA1,
l'axe de contrôle est presque constant sur 35 lignes, ce qui borne
ce que cette rotation peut montrer, quel que soit son verdict.

## 2. Runs, graines, lieux

- Pipeline v6.2 `universal_v6.2.0_cohen.py` SHA-256
  `f07567c48a5625060c6c4dd7dbed3dd2df915b5c24c91ed6e8a4b735e5ec3abf`
  (inchangé, aveugle à T/Tc) ; builder de nuls gelé
  `build_null_894.py` SHA-256
  `298a7791b3c91cd4f9f4d49a077d0ffc5ed686fa43124be3168b2195fa3ce683`.
  Empreintes revérifiées au gel : conformes.
- **Réels** : 1 run v6.2 fast par rotation (10 réels), en local.
- **Nuls** : 200 par rotation. **Graines fraîches** : rotation r :
  28001+200r .. 28200+200r (r0 28001–28200 … r9 29801–30000), sans
  recouvrement avec §8.124–§8.127 (dernier bloc 27001–27400).
- **Lieux** : GitHub Actions 195 graines par rotation
  (28006+200r .. 28200+200r) + ancre locale 5 graines par rotation
  (28001+200r .. 28005+200r ; 50 runs) + 10 réels locaux. Volume
  total : **2010 runs** (10 réels + 2000 nuls ; 1950 GitHub + 60
  locaux). Même partage que §8.125/§8.127.
- **Blocs GitHub de 5 graines** (leçon r1 §8.125). 39 blocs par
  rotation (b0–b38) ; matrice unique de 390 jobs interdite (limite
  GitHub 256) : deux matrices `nulls-a` (r0–r4) et `nulls-b`
  (r5–r9), 195 jobs chacune, `max-parallel: 20`. Artefacts
  `nulls-8129-r{0..9}-b{0..38}`, rétention 7 jours. Workflow
  `pipeline-nulls-lot-8129-gdc-profondeur.yml` (SHA-256
  `4f4bf56e5f6e105ffb02c862285f597712d2aa7a88ffc86dcff73f5a23ae6160`),
  déclenchement manuel uniquement, `timeout-minutes: 180` par job.
- **Porte d'équivalence** avant les matrices (job `porte`) : SHA du
  pipeline, du builder et des 10 CSV vérifiés sur le runner ; nul
  r0 graine 28001 reconstruit sur le runner et comparé au SHA
  local gelé
  `f69eb278502a1274d3fc7a0896abed4ff46cea020ca584765c36c713029e555c`
  (`pdac_8129_gdc_organoid_rot_pgc_nul_s28001.csv`, construit au
  gel par le builder gelé). Écart ≠ 0 → STOP, aucun nul lancé.
- **Ancre locale** : lanceur `run_lot_8129.sh` (SHA-256
  `acecde9e3c58b33e297717d7dedc0604b44322f5ffba000e688b13174b1e7e12`)
  reprenable (saute tout run dont `master_results.json` existe ET
  est un JSON valide ; master tronqué renommé `_TRONQUE_<date>` et
  run relancé), jamais d'écrasement, chemins absolus `/home/hatch`,
  journal `lot_8129.log`, renice 10 (pilote TLog en parallèle),
  2 travailleurs. Exit 0 exigé par run ; échecs journalisés.

## 3. Lecture gelée (écrite avant les runs)

- **Verdict par rotation** : règle §8.93 §4 inchangée, plancher
  0,07 — SOLIDE si réel > p95 des 200 nuls ET ≥ 95 % sous le
  plancher ; FRAGILE si réel > médiane mais ≤ p95, ou 50–95 % ;
  NON si réel ≤ médiane ou < 50 %. Percentile linéaire numpy,
  rang /201. maxsep juge, MC secondaire seulement, jamais seul.
- **Lecture principale** : au moins une rotation SOLIDE → la
  structure existe sous une autre loupe, GDC_ORGANOID rejoint les
  paires basculées et la question devient quelle loupe porte le
  pas ; aucune SOLIDE mais au moins une FRAGILE → les loupes
  déplacent le verdict sans le renverser franchement ; NON sous
  les 10 rotations → NON robuste aux 12 loupes (KRAS, CLDN18,
  REG4 + 10) : limite d'instrument ou de cohorte (n=44,
  organoïdes, égalités nommées §1), **non tranchée entre les deux
  sans nouveau test**. Aucun consensus exigé ; plusieurs seuils
  critiques peuvent se succéder en chaîne causale — seuils et
  F1/F2 lus en chaîne contre les seuils connus (KRAS réel 0,2542
  rang 171/201 ; CLDN18 0,2628 rang 187/201 ; REG4 0,2630 rang
  179/201). Ce qu'un SOLIDE ne voudrait pas dire : ni remède, ni
  prédiction de réponse thérapeutique (§8.112, non retesté), ni
  que la loupe SOLIDE est « la bonne » biologiquement. Ce qu'un
  NON partout ne voudrait pas dire : ni absence de structure dans
  les organoïdes en général, ni échec du pipeline sur les autres
  cohortes.
- **Diagnostics descriptifs gelés** (`diagnostics_8129.py`,
  SHA-256 `ea9d5e7d85644ee60b1a2a800c9efc2f88aab0f7791e9a4758cbf2be63cb4a5d`,
  aucun run supplémentaire) : par loupe (12 au total, KRAS/CLDN18/
  REG4 réutilisés) réel, médiane, écart réel−médiane, p95, rang,
  % sous plancher, verdict ; égalités par contrôle (12 flux) ;
  taille n=44 contre les cohortes basculées §8.125/§8.127
  (69–218), descriptif, aucune inférence causale n→verdict.
- **Limites nommées d'avance** : organoïdes dérivés de patients,
  pas des tumeurs primaires, pas de micro-environnement tumoral ;
  44 fichiers Tumor pour 38 cas (3 cas multi-fichiers, dépendance
  partielle, unité gelée = fichier, §8.85) ; n=44 proche du
  minimum v6.2 fast (40) ; égalités fortes CLCA1/GSTM1 (§1) ;
  MUCL3 ex-DPCR1 (remappage §8.85, nommé partout) ; 10 rotations,
  comparaisons multiples descriptives, aucun claim FWER.
- **Registre ordinaire inchangé (8/21) quel que soit le
  résultat.** Analyse uniquement, jamais prédiction.
- Batterie complète par rotation (seuils sur tous les flux, F1/F2
  avant/après, Delta, L7a/L7b, falsification, Q1–Q6, estimateurs,
  tests de bruit — extraits quand le JSON les porte, sinon nommés
  non extractibles ; falsification indisponible sous n=75, §8.85).

## 4. Extraction et vérification

- maxsep = `run_pipeline.threshold_metadata.threshold_optimization.best_config.metrics.max_separation`.
  MC secondaire = 0,3·s_norm + 0,3·stability + 0,2·robustness +
  0,2·sharpness.
- `extract_8129.py` gelé avant les runs (phases `github` et `final`, mécanique §8.127) : inventaire
  SHA-256 des 390 zips, extraction en flux, identité de chaque run
  (control, target selon rotation, n_samples=44), refus de tout
  lot incomplet (10 réels + 10×200 nuls = 2010 scores), verdicts
  §8.93 §4, lecture gelée §3, compagnons Spearman, comparaisons
  KRAS/CLDN18/REG4 réutilisées (aucun re-run). Sorties :
  `extraction_8129.json`, `extraction_8129_github.json`,
  `artefacts_8129_sha.json`, `table_8129_rotations.csv`,
  `table_8129_2000nuls.csv`. Dossiers de téléchargement découverts
  par motif `nulls-8129-r*-b*.zip` sous
  `~/workspace/browser_downloads/sess-*/`, doublon/absent refusés.
- `verify_8129_independent.py` gelé avant les runs :
  recomputation indépendante depuis les sources primaires,
  percentile linéaire manuel, règle §8.93 §4 réimplémentée,
  step contre transcription indépendante ; **écart 0 exigé**
  (tolérance 1e-12 nommée). Sortie `verification_8129.json`.
- Section `section_8.129_gdc_profondeur.md` + `PROVENANCE_8129.md`
  après les runs ; fusion/PDF/poussées/Release seulement sur le
  mot de Zackary.

## 5. Coût estimé (mesuré, pas promis)

Base mesurée §8.125/§8.127 : blocs GitHub de 5 graines en 9–14 min
(n=69–218) ; §8.127 : 78 jobs terminés en ~58 min de mural
(19h08–20h06 EST, max-parallel 20) pour n=161. Ici n=44, runs
plus courts, mais 390 jobs en deux matrices de 195 : ordre de
grandeur 2–4 h de mural GitHub. Ancre locale 60 runs renicés
derrière le pilote : ordre de grandeur 1–2 h. Aucun argent ; coût
= calcul et vérification. Contention nommée : le pilote TLog v2.2
tourne en local — l'ancre §8.129 le ralentira ; le lot GitHub ne
le touche pas.

## Provenance

- Données : NCI Genomic Data Commons, projet `ORGANOID-PANCREATIC`
  (Human Cancer Models Initiative / Next Generation Cancer
  Models), RNA-seq STAR Counts GENCODE v36, `tpm_unstranded` tels
  que fournis, 44 fichiers Tumor (38 cas), 11 Normal exclus ;
  détail §8.85 (`section_8.85_gdc_mucl3.md`) et
  `PROVENANCE_8125.md`. Nature des lignes : organoïdes dérivés de
  patients, mesures instrumentales TPM sans re-transformation ;
  `step` = rang KRAS du constructeur §8.85. MUCL3
  `ENSG00000168631.13` (ex-DPCR1, remappage nommé §8.85).
- CSV source SHA-256 `a83b9817…eaf` ; rotations construites le
  22 déc. 2026 par tri stable sur le contrôle, SHA §1 ;
  manifeste `rotations_8129_sha.json`.
- Ce qui manque au gel : aucun run §8.129 n'existe encore ; les
  verdicts, l'extraction, les diagnostics et la section sont à
  produire après les runs, sous ce protocole gelé.
