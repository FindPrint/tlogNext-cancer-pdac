# Provenance §8.129 — GDC_ORGANOID en profondeur (10 rotations restantes)

Gel : 22 déc. 2026, sur le mot de Zackary (06h09 EST). Protocole :
`PROTOCOL_8129_gdc_profondeur.md` (SHA-256
`e437d9b09f23dbcd80a41dbbcf6fcf5475e84bffd495a1a2bdcf9de12649f71a`). Aucun run §8.129 au moment de
l'écriture ; ce fichier sera complété après les runs (exécution,
verdicts, incidents nommés).

## Source des données

- Dépôt : NCI Genomic Data Commons (GDC), projet
  `ORGANOID-PANCREATIC` (Human Cancer Models Initiative / Next
  Generation Cancer Models). RNA-seq STAR Counts, GENCODE v36,
  valeurs `tpm_unstranded` telles que fournies par GDC, sans
  renormalisation, sans transformation log, sans imputation.
- Cohorte : 44 fichiers Tumor (38 cas, diagnostic « Adenocarcinoma,
  NOS » ; 3 cas multi-fichiers : 2, 3 et 4 fichiers — 9 lignes sur
  44, dépendance partielle déclarée, unité gelée = fichier) ;
  11 fichiers Normal exclus. Détail complet : §8.85
  (`section_8.85_gdc_mucl3.md`, `PROTOCOL_gdc_mucl3_885.md`) et
  `PROVENANCE_8125.md`.
- Nature des lignes : organoïdes tumoraux dérivés de patients —
  pas des tumeurs primaires, pas de micro-environnement tumoral.
  Chaque ligne = un fichier de quantification. Valeurs = mesures
  instrumentales TPM telles que déposées ; `step` = rang KRAS
  (0..43) calculé par le constructeur §8.85.
- Flux : PGC, REG4, CLDN18, MUC17, MUCL3 (ex-DPCR1,
  `ENSG00000168631.13`, remappage nommé §8.85 — DPCR1 absent
  44/44), CR2, KRT20, MUC2, GSTM1, CEACAM5, CLCA1, MUC16.
  Contrôle du registre : KRAS (axe, jamais un flux analysé).

## Fichiers et empreintes (au gel)

- Source : `pdac_885_gdc_organoid_fluxes.csv`, SHA-256
  `a83b98175bdbc33525ba8a175aa898504d2cc44125b891d0902c6c6c26345eaf`
  (source §8.125 r3/r9, sans ambiguïté : un seul CSV candidat).
- Rotations : 10 CSV `pdac_8129_gdc_organoid_rot_<controle>.csv`,
  SHA dans le protocole §1 et `rotations_8129_sha.json`
  (SHA-256 `55b7ec9e29b554d835123e8780216025e054da0a1e5cd6b359ce039ba2e4baf3`).
  Construction 22 déc. 2026 par tri stable sur le contrôle
  (`build_rotations_8129.py`, SHA-256
  `94e9ad28cfd2d32bb4790a337344d4f625d0b566b2bd6ac3e9fb1a7efe7d98a1`),
  régénération octet à octet vérifiée au gel.
- Pipeline v6.2 SHA-256
  `f07567c48a5625060c6c4dd7dbed3dd2df915b5c24c91ed6e8a4b735e5ec3abf` ;
  builder de nuls 894 SHA-256
  `298a7791b3c91cd4f9f4d49a077d0ffc5ed686fa43124be3168b2195fa3ce683`
  (permutation des lignes de flux analysés, contrôle inchangé).
- Porte : nul r0 graine 28001
  `pdac_8129_gdc_organoid_rot_pgc_nul_s28001.csv`, SHA-256
  `f69eb278502a1274d3fc7a0896abed4ff46cea020ca584765c36c713029e555c`.
- Workflow `pipeline-nulls-lot-8129-gdc-profondeur.yml` SHA-256
  `4f4bf56e5f6e105ffb02c862285f597712d2aa7a88ffc86dcff73f5a23ae6160` ;
  lanceur `run_lot_8129.sh` SHA-256
  `acecde9e3c58b33e297717d7dedc0604b44322f5ffba000e688b13174b1e7e12` ;
  extraction `extract_8129.py` SHA-256
  `2ecb5f5d37af0b4cb6f267721793cd81fd9a4096750ba98640b79e172b7b175f` ;
  vérificateur `verify_8129_independent.py` SHA-256
  `146309f5087533d2a1e4912b11f89241fb86171d8ad3e01fb9846861cbea7604` ;
  diagnostics `diagnostics_8129.py` SHA-256
  `ea9d5e7d85644ee60b1a2a800c9efc2f88aab0f7791e9a4758cbf2be63cb4a5d`.

## Réutilisé, aucun re-run

- KRAS (registre) : réel 0,2542, rang 171/201, 24,0 % sous
  plancher, NON.
- CLDN18 (§8.125 r3) : réel 0,2628, médiane 0,2027, p95 0,2798,
  rang 187/201, 38,0 %, MC ≥ réel 21/200, NON.
- REG4 (§8.125 r9) : réel 0,2630, médiane 0,2038, p95 0,2797,
  rang 179/201, 40,5 %, MC ≥ réel 15/200, NON.

## Ce qui manque / limites

- Aucun run §8.129 encore ; verdicts, extraction, diagnostics et
  section à produire après les runs.
- Organoïdes ≠ patients ; n=44 fichiers / 38 cas, dépendance
  partielle ; égalités fortes CLCA1 (35/44 lignes) et GSTM1
  (16/44) bornent ces rotations ; MUCL3 ex-DPCR1 nommé ;
  comparaisons multiples descriptives, aucun claim FWER ;
  registre 8/21 inchangé quel que soit le résultat.

## Complétion après les runs — 22 décembre 2026

Ajoutée après les runs, avant publication combinée §8.128+§8.129
(go Zackary 22 déc. 2026, 10 h 52 EST). Le texte de lancement
ci-dessus est conservé tel quel ; cette section le complète.

- Runs : 2 010/2 010. GitHub Actions run 51043557171
  (https://github.com/FindPrint/tlogNext-cancer-pdac/actions/runs/51043557171),
  succès 391/391 jobs (porte + 390 blocs), 390 artefacts
  téléchargés 390/390 ; ancre locale 60/60 (10 réels + 50 ancres),
  tuée ≥5 fois par redémarrages machine, relancée en reprenable,
  0 run valide perdu.
- Extraction : `extraction_8129.json` SHA-256
  `128c0241215f016f82528d9c85a8566ad75259e52d84dcec3a3e646832965bb5`
  (2 010 scores) ; vérification indépendante
  `verification_8129.json` SHA-256
  `f37fa0d27782aedcf053e9c91724ce4a6a1842f5f7ddaef7004b99140b5dc069`,
  écart 0 ; diagnostics gelés `diagnostics_8129.json` SHA-256
  `441d6cd7a02e1e501ea5c36a39dd0226ac060013b460d143df742c36e63fdc68`.
- Verdicts (règle gelée §8.93 §4) : 1 SOLIDE (MUC17, réel 0,3474,
  rang 201/201, 194/200 sous plancher), 2 FRAGILE (MUCL3 rang
  200/201, MUC16 rang 191/201), 7 NON ; bilan 12 loupes
  1 SOLIDE / 2 FRAGILE / 9 NON ; lecture gelée : GDC rejoint les
  paires basculées ; registre 8/21 inchangé ; analyse seulement.
- Section : `section_8.129_gdc_profondeur.md` SHA-256
  `efbf82c3ca3c85e3bcbef5209b0e495be9556b562e016b859fa347bf3f2491ec`
  (531 lignes) ; synthèse §8.128 mise à jour avec ce verdict,
  SHA-256 `4f195f127f393b0960f9bfb029d0b821daf1b0b0a570249aa9a0cd236255fdac`
  (397 lignes) ; traduction EN vague 21 vérifiée 0 différence.
- Ce qui manque : fusion livre blanc, PDF, archive checkpoints
  finale, poussées et Release — au parent, sur le mot de Zackary
  déjà donné pour la publication combinée.
