#!/usr/bin/env python3
"""EN merge §8.123 into the PDAC white book. Idempotent: refuses if already merged.
Adaptation of fusion_8122_en.py, identical mechanics."""
import glob, hashlib, shutil, sys
from pathlib import Path
from collections import Counter

WB = Path("/home/hatch/workspace/goals/pdac-pseudo-time-validation-tlog28-cancer-project/files/livre-blanc-pdac-v6-en.md")
TRAD = Path("/home/hatch/workspace/runs/pdac-v6/ameliorations_20261128/traduction")

parts = sorted(glob.glob(str(TRAD / "vague_18*_en.md")))
if not parts:
    sys.exit("Aucun fichier vague_18*_en.md — traduction pas encore livrée.")
sec = "\n".join(Path(p).read_text(encoding="utf-8").rstrip("\n") for p in parts) + "\n"
print("parties vague 18 :", [Path(p).name for p in parts])

text = WB.read_text(encoding="utf-8")
if "### 8.123" in text:
    sys.exit("DÉJÀ FUSIONNÉ : ### 8.123 présent, arrêt.")
assert text.count("\n### 8.5 Synthesis of the 4 versions") == 1
assert "| 129 |" not in text
assert text.count("— End of §8.122. —") == 1

bak = WB.with_suffix(".md.bak-avant-8123")
shutil.copy2(WB, bak)
print("sauvegarde :", bak, "SHA", hashlib.sha256(bak.read_bytes()).hexdigest()[:12])

# 1. §7 row 129 after row 128
row129 = ("| 129 | 18 Dec. 2026 | **CLDN18 as control on the SOLID pairs, with REG4 "
"couple arm (§8.123)** (go 18 Dec. 06:19; frozen protocol SHA `5da63501…` before any "
"construction; 12 rotations = 5 independent cohorts × 2 controls (CLDN18, REG4) + 2 "
"non-independent TCGA secondary arms, control never analyzed, CLDN18 joined by sample "
"barcode to the secondary arms after an alignment audit; 2,412 runs = 12 real + 2,400 "
"fresh nulls seeds 18001–20400; GitHub run 50285632563, equivalence gate passed, "
"157/157 jobs): **11 SOLID / 1 FRAGILE / 0 NO** — CLDN18 SOLID on the 5 independent "
"cohorts (200/200 nulls below the floor and rank 201/201 everywhere, reals "
"0.4957–0.8955): CLDN18 carries the structure in general, the (KRAS, CLDN18) couple "
"becomes a pair of reference orders; paired REG4 SOLID 5/5 (0.5125–0.8174); secondary "
"arm: IMMUNE SOLID (0.5686), PARP FRAGILE (0.2779, 156/200 below the floor, rank "
"196/201); MC discordances named (r10, r11); extraction of 2,412 scores verified gap 0. "
"Ordinary register unchanged by construction: **8 SOLID / 20 pairs**. Detail in §8.123. |")
lines = text.split("\n")
i128 = next(i for i, l in enumerate(lines) if l.startswith("| 128 |"))
lines.insert(i128 + 1, row129)
text = "\n".join(lines)

# 2. Executive summary completion line §8.123 after the §8.122 line
anchor_comp = "Completed on 17 December 2026 with the §8.122 verdict"
assert text.count(anchor_comp) == 1
comp = ("\nCompleted on 18 December 2026 with the §8.123 verdict (CLDN18 as control on "
"the SOLID pairs, REG4 couple arm: 11 SOLID / 1 FRAGILE / 0 NO over 12 rotations; "
"CLDN18 SOLID on the 5 independent cohorts, paired REG4 SOLID 5/5, PARP FRAGILE; "
"CLDN18 carries the structure in general; ordinary register unchanged 8/20).")
i = text.index(anchor_comp)
j = text.index("\n", i)
text = text[:j] + comp + text[j:]

# 3. Levels of proof: §8.123 reading appended (counts unchanged)
anchor_np = "CLDN18 the only control SOLID on both pairs — register unchanged 8/20."
assert text.count(anchor_np) == 1
text = text.replace(anchor_np, anchor_np[:-1] +
"; CLDN18 as control on the SOLID pairs (§8.123): SOLID on the 5 independent cohorts "
"(200/200 nulls below the floor, rank 201/201 everywhere), paired REG4 SOLID 5/5, "
"secondary arm IMMUNE SOLID and PARP FRAGILE (156/200) — CLDN18 carries the structure "
"in general, the (KRAS, CLDN18) couple is a pair of reference orders, register "
"unchanged 8/20.")

# 4. Evidence table cell 8/20 augmented
anchor_tab = "CLDN18 the only control SOLID on both pairs |"
assert text.count(anchor_tab) == 1
text = text.replace(anchor_tab,
"CLDN18 the only control SOLID on both pairs; CLDN18 on the SOLID pairs (§8.123): "
"11 SOLID / 1 FRAGILE / 0 NO over 12 rotations, CLDN18 and REG4 SOLID on the 5 "
"independent cohorts, PARP FRAGILE |")

# 5. Full-matrix line: §8.123 mention
anchor_mat = "Control rotations on the FRAGILE pairs: §8.122."
assert text.count(anchor_mat) == 1
text = text.replace(anchor_mat, anchor_mat +
" CLDN18 as control on the SOLID pairs, REG4 couple arm: §8.123.")

# 6. Insert the translated section before ### 8.5, with end marker
sec_body = sec.rstrip("\n") + "\n\n— End of §8.123. —\n\n"
i85 = text.index("\n### 8.5 Synthesis of the 4 versions") + 1
text = text[:i85] + sec_body + text[i85:]

# 7. Line count / version in the summary (same line: no shift)
n_lines = text.count("\n") + (0 if text.endswith("\n") else 1)
old_ver = "35,944 lines (§8.122 version, 17 December 2026)"
assert text.count(old_ver) == 1, "version line not found"
new_ver = f"{n_lines:,} lines (§8.123 version, 18 December 2026)"
text = text.replace(old_ver, new_ver)

assert text.count("### 8.123") == 1
assert text.count("\n### 8.5 Synthesis of the 4 versions") == 1
assert text.count("| 129 |") == 1
assert text.count("— End of §8.123. —") == 1
assert text.count("— End of §8.122. —") == 1
heads = [l for l in text.split("\n") if l.startswith("### 8.")]
dups = [h for h, c in Counter(heads).items() if c > 1]
assert not dups, f"doubled headings: {dups}"

WB.write_text(text, encoding="utf-8")
data = WB.read_bytes()
print("lignes finales :", data.decode('utf-8').count('\n'))
print("SHA-256 :", hashlib.sha256(data).hexdigest())
print("en-têtes ### 8.x :", len(heads), "| doublons : 0")
print("FUSION EN OK")
