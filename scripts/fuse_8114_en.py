#!/usr/bin/env python3
"""Fusion des §8.113-§8.114 traduites (vague 13) dans le livre blanc EN.
Miroir de fuse_8114.py. SHA verifies, sauvegarde `.bak-8114`."""
import hashlib
import pathlib
import re
import sys

TRAD = pathlib.Path("/home/hatch/workspace/runs/pdac-v6/ameliorations_20261128/traduction")
GOAL = pathlib.Path("/home/hatch/workspace/goals/pdac-pseudo-time-validation-tlog28-cancer-project/files")
W = GOAL / "livre-blanc-pdac-v6-en.md"
BACKUP = W.with_suffix(".md.bak-8114")

SECTIONS = [
    ("8.113", TRAD / "vague_13a_en.md",
     "d7f366dbd0fdf30dd70b5440cebcd342681d92071d67830f7889397f7d29776b", 7),
    ("8.114", TRAD / "vague_13b_en.md",
     "a53bef4553908e20504bed3d6ffdbb5f91e1cc4a262d5cae76846fe50c277495", 8),
]

ROWS_7 = [
    ("| 119 | 5 Dec. 2026 | **GSE313117 at the two stratified variants — SOLID-stratified "
     "under both variants (§8.113)** (Zackary's decision 5 Dec. 13:27 \"Both variants\", "
     "protocol frozen 13:28 before any null/run, SHA `e59d6001…`; variant A stratum "
     "`PurIST_tempus` 57/22 assumed as external label, seeds 11201–11400; variant B stratum "
     "`PurIST_rnaseq` 72/7, minimum lowered to 7 on a documented builder copy, seeds "
     "11401–11600; 380 GitHub runs run 47556301264 38/38 + local anchor 20/20, extraction "
     "and independent verification difference 0): A **197/200** nulls below the floor, rank "
     "201/201, MC 25/200 nulls ≥ real; B **194/200**, rank 201/201, MC 27/200 — stratified "
     "count **6/7 under variant A and 6/7 under variant B**; §8.106 history (5/6 tested) "
     "and §8.111 (unusable as held) unchanged. Details in §8.113. |"),
    ("| 120 | 5 Dec. 2026 | **MTAP/PRMT5 axis in depth (§8.114)** (protocol frozen before "
     "execution, SHA `90353954…`): genome-wide CRISPR scan by MTAP status (DepMap 24Q4, "
     "17,916 genes) — pan-cancer **PRMT5 rank 9** (diff −0.186, FDR 3.2×10⁻¹¹), WDR77 rank "
     "4, \"top hit\" criterion met; pancreas alone: 0 genes at FDR < 0.05, PRMT5 rank 80, "
     "power n = 47 named; MTAP deletion and shorter TCGA survival (medians 15.9 vs 22.5 "
     "months, adjusted HR 1.78, prognostic only); PRMT5 inhibitors in screens still "
     "negative even pan-cancer; vopimetostat watch unchanged, still no phase-3 NCT. No "
     "remedy demonstrated. Details in §8.114. |"),
]

COMPLETION_LINE = ("Completed on 5 December 2026 with the §8.113–§8.114 verdicts (GSE313117 "
                   "SOLID-stratified under both variants, stratified count 6/7 under each "
                   "variant; MTAP/PRMT5 axis: PRMT5 pan-cancer top hit rank 9/17,916, not "
                   "in pancreas alone).")


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def fail(msg):
    print("ERREUR:", msg, file=sys.stderr)
    sys.exit(1)


def replace_block(lines, start_anchor, end_anchor, new_block, what):
    starts = [k for k, l in enumerate(lines) if l.startswith(start_anchor)]
    ends = [k for k, l in enumerate(lines) if l.startswith(end_anchor)]
    if len(starts) != 1 or len(ends) != 1 or ends[0] <= starts[0]:
        fail(f"{what} : ancres introuvables ou ambigues ({len(starts)}/{len(ends)})")
    lines[starts[0]:ends[0]] = new_block


white = W.read_text(encoding="utf-8")
lines = white.split("\n")
print("livre blanc EN avant fusion:", len(lines) - 1, "lignes, SHA", sha256(W)[:16])
if len(lines) - 1 != 31056:
    fail(f"lignes attendues 31056, lues {len(lines) - 1}")

sec_blocks = []
for num, path, exp_sha, exp_sub in SECTIONS:
    if sha256(path) != exp_sha:
        fail(f"SHA vague §{num} != attendu")
    sec_lines = path.read_text(encoding="utf-8").split("\n")
    while sec_lines and sec_lines[-1] == "":
        sec_lines.pop()
    if not sec_lines[0].startswith(f"### {num} "):
        fail(f"titre §{num} inattendu")
    if sec_lines[-1] != f"— End of §{num}. —":
        fail(f"marqueur de fin §{num} absent")
    n_sub = sum(1 for l in sec_lines if re.match(rf"^## {re.escape(num)}\.\d+ ", l))
    if n_sub != exp_sub:
        fail(f"sous-sections §{num} : {n_sub}, {exp_sub} attendues")
    print(f"section §{num} OK : {len(sec_lines)} lignes")
    sec_blocks.append(sec_lines)

hits85 = [k for k, l in enumerate(lines) if re.match(r"^### 8\.5 ", l)]
if len(hits85) != 1:
    fail("ancre §8.5 ambigue")
insert = []
for block in sec_blocks:
    insert += block + [""]
lines[hits85[0]:hits85[0]] = insert

idx118 = [k for k, l in enumerate(lines) if l.startswith("| 118 |")]
if len(idx118) != 1:
    fail("ligne 118 du §7 introuvable")
lines[idx118[0] + 1:idx118[0] + 1] = ROWS_7
print("sections + lignes 119-120 inserees")

hits_comp = [k for k, l in enumerate(lines)
             if l.startswith("Completed on 5 December 2026 with the §8.111–§8.112 verdicts")]
if len(hits_comp) != 1:
    fail("ligne de completion introuvable")
lines.insert(hits_comp[0] + 1, COMPLETION_LINE)

hits_s6 = [k for k, l in enumerate(lines) if l.startswith("| 8/18 SOLID at 200 nulls")]
if len(hits_s6) != 1:
    fail("ligne §6 solides introuvable")
lines[hits_s6[0]] = ("| 8/18 SOLID at 200 nulls (7/17 PDAC pairs + HP35) | 18 pairs × 200 "
                     "nulls, frozen rule §8.93 §4; stratified null: 6/7 SOLID-stratified "
                     "under each GSE313117 variant (§8.113), ICGC FRAGILE-stratified | "
                     "Therapeutic validation done and failed (§8.112); a free organoid "
                     "dataset n ≥ 40 with measured AUC |")

hits_blocs = [k for k, l in enumerate(lines) if l.startswith("| Co-expression blocks |")]
if len(hits_blocs) != 1:
    fail("ligne §6 blocs introuvable")
lines[hits_blocs[0]] = ("| Co-expression blocks | 3 cohorts + 4th core, never in the nulls "
                        "| Tested at the stratified null on the SOLID pairs: 6/7 survive "
                        "under each variant (§8.113), ICGC falls |")

hits_prmt5 = [k for k, l in enumerate(lines) if l.startswith("| PRMT5 follows MTAP |")]
if len(hits_prmt5) != 1:
    fail("ligne §6 PRMT5 introuvable")
lines[hits_prmt5[0]] = ("| PRMT5 follows MTAP | 4 confirmations + genome-wide pan-cancer "
                        "scan rank 9/17,916 (§8.114) | Pancreas alone underpowered "
                        "(n = 47); newer DepMap |")

hits_audit = [k for k, l in enumerate(lines)
              if l.startswith("- **External audit corrections")]
if len(hits_audit) != 1:
    fail("puce corrections audit introuvable")
NEW_S7 = [
    "- **§8.113 — GSE313117: SOLID-stratified under both variants**",
    "  (5 Dec. 2026). Zackary's decision \"Both variants\", protocol frozen",
    "  before runs: A tempus stratum 57/22, 197/200 below the floor, rank",
    "  201/201; B rnaseq stratum 72/7 minimum lowered to 7, 194/200, rank",
    "  201/201. Stratified count 6/7 under each variant; §8.106 history",
    "  (5/6) and §8.111 (unusable as held) unchanged.",
    "- **§8.114 — MTAP/PRMT5 axis in depth** (5 Dec. 2026). Genome-wide",
    "  CRISPR scan: PRMT5 rank 9/17,916 pan-cancer (FDR 3.2×10⁻¹¹), WDR77",
    "  rank 4; pancreas alone: nothing at FDR < 0.05 (n = 47, power",
    "  named). MTAP deletion: shorter TCGA survival (adjusted HR 1.78,",
    "  prognostic only). PRMT5 inhibitors in screens: negative.",
    "  Vopimetostat watch unchanged, still no phase-3 NCT.",
]
lines[hits_audit[0]:hits_audit[0]] = NEW_S7

replace_block(lines, "- **Named gaps**:", "- **Kaggle**:",
              ["- **Named gaps**: an independent organoid dataset ≥ 40 lines with",
               "  processed expression + gemcitabine AUC in a free repository (the",
               "  ideal ex vivo test, §8.112); DepMap line expression and DepMap",
               "  > 24Q4 replication for the MTAP/PRMT5 axis (§8.114); alignment",
               "  of the three copies of `build_pdf.py` (divergence named in",
               "  §8.100)."],
              "puce named gaps")

replace_block(lines, "5. Stratified nulls as secondary nulls.", "*End of the executive summary",
              ["5. Stratified nulls as secondary nulls. — Done on 4–5 Dec. 2026",
               "   (§8.106: 5/6 SOLID-stratified, ICGC FRAGILE-stratified);",
               "   GSE313117 stratified: unusable as held (§8.111), then",
               "   SOLID-stratified under both variants decided by Zackary",
               "   (§8.113) — stratified count 6/7 under each variant.",
               "6. Pre-registered validation on a measured therapeutic variable. —",
               "   Done on 5 Dec. 2026 on PRINCE (§8.112): primary criterion",
               "   failed, the threshold does not separate the measured response.",
               "   The ideal ex vivo test awaits a free organoid dataset n ≥ 40.",
               "7. MTAP/PRMT5 axis in depth. — Done on 5 Dec. 2026 (§8.114):",
               "   PRMT5 pan-cancer top hit (rank 9/17,916), not in pancreas",
               "   alone; next watch point: vopimetostat phase 3 (NCT expected",
               "   1H 2027) and January 2027 data.",
               "",
               "---",
               ""],
              "§8 next steps")

hits_foot = [k for k, l in enumerate(lines) if "(§8.1–§8.112), `PROVENANCE_*.md`" in l]
if len(hits_foot) != 1:
    fail("pied de resume introuvable")
lines[hits_foot[0]] = lines[hits_foot[0]].replace("(§8.1–§8.112)", "(§8.1–§8.114)")

n_final = len(lines) - 1
hits_head = [k for k, l in enumerate(lines)
             if l.startswith("White book: `livre-blanc-pdac-v6.md`,")]
if len(hits_head) != 1:
    fail("ligne d'en-tete introuvable")
old_head = lines[hits_head[0]]
if "31,052 lines (§8.112 version, 5 December 2026)" not in old_head:
    fail("format en-tete inattendu")
n_str = f"{n_final:,}"
lines[hits_head[0]] = old_head.replace(
    "31,052 lines (§8.112 version, 5 December 2026)",
    f"{n_str} lines (§8.114 version, 5 December 2026)")
print(f"en-tete -> {n_str} lines (§8.114 version)")

text2 = "\n".join(lines)
checks = {
    "completion": (text2.count(COMPLETION_LINE), 1),
    "titres doubles": (len(re.findall(r"^### 8\.8\.", text2, flags=re.M)), 0),
}
for num, _, _, _ in SECTIONS:
    checks[f"titre §{num}"] = (len(re.findall(rf"^### {re.escape(num)} ", text2, flags=re.M)), 1)
    checks[f"marqueur §{num}"] = (text2.count(f"— End of §{num}. —"), 1)
for row in (119, 120):
    checks[f"ligne {row}"] = (len(re.findall(rf"^\| {row} \|", text2, flags=re.M)), 1)
bad = {k: v for k, v in checks.items() if v[0] != v[1]}
print("verifications :", checks)
if bad:
    fail(f"verification echouee : {bad}")

BACKUP.write_text(white, encoding="utf-8")
W.write_text(text2, encoding="utf-8")
print("livre blanc EN fusionne :", len(lines) - 1, "lignes, SHA", sha256(W))
print("FUSION EN §8.113-§8.114 TERMINEE")
