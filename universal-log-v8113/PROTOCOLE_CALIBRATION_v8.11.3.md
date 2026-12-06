# Protocole de calibration MaxT v8.11.3 — à geler avant lancement

Provenance : préparé par TagPrint le 5 déc. 2026. Code visé :
`Universal_Log_V8_11_3_Agents_Monolith_0_9z4q.py`, 14 304 lignes,
SHA-256 67cf9b4d17271b11cda32de00a67a9b975657a82f1ea22faf17b2197c77cacda.
Self-test mesuré ici : 112/112 sans pyarrow (repli CSV), 95 s. p_MaxT d'essai identiques v8.10.7/v8.11.3 sur le contrôle fait (0,5 et 0,05) : le changement de version invalide les checkpoints par provenance, pas les graines ni les agents.
Temps par essai mesurés ici : n=300, 99 substituts ≈ 7,4 s séquentiel ;
199 substituts ≈ 16 s ; gain 2 processus 1,37×, p identiques au bit près.

Règle : aucun paramètre ne change après le premier run d'une phase.
Tout écart au protocole est écrit dans le rapport, pas corrigé en silence.
MaxT est une loupe de calibration ; le verdict reste la batterie entière.

## Phase A — re-pilote (comparabilité assumée différente)

- Systèmes H0 : white_noise, ar1_085. n=300, 30 graines, 99 IAAFT, graine
  maîtresse 42, alpha rapportés 0,01 / 0,03 / 0,05, alpha principal 0,03.
- But : refaire le pilote v8.10.5 sous les définitions v8.11.3 (LZ/Box
  redéfinis en v8.10.6, graines stables en v8.11.3). Les p ne sont pas
  attendues égales à v8.10.5 ; toute comparaison est descriptive.
- Temps estimé ici : ~7 min séquentiel, ~5 min en 2 processus.
- Aucun critère de passage : phase descriptive, publiée telle quelle.

## Phase B — calibration étendue

- Systèmes H0 : white_noise, ar1_085, ar2_osc, arma11.
  (pink_noise gaussien en bras séparé optionnel, même taille, étiqueté à part.)
- n=300, 200 graines/système, 199 IAAFT, graine maîtresse 42.
- Bras taille : white_noise et ar1_085 à n=100 et n=800, 50 graines,
  199 IAAFT chacun.
- Temps estimé ici : bras principal ~3,6 h séquentiel / ~2,6 h en
  2 processus ; bras taille ~37 min séquentiel. Découpage GitHub Actions
  possible par système, checkpoints par essai, provenance code+env incluse
  (la reprise exige même code et même environnement : le dire dans le rapport).
- Critères écrits avant run, par système H0, alpha principal 0,03 :
  1. borne supérieure Wilson 95 % du taux de rejet MaxT ≤ 0,055
     (contrôle de l'erreur familiale ; un taux conservateur sous alpha
     est acceptable et nommé, il coûte de la puissance, pas de la validité) ;
  2. taux d'échec du protocole < 2 % ;
  3. rétention des substituts communs rapportée par essai, médiane ≥ 0,95 ;
  4. taux de rejet ajusté MaxT par agent rapporté pour les 28 agents
     calibrables, aucun critère individuel en phase B.
- Si un système échoue au critère 1 : publié comme tel, pas de relance avec
  d'autres graines pour « repasser » ; la suite est une hypothèse nouvelle
  (quel agent pilote, quelle structure) testée en phase C.

## Bras puissance (séparé, jamais mélangé au taux de faux positifs)

- Systèmes H1 : lorenz63, henon, garch11. n=300, 50 graines, 199 IAAFT.
- Rapporté : taux de rejet MaxT par système, agent pilote le plus fréquent.
- Aucun seuil de passage gelé en phase B ; sert de référence pour la phase C.
- sine_pure/quasiperiodic/multiharmonic : rôle H0_spectral_preserving sous
  IAAFT, exclus des deux bras ci-dessus tant que leur interprétation n'est
  pas tranchée par Zackary.

## Phase C — confirmatoire (après verdict phase B)

- 1 000 graines × 199 substituts sur les systèmes H0 de la phase B,
  critère resserré à geler après B mais avant C (borne Wilson attendue
  ±1,1 pt autour du taux). Bras 999 substituts seulement si les p
  individuelles BH/Holm à alpha 0,03 doivent être tranchées (B ≥ 933).
- Exécution en lots GitHub Actions avec checkpoints ; agrégation vérifiée
  par relecture des essais, écart 0 exigé entre résumé et essais bruts.

Profil de conservation : phase A fast_exploration ; phases B, Bn et P full_scientific (distributions nulles conservées, table surrogate_results exportée).

## Sorties par phase

Checkpoints JSON par essai, résumé JSON, export Parquet (ou CSV si moteur
absent, statut nommé) : calibration_trials, calibration_agent_observations
(table longue, 29 lignes/essai), calibration_summary, manifest avec
code_sha256 et empreinte d'environnement. Rapport avec provenance complète :
code, graines, systèmes, rôles H0/H1, échecs, ce qui manque.
