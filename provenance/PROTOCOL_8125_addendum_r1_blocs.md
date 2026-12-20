# §8.125 — Addendum gelé : complétion de la rotation r1 (bloc b7)

**Date du gel : 20 décembre 2026. Décision de Zackary Drasse-Ménard,
20 décembre 2026, 11 h 53 EST : « Fait les 2 première que tu propose
le faire en local et en bloc plus petit sur git »** (les deux voies :
production locale des 15 nuls manquants ET production GitHub en blocs
plus petits). Cet addendum est gelé avant tout nouveau run. Il ne
modifie ni le protocole §8.125 (`PROTOCOL_8125_rotations_non.md`,
SHA-256 `8bc4816c9d3b0bf356432b71c2a3daaba3ecab821ab5458a14d7a3eb0436acca`),
ni la règle de verdict §8.93 §4, ni aucun verdict déjà rendu. Il ne
concerne que l'exécution des 15 nuls manquants de la rotation r1.

## 1. Fait déclencheur (mesuré, nommé)

Le job GitHub Actions `nulls-a (1, 7)` du run 50515535693 (rotation
r1, GSE62452 sous contrôle CLDN18, bloc 7, graines 23311–23325) a été
annulé deux fois par le `timeout-minutes: 180` du workflow gelé :

- essai 1 : démarré 2026-12-19T19:13:32Z, annulé 2026-12-19T22:13:47Z
  (3 h) ;
- essai 2 (relance « Re-run failed jobs » sur le go de Zackary du
  20 décembre 2026, 07 h 49 EST) : démarré 2026-12-20T12:50:09Z,
  annulé 2026-12-20T15:50Z, durée affichée 3 h 0 min 14 s, annotation
  « The job has exceeded the maximum execution time of 3h0m0s »,
  étape « Construire et lancer les nuls du bloc (v6.2 fast) »
  interrompue après 2 h 58 min 19 s.

Le bloc de 15 nuls dépasse 3 heures sur les runners GitHub pour cette
rotation. Aucun artefact `nulls-8125-r1-b7` n'existe. La rotation r1
reste à 185/200 nuls, sans verdict gelé (extraction
`extraction_8125.json` SHA
`7b8f7089c86f4c2fceaad1d38ce8895e3aed789b69f743b4f1294e17b5388489`,
2 397 scores, vérification indépendante écart 0).

## 2. Ce qui ne change pas

- Rotation r1 : paire GSE62452 (n = 69), contrôle CLDN18, cible PGC,
  CSV `pdac_8125_gse62452_rot_cldn18.csv` SHA-256
  `ec4dd710eb4284fe7f43643dd4f1d990617d4a70d80053b07395ec393fc56972`.
- Graines manquantes : 23311–23325 (15 nuls), inchangées.
- Constructeur de nuls : `build_null_894.py` SHA-256
  `298a7791b3c91cd4f9f4d49a077d0ffc5ed686fa43124be3168b2195fa3ce683`,
  `--control CLDN18`.
- Pipeline : `universal_v6.2.0_cohen.py` SHA-256
  `f07567c48a5625060c6c4dd7dbed3dd2df915b5c24c91ed6e8a4b735e5ec3abf`,
  `--mode fast`, déterministe.
- Score : maxsep primaire, MC secondaire, règle de verdict §8.93 §4
  (plancher 0,07), inchangés.
- Le réel r1 (0,5094) et les 185 nuls déjà produits ne sont pas
  recalculés.

## 3. Voie A — production locale (écart de lieu nommé)

Les 15 nuls 23311–23325 sont produits sur la machine locale avec le
même constructeur, les mêmes graines et le même pipeline que l'ancre
locale §8.125 (72 runs, terminée le 2026-12-20T07:01:01Z). Lanceur
reprenable `run_lot_8125_r1b7.sh`, sorties
`results_fast_v62_8125_r1_gse62452_rot_cldn18_nul_s<graine>`, journal
`lot_8125_r1b7.log`. Les CSV de nuls sont déterministes : la porte
d'équivalence du protocole §8.125 a déjà établi l'identité octet à
octet entre nul reconstruit sur runner et nul local (r0 s23001).

## 4. Voie B — production GitHub en blocs de 5 (nouveau workflow)

Workflow `pipeline-nulls-lot-8125-r1-blocs.yml`, déclenchement manuel
uniquement. Porte : empreintes du pipeline, du constructeur et du CSV
r1, plus reconstruction du nul ancre r1 s23201 comparée au SHA local
gelé `23a4c036f80cdccbe8b946a961c8ac7a30cee0d0c544e998a808c047bb9fd6f2`.
Matrice : 3 jobs de 5 nuls — b7a graines 23311–23315, b7b graines
23316–23320, b7c graines 23321–23325. `timeout-minutes: 180`
inchangé. Artefacts `nulls-8125-r1-b7a`, `nulls-8125-r1-b7b`,
`nulls-8125-r1-b7c` (master_results.json.gz, rétention 7 jours).

## 5. Règle d'entrée dans la fusion (gelée)

1. Si les deux voies produisent les 15 scores : concordance vérifiée
   score par score (égalité bit à bit attendue, pipeline déterministe
   et nuls identiques). Les scores GitHub entrent dans la fusion
   (lieu de production conforme au protocole gelé) ; les scores
   locaux servent de preuve de concordance. Tout écart est nommé et
   bloque la fusion jusqu'à explication.
2. Si la voie GitHub échoue de nouveau (annulation, échec) : les
   scores locaux entrent dans la fusion, avec l'écart de lieu nommé
   dans la section §8.125 et la provenance (précédent : run
   complémentaire §8.120, nuls identiques octet à octet).
3. Fusion cible : 2 412 scores (12 réels + 2 400 nuls). Verdict r1
   par la règle §8.93 §4. Vérification par le vérificateur gelé
   2 412 (`verify_8125_independent.py`, intact) : écart 0 exigé.
4. Mise à jour : `section_8.125_rotations_non.md` (verdict r1 inséré
   sans réécrire les 11 autres verdicts), `table_8125_rotations.csv`,
   table des nuls renommée `table_8125_2400nuls.csv` (2 400 lignes,
   conforme au protocole §5), `PROVENANCE_8125.md` (exécution des
   deux voies, annulations, concordance, écart de lieu si applicable).

## 6. Limites nommées

- Le temps de calcul local partage la machine avec le pilote TLog
  v2.2 (2 travailleurs) : les durées murales locales seront allongées
  par la contention ; cela n'affecte pas les scores (déterministes).
- Un bloc GitHub de 5 nuls est estimé à environ un tiers du bloc de
  15 (mesuré > 180 min pour 15, soit > 12 min par nul en moyenne sur
  runner pour cette rotation) : l'estimation reste une estimation,
  le timeout de 180 min reste la borne.
- Aucune graine nouvelle, aucun nouveau tirage : les graines
  23311–23325 sont celles du gel initial.

## 7. Provenance

Protocole parent : `PROTOCOL_8125_rotations_non.md` (SHA ci-dessus).
Section : `section_8.125_rotations_non.md` SHA
`db5bc5e69195bd3c3d7941c29996847b2c425b590d90597a1719e4401a1a11ee`
(état 11 verdicts). Run annulé :
https://github.com/FindPrint/tlogNext-cancer-pdac/actions/runs/50515535693
(essais 1 et 2, job `nulls-a (1, 7)` id 156218205240 à l'essai 2).
Décision : Zackary Drasse-Ménard, 20 décembre 2026, 11 h 53 EST.
