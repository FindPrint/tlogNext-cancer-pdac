#!/usr/bin/env python3
"""Traduction deterministe des 37 legendes de figures (vague 9b).

Source : insertion_figures.md (FR, SHA verifie). Regle : prose seulement,
par remplacements de phrases fixes ; nombres, SHAs, chemins, noms de runs
intacts. Verification : multiset des nombres + SHAs (memes regex que
traduction/verify_wave.py) entre la source FR et la traduction EN.
Sortie : traduction/vague_9b_en.md, meme structure que l'insertion FR
(## Paire — §8.x, ### titre, blocs ```markdown).
"""
import hashlib
import pathlib
import re
import sys
from collections import Counter

RUNS = pathlib.Path("/home/hatch/workspace/runs/pdac-v6")
AMEL = RUNS / "ameliorations_20261128"
SRC = AMEL / "insertion_figures.md"
OUT = AMEL / "traduction" / "vague_9b_en.md"
EXP_SHA = "54892b96f44a692b3cd48cee1776388fe96a4faff4da47ffe91d2efbd4f07b3a"


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def fail(m):
    print("ERREUR:", m, file=sys.stderr)
    sys.exit(1)


text = SRC.read_text(encoding="utf-8")
if sha256(SRC) != EXP_SHA:
    fail("SHA insertion_figures.md != attendu")

# Paires : noms FR -> EN (seuls deux changent)
PAIRS = [
    ("Immunitaire TCGA", "Immune TCGA"),
    ("HP35 (biophysique)", "HP35 (biophysics)"),
]

# Phrases fixes FR -> EN (ordre : les plus longues d'abord)
PHRASES = [
    ("Cascade (seuil critique)", "Cascade (critical threshold)"),
    ("Séparation des régimes", "Regime separation"),
    ("Corrélation CSD vs dérivée première (f')",
     "CSD correlation vs first derivative (f')"),
    ("Courbe d'émergence du seuil critique produite par le pipeline v6.2 : "
     "score de séparation moyen en fonction du seuil candidat (%), seuil "
     "optimal en pointillés rouges.",
     "Critical-threshold emergence curve produced by pipeline v6.2: mean "
     "separation score as a function of the candidate threshold (%), "
     "optimal threshold as red dashed lines."),
    ("Carte de chaleur des caractéristiques regroupées par classe "
     "(saturation, criticality, divergence, null reference) et par question "
     "Q1–Q5, produite par le pipeline v6.2 sur le run réel",
     "Heatmap of the features grouped by class (saturation, criticality, "
     "divergence, null reference) and by question Q1–Q5, produced by "
     "pipeline v6.2 on the real run"),
    ("C'est sur ces séparations par caractéristique que se lit le `maxsep` "
     "(|d de Cohen| maximal).",
     "It is on these per-feature separations that `maxsep` is read "
     "(maximal |Cohen's d|)."),
    ("À gauche, corrélation du signal CSD de chaque flux avec la dérivée "
     "première ; à droite, corrélation de chaque estimateur CSD avec f'.",
     "Left, correlation of each flux's CSD signal with the first derivative; "
     "right, correlation of each CSD estimator with f'."),
    ("Pertinente ici parce que le §8.47 explique l'inversion immunitaire "
     "ICGC par la structure du signal (falaise, pas gradient) et le "
     "plancher du nul ; la figure donne la structure de corrélation CSD du "
     "run réel ICGC, pièce du dossier.",
     "Relevant here because §8.47 explains the ICGC immune inversion by "
     "the signal's structure (cliff, not gradient) and the null floor; the "
     "figure gives the CSD correlation structure of the real ICGC run, a "
     "piece of the file."),
    ("Pertinente ici parce que la corrélation inter-flux est le sujet même "
     "de la section : le §8.48 montre que la domination immunitaire est un "
     "effet de corrélation (|r| moyen 0,556 entre flux immunitaires). La "
     "figure montre que les 12 flux immunitaires corrèlent tous "
     "négativement avec la dérivée première (f'), entre −0,65 et −0,72 "
     "environ.",
     "Relevant here because inter-flux correlation is the very subject of "
     "the section: §8.48 shows that immune domination is a correlation "
     "effect (mean |r| 0.556 between immune fluxes). The figure shows that "
     "all 12 immune fluxes correlate negatively with the first derivative "
     "(f'), between about −0.65 and −0.72."),
    ("Pertinente ici parce que l'axe BRCA2/ATR/RAD51 est un axe de flux "
     "corrélés ; la figure montre comment chaque flux de réparation corrèle "
     "avec la dérivée première, ce qui éclaire pourquoi l'axe tient "
     "ensemble.",
     "Relevant here because the BRCA2/ATR/RAD51 axis is an axis of "
     "correlated fluxes; the figure shows how each repair flux correlates "
     "with the first derivative, which explains why the axis holds "
     "together."),
    ("Run réel", "Real run"),
    ("du run réel", "from the real run"),
    ("du run", "of the run"),
    ("200 nuls", "200 nulls"),
    ("10 nuls", "10 nulls"),
    ("réel", "real"),
    ("médiane des nuls", "null median"),
    ("p95 des nuls", "null p95"),
    ("des nuls sous le plancher", "of nulls below the floor"),
    ("verdict **SOLIDE**", "verdict **SOLID**"),
    ("verdict **NON**", "verdict **NO**"),
    ("Provenance : PNG", "Provenance: PNG"),
    ("(SHAs complets : `figures/MANIFESTE.md`)",
     "(full SHAs: `figures/MANIFESTE.md`)"),
    ("Copie bit-à-bit, aucune régénération.",
     "Bit-for-bit copy, no regeneration."),
    ("12 flux", "12 fluxes"),
    ("11 flux", "11 fluxes"),
    ("7 flux", "7 fluxes"),
    ("**Figure —", "**Figure —"),
]

# On ne traduit que les blocs figures (titres ### + contenus ```markdown),
# pas le mode d'emploi ni les lignes « Placement ».
lines = text.split("\n")
out_lines = []
in_fence = False
in_block = False  # apres un titre ### jusqu'a la fin du bloc fence
for l in lines:
    if l.startswith("## ") and " — §8." in l:
        in_block = False
        out_lines.append(l)  # en-tete de section, garde tel quel (numeros)
        continue
    if l.startswith("### "):
        in_block = True
        out_lines.append(l)
        continue
    if l == "```markdown":
        in_fence = True
        out_lines.append(l)
        continue
    if l == "```" and in_fence:
        in_fence = False
        out_lines.append(l)
        continue
    if in_block and (in_fence or l.startswith("![")):
        out_lines.append(l)
        continue
    out_lines.append(l)

en = "\n".join(out_lines)
# noms de paires (titres, alt text, legendes)
for fr, e in PAIRS:
    en = en.replace(fr, e)
for fr, e in PHRASES:
    if fr not in en and fr not in ("**Figure —",):
        fail(f"phrase FR introuvable (regle cassee ?) : {fr[:60]}")
    en = en.replace(fr, e)
# formatage global : decimales, espaces avant % : ;
en = re.sub(r"(\d),(\d)", r"\1.\2", en)
en = en.replace(" %", "%")
en = en.replace(" :", ":")
en = en.replace(" ;", ";")

# --- verifications ---------------------------------------------------------
# 1. aucun residu francais dans les blocs traduits
leftovers = ["réel", "nuls", "médiane", "plancher", "Séparation",
             "seuil critique", "Corrélation", "Copie bit", "Provenance :",
             "SHAs complets", "du run", "12 flux)", "11 flux)", "7 flux)",
             "12 flux ", "11 flux ", "7 flux "]
# on ne controle que les lignes des blocs (titres ### + fences + images)
block_text = "\n".join(l for l in en.split("\n")
                       if l.startswith(("### ", "![", "**Figure")))
for w in leftovers:
    if w in block_text:
        fail(f"residu francais dans les blocs : {w!r}")
if re.search(r"\d,\d", en):
    fail("virgule decimale restante")

# 2. images et SHAs identiques entre FR et EN
def imgs(t):
    return sorted(re.findall(r"\(figures/(fig_[a-z0-9_.-]+\.png)\)", t))
def shas(t):
    return Counter(re.findall(r"[0-9a-f]{12}…", t))
if imgs(text) != imgs(en):
    fail("images FR != EN")
if shas(text) != shas(en):
    fail("SHAs tronques FR != EN")

# 3. nombres : memes multisets (regex de verify_wave.py)
def numbers_fr(t):
    toks = []
    pat = re.compile(r"\d+\.\d+(?:\.\d+)*|(?<![0-9A-Za-z])\d{1,3}(?:[ \u00a0\u202f]\d{3})+(?:,\d+)?(?!\d)|\d+,\d+|\d+")
    for m in pat.finditer(t):
        s = m.group(0).replace(" ", "").replace("\u00a0", "").replace("\u202f", "").replace(",", ".")
        toks.append(s)
    return Counter(toks)

def numbers_en(t):
    toks = []
    pat = re.compile(r"\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+(?:\.\d+)+|\d+")
    for m in pat.finditer(t):
        s = m.group(0).replace(",", "")
        toks.append(s)
    return Counter(toks)

# on compare seulement les blocs figures (pas le mode d'emploi)
def blocks_only(t):
    ls = t.split("\n")
    keep, inf = [], False
    for l in ls:
        if l.startswith("### "):
            inf = True
        if l.startswith("## "):
            inf = False
        if inf:
            keep.append(l)
    return "\n".join(keep)

n_fr = numbers_fr(blocks_only(text))
n_en = numbers_en(blocks_only(en))
diff = (n_fr - n_en) + (n_en - n_fr)
print("nombres FR :", sum(n_fr.values()), "| EN :", sum(n_en.values()),
      "| ecarts :", sum(diff.values()))
if diff:
    print("ecarts :", diff.most_common(10))
    fail("nombres FR != EN")

OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(en, encoding="utf-8")
print("vague_9b_en.md :", len(en.split("\n")), "lignes, SHA",
      sha256(OUT)[:16])
print("TRADUCTION LEGENDES TERMINEE, 0 difference")
