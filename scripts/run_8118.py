#!/usr/bin/env python3
"""§8.118 synthèse des 19 paires — protocole gelé PROTOCOL_8118 (SHA 2e897890...).
Aucun run pipeline nouveau : analyse des résultats déjà mesurés (table_8118_19paires.csv).
Tests gelés : descriptifs par verdict lectures A (19, avec HP35) / B (18 PDAC),
Spearman variable vs verdict ordonné (NON=0, FRAGILE=1, SOLIDE=2) et Mann-Whitney
SOLIDE vs reste, p par permutation 10 000, graine 8118, pour n, reel, ecart,
mc_reel, mc_nuls_ge, delta_rho. Nature x verdict : contingence descriptive.
pct_plancher/rang/p95 : circulaires (règle de verdict), descriptif seulement.
Aucun modèle multivarié. Corrélations != causes.
"""
import csv, json, hashlib, statistics
import numpy as np

BASE = "/home/hatch/workspace/runs/pdac-v6"
TABLE = f"{BASE}/table_8118_19paires.csv"
OUT = f"{BASE}/extraction_8118.json"
RNG = np.random.default_rng(8118)
NPERM = 10000
ORD = {"NON": 0, "FRAGILE": 1, "SOLIDE": 2}
VARS = ["n", "reel", "ecart", "mc_reel", "mc_nuls_ge", "delta_rho"]
CIRC = ["med_nuls", "p95_nuls", "pct_plancher", "rang"]

def ranks(x):
    x = np.asarray(x, float); order = x.argsort(); r = np.empty(len(x), float)
    sx = x[order]; i = 0
    while i < len(x):
        j = i
        while j + 1 < len(x) and sx[j + 1] == sx[i]:
            j += 1
        r[order[i:j + 1]] = (i + j) / 2 + 1; i = j + 1
    return r

def spearman(x, y):
    rx, ry = ranks(x), ranks(y)
    if rx.std() == 0 or ry.std() == 0:
        return float("nan")
    return float(np.corrcoef(rx, ry)[0, 1])

def perm_p(stat_fn, x, y):
    obs = stat_fn(x, y); cnt = 0
    for _ in range(NPERM):
        if abs(stat_fn(x, RNG.permutation(y))) >= abs(obs) - 1e-12:
            cnt += 1
    return obs, (cnt + 1) / (NPERM + 1)

def mw_u(a, b):
    # U for group a vs b (ties 0.5)
    return float(sum((ai > bj) + 0.5 * (ai == bj) for ai in a for bj in b))

def main():
    rows = list(csv.DictReader(open(TABLE)))
    assert len(rows) == 19
    for r in rows:
        for k in ["n", "reel", "med_nuls", "p95_nuls", "ecart", "pct_plancher", "rang", "mc_reel"]:
            r[k] = float(r[k])
        for k in ["mc_nuls_ge", "delta_rho"]:
            r[k] = None if r[k] == "NA" else float(r[k])
        assert abs(r["reel"] - r["med_nuls"] - r["ecart"]) < 2e-4, r["paire"]
    res = {"protocole_sha256": "2e897890a671a76c4027ab5ebeb40870cdfe5751b3d7ef019ffc09e7b9bc48e5",
           "table_sha256": hashlib.sha256(open(TABLE, "rb").read()).hexdigest(),
           "graine": 8118, "n_permutations": NPERM,
           "registre": {v: sum(r["verdict"] == v for r in rows) for v in ORD},
           "lectures": {}}
    for lect, subset in [("A_19_avec_HP35", rows),
                         ("B_18_PDAC_sans_HP35", [r for r in rows if r["paire"] != "HP35"])]:
        L = {"n_paires": len(subset), "descriptifs_par_verdict": {}, "tests": {},
             "circulaires_descriptif_seulement": {}}
        for var in VARS + CIRC:
            L["descriptifs_par_verdict"][var] = {}
            for v in ["SOLIDE", "FRAGILE", "NON"]:
                vals = [r[var] for r in subset if r["verdict"] == v and r[var] is not None]
                L["descriptifs_par_verdict"][var][v] = (
                    {"n": len(vals), "mediane": statistics.median(vals),
                     "min": min(vals), "max": max(vals)} if vals else {"n": 0})
        for var in VARS:
            sub = [r for r in subset if r[var] is not None]
            x = np.array([r[var] for r in sub]); y = np.array([ORD[r["verdict"]] for r in sub], float)
            rho, p_rho = perm_p(spearman, x, y)
            sol = [r[var] for r in sub if r["verdict"] == "SOLIDE"]
            reste = [r[var] for r in sub if r["verdict"] != "SOLIDE"]
            # MW permutation on labels
            labels = np.array([1 if r["verdict"] == "SOLIDE" else 0 for r in sub])
            rx = ranks(x)
            def u_stat(xx, lab):
                return float(rx[lab == 1].sum() - len(sol) * (len(sol) + 1) / 2
                             - len(sol) * len(reste) / 2)
            u_c, p_u = perm_p(u_stat, x, labels)
            L["tests"][var] = {"n_paires_avec_valeur": len(sub),
                "n_solide": len(sol), "n_reste": len(reste),
                "spearman_rho": rho, "p_perm_spearman": p_rho,
                "mannwhitney_U_solide": mw_u(sol, reste),
                "U_max": len(sol) * len(reste), "p_perm_mannwhitney": p_u,
                "mediane_solide": statistics.median(sol) if sol else None,
                "mediane_reste": statistics.median(reste) if reste else None}
        for var in CIRC:
            L["circulaires_descriptif_seulement"][var] = L["descriptifs_par_verdict"][var]
        cont = {}
        for r in subset:
            cont.setdefault(r["nature"], {v: 0 for v in ORD})[r["verdict"]] += 1
        L["contingence_nature_x_verdict"] = cont
        res["lectures"][lect] = L
    res["manquants"] = {
        "mc_nuls_ge_NA": [r["paire"] for r in rows if r["mc_nuls_ge"] is None],
        "delta_rho_NA": [r["paire"] for r in rows if r["delta_rho"] is None],
        "capture_exome": "aucune paire du registre (bras capture de GSE313117 exclu §8.102)"}
    json.dump(res, open(OUT, "w"), indent=1, ensure_ascii=False)
    for lect, L in res["lectures"].items():
        print(lect, L["contingence_nature_x_verdict"])
        for var, t in L["tests"].items():
            print(f" {var}: n={t['n_paires_avec_valeur']} rho={t['spearman_rho']:.3f} p={t['p_perm_spearman']:.4f} "
                  f"U={t['mannwhitney_U_solide']}/{t['U_max']} pU={t['p_perm_mannwhitney']:.4f} "
                  f"medSOL={t['mediane_solide']} medRESTE={t['mediane_reste']}")

if __name__ == "__main__":
    main()
