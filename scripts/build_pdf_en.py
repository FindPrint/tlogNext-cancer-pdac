#!/usr/bin/env python3
"""Convertit le livre blanc ANGLAIS en HTML imprimable (source du PDF EN).
Variante de build_pdf.py : meme fidelite (le corps est la conversion
directe du Markdown source), couverture en anglais, SANS annexe en v1
(l'annexe — reproduction, provenances, tables, code, figures, registre,
ethique — reste en francais dans le PDF francais ; note sur la couverture).
Usage : python3 build_pdf_en.py  (puis WeasyPrint sur index-en.html)
"""
import markdown, pathlib, html

SRC = pathlib.Path.home() / "workspace/goals/pdac-pseudo-time-validation-tlog28-cancer-project/files/livre-blanc-pdac-v6-en.md"
OUT = pathlib.Path(__file__).parent / "index-en.html"

text = SRC.read_text(encoding="utf-8")
lines = text.splitlines()
# Le corps commence a la section 1 ; l'en-tete va sur la couverture.
start = next(i for i, l in enumerate(lines) if l.startswith("## 1."))
# Avertissement medical en tete du document source (lignes avant "## 1.") :
# il est rendu sur la couverture, immediatement sous le titre. Le texte
# vient du source, jamais recopie a la main.
header_md_lines = []
for l in lines[:start]:
    if l == ">":
        header_md_lines.append("")
    elif l.startswith("> "):
        header_md_lines.append(l[2:])
    elif l.startswith("*— Warning placed"):
        header_md_lines.append("")
        header_md_lines.append(l)
warning_html = ""
if header_md_lines:
    warning_html = ('<div class="warning">' +
        markdown.markdown("\n".join(header_md_lines), extensions=["tables", "sane_lists"]) +
        "</div>")
    print("warning at head included:", len(header_md_lines), "lines")
else:
    print("WARNING: no warning at head found in the source")
body_lines = lines[start:]
fixed = []
for i, l in enumerate(body_lines):
    if l.startswith("|") and fixed and fixed[-1].strip() and not fixed[-1].startswith("|"):
        fixed.append("")
    fixed.append(l)
body_md = "\n".join(fixed)
body_html = markdown.markdown(body_md, extensions=["tables", "sane_lists"])

CSS = """
@page { size: A4; margin: 13mm 0 13mm 0;
  @bottom-center { content: "White book PDAC v6 - page " counter(page);
    font-family: 'Liberation Sans', sans-serif; font-size: 8pt; color: #666; } }
* { box-sizing: border-box; print-color-adjust: exact; -webkit-print-color-adjust: exact; }
body { margin: 0; font-family: 'Liberation Serif', 'Noto Serif', serif;
  font-size: 10.5pt; line-height: 1.45; color: #1a1a1a; }
.page { min-height: 271mm; padding: 0.6cm 1.9cm; }
.content { padding: 0 1.9cm; }
.cover .kicker { font-family: 'Liberation Sans', sans-serif; font-size: 10pt;
  letter-spacing: 2px; text-transform: uppercase; color: #7a4a12; margin-top: 2.2cm; }
.cover h1 { font-family: 'Liberation Sans', sans-serif; font-size: 27pt; line-height: 1.2;
  margin: 0.5cm 0 0.4cm 0; color: #14213d; }
.cover .sub { font-size: 13pt; color: #444; margin-bottom: 1cm; }
.cover .warning { border: 2px solid #8b1a1a; background: #fdf3f3; padding: 0.4cm 0.55cm; margin-bottom: 0.9cm; }
.cover .warning p { font-size: 10.5pt; margin: 0 0 6px 0; text-align: left; }
.cover .warning p:last-child { margin-bottom: 0; }
.cover table.meta { width: 100%; border-collapse: collapse; font-size: 10pt;
  font-family: 'Liberation Sans', sans-serif; margin-bottom: 0.9cm; }
.cover table.meta td { border-top: 1px solid #ccc; padding: 5px 6px; vertical-align: top; }
.cover table.meta td.k { width: 26%; font-weight: bold; color: #14213d; }
.result { border: 1.5px solid #14213d; padding: 0.45cm 0.55cm; margin-bottom: 0.8cm; }
.result h2 { font-family: 'Liberation Sans', sans-serif; font-size: 12.5pt; margin: 0 0 6px 0; color: #14213d; }
.result p { margin: 0 0 6px 0; font-size: 10.5pt; }
.cover .note { font-size: 9.5pt; color: #555; }
h2 { font-family: 'Liberation Sans', sans-serif; font-size: 15pt; color: #14213d;
  border-bottom: 2px solid #14213d; padding-bottom: 4px; margin: 26px 0 10px 0;
  break-after: avoid; }
h3 { font-family: 'Liberation Sans', sans-serif; font-size: 12pt; color: #24365e;
  margin: 18px 0 7px 0; break-after: avoid; }
p { margin: 0 0 8px 0; text-align: justify; }
ul, ol { margin: 4px 0 10px 0; }
li { margin-bottom: 3px; text-align: justify; }
table { border-collapse: collapse; width: 100%; margin: 10px 0 14px 0;
  font-family: 'Liberation Sans', sans-serif; font-size: 8.2pt; line-height: 1.3; }
th { background: #e9edf3; border: 0.6pt solid #9aa5b5; padding: 4px 5px; text-align: left; }
td { border: 0.6pt solid #b9c1cd; padding: 4px 5px; vertical-align: top; }
tr { break-inside: avoid; }
code { font-family: 'Liberation Mono', monospace; font-size: 8.6pt; background: #f0f0f0; padding: 0 2px; }
hr { border: none; border-top: 1px solid #bbb; margin: 16px 0; }
em { color: inherit; }
strong { color: inherit; }
pre { font-family: 'Liberation Mono', monospace; font-size: 7pt; line-height: 1.25;
  background: #f7f7f7; border: 0.6pt solid #ccc; padding: 6px 8px; white-space: pre-wrap;
  word-wrap: break-word; margin: 8px 0 14px 0; }
.codehead { font-family: 'Liberation Sans', sans-serif; font-size: 8.5pt; color: #14213d;
  background: #e9edf3; border: 0.6pt solid #9aa5b5; padding: 4px 6px; margin: 14px 0 0 0; }
figure { margin: 12px 0 16px 0; break-inside: avoid; text-align: center; }
figure img { max-width: 100%; }
img { max-width: 100%; max-height: 260mm; height: auto; }
figcaption { font-family: 'Liberation Sans', sans-serif; font-size: 8.5pt; color: #333;
  text-align: left; margin-top: 4px; }
.small { font-size: 8.5pt; color: #444; }
a { color: #14213d; }
"""

COVER = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>White book PDAC v6 — UNIVERSAL_LOG</title>
<style>__CSS__</style></head><body>
<div class="page cover">
<div class="kicker">White book — living document — 28 November 2026</div>
<h1>PDAC: seeking therapeutic leads with UNIVERSAL_LOG v6</h1>
<div class="sub">Pancreatic cancer — RNA, protein, CRISPR and other fluxes —
UNIVERSAL_LOG v6.0.0 pipeline (Cohen's d). Everything done, tested,
thought, analysed — what is known and what is not.</div>
__WARNING__
<table class="meta">
<tr><td class="k">Mandate</td><td>Zackary Drasse-Ménard, 15 November 2026:
“Find a remedy for pancreatic cancer using RNA, protein and CRISPR and
other fluxes / data information, and with my pipeline. Keep a white book
of everything you do, test, think, analyse, know, don't know.”
Order of 16 November 2026: “Continue until you find a remedy.”</td></tr>
<tr><td class="k">Pipeline</td><td>UNIVERSAL_LOG v6.0.0 (universal_v6.0.0_cohen.py,
SHA bb8bbdba…c0773) — Cohen's d everywhere, Cliff removed. Working
version since 19 November 2026: v6.2 (universal_v6.2.0_cohen.py,
SHA f07567c4…c3abf), stable L5 hashing, jitter 0; v6.1
(SHA 2af5e5ce…c1c9) is the reference, v6 the historical reference.
Original v5.9.0f intact.</td></tr>
<tr><td class="k">Provenance rule</td><td>Every datum, every result, every claim
carries its full source, the nature of the rows, how each value was
produced, the hashes, and what is missing. Every cited source carries
its full link (source registry in the French PDF).</td></tr>
<tr><td class="k">Contents of this PDF</td><td>Full text of the white book (§1–§10,
§8.1–§8.104, §7, journal). 37 figures inserted in their pair sections
(cascade and separation map per pair, correlation for 3 pairs) and the
full evidence matrix in §8.104. The appendix (reproduction, full
provenances, complete result tables, full code, figures, source registry
with links, ethics and reproducibility) remains in French in the French
PDF for this version — the code and the tables are language-neutral.
Raw matrices (~2 GB) cannot fit in a PDF: they re-download verified
(URL + MD5/SHA) via the GitHub repository script.</td></tr>
<tr><td class="k">GitHub repository</td><td>github.com/FindPrint/tlogNext-cancer-pdac
(white book, scripts, provenances, results, pipeline v6.2, English
version of the white book at the root).</td></tr>
</table>
<div class="result">
<h2>The result that holds</h2>
<p>The patients with the highest KRAS have elevated CA125 (MUC16) and CEA
(CEACAM5) markers: CA125 +0.64 / +0.67 / +0.48 / +0.13 standard deviations
and CEA +0.43 / +0.38 / +0.63 / +0.28 in TCGA (178 tumors), GSE71729 (145),
GSE62452 (69) and ICGC (70) — expression confirmed in 3 cohorts out of 4.
CA125 predicts shorter survival in 2 cohorts out of 3 (TCGA: univariate
Cox 1.44; ICGC: quartile 9.5 vs 23.8 months, p = 0.002, Cox 1.57).</p>
<p>The differentiation-marker collapse (PGC, DPCR1, CLDN18) seen in TCGA
holds only in TCGA: it depends on the purity correction and reverses in
the other cohorts. CRISPR tests (DepMap, genome-wide scan: 2 weak,
non-druggable hits) and the three drug screens (PRISM primary, PRISM
secondary, GDSC2) are negative. The chain is not confirmed in protein
(CPTAC).</p>
<p><strong>Real clinical advance, found outside the pipeline:</strong>
daraxonrasib (pan-RAS, FDA-approved 26 August 2026) doubles median
survival in phase III (13.2 vs 6.7 months, HR 0.40).
<strong>Strongest lead in the project:</strong> vopimetostat +
daraxonrasib, 82% responses (18/22) in pretreated MTAP-deleted patients
(phase 1/2, non-randomized; randomized phase 3 planned 1st half 2027),
with measured support (stronger PRMT5 dependence in pancreas,
p = 0.0036). <strong>Only open lead:</strong> ATR alone (expression
hypothesis, no CRISPR or drug support). <strong>This is not a
demonstrated remedy.</strong></p>
<p><strong>Additions of 28 November 2026 (§8.101–§8.104):</strong>
consolidation of GSE184585 at 200 nulls is FRAGILE (real 0.3712 &gt; p95
0.3014, but 188/200 nulls below the 0.07 floor, 190/200 were needed —
the SOLID at 10 nulls does not survive); the seventeenth pair,
GSE313117, is FRAGILE at 10 nulls (real 0.4261 &gt; p95 0.3614, 9/10
gaps above the floor); Delta remains NOT ELUCIDATED at the sixth
attempt — Delta(w) is an irregular non-monotone curve, and at fixed w
the real and the nulls coincide almost everywhere except at w = 30.
The full evidence matrix (§8.104) gathers the 17 pairs in one table:
6 SOLID, 5 FRAGILE, 5 NO at 200 nulls over 16 judged pairs (GSE313117
unconsolidated). The real-vs-null histogram is missing, named as such —
no PNG of that kind exists in the runs.</p>
</div>
<p class="note">Honest reading, as the mandate requires: this document never
presents a lead as a remedy, nor a threshold as clinical proof. A
negative result is a result, recorded as such. This English version is
a translation of the French white book (28 November 2026); numbers,
SHAs, file names and code are identical in both versions.</p>
</div>
<div class="content">
"""

doc = COVER.replace("__CSS__", CSS).replace("__WARNING__", warning_html) + body_html + "\n</div></body></html>\n"
OUT.write_text(doc, encoding="utf-8")
print("index-en.html written:", len(doc), "characters")
