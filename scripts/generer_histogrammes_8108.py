#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""§8.108 — Histogrammes reel contre 200 nuls (maxsep), 17 paires.

Protocole gele : PROTOCOL_8108_histogrammes.md (4 decembre 2026, avant generation).
Aucun run pipeline, aucun recalcul de score : lecture de nombres tenus uniquement.
- 15 paires §8.98 : maxsep de chaque nul lu dans le master_results.json de son run,
  dossiers references par nulls_lot_next/ledger.csv (graines 9111-9300) + dossiers
  graines 9101-9110 ; meme chemin JSON que l'agregateur tenu analyse_lot_next.py.
  Resume/verdict publies : nulls_lot_next/nulls_lot_next_table.json.
- GSE184585 (§8.101) : nulls_8101_gse184585_table.csv ; resume extraction_8101.json.
- GSE313117 (§8.105) : nulls_8105_gse313117_table.csv ; resume extraction_8105.json.
Sorties : 17 PNG + extraction_8108.json + valeurs_tracees_8108.json dans ce dossier.
"""
import csv
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

PDAC = "/home/hatch/workspace/runs/pdac-v6"
OUT = os.path.join(PDAC, "histogrammes_8108")
PLANCHER = 0.07
NB_BINS = 25

# Ordre gele (sections du livre blanc, comme §8.104) :
# (nom affiche, slug figure, slug registre ou None, cle table §8.98 ou None,
#  section de reference, section du jugement)
PAIRES_898 = [
    ("TCGA v4", "tcga_v4", "tcga_v4", "TCGA_v4", "§8.4", "§8.98"),
    ("GSE71729", "geo71729", "geo71729", "GSE71729", "§8.10", "§8.98"),
    ("GSE62452", "geo62452", "geo62452", "GSE62452", "§8.13", "§8.98"),
    ("ICGC", "icgc", "icgc", "ICGC", "§8.16", "§8.98"),
    ("Immunitaire TCGA", "immune_tcga", "immune_tcga", "IMMUNE_TCGA", "§8.23", "§8.98"),
    ("PARP TCGA", "parp_tcga", "parp_tcga", "PARP_TCGA", "§8.24", "§8.98"),
    ("DepMap", "depmap", "depmap", "DEPMAP", "§8.30", "§8.98"),
    ("HP35 (biophysique)", "hp35", "hp35", "HP35", "§8.31", "§8.98"),
    ("GSE21501", "geo21501", "geo21501", "GSE21501", "§8.69", "§8.98"),
    ("GSE79668", "geo79668", "geo79668", "GSE79668", "§8.70", "§8.98"),
    ("GSE60979", "geo60979", "geo60979", "GSE60979", "§8.71", "§8.98"),
    ("GSE131050 Yeh FF", "yeh_ff", "yeh_ff", "GSE131050_YehFF", "§8.74", "§8.98"),
    ("GSE57495", "geo57495", "geo57495", "GSE57495", "§8.79", "§8.98"),
    ("GDC ORGANOID (organoïde)", "gdc_organoid", "gdc_organoid", "GDC_ORGANOID", "§8.85", "§8.98"),
    ("GSE194249", "gse194249", "gse194249", "GSE194249", "§8.88", "§8.98"),
]
PAIRES_CSV = [
    ("GSE184585", "gse184585", "nulls_8101_gse184585_table.csv",
     "extraction_8101.json", "§8.101", "§8.101", "FRAGILE"),
    ("GSE313117", "gse313117", "nulls_8105_gse313117_table.csv",
     "extraction_8105.json", "§8.102", "§8.105", "SOLIDE"),
]


def quantile(vals, p):
    """Meme definition que analyse_lot_next.py (interpolation lineaire)."""
    v = sorted(vals)
    n = len(v)
    if n == 1:
        return v[0]
    pos = p * (n - 1)
    lo = int(pos)
    hi = min(lo + 1, n - 1)
    frac = pos - lo
    return v[lo] * (1 - frac) + v[hi] * frac


def fr(x, dec=4):
    return ("%.*f" % (dec, x)).replace(".", ",")


def read_maxsep(master_path):
    with open(master_path) as f:
        j = json.load(f)
    bc = j["run_pipeline"]["threshold_metadata"]["threshold_optimization"]["best_config"]
    return float(bc["metrics"]["max_separation"])


def charger_898():
    table = {r["paire"]: r for r in json.load(
        open(os.path.join(PDAC, "nulls_lot_next", "nulls_lot_next_table.json")))["table"]}
    dirs = {}
    with open(os.path.join(PDAC, "nulls_lot_next", "ledger.csv")) as f:
        for r in csv.DictReader(f):
            dirs[(r["paire"], int(r["graine"]))] = r["dossier_sortie"]
    paires = []
    for nom, slug, slug_reg, cle, sec_ref, sec_jug in PAIRES_898:
        vals, manquantes = {}, []
        for graine in range(9101, 9301):
            d = ("results_fast_v62_893_%s_nul_s%d" % (slug_reg, graine)
                 if graine <= 9110 else dirs.get((slug_reg, graine)))
            p = os.path.join(PDAC, d, "master_results.json") if d else None
            if p and os.path.isfile(p):
                vals[graine] = read_maxsep(p)
            else:
                manquantes.append(graine)
        if manquantes:
            raise SystemExit("ECHEC %s : graines manquantes %s" % (nom, manquantes))
        resume = table[cle]
        paires.append({
            "nom": nom, "slug": slug, "section_ref": sec_ref,
            "section_jugement": sec_jug,
            "reel": float(resume["maxsep_reel"]),
            "nuls": [vals[g] for g in range(9101, 9301)],
            "graines": ["s%d" % g for g in range(9101, 9301)],
            "verdict_publie": resume["verdict"],
            "resume_publie": {"mediane": resume["mediane_nuls"],
                              "p95": resume["p95_nuls"],
                              "pct_sous_plancher": resume["pct_nuls_sous_plancher"]},
            "source_nuls": "master_results.json des 200 runs nuls (ledger.csv, graines 9101-9300)",
            "source_resume": "nulls_lot_next/nulls_lot_next_table.json",
        })
    return paires


def charger_csv():
    paires = []
    for nom, slug, fichier_csv, fichier_extr, sec_ref, sec_jug, verdict in PAIRES_CSV:
        with open(os.path.join(PDAC, fichier_csv)) as f:
            rows = list(csv.DictReader(f))
        reel = float(rows[0]["maxsep"])
        assert rows[0]["graine"] == "reel"
        nuls = [float(r["maxsep"]) for r in rows[1:]]
        graines = [r["graine"] for r in rows[1:]]
        extr = json.load(open(os.path.join(PDAC, fichier_extr)))
        paires.append({
            "nom": nom, "slug": slug, "section_ref": sec_ref,
            "section_jugement": sec_jug, "reel": reel, "nuls": nuls,
            "graines": graines, "verdict_publie": verdict,
            "resume_publie": {"mediane": round(extr["mediane_nuls"], 4),
                              "p95": round(extr["p95_nuls"], 4),
                              "pct_sous_plancher": extr["pct_sous_plancher"]},
            "source_nuls": fichier_csv, "source_resume": fichier_extr,
        })
    return paires


def tracer(p):
    nuls = np.array(p["nuls"], dtype=float)
    reel = p["reel"]
    med = float(quantile(p["nuls"], 0.5))
    p95 = float(quantile(p["nuls"], 0.95))
    plancher_x = reel - PLANCHER
    pct = 100.0 * sum(1 for x in p["nuls"] if reel - x > PLANCHER) / len(p["nuls"])

    fig, ax = plt.subplots(figsize=(10, 6), dpi=200)
    fig.patch.set_facecolor("white")
    edges = np.linspace(nuls.min(), nuls.max(), NB_BINS + 1)
    ax.hist(nuls, bins=edges, color="#7a93b8", edgecolor="#33475e", linewidth=0.5,
            label="200 nuls (maxsep)")
    ax.axvline(med, color="#1f5fa8", linestyle="-.", linewidth=1.6,
               label="médiane des nuls : %s" % fr(med))
    ax.axvline(p95, color="#e07b00", linestyle="--", linewidth=1.8,
               label="p95 des nuls : %s" % fr(p95))
    ax.axvline(plancher_x, color="#666666", linestyle=":", linewidth=1.6,
               label="plancher (réel − 0,07) : %s" % fr(plancher_x))
    ax.axvline(reel, color="#c1272d", linestyle="-", linewidth=2.6,
               label="réel : %s" % fr(reel))
    lo = min(nuls.min(), reel, plancher_x, med, p95)
    hi = max(nuls.max(), reel, plancher_x, med, p95)
    marge = 0.04 * (hi - lo) if hi > lo else 0.01
    ax.set_xlim(lo - marge, hi + marge)
    ymax = ax.get_ylim()[1]
    ax.plot([reel], [ymax * 0.97], marker="v", color="#c1272d", markersize=11,
            clip_on=False)
    ax.set_xlabel("score maxsep (|d de Cohen| maximal, pipeline v6.2)")
    ax.set_ylabel("effectif (nombre de nuls par classe)")
    ax.set_title("%s — réel contre 200 nuls (maxsep) — verdict %s"
                 % (p["nom"], p["verdict_publie"]), fontsize=14, fontweight="bold")
    texte = ("réel %s · médiane des nuls %s · p95 %s\n"
             "%s %% des nuls sous le plancher 0,07 — verdict %s (%s, 200 nuls)"
             % (fr(reel), fr(med), fr(p95), fr(pct, 1),
                p["verdict_publie"], p["section_jugement"]))
    ax.text(0.015, 0.975, texte, transform=ax.transAxes, va="top", ha="left",
            fontsize=10.5,
            bbox=dict(boxstyle="round,pad=0.45", facecolor="white",
                      edgecolor="#33475e", alpha=0.92))
    ax.legend(loc="upper right", fontsize=9.5, framealpha=0.92)
    ax.grid(axis="y", alpha=0.25)
    fig.text(0.01, 0.005,
             "Source : %s ;\nrésumé/verdict : %s. §8.108 — lecture de nombres tenus, aucun recalcul."
             % (p["source_nuls"], p["source_resume"]), fontsize=7.5, color="#444444")
    fig.tight_layout(rect=[0, 0.055, 1, 1])
    fichier = "fig_%s_histogramme-reel-nuls.png" % p["slug"]
    fig.savefig(os.path.join(OUT, fichier))
    plt.close(fig)
    return {"nom": p["nom"], "slug": p["slug"], "fichier": fichier,
            "section_ref": p["section_ref"],
            "section_jugement": p["section_jugement"],
            "reel": round(reel, 4), "mediane": round(med, 4),
            "p95": round(p95, 4), "plancher_x": round(plancher_x, 4),
            "pct_sous_plancher": round(pct, 1),
            "n_nuls": len(p["nuls"]), "min_nuls": round(float(nuls.min()), 4),
            "max_nuls": round(float(nuls.max()), 4),
            "verdict": p["verdict_publie"],
            "resume_publie": p["resume_publie"],
            "source_nuls": p["source_nuls"], "source_resume": p["source_resume"]}


def main():
    os.makedirs(OUT, exist_ok=True)
    paires = charger_898() + charger_csv()
    assert len(paires) == 17, len(paires)
    for p in paires:
        assert len(p["nuls"]) == 200, (p["nom"], len(p["nuls"]))
    extraction = {p["slug"]: {"nom": p["nom"], "reel": p["reel"],
                              "graines": p["graines"], "nuls_maxsep": p["nuls"],
                              "source_nuls": p["source_nuls"]}
                  for p in paires}
    with open(os.path.join(OUT, "extraction_8108.json"), "w") as f:
        json.dump(extraction, f, indent=1, ensure_ascii=False)
    tracees = [tracer(p) for p in paires]
    with open(os.path.join(OUT, "valeurs_tracees_8108.json"), "w") as f:
        json.dump(tracees, f, indent=1, ensure_ascii=False)
    for t in tracees:
        print("%-28s reel %s med %s p95 %s pct %s %% %s -> %s"
              % (t["nom"], fr(t["reel"]), fr(t["mediane"]), fr(t["p95"]),
                 fr(t["pct_sous_plancher"], 1), t["verdict"], t["fichier"]))
    print("17 figures generees dans %s" % OUT)


if __name__ == "__main__":
    main()
