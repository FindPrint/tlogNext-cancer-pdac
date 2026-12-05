#!/usr/bin/env python3
"""Add the §8.113–§8.114 merge journal entry to the EN white book
(AFTER the PDFs, as in previous publications).

Insertion after the §8.111–§8.112 push entry (head 549b60e8), before the
closing line. White book before journal: 31,534 lines, SHA 81f528a0…
(after §8.113–§8.114 merge, verified 5 Dec. 2026).
"""
import hashlib

LB = "/home/hatch/workspace/goals/pdac-pseudo-time-validation-tlog28-cancer-project/files/livre-blanc-pdac-v6-en.md"

FR_PDF_PAGES = 1833
FR_PDF_BYTES = 50970201
FR_PDF_SHA = "05462abd15bfd9d6edeec81af3070729dd6702f1d92803d84660920517fb2b52"
FR_PDF_FIN = "16:30:08 Montreal time, 5 Dec."
EN_PDF_PAGES = 670
EN_PDF_BYTES = 38116440
EN_PDF_SHA = "45ccfba36321ed998cb97ae7eeb36473c691914c3c3fe35fc446809088108ece"
EN_PDF_FIN = "16:33:54 Montreal time, 5 Dec."
FR_COUNTS = "“197/200” ×11, “194/200” ×11, “rang 9/17 916” ×8"
EN_COUNTS = "“197/200” ×6, “194/200” ×6, “rank 9/17,916” ×6"

ENTRY = (
    "- **5 Dec. 2026: GSE313117 SOLID-STRATIFIED UNDER BOTH VARIANTS (§8.113); "
    "MTAP/PRMT5 AXIS IN DEPTH (§8.114) — FRENCH PDF " + str(FR_PDF_PAGES) +
    " PAGES, ENGLISH PDF " + str(EN_PDF_PAGES) + " PAGES.** Verdicts as analysis, never "
    "as prediction. (§8.113, Zackary's decision 5 Dec. 13:27 “Both variants”, protocol "
    "frozen 13:28 before any null and any run, `PROTOCOL_8113_gse313117_variantes.md` "
    "SHA `e59d6001…`): variant A stratum `PurIST_tempus` 57/22 assumed as external label "
    "(81.0% agreement with the flux arm, limit named), seeds 11201–11400; variant B stratum "
    "`PurIST_rnaseq` 72/7, minimum lowered to 7 on a documented builder copy "
    "(`build_null_8113_min7.py` SHA `681b6583…`, minimal diff, tests: rejection of a "
    "stratum of 6, byte-for-byte non-regression against the original on 57/22, the "
    "original still rejects 72/7), seeds 11401–11600; 400 nulls built, 380 GitHub runs "
    "(workflow `pipeline-nulls-lot-8113-variantes`, commit `37433b11`, run 47556301264, "
    "38/38 jobs) + local anchor 20/20 (machine restart 15:13, anchor relaunched 15:41, "
    "0 runs lost); extraction and independent verification at difference 0 on the 800 "
    "scores (difference 1.11×10⁻¹⁶ on p95 only, named): **variant A SOLID-stratified** "
    "(197/200 nulls below the 0.07 floor, rank 201/201, MC 25/200 nulls ≥ real) and "
    "**variant B SOLID-stratified** (194/200, rank 201/201, MC 27/200) — stratified count "
    "**6/7 under variant A and 6/7 under variant B**, reported as they fell; §8.106 "
    "history (5/6 tested) and §8.111 (unusable as held, stratum 72/7 below the frozen "
    "minimum) unchanged; executive summary corrected at the merge. (§8.114, Zackary's go "
    "5 Dec. 13:26 “Fait tout cela”, protocol frozen before execution "
    "`PROTOCOL_8114_mtap_prmt5.md` SHA `90353954…`): genome-wide CRISPR scan by MTAP "
    "status (held DepMap 24Q4, 17,916 genes, 294 deleted vs 884 intact) — pan-cancer "
    "**PRMT5 rank 9** (diff −0.186 Chronos, FDR 3.2×10⁻¹¹, tissue-adjusted −0.182), WDR77 "
    "rank 4, frozen “top hit” criterion met, scan head = 9p21 locus named; pancreas "
    "alone: **0 genes at FDR < 0.05**, PRMT5 rank 80, power n = 47 named; MTAP deletion "
    "and shorter TCGA survival (177 tumors, medians 15.9 vs 22.5 months, log-rank "
    "p = 0.025, age+stage-adjusted Cox HR 1.78 p = 0.015 — prognostic only, not "
    "predictive); PRMT5 inhibitors in screens still negative even pan-cancer (5 compounds "
    "named in advance, p from 0.19 to 0.93; vopimetostat absent from screens, named); "
    "vopimetostat watch unchanged at 5 Dec.: still no phase-3 NCT in indexed sources "
    "(ClinicalTrials.gov reCAPTCHA-blocked, limit named), no new data cut. Error caught "
    "and corrected, named: first survival pass, `os_months` read as strings, wrong "
    "medians, revealed by independent verification, recomputed in numeric types "
    "(`fix_8114_t2.py`), old values kept. Registry unchanged: 8 SOLID/18 pairs judged at "
    "200 nulls. Sections: `section_8.113_gse313117_variantes_stratifiees.md` (280 lines, "
    "SHA `92e9d286…` — end marker added at publication, the delivered section file carried "
    "none), `section_8.114_mtap_prmt5.md` (177 lines, SHA `94230729…`); provenances "
    "`PROVENANCE_8113.md` and `PROVENANCE_8114.md` (SHA `835bee45…`). EN translation wave "
    "13 (13a §8.113, 13b §8.114), verified 0 differences in numbers + SHAs "
    "(`verify_wave_11.py`; two ordinals “1re/1er” rendered “1st” to preserve the numbers). "
    "Merges: FR `fuse_8114.py` — white book 32,627 lines, SHA `04402b94…`; EN "
    "`fuse_8114_en.py` — 31,534 lines, SHA `81f528a0…`; global check 740 full SHAs on each "
    "side, difference 0, 112 §8.x headings, 54 images. **French PDF** (`.src/` chain, "
    "WeasyPrint 70.0, systemd unit `pdf-build-8114`, END " + FR_PDF_FIN + ", EXIT 0): **" +
    str(FR_PDF_PAGES) + " A4 pages, " + str(FR_PDF_BYTES) + " bytes, SHA-256 `" +
    FR_PDF_SHA + "`**; cover §8.1–§8.114, " + FR_COUNTS + " (verified by reading the PDF "
    "on 5 Dec. 2026). **English PDF** (`.src/build_pdf_en.py` chain, no appendix, unit "
    "`pdf-build-en-8114`, END " + EN_PDF_FIN + ", EXIT 0): **" + str(EN_PDF_PAGES) +
    " A4 pages, " + str(EN_PDF_BYTES) + " bytes, SHA-256 `" + EN_PDF_SHA + "`**; cover "
    "§8.1–§8.114, " + EN_COUNTS + ". Repositories `tlogNext-pdac-phase2` (another AI), "
    "`universal-log-research` and Kaggle never touched; superseded §8.112 PDFs not "
    "published. No remedy demonstrated. GitHub push to come (remote head `37433b11`, "
    "MANIFEST 1,878 entries + §8.113 workflow/strata/builder debt to settle); Release "
    "`v6.2-8.114` (FR PDF + EN PDF + TCGA tarball) to create. Note: this entry was added "
    "AFTER the PDF regeneration, as in previous publications — the PDFs do not contain it "
    "yet, it will be in the next publication's PDF."
)


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    lines = open(LB, encoding="utf-8").read().split("\n")
    assert len(lines) == 31535, len(lines)
    assert sha256(LB).startswith("81f528a0"), sha256(LB)[:16]
    idx_push = None
    for i, l in enumerate(lines):
        if "GITHUB PUSH tlogNext-cancer-pdac — head `549b60e8`" in l:
            idx_push = i
            break
    assert idx_push is not None, "§8.112 push anchor not found"
    idx_close = None
    for i in range(idx_push + 1, len(lines)):
        if lines[i].startswith("*End of the initial version of the white book"):
            idx_close = i
            break
    assert idx_close is not None, "closing line not found"
    assert idx_close == idx_push + 2, (idx_push, idx_close)
    new_lines = lines[:idx_close] + [ENTRY, ""] + lines[idx_close:]
    assert new_lines[idx_close + 2].startswith("*End of the initial version")
    open(LB, "w", encoding="utf-8").write("\n".join(new_lines))
    print(f"EN white book after merge journal: {len(new_lines) - 1} lines, SHA {sha256(LB)}")


if __name__ == "__main__":
    main()
