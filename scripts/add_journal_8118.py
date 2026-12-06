#!/usr/bin/env python3
"""Journal de fusion §8.117-§8.118 FR (apres PDF)."""
import hashlib
LB = "/home/hatch/workspace/goals/pdac-pseudo-time-validation-tlog28-cancer-project/files/livre-blanc-pdac-v6.md"
ENTRY = "- **5 déc. 2026 : 20e PAIRE GSE205154 NON À 200 NULS (§8.117) ; SYNTHÈSE DES 19 PAIRES, AUCUN MOTIF NON CIRCULAIRE FORT, H0 NON REJETÉ (§8.118) — PDF FRANÇAIS 1927 PAGES, PDF ANGLAIS 710 PAGES.** Verdicts en analyse, jamais en prédiction. (§8.117, go de Zackary 5 déc. 18h57 « Fait tout cela », repli nommé §8.115, protocole gelé `PROTOCOL_8117_gse205154.md` SHA `5d8ac6b3…`, consolidation inconditionnelle) : 218 tumeurs primaires FFPE, capture d'exome xGEN (OHSU/Tempus), porte NON à 10 nuls puis 180 runs GitHub (run 47589756373, 18/18 jobs) + ancre locale 10/10, extraction et vérification indépendante à écart 0 : **NON** — réel maxsep 0,2123, médiane des nuls 0,1656, p95 0,2187, rang 189/201, 39/200 = 19,5 % sous le plancher 0,07 ; MC 34/200 nuls ≥ réel, rapporté, ne décide pas. Registre : **8 SOLIDES / 20 paires jugées à 200 nuls** (7 PDAC + HP35), résumé exécutif corrigé à la fusion. (§8.118, même go, protocole gelé `PROTOCOL_8118_synthese_19paires.md` SHA `2e897890…` avant toute association, aucun run nouveau, 24 tests de permutation) : hors l'écart réel−médiane des nuls, qui sépare parfaitement mais est presque tautologique (ρ = +0,941), aucun motif non circulaire fort ne distingue SOLIDE / FRAGILE / NON ; effectif faiblement (p = 0,032, non monotone), Δρ pas du tout sur les 10 paires mesurées ; H0 non rejeté. Sections : `section_8.117_gse205154.md` (645 lignes, SHA `5961dae5…`), `section_8.118_synthese_19paires.md` (197 lignes, SHA `c0aeeda9…`) ; provenances `PROVENANCE_8117.md` (SHA `2bc3baca…`) et `PROVENANCE_8118.md` (SHA `4f52f62a…`). Traduction EN vague 15 (15a §8.117 : 1807 nombres, 16 SHA complets, 7 tronqués ; 15b §8.118 : 650 nombres, 4 SHA complets), vérifiée 0 différence (`verify_wave_11.py`). Fusions : FR `fuse_8118.py` — livre blanc 34 717 lignes, SHA `e749dbc5…` ; EN `fuse_8118_en.py` — 33 624 lignes, SHA `3f4d9c61…` ; contrôle global 789 SHA complets de chaque côté, écart 0, 116 titres §8.x, 54 images. **PDF français** (chaîne `.src/`, WeasyPrint, unité systemd `pdf-build-8118`, FIN 20h59 heure de Montréal, 5 déc., EXIT 0) : **1927 pages A4, 51467997 octets, SHA-256 `367dedded0d24b17e6f152c8544fc30af771ec7d6dac9c9b10ce9f2d3406f07f`** ; couverture §8.1–§8.118, « 39/200 » ×12, « 8 SOLIDES / 20 » ×17 (vérifiés par lecture du PDF le 5 déc. 2026). **PDF anglais** (chaîne `.src/build_pdf_en.py`, sans annexe, unité `pdf-build-en-8118`, FIN 21h02 heure de Montréal, 5 déc., EXIT 0) : **710 pages A4, 38388621 octets, SHA-256 `bd74445dc594bbf2d90c27840e65c4844bbbc49dbf3a707665f5652b4b6b55c6`** ; couverture §8.1–§8.118, « 39/200 » ×6, « 8 SOLID / 20 » ×7. Dépôts `tlogNext-pdac-phase2` (autre IA), `universal-log-research` et Kaggle jamais touchés ; les PDF supersédés §8.116 ne sont pas publiés. Aucun remède démontré. Poussée GitHub à venir (tête distante `1fa450f9`, MANIFEST 1 934 entrées + dette flux et workflow §8.117 à régulariser) ; Release `v6.2-8.118` (PDF FR + PDF EN + tarball TCGA) à créer. Note : cette entrée a été ajoutée APRÈS la régénération des PDF, comme aux publications précédentes — les PDF ne la contiennent pas encore, elle sera dans le PDF de la prochaine publication."
def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()
def main():
    lines = open(LB, encoding="utf-8").read().split("\n")
    assert len(lines) - 1 == 34717, len(lines) - 1
    assert sha256(LB).startswith("e749dbc5"), sha256(LB)[:16]
    idx_push = next(i for i, l in enumerate(lines) if "POUSSÉE GITHUB tlogNext-cancer-pdac — tête `446783ef`" in l)
    idx_close = next(i for i in range(idx_push + 1, len(lines)) if lines[i].startswith("*Fin de la version initiale du livre blanc"))
    assert idx_close == idx_push + 2, (idx_push, idx_close)
    new_lines = lines[:idx_close] + [ENTRY, ""] + lines[idx_close:]
    open(LB, "w", encoding="utf-8").write("\n".join(new_lines))
    print("apres journal fusion : {} lignes, SHA {}".format(len(new_lines) - 1, sha256(LB)))
if __name__ == "__main__":
    main()
