#!/usr/bin/env python3
"""Correction T2 §8.114 : os_months/age lus en chaînes dans run_8114.py
(comparaisons lexicographiques) — médianes KM et log-rank faux, Cox
convertissait en float donc juste. Recalcule T2 avec types numériques
et met à jour extraction_8114.json. Écart documenté dans la section."""
import io
import json
import pathlib

import numpy as np
import pandas as pd
from scipy import stats

BASE = pathlib.Path("/home/hatch/workspace/runs/pdac-v6")
gst = pd.read_csv(BASE / "mtap_gistic_status.csv")
raw = (BASE / "data_clinical_patient.txt").read_text(encoding="utf-8").splitlines()
lines = [raw[0].lstrip("#")] + [l for l in raw[1:] if not l.startswith("#")]
clin = pd.read_csv(io.StringIO("\n".join(lines)), sep="\t")
gst["patient"] = gst["sample15"].str.slice(0, 12)
m = gst.merge(clin, left_on="patient", right_on="Patient Identifier", how="inner")
d = pd.DataFrame({
    "del2": (m["mtap_gistic"] == -2).astype(int),
    "t": pd.to_numeric(m["Overall Survival (Months)"], errors="coerce"),
    "e": m["Overall Survival Status"].astype(str).str.startswith("1").astype(int),
    "age": pd.to_numeric(m["Diagnosis Age"], errors="coerce"),
    "stage34": m["Neoplasm Disease Stage American Joint Committee on Cancer Code"]
               .astype(str).str.contains("III|IV").astype(int),
}).dropna(subset=["t"])
print("n", len(d), "del2", int(d.del2.sum()))


def km_median(t, e):
    surv = 1.0
    for ti in sorted(np.unique(t[e == 1])):
        surv *= 1 - np.sum((t == ti) & (e == 1)) / np.sum(t >= ti)
        if surv <= 0.5:
            return float(ti)
    return None


O1 = E1 = V = 0.0
for ti in sorted(np.unique(d.loc[d.e == 1, "t"])):
    risk = d[d.t >= ti]
    n1 = int((risk.del2 == 1).sum()); n2 = int((risk.del2 == 0).sum()); n = n1 + n2
    ev = d[(d.t == ti) & (d.e == 1)]
    d1 = int((ev.del2 == 1).sum()); dd = len(ev)
    if n <= 1:
        continue
    O1 += d1; E1 += dd * n1 / n
    V += dd * (n - dd) * n1 * n2 / (n * n * (n - 1))
z = (O1 - E1) / np.sqrt(V)
p_lr = float(2 * (1 - stats.norm.cdf(abs(z))))


def cox(X, t, e):
    X = np.asarray(X, dtype=float); t = np.asarray(t, dtype=float); e = np.asarray(e)
    beta = np.zeros(X.shape[1])
    for _ in range(50):
        exb = np.exp(X @ beta)
        grad = np.zeros_like(beta); hess = np.zeros((len(beta), len(beta)))
        for ti in np.unique(t[e == 1]):
            risk = t >= ti; events = (t == ti) & (e == 1)
            S0 = exb[risk].sum()
            S1 = (X[risk] * exb[risk, None]).sum(axis=0)
            S2 = (X[risk][:, :, None] * X[risk][:, None, :]
                  * exb[risk, None, None]).sum(axis=0)
            dd = events.sum()
            grad += X[events].sum(axis=0) - dd * S1 / S0
            hess += dd * (S2 / S0 - np.outer(S1, S1) / S0**2)
        step = np.linalg.solve(hess, grad)
        beta = beta + step
        if np.max(np.abs(step)) < 1e-8:
            break
    return beta, np.sqrt(np.diag(np.linalg.inv(hess)))


def hr_p(beta, se):
    return float(np.exp(beta)), float(2 * (1 - stats.norm.cdf(abs(beta / se))))


b, se = cox(d[["del2"]].values, d.t.values, d.e.values)
d_adj = d.dropna(subset=["age"])
b2, se2 = cox(d_adj[["del2", "age", "stage34"]].values, d_adj.t.values, d_adj.e.values)
g1, g0 = d[d.del2 == 1], d[d.del2 == 0]
t2 = {
    "n": int(len(d)), "n_del2": int(d.del2.sum()), "n_rest": int((1 - d.del2).sum()),
    "events_del2": int(g1.e.sum()), "events_rest": int(g0.e.sum()),
    "median_os_del2": km_median(g1.t.values, g1.e.values),
    "median_os_rest": km_median(g0.t.values, g0.e.values),
    "logrank_z": float(z), "logrank_p": p_lr,
    "cox_univ_hr": hr_p(b[0], se[0])[0], "cox_univ_p": hr_p(b[0], se[0])[1],
    "n_adj": int(len(d_adj)),
    "cox_adj_hr": hr_p(b2[0], se2[0])[0], "cox_adj_p": hr_p(b2[0], se2[0])[1],
    "cox_adj_age_hr": hr_p(b2[1], se2[1])[0], "cox_adj_age_p": hr_p(b2[1], se2[1])[1],
    "cox_adj_stage_hr": hr_p(b2[2], se2[2])[0], "cox_adj_stage_p": hr_p(b2[2], se2[2])[1],
}
print(t2)
ext = json.load(open(BASE / "extraction_8114.json", encoding="utf-8"))
ext["t2_avant_correction_types"] = ext["t2"]
ext["t2"] = t2
with open(BASE / "extraction_8114.json", "w", encoding="utf-8") as f:
    json.dump(ext, f, indent=1, ensure_ascii=False)
print("extraction_8114.json T2 corrigé")
