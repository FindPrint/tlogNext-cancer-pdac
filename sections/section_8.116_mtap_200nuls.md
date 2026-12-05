### 8.116 Consolidation de la série MTAP à 200 nuls — SOLIDE sur S_sep (score d'arbitrage d'origine) : réel 0,3378, 191/200 = 95,5 % sous le plancher 0,07, rang 201/201 ; maxsep secondaire SOLIDE aussi (190/200 = 95,0 % exactement) ; registre inchangé, hors registre (5 décembre 2026)

Go de Zackary le 5 déc. 2026 16h46 : « Fait tout cela » (piste
2 : consolidation de la série MTAP à 200 nuls, manque nommé en
§8.114). Protocole gelé `PROTOCOL_8116_mtap_200nuls.md`
(SHA-256
`5c99cfff0834c221cded9ba469c1f3cf99ed346714d19d4daf597cab8ff49d07`,
gelé 5 déc. 2026 avant toute construction de nul, tout run et
tout calcul du lot) ; provenance `PROVENANCE_8116.md`. Pipeline
v6.2 (`universal_v6.2.0_cohen.py`, SHA-256
`f07567c48a5625060c6c4dd7dbed3dd2df915b5c24c91ed6e8a4b735e5ec3abf`,
re-vérifié par sha256sum à la rédaction, jamais modifié).
Formulation en analyse uniquement (« les données montrent »),
jamais en prédiction ; aucun jugement clinique. Le contrôle
`MTAPCN` n'est jamais un flux analysé ; le pipeline est aveugle
à T/Tc.

## Verdict d'abord

**SOLIDE à 200 nuls sur S_sep, score principal gelé d'avance,
rapporté tel quel.** L'arbitrage §8.46/§8.50 (TIENT à 13 nuls)
tient à grande échelle :

- Réel S_sep **0,3378** (= max_separation 0,3392 × stabilité
  0,9959), seuil **69,57 %**, MC secondaire **0,3511** (jamais
  seul), Delta **3,805**.
- 200 nuls S_sep (13 existants §8.46/§8.50 + 187 frais graines
  11801–11987) : min **0,0736**, médiane **0,1772**, p95
  **0,2663**, max **0,3242**. Écart réel − p95 **+0,0714**,
  réel − médiane **+0,1605**, plus petit écart **+0,0136**
  (s11858). **191/200 = 95,5 % sous le plancher 0,07**,
  rang **201/201**, 0/200 ≥ réel. Les deux conditions de la
  règle gelée §8.93 §4 sont remplies : **SOLIDE**.
- Secondaire nommé d'avance, jamais substitué : maxsep
  **SOLIDE aussi** — réel 0,3392, nuls min 0,0741, médiane
  0,1779, p95 0,2685, max 0,3371, **190/200 = 95,0 %
  exactement** sous le plancher, rang 201/201, plus petit
  écart **+0,0020** (s11858, nul quasi égal au réel en
  maxsep). La marge du secondaire est au seuil exact du
  critère, nommée telle quelle.
- Frais seuls (187, comptages propres gelés d'avance) : S_sep
  **178/187 = 95,2 %** sous le plancher, p95 0,2670, rang
  188/188 — le verdict principal ne dépend pas des 13 nuls
  déjà vus. En maxsep frais seuls : 177/187 = 94,7 % sous le
  plancher (sous les 95 %, p95 0,2685, rang 188/188) — le
  secondaire n'atteint son 95,0 % qu'avec le pool complet,
  les 13 existants étant 13/13 sous le plancher dans les deux
  scores. Nommé, sans choix après coup : le principal décide,
  le secondaire est rapporté à côté.
- MC secondaire, jamais seul : médiane des nuls **0,3322**,
  p95 0,5070, **55/200 nuls ≥ réel MC (0,3511)** — le MC ne
  sépare pas, comme d'habitude ; rapporté à côté du verdict,
  pas en condition. Delta : réel 3,805, médiane des nuls
  3,821, 135/200 nuls ≥ réel — Delta ne sépare pas non plus
  sur cette série.

**Registre inchangé, comme gelé d'avance : 8 SOLIDES / 18
paires jugées à 200 nuls au moment du gel** (la série MTAP
partage cohorte et flux avec la paire TCGA v4 déjà au registre,
contrôle KRAS — ce n'est pas une paire indépendante ; verdict
rapporté comme consolidation de l'arbitrage MTAP, hors
registre, quel que soit le verdict). La §8.115 du même jour
porte le registre à 8 SOLIDES / 19 paires jugées ; §8.116 n'y
change rien. Aucun remède n'est démontré par ce lot : la
distribution nulle de la marche de niveau MTAP tient à 200
nuls, c'est tout ce que ce lot mesure.

## 8.116.1 — Question, construction d'origine, règle gelée

Question gelée : la distribution nulle de S_sep sur la série
MTAP tient-elle à 200 nuls jugés selon la règle §8.93 §4, ou
l'arbitrage §8.46/§8.50 (TIENT à 13 nuls) se fragilise-t-il à
grande échelle ?

Construction d'origine retrouvée et nommée, pas devinée
(protocole §0) : TCGA-PAAD v4 ordonnée par CN MTAP croissant
(perte profonde d'abord), 177 tumeurs appariées GISTIC,
contrôle `MTAPCN` (CN MTAP continue GISTIC log2, 1re colonne,
pas un flux), 12 flux d'expression PGC, REG4, CLDN18, MUC17,
DPCR1, CR2, KRT20, MUC2, GSTM1, CEACAM5, CLCA1, MUC16.
Fichier `pdac_tcga_fluxes_v4_mtap.csv`, SHA-256
`578b8d3b9b26099d0784ed23754d1cc9717be7f9292eb47e201d186cdbc90df6`
(recalculé à la rédaction, identique au gel). Provenance
d'origine : `PROVENANCE_mtap_series.md` (18 nov. 2026 ; RSEM +
GISTIC Broad GDAC Firehose 2016-01-28). Score d'arbitrage
d'origine (§8.46, §8.50) : **S_sep = max_separation ×
stabilité**, plancher d'écart 0,07 hérité du §8.46. Réel v6.2
tenu, pas de re-run : S_sep 0,3378, max_separation 0,3392,
stabilité 0,9959, MC 0,3511, Delta 3,8051, relu dans
`results_fast_v62_mtap_850/master_results.json` (reproduction
§8.50 identique au chiffre près, écart 0).

Pool jugé : **13 nuls existants** (graines 42, 7, 123 §8.46 ;
1011, 2022, 3033, 4044, 5055, 6066, 7077, 8088, 9099, 11111
§8.50 ; master_results.json relus tels quels, jamais relancés)
+ **187 nuls frais** graines **11801–11987** (aucun
recouvrement : §8.113 a utilisé jusqu'à 11600, §8.115 prend
11601–11800 en parallèle) = **200 nuls**, convention des
consolidations antérieures (§8.101/§8.105/§8.110).

Constructeur frais : `build_null_894.py` (SHA-256
`298a7791b3c91cd4f9f4d49a077d0ffc5ed686fa43124be3168b2195fa3ce683`),
`--control MTAPCN` — même méthode exacte que la construction
d'origine (permutation conjointe des lignes de flux, contrôle
intact, `default_rng(seed)`), contrôle nommé explicitement
(durcissement audit 27 nov.). **Porte d'équivalence gelée
passée** : `build_null_894.py --seed 1011 --control MTAPCN`
reproduit octet à octet le nul §8.50 existant
`pdac_tcga_fluxes_v4_mtap_nul_s1011.csv` (SHA-256
`e074becc18c253f6139ef2239066b51cbe7a43ed446f7af0e6afbccf632975a4`
des deux côtés, `cmp` OK recalculé à la rédaction ; fichier
de porte `lot_8116/gate/pdac_tcga_fluxes_v4_mtap_nul_s1011_gate.csv`).
Le constructeur stratifié §8.95 n'est pas utilisé : la
construction d'origine n'a pas de strate, en ajouter une
changerait la question.

Règle gelée §8.93 §4 appliquée à S_sep sur le pool de 200 :
SOLIDE si S_sep réel > p95 ET ≥ 95 % sous le plancher (écart
> 0,07 strict) ; FRAGILE si réel > médiane mais ≤ p95, ou
50–95 % ; NON si réel ≤ médiane ou < 50 %. p95 = quantile 95 %
interpolation linéaire numpy. Secondaires nommés d'avance :
même règle sur max_separation ; MC ; Delta ; batterie
complète du réel tenu. MC jamais seul. Lecture registre gelée
d'avance : hors registre quel que soit le verdict (§8.116.6).

## 8.116.2 — Exécution du lot

187 runs frais fast v6.2, exit 0 exigé pour les 187 ; un run
échoué aurait été relancé tel quel (même graine), jamais
remplacé — aucun échec à rapporter.

- **GitHub Actions** : workflow `pipeline-nulls-lot-8116-mtap`
  (fichier `pipeline-nulls-lot-8116-mtap.yml`, SHA-256
  `b1ef18d645e82356f7a4f9edcc6383ff0b99cceb4b395e39f08de399602474f9`),
  run **47573928254**, **18/18 jobs succès**, 180 runs graines
  11801–11980 (blocs 0–17 × 10 runs séquentiels). Nuls
  régénérés sur le runner par `build_null_894.py` depuis le
  CSV réel ; SHA du pipeline, du CSV réel et du constructeur
  vérifiés sur le runner avant les runs. Artefacts
  `nulls-8116-s<first>-s<last>` : 18 zip téléchargés par
  navigateur dans
  `~/workspace/browser_downloads/sess-1808975319/`, décompressés
  dans `lot_8116/results_fast_gha_8116_mtap_nul_s<graine>/` :
  **180/180 master_results.json** vérifiés à la rédaction.
- **Ancre locale** : graines 11981–11987, `systemd-run`,
  lanceur reprenable `lot_8116/anchor_8116.sh`, journal
  `lot_8116/anchor_8116.log` : « ANCRE 8116 fin rc=0
  master_results=7/7 » 5 déc. 2026 22h57:24 UTC, **7/7**,
  dossiers `lot_8116/results_fast_8116_mtap_nul_s<graine>/`.
  (Une première ancre interrompue par un redémarrage machine
  vers 17h14 EST, relancée en file après §8.115, est nommée
  dans l'état du lot au 5 déc. 17h42 ; le lanceur reprenable
  saute les runs terminés, aucun dossier écrasé.)
- **Nuls frais locaux** : les 187 CSV construits localement
  par `lot_8116/build_8116_nulls.py` (SHA-256
  `1a8f8abeafd7e459ddfb62243cef48d6a8044e145b7f7fb1e4d70d0e410ac202`,
  import du builder gelé, assertions : 177 lignes, colonnes
  identiques, MTAPCN intact, 0 NaN, 0 doublon de SHA) dans
  `lot_8116/nulls/`, SHA consignés dans
  `nulls_8116_sha256.json` (SHA-256
  `35fec98300ad2c346310b7cd0c14a43a4b06ae5caced76661a0b24ba268529d2`) :
  même constructeur, même graine, même réel = même nul que sur
  le runner.
- **Extraction** : `extract_8116.py` (SHA-256
  `439049cd9bc458a980ba16dadd1e72479d4a60aadd2239df366091227f5b2db1`)
  → `extraction_8116.json` (SHA-256
  `f92939a88bd813e31464c9ecc90fdbe2880fe3495e31c324d1e265aed9336615`)
  + `nulls_8116_table.csv` (SHA-256
  `9a28e4de742ee50aee8063fbcf94577aae41b851b79d64f4722a9749d9b1edb6`,
  200 lignes + en-tête), journal `extraction_8116_stdout.log`.
- **Vérification indépendante** :
  `verify_8116_independent.py` (SHA-256
  `c73ab07ac82d03d46b35b7c837e638481ebc61fbaff8f714f119757f6ebd0c67`,
  relecture des 201 master_results.json — réel + 200 nuls —
  par un second script) : **écart maximal 0,0 sur 824
  comparaisons**, verdicts et comptages concordants
  (`verify_8116_stdout.log`).

## 8.116.3 — Tables de verdict : principal, secondaire, frais seuls

| | S_sep principal, 200 nuls | maxsep secondaire, 200 nuls | S_sep frais seuls, 187 | maxsep frais seuls, 187 |
|---|---|---|---|---|
| Réel | 0,3378 | 0,3392 | 0,3378 | 0,3392 |
| Nuls min | 0,0736 | 0,0741 | 0,0736 | 0,0741 |
| Nuls médiane | 0,1772 | 0,1779 | 0,1768 | 0,1777 |
| Nuls p95 | 0,2663 | 0,2685 | 0,2670 | 0,2685 |
| Nuls max | 0,3242 | 0,3371 | 0,3242 | 0,3371 |
| Sous plancher 0,07 | 191/200 (95,5 %) | 190/200 (95,0 %) | 178/187 (95,2 %) | 177/187 (94,7 %) |
| Rang du réel | 201/201 | 201/201 | 188/188 | 188/188 |
| Écart réel − p95 | +0,0714 | +0,0707 | +0,0708 | +0,0706 |
| Écart réel − médiane | +0,1605 | +0,1613 | +0,1610 | +0,1615 |
| Plus petit écart | +0,0136 (s11858) | +0,0020 (s11858) | +0,0136 | +0,0020 |
| Nuls ≥ réel | 0/200 | 0/200 | 0/187 | 0/187 |
| Verdict (règle §8.93 §4) | **SOLIDE** | **SOLIDE** (secondaire) | 95,2 % ≥ 95 % | 94,7 % < 95 %, nommé |

Nuls au-dessus du plancher en S_sep (9, tous frais GitHub),
du plus haut au plus bas : s11858 0,3242 (écart +0,0136) ; s11908 0,2885 (écart +0,0493) ; s11816 0,2869 (écart +0,0509) ; s11838 0,2862 (écart +0,0516) ; s11840 0,2859 (écart +0,0519) ; s11886 0,2782 (écart +0,0596) ; s11919 0,2759 (écart +0,0619) ; s11980 0,2719 (écart +0,0659) ; s11910 0,2701 (écart +0,0676).

Nuls au-dessus du plancher en maxsep (10) : s11858 0,3371 (écart +0,0020) ; s11816 0,2901 (écart +0,0491) ; s11908 0,2892 (écart +0,0499) ; s11838 0,2871 (écart +0,0520) ; s11840 0,2864 (écart +0,0528) ; s11886 0,2846 (écart +0,0546) ; s11919 0,2768 (écart +0,0623) ; s11910 0,2747 (écart +0,0645) ; s11980 0,2741 (écart +0,0650) ; s11981 0,2694 (écart +0,0698).

Lecture honnête des marges : le principal passe les deux
conditions avec une marge réelle mais pas large (95,5 %
contre 95 % exigés, écart au p95 +0,0714, nul le plus proche
à +0,0136). Le secondaire maxsep passe au seuil exact
(95,0 %) sur le pool complet et serait sous le critère en
frais seuls (94,7 %) ; son nul le plus proche, s11858 à
0,3371, est à +0,0020 du réel — quasi égalité nommée. S_sep ≈
maxsep parce que la stabilité est ~0,99 : les deux scores
racontent la même distribution, S_sep légèrement plus
favorable parce qu'il pondère la stabilité du nul s11858.
Aucun choix entre les deux après coup : le protocole a gelé
S_sep principal (score d'arbitrage d'origine de cette série),
et c'est lui qui décide. C'est un résultat d'analyse sur la
marche de niveau sous l'ordre CN MTAP, pas une prédiction,
pas une rupture (le verdict §8.36 « pas de rupture sous
l'ordre MTAP » n'est pas touché, la marche de niveau
multi-flux §8.46.4 n'est pas re-testée), et pas un jugement
clinique.

## 8.116.4 — Table complète des 200 nuls

Depuis `nulls_8116_table.csv` (200 lignes ; sources :
existant_846 / existant_850 relus tels quels, frais_github
11801–11980, frais_ancre_locale 11981–11987).

| Graine | Source | S_sep nul | maxsep nul | MC nul | Delta nul | Écart S_sep réel − nul |
|---|---|---|---|---|---|---|
| s42 | existant_846 | 0,140931 | 0,143435 | 0,515330 | 4,346644 | +0,196845 |
| s7 | existant_846 | 0,266282 | 0,268465 | 0,342212 | 3,808513 | +0,071493 |
| s123 | existant_846 | 0,203069 | 0,209239 | 0,451757 | 3,141503 | +0,134706 |
| s1011 | existant_850 | 0,225397 | 0,225707 | 0,335162 | 3,844110 | +0,112379 |
| s2022 | existant_850 | 0,226773 | 0,227230 | 0,334338 | 3,801031 | +0,111002 |
| s3033 | existant_850 | 0,190097 | 0,190664 | 0,329507 | 3,848179 | +0,147678 |
| s4044 | existant_850 | 0,155511 | 0,156150 | 0,325771 | 3,826679 | +0,182264 |
| s5055 | existant_850 | 0,177823 | 0,178576 | 0,327691 | 3,819999 | +0,159952 |
| s6066 | existant_850 | 0,163808 | 0,164169 | 0,325508 | 3,846360 | +0,173967 |
| s7077 | existant_850 | 0,172437 | 0,172854 | 0,328128 | 3,828569 | +0,165338 |
| s8088 | existant_850 | 0,178757 | 0,180884 | 0,329897 | 3,841975 | +0,159018 |
| s9099 | existant_850 | 0,139712 | 0,139865 | 0,321481 | 3,830690 | +0,198063 |
| s11111 | existant_850 | 0,183187 | 0,188201 | 0,519178 | 3,016818 | +0,154589 |
| s11801 | frais_github | 0,158553 | 0,160433 | 0,326220 | 3,806132 | +0,179222 |
| s11802 | frais_github | 0,250721 | 0,253307 | 0,340034 | 3,818018 | +0,087054 |
| s11803 | frais_github | 0,203920 | 0,204849 | 0,498370 | 3,828483 | +0,133855 |
| s11804 | frais_github | 0,184189 | 0,184931 | 0,328158 | 3,798898 | +0,153586 |
| s11805 | frais_github | 0,172604 | 0,172926 | 0,326210 | 3,812820 | +0,165171 |
| s11806 | frais_github | 0,166311 | 0,167930 | 0,326192 | 3,829644 | +0,171465 |
| s11807 | frais_github | 0,200171 | 0,208645 | 0,519172 | 3,066909 | +0,137605 |
| s11808 | frais_github | 0,183808 | 0,184467 | 0,330751 | 3,831742 | +0,153967 |
| s11809 | frais_github | 0,200728 | 0,204384 | 0,488907 | 4,487431 | +0,137048 |
| s11810 | frais_github | 0,251576 | 0,252390 | 0,339220 | 3,845160 | +0,086199 |
| s11811 | frais_github | 0,229314 | 0,229887 | 0,402719 | 3,804619 | +0,108462 |
| s11812 | frais_github | 0,200201 | 0,200667 | 0,331406 | 3,820843 | +0,137574 |
| s11813 | frais_github | 0,187132 | 0,188269 | 0,330193 | 3,846071 | +0,150644 |
| s11814 | frais_github | 0,200589 | 0,202208 | 0,332362 | 3,838420 | +0,137186 |
| s11815 | frais_github | 0,211688 | 0,212368 | 0,334169 | 2,566899 | +0,126087 |
| s11816 | frais_github | 0,286900 | 0,290099 | 0,344472 | 3,832984 | +0,050876 |
| s11817 | frais_github | 0,212265 | 0,216628 | 0,389547 | 4,398718 | +0,125510 |
| s11818 | frais_github | 0,131532 | 0,131668 | 0,320003 | 3,826140 | +0,206243 |
| s11819 | frais_github | 0,177524 | 0,177815 | 0,327607 | 3,835584 | +0,160252 |
| s11820 | frais_github | 0,167834 | 0,168440 | 0,326116 | 3,838969 | +0,169941 |
| s11821 | frais_github | 0,129769 | 0,130038 | 0,320028 | 3,823642 | +0,208006 |
| s11822 | frais_github | 0,139681 | 0,140231 | 0,322778 | 3,819855 | +0,198094 |
| s11823 | frais_github | 0,205741 | 0,206580 | 0,333647 | 3,122427 | +0,132034 |
| s11824 | frais_github | 0,177133 | 0,181989 | 0,333282 | 3,199105 | +0,160642 |
| s11825 | frais_github | 0,251569 | 0,253592 | 0,456197 | 3,823678 | +0,086206 |
| s11826 | frais_github | 0,141676 | 0,141899 | 0,321730 | 3,797756 | +0,196099 |
| s11827 | frais_github | 0,145659 | 0,145767 | 0,322219 | 3,804222 | +0,192116 |
| s11828 | frais_github | 0,173271 | 0,173702 | 0,326501 | 3,861089 | +0,164504 |
| s11829 | frais_github | 0,189613 | 0,190025 | 0,329596 | 3,783129 | +0,148163 |
| s11830 | frais_github | 0,162932 | 0,163184 | 0,324978 | 3,839365 | +0,174844 |
| s11831 | frais_github | 0,174636 | 0,175329 | 0,328279 | 2,507250 | +0,163139 |
| s11832 | frais_github | 0,140725 | 0,141000 | 0,321814 | 3,828110 | +0,197050 |
| s11833 | frais_github | 0,167662 | 0,167980 | 0,326163 | 3,882213 | +0,170113 |
| s11834 | frais_github | 0,163993 | 0,164226 | 0,324764 | 3,795198 | +0,173782 |
| s11835 | frais_github | 0,148195 | 0,148883 | 0,357450 | 3,817509 | +0,189580 |
| s11836 | frais_github | 0,196061 | 0,197288 | 0,332768 | 3,812881 | +0,141715 |
| s11837 | frais_github | 0,206153 | 0,207355 | 0,334396 | 3,832284 | +0,131622 |
| s11838 | frais_github | 0,286154 | 0,287119 | 0,343798 | 3,819129 | +0,051621 |
| s11839 | frais_github | 0,154706 | 0,155185 | 0,324568 | 3,835970 | +0,183069 |
| s11840 | frais_github | 0,285868 | 0,286359 | 0,344903 | 3,964366 | +0,051907 |
| s11841 | frais_github | 0,149460 | 0,150216 | 0,323372 | 3,812007 | +0,188316 |
| s11842 | frais_github | 0,153843 | 0,156755 | 0,359504 | 1,232414 | +0,183932 |
| s11843 | frais_github | 0,174390 | 0,174857 | 0,326075 | 3,070396 | +0,163386 |
| s11844 | frais_github | 0,176772 | 0,177680 | 0,329202 | 3,816316 | +0,161003 |
| s11845 | frais_github | 0,163537 | 0,164138 | 0,325737 | 3,987353 | +0,174238 |
| s11846 | frais_github | 0,211046 | 0,211264 | 0,332099 | 3,839302 | +0,126729 |
| s11847 | frais_github | 0,136831 | 0,138183 | 0,321697 | 3,836529 | +0,200944 |
| s11848 | frais_github | 0,124031 | 0,125691 | 0,500252 | 3,811169 | +0,213744 |
| s11849 | frais_github | 0,242906 | 0,244046 | 0,339026 | 3,776865 | +0,094869 |
| s11850 | frais_github | 0,143199 | 0,143331 | 0,321882 | 3,792465 | +0,194576 |
| s11851 | frais_github | 0,120353 | 0,121418 | 0,327216 | 3,160871 | +0,217422 |
| s11852 | frais_github | 0,214288 | 0,217429 | 0,477563 | 3,816453 | +0,123487 |
| s11853 | frais_github | 0,218896 | 0,221197 | 0,334411 | 3,791111 | +0,118879 |
| s11854 | frais_github | 0,162656 | 0,163017 | 0,325323 | 4,091967 | +0,175119 |
| s11855 | frais_github | 0,190982 | 0,193589 | 0,399627 | 3,834967 | +0,146793 |
| s11856 | frais_github | 0,218889 | 0,222971 | 0,533110 | 3,830782 | +0,118886 |
| s11857 | frais_github | 0,186905 | 0,187390 | 0,328601 | 3,837792 | +0,150870 |
| s11858 | frais_github | 0,324164 | 0,337114 | 0,469889 | 3,086022 | +0,013611 |
| s11859 | frais_github | 0,222475 | 0,228301 | 0,331810 | 3,081210 | +0,115300 |
| s11860 | frais_github | 0,201014 | 0,201691 | 0,331010 | 3,805490 | +0,136761 |
| s11861 | frais_github | 0,155970 | 0,156515 | 0,324913 | 3,817198 | +0,181806 |
| s11862 | frais_github | 0,170367 | 0,170773 | 0,326568 | 3,793157 | +0,167409 |
| s11863 | frais_github | 0,162701 | 0,162991 | 0,325025 | 3,802310 | +0,175074 |
| s11864 | frais_github | 0,174829 | 0,175166 | 0,327496 | 3,850030 | +0,162946 |
| s11865 | frais_github | 0,229878 | 0,231502 | 0,385972 | 3,832404 | +0,107897 |
| s11866 | frais_github | 0,196555 | 0,197469 | 0,473116 | 3,830246 | +0,141221 |
| s11867 | frais_github | 0,176145 | 0,176723 | 0,326960 | 3,835978 | +0,161630 |
| s11868 | frais_github | 0,138568 | 0,138686 | 0,321077 | 3,829004 | +0,199207 |
| s11869 | frais_github | 0,214251 | 0,214846 | 0,332841 | 3,848199 | +0,123524 |
| s11870 | frais_github | 0,213564 | 0,214901 | 0,341949 | 3,942601 | +0,124212 |
| s11871 | frais_github | 0,150072 | 0,150525 | 0,324009 | 3,807830 | +0,187704 |
| s11872 | frais_github | 0,223706 | 0,224007 | 0,333936 | 3,830263 | +0,114069 |
| s11873 | frais_github | 0,265643 | 0,265862 | 0,484059 | 3,829577 | +0,072133 |
| s11874 | frais_github | 0,169982 | 0,171881 | 0,365868 | 2,760713 | +0,167793 |
| s11875 | frais_github | 0,232006 | 0,233691 | 0,336052 | 3,841010 | +0,105769 |
| s11876 | frais_github | 0,142904 | 0,143092 | 0,321690 | 4,453549 | +0,194872 |
| s11877 | frais_github | 0,198026 | 0,202984 | 0,452172 | 3,112350 | +0,139749 |
| s11878 | frais_github | 0,249101 | 0,249633 | 0,339243 | 3,800777 | +0,088674 |
| s11879 | frais_github | 0,203114 | 0,203663 | 0,331200 | 3,821256 | +0,134661 |
| s11880 | frais_github | 0,194226 | 0,195340 | 0,330509 | 3,804298 | +0,143550 |
| s11881 | frais_github | 0,193356 | 0,193870 | 0,331134 | 3,820043 | +0,144419 |
| s11882 | frais_github | 0,210354 | 0,211255 | 0,332486 | 3,795699 | +0,127421 |
| s11883 | frais_github | 0,138391 | 0,138831 | 0,322655 | 3,834421 | +0,199384 |
| s11884 | frais_github | 0,073586 | 0,074079 | 0,458314 | 4,078274 | +0,264189 |
| s11885 | frais_github | 0,195421 | 0,202186 | 0,520260 | 3,125140 | +0,142354 |
| s11886 | frais_github | 0,278166 | 0,284551 | 0,352100 | 3,192701 | +0,059609 |
| s11887 | frais_github | 0,147853 | 0,148661 | 0,324678 | 3,822410 | +0,189922 |
| s11888 | frais_github | 0,194069 | 0,199564 | 0,526649 | 3,807369 | +0,143706 |
| s11889 | frais_github | 0,115732 | 0,115785 | 0,318580 | 3,846419 | +0,222043 |
| s11890 | frais_github | 0,174238 | 0,175063 | 0,329771 | 3,808251 | +0,163537 |
| s11891 | frais_github | 0,167509 | 0,167703 | 0,325521 | 3,777073 | +0,170266 |
| s11892 | frais_github | 0,134641 | 0,135385 | 0,321287 | 3,814156 | +0,203134 |
| s11893 | frais_github | 0,232619 | 0,241106 | 0,526934 | 3,109553 | +0,105157 |
| s11894 | frais_github | 0,201879 | 0,203393 | 0,475413 | 3,806889 | +0,135896 |
| s11895 | frais_github | 0,187132 | 0,188413 | 0,337514 | 3,825047 | +0,150643 |
| s11896 | frais_github | 0,132700 | 0,134120 | 0,322565 | 3,804364 | +0,205076 |
| s11897 | frais_github | 0,164601 | 0,165089 | 0,326053 | 3,825884 | +0,173175 |
| s11898 | frais_github | 0,145780 | 0,148413 | 0,357925 | 1,279858 | +0,191995 |
| s11899 | frais_github | 0,264659 | 0,266505 | 0,341219 | 3,798316 | +0,073116 |
| s11900 | frais_github | 0,196276 | 0,197068 | 0,330550 | 3,808291 | +0,141499 |
| s11901 | frais_github | 0,160543 | 0,160748 | 0,326992 | 3,844381 | +0,177232 |
| s11902 | frais_github | 0,122570 | 0,122793 | 0,332266 | 4,834559 | +0,215205 |
| s11903 | frais_github | 0,178517 | 0,179250 | 0,327810 | 3,818649 | +0,159259 |
| s11904 | frais_github | 0,168976 | 0,169564 | 0,326075 | 3,835251 | +0,168799 |
| s11905 | frais_github | 0,159800 | 0,160283 | 0,324889 | 3,870010 | +0,177976 |
| s11906 | frais_github | 0,162314 | 0,165124 | 0,368981 | 3,133585 | +0,175461 |
| s11907 | frais_github | 0,215050 | 0,215733 | 0,333329 | 3,828420 | +0,122725 |
| s11908 | frais_github | 0,288470 | 0,289243 | 0,343927 | 3,816903 | +0,049305 |
| s11909 | frais_github | 0,186372 | 0,190817 | 0,363355 | 1,358991 | +0,151403 |
| s11910 | frais_github | 0,270140 | 0,274664 | 0,485296 | 3,820916 | +0,067635 |
| s11911 | frais_github | 0,165322 | 0,165857 | 0,326026 | 3,855517 | +0,172453 |
| s11912 | frais_github | 0,159004 | 0,159816 | 0,325236 | 3,832307 | +0,178772 |
| s11913 | frais_github | 0,175603 | 0,176084 | 0,326913 | 3,818475 | +0,162172 |
| s11914 | frais_github | 0,221166 | 0,222135 | 0,334008 | 3,805077 | +0,116609 |
| s11915 | frais_github | 0,176349 | 0,177413 | 0,493909 | 3,829946 | +0,161426 |
| s11916 | frais_github | 0,227882 | 0,231759 | 0,332524 | 3,068370 | +0,109893 |
| s11917 | frais_github | 0,160544 | 0,161581 | 0,328729 | 3,820105 | +0,177232 |
| s11918 | frais_github | 0,219611 | 0,221554 | 0,477671 | 3,846838 | +0,118164 |
| s11919 | frais_github | 0,275885 | 0,276834 | 0,342086 | 3,843946 | +0,061890 |
| s11920 | frais_github | 0,169292 | 0,170807 | 0,327006 | 3,848736 | +0,168483 |
| s11921 | frais_github | 0,115538 | 0,116102 | 0,361093 | 3,338009 | +0,222237 |
| s11922 | frais_github | 0,133760 | 0,135886 | 0,356311 | 1,240124 | +0,204015 |
| s11923 | frais_github | 0,137625 | 0,138354 | 0,412671 | 2,584767 | +0,200150 |
| s11924 | frais_github | 0,227581 | 0,228115 | 0,336026 | 3,801946 | +0,110194 |
| s11925 | frais_github | 0,177320 | 0,177929 | 0,329138 | 3,846666 | +0,160456 |
| s11926 | frais_github | 0,215571 | 0,216983 | 0,332923 | 3,812740 | +0,122204 |
| s11927 | frais_github | 0,205379 | 0,206341 | 0,332504 | 3,819348 | +0,132396 |
| s11928 | frais_github | 0,234530 | 0,238396 | 0,479383 | 3,803675 | +0,103245 |
| s11929 | frais_github | 0,201917 | 0,202531 | 0,330705 | 3,838264 | +0,135859 |
| s11930 | frais_github | 0,186806 | 0,189173 | 0,327125 | 3,169812 | +0,150969 |
| s11931 | frais_github | 0,175031 | 0,175920 | 0,327871 | 3,833562 | +0,162744 |
| s11932 | frais_github | 0,138040 | 0,138752 | 0,322875 | 3,816661 | +0,199735 |
| s11933 | frais_github | 0,135690 | 0,136981 | 0,516284 | 3,764898 | +0,202086 |
| s11934 | frais_github | 0,186566 | 0,192610 | 0,373131 | 3,169511 | +0,151209 |
| s11935 | frais_github | 0,160825 | 0,162059 | 0,326764 | 3,794283 | +0,176950 |
| s11936 | frais_github | 0,076344 | 0,077702 | 0,504320 | 4,028729 | +0,261431 |
| s11937 | frais_github | 0,157419 | 0,157965 | 0,393336 | 3,836126 | +0,180356 |
| s11938 | frais_github | 0,191203 | 0,191883 | 0,329773 | 3,831080 | +0,146572 |
| s11939 | frais_github | 0,207707 | 0,208315 | 0,333214 | 3,858722 | +0,130068 |
| s11940 | frais_github | 0,137408 | 0,139350 | 0,321788 | 3,827528 | +0,200367 |
| s11941 | frais_github | 0,153494 | 0,156003 | 0,482535 | 4,520669 | +0,184281 |
| s11942 | frais_github | 0,141376 | 0,141872 | 0,322316 | 3,983744 | +0,196400 |
| s11943 | frais_github | 0,225273 | 0,228922 | 0,336489 | 3,796290 | +0,112502 |
| s11944 | frais_github | 0,206330 | 0,212788 | 0,337167 | 3,125733 | +0,131445 |
| s11945 | frais_github | 0,116909 | 0,118734 | 0,511698 | 4,385865 | +0,220866 |
| s11946 | frais_github | 0,195452 | 0,196920 | 0,333172 | 3,835605 | +0,142324 |
| s11947 | frais_github | 0,128896 | 0,129084 | 0,320903 | 2,780166 | +0,208879 |
| s11948 | frais_github | 0,235993 | 0,237294 | 0,336494 | 3,844020 | +0,101782 |
| s11949 | frais_github | 0,149364 | 0,149504 | 0,322643 | 3,839642 | +0,188412 |
| s11950 | frais_github | 0,157061 | 0,158141 | 0,468826 | 3,806553 | +0,180714 |
| s11951 | frais_github | 0,195540 | 0,195981 | 0,330055 | 3,796175 | +0,142235 |
| s11952 | frais_github | 0,250826 | 0,253070 | 0,340070 | 3,820619 | +0,086949 |
| s11953 | frais_github | 0,172258 | 0,176839 | 0,368337 | 3,078486 | +0,165517 |
| s11954 | frais_github | 0,097872 | 0,098080 | 0,316257 | 3,825302 | +0,239903 |
| s11955 | frais_github | 0,154003 | 0,154958 | 0,410553 | 4,889302 | +0,183772 |
| s11956 | frais_github | 0,178140 | 0,181558 | 0,362776 | 1,325164 | +0,159635 |
| s11957 | frais_github | 0,163620 | 0,164348 | 0,325484 | 3,840319 | +0,174155 |
| s11958 | frais_github | 0,168606 | 0,169674 | 0,327585 | 3,842692 | +0,169169 |
| s11959 | frais_github | 0,138180 | 0,138907 | 0,321812 | 3,828409 | +0,199595 |
| s11960 | frais_github | 0,119392 | 0,119949 | 0,318844 | 3,843093 | +0,218384 |
| s11961 | frais_github | 0,130031 | 0,130429 | 0,320282 | 3,128584 | +0,207744 |
| s11962 | frais_github | 0,148110 | 0,148508 | 0,323069 | 3,834449 | +0,189665 |
| s11963 | frais_github | 0,202757 | 0,206955 | 0,375855 | 2,998914 | +0,135018 |
| s11964 | frais_github | 0,155068 | 0,156145 | 0,324738 | 3,811058 | +0,182707 |
| s11965 | frais_github | 0,145237 | 0,146421 | 0,518833 | 3,826357 | +0,192538 |
| s11966 | frais_github | 0,104996 | 0,107351 | 0,506720 | 3,871755 | +0,232780 |
| s11967 | frais_github | 0,244798 | 0,246306 | 0,337913 | 3,816173 | +0,092977 |
| s11968 | frais_github | 0,207383 | 0,207574 | 0,333268 | 3,771004 | +0,130392 |
| s11969 | frais_github | 0,147690 | 0,148539 | 0,413897 | 3,832485 | +0,190085 |
| s11970 | frais_github | 0,143413 | 0,144180 | 0,323248 | 3,794393 | +0,194362 |
| s11971 | frais_github | 0,218596 | 0,219139 | 0,335788 | 3,789773 | +0,119179 |
| s11972 | frais_github | 0,237477 | 0,238220 | 0,336063 | 3,826712 | +0,100298 |
| s11973 | frais_github | 0,179156 | 0,181701 | 0,330907 | 3,809785 | +0,158619 |
| s11974 | frais_github | 0,142148 | 0,143775 | 0,368231 | 3,029512 | +0,195627 |
| s11975 | frais_github | 0,182559 | 0,183967 | 0,387976 | 4,274012 | +0,155217 |
| s11976 | frais_github | 0,188838 | 0,189219 | 0,329414 | 3,803689 | +0,148937 |
| s11977 | frais_github | 0,176165 | 0,177669 | 0,329085 | 3,829700 | +0,161611 |
| s11978 | frais_github | 0,156468 | 0,157790 | 0,324369 | 3,830642 | +0,181307 |
| s11979 | frais_github | 0,229755 | 0,231593 | 0,403367 | 3,833488 | +0,108020 |
| s11980 | frais_github | 0,271853 | 0,274129 | 0,344116 | 3,833498 | +0,065923 |
| s11981 | frais_ancre_locale | 0,267602 | 0,269395 | 0,341410 | 3,798427 | +0,070174 |
| s11982 | frais_ancre_locale | 0,211445 | 0,211728 | 0,366240 | 3,848252 | +0,126331 |
| s11983 | frais_ancre_locale | 0,130614 | 0,130779 | 0,320060 | 3,825037 | +0,207161 |
| s11984 | frais_ancre_locale | 0,146369 | 0,146729 | 0,323274 | 3,792659 | +0,191406 |
| s11985 | frais_ancre_locale | 0,131101 | 0,131266 | 0,320268 | 3,842135 | +0,206674 |
| s11986 | frais_ancre_locale | 0,133119 | 0,133791 | 0,321474 | 3,835809 | +0,204656 |
| s11987 | frais_ancre_locale | 0,202806 | 0,203253 | 0,331293 | 3,797314 | +0,134970 |

## 8.116.5 — Compagnons et batterie du réel tenu (rapportés, ne décident pas)

Relus depuis `extraction_8116.json` (batterie du réel tenue
§8.50, résumé fidèle des valeurs lues dans
`results_fast_v62_mtap_850/master_results.json`).

- **Scores** : S_sep 0,3378 ; maxsep 0,3392 ; s_norm 0,1680 ;
  stabilité 0,9959 ; robustesse 3,37×10⁻⁴¹ ; sharpness
  0,0099 ; MC 0,3511 ; seuil 69,57 %.
- **MC secondaire** : réel 0,3511 ; nuls médiane 0,3322, p95
  0,5070, min 0,3163, max 0,5331, **55/200 ≥ réel** — ne
  sépare pas, jamais seul.
- **Delta** : réel 3,805 ; nuls (200/200 avec Delta) médiane
  3,821, p95 4,079, min 1,232, max 4,889, 135/200 ≥ réel —
  ne sépare pas. Régime dominant « divergence ».
  Falsification vs nul : delta_vs_null 0,7335, seuil 0,5,
  significative = oui (cadre de mesure spectral, nommé tel
  quel).
- **L7a** : direction « down », confiance globale 0,4272
  (probabilités up 0,0000 / down 0,8637 / flat 0,1363,
  pénalité de contradiction 0,0000). **L7b** (mode light) :
  verdict **FRAGILE** — stabilité d'horizon FAIL (min 0,583 ;
  L1 1,000, L3 1,000, L5 0,583), walk-forward FAIL
  (t0_std 29,623), cohérence interne PASS. Graine/fenêtre/
  mélange/échelle non testés en mode light, nommé.
- **Cascade F1/F2** (5 seuils, % de progression, valeur brute
  du contrôle `MTAPCN` entre parenthèses) : T−2 F2 pré-onset
  0,54 % (MTAPCN −1,293) ; T−1 F1 pré-inflexion 60,74 %
  (−0,094) ; T0 Monte Carlo central 72,77 % (−0,026) ; T+1 F1
  post-décélération 92,11 % (+0,002) ; T+2 F2 post-attracteur
  92,11 % (+0,002). F1 vitesse max 1,4660 ; F2 courbure max
  1,1623. Contrôle monotone non décroissant (Spearman
  ordre/valeur 0,99996, n = 177). Le seuil MC du best_config
  (69,57 %) se situe entre T−1 et T0 — les deux lectures sont
  rapportées, aucune ne remplace l'autre.
- **Q1–Q6, top signatures du réel** (348 colonnes par Q ;
  Q5/Q6 clés anglaises : top signatures absentes, nommées non
  extractibles ; les scores Lyapunov de Q1/Q3, ~10¹⁵, sont
  rapportés tels quels depuis l'extraction, sans
  interprétation ajoutée) :
- Q1_Calme_vs_Chaos (348 colonnes) : DPCR1_Lyapunov (2783448397961791,500), GSTM1_Lyapunov (1785246805916356,000), CEACAM5_Lyapunov (1287787403082731,750).
- Q2_Tension_Seuil (348 colonnes) : MUC17_InformationD1 (5,361), CR2_Katz (4,841), MUC2_SampleEn (4,433).
- Q3_Agressivite (348 colonnes) : DPCR1_Lyapunov (2783448397961791,500), GSTM1_Lyapunov (1785246805916356,000), CEACAM5_Lyapunov (1287787403082731,750).
- Q4_Persistence (348 colonnes) : CR2_Higuchi (0,501), CR2_DFA (0,501), CR2_Katz (0,501).
- Q5_Actif_Receptif (348 colonnes) : REG4_KolmogorovLZ (14,605), CR2_KolmogorovLZ (14,218), MUC2_KolmogorovLZ (13,520).
- Q6_Actif_Receptif_Echelle (348 colonnes) : KRT20_SingularityFmax (244,089), REG4_SingularityFmax (207,828), MUC17_Lyapunov (192,249).
- **29 estimateurs du réel** (médianes brutes, tous
  disponibles en médiane) :

| Estimateur | Médiane brute | Classe | cross-z |
|---|---|---|---|
| Higuchi | 2,0058 | saturation | -0,2525 |
| DFA | 1,5895 | saturation | -0,3629 |
| Katz | 1,0942 | saturation | -0,4942 |
| Hurst | 0,4219 | null_reference | -0,6724 |
| SampleEn | 0,4413 | null_reference | -0,6673 |
| Petrosian | 1,0435 | saturation | -0,5076 |
| Sevcik | 1,7011 | saturation | -0,3333 |
| BoxCounting | 1,5134 | saturation | -0,3831 |
| PermutationEntropy | 0,9787 | saturation | -0,5248 |
| CorrelationD2 | 3,4503 | criticality | 0,1305 |
| GrassbergerProcaccia | 3,4503 | criticality | 0,1305 |
| InformationD1 | 0,9713 | criticality | -0,5268 |
| VisibilityGraph | 2,1194 | criticality | -0,2224 |
| TwoNN | 2,4674 | criticality | -0,1301 |
| DANCo | 3,2397 | criticality | 0,0747 |
| Fisher | 6,3368 | criticality | 0,8958 |
| LevinaBickel | 6,8242 | divergence | 1,0250 |
| PCAIntrinsic | 6,7019 | divergence | 0,9926 |
| LocalPCA | 4,7663 | divergence | 0,4794 |
| GraphDimension | 1,3590 | divergence | -0,4240 |
| PersistentHomology | 1,7288 | divergence | -0,3259 |
| MFA | 6,0000 | divergence | 0,8065 |
| KolmogorovLZ | 20,0000 | divergence | 4,5184 |
| SpectralBeta | -0,0124 | null_reference | -0,7876 |
| SpectralDimension | 2,5062 | null_reference | -0,1198 |
| Hurst2mH | 1,5781 | saturation | -0,3659 |
| Lyapunov | 0,3746 | null_reference | -0,6850 |
| MultifractalDeltaAlpha | 0,1346 | null_reference | -0,7486 |
| SingularityFmax | 1,0000 | null_reference | -0,5192 |

- **4 tests de bruit** (`estimator_four_tests`, statut
  completed) : 28/29 estimateurs calculés (Lyapunov non
  calculé dans les quatre tests, nommé ; sa médiane brute
  ci-dessus vient de la synthèse de lecture) ; diagnostic
  bruit : colonne CLCA1, seuil optimal 69,57 %, étiquette
  « Proxy de variance modéré », niveau MEDIUM_HIGH, score
  proxy moyen 0,6879 (max 0,872, min 0,550), 12/12 scores
  complets. Le détail par flux × estimateur vit dans
  `extraction_8116.json` (`batterie_reel.estimator_four_tests.by_flux`).

Aucun test direct nouveau dans ce lot (PRMT5, survie, écrans :
§8.114 les a faits) ; ce lot ne teste que la distribution
nulle sur cette série.

## 8.116.6 — Ce que cela change et ne change pas

Change : le manque nommé en §8.114 (« consolidation 200 nuls
de la série MTAP ») est comblé. L'arbitrage MTAP §8.46/§8.50
n'est plus « TIENT à 13 nuls » mais **SOLIDE à 200 nuls sur
S_sep** (95,5 % sous le plancher, rang 201/201), avec le
secondaire maxsep SOLIDE au seuil exact (95,0 %) et les
marges nommées §8.116.3.

Ne change pas : **le registre** — gelé d'avance hors registre
(même cohorte et mêmes flux que la paire TCGA v4, contrôle
KRAS ; pas une paire indépendante), il reste ce que les paires
en font : 8 SOLIDES / 18 paires jugées au gel de ce protocole,
**8 SOLIDES / 19 paires jugées** après la §8.115 du même jour,
compte stratifié 6/7 sous chaque variante §8.113 inchangé.
Ne changent pas non plus : §8.36 (pas de rupture sous l'ordre
MTAP), §8.114 (PRMT5 hit pan-cancer rang 9/17 916, rien en
pancréas seul à FDR < 0,05, délétion MTAP pronostique HR
ajusté 1,78, écrans inhibiteurs négatifs, vopimetostat
toujours sans NCT de phase 3), §8.112 (le seuil n'a pas séparé
la réponse thérapeutique mesurée). Le MC ne sépare pas
(55/200 ≥ réel), Delta ne sépare pas (135/200 ≥ réel).
Aucun remède n'est démontré ; la combinaison vopimetostat +
daraxonrasib reste non prouvée. Ces faits coexistent, aucun
ne remplace l'autre.

## 8.116.7 — Limites (protocole §6, reprises telles quelles)

- n = 177 tumeurs, 12 flux ; nul = permutation conjointe des
  lignes de flux, contrôle MTAPCN intact : il ne teste que
  l'ordre MTAP, pas la structure marginale ni la composition.
- 13 des 200 nuls ont déjà été vus (§8.46/§8.50) : convention
  des consolidations du projet, nommée ; les comptages frais
  seuls (187) sont rapportés §8.116.3 — principal 95,2 %,
  secondaire 94,7 %, nommés sans choix après coup.
- S_sep ≈ max_separation (stabilité ~0,99) : distribution
  d'un maximum sur les seuils, sensible au `best_config`
  choisi par run ; nul s11858 quasi égal au réel en maxsep
  (+0,0020).
- Le plancher 0,07 et le seuil 95 % sont des critères hérités,
  pas des lois physiques ; le secondaire passe au seuil exact.
- L7b en mode light seulement ; Lyapunov non calculé dans les
  4 tests de bruit ; top signatures Q5/Q6 clés anglaises non
  extractibles.
- Artefacts GitHub en rétention limitée ; les 180
  master_results.json déballés vivent dans
  `lot_8116/results_fast_gha_8116_mtap_nul_s<graine>/` et les
  18 zip dans `~/workspace/browser_downloads/sess-1808975319/`
  — archivage durable à la publication conjointe par le
  parent.

## 8.116.8 — Provenance (résumé, détail dans PROVENANCE_8116.md)

Données : TCGA-PAAD v4 MTAP (RSEM + GISTIC Broad GDAC
Firehose 2016-01-28, provenance d'origine
`PROVENANCE_mtap_series.md`), CSV réel SHA-256 `578b8d3b…`
(177 × 13, contrôle MTAPCN + 12 flux, ordre CN MTAP
croissant) ; protocole gelé SHA-256 `5c99cfff…` ; builder de
nuls SHA-256 `298a7791…`, porte d'équivalence s1011 SHA-256
`e074becc…` octet à octet ; workflow SHA-256 `b1ef18d6…`, run
GitHub 47573928254 (18/18) ; extraction SHA-256 `f92939a8…`,
table SHA-256 `9a28e4de…` ; vérification indépendante écart 0
sur 824 comparaisons. Nature des lignes : 177 tumeurs TCGA
mesurées (expression RSEM résidus v4 + CN MTAP GISTIC),
nuls = permutations des lignes réelles entières, 13 existants
+ 187 frais graines 11801–11987. Ce qui manque : §8.116.7.
Publication conjointe §8.115 + §8.116 par le parent, selon le
mandat du jour ; aucune fusion livre blanc, aucun PDF, aucune
poussée dans ce chantier.

— Fin de la §8.116. —
