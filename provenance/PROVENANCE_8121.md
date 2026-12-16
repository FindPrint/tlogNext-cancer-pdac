# PROVENANCE_8121 — §8.121 Veille vopimetostat/daraxonrasib (14 décembre 2026)

**Projet :** PDAC — livre blanc v6.2, chantier §8.121
**Date de consultation de toutes les sources ci-dessous : 14 décembre 2026** (sauf mention contraire)
**Période vérifiée :** du 5 décembre 2026 (§8.114) au 14 décembre 2026
**Nature du chantier :** veille documentaire, contrôle ponctuel (modèle checkpoint §8.107/§8.114 ; aucun cron/hook créé). Aucune donnée mesurée ici, aucun run du pipeline. Tous les faits cliniques sont externes, trouvés dans les registres, communiqués et sources réglementaires, pas prédits par le pipeline. Aucune recommandation clinique.
**Référence interne lue avant recherche :** `section_8.114_mtap_prmt5.md` (§8.114.7 en entier), SHA-256 `94230729b81b7450a62cf818a37f1ff90db95d107fedf98e40965bbdd7c24ff3`.
**Vérification :** `verify_8121_independent.py` — valeurs reprises de §8.114 revérifiées écart 0 (13 contrôles + 4 fractions recalculées) ; sortie `extraction_8121.json`.

## 1. Sources primaires consultées

### 1.1 ClinicalTrials.gov — historique NCT07897734 (lu directement)
- **URL :** https://clinicaltrials.gov/study/NCT07897734?tab=history&a=2 (version 2) et https://clinicaltrials.gov/study/NCT07897734?tab=history&a=1 (version 1)
- **Nature :** registre officiel (National Library of Medicine), pages récupérées le 14 déc. 2026 23 h 52 UTC sans blocage.
- **Ce qu'elles établissent :** version 2 soumise le 3 déc. 2026, dernière mise à jour publiée le 10 déc. 2026 ; statut « Recruiting » ; début réel 23 nov. 2026 ; phase 1/2, non randomisé, 188 participants estimés ; changements v2 : statut de recrutement, identification, description, bras, critères, contacts/centres. Aucun résultat déposé.

### 1.2 ClinicalTrials.gov — page NCT06922591 (blocage nommé)
- **URL tentée :** https://clinicaltrials.gov/study/NCT06922591
- **Nature :** registre officiel ; récupération du 14 déc. 2026 23 h 53 UTC renvoyée sur « Checking your browser - reCAPTCHA ». Blocage intermittent : la page 1.1 a été lue minutes plus tôt.
- **Conséquence :** faits NCT06922591 et NCT07492680 pris de miroirs synchronisés sur ClinicalTrials.gov, datés et nommés comme tels (§2).

### 1.3 Santé Canada — liste des demandes en cours d'examen (SUR)
- **URL :** https://www.canada.ca/en/health-canada/services/drug-health-product-review-approval/submissions-under-review/new-drug-submissions-under-review.html
- **Nature :** source primaire réglementaire, lue directement le 14 déc. 2026. Liste « current as of: 2026-10-31 », détails de page 2026-12-01.
- **Ce qu'elle établit :** aucune ligne daraxonrasib / RMC-6236 / Revolution Medicines parmi les nouvelles demandes en examen au 31 oct. 2026. Limite : un dépôt de novembre-décembre n'y paraîtrait pas encore.

### 1.4 Tango Therapeutics — communiqué du 3 décembre 2026
- **URL :** https://www.globenewswire.com/news-release/2026/12/03/3415257/0/en/tango-therapeutics-appoints-david-chang-m-d-ph-d-to-board-of-directors.html?print=1
- **Nature :** communiqué officiel via GlobeNewswire, 3 déc. 2026 16 h 05 ET.
- **Ce qu'elle établit :** nomination au conseil d'administration seulement. Aucun NCT, aucune donnée. Seul communiqué Tango de décembre trouvé ; rapport SEC 8-K correspondant : Item 5.02 (gouvernance), 3 déc. 2026, plus 8-K/A du 8 déc. (comités).

### 1.5 Tango Therapeutics — 8-K SEC du 23 octobre 2026 (base §8.114)
- **URL :** https://www.sec.gov/Archives/edgar/data/1819133/000119312526429423/d151613d8k.htm
- **Nature :** dépôt SEC officiel (données ESMO, coupure 20 août 2026).
- **Ce qu'elle établit :** ORR 82 % (18/22), DCR 100 %, PFS 9 mois 88 %, médiane de PFS non atteinte ; plan de phase 3 randomisée 1:1 au 1er semestre 2027, co-primaires ORR + PFS ; données poumon/TNG456 attendues janvier 2027. Dernier 8-K à contenu clinique au 14 déc.

### 1.6 Tango Therapeutics — résultats Q3, 9 novembre 2026 (base §8.114)
- **URL :** https://www.morningstar.com/news/globe-newswire/9873036/tango-therapeutics-reports-third-quarter-2026-financial-results-and-provides-business-highlights
- **Nature :** communiqué officiel via GlobeNewswire (syndication Morningstar), 9 nov. 2026.
- **Ce qu'elle établit :** plan de phase 3 1er semestre 2027 inchangé ; divulgations janvier 2027 (vopimetostat poumon, TNG456).

### 1.7 Revolution Medicines — disponibilité Allemagne/Autriche, 4 décembre 2026
- **URL :** https://www.morningstar.com/news/globe-newswire/9889856/revolution-medicines-announces-availability-of-rasonque-daraxonrasib-in-germany-and-austria-the-first-european-union-countries-to-commercialize-the-broad-ras-targeted-medicine-for-metastatic-pancreatic-cancer
- **Nature :** communiqué officiel via GlobeNewswire (syndication Morningstar), 4 déc. 2026.
- **Ce qu'elle établit :** disponibilité commerciale en Allemagne et Autriche ; autres pays dépendants des processus nationaux. Aucun communiqué de disponibilité ultérieur trouvé au 14 déc.

### 1.8 Sénat (France) — réponses ministérielles du 10 décembre 2026
- **URL :** https://www.senat.fr/questions/base/2026/qSEQ261010259.html ; https://www.senat.fr/questions/base/2026/qSEQ261110748.html ; https://www.senat.fr/questions/base/2026/qSEQ261211135.html
- **Nature :** source primaire parlementaire, Journal officiel du Sénat du 10 déc. 2026 (réponses aux questions écrites n° 10259 et n° 10748 ; question n° 11135 publiée le même jour).
- **Ce qu'elles établissent :** Revolution Medicines a décliné les demandes répétées de l'ANSM d'ouvrir un accès dérogatoire ; l'ANSM n'a pas pu donner suite aux demandes d'accès compassionnel nominatives ; le laboratoire « conserve toute latitude » sur l'accès précoce/compassionnel.

### 1.9 HAS — registre des évaluations ouvertes aux contributions
- **URL :** https://www.has-sante.fr/jcms/p_3114053/fr/contribuer-a-l-evaluation-des-medicaments-en-vue-de-leur-remboursement-ou-d-une-autorisation-d-acces-precoce
- **Nature :** registre public officiel HAS, consulté (via §3.1) le 13 déc. 2026.
- **Ce qu'elle établit :** RASONQUE inscrit au motif « Remboursement – Inscription » (droit commun), contributions des associations ouvertes jusqu'au 15 janv. 2027 ; base des décisions d'accès précoce vide pour le daraxonrasib au 13 déc.

### 1.10 EMA — EPAR Rasonque
- **URL :** https://www.ema.europa.eu/en/medicines/human/EPAR/rasonque
- **Nature :** rapport d'évaluation public officiel (décision CE C(2026) 8340 du 16 nov. 2026).
- **Ce qu'elle établit :** répartition par pays de RASolute 302 : France 49/500 (9,8 %), Italie 62/500 (12,4 %), Allemagne 28/500 (5,6 %).

### 1.11 Tango/Erasca — initiation TNG462-C103, 4 novembre 2026 (base §8.114)
- **URL :** https://rss.globenewswire.com/news-release/2026/11/04/3395309/0/en/tango-and-erasca-initiate-phase-1-2-study-of-oral-prmt5-inhibitor-vopimetostat-in-combination-with-pan-ras-molecular-glue-eras-0015.html
- **Nature :** communiqué officiel via GlobeNewswire, 4 nov. 2026.
- **Ce qu'elle établit :** annonce d'initiation de la phase 1/2 vopimetostat + ERAS-0015 (NCT07897734). Le registre (1.1) donne le début réel au 23 nov. 2026 : précision ajoutée en §8.121.6.

### 1.12 Erasca/BMS — collaboration ERAS-0015 + navlimetostat, 17 novembre 2026 (base §8.114)
- **URL :** https://www.morningstar.com/news/globe-newswire/9880026/erasca-enters-into-clinical-collaboration-with-bristol-myers-squibb-to-evaluate-eras-0015-in-clinical-study-with-navlimetostat
- **Nature :** communiqué officiel via GlobeNewswire (syndication Morningstar), 17 nov. 2026.
- **Ce qu'elle établit :** accord de collaboration phase 1/2 (BMS sponsor). Au 14 déc. : aucun NCT ni donnée trouvés ; communiqué Erasca du 14 déc. 2026 = nominations au conseil seulement.

## 2. Miroirs de registre et énumérations (nommés comme tels)

### 2.1 Énumération des essais vopimetostat
- **URL :** https://openlandscape.app/drugs/auto%3Atng462%7Ctangotherapeuticsinc
- **Nature :** agrégateur synchronisé ClinicalTrials.gov + CTIS + openFDA, mise à jour 11 déc. 2026.
- **Ce qu'elle établit :** 4 essais vopimetostat, tous phase 1/2 (NCT05732831, NCT06188702, NCT06922591, NCT07897734) ; aucun NCT de phase 3. Base de l'absence item 1, avec la limite 1.2.

### 2.2 NCT06922591 (TNG462-C102)
- **URL :** https://www.allclinicaltrials.com/study/NCT06922591 ; https://plaintrials.org/trials/NCT06922591
- **Nature :** miroirs ClinicalTrials.gov synchronisés 12–13 déc. 2026.
- **Ce qu'elles établissent :** recrutement, 183 patients prévus, 18 centres, dernière mise à jour du registre 27 nov. 2026, aucun résultat déposé, fin primaire estimée juin 2027.

### 2.3 NCT07492680 (MountainTAP-5)
- **URL :** https://clinicaltrials.gov/study/NCT07492680 (registre) ; https://trialsdato.com/study/NCT07492680 (miroir vérifié 11 déc. 2026)
- **Nature :** registre officiel via miroir synchronisé (accès direct intermittent, 1.2).
- **Ce qu'elles établissent :** phase 2, recrutement, dernière mise à jour publiée 25 nov. 2026, 254 patients prévus, 59 centres / 13 pays, aucun résultat ; aucun changement de registre depuis le 27 nov. 2026.

### 2.4 Suivi JCA européen (Evidaxia)
- **URL :** https://www.evidaxia.com/jca-tracker/timeline/ ; https://www.evidaxia.com/jca-tracker/register/
- **Nature :** suivi indépendant vérifié contre EMA, Commission européenne et sources nationales HTA ; données vérifiées le 14 déc. 2026.
- **Ce qu'elle établit :** jalons daraxonrasib datés — G-BA §35a commencé 1er déc. (évaluation 1er mars 2027), AIFA loi 648 avis favorable 3 déc., Pays-Bas sluis 4 déc., Norvège Bestillerforum 7 déc. (ID2026_069), Pologne appel d'offres Cracovie échéance 10 déc., AIFA CSE classification C(nn) examinée 14 déc. ; rapport JCA toujours en cours au 14 déc. (attendu ~16 déc.).

## 3. Sources secondaires et institutionnelles

### 3.1 Medilax — Rasonque à la HAS en droit commun (13 décembre 2026)
- **URL :** https://medilax.fr/news/cancer-pancreas-rasonque-has-droit-commun-essais-france/
- **Nature :** article de presse spécialisée citant HAS, JO Sénat, EMA/EPAR, AIFA, INCa et ClinicalTrials.gov (extraction API du 13 déc. 2026) ; lu en entier le 14 déc.
- **Ce qu'elle établit :** droit commun HAS sans accès précoce déposé ; délais médians HAS 2026 (droit commun 161 jours, accès précoce 88 jours, tableau de bord HAS mis à jour 11 déc.) ; 3 essais daraxonrasib recrutant en France (15 centres : RASolute 304 NCT07252232, NCT06128551, MountainTAP-5 NCT07492680 — 3 centres), 0 en 2e ligne métastatique standard.

### 3.2 Gustave Roussy — avancées cancer du pancréas (14 décembre 2026)
- **URL :** https://www.gustaveroussy.fr/en/news/interpretation/latest-advances-pancreatic-cancer
- **Nature :** page institutionnelle d'un centre de cancérologie, publiée le 14 déc. 2026.
- **Ce qu'elle établit :** daraxonrasib « not yet available in routine clinical practice in France » au 14 déc.

### 3.3 Heather Cutler Foundation — statut Canada
- **URL :** https://heathercutler.ca/is-daraxonrasib-available-in-canada/ ; https://heathercutler.ca/nl-health-minister-response-daraxonrasib-funding/ ; https://heathercutler.ca/join-the-daraxonrasib-action-group/
- **Nature :** organisme de bienfaisance canadien, pages mises à jour vers le 11 déc. 2026 ; faits recoupés avec 1.3.
- **Ce qu'elles établissent :** non soumis à Santé Canada, aucune date de dépôt ; réponse de la ministre de Terre-Neuve-et-Labrador du 25 nov. 2026 (chaîne autorisation → CDA-AMC → pCPA → entente provinciale) ; première réunion publique du groupe d'action le 14 déc. 2026.

### 3.4 Pétition e-8013 (Parlement du Canada)
- **URL :** https://myparliament.ca/?topic=healthcare&kind=petitions
- **Nature :** suivi parlementaire ; pétition ouverte le 27 nov. 2026, clôture 25 févr. 2027.
- **Ce qu'elle établit :** 2 871 signatures au 14 déc. 2026 ; texte rappelant l'absence de soumission canadienne publiquement rapportée.

### 3.5 Comptes rendus de congrès et catalyseurs
- **URL :** https://www.targetedonc.com/view/vopimetostat-plus-daraxonrasib-yields-82-orr-in-mtap-deleted-pdac ; https://biopharmatranscript.com/companies/tango-therapeutics-tngx/ ; https://oncodaily.com/technology/daraxonrasib648455
- **Nature :** presse spécialisée (ESMO 2026, 23 oct.) et suivis de catalyseurs, consultés le 14 déc.
- **Ce qu'elles établissent :** PFS 9 mois 88,4 % (IC 95 % 60,3–97,1), ORR 2e ligne 85,7 % / 3e ligne 84,6 % ; catalyseurs Tango janvier 2027 (poumon/TNG456) ; contexte européen (G-BA, AIFA) concordant avec 2.4.

## 4. Ce qui manque, nommé

- Recherche directe au registre ClinicalTrials.gov impossible le 14 déc. pour NCT06922591 (reCAPTCHA) ; absence de NCT de phase 3 établie par énumération synchronisée (2.1) et sources indexées, pas par interrogation directe du registre.
- Liste SUR de Santé Canada à jour au 31 oct. 2026 seulement : un dépôt canadien de novembre-décembre ne serait pas encore visible ; aucun communiqué de dépôt trouvé par ailleurs.
- Issue de l'examen AIFA CSE du 14 déc. (classification C(nn)) non connue au moment du contrôle.
- Rapport JCA européen non publié au 14 déc. ; date d'endossement (~16 déc.) déduite du règlement (30 jours après décision CE), pas confirmée par publication.
- Avis HAS : fenêtre février–mai 2027 = estimation de presse à partir des délais médians 2026, pas une date officielle.
- Aucune donnée de survie globale (OS) pour la combinaison ; aucun résultat randomisé PRMT5/RAS n'existe à ce jour.

## 5. Fichiers produits

| Fichier | Nature | SHA-256 |
|---|---|---|
| `section_8.121_veille_vopimetostat.md` | section §8.121 | voir rapport parent (recalculé après écriture) |
| `PROVENANCE_8121.md` | ce fichier | voir rapport parent |
| `verify_8121_independent.py` | vérification écart 0 vs §8.114 | voir rapport parent |
| `extraction_8121.json` | sortie de vérification | voir rapport parent |
