#!/usr/bin/env python3
"""Fusion des §8.111-§8.112 traduites (vague 12) dans le livre blanc EN.
Miroir de fuse_8112.py. SHA verifies, sauvegarde `.bak-8112`."""
import hashlib
import pathlib
import re
import sys

TRAD = pathlib.Path("/home/hatch/workspace/runs/pdac-v6/ameliorations_20261128/traduction")
GOAL = pathlib.Path("/home/hatch/workspace/goals/pdac-pseudo-time-validation-tlog28-cancer-project/files")
W = GOAL / "livre-blanc-pdac-v6-en.md"
BACKUP = W.with_suffix(".md.bak-8112")

SECTIONS = [
    ("8.111", TRAD / "vague_12a_en.md",
     "78570d1fe57035b19098afb12aee2b708b0affbcb5a972441b287ded5a3c4fea", 7),
    ("8.112", TRAD / "vague_12b_en.md",
     "d5b007d840de0363ef3f6559c516ec3667b1995df13806a0aec698a9d4cb3993", 6),
]

ROWS_7 = [
    ("| 117 | 5 Dec. 2026 | **GSE313117 at the PurIST stratified null — UNUSABLE, named "
     "(§8.111)** (GEO clinical file retrieved, hashed, matched 79/79; stratum of the same "
     "arm as the fluxes `PurIST_rnaseq`: Classical 72 / Basal-like 7, below the frozen "
     "minimum of 10 from §8.106; frozen builder called → error, no null CSV written, seeds "
     "11201–11400 intact, 0 runs; non-substitutions named: tempus arm 57/22 excluded since "
     "§8.102, minimum not lowered, no invented stratum): stratified count unchanged **5/6 "
     "tested**, GSE313117 remains ordinary SOLID not tested stratified; variants = new "
     "protocol + explicit go. Details in §8.111. |"),
    ("| 118 | 5 Dec. 2026 | **Measured therapeutic validation — primary criterion FAILED "
     "(§8.112)** (framing: no independent free public organoid/line dataset with free "
     "processed expression + per-sample gemcitabine AUC/IC50 at n ≥ 40 among 16 verified "
     "candidates; retained dataset PRINCE, 74 patients, protocol frozen before any access "
     "to responses, blind construction, 12/12 runs exit 0, extraction difference 0): "
     "companion structure SOLID (real maxsep 0.7134, null p95 0.2856, rank 11/11) but "
     "**the pipeline threshold does not separate the measured response** (responders "
     "11/23 = 0.478 below the threshold vs 20/43 = 0.465 above, Δp = −0.0131, "
     "p_perm = 1.000; frozen criterion p < 0.05 AND |Δp| ≥ 0.20, both branches fail); "
     "major limit: gemcitabine/nab-paclitaxel + immunotherapy regimen, gemcitabine effect "
     "not identifiable. Details in §8.112. |"),
]

COMPLETION_LINE = ("Completed on 5 December 2026 with the §8.111–§8.112 verdicts (GSE313117 "
                   "stratified unusable named, stratum 72/7; PRINCE therapeutic validation: "
                   "primary criterion failed).")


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
if len(lines) - 1 != 30550:
    fail(f"lignes attendues 30550, lues {len(lines) - 1}")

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

idx116 = [k for k, l in enumerate(lines) if l.startswith("| 116 |")]
if len(idx116) != 1:
    fail("ligne 116 du §7 introuvable")
lines[idx116[0] + 1:idx116[0] + 1] = ROWS_7
print("sections + lignes 117-118 inserees")

hits_comp = [k for k, l in enumerate(lines)
             if l.startswith("Completed on 5 December 2026 with the §8.106–§8.110 verdicts")]
if len(hits_comp) != 1:
    fail("ligne de completion introuvable")
lines.insert(hits_comp[0] + 1, COMPLETION_LINE)

hits_s6 = [k for k, l in enumerate(lines) if l.startswith("| 8/18 SOLID at 200 nulls")]
if len(hits_s6) != 1:
    fail("ligne §6 solides introuvable")
lines[hits_s6[0]] = ("| 8/18 SOLID at 200 nulls (7/17 PDAC pairs + HP35) | 18 pairs × 200 "
                     "nulls, frozen rule §8.93 §4; stratified null §8.106: 5/6 testable "
                     "survive, ICGC FRAGILE-stratified, GSE313117 unusable stratified "
                     "(§8.111) | Therapeutic validation done and failed (§8.112); a free "
                     "organoid dataset n ≥ 40 with measured AUC |")

hits_audit = [k for k, l in enumerate(lines)
              if l.startswith("- **External audit corrections")]
if len(hits_audit) != 1:
    fail("puce corrections audit introuvable")
NEW_S7 = [
    "- **§8.111 — GSE313117 stratified: UNUSABLE, named** (5 Dec. 2026).",
    "  PurIST clinical file retrieved and matched 79/79, but same-arm",
    "  stratum Classical 72 / Basal-like 7, below the frozen minimum of 10:",
    "  0 runs, seeds intact, stratified count unchanged 5/6 tested.",
    "- **§8.112 — Therapeutic validation: primary criterion FAILED**",
    "  (5 Dec. 2026). PRINCE, 74 patients, protocol frozen before responses:",
    "  the pipeline threshold does not separate the measured response",
    "  (Δp = −0.0131, p_perm = 1.000); companion structure SOLID (maxsep",
    "  0.7134). No usable free public organoid dataset among 16 verified",
    "  candidates.",
]
lines[hits_audit[0]:hits_audit[0]] = NEW_S7

replace_block(lines, "- **Named gaps**:", "- **Kaggle**:",
              ["- **Named gaps**: GSE313117 at the stratified null (stratum 72/7",
               "  below the frozen minimum; variants = new protocol + explicit go);",
               "  an independent organoid dataset ≥ 40 lines with processed",
               "  expression + gemcitabine AUC in a free repository (the ideal ex",
               "  vivo test, §8.112); alignment of the three copies of",
               "  `build_pdf.py` (divergence named in §8.100)."],
              "puce named gaps")

replace_block(lines, "5. Stratified nulls as secondary nulls.", "*End of the executive summary",
              ["5. Stratified nulls as secondary nulls. — Done on 4–5 Dec. 2026",
               "   (§8.106: 5/6 SOLID-stratified, ICGC FRAGILE-stratified);",
               "   GSE313117 stratified attempted on 5 Dec. 2026: unusable named,",
               "   stratum 72/7 below the frozen minimum (§8.111) — variants awaiting",
               "   an explicit go.",
               "6. Pre-registered validation on a measured therapeutic variable. —",
               "   Done on 5 Dec. 2026 on PRINCE (§8.112): primary criterion",
               "   failed, the threshold does not separate the measured response.",
               "   The ideal ex vivo test awaits a free organoid dataset n ≥ 40.",
               "",
               "---",
               ""],
              "§8 next steps")

hits_foot = [k for k, l in enumerate(lines) if "(§8.1–§8.110), `PROVENANCE_*.md`" in l]
if len(hits_foot) != 1:
    fail("pied de resume introuvable")
lines[hits_foot[0]] = lines[hits_foot[0]].replace("(§8.1–§8.110)", "(§8.1–§8.112)")

n_final = len(lines) - 1
hits_head = [k for k, l in enumerate(lines)
             if l.startswith("White book: `livre-blanc-pdac-v6.md`,")]
if len(hits_head) != 1:
    fail("ligne d'en-tete introuvable")
old_head = lines[hits_head[0]]
if "30,546 lines (§8.110 version, 5 December 2026)" not in old_head:
    fail("format en-tete inattendu")
n_str = f"{n_final:,}"
lines[hits_head[0]] = old_head.replace(
    "30,546 lines (§8.110 version, 5 December 2026)",
    f"{n_str} lines (§8.112 version, 5 December 2026)")
print(f"en-tete -> {n_str} lines (§8.112 version)")

text2 = "\n".join(lines)
checks = {
    "completion": (text2.count(COMPLETION_LINE), 1),
    "titres doubles": (len(re.findall(r"^### 8\.8\.", text2, flags=re.M)), 0),
}
for num, _, _, _ in SECTIONS:
    checks[f"titre §{num}"] = (len(re.findall(rf"^### {re.escape(num)} ", text2, flags=re.M)), 1)
    checks[f"marqueur §{num}"] = (text2.count(f"— End of §{num}. —"), 1)
for row in (117, 118):
    checks[f"ligne {row}"] = (len(re.findall(rf"^\| {row} \|", text2, flags=re.M)), 1)
bad = {k: v for k, v in checks.items() if v[0] != v[1]}
print("verifications :", checks)
if bad:
    fail(f"verification echouee : {bad}")

BACKUP.write_text(white, encoding="utf-8")
W.write_text(text2, encoding="utf-8")
print("livre blanc EN fusionne :", len(lines) - 1, "lignes, SHA", sha256(W))
print("FUSION EN §8.111-§8.112 TERMINEE")
