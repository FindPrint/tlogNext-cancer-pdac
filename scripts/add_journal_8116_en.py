#!/usr/bin/env python3
"""Merge journal entry §8.115-§8.116 EN (after PDFs). Before: 32761 lines SHA 9feb14d1."""
import hashlib
LB = "/home/hatch/workspace/goals/pdac-pseudo-time-validation-tlog28-cancer-project/files/livre-blanc-pdac-v6-en.md"
ENTRY = (
    "- **5 Dec. 2026: 19th PAIR GSE181273 FRAGILE AT 200 NULLS (§8.115); "
    "MTAP CONSOLIDATION SOLID ON S_sep AT 200 NULLS (§8.116) — FRENCH PDF 1883 "
    "PAGES, ENGLISH PDF 694 PAGES.** Verdicts as analysis, never as prediction. "
    "(§8.115, Zackary's go 5 Dec. 16:46 “Do all of this”, cohort choice and "
    "protocol frozen before any run, `PROTOCOL_8115_gse181273.md` SHA `1e51ff27…`, "
    "unconditional consolidation): 61 stage I/II FFPE tumours (Fudan), FRAGILE gate "
    "at 10 nulls then 180 GitHub runs (run 47577715456, 18/18 jobs) + local anchor "
    "10/10, extraction and independent verification at gap 0: **FRAGILE** — real "
    "maxsep 0.3932 > p95 of the 200 nulls 0.3434, rank 201/201, but 183/200 = "
    "91.5% below the 0.07 floor, below the required 95%; MC 6/200 nulls ≥ real, "
    "reported, does not decide. Register: **8 SOLID / 19 pairs judged at 200 nulls** "
    "(7 PDAC + HP35), executive summary corrected at the merge. (§8.116, same go, "
    "frozen protocol `PROTOCOL_8116_mtap_200nuls.md` SHA `5c99cfff…`): pool of 13 "
    "existing nulls §8.46/§8.50 + 187 fresh seeds 11801–11987 (180 GitHub run "
    "47573928254, 18/18 jobs, + local anchor 7/7), frozen register reading outside "
    "the register: **SOLID on S_sep** — real 0.3378 > p95 0.2663, 191/200 = 95.5% "
    "below the floor, rank 201/201; secondary maxsep also SOLID at the exact "
    "190/200 threshold; MC 55/200 does not separate. Sections: "
    "`section_8.115_gse181273.md` (608 lines, SHA `7515c6f0…`), "
    "`section_8.116_mtap_200nuls.md` (594 lines, SHA `3f5ccd4c…`); provenances "
    "`PROVENANCE_8115.md` (SHA `670867a0…`) and `PROVENANCE_8116.md` (SHA "
    "`0120c447…`). EN translation wave 14 (14a §8.115, 14b §8.116), verified 0 "
    "difference numbers + SHA (`verify_wave_11.py`). Merges: FR `fuse_8116.py` — "
    "white book 33,854 lines, SHA `06f15e82…`; EN `fuse_8116_en.py` — 32,761 "
    "lines, SHA `9feb14d1…`; global check 767 full SHAs on each side, gap 0, 114 "
    "§8.x titles, 54 images. **French PDF** (`.src/` chain, WeasyPrint 70.0, "
    "systemd unit `pdf-build-8116`, END 18:37:39 Montreal time, 5 Dec., EXIT 0): "
    "**1883 A4 pages, 51249067 bytes, SHA-256 "
    "`27f437662273193e8098363199340db701a040ef344b5433510d957297653008`**; cover "
    "§8.1–§8.116, “183/200” ×11, “191/200” ×19 (verified by reading the PDF on "
    "5 Dec. 2026). **English PDF** (`.src/build_pdf_en.py` chain, no appendix, unit "
    "`pdf-build-en-8116`, END 18:40:55 Montreal time, 5 Dec., EXIT 0): **694 A4 "
    "pages, 38276811 bytes, SHA-256 "
    "`d794bfea64e4da344368f6adac47279d818be19376b18e9787152124c49509a8`**; cover "
    "§8.1–§8.116, “183/200” ×6, “191/200” ×12. Repositories `tlogNext-pdac-phase2` "
    "(another AI), `universal-log-research` and Kaggle never touched; the "
    "superseded §8.114 PDFs are not published. No remedy demonstrated. GitHub push "
    "to come (remote head `693eb3b4`, MANIFEST 1,908 entries + debt of 2 workflows "
    "and §8.115 fluxes to regularise); Release `v6.2-8.116` (FR PDF + EN PDF + "
    "TCGA tarball) to create. Note: this entry was added AFTER the PDF "
    "regeneration, as in previous publications — the PDFs do not contain it yet, "
    "it will be in the next publication's PDF."
)

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def main():
    lines = open(LB, encoding="utf-8").read().split("\n")
    assert len(lines) - 1 == 32761, len(lines) - 1
    assert sha256(LB).startswith("9feb14d1"), sha256(LB)[:16]
    idx_push = next(i for i, l in enumerate(lines)
                    if "GITHUB PUSH tlogNext-cancer-pdac — head `af212eae`" in l
                    or "head `af212eae`" in l)
    idx_close = next(i for i in range(idx_push + 1, len(lines))
                     if lines[i].startswith("*End of the initial version of the white book"))
    assert idx_close == idx_push + 2, (idx_push, idx_close)
    new_lines = lines[:idx_close] + [ENTRY, ""] + lines[idx_close:]
    open(LB, "w", encoding="utf-8").write("\n".join(new_lines))
    print(f"after merge journal: {len(new_lines) - 1} lines, SHA {sha256(LB)}")

if __name__ == "__main__":
    main()
