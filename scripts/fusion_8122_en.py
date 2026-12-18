#!/usr/bin/env python3
"""EN merge §8.122 into the PDAC white book. Idempotent: refuses if already merged."""
import glob, hashlib, shutil, sys
from pathlib import Path
from collections import Counter

WB = Path("/home/hatch/workspace/goals/pdac-pseudo-time-validation-tlog28-cancer-project/files/livre-blanc-pdac-v6-en.md")
TRAD = Path("/home/hatch/workspace/runs/pdac-v6/ameliorations_20261128/traduction")

parts = sorted(glob.glob(str(TRAD / "vague_17*_en.md")))
if not parts:
    sys.exit("Aucun fichier vague_17*_en.md — traduction pas encore livrée.")
sec = "\n".join(Path(p).read_text(encoding="utf-8").rstrip("\n") for p in parts) + "\n"
print("parties vague 17 :", [Path(p).name for p in parts])

text = WB.read_text(encoding="utf-8")
if "### 8.122" in text:
    sys.exit("DÉJÀ FUSIONNÉ : ### 8.122 présent, arrêt.")
assert text.count("\n### 8.5 Synthesis of the 4 versions") == 1
assert "| 128 |" not in text

bak = WB.with_suffix(".md.bak-avant-8122")
shutil.copy2(WB, bak)
print("sauvegarde :", bak, "SHA", hashlib.sha256(bak.read_bytes()).hexdigest()[:12])

# 1. §7 row 128 after row 127
row128 = ("| 128 | 17 Dec. 2026 | **Control rotation on the FRAGILE pairs "
"GSE181273 and GSE184585 (§8.122)** (go 16 Dec. 18:11; frozen protocol SHA `89115c2d…` "
"before any construction; 24 rotations = 12 fluxes × 2 pairs, each flux control in "
"turn, never analysed; 4,824 runs = 24 real + 4,800 fresh nulls seeds 13001–17800; "
"equivalence gate passed twice, GitHub matrix split 156+156 after the 256 limit "
"refusal, deviation named): **6 SOLID / 9 FRAGILE / 9 NO** over 24 rotations — "
"GSE184585 holds under almost every control (5 SOLID, 6 FRAGILE, MUC16 the only NO; "
"under CLDN18, 200/200 nulls below the floor, real 0.4725); GSE181273 depends on the "
"control (1 SOLID CLDN18 197/200, 3 FRAGILE, 8 NO; under PGC the real falls below the "
"null median, rank 38/201); CLDN18 the only control SOLID on both pairs; extraction "
"of 4,824 scores verified gap 0. Ordinary register unchanged by construction: "
"**8 SOLID / 20 pairs**. Detail in §8.122. |")
lines = text.split("\n")
i127 = next(i for i, l in enumerate(lines) if l.startswith("| 127 |"))
lines.insert(i127 + 1, row128)
text = "\n".join(lines)

# 2. Executive summary completion line
anchor_comp = "Completed on 14 December 2026 with the §8.119–§8.121 verdicts"
assert text.count(anchor_comp) == 1
comp = ("\nCompleted on 17 December 2026 with the §8.122 verdict (control rotation on "
"the two FRAGILE pairs: 6 SOLID / 9 FRAGILE / 9 NO over 24 rotations; GSE184585 "
"holds under almost every control, GSE181273 depends on the control; CLDN18 the only "
"control SOLID on both pairs; ordinary register unchanged 8/20).")
i = text.index(anchor_comp)
j = text.index("\n", text.index("9 days).", i))
text = text[:j] + comp + text[j:]

# 3. Levels of proof: rotation reading appended (counts unchanged)
anchor_np = "synthesis of the 19 pairs (§8.118): no strong non-circular pattern, H0 not rejected."
assert text.count(anchor_np) == 1
text = text.replace(anchor_np, anchor_np[:-1] +
"; control rotation on the FRAGILE pairs (§8.122): GSE184585 survives the change of "
"lens (5 SOLID, 6 FRAGILE, 1 NO over 12 rotations), GSE181273 is carried by a subset "
"of controls (1 SOLID, 3 FRAGILE, 8 NO), CLDN18 the only control SOLID on both "
"pairs — register unchanged 8/20.")

# 4. Evidence table cell 8/20 augmented
anchor_tab = "synthesis §8.118: no strong non-circular pattern |"
assert text.count(anchor_tab) == 1
text = text.replace(anchor_tab,
"synthesis §8.118: no strong non-circular pattern; control rotation (§8.122): "
"6 SOLID / 9 FRAGILE / 9 NO over 24 rotations of the two FRAGILE pairs, CLDN18 the "
"only control SOLID on both pairs |")

# 5. Full-matrix line: §8.122 mention
anchor_mat = "real-vs-null histograms of the 17 pairs: §8.108."
assert text.count(anchor_mat) == 1
text = text.replace(anchor_mat, anchor_mat +
" Control rotations on the FRAGILE pairs: §8.122.")

# 6. Insert the translated section before ### 8.5, with end marker
sec_body = sec.rstrip("\n") + "\n\n— End of §8.122. —\n\n"
i85 = text.index("\n### 8.5 Synthesis of the 4 versions") + 1
text = text[:i85] + sec_body + text[i85:]

# 7. Line count / version in the summary (same line: no shift)
n_lines = text.count("\n") + (0 if text.endswith("\n") else 1)
old_ver = "35,001 lines (§8.121 version, 14 December 2026)"
assert text.count(old_ver) == 1, "version line not found"
new_ver = f"{n_lines:,} lines (§8.122 version, 17 December 2026)"
text = text.replace(old_ver, new_ver)

assert text.count("### 8.122") == 1
assert text.count("\n### 8.5 Synthesis of the 4 versions") == 1
assert text.count("| 128 |") == 1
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
