### 8.114 Axe MTAP/PRMT5 en profondeur — PRMT5 hit de tête pan-cancer (rang 9/17 916), pas en pancréas seul ; délétion MTAP associée à une survie plus courte ; écrans drogues toujours négatifs ; veille vopimetostat inchangée (5 décembre 2026)

## 8.114.1 Question et protocole gelé

Go de Zackary le 5 déc. 2026 13 h 26 (« Fait tout cela »), après
l'échec thérapeutique §8.112 : revenir à l'axe MTAP/PRMT5, notre
piste remède la plus forte, avec des tests directs **nouveaux**.
Protocole gelé avant exécution : `PROTOCOL_8114_mtap_prmt5.md`,
SHA-256 `903539543b2fea25…`. Inventaire du déjà-mesuré fait d'abord
(§8.114.2) : aucun test antérieur n'est refait comme verdict.
Verdicts en analyse, jamais en prédiction. Le pipeline n'est pas
utilisé dans cette section : ce sont des tests directs, comme
§8.28–§8.46.7. La réponse thérapeutique n'est pas retestée
(§8.112 a répondu).

## 8.114.2 Inventaire — ce qui tenait déjà

Trois faits tenaient avant ce lot. (1) Clinique externe :
vopimetostat + daraxonrasib chez MTAP-délétés, ORR 82 % (18/22),
phase 1/2 non randomisée, sans survie globale, phase 3 sans numéro
NCT au 4 déc. 2026 (§8.22, §8.80, §8.92, §8.107). (2) Biologie
mesurée ici : la dépendance PRMT5 suit la perte de MTAP, pas
CDKN2A (pancréas −1,385 vs −1,010, p = 0,0036 ; 4 stratifications
concordantes §8.28/§8.29/§8.36b/§8.40a), et survit au contrôle
prolifération (§8.46.7, rho partiel 0,445, p = 0,0019).
(3) Pipeline : sous l'ordre CN MTAP, marche de niveau multi-flux
réelle (S_sep, 13/13 nuls sous le réel, §8.36/§8.46/§8.50), pas de
rupture, pas de chaîne KRAS. Négatifs fermes : aucun médicament
différentiel du groupe MTAP-délété dans les 3 écrans en pancréas
seul (§8.40b), MAT2A plat en pancréas (§8.40a), groupe MTAP ≠
groupe KRAS-fort (§8.26/§8.40c), drogue × MTAP intestable chez
Chen (§8.84/§8.89). Deux incohérences mineures relevées à
l'inventaire, sans effet sur les chiffres : §8.97 inverse les
références série MTAP (§8.36) / flux PRMT5 (§8.43) ; le résumé
exécutif cite §8.50 pour « PRMT5 suit MTAP » alors que §8.50 ne
contient aucun test direct PRMT5.

## 8.114.3 T1 — Scan CRISPR génome entier par statut MTAP (nouveau)

Jamais fait : le §8.21 scannait contre KRAS, pas contre MTAP.
DepMap 24Q4 tenu, 1 178 modèles communs Chronos + CN, 294
MTAP-délétées (CN < 0,5) vs 884 intactes ; pancréas 47 lignées
(20/27). Mann-Whitney bilatéral par gène, 17 916 gènes testés
(≥ 10 par groupe), FDR Benjamini-Hochberg par scan. Critère gelé :
PRMT5 « hit de tête » si rang ≤ 10 par p croissant ET FDR < 0,05.

**Pan-cancer : critère atteint.** PRMT5 rang **9/17 916**,
moyennes Chronos −1,143 (délétées) vs −0,957 (intactes),
diff −0,186, p = 1,65×10⁻¹⁴, FDR = 3,2×10⁻¹¹ ; lecture ajustée
tissu (20 tissus) diff pondérée −0,182, quasi identique — pas un
artefact de composition tissulaire. 85 gènes à FDR < 0,05. La tête
du scan est le locus 9p21 lui-même : CDKN2B rang 1 (diff +0,138,
p = 1,5×10⁻⁴³), MTAP rang 2 (+0,101), le cluster interféron
IFNA/IFNE rangs 3, 6–8, 10–12, 14–15, 17–18, CDKN2A rang 13
(+0,059) — signes positifs attendus pour des gènes co-délétés
(leur KO ne fait rien quand ils sont déjà absents). Hors locus,
les deux hits négatifs de tête sont **WDR77 rang 4** (diff −0,282,
p = 1,6×10⁻¹⁹, ajusté tissu −0,290) — le partenaire obligatoire
du complexe PRMT5 — et PRMT5 rang 9. Le complexe entier ressort,
pas un gène isolé. MAT2A rang 1 633 (p = 0,041, FDR 0,45) :
toujours rien. MAT2B rang 85 (FDR 0,048, diff +0,024, sens
inverse) et PRMT1 rang 78 (FDR 0,044, diff −0,087) nommés, effets
petits.

**Pancréas seul : critère non atteint, et aucun gène ne passe.**
0 gène à FDR < 0,05 sur 17 916 (47 lignées, puissance faible).
PRMT5 rang **80**, moyennes −1,375 vs −1,033, diff −0,342,
p = 0,0036 (cohérent §8.28), FDR 0,71. WDR77 rang 4 en pancréas
aussi (diff −0,576, p = 1,3×10⁻⁴) et AMD1 rang 5 (diff +0,325) —
nommés, aucun ne survit à la correction. Lecture honnête : en
pancréas seul, le scan génome entier ne peut rien trancher à
n = 47 ; c'est le pan-cancer qui porte la preuve que PRMT5/WDR77
sont les hits de tête hors locus.

## 8.114.4 T2 — Survie × délétion MTAP, TCGA (nouveau)

Jamais croisé. TCGA PAAD, 177 tumeurs appariées GISTIC × clinique,
43 délétées −2 vs 134 reste, 92 événements (26/66). Critère gelé :
association retenue si log-rank p < 0,05 ET Cox ajusté (âge +
stade I/II vs III/IV) p < 0,05, même sens.

**Critère atteint.** Médianes Kaplan-Meier : **15,9 mois**
(délétées) vs **22,5 mois** (reste) ; log-rank z = 2,24,
**p = 0,025** ; Cox univarié HR **1,68** (p = 0,027) ; Cox ajusté
HR **1,78** (p = 0,015), âge HR 1,03/an (p = 0,006), stade
HR 0,75 (p = 0,62, non significatif dans cet échantillon).
Question pronostique, en analyse : la délétion MTAP marque des
tumeurs de plus mauvais pronostic dans TCGA. Ce n'est ni une
preuve causale, ni un marqueur prédictif de réponse — §8.112 a
montré que structure et réponse sont deux choses. Limites nommées :
un seul cohorte, pas de sous-type Bailey dans l'ajustement gelé,
stade incomplet dans TCGA, aucun contrôle de traitement.

## 8.114.5 T3 — Inhibiteurs PRMT5 dans les écrans, pan-cancer (nouveau)

§8.40b ne testait que le pancréas (8–16 délétées). Ici pan-cancer,
5 composés nommés d'avance, FDR sur les 5 tests (GSK591 compté en
LN_IC50 et AUC, 6 lignes). Vopimetostat absent des écrans, nommé.

**Négatif net, à puissance ×~15.** EPZ015666 (n = 106/292,
diff −0,021, p = 0,90), GSK3326595 (diff +0,061, p = 0,55),
JNJ-64619178 (diff −0,070, p = 0,19), HLCL-61 (diff −0,038,
p = 0,30) en PRISM primaire ; GSK591 GDSC2 LN_IC50 (n = 151/440,
diff −0,028, p = 0,93) et AUC (diff −0,003, p = 0,73). Aucun
FDR < 0,05, lectures ajustées tissu du même ordre. Les inhibiteurs
PRMT5 anciens présents dans les écrans ne séparent pas les
MTAP-délétées, même pan-cancer. Cela ne contredit pas la
dépendance génétique (T1) : dose unique PRISM, molécules ≠
vopimetostat, et la fenêtre génétique Chronos (−0,19 pan-cancer)
est étroite. Mais aucun écran tenu ne soutient le rationnel
médicamenteux — dit tel quel.

## 8.114.6 T4 — Dose-réponse CN MTAP → dépendance PRMT5 (nouveau en bins)

Bins gelés < 0,25 / [0,25 ; 0,5) / [0,5 ; 1,0) / [1,0 ; 1,5) /
≥ 1,5. Pan-cancer (n = 201/93/557/301/26) moyennes Chronos PRMT5 :
**−1,190 / −1,041 / −0,950 / −0,979 / −0,860**. Pancréas
(n = 15/5/18/8/1) : **−1,418 / −1,245 / −1,059 / −0,994 / −0,881**.
Critère descriptif gelé « marche au seuil profond » : atteint dans
les deux portées (bin < 0,25 au moins 0,1 sous chaque bin ≥ 0,5 ;
bins médians à < 0,1 l'un de l'autre). Nuance nommée : le bin
intermédiaire [0,25 ; 0,5) est entre les deux (−1,041 pan-cancer,
−1,245 pancréas) — il y a une marche au seuil profond **et** un
gradient partiel, pas un interrupteur pur. Le seuil fonctionnel
reste la délétion profonde ; l'hétérozygotie donne un effet
intermédiaire mesuré.

## 8.114.7 T5 — Veille vopimetostat au 5 décembre 2026 : inchangée

Aucun changement de fond depuis le 4 décembre (§8.107). Aucun
numéro NCT de phase 3 vopimetostat + daraxonrasib dans les sources
indexées ; plan inchangé (1re ligne MTAP-délété, 1:1 vs chimio,
co-primaires ORR + PFS, initiation 1er semestre 2027 — communiqué
Tango 9 nov. 2026, https://www.morningstar.com/news/globe-newswire/9873036/tango-therapeutics-reports-third-quarter-2026-financial-results-and-provides-business-highlights).
Aucune nouvelle coupe TNG462 : dernière coupure 20 août 2026,
ORR 82 % (18/22), DCR 100 %, PFS 9 mois 88 %, médiane non
atteinte, pas d'OS (https://www.sec.gov/Archives/edgar/data/1819133/000119312526429423/d151613d8k.htm).
Prochains catalyseurs annoncés janvier 2027, hors combinaison
daraxonrasib (https://biopharmatranscript.com/companies/tango-therapeutics-tngx/).
Combinaisons concurrentes sans données : NCT07897734
(vopimetostat + ERAS-0015, recrutement depuis 4 nov. 2026,
https://rss.globenewswire.com/news-release/2026/11/04/3395309/0/en/tango-and-erasca-initiate-phase-1-2-study-of-oral-prmt5-inhibitor-vopimetostat-in-combination-with-pan-ras-molecular-glue-eras-0015.html),
NCT07492680 MountainTAP-5 (navlimetostat ± daraxonrasib, registre
màj 25 nov. 2026, https://geoclinicaltrials.ch/en/trial/NCT07492680),
plus un troisième appariement préexistant absent de la liste
§8.107 : ERAS-0015 + navlimetostat, annoncé 17 nov. 2026, aucun
NCT nommé, aucune donnée (https://www.morningstar.com/news/globe-newswire/9880026/erasca-enters-into-clinical-collaboration-with-bristol-myers-squibb-to-evaluate-eras-0015-in-clinical-study-with-navlimetostat).
Daraxonrasib : couverture italienne effective le 5 déc. 2026
(décision AIFA 1752/2026 du 3 déc. ; https://percorsocittadino.it/en/daraxonrasib-lazio),
Allemagne/Autriche inchangées, Canada toujours non soumis
(https://heathercutler.ca/is-daraxonrasib-available-in-canada/),
groupe d'action canadien lancé 4 déc. (https://heathercutler.ca/daraxonrasib-action-group/).
Limite nommée : ClinicalTrials.gov toujours bloqué en lecture
directe le 5 déc. 2026 (reCAPTCHA) — l'absence de NCT est une
absence dans les sources indexées, pas une preuve d'inexistence
au registre.

## 8.114.8 Verdict §8.114

L'axe tient, et se précise. **Nouveau et positif** : pan-cancer,
PRMT5 est le 9e hit génome entier de la dépendance différentielle
MTAP (FDR 3,2×10⁻¹¹), WDR77 le 4e — le complexe PRMT5 entier,
hors locus 9p21, ajusté tissu inchangé ; en pancréas seul rien ne
survit à la correction génome entier (PRMT5 rang 80, FDR 0,71),
puissance nommée. La délétion MTAP −2 marque une survie plus
courte dans TCGA (15,9 vs 22,5 mois, HR ajusté 1,78, p = 0,015),
pronostique seulement. La marche CN est au seuil profond avec
gradient intermédiaire. **Négatif** : les inhibiteurs PRMT5 des
écrans ne séparent rien, même pan-cancer. **Inchangé** : veille
clinique, toujours sans NCT de phase 3, combinaison non prouvée.
Aucun remède démontré. Ce qui manque, nommé : expression DepMap
des lignées (chaînon CN → expression → dépendance), réplication
DepMap plus récent que 24Q4, consolidation 200 nuls de la série
MTAP, matrice combinaison PRMT5i × RASi publique, données
vopimetostat janvier 2027 et NCT de phase 3.

— Fin de la §8.114. —
