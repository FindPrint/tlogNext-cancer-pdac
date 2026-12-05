#!/usr/bin/env python3
"""Fusion §8.115-§8.116 white book PDAC v6 (EN, vague 14)."""
import hashlib, pathlib, re, sys
RUNS = pathlib.Path("/home/hatch/workspace/runs/pdac-v6")
TRAD = RUNS / "ameliorations_20261128/traduction"
GOAL = pathlib.Path("/home/hatch/workspace/goals/pdac-pseudo-time-validation-tlog28-cancer-project/files")
W = GOAL / "livre-blanc-pdac-v6-en.md"
BACKUP = W.with_suffix(".md.bak-8116")
SECTIONS = [
    ("8.115", TRAD / "vague_14a_en.md", 608, 8),
    ("8.116", TRAD / "vague_14b_en.md", 594, 8),
]
ROWS_7 = [
    ("| 121 | 5 Dec. 2026 | **19th pair GSE181273 — FRAGILE at 200 nulls (§8.115)** "
     "(61 stage I/II FFPE tumours, Fudan; choice before any run, frozen protocol SHA "
     "`1e51ff27…`, unconditional consolidation; FRAGILE gate at 10 nulls then 180 GitHub "
     "runs + local anchor): real maxsep 0.3932 > p95 of the 200 nulls 0.3434, rank 201/201, "
     "but **183/200 = 91.5%** under the 0.07 floor, below the required 95% — FRAGILE; "
     "MC 6/200 nulls ≥ real, reported, does not decide. Register: **8 SOLID / 19 pairs "
     "judged at 200 nulls** (7 PDAC + HP35). Detail in §8.115. |"),
    ("| 122 | 5 Dec. 2026 | **MTAP series consolidation at 200 nulls — SOLID on S_sep "
     "(§8.116)** (frozen protocol SHA `5c99cfff…`; pool of 13 existing nulls §8.46/§8.50 "
     "+ 187 fresh seeds 11801–11987; frozen register reading: not an independent pair, "
     "outside the register): real S_sep 0.3378 > p95 0.2663, **191/200 = 95.5%** under the "
     "floor, rank 201/201; secondary maxsep also SOLID at the exact 190/200 threshold; "
     "MC 55/200 does not separate. Register unchanged by this track. Detail in §8.116. |"),
]
COMPLETION_LINE = ("Completed on 5 December 2026 with the §8.115–§8.116 verdicts (19th pair "
                   "GSE181273 FRAGILE at 200 nulls, register 8 SOLID / 19 pairs judged; "
                   "MTAP consolidation SOLID on S_sep at 200 nulls, outside the register).")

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
if len(lines) - 1 != 31538:
    fail(f"expected 31538 lines, read {len(lines) - 1}")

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

idx120 = [k for k, l in enumerate(lines) if l.startswith("| 120 |")]
if len(idx120) != 1:
    fail("row 120")
lines[idx120[0] + 1:idx120[0] + 1] = ROWS_7

hits_comp = [k for k, l in enumerate(lines)
             if l.startswith("Completed on 5 December 2026 with the §8.113–§8.114")]
if len(hits_comp) != 1:
    fail("completion §8.113-114")
lines.insert(hits_comp[0] + 1, COMPLETION_LINE)

hits_niv = [k for k, l in enumerate(lines) if l.startswith("- **Levels of proof**: A2-distrib 7/17")]
if len(hits_niv) != 1:
    fail("levels of proof")
lines[hits_niv[0]] = ("- **Levels of proof**: A2-distrib 7/18 PDAC pairs (8/19 counting HP35; "
                      "§8.101.7 reading, denominator = 19 pairs judged: 7/19 and 8/19; 19th "
                      "pair GSE181273 FRAGILE at 200 nulls, §8.115) vs classic A2 13/19 — the "
                      "two readings coexist; the 200-null distribution is the most demanding; "
                      "the stratified null (§8.106, §8.113) is the hardest test to date: 6/7 "
                      "testable SOLID pairs survive it under each variant, ICGC does not.")

hits_s6 = [k for k, l in enumerate(lines) if l.startswith("| 8/18 SOLID at 200 nulls")]
if len(hits_s6) != 1:
    fail("§6 solid row")
lines[hits_s6[0]] = ("| 8/19 SOLID at 200 nulls (7/18 PDAC pairs + HP35) | 19 pairs × 200 "
                     "nulls, frozen rule §8.93 §4; 19th pair GSE181273 FRAGILE (§8.115); "
                     "stratified null: 6/7 SOLID-stratified under each variant (§8.113), ICGC "
                     "FRAGILE-stratified | Therapeutic validation done and failed (§8.112); a "
                     "free organoid dataset n ≥ 40 with measured AUC |")

hits_pas = [k for k, l in enumerate(lines) if l.startswith("| MTAP level step |")]
if len(hits_pas) != 1:
    fail("MTAP step row")
lines[hits_pas[0]] = ("| MTAP level step | Consolidated at 200 nulls: SOLID on S_sep, 191/200 "
                      "under the floor (§8.116, outside the register) | Stratified nulls, "
                      "another step metric |")

hits_mat = [k for k, l in enumerate(lines) if l.startswith("Full evidence matrix for the 17 pairs")]
if len(hits_mat) != 1:
    fail("matrix line")
lines[hits_mat[0]] = ("Full evidence matrix for the 17 pairs (classic, 10- and 200-null "
                      "verdicts, direct tests, survival): see §8.104; 18th pair GSE310252: "
                      "§8.109–§8.110; 19th pair GSE181273 FRAGILE: §8.115; real-vs-null "
                      "histograms of the 17 pairs: §8.108.")

hits_audit = [k for k, l in enumerate(lines)
              if l.startswith("- **External audit corrections")]
if len(hits_audit) != 1:
    fail("audit bullet")
NEW_S7 = [
    "- **§8.115 — 19th pair GSE181273: FRAGILE at 200 nulls** (5 Dec. 2026).",
    "  61 stage I/II FFPE tumours (Fudan), choice and protocol frozen before",
    "  any run: real maxsep 0.3932, rank 201/201, null p95 0.3434, but",
    "  183/200 = 91.5% under the floor, below the required 95%.",
    "  Register: 8 SOLID / 19 pairs judged at 200 nulls (7 PDAC + HP35).",
    "- **§8.116 — MTAP consolidation at 200 nulls: SOLID on S_sep**",
    "  (5 Dec. 2026). Real 0.3378, p95 0.2663, 191/200 = 95.5% under the",
    "  floor, rank 201/201; secondary maxsep at the exact 190/200 threshold;",
    "  MC 55/200 does not separate. Outside the register (same cohort/fluxes",
    "  as TCGA v4), reading frozen before runs.",
]
lines[hits_audit[0]:hits_audit[0]] = NEW_S7

replace_block(lines, "7. MTAP/PRMT5 axis in depth.", "*End of the executive summary",
              ["7. MTAP/PRMT5 axis in depth. — Done on 5 Dec. 2026 (§8.114):",
               "   PRMT5 pan-cancer top hit (rank 9/17,916), not in pancreas",
               "   alone; MTAP series consolidation at 200 nulls done the same",
               "   day (§8.116): SOLID on S_sep, outside the register. Next watch",
               "   point: vopimetostat phase 3 (NCT expected 1H 2027) and",
               "   January 2027 data.",
               "8. 19th pair, new cohort. — Done on 5 Dec. 2026 (§8.115):",
               "   GSE181273 FRAGILE at 200 nulls; register 8 SOLID / 19 pairs",
               "   judged. A 20th pair would require a new free cohort, criteria",
               "   frozen before any run.",
               "",
               "---",
               ""],
              "next steps")

hits_foot = [k for k, l in enumerate(lines) if "(§8.1–§8.114), `PROVENANCE_*.md`" in l]
if len(hits_foot) != 1:
    fail("summary footer")
lines[hits_foot[0]] = lines[hits_foot[0]].replace("(§8.1–§8.114)", "(§8.1–§8.116)")

n_final = len(lines) - 1
hits_head = [k for k, l in enumerate(lines)
             if l.startswith("White book: `livre-blanc-pdac-v6.md`,")]
if len(hits_head) != 1:
    fail("header line")
old_head = lines[hits_head[0]]
if "31,534 lines (§8.114 version, 5 December 2026)" not in old_head:
    fail("header format")
n_str = f"{n_final:,}"
lines[hits_head[0]] = old_head.replace(
    "31,534 lines (§8.114 version, 5 December 2026)",
    f"{n_str} lines (§8.116 version, 5 December 2026)")

text2 = "\n".join(lines)
checks = {"completion": (text2.count(COMPLETION_LINE), 1)}
for num, _, _, _ in SECTIONS:
    checks[f"title §{num}"] = (len(re.findall(rf"^### {re.escape(num)} ", text2, flags=re.M)), 1)
for row in (121, 122):
    checks[f"row {row}"] = (len(re.findall(rf"^\| {row} \|", text2, flags=re.M)), 1)
bad = {k: v for k, v in checks.items() if v[0] != v[1]}
print("checks:", checks)
if bad:
    fail(f"check failed: {bad}")

BACKUP.write_text(white, encoding="utf-8")
W.write_text(text2, encoding="utf-8")
print("merged:", len(lines) - 1, "lines, SHA", sha256(W))
print("EN MERGE §8.115-§8.116 DONE")
