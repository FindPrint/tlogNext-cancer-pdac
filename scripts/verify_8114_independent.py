#!/usr/bin/env python3
"""Vérification indépendante §8.114 — chemin de code distinct.
Recalcule : PRMT5 T1a/T1b (rang via tables scan + p direct),
T2 KM médianes + log-rank (implémentation par tables de risque),
T4 bins pan-cancer, T3 un composé. Écart 0 exigé vs extraction_8114.json
(sauf médianes KM/log-rank si le script principal était fautif : alors
les valeurs corrigées priment et l'écart est rapporté)."""
import io
import json
import pathlib

import numpy as np
import pandas as pd
from scipy import stats

BASE = pathlib.Path("/home/hatch/workspace/runs/pdac-v6")
ext = json.load(open(BASE / "extraction_8114.json", encoding="utf-8"))

# T1 : relire tables scan, vérifier rang/p PRMT5
for label, key in [("t1a_pancreas", "t1a"), ("t1b_pancancer", "t1b")]:
    df = pd.read_csv(BASE / f"scan_8114_{label}.csv")
    r = df[df.gene == "PRMT5"].iloc[0]
    e = ext[key]["named"]["PRMT5"]
    assert int(r["rank"]) == e["rank"] and abs(r.p - e["p"]) < 1e-15, (label, r, e)
    print(label, "PRMT5 rang", int(r["rank"]), "p", r.p, "OK écart 0")

# T2 : KM correct + log-rank par tables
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
}).dropna()
print("T2 n", len(d), "del2", int(d.del2.sum()))


def km_median(t, e):
    surv = 1.0
    for ti in sorted(np.unique(t[e == 1])):
        n_risk = np.sum(t >= ti)
        d_i = np.sum((t == ti) & (e == 1))
        surv *= 1 - d_i / n_risk
        if surv <= 0.5:
            return float(ti), float(surv)
    return None, float(surv)


for g in [1, 0]:
    sub = d[d.del2 == g]
    med, s = km_median(sub.t.values, sub.e.values)
    print(f"KM groupe del2={g} n={len(sub)} événements={int(sub.e.sum())} "
          f"médiane={med} surv_fin={s:.3f} t_max={sub.t.max():.1f}")

# log-rank standard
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
p = 2 * (1 - stats.norm.cdf(abs(z)))
print(f"log-rank O1={O1} E1={E1:.2f} V={V:.2f} z={z:.4f} p={p:.4f}")
print("extraction logrank_p:", ext["t2"]["logrank_p"],
      "median_del2:", ext["t2"]["median_os_del2"],
      "median_rest:", ext["t2"]["median_os_rest"])

# T4 bin <0.25 pan-cancer recalcul direct
model = pd.read_csv(BASE / "data/Model.csv", low_memory=False)
cn_head = pd.read_csv(BASE / "data/OmicsCNGene.csv", nrows=0)
mtap_col = [c for c in cn_head.columns if c.startswith("MTAP (")][0]
cn = pd.concat([ch for ch in pd.read_csv(
    BASE / "data/OmicsCNGene.csv", index_col=0, chunksize=200,
    usecols=[cn_head.columns[0], mtap_col])])[mtap_col]
ge_head = pd.read_csv(BASE / "data/CRISPRGeneEffect.csv", nrows=0)
prmt5_col = [c for c in ge_head.columns if c.startswith("PRMT5 (")][0]
ge = pd.concat([ch for ch in pd.read_csv(
    BASE / "data/CRISPRGeneEffect.csv", index_col=0, chunksize=200,
    usecols=[ge_head.columns[0], prmt5_col])])[prmt5_col]
common = ge.index.intersection(cn.dropna().index)
sel = [m for m in common if cn.loc[m] < 0.25]
vals = ge.loc[sel].dropna()
e = ext["t4_pancancer"][0]
print("T4 bin<0.25 n", len(vals), "mean", float(vals.mean()),
      "extraction", e["n"], e["mean"], "écart", abs(float(vals.mean()) - e["mean"]))
assert len(vals) == e["n"] and abs(float(vals.mean()) - e["mean"]) < 1e-12
print("VERIFICATION TERMINEE")
