#!/usr/bin/env python3
"""Fusion §8.119-§8.121 white book PDAC v6 (EN, vague 16)."""
import hashlib, pathlib, re, sys
RUNS = pathlib.Path("/home/hatch/workspace/runs/pdac-v6")
TRAD = RUNS / "ameliorations_20261128/traduction"
GOAL = pathlib.Path("/home/hatch/workspace/goals/pdac-pseudo-time-validation-tlog28-cancer-project/files")
W = GOAL / "livre-blanc-pdac-v6-en.md"
BACKUP = W.with_suffix(".md.bak-8121")
SECTIONS = [
    ("8.119", TRAD / "vague_16a_en.md", 263, 6),
    ("8.120", TRAD / "vague_16b_en.md", 786, 8),
    ("8.121", TRAD / "vague_16c_en.md", 298, 7),
]
ROWS_7 = [
    ("| 125 | 14 Dec. 2026 | **GSE310252 at the stratified null — UNUSABLE, named (§8.119)** "
     "(machine audit before any freeze: no per-sample label in the held data nor in the GEO "
     "deposit — `!Sample_characteristics_ch1` = 1 distinct value out of 118, no deposited "
     "clinical file; source article: aggregate PurIST only, clinical variables under "
     "restricted Hartwig access, outside the zero budget; join demonstrated exact, "
     "max|diff| = 0.0): 0 runs, seeds 12201–12400 intact; non-substitutions named "
     "(PurIST/Moffitt computed by us set aside, signatures containing analysed fluxes). "
     "Stratified count unchanged: **6 SOLID-stratified / 7 pairs tested**, 8th pair named "
     "unusable; ordinary register **8 SOLID / 20 pairs**. Detail in §8.119. |"),
    ("| 126 | 14 Dec. 2026 | **GSE205154 discrimination: stratified null on metastatic "
     "outcome — NO-stratified at 200 nulls (§8.120)** (outcome variable held: liver 58/218, "
     "lung without liver 18/218, neither documented 142/218; frozen protocol SHA "
     "`a97fe3e3…` before any run, frozen reading; documented venue deviation: 16 seeds on "
     "GitHub after 4 local restarts, nulls byte-identical): real maxsep 0.2123, rank "
     "190/201, **30/200 = 15.0%** below the 0.07 floor — NO-stratified; the measured "
     "selection does not by itself explain the ordinary NO of §8.117; capture vs cohort "
     "undecided. Ordinary register unchanged: **8 SOLID / 20 pairs**. Detail in §8.120. |"),
    ("| 127 | 14 Dec. 2026 | **Vopimetostat/daraxonrasib watch (§8.121)** (compared with "
     "§8.114 of 5 Dec., primary sources): **nothing clinical moved in 9 days** — still no "
     "phase-3 NCT, no new TNG462-C102 data (latest figure ORR 82% = 18/22, 20 August 2026 "
     "cutoff), Canada still not submitted; Europe: national procedures under way (Norway "
     "7 Dec., Poland 10 Dec., France common-law HAS after the laboratory declined early "
     "access), no new availability country. Results found in the literature, never "
     "predicted by the pipeline. Detail in §8.121. |"),
]
COMPLETION_LINE = ("Completed on 14 December 2026 with the §8.119–§8.121 verdicts (GSE310252 "
                   "unusable at the stratified null, named — stratified count 6/7 tested; "
                   "GSE205154 NO-stratified at 200 nulls, the measured selection does not "
                   "by itself explain the ordinary NO; vopimetostat watch: nothing "
                   "clinical moved in 9 days).")

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def fail(msg):
    print("ERROR:", msg, file=sys.stderr); sys.exit(1)

def replace_block(lines, start_anchor, end_anchor, new_block, what):
    starts = [k for k, l in enumerate(lines) if l.startswith(start_anchor)]
    ends = [k for k, l in enumerate(lines) if l.startswith(end_anchor)]
    if len(starts) != 1 or len(ends) != 1 or ends[0] <= starts[0]:
        fail(f"{what}: anchors {len(starts)}/{len(ends)}")
    lines[starts[0]:ends[0]] = new_block

white = W.read_text(encoding="utf-8")
lines = white.split("\n")
print("before merge:", len(lines) - 1, "lines, SHA", sha256(W)[:16])
if len(lines) - 1 != 33628:
    fail(f"expected 33628 lines, read {len(lines) - 1}")

sec_blocks = []
for num, path, exp_lines, exp_sub in SECTIONS:
    sec_lines = path.read_text(encoding="utf-8").split("\n")
    while sec_lines and sec_lines[-1] == "":
        sec_lines.pop()
    if len(sec_lines) != exp_lines:
        fail(f"section §{num}: {len(sec_lines)} lines != {exp_lines}")
    if not sec_lines[0].startswith(f"### {num} "):
        fail(f"title §{num}")
    if not sec_lines[-1].startswith("— End of §") and "Fin de la" not in sec_lines[-1]:
        fail(f"end marker §{num}: {sec_lines[-1]!r}")
    n_sub = sum(1 for l in sec_lines if re.match(rf"^## {re.escape(num)}\.\d+ ", l))
    if n_sub != exp_sub:
        fail(f"subsections §{num}: {n_sub} != {exp_sub}")
    print(f"section §{num} OK: {len(sec_lines)} lines, SHA {sha256(path)[:16]}")
    sec_blocks.append(sec_lines)

hits85 = [k for k, l in enumerate(lines) if re.match(r"^### 8\.5 ", l)]
if len(hits85) != 1:
    fail("anchor §8.5")
insert = []
for block in sec_blocks:
    insert += block + [""]
lines[hits85[0]:hits85[0]] = insert

idx124 = [k for k, l in enumerate(lines) if l.startswith("| 124 |")]
if len(idx124) != 1:
    fail("row 124")
lines[idx124[0] + 1:idx124[0] + 1] = ROWS_7

hits_comp = [k for k, l in enumerate(lines)
             if l.startswith("Completed on 5 December 2026 with the §8.117–§8.118")]
if len(hits_comp) != 1:
    fail("completion §8.117-118")
lines.insert(hits_comp[0] + 1, COMPLETION_LINE)

hits_niv = [k for k, l in enumerate(lines) if l.startswith("- **Levels of proof**: A2-distrib 7/19")]
if len(hits_niv) != 1:
    fail("levels of proof")
lines[hits_niv[0]] = ("- **Levels of proof**: A2-distrib 7/19 PDAC pairs (8/20 counting HP35; "
                      "§8.101.7 reading, denominator = 20 pairs judged: 7/20 and 8/20; 20th "
                      "pair GSE205154 NO at 200 nulls, §8.117) vs classic A2 13/20 — the "
                      "two readings coexist; the 200-null distribution is the most demanding; "
                      "the stratified null (§8.106, §8.113) is the hardest test to date: 6/7 "
                      "testable SOLID pairs survive it under each variant, ICGC does not; the "
                      "8th SOLID pair, GSE310252, is unusable at the stratified null for lack "
                      "of a free per-sample label (§8.119); GSE205154 stays NO-stratified on "
                      "metastatic outcome (30/200 below the floor, §8.120) — the measured "
                      "selection does not by itself explain its ordinary NO; synthesis of "
                      "the 19 pairs (§8.118): no strong non-circular pattern, H0 not rejected.")

hits_s6 = [k for k, l in enumerate(lines) if l.startswith("| 8/20 SOLID at 200 nulls")]
if len(hits_s6) != 1:
    fail("§6 solid row")
lines[hits_s6[0]] = ("| 8/20 SOLID at 200 nulls (7/19 PDAC pairs + HP35) | 20 pairs × 200 "
                     "nulls, frozen rule §8.93 §4; 20th pair GSE205154 NO (§8.117) and "
                     "NO-stratified on outcome (30/200, §8.120); stratified null: "
                     "6/7 SOLID-stratified under each variant (§8.113), ICGC "
                     "FRAGILE-stratified, GSE310252 unusable for lack of free labels "
                     "(§8.119); synthesis §8.118: no strong non-circular pattern "
                     "| Therapeutic validation done and failed (§8.112); a free organoid "
                     "dataset n ≥ 40 with measured AUC |")

hits_mat = [k for k, l in enumerate(lines) if l.startswith("Full evidence matrix for the 17 pairs")]
if len(hits_mat) != 1:
    fail("matrix line")
lines[hits_mat[0]] = ("Full evidence matrix for the 17 pairs (classic, 10- and 200-null "
                      "verdicts, direct tests, survival): see §8.104; 18th pair GSE310252: "
                      "§8.109–§8.110, stratified unusable §8.119; 19th pair GSE181273 "
                      "FRAGILE: §8.115; 20th pair GSE205154 NO: §8.117, NO-stratified "
                      "§8.120; synthesis of the 19 pairs: §8.118; vopimetostat/daraxonrasib "
                      "watch: §8.121; real-vs-null histograms of the 17 pairs: §8.108.")

hits_audit = [k for k, l in enumerate(lines)
              if l.startswith("- **External audit corrections")]
if len(hits_audit) != 1:
    fail("audit bullet")
NEW_S7 = [
    "- **§8.119 — GSE310252 at the stratified null: UNUSABLE, named**",
    "  (14 Dec. 2026). No per-sample label in the free data (1 distinct",
    "  value out of 118, no deposited clinical file); 0 runs, seeds",
    "  intact. Stratified count: 6 SOLID-stratified / 7 pairs tested,",
    "  8th named unusable.",
    "- **§8.120 — GSE205154 discrimination: NO-stratified at 200 nulls**",
    "  (14 Dec. 2026). Stratified null on metastatic outcome (liver 58,",
    "  lung without liver 18, neither 142): real 0.2123, rank 190/201,",
    "  30/200 = 15.0% below the floor. The measured selection does not",
    "  by itself explain the ordinary NO of §8.117; capture vs cohort",
    "  undecided.",
    "- **§8.121 — Vopimetostat/daraxonrasib watch** (14 Dec. 2026).",
    "  Nothing clinical moved in 9 days: no phase-3 NCT, no new data,",
    "  Canada not submitted; Europe in procedures. Found in the",
    "  literature, never predicted.",
]
lines[hits_audit[0]:hits_audit[0]] = NEW_S7

replace_block(lines, "8. 19th pair, new cohort.", "*End of the executive summary",
              ["8. 19th pair, new cohort. — Done on 5 Dec. 2026 (§8.115):",
               "   GSE181273 FRAGILE at 200 nulls; 20th pair done the same day",
               "   (§8.117): GSE205154 NO at 200 nulls; register 8 SOLID / 20",
               "   pairs judged; synthesis of the 19 pairs (§8.118): no strong",
               "   non-circular pattern, H0 not rejected. Sequel done on 14 Dec.",
               "   2026: GSE310252 unusable at the stratified null, named",
               "   (§8.119); GSE205154 NO-stratified on metastatic outcome",
               "   (§8.120); vopimetostat watch without clinical change",
               "   (§8.121). A 21st pair would require a new free cohort,",
               "   criteria frozen before any run.",
               "",
               "---",
               ""],
              "next steps")

hits_foot = [k for k, l in enumerate(lines) if "(§8.1–§8.118), `PROVENANCE_*.md`" in l]
if len(hits_foot) != 1:
    fail("summary footer")
lines[hits_foot[0]] = lines[hits_foot[0]].replace("(§8.1–§8.118)", "(§8.1–§8.121)")

n_final = len(lines) - 1
hits_head = [k for k, l in enumerate(lines)
             if l.startswith("White book: `livre-blanc-pdac-v6.md`,")]
if len(hits_head) != 1:
    fail("header line")
old_head = lines[hits_head[0]]
if "33,624 lines (§8.118 version, 5 December 2026)" not in old_head:
    fail("header format")
n_str = f"{n_final:,}"
lines[hits_head[0]] = old_head.replace(
    "33,624 lines (§8.118 version, 5 December 2026)",
    f"{n_str} lines (§8.121 version, 14 December 2026)")

text2 = "\n".join(lines)
checks = {"completion": (text2.count(COMPLETION_LINE), 1)}
for num, _, _, _ in SECTIONS:
    checks[f"title §{num}"] = (len(re.findall(rf"^### {re.escape(num)} ", text2, flags=re.M)), 1)
for row in (125, 126, 127):
    checks[f"row {row}"] = (len(re.findall(rf"^\| {row} \|", text2, flags=re.M)), 1)
bad = {k: v for k, v in checks.items() if v[0] != v[1]}
print("checks:", checks)
if bad:
    fail(f"check failed: {bad}")

BACKUP.write_text(white, encoding="utf-8")
W.write_text(text2, encoding="utf-8")
print("merged:", len(lines) - 1, "lines, SHA", sha256(W))
print("EN MERGE §8.119-§8.121 DONE")
