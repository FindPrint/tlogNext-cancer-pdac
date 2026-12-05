#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Extraction et jugement §8.112 — PRINCE, selon protocole gelé
PROTOCOL_8112_validation_therapeutique.md (5 déc. 2026 11 h 32 EST,
SHA 34559a49...). La réponse n'est téléchargée et jointe qu'ici,
après les runs. maxsep = best_config.metrics.max_separation ;
MC = 0,3*s_norm + 0,3*stability + 0,2*robustness + 0,2*sharpness.
Critère principal : p_perm < 0,05 ET |Δp| ≥ 0,20 (10 000
permutations d'étiquettes RESPONDER, graine 8112).
Usage : python3 extract_8112.py
Sortie : extraction_8112.json + table imprimée.
"""
import hashlib
import json
import subprocess
import sys

import numpy as np
import pandas as pd
from scipy import stats

PDAC = "/home/hatch/workspace/runs/pdac-v6"
DATA = PDAC + "/data_8112"
API = "https://www.cbioportal.org/api"
STUDY = "paad_iatlas_prince_2022"
RUNS = {"reel": "results_fast_v62_8112_prince"}
for s in range(9811, 9821):
    RUNS[f"nul_s{s}"] = f"results_fast_v62_8112_prince_nul_s{s}"
RUNS["nul_s42"] = "results_fast_v62_8112_prince_nul_s42"
PLANCHER = 0.07

POS = {"yes", "true", "1", "responder", "response", "pr", "cr",
       "partialresponse", "completeresponse"}
NEG = {"no", "false", "0", "non-responder", "nonresponder", "sd",
       "pd", "stabledisease", "progressivedisease"}
ORDINAL = {"pd": 0, "progressivedisease": 0, "sd": 1,
           "stabledisease": 1, "pr": 2, "partialresponse": 2,
           "cr": 3, "completeresponse": 3}


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def clean(obj):
    if isinstance(obj, dict):
        return {k: clean(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [clean(v) for v in obj]
    if isinstance(obj, float) and (np.isnan(obj) or np.isinf(obj)):
        return None
    return obj


def norm(v):
    return str(v).strip().lower().replace(" ", "").replace("_", "-")


def read_run(d):
    path = f"{PDAC}/{d}/master_results.json"
    j = json.load(open(path))
    bc = j["run_pipeline"]["threshold_metadata"][
        "threshold_optimization"]["best_config"]
    m = bc["metrics"]
    mc = (0.3 * float(m["s_norm"]) + 0.3 * float(m["stability"])
          + 0.2 * float(m["robustness"]) + 0.2 * float(m["sharpness"]))
    out = {"dossier": d, "master_results_sha256": sha(path),
           "version": j.get("version"),
           "maxsep": float(m["max_separation"]),
           "s_norm": float(m["s_norm"]),
           "stabilite": float(m["stability"]),
           "robustesse": float(m["robustness"]),
           "sharpness": float(m["sharpness"]),
           "mc": mc,
           "seuil": float(bc["threshold"])
           if bc["threshold"] is not None else None}
    try:
        h = j.get("holographic_tension_state") or {}
        out["delta"] = h.get("Delta_tension")
        out["dominant_regime"] = h.get("dominant_regime")
        out["falsification"] = h.get("falsification_vs_null")
        out["d_vector"] = h.get("D_vector")
    except Exception as e:
        out["delta"] = None
        out["compagnons_erreur"] = str(e)
    try:
        pl = j.get("prediction_levels") or {}
        out["l7a"] = pl.get("L7a_coherence")
        out["l7b"] = pl.get("L7b_robustesse")
    except Exception:
        out["l7a"] = out["l7b"] = None
    try:
        casc = j.get("five_threshold_cascade") or {}
        out["cascade"] = {k: casc.get(k) for k in [
            "status", "T_-2_F2_pre_onset", "T_-1_F1_pre_inflection",
            "T_0_Monte_Carlo_Central", "T_+1_F1_post_deceleration",
            "T_+2_F2_post_attractor", "zones", "max_F1_velocity",
            "max_F2_curvature"]}
    except Exception:
        out["cascade"] = None
    try:
        scores = j["run_pipeline"].get("scores") or {}
        out["q_scores"] = {k: v for k, v in scores.items()
                           if isinstance(v, (int, float))}
        out["q_scores_cles"] = sorted(scores.keys())
        top = j["run_pipeline"].get("top_signatures") or {}
        out["q_top_signatures"] = {
            k: (v[:3] if isinstance(v, list) else v)
            for k, v in top.items()}
        ta = j["run_pipeline"].get("transition_analysis") or {}
        out["estimateurs_29"] = sorted(ta.keys())
        out["n_estimateurs"] = len(ta)
        nd = j["run_pipeline"].get("noise_diagnostic") or {}
        eft = nd.get("estimator_four_tests") or {}
        out["bruit_4_tests"] = {
            "status": eft.get("status"),
            "method": eft.get("method"),
            "n_estimators_requested": eft.get("n_estimators_requested"),
            "diagnostic_label": nd.get("diagnostic_label"),
            "avg_variance_proxy_score":
                nd.get("avg_variance_proxy_score"),
            "n_complete_scores": nd.get("n_complete_scores")}
        csc = nd.get("csd_estimator_consensus") or {}
        out["csd_consensus"] = {
            "status": csc.get("status"),
            "n_estimators_computed": csc.get("n_estimators_computed"),
            "n_estimator_signatures": csc.get("n_estimator_signatures")}
    except Exception as e:
        out["q_erreur"] = str(e)
    return clean(out)


def get_clinical(kind, fname):
    url = (f"{API}/studies/{STUDY}/clinical-data"
           f"?clinicalDataType={kind}&projection=SUMMARY")
    r = subprocess.run(["curl", "-s", "-f", url],
                       capture_output=True, timeout=180)
    if r.returncode != 0 or not r.stdout:
        raise SystemExit(f"ARRET clinique {kind}: curl {r.returncode}")
    with open(f"{DATA}/{fname}", "wb") as f:
        f.write(r.stdout)
    print(f"clinique {kind}: {len(r.stdout)} octets "
          f"sha256={hashlib.sha256(r.stdout).hexdigest()} url={url}")
    return json.loads(r.stdout.decode("utf-8"))


def perm_p(labels, cote, graine, nperm=10000, strates=None):
    """Différence de moyennes (cote=1 moins cote=0), p bilatéral."""
    labels = np.asarray(labels, dtype=float)
    cote = np.asarray(cote, dtype=int)
    obs = labels[cote == 1].mean() - labels[cote == 0].mean()
    rng = np.random.default_rng(graine)
    compte = 0
    for _ in range(nperm):
        if strates is None:
            lab = rng.permutation(labels)
        else:
            lab = labels.copy()
            for s in np.unique(strates):
                idx = np.where(strates == s)[0]
                lab[idx] = rng.permutation(labels[idx])
        d = lab[cote == 1].mean() - lab[cote == 0].mean()
        if abs(d) >= abs(obs):
            compte += 1
    return float(obs), (1 + compte) / (nperm + 1)


def bh(pvals):
    p = np.asarray(pvals, dtype=float)
    n = len(p)
    ordre = np.argsort(p)
    q = np.empty(n)
    prev = 1.0
    for i in range(n - 1, -1, -1):
        prev = min(prev, p[ordre[i]] * n / (i + 1))
        q[ordre[i]] = prev
    return q


def main():
    rows = {label: read_run(d) for label, d in RUNS.items()}
    reel = rows["reel"]
    nuls = np.array([rows[f"nul_s{s}"]["maxsep"]
                     for s in range(9811, 9821)])
    nuls_mc = np.array([rows[f"nul_s{s}"]["mc"]
                        for s in range(9811, 9821)])
    p95 = float(np.percentile(nuls, 95))
    med = float(np.median(nuls))
    pct = float(100.0 * np.mean((reel["maxsep"] - nuls) > PLANCHER))
    rang = int(1 + np.sum(nuls < reel["maxsep"]))
    if reel["maxsep"] > p95 and pct >= 95.0:
        verdict_structure = "SOLIDE"
    elif reel["maxsep"] > med and pct >= 50.0:
        verdict_structure = "FRAGILE"
    else:
        verdict_structure = "NON"

    df = pd.read_csv(f"{PDAC}/pdac_8112_prince_fluxes.csv")
    joint = pd.read_csv(f"{PDAC}/pdac_8112_prince_jointure.csv")
    fluxes = [c for c in df.columns if c != "step"]
    assert len(df) == len(joint)
    rhos_kras = {}
    for f in fluxes:
        rhos_kras[f] = float(stats.spearmanr(df[f], joint["KRAS"]).statistic)

    # --- Réponse (jointe seulement maintenant, après les runs) ---
    clin_p = get_clinical("PATIENT", "prince_clinical_patient.json")
    clin_s = get_clinical("SAMPLE", "prince_clinical_sample.json")
    pat = {}
    for rec in clin_p:
        pat.setdefault(rec["patientId"], {})[
            rec["clinicalAttributeId"]] = rec["value"]
    ech = {}
    for rec in clin_s:
        ech.setdefault(rec["sampleId"], {})[
            rec["clinicalAttributeId"]] = rec["value"]

    seuil = reel["seuil"]
    n = len(joint)
    joint["cote"] = (joint["step"] > seuil).astype(int) \
        if seuil is not None else -1
    n_bas = int((joint["cote"] == 0).sum())
    n_haut = int((joint["cote"] == 1).sum())
    interpretable = (seuil is not None and 0 <= seuil <= n - 1
                     and n_bas >= 8 and n_haut >= 8)

    # Codage RESPONDER gelé
    coder, valeurs_brutes = {}, {}
    for _, r in joint.iterrows():
        v = pat.get(r["patientId"], {}).get("RESPONDER")
        valeurs_brutes[r["patientId"]] = v
        if v is None:
            coder[r["patientId"]] = None
        elif norm(v) in POS:
            coder[r["patientId"]] = 1
        elif norm(v) in NEG:
            coder[r["patientId"]] = 0
        else:
            coder[r["patientId"]] = None
    joint["responder"] = joint["patientId"].map(coder)
    codes = joint.dropna(subset=["responder"]).copy()
    n_codes = len(codes)
    n_pos = int((codes["responder"] == 1).sum())
    n_neg = int((codes["responder"] == 0).sum())
    porte_reponse = n_codes >= 40 and n_pos >= 8 and n_neg >= 8

    principal = {"seuil_step": seuil, "n": n, "n_bas": n_bas,
                 "n_haut": n_haut, "interpretable": bool(interpretable),
                 "n_codes": n_codes, "n_repondeurs": n_pos,
                 "n_non_repondeurs": n_neg,
                 "porte_reponse": bool(porte_reponse),
                 "valeurs_brutes_distinctes": sorted(
                     {str(v) for v in valeurs_brutes.values()})}
    if interpretable and porte_reponse:
        cote = codes["cote"].values
        lab = codes["responder"].values.astype(float)
        dp, p_perm = perm_p(lab, cote, 8112)
        principal.update({
            "p_bas": float(lab[cote == 0].mean()),
            "p_haut": float(lab[cote == 1].mean()),
            "n_bas_codes": int((cote == 0).sum()),
            "n_haut_codes": int((cote == 1).sum()),
            "delta_p": dp, "p_perm": p_perm,
            "succes": bool(p_perm < 0.05 and abs(dp) >= 0.20)})
    else:
        principal["succes"] = None
        principal["motif"] = ("partage non interpretable"
                              if not interpretable
                              else "porte reponse non passee")

    # --- Secondaires pré-enregistrés ---
    secondaires = {}
    # 1. RESPONSE ordinal échantillon retenu
    def ordinal(sid):
        v = ech.get(sid, {}).get("RESPONSE")
        return ORDINAL.get(norm(v)) if v is not None else None
    joint["response_ord"] = joint["sampleId"].map(ordinal)
    codes_o = joint.dropna(subset=["response_ord"])
    if interpretable and len(codes_o) >= 40:
        d_o, p_o = perm_p(codes_o["response_ord"].values.astype(float),
                          codes_o["cote"].values, 8113)
        secondaires["response_ordinal"] = {
            "n": int(len(codes_o)), "diff_moyennes": d_o,
            "p_perm": p_o,
            "valeurs_brutes_distinctes": sorted({
                str(ech.get(s, {}).get("RESPONSE"))
                for s in joint["sampleId"]})}
    # 2. Permutation stratifiée ICI_RX
    if interpretable and porte_reponse:
        codes = codes.copy()
        codes["ici"] = codes["patientId"].map(
            lambda p: str(pat.get(p, {}).get("ICI_RX")))
        dp_s, p_s = perm_p(codes["responder"].values.astype(float),
                           codes["cote"].values, 8114,
                           strates=codes["ici"].values)
        secondaires["stratifie_ici"] = {
            "delta_p": dp_s, "p_perm": p_s,
            "strates": sorted(codes["ici"].unique().tolist()),
            "n_par_strate": codes["ici"].value_counts().to_dict()}
    # 3. Spearman KRAS et flux vs RESPONDER (BH sur flux)
    if porte_reponse:
        codes = codes.copy()
        rho_k = stats.spearmanr(codes["KRAS"], codes["responder"])
        secondaires["spearman_kras_responder"] = {
            "rho": float(rho_k.statistic), "p": float(rho_k.pvalue)}
        dfc = df.set_index("step").loc[codes["step"]]
        sp = {}
        for f in fluxes:
            r = stats.spearmanr(dfc[f], codes["responder"])
            sp[f] = {"rho": float(r.statistic), "p": float(r.pvalue)}
        qs = bh([sp[f]["p"] for f in fluxes])
        for f, q in zip(fluxes, qs):
            sp[f]["q_bh"] = float(q)
        secondaires["spearman_flux_responder"] = sp
    # 4. PFS médianes (descriptif, censure ignorée)
    joint["pfs"] = joint["patientId"].map(
        lambda p: pat.get(p, {}).get("PFS_MONTHS"))
    joint["pfs"] = pd.to_numeric(joint["pfs"], errors="coerce")
    codes_p = joint.dropna(subset=["pfs"])
    if interpretable and len(codes_p) >= 40:
        med_bas = float(codes_p.loc[codes_p["cote"] == 0, "pfs"].median())
        med_haut = float(codes_p.loc[codes_p["cote"] == 1, "pfs"].median())
        rng = np.random.default_rng(8115)
        vals = codes_p["pfs"].values
        cote_p = codes_p["cote"].values
        obs = med_haut - med_bas
        compte = 0
        for _ in range(10000):
            lab = rng.permutation(vals)
            d = np.median(lab[cote_p == 1]) - np.median(lab[cote_p == 0])
            if abs(d) >= abs(obs):
                compte += 1
        secondaires["pfs_medianes"] = {
            "n": int(len(codes_p)), "mediane_bas": med_bas,
            "mediane_haut": med_haut, "diff": float(obs),
            "p_perm": (1 + compte) / 10001}

    out = {"reel": reel,
           "nuls": {f"s{s}": rows[f"nul_s{s}"]
                    for s in range(9811, 9821)},
           "nul_s42": rows["nul_s42"],
           "mediane_nuls": med, "p95_nuls": p95,
           "min_nuls": float(nuls.min()), "max_nuls": float(nuls.max()),
           "pct_sous_plancher": pct,
           "n_sous_plancher":
               int(np.sum((reel["maxsep"] - nuls) > PLANCHER)),
           "d_contre_mediane": reel["maxsep"] - med,
           "d_contre_p95": reel["maxsep"] - p95,
           "d_min": float(np.min(reel["maxsep"] - nuls)),
           "rang_sur_11": rang,
           "verdict_structure": verdict_structure,
           "d_s42": reel["maxsep"] - rows["nul_s42"]["maxsep"],
           "mc_reel": reel["mc"],
           "mediane_mc_nuls": float(np.median(nuls_mc)),
           "p95_mc_nuls": float(np.percentile(nuls_mc, 95)),
           "spearman_flux_vs_kras": rhos_kras,
           "principal": principal,
           "secondaires": secondaires}
    with open(f"{PDAC}/extraction_8112.json", "w",
              encoding="utf-8") as f:
        json.dump(clean(out), f, indent=2, ensure_ascii=False)

    print(f"maxsep reel : {reel['maxsep']:.4f} (seuil step {seuil}) "
          f"MC {reel['mc']:.4f}")
    for s in range(9811, 9821):
        r = rows[f"nul_s{s}"]
        print(f"nul s{s} : maxsep {r['maxsep']:.4f} MC {r['mc']:.4f} "
              f"ecart {reel['maxsep'] - r['maxsep']:+.4f}")
    print(f"s42 : maxsep {rows['nul_s42']['maxsep']:.4f} "
          f"ecart {out['d_s42']:+.4f}")
    print(f"nuls min {nuls.min():.4f} med {med:.4f} p95 {p95:.4f} "
          f"max {nuls.max():.4f} ; sous plancher {pct:.1f}% "
          f"({out['n_sous_plancher']}/10) ; rang {rang}/11 ; "
          f"structure {verdict_structure}")
    print("principal:", json.dumps(clean(principal),
                                   ensure_ascii=False))
    print("secondaires:", json.dumps(clean(secondaires),
                                     ensure_ascii=False)[:2000])
    return 0


if __name__ == "__main__":
    sys.exit(main())
