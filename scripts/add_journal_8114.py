#!/usr/bin/env python3
"""Ajout de l'entrée de journal de fusion §8.113–§8.114 au livre blanc FR
(APRÈS les PDF, comme aux publications précédentes — les PDF ne la
contiennent pas encore, elle sera dans le PDF de la prochaine publication).

Insertion après l'entrée de poussée §8.111–§8.112 (tête 549b60e8),
avant la ligne de clôture. Livre blanc avant journal : 32 627 lignes,
SHA 04402b94… (après fusion §8.113–§8.114, vérifié 5 déc. 2026).
"""
import hashlib

LB = "/home/hatch/workspace/goals/pdac-pseudo-time-validation-tlog28-cancer-project/files/livre-blanc-pdac-v6.md"

FR_PDF_PAGES = 1833
FR_PDF_BYTES = 50970201
FR_PDF_SHA = "05462abd15bfd9d6edeec81af3070729dd6702f1d92803d84660920517fb2b52"
FR_PDF_FIN = "16h30:08 heure de Montréal, 5 déc."
EN_PDF_PAGES = 670
EN_PDF_BYTES = 38116440
EN_PDF_SHA = "45ccfba36321ed998cb97ae7eeb36473c691914c3c3fe35fc446809088108ece"
EN_PDF_FIN = "16h33:54 heure de Montréal, 5 déc."
FR_COUNTS = "« 197/200 » ×11, « 194/200 » ×11, « rang 9/17 916 » ×8"
EN_COUNTS = "« 197/200 » ×6, « 194/200 » ×6, « rank 9/17,916 » ×6"

ENTRY = (
    "- **5 déc. 2026 : GSE313117 SOLIDE-STRATIFIÉ SOUS LES DEUX VARIANTES (§8.113) ; "
    "AXE MTAP/PRMT5 EN PROFONDEUR (§8.114) — PDF FRANÇAIS " + str(FR_PDF_PAGES) +
    " PAGES, PDF ANGLAIS " + str(EN_PDF_PAGES) + " PAGES.** Verdicts en analyse, jamais "
    "en prédiction. (§8.113, décision de Zackary 5 déc. 13h27 « Les deux variantes », "
    "protocole gelé 13h28 avant tout nul et tout run, `PROTOCOL_8113_gse313117_variantes.md` "
    "SHA `e59d6001…`) : variante A strate `PurIST_tempus` 57/22 assumée comme étiquette "
    "externe (accord 81,0 % avec le bras des flux, limite nommée), graines 11201–11400 ; "
    "variante B strate `PurIST_rnaseq` 72/7, minimum abaissé à 7 sur copie documentée du "
    "builder (`build_null_8113_min7.py` SHA `681b6583…`, diff minimal, tests : rejet d'une "
    "strate de 6, non-régression octet à octet contre l'original sur 57/22, l'original "
    "rejette toujours 72/7), graines 11401–11600 ; 400 nuls construits, 380 runs GitHub "
    "(workflow `pipeline-nulls-lot-8113-variantes`, commit `37433b11`, run 47556301264, "
    "38/38 jobs) + ancre locale 20/20 (redémarrage machine 15h13, ancre relancée 15h41, "
    "0 run perdu) ; extraction et vérification indépendante à écart 0 sur les 800 scores "
    "(écart 1,11×10⁻¹⁶ sur p95 seulement, nommé) : **variante A SOLIDE-stratifié** "
    "(197/200 nuls sous le plancher 0,07, rang 201/201, MC 25/200 nuls ≥ réel) et "
    "**variante B SOLIDE-stratifié** (194/200, rang 201/201, MC 27/200) — compte stratifié "
    "**6/7 sous la variante A et 6/7 sous la variante B**, rapportés tels quels ; historique "
    "§8.106 (5/6 testées) et §8.111 (inutilisable en l'état tenu, strate 72/7 sous le "
    "minimum gelé) inchangés ; résumé exécutif corrigé à la fusion. (§8.114, go de Zackary "
    "5 déc. 13h26 « Fait tout cela », protocole gelé avant exécution "
    "`PROTOCOL_8114_mtap_prmt5.md` SHA `90353954…`) : scan CRISPR génome entier par statut "
    "MTAP (DepMap 24Q4 tenu, 17 916 gènes, 294 délétées contre 884 intactes) — pan-cancer "
    "**PRMT5 rang 9** (diff −0,186 Chronos, FDR 3,2×10⁻¹¹, ajusté tissu −0,182), WDR77 rang "
    "4, critère gelé « hit de tête » atteint, tête du scan = locus 9p21 nommé ; pancréas "
    "seul : **0 gène à FDR < 0,05**, PRMT5 rang 80, puissance n = 47 nommée ; délétion MTAP "
    "et survie TCGA plus courte (177 tumeurs, médianes 15,9 contre 22,5 mois, log-rank "
    "p = 0,025, Cox ajusté âge+stade HR 1,78 p = 0,015 — pronostique seulement, pas "
    "prédictif) ; inhibiteurs PRMT5 des écrans toujours négatifs même pan-cancer "
    "(5 composés nommés d'avance, p de 0,19 à 0,93 ; vopimetostat absent des écrans, nommé) ; "
    "veille vopimetostat inchangée au 5 déc. : toujours aucun NCT de phase 3 dans les "
    "sources indexées (ClinicalTrials.gov bloqué reCAPTCHA, limite nommée), aucune nouvelle "
    "coupe de données. Erreur attrapée et corrigée, nommée : première passe survie, "
    "`os_months` lu en chaînes, médianes fausses, révélée par la vérification indépendante, "
    "recalculée en types numériques (`fix_8114_t2.py`), anciennes valeurs conservées. "
    "Registre inchangé : 8 SOLIDES/18 paires jugées à 200 nuls. Sections : "
    "`section_8.113_gse313117_variantes_stratifiees.md` (280 lignes, SHA `92e9d286…` — "
    "marqueur de fin ajouté à la publication, le fichier de section livré n'en portait pas), "
    "`section_8.114_mtap_prmt5.md` (177 lignes, SHA `94230729…`) ; provenances "
    "`PROVENANCE_8113.md` et `PROVENANCE_8114.md` (SHA `835bee45…`). Traduction EN vague 13 "
    "(13a §8.113, 13b §8.114), vérifiée 0 différence nombres + SHA (`verify_wave_11.py` ; "
    "deux ordinaux « 1re/1er » rendus « 1st » pour conserver les nombres). Fusions : FR "
    "`fuse_8114.py` — livre blanc 32 627 lignes, SHA `04402b94…` ; EN `fuse_8114_en.py` — "
    "31 534 lignes, SHA `81f528a0…` ; contrôle global 740 SHA complets de chaque côté, "
    "écart 0, 112 titres §8.x, 54 images. **PDF français** (chaîne `.src/`, WeasyPrint 70.0, "
    "unité systemd `pdf-build-8114`, FIN " + FR_PDF_FIN + ", EXIT 0) : **" +
    str(FR_PDF_PAGES) + " pages A4, " + str(FR_PDF_BYTES) + " octets, SHA-256 `" +
    FR_PDF_SHA + "`** ; couverture §8.1–§8.114, " + FR_COUNTS + " (vérifiés par lecture du "
    "PDF le 5 déc. 2026). **PDF anglais** (chaîne `.src/build_pdf_en.py`, sans annexe, unité "
    "`pdf-build-en-8114`, FIN " + EN_PDF_FIN + ", EXIT 0) : **" + str(EN_PDF_PAGES) +
    " pages A4, " + str(EN_PDF_BYTES) + " octets, SHA-256 `" + EN_PDF_SHA + "`** ; "
    "couverture §8.1–§8.114, " + EN_COUNTS + ". Dépôts `tlogNext-pdac-phase2` (autre IA), "
    "`universal-log-research` et Kaggle jamais touchés ; les PDF supersédés §8.112 ne sont "
    "pas publiés. Aucun remède démontré. Poussée GitHub à venir (tête distante `37433b11`, "
    "MANIFEST 1 878 entrées + dette workflow/strates/builder §8.113 à régulariser) ; Release "
    "`v6.2-8.114` (PDF FR + PDF EN + tarball TCGA) à créer. Note : cette entrée a été "
    "ajoutée APRÈS la régénération des PDF, comme aux publications précédentes — les PDF ne "
    "la contiennent pas encore, elle sera dans le PDF de la prochaine publication."
)


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    lines = open(LB, encoding="utf-8").read().split("\n")
    assert len(lines) == 32628, len(lines)
    assert sha256(LB).startswith("04402b94"), sha256(LB)[:16]
    idx_push = None
    for i, l in enumerate(lines):
        if "POUSSÉE GITHUB tlogNext-cancer-pdac — tête `549b60e8`" in l:
            idx_push = i
            break
    assert idx_push is not None, "ancre poussée §8.112 introuvable"
    idx_close = None
    for i in range(idx_push + 1, len(lines)):
        if lines[i].startswith("*Fin de la version initiale du livre blanc"):
            idx_close = i
            break
    assert idx_close is not None, "ligne de clôture introuvable"
    assert idx_close == idx_push + 2, (idx_push, idx_close)
    new_lines = lines[:idx_close] + [ENTRY, ""] + lines[idx_close:]
    assert new_lines[idx_close + 2].startswith("*Fin de la version initiale")
    open(LB, "w", encoding="utf-8").write("\n".join(new_lines))
    print(f"livre blanc après journal fusion : {len(new_lines) - 1} lignes, SHA {sha256(LB)}")


if __name__ == "__main__":
    main()
