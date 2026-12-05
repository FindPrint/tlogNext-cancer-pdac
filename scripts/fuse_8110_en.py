#!/usr/bin/env python3
"""Fusion des §8.106-§8.110 traduites (vague 11) dans le livre blanc EN.

Miroir de fuse_8110.py (FR) : sections vague_11a-11e inserees telles
quelles avant l'ancre `### 8.5`, lignes 112-116 au §7, resume executif
mis a jour (8 SOLID sur 18, ICGC FRAGILE-stratifie, A2-distrib 7/17 /
8/18, A2 classique 13/18, daraxonrasib UE + NCT au 4 dec., matrice §6,
§7 en cours, §8 prochaines etapes, pied §8.1-§8.110, en-tete).
SHA verifies avant ; sauvegarde `.bak-8110` ; zero titre double.
"""
import hashlib
import pathlib
import re
import sys

TRAD = pathlib.Path("/home/hatch/workspace/runs/pdac-v6/ameliorations_20261128/traduction")
GOAL = pathlib.Path("/home/hatch/workspace/goals/pdac-pseudo-time-validation-tlog28-cancer-project/files")
W = GOAL / "livre-blanc-pdac-v6-en.md"
BACKUP = W.with_suffix(".md.bak-8110")

SECTIONS = [
    ("8.106", TRAD / "vague_11a_en.md",
     "eab01711ebc83cfcd2d6a7680cdd107f0362b231cd57bff118c6e26912b273c0", 8),
    ("8.107", TRAD / "vague_11b_en.md",
     "0f8c11bc5ac54bec86fbbc230e319ea6e3d2e4f8b110c37c0e3101bc8ed97403", 9),
    ("8.108", TRAD / "vague_11c_en.md",
     "64c31dc22cf42e4134e8cad9efaeb4b4894fc74809b2fa3a8af7844ae54f87b6", 17),
    ("8.109", TRAD / "vague_11d_en.md",
     "88255daf40c1308633e140ccece73c45bd67e9cccf4bb3a484c2dc488d9c837d", 8),
    ("8.110", TRAD / "vague_11e_en.md",
     "e4f47e4e02186b2ffcc4bd263290aaf9d5e9b405a75631c617139e4303938d8b", 9),
]
EXPECTED_WHITE = "36c1b797c9ddeb2adddf9f6c4e877d093a75b6239d1d88c90af488ead3ca1221"

ROWS_7 = [
    ("| 112 | 4–5 Dec. 2026 | **Stratified nulls of the SOLID pairs (§8.106)** "
     "(protocol frozen 4 Dec. 17:46; builder `build_null_895_stratifie.py` SHA `d93eb2f6…`, "
     "permutation within strata, control and stratum preserved; 6 testable pairs × 200 "
     "stratified nulls = 1,200 runs: GitHub run 47447394432, 114/114 jobs success, + local "
     "anchor 60/60; GSE313117 unusable as held, never forced): **5 SOLID-stratified out of 6** — "
     "TCGA v4, IMMUNE_TCGA, GSE57495, HP35 at 200/200 nulls below the floor, rank 201/201; "
     "PARP_TCGA SOLID-stratified at the exact limit (190/200, zero-null margin); **ICGC falls "
     "FRAGILE-stratified** (177/200 = 88.5% below the floor, 4 nulls above the real) — its "
     "ordinary SOLID is re-read as carried by the Bailey subtype structure, executive summary "
     "corrected at this merge; MC does not separate on the PDAC pairs (13 to 83 MC nulls ≥ "
     "real), only HP35 also separates in MC (0/200). Details in §8.106. |"),
    ("| 113 | 4 Dec. 2026 | **Vopimetostat + daraxonrasib check (§8.107)** "
     ": **UNCHANGED for the combination** (no new data since ESMO 2026; randomised phase 3 "
     "still without an NCT number as of 4 Dec. 2026; two PRMT5+RAS combinations announced "
     "without data); **CHANGED for European access to daraxonrasib alone** (Italy 3 Dec., "
     "Germany and Austria 4 Dec. 2026 — access facts, not efficacy); named limit: "
     "ClinicalTrials.gov inaccessible in direct reading on 4 Dec. (reCAPTCHA), absence of NCT "
     "from press releases, the Tango pipeline page and dated inventories. Details in §8.107. |"),
    ("| 114 | 4 Dec. 2026 | **Real-vs-null histograms, 17 pairs (§8.108)** "
     "(figure named missing in §8.104; no run, no recomputation: 200 maxsep null scores per "
     "pair, real, median, p95, floor real − 0.07, verdict; automated verification 98 numbers "
     "+ 17 verdicts against the held tables, difference 0; complete extraction of the 3,400 "
     "values written; visual check 3/17; 17 PNG, 2.92 MB). Details in §8.108. |"),
    ("| 115 | 4 Dec. 2026 | **Eighteenth pair GSE310252 — SOLID at 10 nulls (§8.109)** "
     "(118 resected primary PDAC tumors, Dutch Pancreas Parel / Amsterdam UMC; frozen gates "
     "passed: 12/12 genes + KRAS, 118/118 complete cases, 0 NaN; real maxsep 0.4090 vs "
     "median of the 10 fresh nulls 0.2147 and p95 0.2614; 10/10 gaps > 0.07, smallest "
     "+0.1308, rank 11/11; s42 0.1630, gap +0.2461 → classic A2 13/18; direct tests median "
     "Δρ +0.0557, 10/12 positive; real MC 0.3611 below the MC p95 of the nulls, Delta 1.953 "
     "inside the null distribution — companions named, not deciding). Details in §8.109. |"),
    ("| 116 | 4–5 Dec. 2026 | **Consolidation of GSE310252 to 200 nulls — SOLID (§8.110)** "
     "(protocol frozen 4 Dec. 18:30; 190 fresh nulls seeds 12001–12190: GitHub run "
     "47453560189, 18/18 jobs success, + 10 local; real 0.4090 > p95 of the 200 nulls 0.3050 "
     "(+0.1040) and 195/200 nulls below the floor (97.5%, margin 5 nulls); rank 200/201, one "
     "null above the real (s12151, 0.5497), named; the SOLID at 10 nulls holds — neither the "
     "§8.101 reversal nor the §8.105 one; MC does not separate (25/200 MC nulls ≥ real); "
     "registry: 8 SOLID out of 18 pairs judged at 200 nulls (7 PDAC + HP35), A2-distrib "
     "7/17 PDAC pairs / 8/18 with HP35, classic A2 unchanged 13/18). Details in §8.110. |"),
]

COMPLETION_LINE = ("Completed on 5 December 2026 with the §8.106–§8.110 verdicts (stratified "
                   "nulls: 5/6 SOLID-stratified, ICGC FRAGILE-stratified; GSE310252 SOLID at "
                   "200 nulls, 18th pair).")

ROW_SOLIDES_NEW = ("| 8 SOLID pairs at 200 nulls | GSE310252, GSE313117, GSE57495, HP35, ICGC, "
                   "IMMUNE_TCGA, PARP_TCGA, TCGA_v4 — out of 18 pairs judged at 200 nulls, 200 "
                   "nulls per pair (GSE184585 FRAGILE, §8.101); at the stratified null "
                   "(§8.106), 5 of the 6 testable SOLID survive, ICGC falls "
                   "FRAGILE-stratified (88.5% below the floor), PARP_TCGA passes at the exact "
                   "limit (190/200), GSE313117 not tested stratified | §8.98, §8.101, §8.105, "
                   "§8.106, §8.110 |")

ROW_A2_NEW = ("| Classic A2: 13/18 | Registry of pairs whose real − seed-42 null gap exceeds "
              "0.07; latest entry: GSE310252 (+0.2461, 4 Dec. 2026), worst-case LOO 12/17 "
              "| §8.71–§8.109 |")

BULLET_NIVEAUX_NEW = ("- **Levels of proof**: A2-distrib 7/17 PDAC pairs (8/18 counting HP35; "
                      "§8.101.7 reading, denominator = 18 pairs judged: 7/18 and 8/18; §8.98 + "
                      "§8.101 + §8.105 + §8.110) vs classic A2 13/18 — the two readings "
                      "coexist; the 200-null distribution is the most demanding; the stratified "
                      "null (§8.106) is the hardest test to date: 5/6 testable SOLID survive "
                      "it, ICGC does not.")

ROW_S6_BLOCS_NEW = ("| Co-expression blocks | 3 cohorts + 4th core, never in the nulls | "
                    "Tested at the stratified null on the SOLID pairs (§8.106): 5/6 survive, "
                    "ICGC falls; GSE313117 stratified remains |")

ROW_S6_SOLIDES_NEW = ("| 8/18 SOLID at 200 nulls (7/17 PDAC pairs + HP35) | 18 pairs × 200 "
                      "nulls, frozen rule §8.93 §4; stratified null §8.106: 5/6 testable "
                      "survive, ICGC FRAGILE-stratified | GSE313117 at the stratified null; "
                      "validation on a measured therapeutic variable |")

MATRICE_LINE_NEW = ("Full evidence matrix for the 17 pairs (classic, 10- and 200-null verdicts, "
                    "direct tests, survival): see §8.104; 18th pair GSE310252: §8.109–§8.110; "
                    "real-vs-null histograms of the 17 pairs: §8.108.")


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def fail(msg):
    print("ERREUR:", msg, file=sys.stderr)
    sys.exit(1)


def replace_unique(lines, anchor, new_line, what):
    hits = [k for k, l in enumerate(lines) if l.startswith(anchor)]
    if len(hits) != 1:
        fail(f"{what} : {len(hits)} occurrences de l'ancre, 1 attendue")
    lines[hits[0]] = new_line
    return hits[0]


def replace_block(lines, start_anchor, end_anchor, new_block, what):
    starts = [k for k, l in enumerate(lines) if l.startswith(start_anchor)]
    ends = [k for k, l in enumerate(lines) if l.startswith(end_anchor)]
    if len(starts) != 1 or len(ends) != 1 or ends[0] <= starts[0]:
        fail(f"{what} : ancres introuvables ou ambigues ({len(starts)}/{len(ends)})")
    lines[starts[0]:ends[0]] = new_block
    return starts[0]


white = W.read_text(encoding="utf-8")
lines = white.split("\n")
print("livre blanc EN avant fusion:", len(lines) - 1, "lignes, SHA", sha256(W)[:16])
if sha256(W) != EXPECTED_WHITE:
    fail("SHA du livre blanc EN != attendu 36c1b797...")
if len(lines) - 1 != 28763:
    fail(f"lignes attendues 28763, lues {len(lines) - 1}")

sec_blocks = []
for num, path, exp_sha, exp_sub in SECTIONS:
    if sha256(path) != exp_sha:
        fail(f"SHA vague §{num} != attendu")
    sec_lines = path.read_text(encoding="utf-8").split("\n")
    while sec_lines and sec_lines[-1] == "":
        sec_lines.pop()
    if not sec_lines[0].startswith(f"### {num} "):
        fail(f"titre §{num} inattendu : {sec_lines[0][:60]}")
    if sec_lines[-1] != f"— End of §{num}. —":
        fail(f"marqueur de fin §{num} absent : {sec_lines[-1][:60]}")
    n_sub = sum(1 for l in sec_lines if re.match(rf"^## {re.escape(num)}\.\d+ ", l))
    if n_sub != exp_sub:
        fail(f"sous-sections §{num} : {n_sub}, {exp_sub} attendues")
    print(f"section §{num} OK : {len(sec_lines)} lignes, {n_sub} sous-sections")
    sec_blocks.append(sec_lines)

hits85 = [k for k, l in enumerate(lines) if re.match(r"^### 8\.5 ", l)]
if len(hits85) != 1:
    fail(f"ancre §8.5 : {len(hits85)} occurrences, 1 attendue")
insert = []
for block in sec_blocks:
    insert += block + [""]
lines[hits85[0]:hits85[0]] = insert
print("§8.106-§8.110 EN inserees avant l'ancre §8.5")

idx111 = None
for k, l in enumerate(lines):
    if l.startswith("| 111 |"):
        idx111 = k
        break
if idx111 is None:
    fail("ligne 111 du §7 introuvable")
lines[idx111 + 1:idx111 + 1] = ROWS_7
print("lignes 112-116 du §7 ajoutees")

replace_unique(lines, "| 7 SOLID pairs at 200 nulls |", ROW_SOLIDES_NEW, "ligne Ce qui tient")
# ligne A2 classique : ancre a confirmer dans le fichier
hits_a2 = [k for k, l in enumerate(lines) if l.startswith("| Classic A2")]
if len(hits_a2) != 1:
    hits_a2 = [k for k, l in enumerate(lines) if "A2 classic" in l and l.startswith("|")]
if len(hits_a2) != 1:
    fail(f"ligne A2 classique : {len(hits_a2)} occurrences, 1 attendue")
lines[hits_a2[0]] = ROW_A2_NEW
replace_unique(lines, "- **Levels of proof**:", BULLET_NIVEAUX_NEW, "puce Levels of proof")
replace_unique(lines, "| Co-expression blocks | 3 cohorts", ROW_S6_BLOCS_NEW, "ligne §6 blocs")
replace_unique(lines, "| 7/17 SOLID at 200 nulls (6/17 PDAC pairs + HP35) |",
               ROW_S6_SOLIDES_NEW, "ligne §6 solides")
replace_unique(lines, "Full evidence matrix for the 17 pairs", MATRICE_LINE_NEW, "ligne matrice §6")

hits_comp = [k for k, l in enumerate(lines)
             if l.startswith("Completed on 28 November 2026 with the §8.105 verdict")]
if len(hits_comp) != 1:
    fail(f"ligne de completion §8.105 : {len(hits_comp)} occurrences, 1 attendue")
lines.insert(hits_comp[0] + 1, COMPLETION_LINE)
print("resume executif EN : remplacements + completion")

hits_dara = [k for k, l in enumerate(lines)
             if l.strip().endswith("approval on 16 Nov. 2026; first line ongoing (ORR 60.7%,")]
if len(hits_dara) != 1:
    fail(f"ligne daraxonrasib §5 : {len(hits_dara)} occurrences, 1 attendue")
lines[hits_dara[0]] = lines[hits_dara[0]].replace(
    "approval on 16 Nov. 2026; first line ongoing (ORR 60.7%,",
    "approval on 16 Nov. 2026, access Italy/Germany/Austria in early Dec. 2026 (§8.107); "
    "first line ongoing (ORR 60.7%,")

hits_vopi = [k for k, l in enumerate(lines[:600])
             if "NCT number as of 21 Nov. 2026** (verified §8.92)" in l]
if len(hits_vopi) != 1:
    fail(f"ligne NCT §5 : {len(hits_vopi)} occurrences, 1 attendue")
lines[hits_vopi[0]] = lines[hits_vopi[0]].replace(
    "NCT number as of 21 Nov. 2026** (verified §8.92).",
    "NCT number as of 4 Dec. 2026** (verified §8.107).")
print("resume executif EN §5 : daraxonrasib UE + NCT au 4 dec.")

NEW_S7 = [
    "- **§8.106 — Stratified nulls: 5/6 SOLID-stratified, ICGC FRAGILE-stratified**",
    "  (4–5 Dec. 2026). 1,200 runs (GitHub 114/114 jobs + local anchor 60/60).",
    "  TCGA v4, IMMUNE_TCGA, GSE57495, HP35: 200/200 stratified nulls below the",
    "  floor. PARP_TCGA: 190/200, exact limit, zero-null margin. ICGC:",
    "  177/200 (88.5%), 4 nulls above the real — its ordinary SOLID is",
    "  re-read as carried by the Bailey subtype structure. GSE313117 not",
    "  tested stratified (unusable as held, never forced).",
    "- **§8.107 — Vopimetostat + daraxonrasib: UNCHANGED for the combination**",
    "  (4 Dec. 2026); European access to daraxonrasib alone: Italy 3 Dec.,",
    "  Germany and Austria 4 Dec. 2026. Phase 3 still without an NCT number.",
    "- **§8.108 — Real-vs-null histograms of the 17 pairs** (4 Dec. 2026):",
    "  figure named missing in §8.104, produced without run or recomputation,",
    "  verification difference 0 (98 numbers + 17 verdicts).",
    "- **§8.109–§8.110 — GSE310252, 18th pair, SOLID at 10 then 200 nulls**",
    "  (4–5 Dec. 2026). Real 0.4090, p95 of the 200 nulls 0.3050, 195/200 below",
    "  the floor, rank 200/201 (one null above, named). Registry: 8 SOLID",
    "  out of 18 pairs judged at 200 nulls (7 PDAC + HP35); classic A2 13/18.",
]
replace_block(lines, "- **§8.101 — GSE184585, FRAGILE at 200 nulls**",
              "- **External audit corrections", NEW_S7, "puces §7 en cours")

replace_block(lines, "- **Named gaps**:", "- **Kaggle**:",
              ["- **Named gaps**: GSE313117 at the stratified null (deposited PurIST",
               "  clinical file not held; reserve seeds 11201–11400, frozen addendum",
               "  required); pre-registered validation on a measured therapeutic",
               "  variable (e.g. gemcitabine response in independent organoids);",
               "  alignment of the three copies of `build_pdf.py` (divergence named",
               "  in §8.100)."],
              "puce named gaps")

replace_block(lines, "1. Finish §8.101", "*End of the executive summary",
              ["1. Finish §8.101 (local + GitHub), aggregate, complete this summary. — Done on 28 Nov. 2026: FRAGILE at 200 nulls.",
               "2. Publish §8.101 + §8.102 + §8.103 together (merge, PDF, push,",
               "   Release) with the audit corrections. — Done on 28 Nov. 2026.",
               "3. Consolidate GSE313117 to 200 nulls (decisive for FRAGILE → SOLID).",
               "   — Done on 28 Nov. 2026: SOLID (§8.105).",
               "4. Post the §8.98 batch archive (2,850 nulls, ~2.3 GB, ~46 pieces)",
               "   in a dedicated Release. — Done on 27 Nov. 2026 (Release v6.2-8.98-nulls-2850, 46 assets).",
               "5. Stratified nulls as secondary nulls. — Done on 4–5 Dec. 2026",
               "   (§8.106: 5/6 SOLID-stratified, ICGC FRAGILE-stratified); GSE313117",
               "   stratified remains (clinical file to retrieve and hash, frozen",
               "   addendum).",
               "6. Launch the pre-registered validation on a measured therapeutic",
               "   variable (independent organoids) — the strongest step according to",
               "   the external audit, still open.",
               "",
               "---",
               ""],
              "§8 next steps")

hits_foot = [k for k, l in enumerate(lines) if "(§8.1–§8.103), `PROVENANCE_*.md`" in l]
if len(hits_foot) != 1:
    fail(f"pied de resume : {len(hits_foot)} occurrences, 1 attendue")
lines[hits_foot[0]] = lines[hits_foot[0]].replace("(§8.1–§8.103)", "(§8.1–§8.110)")
print("resume executif EN §7/§8/pied mis a jour")

n_final = len(lines) - 1
hits_head = [k for k, l in enumerate(lines)
             if l.startswith("White book: `livre-blanc-pdac-v6.md`,")]
if len(hits_head) != 1:
    fail(f"ligne d'en-tete : {len(hits_head)} occurrences, 1 attendue")
old_head = lines[hits_head[0]]
if "28,759 lines (§8.105 version, 28 November 2026)" not in old_head:
    fail("format de la ligne d'en-tete inattendu")
n_str = f"{n_final:,}"
lines[hits_head[0]] = old_head.replace(
    "28,759 lines (§8.105 version, 28 November 2026)",
    f"{n_str} lines (§8.110 version, 5 December 2026)")
print(f"en-tete -> {n_str} lines (§8.110 version, 5 December 2026)")

text2 = "\n".join(lines)
checks = {
    "titres doubles": (len(re.findall(r"^### 8\.8\.", text2, flags=re.M)), 0),
    "completion": (text2.count(COMPLETION_LINE), 1),
    "solides 8": (text2.count("8 SOLID pairs at 200 nulls"), 1),
    "a2 13/18": (text2.count("| Classic A2: 13/18 |"), 1),
    "niveaux": (text2.count("A2-distrib 7/17 PDAC pairs (8/18 counting HP35"), 1),
    "s6 solides": (text2.count("8/18 SOLID at 200 nulls (7/17 PDAC pairs + HP35)"), 1),
    "anciennes solides 7": (text2.count("| 7 SOLID pairs at 200 nulls |"), 0),
    "ancien s6": (text2.count("7/17 SOLID at 200 nulls (6/17 PDAC pairs + HP35)"), 0),
    "images histogrammes": (text2.count("figures/histogrammes/fig_"), 17),
}
for num, _, _, _ in SECTIONS:
    checks[f"titre §{num}"] = (len(re.findall(rf"^### {re.escape(num)} ", text2, flags=re.M)), 1)
    checks[f"marqueur §{num}"] = (text2.count(f"— End of §{num}. —"), 1)
for row in (112, 113, 114, 115, 116):
    checks[f"ligne {row}"] = (len(re.findall(rf"^\| {row} \|", text2, flags=re.M)), 1)
bad = {k: v for k, v in checks.items() if v[0] != v[1]}
print("verifications :", checks)
if bad:
    fail(f"verification post-fusion echouee : {bad}")

BACKUP.write_text(white, encoding="utf-8")
W.write_text(text2, encoding="utf-8")
print("sauvegarde :", BACKUP)
print("livre blanc EN fusionne :", len(lines) - 1, "lignes, SHA", sha256(W))
print("FUSION EN TERMINEE")
