# Texte Markdown d'insertion des figures — Chantier A, 28 novembre 2026

**Mode d'emploi pour le coordinateur (fusion) :** chaque bloc ci-dessous est prêt à coller tel quel dans la section indiquée, juste avant son marqueur de fin (« — Fin de la §8.x. — »). Le chemin d'image `figures/fig_….png` suppose que le dossier `figures/` (avec son `MANIFESTE.md`) est copié à côté du livre blanc au moment du build PDF ; si le gabarit de build (`.src/`) exige un autre emplacement, adapter le préfixe de chemin, sans toucher aux légendes ni aux SHAs.

**Placement choisi : dans la section de la paire, pas en annexe.** Justification : la figure doit se lire à côté de son verdict (le lecteur voit la cascade et la carte de séparation en même temps que les chiffres `maxsep` qu'elles portent). Une annexe « Figures » regroupant les 37 images couperait ce lien et obligerait le lecteur à naviguer entre deux endroits pour un seul jugement. Repli possible : si le PDF devient trop lourd, regrouper les 37 figures en annexe avec les mêmes légendes — le texte ci-dessous reste valable, seul le placement change.

**Convention SHA :** tronqués à 12 caractères dans les légendes, comme dans le livre blanc ; complets dans `figures/MANIFESTE.md`.

## TCGA v4 — §8.4

**Placement :** fin de la §8.4, avant le marqueur « — Fin de la §8.4. — ».

### TCGA v4 — threshold-scan

```markdown
![TCGA v4 — threshold-scan](figures/fig_tcga-v4_threshold-scan.png)

**Figure — Cascade (seuil critique), TCGA v4.** Courbe d'émergence du seuil critique produite par le pipeline v6.2 : score de séparation moyen en fonction du seuil candidat (%), seuil optimal en pointillés rouges. Run réel `results_fast_v62_tcga_v4` (n=178, 12 flux). Scores `maxsep` (§8.98, 200 nuls) : réel 0,4623, médiane des nuls 0,1852, p95 des nuls 0,2716, 100,0 % des nuls sous le plancher 0,07 — verdict **SOLIDE**. Provenance : PNG `threshold_scan.png` du run réel `results_fast_v62_tcga_v4`, SHA-256 `3591405e6a48…` ; `master_results.json` du run, SHA-256 `1506f23dcfe4…` (SHAs complets : `figures/MANIFESTE.md`). Copie bit-à-bit, aucune régénération.
```

### TCGA v4 — separation-heatmap

```markdown
![TCGA v4 — separation-heatmap](figures/fig_tcga-v4_separation-heatmap.png)

**Figure — Séparation des régimes, TCGA v4.** Carte de chaleur des caractéristiques regroupées par classe (saturation, criticality, divergence, null reference) et par question Q1–Q5, produite par le pipeline v6.2 sur le run réel `results_fast_v62_tcga_v4` (n=178, 12 flux). C'est sur ces séparations par caractéristique que se lit le `maxsep` (|d de Cohen| maximal). Scores `maxsep` (§8.98, 200 nuls) : réel 0,4623, médiane des nuls 0,1852, p95 des nuls 0,2716, 100,0 % des nuls sous le plancher 0,07 — verdict **SOLIDE**. Provenance : PNG `separation_heatmap.png` du run réel `results_fast_v62_tcga_v4`, SHA-256 `ed90a1db34e1…` ; `master_results.json` du run, SHA-256 `1506f23dcfe4…` (SHAs complets : `figures/MANIFESTE.md`). Copie bit-à-bit, aucune régénération.
```

## GSE71729 — §8.10

**Placement :** fin de la §8.10, avant le marqueur de fin.

### GSE71729 — threshold-scan

```markdown
![GSE71729 — threshold-scan](figures/fig_gse71729_threshold-scan.png)

**Figure — Cascade (seuil critique), GSE71729.** Courbe d'émergence du seuil critique produite par le pipeline v6.2 : score de séparation moyen en fonction du seuil candidat (%), seuil optimal en pointillés rouges. Run réel `results_fast_v62_geo71729` (n=145, 12 flux). Scores `maxsep` (§8.98, 200 nuls) : réel 0,2593, médiane des nuls 0,1916, p95 des nuls 0,2722, 45,5 % des nuls sous le plancher 0,07 — verdict **NON**. Provenance : PNG `threshold_scan.png` du run réel `results_fast_v62_geo71729`, SHA-256 `f38a62bd9564…` ; `master_results.json` du run, SHA-256 `34f557bbe985…` (SHAs complets : `figures/MANIFESTE.md`). Copie bit-à-bit, aucune régénération.
```

### GSE71729 — separation-heatmap

```markdown
![GSE71729 — separation-heatmap](figures/fig_gse71729_separation-heatmap.png)

**Figure — Séparation des régimes, GSE71729.** Carte de chaleur des caractéristiques regroupées par classe (saturation, criticality, divergence, null reference) et par question Q1–Q5, produite par le pipeline v6.2 sur le run réel `results_fast_v62_geo71729` (n=145, 12 flux). C'est sur ces séparations par caractéristique que se lit le `maxsep` (|d de Cohen| maximal). Scores `maxsep` (§8.98, 200 nuls) : réel 0,2593, médiane des nuls 0,1916, p95 des nuls 0,2722, 45,5 % des nuls sous le plancher 0,07 — verdict **NON**. Provenance : PNG `separation_heatmap.png` du run réel `results_fast_v62_geo71729`, SHA-256 `31102306fdbf…` ; `master_results.json` du run, SHA-256 `34f557bbe985…` (SHAs complets : `figures/MANIFESTE.md`). Copie bit-à-bit, aucune régénération.
```

## GSE62452 — §8.13

**Placement :** fin de la §8.13, avant le marqueur de fin.

### GSE62452 — threshold-scan

```markdown
![GSE62452 — threshold-scan](figures/fig_gse62452_threshold-scan.png)

**Figure — Cascade (seuil critique), GSE62452.** Courbe d'émergence du seuil critique produite par le pipeline v6.2 : score de séparation moyen en fonction du seuil candidat (%), seuil optimal en pointillés rouges. Run réel `results_fast_v62_geo62452` (n=69, 12 flux). Scores `maxsep` (§8.98, 200 nuls) : réel 0,3100, médiane des nuls 0,2415, p95 des nuls 0,3539, 48,5 % des nuls sous le plancher 0,07 — verdict **NON**. Provenance : PNG `threshold_scan.png` du run réel `results_fast_v62_geo62452`, SHA-256 `a7593ffd7314…` ; `master_results.json` du run, SHA-256 `0d4196f1da60…` (SHAs complets : `figures/MANIFESTE.md`). Copie bit-à-bit, aucune régénération.
```

### GSE62452 — separation-heatmap

```markdown
![GSE62452 — separation-heatmap](figures/fig_gse62452_separation-heatmap.png)

**Figure — Séparation des régimes, GSE62452.** Carte de chaleur des caractéristiques regroupées par classe (saturation, criticality, divergence, null reference) et par question Q1–Q5, produite par le pipeline v6.2 sur le run réel `results_fast_v62_geo62452` (n=69, 12 flux). C'est sur ces séparations par caractéristique que se lit le `maxsep` (|d de Cohen| maximal). Scores `maxsep` (§8.98, 200 nuls) : réel 0,3100, médiane des nuls 0,2415, p95 des nuls 0,3539, 48,5 % des nuls sous le plancher 0,07 — verdict **NON**. Provenance : PNG `separation_heatmap.png` du run réel `results_fast_v62_geo62452`, SHA-256 `fc8ccf73981e…` ; `master_results.json` du run, SHA-256 `0d4196f1da60…` (SHAs complets : `figures/MANIFESTE.md`). Copie bit-à-bit, aucune régénération.
```

## ICGC — §8.16

**Placement :** fin de la §8.16, avant le marqueur de fin.

### ICGC — threshold-scan

```markdown
![ICGC — threshold-scan](figures/fig_icgc_threshold-scan.png)

**Figure — Cascade (seuil critique), ICGC.** Courbe d'émergence du seuil critique produite par le pipeline v6.2 : score de séparation moyen en fonction du seuil candidat (%), seuil optimal en pointillés rouges. Run réel `results_fast_v62_icgc` (n=70, 12 flux). Scores `maxsep` (§8.98, 200 nuls) : réel 0,4080, médiane des nuls 0,2372, p95 des nuls 0,3365, 95,5 % des nuls sous le plancher 0,07 — verdict **SOLIDE**. Provenance : PNG `threshold_scan.png` du run réel `results_fast_v62_icgc`, SHA-256 `a494e42aae9a…` ; `master_results.json` du run, SHA-256 `81c7e2a94359…` (SHAs complets : `figures/MANIFESTE.md`). Copie bit-à-bit, aucune régénération.
```

### ICGC — separation-heatmap

```markdown
![ICGC — separation-heatmap](figures/fig_icgc_separation-heatmap.png)

**Figure — Séparation des régimes, ICGC.** Carte de chaleur des caractéristiques regroupées par classe (saturation, criticality, divergence, null reference) et par question Q1–Q5, produite par le pipeline v6.2 sur le run réel `results_fast_v62_icgc` (n=70, 12 flux). C'est sur ces séparations par caractéristique que se lit le `maxsep` (|d de Cohen| maximal). Scores `maxsep` (§8.98, 200 nuls) : réel 0,4080, médiane des nuls 0,2372, p95 des nuls 0,3365, 95,5 % des nuls sous le plancher 0,07 — verdict **SOLIDE**. Provenance : PNG `separation_heatmap.png` du run réel `results_fast_v62_icgc`, SHA-256 `3c4be1dbb00b…` ; `master_results.json` du run, SHA-256 `81c7e2a94359…` (SHAs complets : `figures/MANIFESTE.md`). Copie bit-à-bit, aucune régénération.
```

### ICGC — csd-correlation

```markdown
![ICGC — csd-correlation](figures/fig_icgc_csd-correlation.png)

**Figure — Corrélation CSD vs dérivée première (f'), ICGC.** À gauche, corrélation du signal CSD de chaque flux avec la dérivée première ; à droite, corrélation de chaque estimateur CSD avec f'. Run réel `results_fast_v62_icgc` (n=70, 12 flux). Pertinente ici parce que le §8.47 explique l'inversion immunitaire ICGC par la structure du signal (falaise, pas gradient) et le plancher du nul ; la figure donne la structure de corrélation CSD du run réel ICGC, pièce du dossier. Scores `maxsep` (§8.98, 200 nuls) : réel 0,4080, médiane des nuls 0,2372, p95 des nuls 0,3365, 95,5 % des nuls sous le plancher 0,07 — verdict **SOLIDE**. Provenance : PNG `csd_correlation.png` du run réel `results_fast_v62_icgc`, SHA-256 `e67b86fefedc…` ; `master_results.json` du run, SHA-256 `81c7e2a94359…` (SHAs complets : `figures/MANIFESTE.md`). Copie bit-à-bit, aucune régénération.
```

## Immunitaire TCGA — §8.23

**Placement :** fin de la §8.23, avant le marqueur de fin.

### Immunitaire TCGA — threshold-scan

```markdown
![Immunitaire TCGA — threshold-scan](figures/fig_immune-tcga_threshold-scan.png)

**Figure — Cascade (seuil critique), Immunitaire TCGA.** Courbe d'émergence du seuil critique produite par le pipeline v6.2 : score de séparation moyen en fonction du seuil candidat (%), seuil optimal en pointillés rouges. Run réel `results_fast_v62_immune_tcga` (n=178, 12 flux). Scores `maxsep` (§8.98, 200 nuls) : réel 0,5309, médiane des nuls 0,1802, p95 des nuls 0,3047, 100,0 % des nuls sous le plancher 0,07 — verdict **SOLIDE**. Provenance : PNG `threshold_scan.png` du run réel `results_fast_v62_immune_tcga`, SHA-256 `63890a57f5be…` ; `master_results.json` du run, SHA-256 `c6cccebfa4ba…` (SHAs complets : `figures/MANIFESTE.md`). Copie bit-à-bit, aucune régénération.
```

### Immunitaire TCGA — separation-heatmap

```markdown
![Immunitaire TCGA — separation-heatmap](figures/fig_immune-tcga_separation-heatmap.png)

**Figure — Séparation des régimes, Immunitaire TCGA.** Carte de chaleur des caractéristiques regroupées par classe (saturation, criticality, divergence, null reference) et par question Q1–Q5, produite par le pipeline v6.2 sur le run réel `results_fast_v62_immune_tcga` (n=178, 12 flux). C'est sur ces séparations par caractéristique que se lit le `maxsep` (|d de Cohen| maximal). Scores `maxsep` (§8.98, 200 nuls) : réel 0,5309, médiane des nuls 0,1802, p95 des nuls 0,3047, 100,0 % des nuls sous le plancher 0,07 — verdict **SOLIDE**. Provenance : PNG `separation_heatmap.png` du run réel `results_fast_v62_immune_tcga`, SHA-256 `f99063af77be…` ; `master_results.json` du run, SHA-256 `c6cccebfa4ba…` (SHAs complets : `figures/MANIFESTE.md`). Copie bit-à-bit, aucune régénération.
```

### Immunitaire TCGA — csd-correlation

```markdown
![Immunitaire TCGA — csd-correlation](figures/fig_immune-tcga_csd-correlation.png)

**Figure — Corrélation CSD vs dérivée première (f'), Immunitaire TCGA.** À gauche, corrélation du signal CSD de chaque flux avec la dérivée première ; à droite, corrélation de chaque estimateur CSD avec f'. Run réel `results_fast_v62_immune_tcga` (n=178, 12 flux). Pertinente ici parce que la corrélation inter-flux est le sujet même de la section : le §8.48 montre que la domination immunitaire est un effet de corrélation (|r| moyen 0,556 entre flux immunitaires). La figure montre que les 12 flux immunitaires corrèlent tous négativement avec la dérivée première (f'), entre −0,65 et −0,72 environ. Scores `maxsep` (§8.98, 200 nuls) : réel 0,5309, médiane des nuls 0,1802, p95 des nuls 0,3047, 100,0 % des nuls sous le plancher 0,07 — verdict **SOLIDE**. Provenance : PNG `csd_correlation.png` du run réel `results_fast_v62_immune_tcga`, SHA-256 `05fcb448ef87…` ; `master_results.json` du run, SHA-256 `c6cccebfa4ba…` (SHAs complets : `figures/MANIFESTE.md`). Copie bit-à-bit, aucune régénération.
```

## PARP TCGA — §8.24

**Placement :** fin de la §8.24, avant le marqueur de fin.

### PARP TCGA — threshold-scan

```markdown
![PARP TCGA — threshold-scan](figures/fig_parp-tcga_threshold-scan.png)

**Figure — Cascade (seuil critique), PARP TCGA.** Courbe d'émergence du seuil critique produite par le pipeline v6.2 : score de séparation moyen en fonction du seuil candidat (%), seuil optimal en pointillés rouges. Run réel `results_fast_v62_parp_tcga` (n=178, 12 flux). Scores `maxsep` (§8.98, 200 nuls) : réel 0,3680, médiane des nuls 0,1763, p95 des nuls 0,2804, 97,0 % des nuls sous le plancher 0,07 — verdict **SOLIDE**. Provenance : PNG `threshold_scan.png` du run réel `results_fast_v62_parp_tcga`, SHA-256 `487472ba3231…` ; `master_results.json` du run, SHA-256 `bd4f1427158b…` (SHAs complets : `figures/MANIFESTE.md`). Copie bit-à-bit, aucune régénération.
```

### PARP TCGA — separation-heatmap

```markdown
![PARP TCGA — separation-heatmap](figures/fig_parp-tcga_separation-heatmap.png)

**Figure — Séparation des régimes, PARP TCGA.** Carte de chaleur des caractéristiques regroupées par classe (saturation, criticality, divergence, null reference) et par question Q1–Q5, produite par le pipeline v6.2 sur le run réel `results_fast_v62_parp_tcga` (n=178, 12 flux). C'est sur ces séparations par caractéristique que se lit le `maxsep` (|d de Cohen| maximal). Scores `maxsep` (§8.98, 200 nuls) : réel 0,3680, médiane des nuls 0,1763, p95 des nuls 0,2804, 97,0 % des nuls sous le plancher 0,07 — verdict **SOLIDE**. Provenance : PNG `separation_heatmap.png` du run réel `results_fast_v62_parp_tcga`, SHA-256 `d406f6b43fff…` ; `master_results.json` du run, SHA-256 `bd4f1427158b…` (SHAs complets : `figures/MANIFESTE.md`). Copie bit-à-bit, aucune régénération.
```

### PARP TCGA — csd-correlation

```markdown
![PARP TCGA — csd-correlation](figures/fig_parp-tcga_csd-correlation.png)

**Figure — Corrélation CSD vs dérivée première (f'), PARP TCGA.** À gauche, corrélation du signal CSD de chaque flux avec la dérivée première ; à droite, corrélation de chaque estimateur CSD avec f'. Run réel `results_fast_v62_parp_tcga` (n=178, 12 flux). Pertinente ici parce que l'axe BRCA2/ATR/RAD51 est un axe de flux corrélés ; la figure montre comment chaque flux de réparation corrèle avec la dérivée première, ce qui éclaire pourquoi l'axe tient ensemble. Scores `maxsep` (§8.98, 200 nuls) : réel 0,3680, médiane des nuls 0,1763, p95 des nuls 0,2804, 97,0 % des nuls sous le plancher 0,07 — verdict **SOLIDE**. Provenance : PNG `csd_correlation.png` du run réel `results_fast_v62_parp_tcga`, SHA-256 `ae490a97c7a9…` ; `master_results.json` du run, SHA-256 `bd4f1427158b…` (SHAs complets : `figures/MANIFESTE.md`). Copie bit-à-bit, aucune régénération.
```

## DepMap — §8.30

**Placement :** fin de la §8.30, avant le marqueur de fin.

### DepMap — threshold-scan

```markdown
![DepMap — threshold-scan](figures/fig_depmap_threshold-scan.png)

**Figure — Cascade (seuil critique), DepMap.** Courbe d'émergence du seuil critique produite par le pipeline v6.2 : score de séparation moyen en fonction du seuil candidat (%), seuil optimal en pointillés rouges. Run réel `results_fast_v62_depmap` (n=45, 12 flux). Scores `maxsep` (§8.98, 200 nuls) : réel 0,4436, médiane des nuls 0,2777, p95 des nuls 0,4087, 87,0 % des nuls sous le plancher 0,07 — verdict **FRAGILE**. Provenance : PNG `threshold_scan.png` du run réel `results_fast_v62_depmap`, SHA-256 `689247b9d0f7…` ; `master_results.json` du run, SHA-256 `5859c6fd6599…` (SHAs complets : `figures/MANIFESTE.md`). Copie bit-à-bit, aucune régénération.
```

### DepMap — separation-heatmap

```markdown
![DepMap — separation-heatmap](figures/fig_depmap_separation-heatmap.png)

**Figure — Séparation des régimes, DepMap.** Carte de chaleur des caractéristiques regroupées par classe (saturation, criticality, divergence, null reference) et par question Q1–Q5, produite par le pipeline v6.2 sur le run réel `results_fast_v62_depmap` (n=45, 12 flux). C'est sur ces séparations par caractéristique que se lit le `maxsep` (|d de Cohen| maximal). Scores `maxsep` (§8.98, 200 nuls) : réel 0,4436, médiane des nuls 0,2777, p95 des nuls 0,4087, 87,0 % des nuls sous le plancher 0,07 — verdict **FRAGILE**. Provenance : PNG `separation_heatmap.png` du run réel `results_fast_v62_depmap`, SHA-256 `9a344e6ee3a1…` ; `master_results.json` du run, SHA-256 `5859c6fd6599…` (SHAs complets : `figures/MANIFESTE.md`). Copie bit-à-bit, aucune régénération.
```

## HP35 (biophysique) — §8.31

**Placement :** §8.31, sous-partie HP35 (lot étendu v6.1/v6.2, biophysique).

### HP35 (biophysique) — threshold-scan

```markdown
![HP35 (biophysique) — threshold-scan](figures/fig_hp35_threshold-scan.png)

**Figure — Cascade (seuil critique), HP35 (biophysique).** Courbe d'émergence du seuil critique produite par le pipeline v6.2 : score de séparation moyen en fonction du seuil candidat (%), seuil optimal en pointillés rouges. Run réel `results_fast_v62_hp35` (n=1000, 7 flux). Scores `maxsep` (§8.98, 200 nuls) : réel 1,7718, médiane des nuls 0,1056, p95 des nuls 0,1787, 100,0 % des nuls sous le plancher 0,07 — verdict **SOLIDE**. Provenance : PNG `threshold_scan.png` du run réel `results_fast_v62_hp35`, SHA-256 `8ee7fafd84b6…` ; `master_results.json` du run, SHA-256 `07a1b5e03ed2…` (SHAs complets : `figures/MANIFESTE.md`). Copie bit-à-bit, aucune régénération.
```

### HP35 (biophysique) — separation-heatmap

```markdown
![HP35 (biophysique) — separation-heatmap](figures/fig_hp35_separation-heatmap.png)

**Figure — Séparation des régimes, HP35 (biophysique).** Carte de chaleur des caractéristiques regroupées par classe (saturation, criticality, divergence, null reference) et par question Q1–Q5, produite par le pipeline v6.2 sur le run réel `results_fast_v62_hp35` (n=1000, 7 flux). C'est sur ces séparations par caractéristique que se lit le `maxsep` (|d de Cohen| maximal). Scores `maxsep` (§8.98, 200 nuls) : réel 1,7718, médiane des nuls 0,1056, p95 des nuls 0,1787, 100,0 % des nuls sous le plancher 0,07 — verdict **SOLIDE**. Provenance : PNG `separation_heatmap.png` du run réel `results_fast_v62_hp35`, SHA-256 `df06138a1f08…` ; `master_results.json` du run, SHA-256 `07a1b5e03ed2…` (SHAs complets : `figures/MANIFESTE.md`). Copie bit-à-bit, aucune régénération.
```

## GSE21501 — §8.69

**Placement :** fin de la §8.69, avant le marqueur de fin.

### GSE21501 — threshold-scan

```markdown
![GSE21501 — threshold-scan](figures/fig_gse21501_threshold-scan.png)

**Figure — Cascade (seuil critique), GSE21501.** Courbe d'émergence du seuil critique produite par le pipeline v6.2 : score de séparation moyen en fonction du seuil candidat (%), seuil optimal en pointillés rouges. Run réel `results_fast_v62_869_geo21501` (n=132, 12 flux). Scores `maxsep` (§8.98, 200 nuls) : réel 0,2121, médiane des nuls 0,2016, p95 des nuls 0,2820, 3,0 % des nuls sous le plancher 0,07 — verdict **NON**. Provenance : PNG `threshold_scan.png` du run réel `results_fast_v62_869_geo21501`, SHA-256 `533ba995f612…` ; `master_results.json` du run, SHA-256 `684a51fe58ee…` (SHAs complets : `figures/MANIFESTE.md`). Copie bit-à-bit, aucune régénération.
```

### GSE21501 — separation-heatmap

```markdown
![GSE21501 — separation-heatmap](figures/fig_gse21501_separation-heatmap.png)

**Figure — Séparation des régimes, GSE21501.** Carte de chaleur des caractéristiques regroupées par classe (saturation, criticality, divergence, null reference) et par question Q1–Q5, produite par le pipeline v6.2 sur le run réel `results_fast_v62_869_geo21501` (n=132, 12 flux). C'est sur ces séparations par caractéristique que se lit le `maxsep` (|d de Cohen| maximal). Scores `maxsep` (§8.98, 200 nuls) : réel 0,2121, médiane des nuls 0,2016, p95 des nuls 0,2820, 3,0 % des nuls sous le plancher 0,07 — verdict **NON**. Provenance : PNG `separation_heatmap.png` du run réel `results_fast_v62_869_geo21501`, SHA-256 `1fd2aaea94e6…` ; `master_results.json` du run, SHA-256 `684a51fe58ee…` (SHAs complets : `figures/MANIFESTE.md`). Copie bit-à-bit, aucune régénération.
```

## GSE79668 — §8.70

**Placement :** fin de la §8.70, avant le marqueur de fin.

### GSE79668 — threshold-scan

```markdown
![GSE79668 — threshold-scan](figures/fig_gse79668_threshold-scan.png)

**Figure — Cascade (seuil critique), GSE79668.** Courbe d'émergence du seuil critique produite par le pipeline v6.2 : score de séparation moyen en fonction du seuil candidat (%), seuil optimal en pointillés rouges. Run réel `results_fast_v62_870_geo79668` (n=51, 12 flux). Scores `maxsep` (§8.98, 200 nuls) : réel 0,4104, médiane des nuls 0,2811, p95 des nuls 0,3666, 90,0 % des nuls sous le plancher 0,07 — verdict **FRAGILE**. Provenance : PNG `threshold_scan.png` du run réel `results_fast_v62_870_geo79668`, SHA-256 `183ad486af36…` ; `master_results.json` du run, SHA-256 `e985c1362128…` (SHAs complets : `figures/MANIFESTE.md`). Copie bit-à-bit, aucune régénération.
```

### GSE79668 — separation-heatmap

```markdown
![GSE79668 — separation-heatmap](figures/fig_gse79668_separation-heatmap.png)

**Figure — Séparation des régimes, GSE79668.** Carte de chaleur des caractéristiques regroupées par classe (saturation, criticality, divergence, null reference) et par question Q1–Q5, produite par le pipeline v6.2 sur le run réel `results_fast_v62_870_geo79668` (n=51, 12 flux). C'est sur ces séparations par caractéristique que se lit le `maxsep` (|d de Cohen| maximal). Scores `maxsep` (§8.98, 200 nuls) : réel 0,4104, médiane des nuls 0,2811, p95 des nuls 0,3666, 90,0 % des nuls sous le plancher 0,07 — verdict **FRAGILE**. Provenance : PNG `separation_heatmap.png` du run réel `results_fast_v62_870_geo79668`, SHA-256 `5a3ec63164e7…` ; `master_results.json` du run, SHA-256 `e985c1362128…` (SHAs complets : `figures/MANIFESTE.md`). Copie bit-à-bit, aucune régénération.
```

## GSE60979 — §8.71

**Placement :** fin de la §8.71, avant le marqueur de fin.

### GSE60979 — threshold-scan

```markdown
![GSE60979 — threshold-scan](figures/fig_gse60979_threshold-scan.png)

**Figure — Cascade (seuil critique), GSE60979.** Courbe d'émergence du seuil critique produite par le pipeline v6.2 : score de séparation moyen en fonction du seuil candidat (%), seuil optimal en pointillés rouges. Run réel `results_fast_v62_871_geo60979` (n=49, 12 flux). Scores `maxsep` (§8.98, 200 nuls) : réel 0,4418, médiane des nuls 0,2842, p95 des nuls 0,3879, 92,0 % des nuls sous le plancher 0,07 — verdict **FRAGILE**. Provenance : PNG `threshold_scan.png` du run réel `results_fast_v62_871_geo60979`, SHA-256 `8b1a63c89239…` ; `master_results.json` du run, SHA-256 `9a6559a540d3…` (SHAs complets : `figures/MANIFESTE.md`). Copie bit-à-bit, aucune régénération.
```

### GSE60979 — separation-heatmap

```markdown
![GSE60979 — separation-heatmap](figures/fig_gse60979_separation-heatmap.png)

**Figure — Séparation des régimes, GSE60979.** Carte de chaleur des caractéristiques regroupées par classe (saturation, criticality, divergence, null reference) et par question Q1–Q5, produite par le pipeline v6.2 sur le run réel `results_fast_v62_871_geo60979` (n=49, 12 flux). C'est sur ces séparations par caractéristique que se lit le `maxsep` (|d de Cohen| maximal). Scores `maxsep` (§8.98, 200 nuls) : réel 0,4418, médiane des nuls 0,2842, p95 des nuls 0,3879, 92,0 % des nuls sous le plancher 0,07 — verdict **FRAGILE**. Provenance : PNG `separation_heatmap.png` du run réel `results_fast_v62_871_geo60979`, SHA-256 `7b26d7c9d918…` ; `master_results.json` du run, SHA-256 `9a6559a540d3…` (SHAs complets : `figures/MANIFESTE.md`). Copie bit-à-bit, aucune régénération.
```

## GSE131050 Yeh FF — §8.74

**Placement :** fin de la §8.74, avant le marqueur de fin.

### GSE131050 Yeh FF — threshold-scan

```markdown
![GSE131050 Yeh FF — threshold-scan](figures/fig_gse131050-yeh-ff_threshold-scan.png)

**Figure — Cascade (seuil critique), GSE131050 Yeh FF.** Courbe d'émergence du seuil critique produite par le pipeline v6.2 : score de séparation moyen en fonction du seuil candidat (%), seuil optimal en pointillés rouges. Run réel `results_fast_v62_874_yeh_ff` (n=42, 12 flux). Scores `maxsep` (§8.98, 200 nuls) : réel 0,3220, médiane des nuls 0,2110, p95 des nuls 0,2900, 78,0 % des nuls sous le plancher 0,07 — verdict **FRAGILE**. Provenance : PNG `threshold_scan.png` du run réel `results_fast_v62_874_yeh_ff`, SHA-256 `2cab844e9b29…` ; `master_results.json` du run, SHA-256 `0a8d9503fc9d…` (SHAs complets : `figures/MANIFESTE.md`). Copie bit-à-bit, aucune régénération.
```

### GSE131050 Yeh FF — separation-heatmap

```markdown
![GSE131050 Yeh FF — separation-heatmap](figures/fig_gse131050-yeh-ff_separation-heatmap.png)

**Figure — Séparation des régimes, GSE131050 Yeh FF.** Carte de chaleur des caractéristiques regroupées par classe (saturation, criticality, divergence, null reference) et par question Q1–Q5, produite par le pipeline v6.2 sur le run réel `results_fast_v62_874_yeh_ff` (n=42, 12 flux). C'est sur ces séparations par caractéristique que se lit le `maxsep` (|d de Cohen| maximal). Scores `maxsep` (§8.98, 200 nuls) : réel 0,3220, médiane des nuls 0,2110, p95 des nuls 0,2900, 78,0 % des nuls sous le plancher 0,07 — verdict **FRAGILE**. Provenance : PNG `separation_heatmap.png` du run réel `results_fast_v62_874_yeh_ff`, SHA-256 `69e7c92aca78…` ; `master_results.json` du run, SHA-256 `0a8d9503fc9d…` (SHAs complets : `figures/MANIFESTE.md`). Copie bit-à-bit, aucune régénération.
```

## GSE57495 — §8.79

**Placement :** fin de la §8.79, avant le marqueur de fin.

### GSE57495 — threshold-scan

```markdown
![GSE57495 — threshold-scan](figures/fig_gse57495_threshold-scan.png)

**Figure — Cascade (seuil critique), GSE57495.** Courbe d'émergence du seuil critique produite par le pipeline v6.2 : score de séparation moyen en fonction du seuil candidat (%), seuil optimal en pointillés rouges. Run réel `results_fast_v62_879_geo57495` (n=63, 11 flux). Scores `maxsep` (§8.98, 200 nuls) : réel 0,6381, médiane des nuls 0,2712, p95 des nuls 0,4177, 100,0 % des nuls sous le plancher 0,07 — verdict **SOLIDE**. Provenance : PNG `threshold_scan.png` du run réel `results_fast_v62_879_geo57495`, SHA-256 `b67c9559c66b…` ; `master_results.json` du run, SHA-256 `4b97f49377e4…` (SHAs complets : `figures/MANIFESTE.md`). Copie bit-à-bit, aucune régénération.
```

### GSE57495 — separation-heatmap

```markdown
![GSE57495 — separation-heatmap](figures/fig_gse57495_separation-heatmap.png)

**Figure — Séparation des régimes, GSE57495.** Carte de chaleur des caractéristiques regroupées par classe (saturation, criticality, divergence, null reference) et par question Q1–Q5, produite par le pipeline v6.2 sur le run réel `results_fast_v62_879_geo57495` (n=63, 11 flux). C'est sur ces séparations par caractéristique que se lit le `maxsep` (|d de Cohen| maximal). Scores `maxsep` (§8.98, 200 nuls) : réel 0,6381, médiane des nuls 0,2712, p95 des nuls 0,4177, 100,0 % des nuls sous le plancher 0,07 — verdict **SOLIDE**. Provenance : PNG `separation_heatmap.png` du run réel `results_fast_v62_879_geo57495`, SHA-256 `2b0e5d5e861d…` ; `master_results.json` du run, SHA-256 `4b97f49377e4…` (SHAs complets : `figures/MANIFESTE.md`). Copie bit-à-bit, aucune régénération.
```

## GDC ORGANOID — §8.85

**Placement :** fin de la §8.85, avant le marqueur de fin.

### GDC ORGANOID — threshold-scan

```markdown
![GDC ORGANOID — threshold-scan](figures/fig_gdc-organoid_threshold-scan.png)

**Figure — Cascade (seuil critique), GDC ORGANOID.** Courbe d'émergence du seuil critique produite par le pipeline v6.2 : score de séparation moyen en fonction du seuil candidat (%), seuil optimal en pointillés rouges. Run réel `results_fast_v62_885_gdc_organoid` (n=44, 12 flux). Scores `maxsep` (§8.98, 200 nuls) : réel 0,2542, médiane des nuls 0,2079, p95 des nuls 0,2778, 24,0 % des nuls sous le plancher 0,07 — verdict **NON**. Provenance : PNG `threshold_scan.png` du run réel `results_fast_v62_885_gdc_organoid`, SHA-256 `e446e8fe837c…` ; `master_results.json` du run, SHA-256 `c39032996432…` (SHAs complets : `figures/MANIFESTE.md`). Copie bit-à-bit, aucune régénération.
```

### GDC ORGANOID — separation-heatmap

```markdown
![GDC ORGANOID — separation-heatmap](figures/fig_gdc-organoid_separation-heatmap.png)

**Figure — Séparation des régimes, GDC ORGANOID.** Carte de chaleur des caractéristiques regroupées par classe (saturation, criticality, divergence, null reference) et par question Q1–Q5, produite par le pipeline v6.2 sur le run réel `results_fast_v62_885_gdc_organoid` (n=44, 12 flux). C'est sur ces séparations par caractéristique que se lit le `maxsep` (|d de Cohen| maximal). Scores `maxsep` (§8.98, 200 nuls) : réel 0,2542, médiane des nuls 0,2079, p95 des nuls 0,2778, 24,0 % des nuls sous le plancher 0,07 — verdict **NON**. Provenance : PNG `separation_heatmap.png` du run réel `results_fast_v62_885_gdc_organoid`, SHA-256 `c256dbc745c9…` ; `master_results.json` du run, SHA-256 `c39032996432…` (SHAs complets : `figures/MANIFESTE.md`). Copie bit-à-bit, aucune régénération.
```

## GSE194249 — §8.88

**Placement :** fin de la §8.88, avant le marqueur de fin.

### GSE194249 — threshold-scan

```markdown
![GSE194249 — threshold-scan](figures/fig_gse194249_threshold-scan.png)

**Figure — Cascade (seuil critique), GSE194249.** Courbe d'émergence du seuil critique produite par le pipeline v6.2 : score de séparation moyen en fonction du seuil candidat (%), seuil optimal en pointillés rouges. Run réel `results_fast_v62_888_gse194249` (n=84, 11 flux). Scores `maxsep` (§8.98, 200 nuls) : réel 0,2306, médiane des nuls 0,2244, p95 des nuls 0,2825, 0,5 % des nuls sous le plancher 0,07 — verdict **NON**. Provenance : PNG `threshold_scan.png` du run réel `results_fast_v62_888_gse194249`, SHA-256 `8c758b10d292…` ; `master_results.json` du run, SHA-256 `d0386564d562…` (SHAs complets : `figures/MANIFESTE.md`). Copie bit-à-bit, aucune régénération.
```

### GSE194249 — separation-heatmap

```markdown
![GSE194249 — separation-heatmap](figures/fig_gse194249_separation-heatmap.png)

**Figure — Séparation des régimes, GSE194249.** Carte de chaleur des caractéristiques regroupées par classe (saturation, criticality, divergence, null reference) et par question Q1–Q5, produite par le pipeline v6.2 sur le run réel `results_fast_v62_888_gse194249` (n=84, 11 flux). C'est sur ces séparations par caractéristique que se lit le `maxsep` (|d de Cohen| maximal). Scores `maxsep` (§8.98, 200 nuls) : réel 0,2306, médiane des nuls 0,2244, p95 des nuls 0,2825, 0,5 % des nuls sous le plancher 0,07 — verdict **NON**. Provenance : PNG `separation_heatmap.png` du run réel `results_fast_v62_888_gse194249`, SHA-256 `713adf21aecb…` ; `master_results.json` du run, SHA-256 `d0386564d562…` (SHAs complets : `figures/MANIFESTE.md`). Copie bit-à-bit, aucune régénération.
```

## GSE184585 — §8.101

**Placement :** fin de la §8.101 (verdict actuel FRAGILE), avant le marqueur de fin ; renvoi à la §8.99 pour le jugement initial à 10 nuls.

### GSE184585 — threshold-scan

```markdown
![GSE184585 — threshold-scan](figures/fig_gse184585_threshold-scan.png)

**Figure — Cascade (seuil critique), GSE184585.** Courbe d'émergence du seuil critique produite par le pipeline v6.2 : score de séparation moyen en fonction du seuil candidat (%), seuil optimal en pointillés rouges. Run réel `results_fast_v62_899_gse184585` (n=82, 12 flux). Scores `maxsep` (§8.101, 200 nuls) : réel 0,3712, médiane des nuls 0,2257, p95 des nuls 0,3014, 94,0 % des nuls sous le plancher 0,07 — verdict **FRAGILE**. Provenance : PNG `threshold_scan.png` du run réel `results_fast_v62_899_gse184585`, SHA-256 `b6121c37bb8e…` ; `master_results.json` du run, SHA-256 `2571c58bc38d…` (SHAs complets : `figures/MANIFESTE.md`). Copie bit-à-bit, aucune régénération.
```

### GSE184585 — separation-heatmap

```markdown
![GSE184585 — separation-heatmap](figures/fig_gse184585_separation-heatmap.png)

**Figure — Séparation des régimes, GSE184585.** Carte de chaleur des caractéristiques regroupées par classe (saturation, criticality, divergence, null reference) et par question Q1–Q5, produite par le pipeline v6.2 sur le run réel `results_fast_v62_899_gse184585` (n=82, 12 flux). C'est sur ces séparations par caractéristique que se lit le `maxsep` (|d de Cohen| maximal). Scores `maxsep` (§8.101, 200 nuls) : réel 0,3712, médiane des nuls 0,2257, p95 des nuls 0,3014, 94,0 % des nuls sous le plancher 0,07 — verdict **FRAGILE**. Provenance : PNG `separation_heatmap.png` du run réel `results_fast_v62_899_gse184585`, SHA-256 `5ccd04a94aaf…` ; `master_results.json` du run, SHA-256 `2571c58bc38d…` (SHAs complets : `figures/MANIFESTE.md`). Copie bit-à-bit, aucune régénération.
```

## GSE313117 — §8.102

**Placement :** fin de la §8.102, avant le marqueur de fin.

### GSE313117 — threshold-scan

```markdown
![GSE313117 — threshold-scan](figures/fig_gse313117_threshold-scan.png)

**Figure — Cascade (seuil critique), GSE313117.** Courbe d'émergence du seuil critique produite par le pipeline v6.2 : score de séparation moyen en fonction du seuil candidat (%), seuil optimal en pointillés rouges. Run réel `results_fast_v62_8102_gse313117` (n=79, 12 flux). Scores `maxsep` (§8.102, 10 nuls) : réel 0,4261, médiane des nuls 0,2536, p95 des nuls 0,3614, 90,0 % (9/10) des nuls sous le plancher 0,07 — verdict **FRAGILE**. Provenance : PNG `threshold_scan.png` du run réel `results_fast_v62_8102_gse313117`, SHA-256 `c35387fa795d…` ; `master_results.json` du run, SHA-256 `9884a278dea0…` (SHAs complets : `figures/MANIFESTE.md`). Copie bit-à-bit, aucune régénération.
```

### GSE313117 — separation-heatmap

```markdown
![GSE313117 — separation-heatmap](figures/fig_gse313117_separation-heatmap.png)

**Figure — Séparation des régimes, GSE313117.** Carte de chaleur des caractéristiques regroupées par classe (saturation, criticality, divergence, null reference) et par question Q1–Q5, produite par le pipeline v6.2 sur le run réel `results_fast_v62_8102_gse313117` (n=79, 12 flux). C'est sur ces séparations par caractéristique que se lit le `maxsep` (|d de Cohen| maximal). Scores `maxsep` (§8.102, 10 nuls) : réel 0,4261, médiane des nuls 0,2536, p95 des nuls 0,3614, 90,0 % (9/10) des nuls sous le plancher 0,07 — verdict **FRAGILE**. Provenance : PNG `separation_heatmap.png` du run réel `results_fast_v62_8102_gse313117`, SHA-256 `8467afb53081…` ; `master_results.json` du run, SHA-256 `9884a278dea0…` (SHAs complets : `figures/MANIFESTE.md`). Copie bit-à-bit, aucune régénération.
```

— Fin du texte d'insertion. —
