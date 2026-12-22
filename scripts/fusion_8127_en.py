#!/usr/bin/env python3
"""Fusion EN §8.127 (vague 20) dans le livre blanc anglais
(21 déc. 2026, go Zackary 22h06). Même mécanique que la fusion FR :
section avant §8.5, marqueur « — End of §8.127. — », ligne §7 n°133,
ligne « Completed on… », clause des niveaux de preuve, compte de
lignes. Vague 20 vérifiée 0 différence (963 nombres, 1 SHA complet,
20 tronqués, 4 URL, 1 graine, 50 runs). Aucune entrée journal §10 en
attente : les 138 entrées FR sont déjà en EN (entrée post-publication
§8.126 comprise) ; le journal local entre dans les PDF de cette
publication via les fichiers locaux. Aucune nouvelle entrée ici."""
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

assert sha(WB) == "d3c91e63c1f36143a4c1a3367c6f052d5991c50e0d107bae6bf21e22b5eb1c90", "SHA livre blanc EN inattendu"
assert sha(f"{TR}/vague_20a_en.md") == "8d6675d5b01a959165899c2a5d1252319b3bb14a37037d083d5d43e0c32dfe0f"
shutil.copy(WB, WB + ".bak-avant-fusion-8127-20261221")

txt = open(WB, encoding="utf-8").read()
lines = txt.split("\n")
idx85 = next(i for i, l in enumerate(lines) if l.startswith("### 8.5 Synthesis of the 4 versions"))
assert lines[idx85 - 3].strip() == "— End of §8.126. —", lines[idx85 - 3]
assert lines[idx85 - 2].strip() == "" and lines[idx85 - 1].strip() == ""

s = open(f"{TR}/vague_20a_en.md", encoding="utf-8").read().rstrip("\n")
assert s.startswith("### 8.127"), s[:60]
block = s + "\n\n— End of §8.127. —\n"
txt = "\n".join(lines[:idx85 - 1] + block.split("\n") + lines[idx85 - 1:])

anchor132 = "Detail in §8.126. |"
assert txt.count(anchor132) == 1
row133 = ("\n| 133 | 21 Dec. 2026 | **CPTAC-3 under the CLDN18 and REG4 lenses (§8.127)** "
    "(Zackary's go \"Freeze and launch §8.127\", 21 Dec. 2026 19:02; frozen protocol SHA `763f7a83…` before any run; "
    "2 rotations on the 21st pair CPTAC-3 (161 cases), target PGC: r0 CLDN18 primary seeds 27001–27200, "
    "r1 REG4 couple seeds 27201–27400, 200 nulls per rotation, 402 runs; GitHub run 50932044059, 79/79 jobs "
    "(equivalence gate passed, blocks of 5), local anchor 12/12): **2 SOLID / 2** — r0 CLDN18 real 0.3225, "
    "null median 0.1818, p95 0.2348, 194/200 nulls below the floor (97.0%), rank 201/201; r1 REG4 real 0.3507, "
    "median 0.1760, p95 0.2244, 200/200 below the floor, rank 201/201; KRAS comparison reused (§8.126, no re-run): "
    "real 0.1832, rank 117/201, 0/200, NO; real−median gaps +0.006 (KRAS) → +0.141 (CLDN18) → +0.175 (REG4); "
    "late thresholds (86.75% and 87.95%); mucus block positive, MUC16 negative; CLDN18–REG4 correlated +0.57 "
    "(2 SOLIDs not independent, named); discordances named (secondary MC 16/200 and 9/200, r0 falsification not "
    "significant); extraction of 402 scores verified gap 0. Frozen reading applied word for word: the §8.126 NO "
    "was a property of the KRAS lens (descriptive); only one pair remains a robust NO under the three lenses, "
    "GDC_ORGANOID. Ordinary register unchanged by construction: **8 SOLID / 21 pairs judged**. Detail in §8.127. |")
txt = txt.replace(anchor132, anchor132 + row133, 1)

anchor_exec = "register 8 SOLID / 21 pairs judged).\n"
assert txt.count(anchor_exec) == 1, txt.count(anchor_exec)
txt = txt.replace(anchor_exec, anchor_exec +
    "Completed on 21 December 2026 with the §8.127 verdict (CPTAC-3 under the CLDN18 and REG4 lenses: 2 SOLID / 2, "
    "ranks 201/201 — the §8.126 NO under KRAS was a property of the KRAS lens, frozen descriptive reading; "
    "GDC_ORGANOID remains the only pair a robust NO under the three lenses; register unchanged 8 SOLID / 21 pairs judged).\n", 1)

# clause niveaux de preuve : vérifier l'ancre EN exacte avant remplacement
import sys
old_candidates = [
    "21st pair CPTAC-3 (§8.126): NO at 200 nulls (real 0.1832, rank 117/201, 0/200 below the floor) — register 8 SOLID / 21 pairs judged.",
]
old = old_candidates[0]
assert txt.count(old) == 1, txt.count(old)
txt = txt.replace(old, old[:-1] +
    "; CPTAC-3 under the CLDN18 and REG4 lenses (§8.127): 2 SOLID / 2 (reals 0.3225 and 0.3507, ranks 201/201, "
    "194/200 and 200/200 nulls below the floor) — the §8.126 NO was a property of the KRAS lens (frozen descriptive "
    "reading), GDC_ORGANOID the only pair a robust NO under the three lenses, register unchanged 8 SOLID / 21 pairs judged.", 1)

for _ in range(5):
    n = txt.count("\n") + 1
    txt2 = re.sub(r"White book: `livre-blanc-pdac-v6\.md`, [\d,]+ lines \(§8\.12[0-9] version, [^)]+\)",
                  f"White book: `livre-blanc-pdac-v6.md`, {n:,} lines (§8.127 version, 21 December 2026)", txt, count=1)
    if txt2 == txt:
        break
    txt = txt2

open(WB, "w", encoding="utf-8").write(txt)
print("lignes:", txt.count("\n") + 1)
print("SHA:", sha(WB))
