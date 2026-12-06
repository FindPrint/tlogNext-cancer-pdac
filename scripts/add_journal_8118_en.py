#!/usr/bin/env python3
"""Journal de fusion §8.117-§8.118 EN (apres PDF)."""
import hashlib
LB = "/home/hatch/workspace/goals/pdac-pseudo-time-validation-tlog28-cancer-project/files/livre-blanc-pdac-v6-en.md"
ENTRY = "- **5 Dec. 2026: 20th PAIR GSE205154 NO AT 200 NULLS (§8.117); SYNTHESIS OF THE 19 PAIRS, NO STRONG NON-CIRCULAR PATTERN, H0 NOT REJECTED (§8.118) — FRENCH PDF 1927 PAGES, ENGLISH PDF 710 PAGES.** Analysis verdicts, never predictions. (§8.117, Zackary's go 5 Dec. 18:57 “Fait tout cela”, fallback named in §8.115, frozen protocol `PROTOCOL_8117_gse205154.md` SHA `5d8ac6b3…`, unconditional consolidation): 218 primary FFPE tumours, xGEN exome capture (OHSU/Tempus), NO gate at 10 nulls then 180 GitHub runs (run 47589756373, 18/18 jobs) + local anchor 10/10, extraction and independent verification gap 0: **NO** — real maxsep 0.2123, null median 0.1656, p95 0.2187, rank 189/201, 39/200 = 19.5% under the 0.07 floor; MC 34/200 nulls ≥ real, reported, does not decide. Register: **8 SOLID / 20 pairs judged at 200 nulls** (7 PDAC + HP35), executive summary corrected at merge. (§8.118, same go, frozen protocol `PROTOCOL_8118_synthese_19paires.md` SHA `2e897890…` before any association, no new run, 24 permutation tests): apart from the real−median null gap, which separates perfectly but is nearly tautological (ρ = +0.941), no strong non-circular pattern distinguishes SOLID / FRAGILE / NO; sample size weakly (p = 0.032, non-monotone), Δρ not at all on the 10 measured pairs; H0 not rejected. Sections: `section_8.117_gse205154.md` (645 lines, SHA `5961dae5…`), `section_8.118_synthese_19paires.md` (197 lines, SHA `c0aeeda9…`); provenance `PROVENANCE_8117.md` (SHA `2bc3baca…`) and `PROVENANCE_8118.md` (SHA `4f52f62a…`). EN translation wave 15 (15a §8.117: 1807 numbers, 16 full SHAs, 7 truncated; 15b §8.118: 650 numbers, 4 full SHAs), verified 0 difference (`verify_wave_11.py`). Merges: FR `fuse_8118.py` — white book 34,717 lines, SHA `e749dbc5…`; EN `fuse_8118_en.py` — 33,624 lines, SHA `3f4d9c61…`; global check 789 full SHAs on each side, gap 0, 116 §8.x titles, 54 images. **French PDF** (`.src/` chain, WeasyPrint, systemd unit `pdf-build-8118`, END 20:59 Montreal time, 5 Dec., EXIT 0): **1927 A4 pages, 51467997 bytes, SHA-256 `367dedded0d24b17e6f152c8544fc30af771ec7d6dac9c9b10ce9f2d3406f07f`**; cover §8.1–§8.118, “39/200” ×12, “8 SOLIDES / 20” ×17 (verified by reading the PDF on 5 Dec. 2026). **English PDF** (`.src/build_pdf_en.py` chain, no appendix, unit `pdf-build-en-8118`, END 21:02 Montreal time, 5 Dec., EXIT 0): **710 A4 pages, 38388621 bytes, SHA-256 `bd74445dc594bbf2d90c27840e65c4844bbbc49dbf3a707665f5652b4b6b55c6`**; cover §8.1–§8.118, “39/200” ×6, “8 SOLID / 20” ×7. Repositories `tlogNext-pdac-phase2` (another AI), `universal-log-research` and Kaggle never touched; superseded §8.116 PDFs are not published. No remedy demonstrated. GitHub push to come (remote head `1fa450f9`, MANIFEST 1,934 entries + §8.117 fluxes and workflow debt to regularise); Release `v6.2-8.118` (FR PDF + EN PDF + TCGA tarball) to create. Note: this entry was added AFTER the PDF regeneration, as in previous publications — the PDFs do not contain it yet; it will be in the next publication's PDF."
def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()
def main():
    lines = open(LB, encoding="utf-8").read().split("\n")
    assert len(lines) - 1 == 33624, len(lines) - 1
    assert sha256(LB).startswith("3f4d9c61"), sha256(LB)[:16]
    idx_push = next(i for i, l in enumerate(lines) if "GITHUB PUSH tlogNext-cancer-pdac — head `446783ef`" in l)
    idx_close = next(i for i in range(idx_push + 1, len(lines)) if lines[i].startswith("*End of the initial version of the white book"))
    assert idx_close == idx_push + 2, (idx_push, idx_close)
    new_lines = lines[:idx_close] + [ENTRY, ""] + lines[idx_close:]
    open(LB, "w", encoding="utf-8").write("\n".join(new_lines))
    print("apres journal fusion : {} lignes, SHA {}".format(len(new_lines) - 1, sha256(LB)))
if __name__ == "__main__":
    main()
