#!/usr/bin/env python3
"""§8.126 — Construction du CSV de flux CPTAC-3 PDAC (21e paire).
Lit les fichiers GDC STAR-Counts (TPM) téléchargés dans criblage_8126/cptac_star,
vérifie les portes (12/12 gènes v4 + KRAS, 0 manquante, cas complets),
ordonne par KRAS (tpm_unstranded) croissant, tri stable sur l'ordre des cas
(submitter_id croissant), écrit pdac_8126_cptac_fluxes.csv.
Aucune association flux-KRAS n'est calculée ici (présence/comptages seulement,
plus le tri par le contrôle qui définit l'ordre, comme aux paires précédentes).
Valeurs prises telles que déposées (tpm_unstranded GENCODE v36), sans
re-transformation, sans imputation.
"""
import csv, glob, hashlib, json, os, sys

BASE = "/home/hatch/workspace/runs/pdac-v6"
SCR = os.path.join(BASE, "criblage_8126")
MANIFEST = os.path.join(SCR, "cptac_8126_manifest.json")
OUT = os.path.join(BASE, "pdac_8126_cptac_fluxes.csv")
REPORT = os.path.join(BASE, "build_fluxes_8126_report.json")

# ENSG (HGNC vérifié §8.109) — ordre v4
GENES = {
    "PGC": "ENSG00000096088", "REG4": "ENSG00000134193",
    "CLDN18": "ENSG00000066405", "MUC17": "ENSG00000169876",
    "MUCL3": "ENSG00000168631", "CR2": "ENSG00000117322",
    "KRT20": "ENSG00000171431", "MUC2": "ENSG00000198788",
    "GSTM1": "ENSG00000134184", "CEACAM5": "ENSG00000105388",
    "CLCA1": "ENSG00000016490", "MUC16": "ENSG00000181143",
}
KRAS = "ENSG00000133703"
FLUX_ORDER = list(GENES.keys())
WANTED = {v: k for k, v in GENES.items()}
WANTED[KRAS] = "KRAS"


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    man = json.load(open(MANIFEST))
    files = man["files"]
    assert len(files) == 161, len(files)
    cases = sorted(f["case"] for f in files)
    assert len(set(cases)) == 161
    by_case = {f["case"]: f for f in files}

    data = {}  # case -> {gene: tpm_str}
    file_sha = {}
    for case in cases:
        f = by_case[case]
        hits = glob.glob(os.path.join(SCR, "cptac_star", "**", f["file_name"]), recursive=True)
        assert len(hits) == 1, (case, hits)
        path = hits[0]
        file_sha[case] = sha256(path)
        vals = {}
        with open(path) as fh:
            header = None
            for line in fh:
                if line.startswith("#"):
                    continue
                parts = line.rstrip("\n").split("\t")
                if header is None:
                    header = parts
                    assert header[0] == "gene_id" and "tpm_unstranded" in header, header
                    tpm_i = header.index("tpm_unstranded")
                    name_i = header.index("gene_name")
                    continue
                ensg = parts[0].split(".")[0]
                if ensg in WANTED:
                    g = WANTED[ensg]
                    assert g not in vals, (case, g, "duplicate ENSG row")
                    assert parts[name_i] == g, (case, ensg, parts[name_i], g)
                    vals[g] = parts[tpm_i]
        missing = [g for g in list(FLUX_ORDER) + ["KRAS"] if g not in vals or vals[g] in ("", "NA")]
        assert not missing, (case, missing)
        data[case] = vals

    # Portes : 12/12 + KRAS, cas complets
    complete = [c for c in cases if all(data[c][g] not in ("", "NA") for g in FLUX_ORDER + ["KRAS"])]
    assert len(complete) == 161, len(complete)
    # KRAS distinctes / égalités (métadonnée d'ordre, nommée au protocole)
    kras_vals = [float(data[c]["KRAS"]) for c in cases]
    n_distinct = len(set(kras_vals))

    # Tri stable par KRAS croissant sur l'ordre des cas croissant
    order = sorted(cases, key=lambda c: float(data[c]["KRAS"]))
    with open(OUT, "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["step"] + FLUX_ORDER)
        for i, c in enumerate(order):
            w.writerow([i] + [data[c][g] for g in FLUX_ORDER])

    report = {
        "cohort": "CPTAC-3 PDAC RNA-seq (GDC, STAR-Counts, tpm_unstranded, GENCODE v36)",
        "n_cases": 161, "n_complete": len(complete),
        "genes_present_12_of_12": True, "kras_present": True,
        "kras_distinct_values": n_distinct, "kras_ties": 161 - n_distinct,
        "excluded": {"normal_tissue_files_not_downloaded": 66,
                     "duplicate_aliquot_files_excluded": man["excluded_duplicate_files"]},
        "dpcr1": "absent as separate GENCODE v36 gene row; MUCL3 ENSG00000168631 is the remapped locus (HGNC, §8.109)",
        "csv": OUT, "csv_sha256": sha256(OUT),
        "manifest_sha256": sha256(MANIFEST),
        "star_files_sha256": file_sha,
        "order_rule": "cases sorted by submitter_id, then stable sort by KRAS tpm_unstranded ascending; step 0..160",
    }
    json.dump(report, open(REPORT, "w"), indent=1)
    print(json.dumps({k: v for k, v in report.items() if k != "star_files_sha256"}, indent=1))


if __name__ == "__main__":
    main()
