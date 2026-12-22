#!/usr/bin/env python3
"""EN fusion §8.128+§8.129 (22 Dec. 2026, Zackary's go 10:52).
Same mechanics as fusion_8127_en.py: sections inserted before §8.5
in order 8.128 < 8.129, end markers, §7 rows 134-135, executive
summary "Completed on…" line, line count updated. Journal §10
§8.127 entry already added locally (enters here)."""
import hashlib, re, shutil

GOAL = "/home/hatch/workspace/goals/pdac-pseudo-time-validation-tlog28-cancer-project/files"
RUNS = "/home/hatch/workspace/runs/pdac-v6"
TRAD = f"{RUNS}/ameliorations_20261128/traduction"
WB = f"{GOAL}/livre-blanc-pdac-v6-en.md"

def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()

assert sha(WB) == "21ad8a22f91ed63cc3aeb1fbe131dcfd092437b7777ddb3ce693c3258ceee1eb", sha(WB)
shutil.copy(WB, WB + ".bak-avant-fusion-8129-20261222")

txt = open(WB, encoding="utf-8").read()
lines = txt.split("\n")
idx85 = next(i for i, l in enumerate(lines) if l.startswith("### 8.5 Synthesis of the 4 versions"))
assert lines[idx85 - 3].strip() == "— End of §8.127. —", lines[idx85 - 3]
assert lines[idx85 - 2].strip() == "" and lines[idx85 - 1].strip() == ""

s128 = open(f"{TRAD}/vague_21a_en.md", encoding="utf-8").read().rstrip("\n")
s129 = open(f"{TRAD}/vague_21b_en.md", encoding="utf-8").read().rstrip("\n")
assert s128.startswith("### 8.128") and s129.startswith("### 8.129")
block = s128 + "\n\n— End of §8.128. —\n\n" + s129 + "\n\n— End of §8.129. —\n"
txt = "\n".join(lines[:idx85 - 1] + block.split("\n") + lines[idx85 - 1:])

anchor133 = "Detail in §8.127. |"
assert txt.count(anchor133) == 1
row134 = ("\n| 134 | 22 Dec. 2026 | **Overall synthesis (§8.128)** (Zackary's choice 22 Dec. 2026 06:09; "
    "no new run: verified re-reading of the 21 pairs under KRAS, CLDN18, REG4 and stratified nulls, every cell "
    "checked against its source section, \"not tested\" named where untested; drafted before the §8.129 verdict then "
    "updated on 22 Dec. with that verdict, dated correction at the head of the section): register **8 SOLID / 6 FRAGILE / "
    "7 NO** under KRAS; CLDN18 SOLID everywhere tested except GDC_ORGANOID (NO) and PARP (FRAGILE); after §8.129, no pair "
    "remains a NO under every lens tested; the threshold does not separate measured therapeutic response (§8.112, "
    "not retested); no remedy demonstrated by the pipeline, clinical positives attributed to the literature. Detail in §8.128. |")
row135 = ("\n| 135 | 22 Dec. 2026 | **GDC_ORGANOID in depth, the 10 remaining lenses (§8.129)** (Zackary's go "
    "22 Dec. 2026 06:09; frozen protocol SHA `e437d9b0…` before any run; 10 rotations completing the 12 lenses on "
    "44 organoids, 200 nulls per rotation, 2,010 runs; GitHub run 51043557171, 391/391 jobs, local anchor 60/60, "
    "artifacts 390/390): **1 SOLID / 2 FRAGILE / 7 NO** — MUC17 SOLID (real 0.3474, null median 0.1997, "
    "p95 0.2705, 194/200 below the floor, rank 201/201, MC 1/200), MUCL3 FRAGILE (0.3353, rank 200/201, 181/200), "
    "MUC16 FRAGILE (0.3001, rank 191/201, 144/200), NO: PGC, MUC2, CEACAM5, CLCA1, GSTM1, KRT20, CR2; 12 lenses "
    "in total 1 SOLID / 2 FRAGILE / 9 NO; extraction of 2,010 scores verified gap 0. Frozen reading applied word "
    "for word: the structure exists under another lens, GDC_ORGANOID joins the flipped pairs, the question becomes "
    "which lens carries the step; multiplicity named (1 SOLID among 12 lenses), organoids ≠ patients. Ordinary register "
    "unchanged by construction: **8 SOLID / 21 pairs judged**. Detail in §8.129. |")
txt = txt.replace(anchor133, anchor133 + row134 + row135, 1)

anchor_exec = "GDC_ORGANOID remains the only pair a robust NO under the three lenses; register unchanged 8 SOLID / 21 pairs judged).\n"
assert txt.count(anchor_exec) == 1
txt = txt.replace(anchor_exec, anchor_exec +
    "Completed on 22 December 2026 with the §8.128 overall synthesis and the §8.129 verdict (GDC_ORGANOID under the 10 "
    "remaining lenses: MUC17 SOLID rank 201/201, MUCL3 and MUC16 FRAGILE, 7 NO — GDC joins the flipped pairs under the "
    "frozen reading, no pair remains a NO under every lens tested; register unchanged 8 SOLID / 21 pairs judged).\n", 1)

for _ in range(5):
    n = txt.count("\n") + 1
    txt2 = re.sub(r"White book: `livre-blanc-pdac-v6\.md`, [\d,]+ lines \(§8\.12[0-9] version, [^)]+\)",
                  f"White book: `livre-blanc-pdac-v6.md`, {n:,} lines (§8.129 version, 22 December 2026)", txt, count=1)
    if txt2 == txt:
        break
    txt = txt2

open(WB, "w", encoding="utf-8").write(txt)
print("lines:", txt.count("\n") + 1)
print("SHA:", sha(WB))
