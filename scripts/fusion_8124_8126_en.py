#!/usr/bin/env python3
"""Fusion EN §8.124–§8.126 (vague 19) dans le livre blanc anglais
(21 déc. 2026). Même mécanique que la fusion FR : sections avant §8.5,
marqueur « — End of §X. — », lignes §7 130/131/132, ligne
« Completed on… », compte de lignes, bullet des niveaux de preuve.
Aucune entrée journal §10."""
import hashlib, re, shutil

GOAL = "/home/hatch/workspace/goals/pdac-pseudo-time-validation-tlog28-cancer-project/files"
TR = "/home/hatch/workspace/runs/pdac-v6/ameliorations_20261128/traduction"
WB = f"{GOAL}/livre-blanc-pdac-v6-en.md"

def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()

assert sha(WB) == "b7e0cff5f22f2115212c4a3ff1bedda02859b09f8c334eb8766b6ab3a950d924", "SHA livre blanc EN inattendu"
shutil.copy(WB, WB + ".bak-avant-fusion-8124-8126-20261221")

txt = open(WB, encoding="utf-8").read()
lines = txt.split("\n")
idx85 = next(i for i, l in enumerate(lines) if l.startswith("### 8.5 Synthesis of the 4 versions"))
assert lines[idx85 - 2].strip() == "— End of §8.123. —", lines[idx85 - 2]

def section_block(path, num):
    s = open(path, encoding="utf-8").read().rstrip("\n")
    assert s.startswith(f"### 8.{num}"), s[:60]
    return s + f"\n\n— End of §8.{num}. —\n"

blocks = [
    section_block(f"{TR}/vague_19a_en.md", 124),
    section_block(f"{TR}/vague_19b_en.md", 125),
    section_block(f"{TR}/vague_19c_en.md", 126),
]
insert = "\n".join(blocks) + "\n"
txt = "\n".join(lines[:idx85] + insert.split("\n") + lines[idx85:])

row129_anchor = "Detail in §8.123. |"
assert txt.count(row129_anchor) == 1
rows = (
    "\n| 130 | 19 Dec. 2026 | **CLDN18 under subtype-stratified nulls (§8.124)** (Zackary's go \"Do the 3\", 19 Dec. 2026 11:16; frozen protocol SHA `742432b0…` before any run; 3 CLDN18 rotations × 200 subtype-stratified nulls (external labels: Moffitt TCGA_v4 85/65/28, Bailey ICGC 19/19/18/14, PurIST tempus arm GSE313117 57/22), seeds 22001–22603; GitHub run 50515477752, 40/40 jobs; local reals conforming 3/3 to the §8.123 reals): **3 SOLID-stratified / 3** — 200/200 nulls below the floor and rank 201/201 everywhere (reals 0.8709 / 0.6334 / 0.4957); the stratified pools are harder than the §8.123 ordinary pools (medians 0.3206/0.3311/0.2581 against 0.1817/0.2526/0.2420) and the maximal stratified null stays below the real everywhere; ICGC diverges between loupes (KRAS FRAGILE-stratified §8.106, CLDN18 SOLID-stratified); MC discordances named (r0 19/200, r2 27/200); extraction of 603 scores verified gap 0. The §8.123 reading survives its designated falsification: the structure under CLDN18 order exists beyond subtype composition. Ordinary register unchanged. Detail in §8.124. |"
    "\n| 131 | 19–20 Dec. 2026 | **CLDN18+REG4 rotations on the 6 NO pairs (§8.125)** (go \"Do the 3\", 19 Dec. 11:16; frozen protocol SHA `8bc4816c…`; 12 rotations = 6 NO pairs × 2 controls (CLDN18 r0–r5, REG4 r6–r11), target PGC, 2,412 runs seeds 23001–25412; GitHub run 50515535693: job `nulls-a (1, 7)` cancelled twice at the 180-min timeout (attempts 1 and 2), completed by the frozen addendum of 20 Dec. (SHA `d39d581a…`, Zackary's decision 11:53: local production + GitHub blocks of 5, run 50653492464 success, bit-for-bit concordance 15/15 gap 0)): **10 SOLID / 0 FRAGILE / 2 NO** — 5 of the 6 KRAS NO pairs become SOLID under CLDN18 and REG4 (GSE71729, GSE62452, GSE21501, GSE194249, GSE205154): their NO was a property of the KRAS loupe (frozen reading, descriptive); GDC_ORGANOID remains a robust NO under the three loupes (38.0% and 40.5% below the floor); r1 GSE62452/CLDN18 SOLID (real 0.5094, 200/200, rank 201/201); extraction of 2,412 scores verified gap 0. Ordinary register unchanged by construction: **8 SOLID / 21 pairs** (with §8.126). Detail in §8.125. |"
    "\n| 132 | 19 Dec. 2026 | **21st pair — CPTAC-3 PDAC (§8.126)** (go \"Do the 3\", 19 Dec. 11:16; cohort chosen before any run by the frozen §8.109 hierarchy: CPTAC-3 PDAC RNA-seq GDC, 161 primary tumours, Cao et al. Cell 2021; frozen protocol SHA `7aefe095…`; local gate of 10 nulls then judgment of 200 nulls seeds 26011–26210, GitHub run 50515581690 20/20): **NO** — gate NO (real 0.1832, rank 6/11), judgment NO (median 0.1769, p95 0.2211, 0/200 below the floor, rank 117/201); MC does not separate either (87/200); extraction of 212 scores verified gap 0. Register: **8 SOLID / 21 pairs judged**. Detail in §8.126. |"
)
txt = txt.replace(row129_anchor, row129_anchor + rows, 1)

anchor_exec = "CLDN18 carries the structure in general; ordinary register unchanged 8/20).\n"
assert txt.count(anchor_exec) == 1, txt.count(anchor_exec)
txt = txt.replace(anchor_exec, anchor_exec +
    "Completed on 19 December 2026 with the §8.124–§8.126 verdicts (CLDN18 under subtype-stratified nulls: 3 SOLID-stratified / 3, the structure exists beyond subtype composition; CLDN18+REG4 rotations on the NO pairs: 10 SOLID / 2 NO, 5 of the 6 KRAS NOs become SOLID under CLDN18/REG4, GDC_ORGANOID robust NO; 21st pair CPTAC-3: NO at 200 nulls; register 8 SOLID / 21 pairs judged).\n", 1)

old = "20th pair GSE205154 NO at 200 nulls, §8.117"
assert txt.count(old) == 1
txt = txt.replace(old, "20th pair GSE205154 NO at 200 nulls, §8.117; 21st pair CPTAC-3 NO at 200 nulls, §8.126 — register 8 SOLID / 21 pairs judged", 1)
old2 = "the (KRAS, CLDN18) couple is a pair of reference orders, register unchanged 8/20."
assert txt.count(old2) == 1
txt = txt.replace(old2, "the (KRAS, CLDN18) couple is a pair of reference orders, register unchanged 8/20; CLDN18 under subtype-stratified nulls (§8.124): 3 SOLID-stratified / 3 (200/200 below the floor everywhere, stratified pools harder than the ordinary pools) — the structure under CLDN18 order exists beyond subtype composition, the §8.123 reading holds; CLDN18+REG4 rotations on the NO pairs (§8.125): 10 SOLID / 2 NO over 12 rotations, 5 of the 6 KRAS NOs become SOLID under CLDN18 and REG4 (their NO was a property of the KRAS loupe, descriptive reading), GDC_ORGANOID robust NO under the three loupes — register unchanged by construction; 21st pair CPTAC-3 (§8.126): NO at 200 nulls (real 0.1832, rank 117/201, 0/200 below the floor) — register 8 SOLID / 21 pairs judged.", 1)

for _ in range(5):
    n = txt.count("\n") + 1
    txt2 = re.sub(r"White book: `livre-blanc-pdac-v6\.md`, [\d,]+ lines \(§8\.12[0-9] version, [^)]+\)",
                  f"White book: `livre-blanc-pdac-v6.md`, {n:,} lines (§8.126 version, 19 December 2026)", txt, count=1)
    if txt2 == txt:
        break
    txt = txt2

open(WB, "w", encoding="utf-8").write(txt)
print("lignes:", txt.count("\n") + 1)
print("SHA:", sha(WB))
