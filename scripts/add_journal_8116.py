#!/usr/bin/env python3
"""Journal de fusion §8.115-§8.116 FR (apres PDF). Avant : 33854 lignes SHA 06f15e82."""
import hashlib
LB = "/home/hatch/workspace/goals/pdac-pseudo-time-validation-tlog28-cancer-project/files/livre-blanc-pdac-v6.md"
ENTRY = (
    "- **5 déc. 2026 : 19e PAIRE GSE181273 FRAGILE À 200 NULS (§8.115) ; "
    "CONSOLIDATION MTAP SOLIDE SUR S_sep À 200 NULS (§8.116) — PDF FRANÇAIS 1883 "
    "PAGES, PDF ANGLAIS 694 PAGES.** Verdicts en analyse, jamais en prédiction. "
    "(§8.115, go de Zackary 5 déc. 16h46 « Fait tout cela », choix de cohorte et "
    "protocole gelés avant tout run, `PROTOCOL_8115_gse181273.md` SHA `1e51ff27…`, "
    "consolidation inconditionnelle) : 61 tumeurs FFPE stade I/II (Fudan), porte "
    "FRAGILE à 10 nuls puis 180 runs GitHub (run 47577715456, 18/18 jobs) + ancre "
    "locale 10/10, extraction et vérification indépendante à écart 0 : **FRAGILE** "
    "— réel maxsep 0,3932 > p95 des 200 nuls 0,3434, rang 201/201, mais 183/200 = "
    "91,5 % sous le plancher 0,07, sous les 95 % exigés ; MC 6/200 nuls ≥ réel, "
    "rapporté, ne décide pas. Registre : **8 SOLIDES / 19 paires jugées à 200 nuls** "
    "(7 PDAC + HP35), résumé exécutif corrigé à la fusion. (§8.116, même go, "
    "protocole gelé `PROTOCOL_8116_mtap_200nuls.md` SHA `5c99cfff…`) : pool 13 nuls "
    "existants §8.46/§8.50 + 187 frais graines 11801–11987 (180 GitHub run "
    "47573928254, 18/18 jobs, + ancre locale 7/7), lecture registre gelée hors "
    "registre : **SOLIDE sur S_sep** — réel 0,3378 > p95 0,2663, 191/200 = 95,5 % "
    "sous le plancher, rang 201/201 ; maxsep secondaire SOLIDE aussi au seuil exact "
    "190/200 ; MC 55/200 ne sépare pas. Sections : `section_8.115_gse181273.md` "
    "(608 lignes, SHA `7515c6f0…`), `section_8.116_mtap_200nuls.md` (594 lignes, "
    "SHA `3f5ccd4c…`) ; provenances `PROVENANCE_8115.md` (SHA `670867a0…`) et "
    "`PROVENANCE_8116.md` (SHA `0120c447…`). Traduction EN vague 14 (14a §8.115, "
    "14b §8.116), vérifiée 0 différence nombres + SHA (`verify_wave_11.py`). "
    "Fusions : FR `fuse_8116.py` — livre blanc 33 854 lignes, SHA `06f15e82…` ; EN "
    "`fuse_8116_en.py` — 32 761 lignes, SHA `9feb14d1…` ; contrôle global 767 SHA "
    "complets de chaque côté, écart 0, 114 titres §8.x, 54 images. **PDF français** "
    "(chaîne `.src/`, WeasyPrint 70.0, unité systemd `pdf-build-8116`, FIN 18h37:39 "
    "heure de Montréal, 5 déc., EXIT 0) : **1883 pages A4, 51249067 octets, SHA-256 "
    "`27f437662273193e8098363199340db701a040ef344b5433510d957297653008`** ; couverture "
    "§8.1–§8.116, « 183/200 » ×11, « 191/200 » ×19 (vérifiés par lecture du PDF le "
    "5 déc. 2026). **PDF anglais** (chaîne `.src/build_pdf_en.py`, sans annexe, unité "
    "`pdf-build-en-8116`, FIN 18h40:55 heure de Montréal, 5 déc., EXIT 0) : **694 "
    "pages A4, 38276811 octets, SHA-256 "
    "`d794bfea64e4da344368f6adac47279d818be19376b18e9787152124c49509a8`** ; couverture "
    "§8.1–§8.116, « 183/200 » ×6, « 191/200 » ×12. Dépôts `tlogNext-pdac-phase2` "
    "(autre IA), `universal-log-research` et Kaggle jamais touchés ; les PDF "
    "supersédés §8.114 ne sont pas publiés. Aucun remède démontré. Poussée GitHub à "
    "venir (tête distante `693eb3b4`, MANIFEST 1 908 entrées + dette 2 workflows et "
    "flux §8.115 à régulariser) ; Release `v6.2-8.116` (PDF FR + PDF EN + tarball "
    "TCGA) à créer. Note : cette entrée a été ajoutée APRÈS la régénération des PDF, "
    "comme aux publications précédentes — les PDF ne la contiennent pas encore, elle "
    "sera dans le PDF de la prochaine publication."
)

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def main():
    lines = open(LB, encoding="utf-8").read().split("\n")
    assert len(lines) - 1 == 33854, len(lines) - 1
    assert sha256(LB).startswith("06f15e82"), sha256(LB)[:16]
    idx_push = next(i for i, l in enumerate(lines)
                    if "POUSSÉE GITHUB tlogNext-cancer-pdac — tête `af212eae`" in l)
    idx_close = next(i for i in range(idx_push + 1, len(lines))
                     if lines[i].startswith("*Fin de la version initiale du livre blanc"))
    assert idx_close == idx_push + 2, (idx_push, idx_close)
    new_lines = lines[:idx_close] + [ENTRY, ""] + lines[idx_close:]
    open(LB, "w", encoding="utf-8").write("\n".join(new_lines))
    print(f"apres journal fusion : {len(new_lines) - 1} lignes, SHA {sha256(LB)}")

if __name__ == "__main__":
    main()
