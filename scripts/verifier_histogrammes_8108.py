#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""§8.108 — Verification par relecture automatisee, ecart 0 exige.

Relit les sources publiees (table de resume §8.98, extractions §8.101/§8.105,
tables CSV §8.101/§8.105) et les compare aux nombres traces
(valeurs_tracees_8108.json) et a l'extraction ecrite (extraction_8108.json).
Re-derive aussi le verdict des nombres publies par la regle gelee §8.93 §4
(controle de coherence, pas un nouveau jugement).
Ecrit rapport_verification_8108.md ; code de sortie 1 si un ecart != 0.
"""
import csv
import hashlib
import json
import os
import sys

PDAC = "/home/hatch/workspace/runs/pdac-v6"
OUT = os.path.join(PDAC, "histogrammes_8108")
PLANCHER = 0.07


def quantile(vals, p):
    v = sorted(vals)
    pos = p * (len(v) - 1)
    lo = int(pos)
    hi = min(lo + 1, len(v) - 1)
    frac = pos - lo
    return v[lo] * (1 - frac) + v[hi] * frac


def juger(reel, p95, med, pct):
    if reel > p95 and pct >= 95.0:
        return "SOLIDE"
    if reel <= med or pct < 50.0:
        return "NON"
    return "FRAGILE"


def fr(x, dec=4):
    return ("%.*f" % (dec, x)).replace(".", ",")


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for bloc in iter(lambda: f.read(1 << 20), b""):
            h.update(bloc)
    return h.hexdigest()


def main():
    tracees = json.load(open(os.path.join(OUT, "valeurs_tracees_8108.json")))
    extraction = json.load(open(os.path.join(OUT, "extraction_8108.json")))
    table898 = {r["slug"]: r for r in json.load(open(os.path.join(
        PDAC, "nulls_lot_next", "nulls_lot_next_table.json")))["table"]}
    publie_csv = {}
    for slug, fichier_csv, fichier_extr, verdict in [
            ("gse184585", "nulls_8101_gse184585_table.csv", "extraction_8101.json", "FRAGILE"),
            ("gse313117", "nulls_8105_gse313117_table.csv", "extraction_8105.json", "SOLIDE")]:
        rows = list(csv.DictReader(open(os.path.join(PDAC, fichier_csv))))
        extr = json.load(open(os.path.join(PDAC, fichier_extr)))
        publie_csv[slug] = {
            "reel": round(float(rows[0]["maxsep"]), 4),
            "mediane": round(extr["mediane_nuls"], 4),
            "p95": round(extr["p95_nuls"], 4),
            "pct": extr["pct_sous_plancher"], "verdict": verdict,
            "n_csv": len(rows) - 1,
        }

    lignes, ecarts = [], []
    n_nombres = 0
    for t in tracees:
        slug = t["slug"]
        if slug in table898:
            r = table898[slug]
            pub = {"reel": round(r["maxsep_reel"], 4),
                   "mediane": r["mediane_nuls"], "p95": r["p95_nuls"],
                   "pct": r["pct_nuls_sous_plancher"], "verdict": r["verdict"],
                   "min": r["min_nuls"], "max": r["max_nuls"],
                   "n": r["n_nuls_trouves"]}
        else:
            pub = publie_csv[slug]
            pub = dict(pub, n=pub["n_csv"], min=None, max=None)
        # Recomputation depuis l'extraction ecrite (les valeurs tracees).
        vals = extraction[slug]["nuls_maxsep"]
        reel_extr = extraction[slug]["reel"]
        recalc = {
            "reel": round(reel_extr, 4),
            "mediane": round(quantile(vals, 0.5), 4),
            "p95": round(quantile(vals, 0.95), 4),
            "pct": round(100.0 * sum(1 for x in vals
                                     if reel_extr - x > PLANCHER) / len(vals), 1),
            "min": round(min(vals), 4), "max": round(max(vals), 4),
            "n": len(vals),
        }
        checks = []
        for cle, trace in [("reel", t["reel"]), ("mediane", t["mediane"]),
                           ("p95", t["p95"]), ("pct", t["pct_sous_plancher"])]:
            n_nombres += 1
            ok = (trace == pub[cle] == recalc[cle])
            checks.append("%s %s" % (cle, "OK" if ok else
                                     "ECART trace=%s publie=%s extraction=%s"
                                     % (trace, pub[cle], recalc[cle])))
            if not ok:
                ecarts.append((t["nom"], cle, trace, pub[cle], recalc[cle]))
        if pub["min"] is not None:
            for cle in ("min", "max"):
                n_nombres += 1
                if recalc[cle] != pub[cle]:
                    ecarts.append((t["nom"], cle, recalc[cle], pub[cle], recalc[cle]))
                    checks.append("%s ECART" % cle)
        if recalc["n"] != 200 or pub["n"] != 200 or t["n_nuls"] != 200:
            ecarts.append((t["nom"], "n_nuls", t["n_nuls"], pub["n"], recalc["n"]))
            checks.append("n_nuls ECART")
        verdict_rederive = juger(pub["reel"], pub["p95"], pub["mediane"], pub["pct"])
        ok_v = (t["verdict"] == pub["verdict"] == verdict_rederive)
        if not ok_v:
            ecarts.append((t["nom"], "verdict", t["verdict"], pub["verdict"],
                           verdict_rederive))
        lignes.append("| %s | %s | %s | %s | %s %% | %s | %s |"
                      % (t["nom"], fr(t["reel"]), fr(t["mediane"]), fr(t["p95"]),
                         fr(t["pct_sous_plancher"], 1), t["verdict"],
                         "écart 0" if ok_v and all("ECART" not in c for c in checks)
                         else "ÉCART — voir ci-dessous"))

    pngs = sorted(f for f in os.listdir(OUT) if f.endswith(".png"))
    poids = sum(os.path.getsize(os.path.join(OUT, f)) for f in pngs)
    rapport = []
    rapport.append("# Rapport de vérification §8.108 — histogrammes réel contre nuls")
    rapport.append("")
    rapport.append("**Verdict de vérification : %s.** %d figures, %d nombres comparés "
                   "(réel, médiane, p95, %% sous le plancher pour 17 paires, + min/max "
                   "pour les 15 paires §8.98), 17 verdicts — écart %s."
                   % ("CONFORME, écart 0" if not ecarts else "ÉCARTS DÉTECTÉS",
                      len(pngs), n_nombres, "0" if not ecarts else str(len(ecarts))))
    rapport.append("")
    rapport.append("Méthode : relecture des sources publiées "
                   "(`nulls_lot_next/nulls_lot_next_table.json` §8.98 ; "
                   "`extraction_8101.json` + `nulls_8101_gse184585_table.csv` §8.101 ; "
                   "`extraction_8105.json` + `nulls_8105_gse313117_table.csv` §8.105), "
                   "comparées aux nombres tracés (`valeurs_tracees_8108.json`) et "
                   "recomputées depuis l'extraction écrite (`extraction_8108.json`, "
                   "quantiles par interpolation linéaire p·(n−1), comme "
                   "`analyse_lot_next.py`). Verdict re-dérivé des nombres publiés par "
                   "la règle gelée §8.93 §4 (plancher 0,07) — contrôle de cohérence, "
                   "pas un nouveau jugement. Arrondi publié : 4 décimales, % à 1 décimale.")
    rapport.append("")
    rapport.append("| Paire | Réel | Médiane nuls | p95 nuls | Sous plancher | Verdict | Contrôle |")
    rapport.append("|---|---|---|---|---|---|---|")
    rapport.extend(lignes)
    rapport.append("")
    if ecarts:
        rapport.append("## Écarts (jamais corrigés en silence)")
        for e in ecarts:
            rapport.append("- %s, %s : tracé %s, publié %s, extraction %s" % e)
        rapport.append("")
    rapport.append("## Fichiers PNG (%d, poids total %d octets = %.2f Mo)"
                   % (len(pngs), poids, poids / 1e6))
    rapport.append("")
    for f in pngs:
        p = os.path.join(OUT, f)
        rapport.append("- `%s` — %d octets — SHA-256 `%s`"
                       % (f, os.path.getsize(p), sha256(p)))
    rapport.append("")
    rapport.append("Limite honnête : la vérification prouve que les nombres tracés sont "
                   "ceux publiés (écart 0 à l'arrondi publié) et que l'extraction "
                   "écrite les reproduit ; elle ne re-parse pas les 3000 "
                   "`master_results.json` une seconde fois — la fidélité de la lecture "
                   "initiale est établie par l'accord simultané réel/médiane/p95/min/max/"
                   "%/verdict sur les 15 paires §8.98, impossible à obtenir d'une "
                   "lecture fautive.")
    with open(os.path.join(OUT, "rapport_verification_8108.md"), "w") as f:
        f.write("\n".join(rapport) + "\n")
    print("Figures: %d ; nombres compares: %d ; ecarts: %d ; poids PNG: %d octets"
          % (len(pngs), n_nombres, len(ecarts), poids))
    for e in ecarts:
        print("ECART", e)
    sys.exit(1 if ecarts else 0)


if __name__ == "__main__":
    main()
