#!/usr/bin/env python3
"""§8.114 Axe MTAP/PRMT5 — tests T1-T4 selon PROTOCOL_8114 (gelé 5 déc. 2026).

T1 scan CRISPR génome entier par statut MTAP (pancréas + pan-cancer).
T2 survie × délétion MTAP TCGA.
T3 inhibiteurs PRMT5 écrans pan-cancer (5 composés nommés d'avance).
T4 bins CN MTAP → Chronos PRMT5.
Sortie : extraction_8114.json + tables CSV. Aucun choix après coup.
"""
import json
import pathlib

import numpy as np
import pandas as pd
from scipy import stats

BASE = pathlib.Path("/home/hatch/workspace/runs/pdac-v6")
DATA = BASE / "data"
out = {}


def bh(pvals):
    p = np.asarray(pvals, dtype=float)
    n = len(p)
    order = np.argsort(p)
    ranked = p[order] * n / (np.arange(n) + 1)
    ranked = np.minimum.accumulate(ranked[::-1])[::-1]
    q = np.empty(n)
    q[order] = np.minimum(ranked, 1.0)
    return q


def mw(a, b):
    a = np.asarray(a, dtype=float); a = a[~np.isnan(a)]
    b = np.asarray(b, dtype=float); b = b[~np.isnan(b)]
    if len(a) < 3 or len(b) < 3:
        return len(a), len(b), np.nan, np.nan, np.nan
    p = stats.mannwhitneyu(a, b, alternative="two-sided").pvalue
    return len(a), len(b), float(np.mean(a)), float(np.mean(b)), float(p)


# --- Chargement commun ---
model = pd.read_csv(DATA / "Model.csv", low_memory=False)
lineage = model.set_index("ModelID")["OncotreeLineage"]
panc_ids = set(model.loc[model["OncotreeLineage"] == "Pancreas", "ModelID"])

cn_head = pd.read_csv(DATA / "OmicsCNGene.csv", nrows=0)
mtap_col = [c for c in cn_head.columns if c.startswith("MTAP (")][0]
cn_parts = []
for ch in pd.read_csv(DATA / "OmicsCNGene.csv", index_col=0, chunksize=200,
                      usecols=[cn_head.columns[0], mtap_col]):
    cn_parts.append(ch)
cn = pd.concat(cn_parts)[mtap_col].rename("cn_mtap")
print("CN modèles:", len(cn), "NaN:", int(cn.isna().sum()))

ge = pd.read_csv(DATA / "CRISPRGeneEffect.csv", index_col=0)
print("Chronos:", ge.shape)
gene_of = {c: c.split(" (")[0] for c in ge.columns}
ge.columns = [gene_of[c] for c in ge.columns]

common = ge.index.intersection(cn.dropna().index)
mtap_del = cn.loc[common] < 0.5
print("modèles communs Chronos+CN:", len(common),
      "délétées:", int(mtap_del.sum()), "intactes:", int((~mtap_del).sum()))
panc_common = [m for m in common if m in panc_ids]
print("pancréas communs:", len(panc_common),
      "délétées:", int(mtap_del.loc[panc_common].sum()))

# --- T1 scan génome entier ---
def scan(ids, label):
    ids = list(ids)
    del_ids = [m for m in ids if mtap_del.loc[m]]
    int_ids = [m for m in ids if not mtap_del.loc[m]]
    sub_del = ge.loc[del_ids]
    sub_int = ge.loc[int_ids]
    rows = []
    for g in ge.columns:
        a = sub_del[g].dropna().values
        b = sub_int[g].dropna().values
        if len(a) < 10 or len(b) < 10:
            continue
        p = stats.mannwhitneyu(a, b, alternative="two-sided").pvalue
        rows.append((g, len(a), len(b), float(np.mean(a)), float(np.mean(b)),
                     float(np.mean(a) - np.mean(b)), float(p)))
    df = pd.DataFrame(rows, columns=["gene", "n_del", "n_int", "mean_del",
                                     "mean_int", "diff", "p"])
    df["fdr"] = bh(df["p"].values)
    df = df.sort_values("p").reset_index(drop=True)
    df["rank"] = np.arange(1, len(df) + 1)
    df.to_csv(BASE / f"scan_8114_{label}.csv", index=False)
    print(label, "gènes testés:", len(df), "FDR<0.05:", int((df.fdr < 0.05).sum()))
    print(df.head(15).to_string(index=False))
    return df


t1a = scan(panc_common, "t1a_pancreas")
t1b = scan(common, "t1b_pancancer")

def gene_row(df, g):
    r = df[df.gene == g]
    if len(r) == 0:
        return None
    r = r.iloc[0]
    return {"gene": g, "rank": int(r["rank"]), "n_del": int(r.n_del),
            "n_int": int(r.n_int), "mean_del": float(r.mean_del),
            "mean_int": float(r.mean_int), "diff": float(r["diff"]),
            "p": float(r.p), "fdr": float(r.fdr)}

for label, df in [("t1a", t1a), ("t1b", t1b)]:
    out[label] = {
        "n_genes": int(len(df)), "n_fdr05": int((df.fdr < 0.05).sum()),
        "top20": df.head(20)[["gene", "rank", "diff", "p", "fdr"]].to_dict("records"),
        "named": {g: gene_row(df, g) for g in
                  ["PRMT5", "MTAP", "CDKN2A", "CDKN2B", "MAT2A", "MAT2B", "AHCY", "PRMT1"]},
    }

# lecture ajustée tissu pour top20 pan-cancer + PRMT5
def tissue_adjusted(gene):
    s = ge.loc[common, gene]
    diffs, weights = [], []
    for lin, ids in lineage.loc[common].groupby(lineage.loc[common]).groups.items():
        ids = list(ids)
        a = s.loc[[m for m in ids if mtap_del.loc[m]]].dropna()
        b = s.loc[[m for m in ids if not mtap_del.loc[m]]].dropna()
        if len(a) >= 3 and len(b) >= 3:
            diffs.append(float(a.mean() - b.mean()))
            weights.append(len(a) + len(b))
    if not diffs:
        return None
    return {"n_tissues": len(diffs),
            "weighted_diff": float(np.average(diffs, weights=weights))}

adj_genes = list(dict.fromkeys([r["gene"] for r in out["t1b"]["top20"]] + ["PRMT5"]))
out["t1b"]["tissue_adjusted"] = {g: tissue_adjusted(g) for g in adj_genes}

# --- T4 bins CN ---
bins = [(-np.inf, 0.25), (0.25, 0.5), (0.5, 1.0), (1.0, 1.5), (1.5, np.inf)]
labels = ["<0.25", "[0.25,0.5)", "[0.5,1.0)", "[1.0,1.5)", ">=1.5"]
prmt5 = ge.loc[common, "PRMT5"]
for scope, ids in [("pancancer", list(common)), ("pancreas", panc_common)]:
    rows = []
    for (lo, hi), lab in zip(bins, labels):
        sel = [m for m in ids if lo <= cn.loc[m] < hi]
        vals = prmt5.loc[sel].dropna()
        rows.append({"bin": lab, "n": int(len(vals)),
                     "mean": float(vals.mean()) if len(vals) else None,
                     "median": float(vals.median()) if len(vals) else None})
    out[f"t4_{scope}"] = rows
    print("T4", scope, rows)

# --- T2 survie TCGA ---
gst = pd.read_csv(BASE / "mtap_gistic_status.csv")
clin_raw = (BASE / "data_clinical_patient.txt").read_text(encoding="utf-8").splitlines()
clin_lines = [clin_raw[0].lstrip("#")] + [l for l in clin_raw[1:] if not l.startswith("#")]
import io
clin = pd.read_csv(io.StringIO("\n".join(clin_lines)), sep="\t")
print("clinique colonnes:", [c for c in clin.columns if "urviv" in c or "tage" in c or "Age" in c])
gst["patient"] = gst["sample15"].str.slice(0, 12)
merged = gst.merge(clin, left_on="patient", right_on="Patient Identifier", how="inner")
print("TCGA appariées survie:", len(merged))
os_col = [c for c in clin.columns if c.startswith("Overall Survival") and "Status" not in c][0]
st_col = [c for c in clin.columns if "Overall Survival Status" in c][0]
stage_col = [c for c in clin.columns if "Neoplasm Disease Stage" in c][0]
age_col = "Diagnosis Age"
d = merged[["mtap_gistic", os_col, st_col, stage_col, age_col]].copy()
d.columns = ["gistic", "os_months", "os_status", "stage", "age"]
d["event"] = d["os_status"].astype(str).str.startswith("1").astype(int)
d = d.dropna(subset=["os_months", "gistic"])
d["del2"] = (d["gistic"] == -2).astype(int)
print("T2 n:", len(d), "délétées -2:", int(d.del2.sum()), "événements:", int(d.event.sum()))

# log-rank standard (tables de risque)
def logrank(d):
    O1 = E1 = V = 0.0
    for ti in sorted(np.unique(d.loc[d.event == 1, "os_months"])):
        risk = d[d.os_months >= ti]
        n1 = int((risk.del2 == 1).sum()); n2 = int((risk.del2 == 0).sum()); n = n1 + n2
        ev = d[(d.os_months == ti) & (d.event == 1)]
        d1 = int((ev.del2 == 1).sum()); dd = len(ev)
        if n <= 1:
            continue
        O1 += d1; E1 += dd * n1 / n
        V += dd * (n - dd) * n1 * n2 / (n * n * (n - 1))
    z = (O1 - E1) / np.sqrt(V)
    return float(z), float(2 * (1 - stats.norm.cdf(abs(z))))

g1 = d[d.del2 == 1]; g0 = d[d.del2 == 0]
z, p_lr = logrank(d)

def km_median(t, e):
    surv = 1.0
    for ti in sorted(np.unique(t[e == 1])):
        n_risk = np.sum(t >= ti)
        d_i = np.sum((t == ti) & (e == 1))
        surv *= 1 - d_i / n_risk
        if surv <= 0.5:
            return float(ti)
    return None

# Cox par Newton-Raphson (Breslow)
def cox(X, t, e):
    X = np.asarray(X, dtype=float); t = np.asarray(t, dtype=float); e = np.asarray(e)
    beta = np.zeros(X.shape[1])
    for _ in range(50):
        xb = X @ beta; exb = np.exp(xb)
        grad = np.zeros_like(beta); hess = np.zeros((len(beta), len(beta)))
        for ti in np.unique(t[e == 1]):
            risk = t >= ti; events = (t == ti) & (e == 1)
            S0 = exb[risk].sum()
            S1 = (X[risk] * exb[risk, None]).sum(axis=0)
            S2 = (X[risk][:, :, None] * X[risk][:, None, :] * exb[risk, None, None]).sum(axis=0)
            dd = events.sum()
            grad += X[events].sum(axis=0) - dd * S1 / S0
            hess += dd * (S2 / S0 - np.outer(S1, S1) / S0**2)
        step = np.linalg.solve(hess, grad)
        beta = beta + step
        if np.max(np.abs(step)) < 1e-8:
            break
    cov = np.linalg.inv(hess)
    se = np.sqrt(np.diag(cov))
    return beta, se

b, se = cox(d[["del2"]].values, d.os_months.values, d.event.values)
d_adj = d.copy()
d_adj["stage34"] = d_adj["stage"].astype(str).str.contains("III|IV").astype(int)
d_adj = d_adj.dropna(subset=["age"])
b2, se2 = cox(d_adj[["del2", "age", "stage34"]].values,
              d_adj.os_months.values, d_adj.event.values)
def hr_p(beta, se):
    z = beta / se
    return float(np.exp(beta)), float(2 * (1 - stats.norm.cdf(abs(z))))
out["t2"] = {
    "n": int(len(d)), "n_del2": int(d.del2.sum()), "n_rest": int((1 - d.del2).sum()),
    "events_del2": int(g1.event.sum()), "events_rest": int(g0.event.sum()),
    "median_os_del2": km_median(g1.os_months.values, g1.event.values),
    "median_os_rest": km_median(g0.os_months.values, g0.event.values),
    "logrank_z": z, "logrank_p": p_lr,
    "cox_univ_hr": hr_p(b[0], se[0])[0], "cox_univ_p": hr_p(b[0], se[0])[1],
    "n_adj": int(len(d_adj)),
    "cox_adj_hr": hr_p(b2[0], se2[0])[0], "cox_adj_p": hr_p(b2[0], se2[0])[1],
    "cox_adj_age_hr": hr_p(b2[1], se2[1])[0], "cox_adj_age_p": hr_p(b2[1], se2[1])[1],
    "cox_adj_stage_hr": hr_p(b2[2], se2[2])[0], "cox_adj_stage_p": hr_p(b2[2], se2[2])[1],
}
print("T2", out["t2"])

# --- T3 écrans pan-cancer, 5 composés nommés ---
t3 = {}
# PRISM primaire : matrice composés x lignées, toutes lignées communes
clist = pd.read_csv(DATA / "Repurposing_Public_24Q2_Extended_Primary_Compound_List.csv")
clist = clist.drop_duplicates("IDs", keep="first").set_index("IDs")
prim_head = pd.read_csv(DATA / "Repurposing_Public_24Q2_Extended_Primary_Data_Matrix.csv", nrows=0)
prim_cols = [c for c in prim_head.columns if c in set(common)]
prim = pd.read_csv(DATA / "Repurposing_Public_24Q2_Extended_Primary_Data_Matrix.csv",
                   index_col=0, usecols=["Unnamed: 0"] + prim_cols)
print("PRISM primaire pan-cancer:", prim.shape)
for name in ["EPZ015666", "GSK3326595", "JNJ-64619178", "HLCL-61"]:
    hits = clist[clist["Drug.Name"].astype(str).str.upper() == name]
    if len(hits) == 0:
        hits = clist[clist["Drug.Name"].astype(str).str.upper().str.contains(name, na=False)]
    if len(hits) == 0:
        t3[name] = {"found": False}
        continue
    brd = hits.index[0]
    if brd not in prim.index:
        t3[name] = {"found": False, "note": "BRD absent matrice"}
        continue
    row = prim.loc[brd]
    a = row[[m for m in prim_cols if mtap_del.loc[m]]].dropna()
    bb = row[[m for m in prim_cols if not mtap_del.loc[m]]].dropna()
    n1, n2, m1, m2, p = mw(a.values, bb.values)
    # ajusté tissu
    diffs, weights = [], []
    lin = lineage.loc[prim_cols]
    for _, ids in lin.groupby(lin).groups.items():
        ids = list(ids)
        aa = row[[m for m in ids if mtap_del.loc[m]]].dropna()
        bbb = row[[m for m in ids if not mtap_del.loc[m]]].dropna()
        if len(aa) >= 3 and len(bbb) >= 3:
            diffs.append(float(aa.mean() - bbb.mean())); weights.append(len(aa) + len(bbb))
    t3[name] = {"found": True, "screen": "PRISM_primary", "n_del": n1, "n_int": n2,
                "mean_del": m1, "mean_int": m2, "diff": m1 - m2, "p": p,
                "tissue_adj_diff": float(np.average(diffs, weights=weights)) if diffs else None,
                "n_tissues": len(diffs)}
# GDSC2 GSK591
gd = pd.read_excel(DATA / "GDSC2_fitted_dose_response_27Oct23.xlsx", engine="openpyxl")
sanger2ach = model.set_index("SangerModelID")["ModelID"].to_dict() \
    if "SangerModelID" in model.columns else {}
if not sanger2ach:
    # colonne alternative éventuelle
    cand = [c for c in model.columns if "Sanger" in c]
    print("colonnes Sanger:", cand)
    if cand:
        sanger2ach = model.set_index(cand[0])["ModelID"].to_dict()
gd["ModelID"] = gd["SANGER_MODEL_ID"].map(sanger2ach)
gd = gd[gd["ModelID"].isin(set(common))]
g591 = gd[gd["DRUG_NAME"].astype(str).str.upper() == "GSK591"]
g591 = g591.groupby("ModelID").agg(LN_IC50=("LN_IC50", "median"), AUC=("AUC", "median"))
for metric in ["LN_IC50", "AUC"]:
    a = g591.loc[[m for m in g591.index if mtap_del.loc[m]], metric].dropna()
    bb = g591.loc[[m for m in g591.index if not mtap_del.loc[m]], metric].dropna()
    n1, n2, m1, m2, p = mw(a.values, bb.values)
    t3[f"GSK591_{metric}"] = {"found": len(g591) > 0, "screen": "GDSC2",
                              "n_del": n1, "n_int": n2, "mean_del": m1,
                              "mean_int": m2, "diff": m1 - m2, "p": p}
ps = [v["p"] for v in t3.values() if v.get("found") and v.get("p") == v.get("p")]
qs = bh(ps) if ps else []
i = 0
for k, v in t3.items():
    if v.get("found") and v.get("p") == v.get("p"):
        v["fdr_5tests"] = float(qs[i]); i += 1
out["t3"] = t3
print("T3", json.dumps(t3, indent=1))

with open(BASE / "extraction_8114.json", "w", encoding="utf-8") as f:
    json.dump(out, f, indent=1, ensure_ascii=False)
print("extraction_8114.json écrit")
