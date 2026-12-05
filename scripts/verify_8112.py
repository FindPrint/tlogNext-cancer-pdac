#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Vérification indépendante §8.112 : relit les JSON bruts archivés
(expression, échantillons, clinique) et les master_results.json,
recalcule CSV de flux, maxsep/MC/seuil, Δp et p_perm par un chemin
de code séparé, compare à extraction_8112.json. Écart 0 exigé.
Usage : python3 verify_8112.py
"""
import csv
import json
import sys

import numpy as np

PDAC = "/home/hatch/workspace/runs/pdac-v6"
DATA = PDAC + "/data_8112"
FLUX = [("PGC", 5225), ("REG4", 83998), ("CLDN18", 51208),
        ("MUC17", 140453), ("MUCL3", 135656), ("CR2", 1380),
        ("KRT20", 54474), ("MUC2", 4583), ("GSTM1", 2944),
        ("CEACAM5", 1048), ("CLCA1", 1179), ("MUC16", 94025)]
KRAS_E = 3845
POS = {"yes", "true", "1", "responder", "response", "pr", "cr",
       "partialresponse", "completeresponse"}
NEG = {"no", "false", "0", "non-responder", "nonresponder", "sd",
       "pd", "stabledisease", "progressivedisease"}


def main():
    ext = json.load(open(f"{PDAC}/extraction_8112.json"))
    samples = json.load(open(f"{DATA}/prince_samples.json"))
    expr = json.load(open(f"{DATA}/prince_expression_13genes.json"))
    pat_of = {s["sampleId"]: s["patientId"] for s in samples}
    val = {}
    for r in expr:
        if r["value"] is not None:
            val.setdefault(r["sampleId"], {})[int(r["entrezGeneId"])] = \
                float(r["value"])
    par_patient = {}
    for sid in sorted(val):
        par_patient.setdefault(pat_of[sid], []).append(sid)
    retenu = {p: sorted(v)[0] for p, v in par_patient.items()}
    ordre = sorted(retenu.items(),
                   key=lambda kv: (val[kv[1]][KRAS_E], kv[1]))

    # CSV de flux recalculé, cellule par cellule
    with open(f"{PDAC}/pdac_8112_prince_fluxes.csv",
              newline="", encoding="utf-8") as f:
        rows = list(csv.reader(f))
    assert rows[0] == ["step"] + [n for n, _ in FLUX], rows[0]
    ecart_max = 0.0
    for step, (pat, sid) in enumerate(ordre):
        assert int(rows[step + 1][0]) == step
        for j, (nom, eid) in enumerate(FLUX):
            ecart_max = max(ecart_max,
                            abs(float(rows[step + 1][j + 1])
                                - val[sid][eid]))
    print(f"flux CSV : {len(ordre)} lignes, ecart max = {ecart_max}")
    assert ecart_max == 0.0

    # maxsep / MC / seuil réel et nuls
    def lire(dossier):
        j = json.load(open(f"{PDAC}/{dossier}/master_results.json"))
        bc = j["run_pipeline"]["threshold_metadata"][
            "threshold_optimization"]["best_config"]
        m = bc["metrics"]
        mc = (0.3 * m["s_norm"] + 0.3 * m["stability"]
              + 0.2 * m["robustness"] + 0.2 * m["sharpness"])
        return m["max_separation"], mc, bc["threshold"]

    mx, mc, seuil = lire("results_fast_v62_8112_prince")
    print(f"reel maxsep {mx} vs {ext['reel']['maxsep']} ; "
          f"MC {mc} vs {ext['reel']['mc']} ; "
          f"seuil {seuil} vs {ext['reel']['seuil']}")
    assert mx == ext["reel"]["maxsep"] and mc == ext["reel"]["mc"]
    assert seuil == ext["reel"]["seuil"]
    for s in range(9811, 9821):
        mx_s, mc_s, _ = lire(f"results_fast_v62_8112_prince_nul_s{s}")
        assert mx_s == ext["nuls"][f"s{s}"]["maxsep"], s
        assert mc_s == ext["nuls"][f"s{s}"]["mc"], s
    mx42, _, _ = lire("results_fast_v62_8112_prince_nul_s42")
    assert mx42 == ext["nul_s42"]["maxsep"]
    print("maxsep/MC 12 runs : ecart 0")

    # Δp et p_perm recalculés depuis la clinique brute
    clin = json.load(open(f"{DATA}/prince_clinical_patient.json"))
    resp = {}
    for r in clin:
        if r["clinicalAttributeId"] == "RESPONDER":
            resp[r["patientId"]] = r["value"]
    lab, cote = [], []
    for step, (pat, sid) in enumerate(ordre):
        v = resp.get(pat)
        if v is None:
            continue
        t = str(v).strip().lower().replace(" ", "").replace("_", "-")
        if t in POS:
            lab.append(1.0)
        elif t in NEG:
            lab.append(0.0)
        else:
            continue
        cote.append(1 if step > seuil else 0)
    lab = np.array(lab)
    cote = np.array(cote)
    dp = lab[cote == 1].mean() - lab[cote == 0].mean()
    rng = np.random.default_rng(8112)
    compte = 0
    for _ in range(10000):
        p = rng.permutation(lab)
        if abs(p[cote == 1].mean() - p[cote == 0].mean()) >= abs(dp):
            compte += 1
    p_perm = (1 + compte) / 10001
    print(f"n codes {len(lab)} ; delta_p {dp} vs "
          f"{ext['principal'].get('delta_p')} ; p_perm {p_perm} vs "
          f"{ext['principal'].get('p_perm')}")
    if ext["principal"].get("delta_p") is not None:
        assert dp == ext["principal"]["delta_p"]
        assert p_perm == ext["principal"]["p_perm"]
    print("VERIFICATION INDEPENDANTE : ecart 0 partout")
    return 0


if __name__ == "__main__":
    sys.exit(main())
